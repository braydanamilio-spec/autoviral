#!/usr/bin/env python3
"""POST-render QC gate (docs/QC-GATES.md). Scores a rendered mp4 0-100. CPU only: ffmpeg/ffprobe + Pillow (+ optional faster-whisper). No network, no secrets.
  python3 scripts/qc_post.py out/long/<slug>.<lang>.mp4 [--script render/long/<slug>.<lang>.json] [--srt f.srt] [--thumb f.png] [--words f.words.json]
                             [--json out.json] [--threshold 92] [--asr-model small] [--no-asr] [--short]
Exit 0 pass, 1 qc_failed (fix list), 2 usage. Checks that cannot run (e.g. faster-whisper missing) are reported as SKIPPED, the result is then
marked incomplete and CANNOT pass (publish needs a complete run) unless --allow-incomplete is given (local debugging only)."""
import json, os, re, subprocess, sys, tempfile, statistics
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "render"))
import langs
import qc_standards as STD

W_LONG, H_LONG = 1920, 1080
MX = 90                                              # render_long.py margin; content zone y130-880, subtitle y900-1040, progress bar y>=1072
WEIGHTS = {"technical": 6, "loudness": 10, "silence": 6, "voice_asr": 16, "sync": 8, "layout": 4, "frames": 4, "brand": 6, "thumbnail": 4, "visual": 28, "pacing": 8}
assert sum(WEIGHTS.values()) == 100
THRESHOLD = 75   # owner 2026-12-10: video score >= 75 publishes; critical fails still block
TESS = {"vi": "vie", "pt-BR": "por", "de": "deu", "fr": "fra", "en": "eng", "es": "spa", "id": "ind", "hi": "hin", "ja": "jpn"}
CER_OK = {"vi": 0.10, "pt-BR": 0.07, "en": 0.06, "de": 0.08, "fr": 0.08, "es": 0.07, "id": 0.10, "hi": 0.15, "ja": 0.20}   # full marks at/below; 0 at +0.15 (see docs/QC-GATES.md, calibrate with real runs)
WHISPER_LANG = {"vi": "vi", "pt-BR": "pt", "en": "en", "de": "de", "fr": "fr", "es": "es", "id": "id", "hi": "hi", "ja": "ja"}


def run(cmd, **kw): return subprocess.run(cmd, capture_output=True, text=True, **kw)


def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path])
    return json.loads(r.stdout or "{}")


class Crit:
    def __init__(s, k): s.k, s.checks, s.skipped, s.mult = k, [], [], 1.0      # mult: audio-mix multiplier (<= 1.0), never raises the score
    def add(s, name, w, frac, note=""): s.checks.append((name, w, max(0.0, min(1.0, frac)), note))
    def skip(s, name, w, why): s.skipped.append((name, w, why))
    def score(s):
        tw = sum(w for _, w, _, _ in s.checks) + sum(w for _, w, _ in s.skipped)       # skipped checks earn 0 points (never inflate the score)
        return s.mult * WEIGHTS[s.k] * sum(w * f for _, w, f, _ in s.checks) / tw if tw else 0.0


def lin(v, good, bad):
    """1.0 at/below good, 0.0 at/above bad (works for good<bad); mirrored if good>bad."""
    if good <= bad: return 1.0 if v <= good else 0.0 if v >= bad else 1 - (v - good) / (bad - good)
    return 1.0 if v >= good else 0.0 if v <= bad else 1 - (good - v) / (good - bad)



# ---------------------------------------------------------------- audio-mix checks (only when the video was rendered with --sound => <video>.sound.json exists)
def _frames_db(x, sr, hop=0.01, win=0.05):
    import numpy as np
    h, w = int(hop * sr), int(win * sr); n = max(1, (len(x) - w) // h + 1)
    c = np.concatenate([[0], np.cumsum(x.astype("float64") ** 2)]); idx = np.arange(n) * h
    return 10 * np.log10((c[idx + w] - c[idx]) / w + 1e-12)


def decode_mono(path, sr):
    """Mono float32 at sr as the AVERAGE of the channels. Plain `-ac 1` downmixes stereo ~ +3 dB hot (L+R scaled by 0.707), which
    read a -2.9 dBFS mix as a clipping 1.009 sample peak."""
    import numpy as np
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-af", "aformat=channel_layouts=stereo,pan=mono|c0=0.5*c0+0.5*c1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype="<f4")


def harsh_worst(stems_db, mp4_db):
    """Gate value for SFX harshness: the mixer's stem measurement (real SFX vs real voice) when present. The mp4 window value is info only:
    in the full mix the SFX window also holds speech tails and the un-ducked bed, so it measures speech sibilance, not the SFX."""
    return stems_db if stems_db is not None else (mp4_db if mp4_db is not None else -99.0)


def mix_checks(mp4, dur):
    """Returns (checks[(name, fraction, note)], critical[], fixes[], skipped_reason|None, meas). Voice-only videos (no sidecar) return None: nothing to check, nothing added.
    Sidecar = what the mixer claims (stems are not kept); every claim that can be re-derived from the final mp4 alone is re-measured here."""
    sc = os.path.splitext(mp4)[0] + ".sound.json"
    if not os.path.exists(sc): return None
    try: import numpy as np
    except Exception: return [], [], [], "numpy not installed (needed for the audio-mix checks)", {}
    rep = json.load(open(sc)); chk, crit, fixes, meas = [], [], [], {"sound": {k: rep.get(k) for k in ("lang", "variant", "duck_depth_db", "voice_to_bed_ratio_db", "min_margin_db", "sfx_count", "sfx_dropped", "harshness_db")}}
    SRQ = 22050
    x = decode_mono(mp4, SRQ)
    if len(x) < SRQ: return [], [], [], "cannot decode audio for the mix checks", meas
    db = _frames_db(x, SRQ); act = db[db > -55]; ref = float(np.percentile(act, 95)) if len(act) else -30.0
    sp = db > ref - 22; quiet = ~sp
    # 0 sidecar belongs to this file (not stale)
    chk.append(("sidecar matches this mp4 (duration +-1 s)", 0.0 if abs(rep.get("duration", 0) - dur) > 1.0 else 1.0, "%.1f vs %.1f s" % (rep.get("duration", 0), dur)))
    if abs(rep.get("duration", 0) - dur) > 1.0: crit.append("sound.json does not belong to this mp4 (duration mismatch)")
    # 1 music present but ultra-light: bed during speech 16-32 dB under the voice (sidecar, from the stems), re-derived level in pauses from the mp4 itself
    ratio = rep.get("voice_to_bed_ratio_db")
    chk.append(("music/voice ratio during speech 16-36 dB (ultra-light, not inaudible)", 0.0 if ratio is None else (1.0 if 16 <= ratio <= 36 else lin(min(abs(ratio - 16), abs(ratio - 36)), 0, 8)), "%s dB" % ratio))
    if ratio is None or not (10 <= ratio <= 40): crit.append("music/voice ratio %s dB is out of range (bed would mask speech or be absent)" % ratio)
    pause_med = float(np.median(db[quiet])) if quiet.any() else -90.0; meas["pause_level_db"] = round(pause_med, 1); meas["speech_ref_db"] = round(ref, 1)
    gap = ref - pause_med
    chk.append(("bed audible in pauses (-70 dBFS floor) and 8-36 dB under speech level (mp4-measured)", 1.0 if (pause_med > -70 and 8 <= gap <= 36) else (0.5 if pause_med > -70 and 5 <= gap <= 42 else 0.0), "pauses %.1f dB, speech %.1f dB, delta %.1f" % (pause_med, ref, gap)))
    # 2 sidechain ducking present
    dd = rep.get("duck_depth_db", 0)
    chk.append(("sidechain ducking <= -8 dB while speaking", lin(dd, -8, -4), "%s dB" % dd))
    if dd > -4: crit.append("music is not ducked under speech (%s dB)" % dd)
    # 3 SFX never over speech: margin from the stems (sidecar) + mp4 re-check: no event window louder than the speech reference
    mm = rep.get("min_margin_db", 99); evs = [e for e in rep.get("events", []) if "dropped" not in e]
    inw = np.zeros(len(db), bool); wins = []
    for e in evs:
        a, b = max(0, int(e["t"] * 100) - 4), min(len(db), int((e["t"] + 0.9) * 100)); inw[a:b] = True; wins.append((a, b))
    gmax = float(db[~inw].max()) if (~inw).any() else ref        # loudest moment outside any SFX window = the real speech peak
    over = sum(1 for a, b in wins if b > a and float(db[a:b].max()) > gmax + 0.5)    # an SFX window must never create a new loudest peak
    chk.append(("SFX >= 12 dB under local speech (stems) and no event window above the speech peak (mp4)", lin(mm, 12, 6) * (1.0 if over == 0 else 0.0), "min margin %s dB, %d window(s) louder than the speech peak" % (mm, over)))
    if mm < 6 or over: crit.append("SFX overlaps speech peaks (margin %s dB, %d event windows above speech)" % (mm, over))
    # 3b harshness (owner 2026-12-03 "transitions not pleasant"): SFX 3-8 kHz power vs speech 3-8 kHz power; sidecar (stems) + mp4 re-measure in the SFX windows (SFX sit in pauses)
    hs = rep.get("harshness_db"); hm = None
    if evs:
        X = np.fft.rfft(x.astype("float64")); fq = np.fft.rfftfreq(len(x), 1.0 / SRQ); X[(fq < 3000) | (fq > 8000)] = 0; xb = np.fft.irfft(X, len(x)); del X
        bdb = _frames_db(xb, SRQ); pw = lambda v: 10 * np.log10(np.mean(10 ** (v / 10)) + 1e-15)      # mean power, like the mixer's stem metric
        spb = pw(bdb[:len(sp)][sp[:len(bdb)]]) if sp.any() else -90.0
        wins_b = [bdb[int(e["t"] * 100):int((e["t"] + 0.37) * 100)] for e in evs]                     # frames fully inside each SFX (they sit in pauses)
        wins_b = [w for w in wins_b if len(w)]
        hm = max(pw(w) for w in wins_b) - spb if wins_b else None
    meas["harshness_db"] = hs; meas["harshness_mp4_db"] = None if hm is None else round(hm, 1)
    worst = harsh_worst(hs, hm)
    chk.append(("SFX harshness (3-8 kHz vs speech, from the stems) <= -15 dB", lin(worst, -15, -10), "stems %s dB (gate), mp4 window %s dB (info: includes speech/bed)" % (hs, meas["harshness_mp4_db"])))
    if worst > -10: crit.append("SFX too harsh: 3-8 kHz energy %.1f dB vs speech (limit -15)" % worst)
    elif worst > -15: fixes.append("[audio_mix] SFX harshness %.1f dB > -15: lower SFX high band (low-pass) or level" % worst)
    # 4 density: not fatiguing
    n = len(evs); per = dur / max(1, n)
    chk.append(("SFX density <= 1 per 2.5 s on average", 1.0 if per >= 2.5 else lin(per, 2.5, 1.2), "%d events, %.1f s apart" % (n, per)))
    # 5 clipping / peak
    pk = float(np.max(np.abs(x))); meas["sample_peak"] = round(pk, 3)
    chk.append(("no clipping (sample peak <= 0.97)", 1.0 if pk <= 0.97 else lin(pk, 0.97, 1.0), "%.3f" % pk))
    if pk >= 0.999: crit.append("audio clips (sample peak %.3f)" % pk)
    if mm < 12 or ratio is None or not (16 <= ratio <= 36): fixes.append("[audio_mix] see out/long/<slug>.sound.json: SFX margin %s dB (>=12), music/voice %s dB (16-36), duck %s dB" % (mm, ratio, dd))
    return chk, crit, fixes, None, meas

# ---------------------------------------------------------------- audio analysis
def loudness(path):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"])
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    if not m: return None
    d = json.loads(m.group(0)); return {"lufs": float(d["input_i"]), "tp": float(d["input_tp"]), "lra": float(d["input_lra"])}


TAIL_MIN = 5.0   # s of end card required after the last spoken word

def silences(path, dur):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", "silencedetect=noise=-42dB:d=0.4", "-f", "null", "-"])
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    en = [(float(a), float(b)) for a, b in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", r.stderr)]
    gaps = []
    for i, s in enumerate(st):
        d = en[i][1] if i < len(en) else max(0.0, dur - s)
        gaps.append((s, d))
    return gaps


# ---------------------------------------------------------------- text helpers
SPLIT_NAMES = re.compile(r"\b(?:chat[ -]gpt|open[ -]ai|deep[ -]seek|git[ -]hub|you[ -]tube)\b")


def join_digits(t):
    """Whisper's word list splits "2,00,000" into "2", ",00", ",000" and the transcript joins words with spaces ("2 ,00 ,000"): glue a
    separator+digits word back onto the digits before it. Also writes Indian grouping (lakh/crore: 2,00,000 = 200000) as plain digits."""
    t = re.sub(r"(?<=\d) +(?=[.,]\d)", "", t or "")
    return re.sub(r"(?<![\d.,])\d{1,2}(?:,\d{2})+,\d{3}(?![\d,])", lambda m: m.group(0).replace(",", ""), t)


def norm(t):
    """Lower-case word tokens; Japanese has no spaces (and whisper segments differently), so each character is a token."""
    t = join_digits(t).lower()
    # same number / name written two ways is not a mishearing (applied to script AND transcript): 50,000 = 50.000 = 50000; Chat GPT = ChatGPT
    t = re.sub(r"(?<![\d.,])\d{1,3}(?:([.,\u00a0\u202f])\d{3})(?:\1\d{3})*(?!\d)", lambda m: re.sub(r"\D", "", m.group(0)), t)
    t = SPLIT_NAMES.sub(lambda m: m.group(0).replace(" ", "").replace("-", ""), t)
    if langs.has_cjk(t): return " ".join(ch for ch in t if ch.isalnum())
    return " ".join(re.findall(langs.WORD, t))


def spoken_form(t, lang):
    """Script and transcript in the same spoken form before CER: render/textnorm.normalize (the TTS front end) writes numbers, %, units and
    currency as words, so "10.000 token" heard as digits and "mười nghìn token" in the script are the same speech. Applied to BOTH sides; thresholds unchanged.
    Languages outside textnorm.LANGS are returned as-is."""
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "render")); import textnorm
        if (lang or "").split("-")[0].split(".")[0].lower() not in textnorm.LANGS: return t
        return textnorm.normalize(t or "", lang)
    except Exception: return t


def edit_distance(a, b):
    if not a: return len(b)
    if not b: return len(a)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i] + [0] * len(b)
        for j, cb in enumerate(b, 1): cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb))
        prev = cur
    return prev[-1]


def parse_srt(p):
    cues = []
    for blk in re.split(r"\n\s*\n", open(p, encoding="utf-8").read().strip()):
        ls = blk.strip().splitlines()
        m = re.search(r"(\d+):(\d+):(\d+)[,.](\d+) --> (\d+):(\d+):(\d+)[,.](\d+)", blk)
        if not m: continue
        g = [int(x) for x in m.groups()]
        cues.append((g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000, g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000, " ".join(ls[2:] if len(ls) > 2 else ls[1:])))
    return cues


def script_text(S):
    """Everything the narration speaks, in order. Long-form: render_long voices each non-intro chapter title on its chapter card
    (flatten -> vsay) before that chapter's scenes, so it belongs in the ASR reference too."""
    if S.get("chapters"):
        out = []
        for ch in S["chapters"]:
            if not ch.get("intro") and ch.get("title"): out.append(ch["title"])
            out += [x.get("say", "") for x in ch.get("scenes", [])]
        return " ".join(out)
    return " ".join(x.get("say", "") for x in S.get("scenes", []))


# Listener per language (default: --model, beam 1). Whisper small mishears Hindi: asr-probe run 47530965293 read 5 voices / 2 engines
# at 19-22% CER with small and 10-13% with large-v3-turbo, so the instrument was the limit, not the narration. Thresholds unchanged.
ASR_LISTENER = {"hi": ("large-v3-turbo", 5)}
# asr-probe run 9, commit 182805ab (the whole hi narration in one file): whole-file decoding dropped passages, CER 29% (heard 4327 of 5453 chars);
# the same audio heard in pieces cut at pauses: CER 14.2%. Same thresholds, same audio; a missing passage still counts as missing.
ASR_CHUNKED = {"hi"}


def listener(lang, model_name):
    return ASR_LISTENER.get(lang, (model_name, 1)) if model_name == "small" else (model_name, 1)


def cut_points(x, sr, lo=18.0, hi=28.0):
    """Sample offsets that split a long track at its quietest 50 ms between lo and hi seconds: [0, ..., len(x)]."""
    f = int(sr * 0.05); pts = [0]
    while len(x) - pts[-1] > hi * sr:
        a = pts[-1] + int(lo * sr); b = pts[-1] + int(hi * sr)
        pts.append(min(range(a, b - f, f), key=lambda i: float((x[i:i + f] ** 2).sum())) + f // 2)
    return pts + [len(x)]


def asr_chunked(m, wav, language, beam):
    """Hear a long track piece by piece, cut in pauses: whole-file decoding can drop passages. Every sample is still heard once."""
    from faster_whisper.audio import decode_audio
    x = decode_audio(wav, sampling_rate=16000); pts = cut_points(x, 16000); out = []
    for a, b in zip(pts, pts[1:]):
        segs, _ = m.transcribe(x[a:b], language=language, word_timestamps=True, vad_filter=False, beam_size=beam, condition_on_previous_text=False)
        out += [(w.word.strip(), w.start + a / 16000.0, w.end + a / 16000.0) for s in segs for w in (s.words or [])]
    return out


def asr(path, lang, model_name):
    """faster-whisper on CPU. Returns list of (word, start, end) or None if not installed."""
    try: from faster_whisper import WhisperModel
    except Exception: return None
    with tempfile.TemporaryDirectory() as td:
        wav = os.path.join(td, "a.wav"); run(["ffmpeg", "-v", "error", "-y", "-i", path, "-vn", "-ac", "1", "-ar", "16000", wav])
        name, beam = listener(lang, model_name)
        m = WhisperModel(name, device="cpu", compute_type="int8")
        if lang in ASR_CHUNKED: return asr_chunked(m, wav, WHISPER_LANG.get(lang, lang), beam)
        segs, _ = m.transcribe(wav, language=WHISPER_LANG.get(lang, lang), word_timestamps=True, vad_filter=False, beam_size=beam)
        return [(w.word.strip(), w.start, w.end) for s in segs for w in (s.words or [])]


def sync_drift(cues, words):
    """Per cue: time of its first ASR-matched word minus cue start. SequenceMatcher on token streams (cue text vs ASR words)."""
    import difflib
    cw, owner = [], []
    for i, (_s, _e, t) in enumerate(cues):
        for tok in norm(t).split(): cw.append(tok); owner.append(i)
    aw = [(norm(w), s) for w, s, _e in words]; atok = [a for a, _ in aw]
    sm = difflib.SequenceMatcher(None, cw, atok, autojunk=False); first = {}
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            c = owner[blk.a + k]
            if c not in first: first[c] = aw[blk.b + k][1]
    return [first[i] - cues[i][0] for i in sorted(first)], len(first) / max(1, len(cues))


# Whisper without VAD stretches the LAST word it hears to the end of the audio piece when music follows (render long-hi run 48599621716:
# subtitles end at 450.0 s of 457.21 s, the 7 s end card is there, yet the tail measured 0.02 s: the transcript's last word "चैन" ran over the card).
# No narrated word lasts longer than this, so a word's end counts at most this far after its start. A real cut-off still fails: its
# words START near the end (and the subtitle cues end there too).
MAX_WORD_S = 1.5


def spoken_ends(cues, words):
    """End times of ASR words that count as speech for the ending check. Whisper (no VAD) invents words over the end card's music tail,
    so a word that starts >= 1 s after the last subtitle cue counts only if it belongs to a run of >= 3 words found in the subtitles.
    A word's end is taken as at most MAX_WORD_S after its start (Whisper stretches the last word over the end card)."""
    import difflib
    if not words: return []
    if not cues: return [min(x[2], x[1] + MAX_WORD_S) for x in words]
    last = max(c[1] for c in cues)
    cw = [tok for c in cues for tok in norm(c[2]).split()]; aw = [norm(w[0]) for w in words]
    hit = {b.b + k for b in difflib.SequenceMatcher(None, cw, aw, autojunk=False).get_matching_blocks() if b.size >= 3 for k in range(b.size)}
    return [min(w[2], w[1] + MAX_WORD_S) for i, w in enumerate(words) if w[1] < last + 1.0 or i in hit]


# ---------------------------------------------------------------- frames
def grab(path, t, out):
    run(["ffmpeg", "-v", "error", "-y", "-ss", "%.3f" % t, "-i", path, "-frames:v", "1", out])
    return out if os.path.exists(out) else None


def bright_count(im, box, thr=170):
    """Text-like (ink) pixels in box. Dark backgrounds: pixels >= thr (light ink), unchanged. Light backgrounds (box median luma >= 128:
    the light themes "paper"/"candy", or a white screenshot): pixels <= 255 - thr (dark ink). Counting bright pixels on a light theme flagged
    the background itself in every zone (rag.hi.v3 candy 37/40, rag.id.v3 paper 36/40 frames) although the layout was clean."""
    g = im.crop(box).convert("L")
    h = g.histogram(); tot = sum(h); acc = 0; med = 0
    for med, v in enumerate(h):
        acc += v
        if acc * 2 >= tot: break
    return sum(h[thr:]) if med < 128 else sum(h[:256 - thr])


def frame_checks(path, dur, w, h, n=40):
    from PIL import Image
    sx, sy = w / 1920.0, h / 1080.0
    portrait = h > w; k9 = w / 1080.0                              # 9:16 Shorts: render.py zones x1.5 (HUD 0-225, content 255-1500, subtitles 1545-1815)
    bad = []; margins = []; samples = []
    with tempfile.TemporaryDirectory() as td:
        for k in range(n):
            t = dur * (k + 0.5) / n; p = grab(path, t, os.path.join(td, "f%03d.png" % k))
            if not p: continue
            im = Image.open(p).convert("RGB"); samples.append(t); probs = []
            # safe-area: bright (text-like) pixels in the side gutters / bottom gutter -> text outside the 90 px margin
            gut = (int(40 * k9), int(1815 * k9)) if portrait else (110, int(1060 * sy)); gw = int(40 * k9) if portrait else int(52 * sx)
            for nm, box in (("left-gutter", (0, gut[0] if not portrait else int(225 * k9), gw, gut[1])), ("right-gutter", (w - gw, gut[0] if not portrait else int(225 * k9), w, gut[1]))):
                if bright_count(im, box) > 25: probs.append(nm)
            # gap between content zone (ends y880) and subtitle zone (starts y900), and below subtitles (>1040 .. progress bar 1066): must stay empty
            mx = int(60 * k9) if portrait else MX
            gaps = (("content/subtitle gap", (mx, int(1503 * k9), w - mx, int(1542 * k9))),) if portrait else (("content/subtitle gap", (MX, int(884 * sy), w - MX, int(897 * sy))), ("below subtitles", (MX, int(1046 * sy), w - MX, int(1062 * sy))))
            for nm, box in gaps:
                if bright_count(im, box) > 40: probs.append(nm)
            # HUD/content collision: bright text between HUD rule (y90) and content top (y130) beyond title bands
            if bright_count(im, (mx, int(228 * k9), w - mx, int(252 * k9)) if portrait else (MX, int(96 * sy), w - MX, int(124 * sy))) > 80: probs.append("hud/content gap")
            if probs: bad.append((round(t, 1), probs))
    return len(samples), bad


def brand_checks(path, dur, w, h):
    from PIL import Image
    out = {}
    with tempfile.TemporaryDirectory() as td:
        for nm, t in (("intro", 1.0), ("outro", max(0, dur - 1.0))):
            p = grab(path, t, os.path.join(td, nm + ".png"))
            if not p: out[nm] = None; continue
            im = Image.open(p).convert("RGB"); sx = w / 1920.0
            hud = im.crop((int(60 * w / 1080.0), int(30 * w / 1080.0), int(1020 * w / 1080.0), int(200 * w / 1080.0))) if h > w else im.crop((int(MX * sx), int(24 * sx), int(700 * sx), int(80 * sx)))
            yellow = sum(1 for px in _gd(hud) if px[0] > 190 and px[1] > 150 and px[2] < 130)   # series label colour (yellow) in the HUD
            lum = sum(_gd(im.convert("L").resize((64, 36)))) / (64 * 36)
            pb = _gd(im.crop((0, h - 6, w, h - 2))); cy = sum(1 for px in pb if px[2] > 150 and px[0] < 120) / max(1, len(pb))
            out[nm] = {"hud_brand_px": yellow, "mean_luma": round(lum, 1), "progress_fill": round(cy, 2)}
    return out


def thumb_checks(p):
    from PIL import Image, ImageStat
    im = Image.open(p).convert("RGB"); g = im.convert("L"); st = ImageStat.Stat(g)
    hist = g.resize((320, 180)).histogram(); tot = sum(hist)
    def pct(q):
        acc = 0
        for i, v in enumerate(hist):
            acc += v
            if acc >= tot * q: return i
    lo, hi = pct(0.05), pct(0.97)
    def rl(v): v /= 255.0; return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    cr = (rl(hi) + 0.05) / (rl(lo) + 0.05)
    bright = sum(hist[200:]) / tot
    return {"size": im.size, "contrast_ratio": round(cr, 1), "bright_share": round(bright, 3), "stdev": round(st.stddev[0], 1), "bytes": os.path.getsize(p)}


# ---------------------------------------------------------------- visual quality (per-scene frame analysis; Pillow only, no numpy)
SCENE_CUT, XFADE_SUM, XFADE_WIN = 0.1, 0.2, 0.6   # hard cut: one frame's scene score > 0.1; crossfade: scores summed over 0.6 s >= 0.2 (lower sums are zoom steps and in-scene animation)

def scene_times(path, dur):
    """Scene cut times via ffmpeg scene scores on a 480 px proxy; returns [(start, end)] segments. A crossfade spreads one cut over
    many small per-frame scores (HyperFrames transitions on dark slides: 0.02-0.05 each), so a window sum also counts as a cut."""
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-an", "-vf", "scale=480:-1,select='gte(scene,0)',metadata=print:key=lavfi.scene_score", "-f", "null", "-"])
    sc, t = [], None
    for ln in r.stderr.splitlines():
        m = re.search(r"pts_time:([\d.]+)", ln)
        if m: t = float(m.group(1)); continue
        m = re.search(r"scene_score=([\d.]+)", ln)
        if m and t is not None: sc.append((t, float(m.group(1))))
    return segs_from_scores(sc, dur)

def segs_from_scores(sc, dur):
    cuts = [0.0]; win = []
    for t, v in sc:
        win = [(a, b) for a, b in win if a > t - XFADE_WIN] + [(t, v)]
        if (v > SCENE_CUT or sum(b for _, b in win) >= XFADE_SUM) and t - cuts[-1] >= 0.8: cuts.append(t); win = []
    cuts.append(dur)
    return [(a, b) for a, b in zip(cuts, cuts[1:]) if b - a >= 0.8]


def sample_times(a, b, first=3.2, every=7.0, long_=9.0):
    """Sample times for one segment: a + min(first, 80%); segments longer than `long_` s also every `every` s after that
    (a missed crossfade or a long scene must not hide what is on screen later)."""
    ts = [a + min(first, (b - a) * 0.8)]
    if b - a > long_:
        while ts[-1] + every < b - 1.0: ts.append(ts[-1] + every)
    return ts


def _proj(mask, W, H):
    row = list(_gd(mask.resize((1, H), 2))); col = list(_gd(mask.resize((W, 1), 2)))    # BOX filter = ink fraction per row/col (0..255)
    return [v / 255.0 for v in row], [v / 255.0 for v in col]


def _runs(vals, thr, gap=0):
    out = []; start = None; last = None
    for i, v in enumerate(vals):
        if v >= thr:
            if start is None: start = i
            elif gap and last is not None and i - last > gap: out.append((start, last)); start = i
            last = i
    if start is not None: out.append((start, last))
    return out


ZONE_LONG, ZONE_SHORT = (90, 130, 1830, 880), (60, 255, 1020, 1500)   # content zone in 1920x1080 / 1080x1920 pixels (render_long / render.py 9:16: HUD above, subtitles below)

def zone_scale(w, h):
    """(scale to the zone's own pixel units, zone box). A 9:16 Shorts frame has its content zone elsewhere than the 16:9 long video."""
    return (w / 1080.0, ZONE_SHORT) if h > w else (w / 1920.0, ZONE_LONG)


def frame_visual(im, sx=1.0, zone=None):
    """Metrics of one 1080p-normalised frame. Content zone y130-880 x90-1830. Outline rows/cols (card borders) are separated from text ink."""
    from PIL import ImageFilter
    X0, Y0, X1, Y1 = [int(v * sx) for v in (zone or ZONE_LONG)]
    zone_box = zone
    zone = im.crop((X0, Y0, X1, Y1)).convert("RGB"); W, H = zone.size
    L = zone.convert("L"); ink = L.point(lambda v: 255 if v >= 140 else 0)
    row, col = _proj(ink, W, H)
    def _span(y):   # longest unbroken ink run of row y: a card border is one continuous line, a wide bold text line is many letters
        bs = ink.crop((0, y, W, y + 1)).tobytes(); best = cur = 0
        for v in bs:
            cur = cur + 1 if v else 0
            if cur > best: best = cur
        return best / float(W)
    long_rows = [i for i, v in enumerate(row) if v > 0.45 and _span(i) >= 0.30]; long_cols = [i for i, v in enumerate(col) if v > 0.30]
    box_rows = _runs([1 if v > 0.45 else 0 for v in row], 1); has_box = len(long_rows) >= 4
    lr_s, lc_s = set(long_rows), set(long_cols)
    rowt = [0 if i in lr_s else v for i, v in enumerate(row)]; colt = [0 if i in lc_s else v for i, v in enumerate(col)]
    rr = _runs(rowt, 0.004); cc = _runs(colt, 0.004)
    m = {"dots": False, "has_box": has_box}
    # chapter card = row of coloured progress dots at y740-752 (render_long s_chapter)
    dots = zone.crop((int(W * 0.25), max(0, int(740 * sx) - Y0), int(W * 0.75), min(H, int(752 * sx) - Y0)))
    sat = sum(1 for px in _gd(dots) if max(px) - min(px) > 90 and max(px) > 150)
    m["dots"] = sat > 300 * sx and zone_box is None   # chapter cards (dots row) exist in the long format only
    if not rr or not cc:
        m.update(tb=1.0, lr=1.0, contrast_l=(0, 0), text_h=0, text_w=0, fill=0.0, bslack=1.0, cx=0.5, cy=0.5, minline=99, maxline=0, sat=0.0, cells=0.0); return m
    t0, t1, c0, c1 = rr[0][0], rr[-1][1], cc[0][0], cc[-1][1]
    cont_t, cont_b = (long_rows[0], long_rows[-1]) if has_box else (0, H - 1)
    ch = max(1, cont_b - cont_t)
    lines = _runs(rowt, 0.004, gap=int(6 * sx))
    mg = []   # accents over capitals (À É Ấ) sit up to ~12 px above the letters: they belong to the line below, not a separate small line
    for r in lines:
        if mg and (mg[-1][1] - mg[-1][0] + 1) / sx < 24 and (r[1] - r[0] + 1) / sx >= 40 and (r[0] - mg[-1][1]) / sx <= 12: mg[-1] = (mg[-1][0], r[1])
        elif mg and (r[1] - r[0] + 1) / sx < 24 and (mg[-1][1] - mg[-1][0] + 1) / sx >= 40 and (r[0] - mg[-1][1]) / sx <= 12: mg[-1] = (mg[-1][0], r[1])   # dots below (Vietnamese ạ ệ ộ ụ) hang just under the line they belong to: not a separate small text line
        else: mg.append(r)
    lines = mg
    def _strokes(a, b):   # ink of the band is at most two narrow vertical strokes (a card's side borders / corner ticks between its top edge and the first text line), not letters
        cp = _proj(ink.crop((0, a, W, b + 1)), W, b - a + 1)[1]; cl = _runs(cp, 0.02, gap=1)
        return 0 < len(cl) <= 2 and all((e - s_ + 1) / sx <= 10 for s_, e in cl)
    hug = lambda a, b: any(i in lr_s for i in range(a - 3, b + 4)) or _strokes(a, b)   # a short run touching a card border row is the border's rounded corners (blurred by scaling/glow), never a text line
    lh = [(b - a + 1) / sx for a, b in lines if (b - a + 1) / sx >= 14 and not ((b - a + 1) / sx < 24 and hug(a, b))]   # runs < 14 px are borders/noise, not text
    mid = (cont_t + cont_b) // 2; top = sum(rowt[cont_t:mid]); bot = sum(rowt[mid:cont_b])
    lmass = sum(colt[:W // 2]); rmass = sum(colt[W // 2:])
    srt = sorted(_gd(L.resize((W // 8, H // 8)))); contrast_l = (srt[int(len(srt) * .99)] / 255.0, srt[len(srt) // 2] / 255.0)
    cells = ink.resize((24, 12), 2); cv = [v for v in _gd(cells)]
    sat_share = sum(1 for px in _gd(zone.resize((W // 8, H // 8))) if max(px) - min(px) > 110 and max(px) > 120) / float((W // 8) * (H // 8))
    # "ink" mass inside the container, excluding outline rows: how much of the container is occupied by text lines
    textrows = sum(1 for v in rowt[cont_t:cont_b] if v > 0.004)
    m.update(text_h=(t1 - t0) / sx, text_w=(c1 - c0) / sx, fill=textrows / ch, bslack=max(0.0, (cont_b - t1) / ch), tslack=max(0.0, (t0 - cont_t) / ch),
             cx=((c0 + c1) / 2) / W, cy=((t0 + t1) / 2 - cont_t) / ch, minline=min(lh) if lh else 99, maxline=max(lh) if lh else 0, sat=sat_share,
             cells=sum(1 for v in cv if v > 6) / 288.0, nlines=len(lines), cont_h=ch / sx,
             tb=(bot / top) if top > 0 else 1.0, lr=(min(lmass, rmass) / max(lmass, rmass)) if max(lmass, rmass) > 0 else 1.0, contrast_l=contrast_l)
    return m


SCENES = {}   # last segmentation (qc_scenes): segments + detector info, reused by the pacing/duplicate checks and the cut-list export

def scene_segments(path, dur):
    """ffmpeg scene-score splitter, augmented with PySceneDetect's AdaptiveDetector when installed (qc_scenes)."""
    segs = scene_times(path, dur); info = {"detector": "ffmpeg", "n": len(segs)}
    try:
        import qc_scenes
        segs, info = qc_scenes.cuts(path, dur, segs)
    except Exception as e: info["error"] = repr(e)
    SCENES.clear(); SCENES.update(path=path, segs=segs, info=info)
    return segs

def visual_checks(path, dur, w, h, max_scenes=60):
    from PIL import Image
    sx, zb = zone_scale(w, h); segs = scene_segments(path, dur)
    uniform = len(segs) < 12
    if uniform: segs = [(dur * i / 40.0, dur * (i + 1) / 40.0) for i in range(40)]
    rows = []
    with tempfile.TemporaryDirectory() as td:
        k = 0
        for a, b in segs[:max_scenes * 2]:
            for j, t in enumerate(sample_times(a, b)):
                k += 1; p = grab(path, t, os.path.join(td, "v%03d.png" % k))
                if not p: continue
                # fingerprint = coarse 8x4 ink layout, for the "no 3 identical layouts in a row" rule
                im = Image.open(p).convert("L").crop(tuple(int(v * sx) for v in zb)).point(lambda v: 255 if v >= 140 else 0).resize((8, 4), 2)
                fp = tuple(1 if v > 8 else 0 for v in _gd(im))
                if (j or uniform) and rows and rows[-1]["fp"] == fp: continue   # same layout as the previous sample of this segment (or, with no cuts detected, of the previous uniform slice) = the same scene still on screen, already measured
                m = frame_visual(Image.open(p).convert("RGB"), sx, zb if h > w else None); m["t"] = round(t, 1); m["seg"] = (round(a, 1), round(b, 1)); m["fp"] = fp; rows.append(m)
    return rows

def _gd(im):
    """Pixel sequence without the deprecated Image.getdata (Pillow >= 12.1 has get_flattened_data)."""
    f = getattr(im, "get_flattened_data", None)
    return f() if f else im.getdata()

def _hud(t):
    """Drop the 'n / m' chapter counter OCR reads in front of the HUD title (the slash is often read as l, i, I, 1 or |)."""
    return re.sub(r"^\s*\d{1,2}\s*[/\\il|I1!]?\s*\d{1,2}(?=\s|$)", "", t).strip()

# pacing: owner rule "no shot stands still; something visibly changes every 2-3 s"
PACE_FPS, PACE_W, PACE_H = 8, 96, 44          # analysis proxy of the content zone (HUD + subtitle band + progress bar cropped out)
PACE_PIX = 24                                  # grey-level change that counts a pixel as changed
PACE_BEAT = 0.06                               # >= 6% of the content zone changed vs the last beat's frame = a visual beat
PACE_MERGE = 0.6                               # change points closer than this belong to one beat (multi-frame reveal / transition)
PACE_CUT = 0.40                                # >= 40% changed between two consecutive proxy frames = hard cut
MAX_STATIC_OK, MAX_STATIC_CRIT, BEATS_MIN, BEATS_MAX = 3.5, 5.0, 20, 30

def add_cut(cuts, t, fps=None):
    """Append a hard cut at t unless the previous proxy frame was already one: a transition spread over 2 consecutive 8-fps
    frames (e.g. 41% then 42% at 35.5/35.625 s) is ONE cut, not a jerky pair."""
    if not cuts or t - cuts[-1] > 1.5 / float(fps or PACE_FPS): cuts.append(t)


def pacing(path, w, h):
    """Visual beats of the content zone (y 90-880 at 1080p, x 90-1830): an anchor frame is held until >= PACE_BEAT of the
    pixels differ from it, which marks a beat and resets the anchor, so slow drifts add up and tiny jitter does not.
    Returns dict(beats=[t...], static=[(start, length)...] sorted longest first, cuts=[t...], dur)."""
    sx, sy = w / 1920.0, h / 1080.0
    crop = "crop=%d:%d:%d:%d" % (int(1740 * sx) // 2 * 2, int(790 * sy) // 2 * 2, int(90 * sx), int(90 * sy))
    if h > w:                                                    # 9:16: the same content zone as frame_visual
        k = w / 1080.0; zx0, zy0, zx1, zy1 = ZONE_SHORT
        crop = "crop=%d:%d:%d:%d" % (int((zx1 - zx0) * k) // 2 * 2, int((zy1 - zy0) * k) // 2 * 2, int(zx0 * k), int(zy0 * k))
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-loglevel", "error", "-i", path, "-an", "-vf",
                        "%s,fps=%d,scale=%d:%d:flags=area,format=gray" % (crop, PACE_FPS, PACE_W, PACE_H), "-f", "rawvideo", "-"], capture_output=True)
    n = PACE_W * PACE_H; raw = r.stdout; fr = [raw[i:i + n] for i in range(0, len(raw) - n + 1, n)]
    if len(fr) < 2: return None
    def changed(a, b): return sum(1 for x, y in zip(a, b) if abs(x - y) > PACE_PIX) / float(n)
    beats, cuts, anchor, prev = [], [], fr[0], fr[0]
    for i, f in enumerate(fr[1:], 1):
        t = i / float(PACE_FPS)
        if changed(prev, f) >= PACE_CUT: add_cut(cuts, t)
        if changed(anchor, f) >= PACE_BEAT: beats.append(t); anchor = f
        prev = f
    dur = len(fr) / float(PACE_FPS); edges = [0.0] + beats + [dur]
    static = sorted(((round(a, 1), round(b - a, 1)) for a, b in zip(edges, edges[1:])), key=lambda x: -x[1])
    return {"beats": beats, "static": static, "cuts": cuts, "dur": dur}

def pace_checks(c, P, critical, fix, meas):
    mx = P["static"][0][1] if P["static"] else 0.0; long_ = [x for x in P["static"] if x[1] > MAX_STATIC_OK]
    ev = []                                     # one animated transition moves pixels over several proxy frames: count it once (0.6 s refractory)
    for t in P["beats"]:
        if not ev or t - ev[-1] >= PACE_MERGE: ev.append(t)
    bpm = len(ev) * 60.0 / max(1.0, P["dur"])
    jerky = [b for a, b in zip(P["cuts"], P["cuts"][1:]) if b - a < 1.0]
    meas.update({"max_static_s": mx, "beats_per_min": round(bpm, 1), "hard_cuts": len(P["cuts"]), "jerky_cuts": len(jerky)})
    c.add("longest still stretch <= %.1f s (critical > %.0f s)" % (MAX_STATIC_OK, MAX_STATIC_CRIT), 3, lin(mx, MAX_STATIC_OK, MAX_STATIC_CRIT), "max %.1f s" % mx)
    c.add("few still stretches > %.1f s" % MAX_STATIC_OK, 2, lin(len(long_), 0, 6), "%d stretches" % len(long_))
    c.add("visual beats %d-%d per minute" % (BEATS_MIN, BEATS_MAX), 2, lin(bpm, BEATS_MIN, BEATS_MIN / 2.0) if bpm < BEATS_MIN else lin(bpm, BEATS_MAX, BEATS_MAX * 1.5), "%.1f/min" % bpm)
    c.add("no back-to-back hard cuts < 1 s apart (jerky)", 1, lin(len(jerky), 0, 5), "%d" % len(jerky))
    if mx > MAX_STATIC_CRIT: critical.append("pacing: picture static %.1f s (> %.0f s) at t=%s" % (mx, MAX_STATIC_CRIT, [x[0] for x in P["static"] if x[1] > MAX_STATIC_CRIT][:8]))
    if long_: fix("pacing", "still > %.1f s at t=%s (start s, length s): add a beat every 2-3 s (reveal, highlight, zoom, counter)" % (MAX_STATIC_OK, sorted(long_)[:12]))
    if bpm < BEATS_MIN: fix("pacing", "only %.1f visual beats/min (target %d-%d)" % (bpm, BEATS_MIN, BEATS_MAX))
    if bpm > BEATS_MAX * 1.2: fix("pacing", "%.1f visual beats/min: too busy (target %d-%d)" % (bpm, BEATS_MIN, BEATS_MAX))
    if jerky: fix("pacing", "hard cuts < 1 s apart at t=%s: jerky, merge or hold" % [round(x, 1) for x in jerky[:10]])

def ocr_glyphs(path, dur, w, h, S, cues, n=10):
    """OCR (tesseract) of the HUD chapter title and the subtitle band vs the script/srt text. None if tesseract is missing."""
    import shutil
    if not shutil.which("tesseract"): return None
    from PIL import Image
    lang = (S or {}).get("lang", "en"); tl = TESS.get(lang, "eng"); sx = w / 1920.0
    portrait = h > w
    if portrait: sx = w / 1080.0
    titles = [norm(ch.get("title", "")) for ch in (S or {}).get("chapters", []) if not ch.get("intro")]
    out = []
    with tempfile.TemporaryDirectory() as td:
        for k in range(n):
            t = dur * (k + 0.5) / n; p = grab(path, t, os.path.join(td, "o%d.png" % k))
            if not p: continue
            im = Image.open(p).convert("L")
            def read(box, psm="7"):
                c = im.crop(tuple(int(v * sx) for v in box)); c = c.resize((c.width * 2, c.height * 2)); q = os.path.join(td, "c.png"); c.save(q)
                r = run(["tesseract", q, "stdout", "-l", tl, "--psm", psm]); return norm(r.stdout)
            cue = next((x for x in (cues or []) if x[0] <= t <= x[1]), None)
            if cue:
                got = read((60, 1545, 1020, 1815) if portrait else (90, 900, 1830, 1040), "6"); exp = norm(cue[2])
                if portrait and got and len(got.split()) < len(exp.split()):   # 9:16 karaoke shows the cue a few words at a time: compare with the words on screen (best window of the cue)
                    ew, g = exp.split(), len(got.split())
                    exp = min((" ".join(ew[i:i + m]) for m in (g, g + 1) for i in range(0, max(1, len(ew) - m + 1))), key=lambda x: edit_distance(x, got) / max(1, len(x)))
                if portrait and got:   # 9:16 non-karaoke scenes burn the scene's short `sub` label (the .srt holds the speech): that label is also a correct reading
                    for sb in (norm(x.get("sub", "").replace("*", "")) for x in (S or {}).get("scenes", []) if x.get("sub")):
                        if sb and edit_distance(sb, got) / max(1, len(sb)) < edit_distance(exp, got) / max(1, len(exp)): exp = sb
                out.append({"t": round(t, 1), "expected": exp, "got": got, "cer": edit_distance(exp, got) / max(1, len(exp))})
            hud = "" if portrait else read((900, 20, 1830, 76))   # the Shorts HUD carries no chapter title to compare
            if titles and hud:
                best = min(titles, key=lambda x: edit_distance(x, _hud(hud)) / max(1, len(x)))
                got = _hud(hud); out.append({"t": round(t, 1), "expected": best, "got": got, "cer": edit_distance(best, got) / max(1, len(best))})
    return out

def _fold(t):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c)).replace("đ", "d")

def ctc_words(mp4, lang, ref):
    """[(word, start, end)] by CTC forced alignment of the script on the video's audio, or None when the aligner/model is not available."""
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "render")); import align_ctc
        if not align_ctc.model_id(lang): return None
        with tempfile.TemporaryDirectory() as td:
            wav = os.path.join(td, "a.wav"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vn", "-ac", "1", "-ar", "16000", wav], check=True, capture_output=True)
            return align_ctc.word_times(wav, lang, ref)
    except Exception: return None


def token_check(ref, hyp_text):
    """Numbers and abbreviations of the script that the voice did not say (per token, one miss fails the line): digit groups must appear
    in what ASR heard (as the same digits, separators ignored), ALL-CAPS abbreviations as the word or its letters spelled out.
    A script with no digits/abbreviations has nothing to check. -> (checked, [missing tokens])"""
    digits = lambda t: [re.sub(r"[.,\u00a0\u202f ](?=\d)", "", x) for x in re.findall(r"\d+(?:[.,\u00a0\u202f ]\d{3})*(?:[.,]\d+)?", t or "")]
    abbr = [x for x in re.findall(r"\b[A-Z][A-Z0-9]{1,7}\b", ref or "") if not x.isdigit()]
    hyp_text = join_digits(hyp_text); ref = join_digits(ref)
    h = (hyp_text or "").lower(); hd = set(digits(hyp_text)); hf = re.sub(r"[^a-z0-9]", "", h)
    sd = digits(ref); flat = lambda xs: {x.replace(".", "").replace(",", "") for x in xs}
    extra = flat(hd) - flat(sd)                                      # numbers ASR heard that the script does not have
    miss = [d for d in sd if d.replace(".", "").replace(",", "") not in flat(hd) and extra]   # a number ASR wrote out as words proves nothing; a conflicting number does
    for a_ in dict.fromkeys(abbr):
        al = a_.lower()
        if al not in h and " ".join(al) not in h and al not in hf: miss.append(a_)
    return len(digits(ref)) + len(set(abbr)), miss


def script_vocab(S):
    """Every word the script puts on screen or says (NFC, lower) -> exact set + fold map (diacritics stripped -> exact forms)."""
    import unicodedata
    out = []
    def walk(v, k=""):
        if isinstance(v, str) and k not in ("v", "src", "color", "beats", "logo", "icon", "url"): out.append(v)
        elif isinstance(v, list): [walk(x, k) for x in v]
        elif isinstance(v, dict): [walk(x, kk) for kk, x in v.items()]
    walk({k: v for k, v in (S or {}).items() if k not in ("sources", "disclosure", "thumb")})
    ex = {unicodedata.normalize("NFC", w.lower()) for t in out for w in re.findall(r"[^\W\d_]+", t)}
    fm = {}
    for w in ex: fm.setdefault(_fold(w), set()).add(w)
    ex |= {re.sub(r"['’`´]", "'", unicodedata.normalize("NFC", m.lower())) for t in out for m in re.findall(r"[^\W\d_]+(?:['’`´][^\W\d_]+)+", t)}   # "doesn't" written by the script is not a stray glyph
    # words the script uses on their own (not only as a piece of an apostrophe word): "that's" puts "s" in ex, and then a possessive like
    # "model's" (a real screenshot's text, rag.en.v3 t=26.8) read as a stray-glyph join of two script words. A join counts only when both
    # sides are standalone script words (the Vietnamese "sổ'nháp" case this check exists for).
    fm[SOLO] = {unicodedata.normalize("NFC", w.lower()) for t in out for w in re.findall(r"[^\W\d_]+", re.sub(r"[^\W\d_]+(?:['’`´][^\W\d_]+)+", " ", t))}
    return ex, fm

SOLO = "\0solo"   # key in script_vocab's fold map: the standalone-word set (never a folded word)

ELISIONS = {"c", "d", "j", "l", "m", "n", "s", "t", "qu", "jusqu", "lorsqu", "puisqu", "quoiqu"}

def match_ocr(txt, ex, fm, t):
    """-> (ok count, [(t, ocr word, script word)] diacritic mismatches, [(t, joined)] stray-glyph joins)."""
    import unicodedata
    txt = unicodedata.normalize("NFC", txt.lower()); ok, bad, stray = 0, [], []
    for m in re.finditer(r"([^\W\d_]+)['’`´]([^\W\d_]+)", txt):
        solo = fm.get(SOLO, ex)
        if m.group(1) in ELISIONS: continue   # French elision ("d'inventer", rag.fr t=95.7) is grammar, not a stray glyph
        if m.group(1) in solo and m.group(2) in solo and re.sub(r"['’`´]", "'", m.group(0)) not in ex: stray.append((t, m.group(0)))
    for wd in re.findall(r"[^\W\d_]{3,}", txt):
        if wd in ex: ok += 1
        elif _fold(wd) in fm: bad.append((t, wd, sorted(fm[_fold(wd)])[0]))
    return ok, bad, stray

_GLYPH_FONTS = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "render", "assets", "fonts", f) for f in
                ("BeVietnamPro-Bold.ttf", "BeVietnamPro-ExtraBold.ttf", "IBMPlexMono-Bold.ttf")] + \
               ["/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"]
_GF = {}
def _gm(f, ch):
    from PIL import Image, ImageDraw
    im = Image.new("L", (80, 80)); ImageDraw.Draw(im).text((10, 10), ch, font=f, fill=255); return im.tobytes()
def glyphs_ok(word):
    """True when every character of `word` is a real glyph (not .notdef) in every renderer font present on this machine
    (the bundled Be Vietnam Pro / Plex Mono, plus the runner's Liberation/DejaVu fallbacks). Then the frame cannot show a wrong tone
    mark for it, and an OCR word that differs only in diacritics is a tesseract misread, not a font problem."""
    import unicodedata
    from PIL import ImageFont
    fonts = [p for p in _GLYPH_FONTS if os.path.exists(p)]
    if not fonts: return False
    for p in fonts:
        if p not in _GF: f = ImageFont.truetype(p, 40); _GF[p] = (f, _gm(f, "\U0010FFFF"))
        f, nd = _GF[p]
        for ch in unicodedata.normalize("NFC", word):
            if ch.isalpha() and _gm(f, ch) == nd: return False
    return True

def ocr_cards(path, dur, w, S, n=24, h=0):
    """OCR the card/content zone on n evenly spaced frames and compare every OCR word with the script's own words:
    exact match = ok; same letters but different diacritics/accents = glyph error; letter'letter joins of two script
    words = stray glyph. Words the script never uses are OCR noise and ignored. None if tesseract is missing."""
    import shutil, unicodedata
    if not shutil.which("tesseract") or not S: return None
    from PIL import Image
    tl = TESS.get(S.get("lang", "en"), "eng"); sx = w / 1920.0
    zone_ = (90, 90, 1830, 880)
    if h > w: sx, zone_ = w / 1080.0, ZONE_SHORT
    ex, fm = script_vocab(S); ok, bad, stray = 0, [], []
    with tempfile.TemporaryDirectory() as td:
        for k in range(n):
            t = dur * (k + 0.5) / n; p = grab(path, t, os.path.join(td, "c%d.png" % k))
            if not p: continue
            from PIL import ImageOps
            im = Image.open(p).convert("L").crop(tuple(int(v * sx) for v in zone_))
            im = ImageOps.invert(ImageOps.autocontrast(im.resize((im.width * 3, im.height * 3), Image.LANCZOS)))   # dark-on-light, 3x: tesseract's vie model reads tone marks best like this
            q = os.path.join(td, "z.png"); im.save(q)
            o, b_, s_ = match_ocr(run(["tesseract", q, "stdout", "-l", tl, "--psm", "11", "--oem", "1"]).stdout, ex, fm, round(t, 1)); ok += o; bad += b_; stray += s_
    # diacritic-only differences on words whose every glyph exists in the renderer fonts are OCR misreads: tolerated (kept for the log)
    misread = [b for b in bad if glyphs_ok(b[2])]; bad = [b for b in bad if not glyphs_ok(b[2])]
    return {"ok": ok + len(misread), "bad": bad, "stray": stray, "misread": misread, "fidelity": (ok + len(misread)) / float(max(1, ok + len(misread) + len(bad)))}

# ---------------------------------------------------------------- main evaluation
def evaluate(mp4, script=None, srt=None, thumb=None, words_file=None, model="small", do_asr=True, short=False, threshold=THRESHOLD, frames=40):
    S = json.load(open(script, encoding="utf-8")) if script and os.path.exists(script) else None
    lang = (S or {}).get("lang") or (os.path.basename(mp4).split(".")[-2] if mp4.count(".") >= 2 else "en")
    info = probe(mp4); fmt = info.get("format", {}); dur = float(fmt.get("duration", 0) or 0)
    v = next((s for s in info.get("streams", []) if s["codec_type"] == "video"), {}); a = next((s for s in info.get("streams", []) if s["codec_type"] == "audio"), {})
    w, h = int(v.get("width", 0)), int(v.get("height", 0)); exp = (1080, 1920) if short else (1920, 1080)
    num, den = (v.get("r_frame_rate", "0/1").split("/") + ["1"])[:2]; fps = float(num) / max(1.0, float(den))
    crit = {k: Crit(k) for k in WEIGHTS}; critical = []; fixes = []; meas = {"duration": round(dur, 2), "lang": lang}
    def fix(k, m): fixes.append("[%s] %s" % (k, m))

    c = crit["technical"]
    c.add("resolution %dx%d" % exp, 3, 1 if (w, h) == exp else 0, "%dx%d" % (w, h))
    if (w, h) != exp: critical.append("resolution %dx%d != %dx%d" % (w, h, *exp))
    c.add("fps 24-30", 2, 1 if 23.9 <= fps <= 30.1 else 0, "%.2f" % fps)
    c.add("h264 + aac", 2, 1 if v.get("codec_name") == "h264" and a.get("codec_name") == "aac" else 0, "%s/%s" % (v.get("codec_name"), a.get("codec_name")))
    c.add("pix_fmt yuv420p (platform compatible)", 1, 1 if v.get("pix_fmt") == "yuv420p" else 0, v.get("pix_fmt", ""))
    est = None
    if S:
        words = len(langs.split(script_text(S))); est = words / {"vi": 165, "pt-BR": 160, "de": 140, "es": 160, "id": 145, "hi": 145, "ja": 145}.get(lang, 150) * 60
        dev = abs(dur - est) / max(1, est); meas["script_est_s"] = round(est)
        c.add("duration vs script estimate (+-25%)", 2, lin(dev, 0.25, 0.6), "%.0f s vs est %.0f s" % (dur, est))
    else: c.skip("duration vs script estimate", 2, "no --script")
    lo, hi = tuple(STD.load()["short" if short else "long"]["duration_s"])
    c.add("duration in %d-%d s" % (lo, hi), 2, 1 if lo <= dur <= hi else lin(abs(dur - (lo if dur < lo else hi)), 0, 60), "%.0f s" % dur)
    if not a: critical.append("no audio stream"); fix("technical", "mp4 has no audio stream")
    if not v: critical.append("no video stream")
    if not (lo <= dur <= hi): fix("technical", "duration %.0f s outside %d-%d s target" % (dur, lo, hi))

    # loudness / peaks
    c = crit["loudness"]; L = loudness(mp4) if a else None
    if L:
        meas.update(L); d = abs(L["lufs"] + 16)
        c.add("integrated loudness -16 LUFS +-1.5", 8, 1 if d <= 1.5 else lin(d, 1.5, 4.0), "%.1f LUFS" % L["lufs"])
        c.add("true peak <= -1.0 dBTP", 3, 1 if L["tp"] <= -1.0 else lin(L["tp"], -1.0, 0.5), "%.1f dBTP" % L["tp"])
        c.add("loudness range <= 14 LU", 1, lin(L["lra"], 14, 20), "%.1f LU" % L["lra"])
        if d > 3.0: critical.append("loudness %.1f LUFS is %.1f LU off -16" % (L["lufs"], d))
        if d > 1.5: fix("loudness", "integrated %.1f LUFS: re-run loudnorm I=-16 on the final mix (tts.py post-process)" % L["lufs"])
        if L["tp"] > -1.0: fix("loudness", "true peak %.1f dBTP > -1.0 (clipping risk): lower TP target" % L["tp"])
    else: c.skip("loudness", 12, "no audio")
    if L and L["tp"] > -1.5 and os.path.exists(os.path.splitext(mp4)[0] + ".sound.json"): fix("loudness", "mixed audio true peak %.1f dBTP > -1.5 (sound-design limit)" % L["tp"]); critical.append("mixed true peak %.1f dBTP > -1.5" % L["tp"])
    mc = mix_checks(mp4, dur) if a else None
    if mc:                                                       # --sound videos: music bed / ducking / SFX checks multiply the loudness criterion (never raise it)
        chk, mcrit, mfix, why, mm = mc; meas.update(mm); critical += mcrit; fixes += mfix
        if why: crit["loudness"].skip("audio mix checks", 0, why)
        for n_, f_, nt_ in chk: crit["loudness"].checks.append((n_, 0, max(0.0, min(1.0, f_)), nt_))   # weight 0: shown in the report, applied via mult
        if chk: crit["loudness"].mult = sum(f for _n, f, _t in chk) / len(chk) if all(f >= 0 for _n, f, _t in chk) else 0.0

    # silence + voice presence
    c = crit["silence"]; gaps = silences(mp4, dur) if a else []; long_ = [(round(s, 1), round(d, 1)) for s, d in gaps if d > 1.2]
    meas["silence_gaps_gt_1_2s"] = long_; sil_total = sum(d for _s, d in gaps)
    c.add("no silence gap > 1.2 s", 8, 1 if not long_ else lin(len(long_), 0, 6), "%d gap(s): %s" % (len(long_), long_[:8]))
    if long_: fix("silence", "%d silent gaps > 1.2 s at %s s (chapter cards / missing voice): add narration or shorten the card" % (len(long_), [g[0] for g in long_][:10]))
    speech_ratio = 1 - sil_total / dur if dur else 0; meas["speech_ratio"] = round(speech_ratio, 3)

    c = crit["voice_asr"]
    c.add("voice present (non-silent >= 70% of runtime)", 5, lin(speech_ratio, 0.70, 0.45), "%.0f%%" % (speech_ratio * 100))
    if speech_ratio < 0.45: critical.append("voice missing: only %.0f%% of the audio is above -42 dB" % (speech_ratio * 100))
    aw = None; asr_src = None
    if do_asr:
        try: aw = asr(mp4, lang, model); asr_src = "faster-whisper:" + listener(lang, model)[0] if aw is not None else None
        except Exception as e: meas["asr_error"] = repr(e)[:160]
    ref = script_text(S) if S else None
    if aw and ref:
        heard = " ".join(x[0] for x in aw); meas["asr_text"] = heard[:6000]; meas["asr_listener"] = asr_src   # what the listener actually wrote, so a CER can be read back
        hyp = norm(spoken_form(heard, lang)); rf = norm(spoken_form(ref, lang)); cer = edit_distance(rf, hyp) / max(1, len(rf)); meas["cer"] = round(cer, 4); ok = CER_OK.get(lang, 0.08)
        c.add("ASR-vs-script CER <= %.0f%% (%s)" % (ok * 100, lang), 13, lin(cer, ok, ok + 0.15), "CER %.1f%%" % (cer * 100))
        wpm = len(aw) / dur * 60; meas["asr_wpm"] = round(wpm)
        tk_n, tk_miss = token_check(ref, " ".join(x[0] for x in aw)); meas["token_checked"] = tk_n; meas["token_missing"] = tk_miss[:12]
        if tk_n:
            c.add("every number / abbreviation of the script is heard (one miss fails this line)", 3, 0 if tk_miss else 1, "%d/%d missing: %s" % (len(tk_miss), tk_n, tk_miss[:6]))
            if tk_miss: fix("voice_asr", "numbers/abbreviations not heard as written: %s: spell them out in `say` (vsay) or add a pronunciation" % tk_miss[:8])
        if cer > 0.25: critical.append("ASR CER %.0f%%: narration does not match the script (wrong/garbled voice?)" % (cer * 100))
        if cer > ok: fix("voice_asr", "CER %.1f%% > %.0f%%: listen for mispronounced terms; add phonetic spelling in `say` or switch voice" % (cer * 100, ok * 100))
    else: c.skip("ASR-vs-script CER", 13, "faster-whisper not installed" if do_asr and aw is None else ("no script" if not ref else "ASR disabled"))

    # subtitle sync
    c = crit["sync"]; cues = parse_srt(srt) if srt and os.path.exists(srt) else None
    wsrc = aw; meas["sync_source"] = "whisper (same family as the TTS timing: self-scored)" if aw else None
    if os.environ.get("QC_CTC") == "1" and ref and cues:          # independent measure: wav2vec2 CTC forced alignment of the script on the final audio
        cw = ctc_words(mp4, lang, ref)
        if cw: wsrc = cw; meas["sync_source"] = "ctc (render/align_ctc.py, independent of the TTS timing)"
    if not wsrc and words_file and os.path.exists(words_file): meas["sync_words_proxy"] = "words.json is script-aligned (not independent ASR): not scored"
    if cues and wsrc:
        dr, cov = sync_drift(cues, wsrc)
        if dr:
            ad = sorted(abs(x) for x in dr); med = statistics.median(ad); p90 = ad[int(0.9 * (len(ad) - 1))]
            meas.update({"sync_median_s": round(med, 2), "sync_p90_s": round(p90, 2), "sync_matched": round(cov, 2)})
            c.add("median subtitle drift <= 0.25 s", 5, lin(med, 0.25, 0.8), "%.2f s" % med)
            c.add("p90 drift <= 0.6 s", 4, lin(p90, 0.6, 1.6), "%.2f s" % p90)
            c.add("cues matched to speech >= 90%", 1, lin(cov, 0.9, 0.5) if cov < 0.9 else 1, "%.0f%%" % (cov * 100))
            if med > 0.25 or p90 > 0.6: fix("sync", "subtitle drift median %.2f s / p90 %.2f s: retime from word timestamps (TTS_WORDS=1) instead of per-character estimate" % (med, p90))
        else: c.skip("subtitle sync", 10, "no cue could be matched to speech")
    else: c.skip("subtitle sync", 10, "need .srt and ASR/words" if not cues else "no ASR words (install faster-whisper or pass --words)")

    # ending: the picture must go on >= TAIL_MIN s after the last spoken word (end card), never cut off
    ends = [x[1] for x in (cues or [])] + spoken_ends(cues, aw)
    if ends:
        tail = dur - max(ends); meas["tail_after_last_word_s"] = round(tail, 2)
        if tail < TAIL_MIN: critical.append("abrupt ending: only %.1f s after the last word (need >= %.0f s end card)" % (tail, TAIL_MIN)); fix("technical", "append the end card (render/outro.py) after the last word")
    else: critical.append("ending not verifiable: no subtitle/word timings to measure the tail")

    # frames: layout, black/frozen, brand
    c = crit["layout"]
    try:
        n, bad = frame_checks(mp4, dur, w, h, frames); meas["layout_frames"] = n; meas["layout_bad_frames"] = bad[:10]
        c.add("sampled frames free of text outside safe area / zone gaps", 14, 1 - len(bad) / max(1, n), "%d/%d frames flagged" % (len(bad), n))
        c.add("no frame collides in >10%% of samples", 4, 1 if len(bad) <= 0.1 * n else lin(len(bad) / n, 0.1, 0.4))
        if len(bad) > 0.25 * n: critical.append("layout: %d/%d sampled frames have text outside safe area/zone" % (len(bad), n))
        if bad: fix("layout", "text near/over safe-area or zone gaps at t=%s s (%s)" % ([b[0] for b in bad][:8], sorted({p for b in bad for p in b[1]})))
    except Exception as e: c.skip("frame layout", 18, "PIL/ffmpeg frame grab failed: %r" % e)

    # ---- visual quality: per-scene frame analysis (empty cards, balance, font size, contrast, layout variety, wow per chapter, glyphs via OCR)
    c = crit["visual"]
    try:
        vs = visual_checks(mp4, dur, w, h); cards = [m for m in vs if not m["dots"]]; n = max(1, len(cards))
        meas["visual_scenes"] = len(vs)
        sparse = [m for m in cards if m["fill"] < 0.36 and m["cells"] < 0.45]
        c.add("no mostly-empty scene (text fills >= 36%% of its card / >= 45%% of the grid; <= 5%% sparse)", 10, lin(len(sparse) / n, 0.05, 0.30), "%d/%d sparse at t=%s" % (len(sparse), len(cards), [m["t"] for m in sparse][:12]))
        if sparse: fix("visual", "%d/%d scenes are mostly empty cards (t=%s s): fill the card (bigger type, add a diagram/number/example) or merge scenes" % (len(sparse), len(cards), [m["t"] for m in sparse][:10]))
        if len(sparse) > 0.30 * n: critical.append("visual: %d/%d scenes are mostly empty" % (len(sparse), len(cards)))
        lop = [m for m in cards if (m["tb"] < 0.35 and m["fill"] > 0 and m["cont_h"] > 250) or m["lr"] < 0.30]
        c.add("balanced layout (top/bottom and left/right ink mass)", 4, lin(len(lop) / n, 0.05, 0.25), "%d/%d lopsided at t=%s" % (len(lop), len(cards), [m["t"] for m in lop][:10]))
        if lop: fix("visual", "lopsided scenes (content crammed in one half) at t=%s s" % [m["t"] for m in lop][:10])
        small = [m for m in cards if m["minline"] < 20]
        c.add("smallest text line >= 20 px (1080p)", 3, lin(len(small) / n, 0.0, 0.2), "%d scenes, min %s px" % (len(small), min([m["minline"] for m in cards] or [0])))
        if small: fix("visual", "text smaller than 20 px at t=%s s" % [m["t"] for m in small][:10])
        lowc = [m for m in cards if m["contrast_l"][1] > 0 and (m["contrast_l"][0] + 0.05) / (m["contrast_l"][1] + 0.05) < 3.0]
        c.add("text/background contrast", 1, 1 - len(lowc) / n)
        streak = 1; worst = 1; where = None
        for a, b in zip(cards, cards[1:]):
            streak = streak + 1 if sum(x != y for x, y in zip(a["fp"], b["fp"])) <= 1 else 1
            if streak > worst: worst, where = streak, b["t"]
        c.add("no 3 consecutive scenes with the same layout", 3, 1 if worst < 3 else lin(worst, 2, 5), "longest run %d (t=%s)" % (worst, where))
        if worst >= 3: fix("visual", "%d consecutive scenes share one layout near t=%s s: vary the visual type" % (worst, where))
        K = len([ch for ch in (S or {}).get("chapters", []) if not ch.get("intro")]) if S else 0
        if K and S:
            ws = [sum(len(x.get("say", "").split()) for x in ch["scenes"]) for ch in S["chapters"]]; tot = float(sum(ws) or 1); edges = [0.0]
            for x in ws: edges.append(edges[-1] + x / tot * dur)
            nowow = []
            for ci, ch in enumerate(S["chapters"]):
                if ch.get("intro"): continue
                fr = [m for m in vs if edges[ci] <= m["t"] < edges[ci + 1]]
                if fr and not any(m["maxline"] >= 150 or m["sat"] >= 0.045 for m in fr): nowow.append(ch.get("title", ci))
            c.add("each chapter has a 'wow' element (big number >= 150 px type, or diagram/meter colour)", 4, 1 - len(nowow) / K, "no wow in: %s" % nowow)
            if nowow: fix("visual", "chapters without a wow visual (big stat, animated diagram, meter): %s" % nowow)
        elif S and short:   # a Short is one chapter: it needs one wow visual somewhere (it has scenes, no chapters)
            ok = any(m["maxline"] >= 150 or m["sat"] >= 0.045 for m in vs)
            c.add("the Short has a 'wow' element (big number >= 150 px type, or diagram/meter colour)", 4, 1 if ok else 0, "" if ok else "none found")
            if not ok: fix("visual", "no wow visual (big stat >= 150 px, animated diagram, meter) anywhere in the Short")
        else: c.skip("wow per chapter", 4, "no --script")
        og = ocr_glyphs(mp4, dur, w, h, S, parse_srt(srt) if srt and os.path.exists(srt) else None)
        if og is None: c.skip("glyph/diacritic OCR of HUD + subtitles", 2, "tesseract not installed")
        else:
            bad_o = [x for x in og if x["cer"] > 0.2]; meas["ocr_checked"] = len(og)
            c.add("HUD/subtitle glyphs read back correctly (OCR CER <= 20%)", 2, 1 - len(bad_o) / max(1, len(og)), "%d/%d regions off" % (len(bad_o), len(og)))
            if bad_o: fix("visual", "OCR does not read the on-screen text (stray marks / broken diacritics, e.g. %s): fix font/glyph fallback" % [(x["t"], x["expected"][:30], x["got"][:30]) for x in bad_o][:3])
        oc = ocr_cards(mp4, dur, w, S, h=h)
        if oc is None: c.skip("on-screen card text matches the script (OCR)", 3, "tesseract not installed" if S else "no --script")
        else:
            meas["card_ocr"] = {"ok": oc["ok"], "bad": len(oc["bad"]), "stray": len(oc["stray"]), "fidelity": round(oc["fidelity"], 3), "ocr_misread_tolerated": oc.get("misread", [])[:8]}
            c.add("on-screen card text matches the script exactly (OCR, diacritics included)", 3, 0 if oc["stray"] else lin(oc["fidelity"], 0.95, 0.80), "%.0f%% of %d words" % (100 * oc["fidelity"], oc["ok"] + len(oc["bad"])))
            if oc["stray"] or (oc["ok"] + len(oc["bad"]) >= 15 and oc["fidelity"] < 0.85):
                critical.append("on-screen text differs from the script (OCR): %s" % (["stray glyph %r at t=%s" % (x[1], x[0]) for x in oc["stray"][:4]] + ["%r for %r at t=%s" % (b_, e_, t_) for t_, b_, e_ in oc["bad"][:4]]))
            elif oc["bad"]: fix("visual", "OCR read words with different diacritics than the script (check font glyphs): %s" % oc["bad"][:6])
    except Exception as e: c.skip("visual quality", 28, "frame analysis failed: %r" % e)

    c = crit["pacing"]
    try:
        P = pacing(mp4, w, h)
        if P: pace_checks(c, P, critical, fix, meas)
        else: c.skip("pacing", 8, "could not decode frames")
    except Exception as e: P = None; c.skip("pacing", 8, "pacing analysis failed: %r" % e)
    try:   # scene list (PySceneDetect + ffmpeg): beat gaps, repeated and frozen scenes, cut list for the Shorts cutter (report only, no score)
        import qc_scenes
        segs = SCENES.get("segs") if SCENES.get("path") == mp4 else None
        if segs is None: segs = scene_segments(mp4, dur)
        beats = (P or {}).get("beats", []); hs = qc_scenes.hashes(mp4, segs, w)
        dups = qc_scenes.duplicates(hs); frz = qc_scenes.frozen(segs, beats)
        meas["scenes"] = dict(SCENES.get("info", {}), beats=qc_scenes.beat_stats(beats, dur), duplicates=dups[:8], frozen=frz[:8])
        SCENES.update(hashes=hs, beats=beats)
        if dups: fix("visual", "repeated scene (same picture) at %s s: change the visual or merge" % [(segs[i][0], segs[j][0]) for i, j, _d in dups[:5]])
        if frz: fix("pacing", "frozen scene (no visual beat) at %s s: add a reveal/highlight every 2-3 s" % [(round(a, 1), round(b - a, 1)) for a, b in frz[:6]])
    except Exception as e: meas["scenes"] = {"error": repr(e)}

    c = crit["frames"]
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", mp4, "-an", "-vf", "blackdetect=d=0.4:pix_th=0.12,freezedetect=n=-48dB:d=14", "-f", "null", "-"])
    blacks = [(float(s), float(d)) for s, d in re.findall(r"black_start:([\d.]+) black_end:[\d.]+ black_duration:([\d.]+)", r.stderr)]
    frozen = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", r.stderr)]
    meas["black"] = blacks[:6]; meas["frozen_s"] = frozen[:6]
    c.add("no black segment >= 0.4 s", 5, 1 if not blacks else lin(sum(d for _s, d in blacks), 0, 3), "%s" % blacks[:4])
    c.add("no frozen picture >= 14 s", 3, 1 if not frozen else lin(len(frozen), 0, 3), "%s" % frozen[:4])
    if sum(d for _s, d in blacks) > 2: critical.append("black frames total %.1f s" % sum(d for _s, d in blacks))
    if blacks: fix("frames", "black segments at %s s" % [round(b[0], 1) for b in blacks[:6]])
    if frozen: fix("frames", "picture frozen > 14 s (%s): add a visual beat" % frozen[:4])

    c = crit["brand"]
    try:
        b = brand_checks(mp4, dur, w, h); meas["brand"] = b
        i, o = b.get("intro"), b.get("outro")
        c.add("intro frame (t=1 s) shows series brand in HUD", 3, 1 if i and i["hud_brand_px"] > 150 else 0, str(i))
        c.add("outro frame (last second) shows series brand", 2, 1 if o and o["hud_brand_px"] > 150 else 0, str(o))
        c.add("not black at start/end", 1, 1 if i and o and i["mean_luma"] > 6 and o["mean_luma"] > 6 else 0)
        c.add("progress bar complete at the end", 2, 1 if o and o["progress_fill"] > 0.9 else lin(o["progress_fill"] if o else 0, 0.9, 0.5))
        if not (i and i["hud_brand_px"] > 150): fix("brand", "no brand label in the intro HUD")
        if not (o and o["hud_brand_px"] > 150): fix("brand", "outro has no brand label/end card: add a closing brand + subscribe card")
    except Exception as e: c.skip("brand", 8, repr(e))

    c = crit["thumbnail"]
    tp = thumb or (re.sub(r"\.mp4$", ".thumb.png", mp4))
    if os.path.exists(tp):
        t = thumb_checks(tp); meas["thumb"] = t
        c.add("1280x720", 2, 1 if t["size"] == (1280, 720) else 0, str(t["size"]))
        c.add("contrast ratio (95th vs 5th luminance pct) >= 7", 4, lin(t["contrast_ratio"], 7, 3), "%.1f" % t["contrast_ratio"])
        c.add("text-bright area 4-40% of pixels", 1, 1 if 0.04 <= t["bright_share"] <= 0.4 else 0.3, "%.1f%%" % (t["bright_share"] * 100))
        c.add("file < 2 MB", 1, 1 if t["bytes"] < 2e6 else 0)
        if t["contrast_ratio"] < 7: fix("thumbnail", "contrast %.1f < 7: stronger text/background separation" % t["contrast_ratio"])
    else:
        c.skip("thumbnail", 8, "no thumb.png"); critical.append("thumbnail missing (%s)" % tp)

    per = {k: {"score": round(cr.score(), 2), "max": WEIGHTS[k], "checks": [{"name": n, "weight": w_, "fraction": round(f, 2), "note": nt} for n, w_, f, nt in cr.checks],
               "skipped": [{"name": n, "reason": why} for n, _w, why in cr.skipped]} for k, cr in crit.items()}
    total = sum(x["score"] for x in per.values()); skipped = [("%s: %s" % (k, s["name"]), s["reason"]) for k, x in per.items() for s in x["skipped"]]
    incomplete = bool(skipped)
    status = "pass" if total >= threshold and not critical and not incomplete else "qc_failed"
    if incomplete: fix("run", "incomplete: %s (publish requires a complete post-render QC run)" % "; ".join("%s (%s)" % s for s in skipped))
    return {"file": mp4, "gate": "post", "lang": lang, "score": round(total, 1), "threshold": threshold, "criteria": per, "critical": critical, "fixes": fixes,
            "measurements": meas, "incomplete": incomplete, "skipped": skipped, "status": status}


def main(argv):
    o = {"script": None, "srt": None, "thumb": None, "words": None, "json": None, "cuts_json": None, "model": "small", "thr": THRESHOLD, "asr": True, "short": False, "allow_incomplete": False}
    files = []; i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("--script", "--srt", "--thumb", "--words", "--json", "--cuts-json", "--asr-model", "--threshold"):
            k = {"--asr-model": "model", "--threshold": "thr", "--cuts-json": "cuts_json"}.get(a, a[2:]); o[k] = float(argv[i + 1]) if a == "--threshold" else argv[i + 1]; i += 1
        elif a == "--no-asr": o["asr"] = False
        elif a == "--short": o["short"] = True
        elif a == "--allow-incomplete": o["allow_incomplete"] = True
        else: files.append(a)
        i += 1
    if len(files) != 1: print(__doc__); return 2
    mp4 = files[0]; base = re.sub(r"\.mp4$", "", mp4)
    slug_lang = os.path.basename(base)
    o["script"] = o["script"] or next((p for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "render", "long", slug_lang + ".json"),) if os.path.exists(p)), None)
    o["srt"] = o["srt"] or (base + ".srt"); o["words"] = o["words"] or (base + ".words.json")
    r = evaluate(mp4, o["script"], o["srt"], o["thumb"], o["words"], o["model"], o["asr"], o["short"], o["thr"])
    if o["allow_incomplete"] and r["incomplete"] and r["score"] >= o["thr"] and not r["critical"]: r["status"] = "pass"; r["fixes"].append("[run] passed ONLY because --allow-incomplete (debug)")
    print("%s  POST %.1f/100 (min %g) -> %s%s" % (os.path.basename(mp4), r["score"], o["thr"], r["status"].upper(), "  [INCOMPLETE]" if r["incomplete"] else ""))
    for k, v in r["criteria"].items(): print("   %-10s %5.1f / %d%s" % (k, v["score"], v["max"], ("   skipped: " + ", ".join(s["name"] for s in v["skipped"])) if v["skipped"] else ""))
    for x in r["critical"]: print("   CRITICAL:", x)
    for x in r["fixes"]: print("   fix:", x)
    if o["json"]: json.dump(r, open(o["json"], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    cj = o.get("cuts_json") or (os.path.join(os.path.dirname(os.path.abspath(o["json"])), "cuts-" + slug_lang + ".json") if o["json"] else None)
    if cj and SCENES.get("segs"):
        try:
            import qc_scenes; qc_scenes.export(cj, mp4, SCENES["segs"], SCENES.get("info", {}), SCENES.get("hashes"), SCENES.get("beats"))
        except Exception as e: print("   cut list export failed: %r" % e)
    sm = os.environ.get("GITHUB_STEP_SUMMARY")
    if sm:
        with open(sm, "a", encoding="utf-8") as fh:
            fh.write("**QC post `%s` %.1f/100 (min %g) %s%s** — %s\n\n" % (os.path.basename(mp4), r["score"], o["thr"], r["status"].upper(), " [INCOMPLETE]" if r["incomplete"] else "", " · ".join("%s %.1f/%d" % (k, v["score"], v["max"]) for k, v in r["criteria"].items())))
            fh.write("%s\n\n" % ("\n".join("- " + x for x in (["CRITICAL: " + c for c in r["critical"]] + r["fixes"])[:30])))
    return 0 if r["status"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
