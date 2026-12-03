#!/usr/bin/env python3
"""Audio demos: voice-only vs mixed, built from the repo's cached voice samples (no TTS calls).
  python3 render/sound/demo.py [--out out/sound-demo] [--langs vi,en,pt-BR]
Produces <lang>.voice-only.m4a and <lang>.mixed.m4a (both loudness-normalised to -16 LUFS so the comparison is fair), via the same apply_to_video() path used in production."""
import json, os, subprocess, sys, tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mix, synth
from synth import SR, to_wav

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
CLIPS = {
    "vi": ["voice-samples/tts-sample5/tts-sample/vi.mp3", "out/audio_test/vi_000.mp3", "out/audio_test/vi_010.mp3", "out/audio_test/voices/vi_Daniel_v2fast.mp3"],
    "en": ["voice-samples/tts-sample5/tts-sample/en.mp3", "voice-samples/design2/design2_en_clone.mp3", "voice-samples/tts-sample5/tts-sample/en.mp3", "voice-samples/design2/design2_en_clone.mp3"],
    "pt-BR": ["voice-samples/tts-sample5/tts-sample/pt-BR.mp3", "voice-samples/design2/design2_pt_clone.mp3", "voice-samples/tts-sample5/tts-sample/pt-BR.mp3", "voice-samples/design2/design2_pt_clone.mp3"],
    "de": ["voice-samples/tts-sample5/tts-sample/de.mp3", "voice-samples/design2/design2_de_clone.mp3", "voice-samples/tts-sample5/tts-sample/de.mp3", "voice-samples/design2/design2_de_clone.mp3"],
    "fr": ["voice-samples/tts-sample5/tts-sample/fr.mp3", "voice-samples/design2/design2_fr_clone.mp3", "voice-samples/tts-sample5/tts-sample/fr.mp3", "voice-samples/design2/design2_fr_clone.mp3"],
}
KINDS = ["title", "stat", "points", "quote"]
PAD = 0.5

def decode(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype="<f4").astype(np.float64)

def build_timeline(lang, seconds=30.0):
    """~30-s sample with two chapter changes, like render_long: scene -> chapter card (voiced title, here the first 1.8 s of the next clip) -> scene ..."""
    parts, items, starts, t = [], [], [], 0.0
    def add(x, sc):
        nonlocal t
        starts.append(t); items.append(sc); parts.append(np.concatenate([x, np.zeros(int(PAD * SR))])); t += len(parts[-1]) / SR
    clips = [decode(os.path.join(REPO, rel)) for rel in CLIPS[lang][:3]]
    lens = [9.0, 8.0, 7.0]
    for i, x in enumerate(clips):
        if i:
            card = x[:int(1.8 * SR)].copy(); card[-int(0.15 * SR):] *= np.linspace(1, 0, int(0.15 * SR)); add(card, {"v": "chapter"})
        add(x[:int(min(len(x), lens[i] * SR))], {"v": KINDS[i]})
    return np.concatenate(parts), items, starts

def main(a):
    out = a[a.index("--out") + 1] if "--out" in a else os.path.join(REPO, "out", "sound-demo"); os.makedirs(out, exist_ok=True)
    langs = (a[a.index("--langs") + 1] if "--langs" in a else "vi,en,pt-BR").split(",")
    for lang in langs:
        voice, items, starts = build_timeline(lang); work = tempfile.mkdtemp(prefix="demo_")
        raw = os.path.join(work, "raw.wav"); to_wav(raw, voice / (np.max(np.abs(voice)) + 1e-9) * 0.5)
        wav = os.path.join(work, "v.wav"); mix.loudnorm_two_pass(raw, wav, -16.0, -2.0)   # production voice is already ~-16 LUFS
        mp4 = os.path.join(work, f"{lang}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s=320x180:r=2:d={len(voice) / SR:.2f}", "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", mp4], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-c:a", "aac", "-b:a", "160k", os.path.join(out, f"{lang}.voice-only.m4a")], check=True)
        ev = mix.events_from_scenes(items, starts); mixed = os.path.join(out, f"{lang}.mixed.mp4")
        rep = mix.apply_to_video(mp4, ev, lang, mixed)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mixed, "-vn", "-c:a", "copy", os.path.join(out, f"{lang}.mixed.m4a")], check=True)
        ab = os.path.join(out, f"demo-{lang}-A-voice-only_then_B-with-sound.m4a")      # one file: A = voice only, 1.5 s silence, B = with music + SFX
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(out, f"{lang}.voice-only.m4a"), "-f", "lavfi", "-t", "1.5", "-i", "anullsrc=r=44100:cl=mono", "-i", os.path.join(out, f"{lang}.mixed.m4a"),
                        "-filter_complex", "[0:a]aformat=channel_layouts=stereo[a];[1:a]aformat=channel_layouts=stereo[s];[2:a]aformat=channel_layouts=stereo[b];[a][s][b]concat=n=3:v=0:a=1[o]", "-map", "[o]", "-c:a", "aac", "-b:a", "192k", ab], check=True)
        print(lang, json.dumps({k: rep[k] for k in ("final", "voice_only_lufs", "duck_depth_db", "voice_to_bed_ratio_db", "sfx_count", "sfx_dropped", "min_margin_db")}))

if __name__ == "__main__": main(sys.argv[1:])
