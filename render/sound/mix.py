#!/usr/bin/env python3
"""Sound-design mixer (opt-in): voice + procedural music bed (sidechain-ducked) + scene-aligned SFX -> -16 LUFS / TP <= -1.5 dBTP.
Library:  apply_to_video(mp4, events, lang)   in-place remux of an already rendered mp4 (video stream copied, audio replaced)
CLI:      python3 render/sound/mix.py in.mp4 --lang vi [--script render/long/x.vi.json | --events events.json] [--variant a] [--out out.mp4]
Writes <out>.sound.json (sidecar) read by scripts/qc_post.py: mix parameters, per-event margins, ducking depth, music/voice ratio.
Everything is deterministic from (lang, variant, seed). No samples, no downloads. See docs/SOUND-DESIGN.md.
"""
import json, os, re, subprocess, sys, tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import synth
from synth import SR, to_wav, read_wav

DEFAULTS = dict(music_rel=-13.5,       # un-ducked music loudness vs voice integrated LUFS (voice -16 => music ~ -29.5 LUFS); v2: -1.5 dB (+6 dB deeper duck =~ -7.5 dB under speech) after CI run 46999731173 (CER 10.6%)
                duck_db=-16.0,         # music reduction while someone speaks (v2: -10 -> -16 dB, bed ~ -46 LUFS under speech)
                sfx_margin=14.0,       # (legacy) SFX margin under speech
                sfx_rel_lufs=-10.0,    # v5: SFX momentary loudness = voice LUFS - 10 (=> -26 LUFS; owner range -24..-28)
                harsh_max_db=-15.0,    # v5: SFX 3-8 kHz power vs speech 3-8 kHz power; above = blocked
                sfx_gap_boost=4.0,     # SFX may be this much louder in pauses
                min_margin=12.0,       # QC floor (events that overlap speech)
                target_lufs=-16.0, target_tp=-2.5,   # encode TP target leaves room for AAC overshoot (final must be <= -1.5)
                min_sfx_gap=0.9, density_s=3.2)

def run(cmd, **kw): return subprocess.run(cmd, capture_output=True, text=True, **kw)

# ---------------------------------------------------------------- analysis
def frames_db(x, hop=0.01, win=0.05):
    """50-ms RMS (dBFS) every 10 ms."""
    h = int(hop * SR); w = int(win * SR); n = max(1, (len(x) - w) // h + 1)
    c = np.concatenate([[0], np.cumsum(x.astype(np.float64) ** 2)]); idx = np.arange(n) * h
    ms = (c[idx + w] - c[idx]) / w
    return 10 * np.log10(ms + 1e-12)

def speech_ref(db):
    """Speech reference level = 95th percentile of frames above -55 dB; speech mask = frames within 22 dB of it."""
    act = db[db > -55]; ref = float(np.percentile(act, 95)) if len(act) else -30.0
    return ref, db > ref - 28.0      # v2: wider mask (quiet syllables / word ends also duck the bed)

def smooth_gain(mask, duck_db, hop=0.01, hold=0.35, look=0.06, atk=0.07, rel=0.45):
    """Sidechain: morphological closing of the speech mask (bridges word gaps < hold => no pumping), lookahead, one-pole attack/release.
    -> (linear gain per 10-ms frame, duck amount 0..1)."""
    k = max(1, int(hold / hop)); look_n = int(look / hop)
    dil = np.convolve(mask.astype(float), np.ones(k), "same") > 0
    clo = ~(np.convolve((~dil).astype(float), np.ones(k), "same") > 0)          # erosion of the dilated mask = closing
    tgt = np.roll(clo | mask, -look_n); tgt[len(tgt) - look_n:] = (clo | mask)[len(tgt) - look_n:]
    g = np.zeros(len(tgt)); cur = 0.0; ca = 1 - np.exp(-hop / atk); cr = 1 - np.exp(-hop / rel)
    for i, t in enumerate(tgt):
        cur += ((1.0 if t else 0.0) - cur) * (ca if t else cr); g[i] = cur
    return 10 ** (duck_db * g / 20.0), g

def lufs_measure(path_or_wav):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path_or_wav, "-vn", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"])
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    if not m: return None
    d = json.loads(m.group(0)); return dict(lufs=float(d["input_i"]), tp=float(d["input_tp"]), lra=float(d["input_lra"]), thresh=float(d["input_thresh"]))

# ---------------------------------------------------------------- events
def events_from_scenes(items, starts, durs=None):
    """v5 (owner feedback 2026-12-03 "not harmonious"): ONLY chapter changes get a sound - one soft tonal swell in the bed's key,
    ending at the cut, placed in the pause before the sentence. No SFX on in-chapter cuts/beats (visuals change every 2-3 s).
    Shorts (no chapter cards) => bed only."""
    ev = []
    for i, (sc, t0) in enumerate(zip(items, starts)):
        if i and sc.get("v") == "chapter": ev.append(dict(t=t0 - 0.46, kind="chapter", scene=i))
    return ev

# ---------------------------------------------------------------- mixing
def _sfx_curve(x):
    return float(np.max(frames_db(x)))

def place_sfx(voice, vdb, ref, events, assets, P, total, vl=-16.0):
    """Every SFX sits entirely in a pause (voice < speech level - 26 dB over the SFX and 40 ms after it, so it never touches the first syllable);
    otherwise it is dropped and logged. Level: momentary (400 ms) loudness ~ voice LUFS - 10 (=> -26 LUFS at -16)."""
    track = np.zeros(len(voice)); rep = []
    for ev in sorted(events, key=lambda e: e["t"]):
        name = ev["kind"]; x = assets.get(name)
        if x is None: continue
        dur = len(x) / SR; best = None
        for o in [k * 0.02 for k in range(-30, 6)]:
            t0 = ev["t"] + o
            if t0 < 0 or t0 + dur > total: continue
            a, b = max(0, int(t0 * 100) - 2), int((t0 + dur + 0.04) * 100) - 3     # 50-ms frames fully inside [t0, end + 40 ms]
            vmax = float(np.max(vdb[a:b])) if b > a else -90.0
            if vmax <= ref - 26 and (best is None or abs(o) < abs(best[1] - ev["t"])): best = (vmax, t0)
        if best is None: rep.append(dict(t=round(ev["t"], 3), kind=name, dropped="no pause before the sentence")); continue
        vmax, t0 = best
        w = int(0.4 * SR); mom = max(np.sqrt(np.mean(x[i:i + w] ** 2)) for i in range(0, max(1, len(x) - w + 1), 441)) if len(x) > w else np.sqrt(np.mean(x ** 2))
        tgt_rms_db = vl + P["sfx_rel_lufs"] - 3.0 + 0.691        # mono in both channels (+3 LU), LUFS ~ RMS - 0.691 for mid-band sound
        g = 10 ** ((tgt_rms_db - 20 * np.log10(mom + 1e-12)) / 20.0)
        s0 = int(round(t0 * SR)); seg = x[:max(0, len(track) - s0)] * g; track[s0:s0 + len(seg)] += seg
        sdb = frames_db(seg); a, b = max(0, int(t0 * 100) - 4), int((t0 + dur) * 100) + 1
        rep.append(dict(t=round(t0, 3), kind=name, sfx_rms50_db=round(float(np.max(sdb)), 1), voice_win_max_db=round(vmax, 1),
                        pause_margin_db=round(ref - float(np.max(sdb)), 1), in_speech=False, sfx_lufs_est=round(vl + P["sfx_rel_lufs"], 1)))
    return track, rep

def band(x, lo=3000.0, hi=8000.0):
    """x band-passed to lo-hi Hz (zero-phase FFT, 4th order)."""
    return synth.bandpass(x, lo, hi, 4)

def mix_tracks(voice, lang, events, variant="a", seed=0, P=None, voice_lufs=None, assets_dir=None):
    """voice: mono float at 44.1 kHz. -> stereo mix (before final loudnorm) + report dict."""
    P = dict(DEFAULTS, **(P or {})); man = synth.build(assets_dir or synth.OUT, quiet=True); ad = assets_dir or synth.OUT
    N = len(voice); total = N / SR
    vdb = frames_db(voice); ref, mask = speech_ref(vdb)
    # music: tile the seamless loop, level it from LUFS, duck it from the voice
    m = read_wav(os.path.join(ad, f"music_{lang}_{variant}.wav")); mf = man["files"][f"music_{lang}_{variant}.wav"]["lufs"]
    reps = int(np.ceil(N / m.shape[1])) + 1; m = np.tile(m, (1, reps))[:, :N]
    start = int((seed % 1000) / 1000.0 * (m.shape[1] // 2)) if seed else 0
    m = np.roll(np.tile(read_wav(os.path.join(ad, f"music_{lang}_{variant}.wav")), (1, reps)), -start, axis=1)[:, :N]
    vl = voice_lufs if voice_lufs is not None else -16.0
    mg = 10 ** ((vl + P["music_rel"] - mf) / 20.0)
    gain, amt = smooth_gain(mask, P["duck_db"]); gi = np.interp(np.arange(N) / SR, np.arange(len(gain)) / 100.0 + 0.025, gain)
    fade = np.minimum(1.0, np.arange(N) / (SR * 2.0)) * np.minimum(1.0, (N - np.arange(N)) / (SR * 2.0)); fade = 0.5 - 0.5 * np.cos(np.pi * np.clip(fade, 0, 1))   # 2-s raised-cosine fades
    music = m * mg * gi * fade
    assets = {"chapter": read_wav(os.path.join(ad, f"sfx_chapter_{lang}.wav"))}
    sfx, ev_rep = place_sfx(voice, vdb, ref, events, assets, P, total, vl)
    harsh = None
    if np.any(sfx):                                        # harshness: SFX 3-8 kHz power (where active) vs voice 3-8 kHz power during speech
        sb, vb = band(sfx), band(voice); act = np.abs(sfx) > 1e-4; spm = np.repeat(mask, 441)[:N]; spm = np.pad(spm, (0, N - len(spm)))
        harsh = round(float(10 * np.log10(np.mean(sb[act] ** 2) + 1e-15) - 10 * np.log10(np.mean(vb[spm] ** 2) + 1e-15)), 1)
    mixed = np.stack([voice + music[0] + sfx, voice + music[1] + sfx])
    # measurements used by QC (sidecar)
    bed_db = frames_db(music.mean(axis=0)); sp = mask[:len(bed_db)]; gp = ~sp
    fv = min(len(vdb), len(bed_db)); sp = mask[:fv]; ratio_speech = float(np.median(vdb[:fv][sp] - bed_db[:fv][sp])) if sp.any() else None
    amt_speech = float(np.mean(amt[:fv][sp])) if sp.any() else 0; amt_gap = float(np.mean(amt[:fv][~sp])) if (~sp).any() else 0
    duck_depth = float(20 * np.log10(np.mean(gi[:fv * 441][np.repeat(sp, 441)[:fv * 441]]) + 1e-9)) if sp.any() else 0.0
    rep = dict(P=P, lang=lang, variant=variant, seed=seed, speech_ref_db=round(ref, 1), voice_lufs=vl, music_file=f"music_{lang}_{variant}.wav", music_loop_lufs=mf,
               music_base_lufs_target=round(vl + P["music_rel"], 1), duck_depth_db=round(duck_depth, 1), speech_share=round(float(mask.mean()), 3),
               voice_to_bed_ratio_db=None if ratio_speech is None else round(ratio_speech, 1), events=ev_rep,
               sfx_count=sum(1 for e in ev_rep if "dropped" not in e), sfx_dropped=sum(1 for e in ev_rep if "dropped" in e),
               harshness_db=harsh, harsh_max_db=P["harsh_max_db"], min_margin_db=min([e["margin_db"] for e in ev_rep if "margin_db" in e] or [99.0]), sfx_in_speech=sum(1 for e in ev_rep if e.get("in_speech")), duration=round(total, 2))
    return mixed, rep

# ---------------------------------------------------------------- loudness + mux
def loudnorm_two_pass(wav_in, wav_out, I=-16.0, TP=-2.0, LRA=11.0):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", wav_in, "-af", f"loudnorm=I={I}:TP={TP}:LRA={LRA}:print_format=json", "-f", "null", "-"])
    d = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S).group(0))
    af = (f"loudnorm=I={I}:TP={TP}:LRA={LRA}:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true:print_format=summary,"
          f"alimiter=limit={10 ** ((TP - 0.5) / 20):.4f}:attack=1:release=50:level=disabled,aresample={SR}")
    run(["ffmpeg", "-v", "error", "-y", "-i", wav_in, "-af", af, "-ar", str(SR), "-c:a", "pcm_s16le", wav_out])
    return d

def voice_from_mp4(mp4, work):
    wav = os.path.join(work, "voice.wav"); run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vn", "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", wav])
    return read_wav(wav), wav

def apply_to_video(mp4, events, lang, out=None, variant="a", seed=0, P=None, keep_voiceonly=None):
    """Mix music + SFX under the voice of `mp4` and remux (video copied). `out` defaults to in-place. Writes <out>.sound.json. Returns the report."""
    out = out or mp4; work = tempfile.mkdtemp(prefix="sound_")
    voice, vwav = voice_from_mp4(mp4, work)
    if keep_voiceonly: import shutil; shutil.copy2(mp4, keep_voiceonly)
    vl = (lufs_measure(vwav) or {}).get("lufs", -16.0)
    mixed, rep = mix_tracks(voice, lang, events, variant, seed, P, voice_lufs=vl)
    raw = os.path.join(work, "mix.wav"); to_wav(raw, mixed); fin = os.path.join(work, "final.wav")
    TP = DEFAULTS["target_tp"] if not P or "target_tp" not in P else P["target_tp"]
    for _try in range(3):
        loudnorm_two_pass(raw, fin, DEFAULTS["target_lufs"], TP)
        tmp = out + ".mix.mp4"
        run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-i", fin, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", tmp])
        L = lufs_measure(tmp)
        if L and L["tp"] <= -1.5 and abs(L["lufs"] + 16) <= 0.7: break
        TP -= 0.7
    if not L or L["tp"] > -1.5: raise RuntimeError("sound mix: true peak %s dBTP > -1.5 after 3 passes; refusing to write" % (L or {}).get("tp"))
    os.replace(tmp, out)
    rep["final"] = dict(lufs=L["lufs"], tp=L["tp"], lra=L["lra"]); rep["voice_only_lufs"] = vl
    json.dump(rep, open(os.path.splitext(out)[0] + ".sound.json" if out.endswith(".mp4") else out + ".sound.json", "w"), indent=1)
    return rep

def main(a):
    if not a or a[0].startswith("-"): sys.exit(__doc__)
    mp4 = a[0]; g = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    lang = g("--lang", "en"); out = g("--out"); variant = g("--variant", "a")
    if g("--events"): ev = json.load(open(g("--events")))
    else:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
        S = json.load(open(g("--script"))); import render_long as RL
        items = RL.flatten(S); starts = json.load(open(g("--starts"))) if g("--starts") else None
        if starts is None: sys.exit("need --starts (json list of scene start seconds) or --events")
        ev = events_from_scenes(items, starts)
    rep = apply_to_video(mp4, ev, lang, out, variant)
    print(json.dumps({k: rep[k] for k in ("final", "voice_only_lufs", "duck_depth_db", "voice_to_bed_ratio_db", "sfx_count", "sfx_dropped", "min_margin_db")}, indent=1))

if __name__ == "__main__": main(sys.argv[1:])
