#!/usr/bin/env python3
"""TTS abstraction for AutoViral. Providers (each returns a raw audio file; failures fall through the chain):
  elevenlabs  premium (render.eleven()); monthly character budget guard (ONE global counter, fail-closed)
  edge        NOT a default: unofficial Microsoft endpoint with no licence grant; only when a script/CLI names it
  kokoro      FREE local, Kokoro-82M (en/fr/pt-BR; NO de/vi)            pip: kokoro soundfile torch(cpu) + apt espeak-ng
  piper       FREE local ONNX (vi/de/fr/en/pt-BR)                       pip: piper-tts (models auto-downloaded from huggingface)
  qwen3clone  FREE local, Qwen3-TTS 0.6B-Base clone of a fixed AI-designed ref clip (pt-BR/de/fr; RTF~4.5)
  qwen3       FREE local, Qwen3-TTS 0.6B (Apache-2.0; slow, RTF~6.4)    pip: qwen-tts
  vieneu      FREE local, VieNeu v3 Turbo (Vietnamese only, Apache-2.0) pip: vieneu
Script JSON switches: "tts": "auto" (default) | "elevenlabs" | any provider name;  "tts_tier": "hero"|"volume".
"auto" = ordered groups from env TTS_ORDER (default volume: "local"; hero: "elevenlabs,local"); group "local" = the per-language
chain in CHAINS (voice.json "providers" overrides). ElevenLabs is only ever used for hero tier / explicit "elevenlabs" and only within budget.
Post-processing (only when fmt is given, so render.py's own atempo is not doubled): ffmpeg atempo (voice.json tempo[fmt], lang_override) + loudnorm -16
for EVERY provider; raw audio is cached per sentence, retiming is free.  Silent/short output counts as failure (fail loud).

API:  synth(text, lang, provider="auto", cache_dir="out/audio-long", voice=None, fmt=None, tier="volume", strict=False) -> (path|None, provider_used)
      word_times(audio, lang, text) -> [(word,start,end)]  (faster-whisper + difflib, for karaoke when provider has no alignment)
      summary() -> text: providers used, chars, ElevenLabs chars this job + month
CLI:  tts.py --deps script.json | --budget | --sample <lang> [--text T] [--out DIR] [--fmt 9:16] [--fallback] | --words audio lang "text" | <provider> <lang> "text" out.mp3
Env:  TTS_CACHE_ONLY=1 (never synthesise; fail loud if audio missing), EL_MONTHLY_BUDGET (9000), TTS_ORDER, TTS_NO_ELEVENLABS=1 (sharded jobs), EDGE_RATE, EDGE_VOICE_<LANG>, KOKORO_VOICE_<LANG>, PIPER_MODELS (dir),
      EL_BUDGET_FILE.
"""
import asyncio, difflib, hashlib, json, os, re, subprocess, sys, time, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import langs

HERE = os.path.dirname(os.path.abspath(__file__))
EDGE_VOICES = {"en": "en-US-AndrewNeural", "pt-BR": "pt-BR-AntonioNeural", "de": "de-DE-ConradNeural",
               "fr": "fr-FR-HenriNeural", "vi": "vi-VN-NamMinhNeural",
               "es": "es-MX-JorgeNeural", "id": "id-ID-ArdiNeural", "hi": "hi-IN-MadhurNeural", "ja": "ja-JP-KeitaNeural"}
KOKORO = {"en": ("a", "am_puck"), "pt-BR": ("p", "pm_alex"), "fr": ("f", "ff_siwis"),     # lang_code, voice
          "es": ("e", "em_alex"), "hi": ("h", "hm_omega"), "ja": ("j", "jf_alpha"), "it": ("i", "im_nicola")}   # Apache-2.0 weights; these three voices have no CC BY source listed
SUPERTONIC = {"id": "M1", "ko": "M1", "ru": "M1", "tr": "M1", "ar": "M1"}   # ko/ru/tr/ar: Listen-audio proposal, owner has not approved yet   # Supertonic 3 (OpenRAIL-M: commercial use ok, the video MUST say the voice is machine generated)
NO_EDGE = set(langs.NEW)   # edge-tts has no clear commercial licence: never a fallback for the new channels
# Licences read from the piper-voices MODEL_CARD files, 2026-12-06. Removed: en_US-ryan-high (data CC BY-NC-SA 4.0) and
# de_DE-thorsten-high (data CC0 but finetuned from lessac, research licence only). vais1000 (vi) and siwis (fr) are CC BY 4.0: they need a
# credit that nothing adds automatically, so they are out of the default chains and may only be used by naming "piper" and crediting.
PIPER = {"vi": "vi_VN-vais1000-medium", "fr": "fr_FR-siwis-medium", "pt-BR": "pt_BR-faber-medium"}   # faber: CC0
QWEN_LANG = {"en": "English", "pt-BR": "Portuguese", "de": "German", "fr": "French"}
# owner's choice: vi VieNeu | en Kokoro am_puck (backup Qwen3) | pt-BR Kokoro pm_alex | fr Kokoro ff_siwis (backup Piper) | de Qwen3 (backup Piper thorsten)
# v2 (owner): pt-BR/de/fr = Qwen3 "design once -> ref clip -> clone" (qwen3clone), en = Kokoro am_puck, vi = VieNeu Hải Đăng
CHAINS = {"vi": ["vieneu"], "en": ["kokoro", "qwen3"], "pt-BR": ["qwen3clone", "piper"], "fr": ["qwen3clone"], "de": ["qwen3clone"],
          "es": ["kokoro"], "id": ["supertonic"], "hi": ["kokoro"], "ja": ["kokoro"],
          "it": ["kokoro"], "ko": ["supertonic"], "ru": ["supertonic"], "tr": ["supertonic"], "ar": ["supertonic"]}
REF_DIR = os.path.join(HERE, "..", "assets", "voice-refs")      # design2_{en,pt,de,fr}_ref.wav : AI-designed voice (VoiceDesign, seed 1234), NOT a real person
D2_REF = {   # transcript of each ref clip (must match the clip) - copied from render/voice_lab/lab.py D2_REF
    "pt-BR": "Fala, pessoal, bem-vindos de volta! Hoje eu vou mostrar um truque simples que deixa o seu assistente de IA muito mais \u00fatil.",
    "de": "Hallo zusammen, willkommen zur\u00fcck! Heute zeige ich euch einen einfachen Trick, der euren KI-Assistenten viel n\u00fctzlicher macht.",
    "fr": "Salut tout le monde, bienvenue ! Aujourd'hui, je vous montre une astuce simple qui rend votre assistant IA bien plus utile."}
CLONE_LANG = {"pt-BR": "Portuguese", "de": "German", "fr": "French"}

DEAD = set()   # providers whose package is missing in this job (skipped for the rest of the run)
BANNED_VOICES = {"thiện minh", "thien minh"}   # owner rejected VieNeu "Thiện Minh": never use, not even as fallback
STATS = {"calls": {}, "chars": {}, "fallbacks": []}

# ---------------------------------------------------------------- ElevenLabs monthly budget (one global counter)
def _month(): return time.strftime("%Y-%m")
def _budget_path(cache_dir=None):
    return os.environ.get("EL_BUDGET_FILE") or os.path.join(HERE, "..", "out", "el-budget", _month() + ".json")
def el_used(cache_dir=None):
    """Missing file = 0; unreadable/corrupt = FAIL CLOSED (limit treated as reached)."""
    p = _budget_path()
    if not os.path.exists(p): return 0
    try: return int(json.load(open(p))["used"])
    except Exception: return 10 ** 9
def _el_add(cache_dir, n):
    p = _budget_path(); os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump({"used": el_used() + n}, open(p + ".tmp", "w")); os.replace(p + ".tmp", p)
def el_limit(): return int(os.environ.get("EL_MONTHLY_BUDGET", "9000"))

# ---------------------------------------------------------------- helpers
def _cfg():
    try: return json.load(open(os.path.join(HERE, "voice.json")))
    except Exception: return {}
def _key(*a): return hashlib.sha1("|".join(str(x) for x in a).encode()).hexdigest()[:16]
def sh(*a, **k): return subprocess.run(a, check=True, capture_output=True, text=True, **k)
def duration(path):
    try: return float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path).stdout)
    except Exception: return 0.0
def audible(path):
    """False for missing/too-short/silent audio (volumedetect max > -50 dB)."""
    if not os.path.exists(path) or duration(path) < 0.3: return False
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"max_volume: (-?[\d.]+) dB", r.stderr)
    return bool(m) and float(m.group(1)) > -50
def _to_mp3(src, dst):
    sh("ffmpeg", "-v", "error", "-y", "-i", src, "-ar", "44100", "-ac", "1", "-b:a", "128k", dst)
def _concat(wavs, dst):
    lst = dst + ".txt"; open(lst, "w").write("".join(f"file '{os.path.abspath(w)}'\n" for w in wavs))
    sh("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", dst); os.remove(lst)
def _chunks(text, n=240):
    out, cur = [], ""
    for s in re.split(langs.SENT_SPLIT, text.strip()):
        if cur and len(cur) + len(s) + 1 > n: out.append(cur); cur = s
        else: cur = (cur + " " + s).strip()
    return out + ([cur] if cur else [])
def tempo_for(lang, fmt):
    c = _cfg(); t = (c.get("lang_override") or {}).get(lang) or (c.get("tempo") or {}).get(fmt) or 1.0
    return max(0.5, min(2.0, float(t)))
def finalize(raw, lang, fmt, cache_dir):
    """atempo + loudnorm(-16) for every provider -> cached mp3; raw stays untouched (retime for free)."""
    t = tempo_for(lang, fmt); c = _cfg().get("loudnorm") or {}
    ln = f"loudnorm=I={c.get('I', -16)}:TP={c.get('TP', -1.5)}:LRA={c.get('LRA', 11)}"
    out = os.path.join(cache_dir, "final", _key(raw, t, ln + ":2pass") + ".mp3"); os.makedirs(os.path.dirname(out), exist_ok=True)
    if not os.path.exists(out):
        import loud
        af = loud.filter_chain(["-i", raw], f"atempo={t:.3f}", c.get("I", -16), c.get("TP", -1.5), c.get("LRA", 11))   # two passes: measured, then linear gain
        sh("ffmpeg", "-v", "error", "-y", "-i", raw, "-af", af, "-ar", "44100", "-ac", "1", "-b:a", "128k", out)
    return out

# ---------------------------------------------------------------- providers: fn(text, lang, dest_mp3, voice) -> bool
def _edge(text, lang, dest, voice=None):
    import edge_tts
    v = voice or os.environ.get("EDGE_VOICE_" + lang.upper().replace("-", "_")) or EDGE_VOICES[lang]; rate = os.environ.get("EDGE_RATE", "+0%")
    async def go(): await edge_tts.Communicate(text, v, rate=rate).save(dest + ".part")
    last = None
    for a in range(4):
        try:
            asyncio.run(go())
            if os.path.getsize(dest + ".part") > 1000: os.replace(dest + ".part", dest); return True
        except Exception as e: last = e
        time.sleep(2 + 2 * a)
    print("[tts] edge-tts failed:", repr(last)[:200]); return False

def _eleven(text, lang, dest, voice=None):
    if os.environ.get("TTS_NO_ELEVENLABS") == "1": return False
    if el_used() + len(text) > el_limit():
        print(f"[tts] ElevenLabs budget {el_used()}/{el_limit()} would be exceeded -> skipped"); return False
    sys.path.insert(0, HERE); import render   # read-only reuse of render.eleven(); silent no-op on failure
    render.eleven(text, lang, dest)
    if os.path.exists(dest): _el_add(None, len(text)); STATS["chars"]["elevenlabs"] = STATS["chars"].get("elevenlabs", 0) + len(text); return True
    return False

def _wav24(src, dst, trim=False):
    """-> 24 kHz mono pcm wav; trim=True: silenceremove -45 dB at both ends keeping 0.05 s."""
    f = "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse" if trim else "anull"
    sh("ffmpeg", "-v", "error", "-y", "-i", src, "-af", f, "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", dst)
def _gap(sec, dst):
    sh("ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", f"{sec:.2f}", "-c:a", "pcm_s16le", dst)
def _join(parts, dest):
    """parts = [wav, gap_seconds_after, ...] -> mp3 (concat demuxer; all parts 24 kHz mono pcm)."""
    seq = []
    for i, (w, g) in enumerate(parts):
        seq.append(w)
        if g and i < len(parts) - 1:
            gp = f"{dest}.gap{i}.wav"; _gap(g, gp); seq.append(gp)
    _concat(seq, dest + ".cat.wav"); _to_mp3(dest + ".cat.wav", dest)
    for f in seq + [dest + ".cat.wav"]:
        if os.path.exists(f): os.remove(f)
def _sentences(text):
    """[(sentence, pause_after_seconds)]: 0.25 between sentences, 0.45 after ? : ... …, 0.6 between paragraphs (blank/newline)."""
    out = []
    paras = [p for p in re.split(r"\n+", text.strip()) if p.strip()]
    for pi, para in enumerate(paras):
        ss = [x for x in re.split(langs.SENT_SPLIT, para.strip()) if x]
        for si, sn in enumerate(ss):
            last = si == len(ss) - 1
            gap = 0.6 if (last and pi < len(paras) - 1) else (0.45 if re.search(r"(\?|:|\.\.\.|…)[\"')\]]*$", sn) else 0.25)
            out.append((sn, gap))
    return out

_KP = {}
def _kokoro(text, lang, dest, voice=None):
    """Kokoro speed 1.0 (never per-sentence speed). Each sentence separately: it carries ~0.9 s silence -> trim, then deliberate pauses."""
    if lang not in KOKORO: return False
    import numpy as np, soundfile as sf
    from kokoro import KPipeline
    code, v = KOKORO[lang]; v = voice or os.environ.get("KOKORO_VOICE_" + lang.upper().replace("-", "_")) or v
    pipe = _KP.get(code) or KPipeline(lang_code=code); _KP[code] = pipe; parts = []
    for i, (sn, gap) in enumerate(_sentences(text)):
        a = [np.asarray(x) for _, _, x in pipe(sn, voice=v, speed=1.0) if x is not None]
        if not a: continue
        raw = f"{dest}.r{i}.wav"; sf.write(raw, np.concatenate(a), 24000); tw_ = f"{dest}.t{i}.wav"; _wav24(raw, tw_, trim=True); os.remove(raw)
        parts.append((tw_, gap))
    if not parts: return False
    _join(parts, dest); return True

def _piper_model(voice):
    code, name, q = voice.split("-"); fam = code.split("_")[0]; d = os.environ.get("PIPER_MODELS", os.path.join(HERE, "..", "piper_models")); os.makedirs(d, exist_ok=True)
    m = os.path.join(d, voice + ".onnx"); base = f"https://huggingface.co/rhasspy/piper-voices/resolve/main/{fam}/{code}/{name}/{q}/{voice}"
    import urllib.request
    for ext, dst in ((".onnx", m), (".onnx.json", m + ".json")):
        if not os.path.exists(dst): urllib.request.urlretrieve(base + ext, dst)
    return m
def _piper(text, lang, dest, voice=None):
    if lang not in PIPER: return False
    m = _piper_model(voice or PIPER[lang]); w = dest + ".wav"
    r = subprocess.run([sys.executable, "-m", "piper", "-m", m, "-f", w], input=text, text=True, capture_output=True)
    if not os.path.exists(w): print("[tts] piper failed:", (r.stderr or "")[-200:]); return False
    _to_mp3(w, dest); os.remove(w); return True

_QW = {}
def _qwen3(text, lang, dest, voice=None):
    if lang not in QWEN_LANG: return False
    import numpy as np, soundfile as sf, torch
    if "m" not in _QW:
        from qwen_tts import Qwen3TTSModel
        _QW["m"] = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice", device_map="cpu", dtype=torch.float32)
    w, sr = _QW["m"].generate_custom_voice(text=text, language=QWEN_LANG[lang], speaker=voice or "Ryan")
    a = np.asarray(w[0] if isinstance(w, (list, tuple)) else w).squeeze(); f = dest + ".wav"; sf.write(f, a, sr); _to_mp3(f, dest); os.remove(f); return True

_QC = {}
def _qwen3clone(text, lang, dest, voice=None):
    """Qwen3-TTS 0.6B-Base voice clone from ONE fixed AI-designed ref clip (consistent voice). One generate() per sentence, seed 1234+i, model + prompt loaded once per language."""
    if lang not in CLONE_LANG: return False
    import numpy as np, soundfile as sf, torch
    if "m" not in _QC:
        from qwen_tts import Qwen3TTSModel
        _QC["m"] = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-Base", device_map="cpu", dtype=torch.float32)
    if lang not in _QC:
        ref = os.path.join(REF_DIR, f"design2_{ {'pt-BR': 'pt'}.get(lang, lang) }_ref.wav")
        if not os.path.exists(ref): raise FileNotFoundError("missing voice ref clip " + ref)
        _QC[lang] = _QC["m"].create_voice_clone_prompt(ref_audio=ref, ref_text=D2_REF[lang])
    parts = []
    for i, (sn, _) in enumerate(_sentences(text), 1):
        torch.manual_seed(1234 + i)
        w, sr = _QC["m"].generate_voice_clone(text=sn, language=CLONE_LANG[lang], voice_clone_prompt=_QC[lang])
        a = np.asarray(w[0] if isinstance(w, (list, tuple)) else w).squeeze(); raw = f"{dest}.{i}.raw.wav"; sf.write(raw, a, sr)
        w2 = f"{dest}.{i}.wav"; _wav24(raw, w2); os.remove(raw); parts.append((w2, 0.35))
    if not parts: return False
    _join(parts, dest); return True

_VN = {}
VIENEU_VOICE = "Hải Đăng"      # owner's pick (replaces default Minh Quân); override with env VIENEU_VOICE; "Thiện Minh" is banned
def _ascii(x): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", str(x).replace("đ", "d").replace("Đ", "D")).encode("ascii", "ignore").decode().lower())
def _vieneu(text, lang, dest, voice=None):
    """VieNeu v3 Turbo voice 'Hải Đăng', plain verbatim text (no respelling/hyphens/cue tags), temperature 0.7 (no top_k/repetition_penalty/phoneme_dict), chunks <=256 chars joined with 0.35 s."""
    if lang != "vi": return False
    want = voice or os.environ.get("VIENEU_VOICE") or VIENEU_VOICE
    if _ascii(want) in {_ascii(x) for x in BANNED_VOICES}: raise ValueError("VieNeu voice 'Thiện Minh' is banned by the owner")
    text = re.sub(r"\s*\[[^\]]{1,20}\]", "", text)
    from vieneu import Vieneu
    tts = _VN.get("m") or Vieneu(); _VN["m"] = tts
    if want not in _VN:   # preset list holds (label, id) pairs: match by accent-insensitive name, fall back to the raw name
        vs = [tuple(v) if isinstance(v, (list, tuple)) else (str(v), v) for v in tts.list_preset_voices()]
        _VN[want] = next((b for a, b in vs if _ascii(want) in (_ascii(a), _ascii(b)) or _ascii(want) in _ascii(a)), want)
    vid = _VN[want]; parts = []
    if _ascii(str(vid)) in {_ascii(x) for x in BANNED_VOICES}: raise ValueError("banned VieNeu voice resolved")
    for i, ch in enumerate(_chunks(text, 256)):
        a = tts.infer(text=ch, voice=vid, temperature=0.7); w = f"{dest}.{i}.raw.wav"; tts.save(a, w); w2 = f"{dest}.{i}.wav"; _wav24(w, w2); os.remove(w); parts.append((w2, 0.35))
    if not parts: return False
    _join(parts, dest); return True

_ST = {}
def _supertonic(text, lang, dest, voice=None):
    if lang not in SUPERTONIC: return False
    from supertonic import TTS
    t = _ST.get("m") or TTS(auto_download=True); _ST["m"] = t; parts = []
    style = t.get_voice_style(voice_name=voice or SUPERTONIC[lang])
    for i, (sn, gap) in enumerate(_sentences(text)):
        wav, _ = t.synthesize(sn.replace("\u061b", ","), voice_style=style, lang=lang)   # Arabic semicolon is not in the model's character set
        raw = f"{dest}.{i}.raw.wav"; t.save_audio(wav, raw); w = f"{dest}.{i}.wav"; _wav24(raw, w, trim=True); os.remove(raw); parts.append((w, gap))
    if not parts: return False
    _join(parts, dest); return True

PROV = {"supertonic": _supertonic, "elevenlabs": _eleven, "edge": _edge, "kokoro": _kokoro, "piper": _piper, "qwen3": _qwen3, "qwen3clone": _qwen3clone, "vieneu": _vieneu}
LOCAL = ("supertonic", "kokoro", "piper", "qwen3", "qwen3clone", "vieneu")

def _plan(provider, lang, tier, strict):
    """Ordered provider list for one sentence."""
    if provider not in ("auto", "elevenlabs"): return [provider]
    local = (_cfg().get("providers") or {}).get(lang) or CHAINS.get(lang, [])
    if provider == "elevenlabs": order = ["elevenlabs", "local"]
    else: order = [g.strip() for g in os.environ.get("TTS_ORDER", "elevenlabs,local" if tier == "hero" else "local").split(",")]
    if tier != "hero" and provider == "auto": order = [g for g in order if g != "elevenlabs"]
    out = []
    for g in order:
        out += local if g == "local" else [g]
    out = [p for i, p in enumerate(out) if p in PROV and p not in out[:i]]
    if lang in NO_EDGE: out = [p for p in out if p != "edge"]
    return out[:1] if strict else out

def synth(text, lang, provider="auto", cache_dir="out/audio-long", voice=None, fmt=None, tier="volume", strict=False):
    """-> (mp3 path | None, provider actually used). fmt ("16:9"/"9:16") enables atempo+loudnorm post-processing; None = raw (render.py compat)."""
    text = text.strip(); used = None; raw = None
    if os.environ.get("TTS_NORMALIZE") == "1":   # opt-in: spoken form of numbers/prices/dates/URLs (render/textnorm.py); off for video scripts (karaoke aligns the written words)
        import textnorm; text = textnorm.normalize(text, lang)
    for p in _plan(provider, lang, tier, strict):
        if p in DEAD: continue
        v = voice if (voice and p == provider) else None
        # cache key excludes nothing that changes the sound; one raw file per (provider, voice, text)
        path = os.path.join(cache_dir, p, _key(p, v or "", lang, os.environ.get("EL_MODEL", "") if p == "elevenlabs" else "", text) + ".mp3")
        if os.path.exists(path) and audible(path): raw, used = path, p; break
        if os.environ.get("TTS_CACHE_ONLY") == "1": STATS["fallbacks"].append(f"{p}: not in cache ({lang})"); continue     # render job: audio must come from the TTS jobs
        os.makedirs(os.path.dirname(path), exist_ok=True)
        try:
            ok = PROV[p](text, lang, path, v) and audible(path)
        except Exception as e:
            print(f"[tts] {p} error: {repr(e)[:200]}"); ok = False
            if isinstance(e, ImportError): DEAD.add(p)
        if ok:
            raw, used = path, p
            if p != "elevenlabs": STATS["chars"][p] = STATS["chars"].get(p, 0) + len(text)
            break
        if os.path.exists(path): os.remove(path)
        STATS["fallbacks"].append(f"{p}->next ({lang})")
    if not raw: return None, (provider if used is None else used)
    STATS["calls"][used] = STATS["calls"].get(used, 0) + 1
    return (finalize(raw, lang, fmt, cache_dir) if fmt else raw), used

def summary():
    c = STATS["calls"]; ch = STATS["chars"]
    lines = ["TTS providers used: " + (", ".join(f"{k}={v} sentences" for k, v in sorted(c.items())) or "none"),
             f"ElevenLabs chars this job: {ch.get('elevenlabs', 0)} (month {_month()}: {el_used()}/{el_limit()})"]
    if STATS["fallbacks"]: lines.append(f"fallbacks: {len(STATS['fallbacks'])} (e.g. {STATS['fallbacks'][0]})")
    return "\n".join(lines)

def write_summary():
    s = summary(); print(s); f = os.environ.get("GITHUB_STEP_SUMMARY")
    if f: open(f, "a").write("### TTS\n```\n" + s + "\n```\n")

# ---------------------------------------------------------------- word timestamps (karaoke for providers without alignment)
def _norm(s): return re.sub(r"[^\w\u0900-\u0963\u0971-\u097f]", "", unicodedata.normalize("NFC", s).lower())
def word_times(audio, lang, text, model="small"):
    """[(word, start, end)] for the script words: faster-whisper word_timestamps matched to the script with difflib; gaps interpolated.
    Opt-in ALIGN=ctc: wav2vec2 CTC forced alignment (render/align_ctc.py, Apache-2.0 model; needs transformers + torch), whisper on failure."""
    if os.environ.get("ALIGN") == "ctc":
        try:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import align_ctc
            if align_ctc.model_id(lang): return align_ctc.word_times(audio, lang, text)
        except Exception as e: print("ALIGN=ctc failed (%r), falling back to whisper" % e, file=sys.stderr)
    from faster_whisper import WhisperModel
    asr = WhisperModel(model, device="cpu", compute_type="int8")
    segs, _ = asr.transcribe(audio, language=lang.split("-")[0], word_timestamps=True, beam_size=1)
    hw = [(_norm(w.word), w.start, w.end) for s in segs for w in s.words]
    words = langs.split(text); a = [_norm(x) for x in words]; b = [h[0] for h in hw]; ts = [None] * len(words)
    if langs.has_cjk(text):   # tokens differ from whisper's: match character by character
        hc = [(ch, s, e) for w, s, e in hw for ch in w]; own = [i for i, w in enumerate(a) for _ in w]
        for m in difflib.SequenceMatcher(None, "".join(a), "".join(h[0] for h in hc), autojunk=False).get_matching_blocks():
            for k in range(m.size):
                i, (_, s, e) = own[m.a + k], hc[m.b + k]; ts[i] = (min(ts[i][0], s), max(ts[i][1], e)) if ts[i] else (s, e)
        b = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if b else ():
        if tag == "equal":
            for k in range(i2 - i1): ts[i1 + k] = (hw[j1 + k][1], hw[j1 + k][2])
    total = duration(audio)
    known = sorted(t[1] - t[0] for t in ts if t)
    wd = max(0.15, known[len(known) // 2]) if known else 0.3   # typical spoken word length in this clip
    for i in range(len(ts)):
        if ts[i] is None:
            pa = max([j for j in range(i) if ts[j]], default=None); nb = min([j for j in range(i + 1, len(ts)) if ts[j]], default=None)
            n_gap = sum(1 for j in range(len(ts)) if ts[j] is None and (pa is None or j > pa) and (nb is None or j < nb))
            # unmatched words before the first heard word are spoken just before it, not from 0.0 s (the clip's lead-in silence would open the caption early);
            # likewise unmatched words after the last heard word end a few word-lengths after it, not at the clip's tail
            lo = ts[pa][1] if pa is not None else (max(0.0, ts[nb][0] - n_gap * wd) if nb is not None else 0.0)
            hi = ts[nb][0] if nb is not None else (min(total, lo + n_gap * wd) if pa is not None else total)
            gap = [j for j in range(len(ts)) if ts[j] is None and (pa is None or j > pa) and (nb is None or j < nb)]
            st = (hi - lo) / len(gap); k = gap.index(i); ts[i] = (lo + k * st, lo + (k + 1) * st)
    return [(w, t[0], t[1]) for w, t in zip(words, ts)]

# ---------------------------------------------------------------- CLI
def deps(provider, lang, tier="volume"):
    """pip packages (+ whether CPU torch is needed) for a script's provider choice, used by workflows. Primary local provider + piper (light backup) + edge-tts."""
    ps = _plan(provider, lang, tier, False); pip = {"edge-tts"} if "edge" in ps else set(); torch = False
    local = [p for p in ps if p in LOCAL]
    for p in local[:1] + [x for x in local if x == "piper"]:
        if p == "kokoro": pip |= {"kokoro>=0.9.2", "soundfile", "numpy"}; torch = True
        if p == "piper": pip.add("piper-tts")
        if p == "supertonic": pip |= {"supertonic", "numpy", "soundfile"}
        if p == "kokoro" and lang == "ja": pip.add("misaki[ja]")
        if p in ("qwen3", "qwen3clone"): pip |= {"qwen-tts", "soundfile", "numpy", "torchaudio"}; torch = True
        if p == "vieneu": pip |= {"vieneu", "soundfile", "numpy"}; torch = True
    return sorted(pip), torch

def _sample(lang, text, outdir, fmt, strict=True):
    texts = [text] if text else json.load(open(os.path.join(HERE, "voice_lab", "texts.json"), encoding="utf-8"))[lang]
    os.environ["TTS_NO_ELEVENLABS"] = "1"; os.makedirs(outdir, exist_ok=True); fin = []
    for t in texts:
        p, used = synth(t, lang, "auto", os.path.join(outdir, "_cache"), fmt=fmt, strict=strict)    # strict: first local provider only, never a silent fallback
        if not p: sys.exit(f"ERROR: {lang}: primary provider failed for: {t[:50]}")
        fin.append(p); print(f"[{lang}] {used}: {t[:50]}")
    sil = os.path.join(outdir, "_gap.wav"); sh("ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", "0.35", sil)
    ws = []
    for i, p in enumerate(fin):
        w = os.path.join(outdir, f"_s{i}.wav"); sh("ffmpeg", "-v", "error", "-y", "-i", p, "-ar", "44100", "-ac", "1", w); ws += [w, sil]
    _concat(ws[:-1], os.path.join(outdir, "_all.wav")); out = os.path.join(outdir, f"{lang}.mp3" if strict else f"{lang}.fallback-{used}.mp3"); _to_mp3(os.path.join(outdir, "_all.wav"), out)
    print("sample:", out, f"{duration(out):.1f}s"); write_summary()

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--budget": print(f"ElevenLabs {_month()}: {el_used()}/{el_limit()} chars"); sys.exit()
    if a and a[0] == "--sample":
        g = lambda f, d=None: a[a.index(f) + 1] if f in a else d
        _sample(a[1], g("--text"), g("--out", "out/tts-sample"), g("--fmt", "9:16"), "--fallback" not in a); sys.exit()
    if a and a[0] == "--deps":   # tts.py --deps <script.json>  -> lines PIP=... TORCH=0|1
        S = json.load(open(a[1])); pip, tor = deps(S.get("tts", "auto"), S["lang"], S.get("tts_tier", "volume"))
        print("PIP=" + " ".join(f"'{x}'" for x in pip)); print("TORCH=" + ("1" if tor else "0")); sys.exit()
    if a and a[0] == "--words":
        for w in word_times(a[1], a[2], a[3]): print(w)
        sys.exit()
    prov, lang, text, out = a[:4]
    p, used = synth(text, lang, prov, os.path.dirname(os.path.abspath(out)) + "/_tts")
    if p: os.replace(p, out); print(out, used)
    else: sys.exit("ERROR: synthesis failed")
