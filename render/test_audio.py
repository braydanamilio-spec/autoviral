#!/usr/bin/env python3
"""Quick offline tests (no network, no API credits): atempo is applied; missing audio / empty budget stop the render with a non-zero exit.
Run: python3 render/test_audio.py"""
import json, os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.argv = ["x"]
import render as R

def sh(*a, env=None):
    e = dict(os.environ, AUTOVIRAL_NO_SAY="1", ELEVENLABS_API_KEY="", EL_VOICE_EN="")   # empty (not unset): render.load_env() must not pull the real key from .env
    e.update(env or {})
    return subprocess.run([sys.executable, os.path.join(HERE, "render.py"), *a], capture_output=True, text=True, env=e)

def main():
    tmp = tempfile.mkdtemp(prefix="avtest_"); ok = True
    name = "_test_audio"; cdir = os.path.join(HERE, "..", "out", "audio", name)
    try:
        # 1) tempo: 10 s mock voice -> ~8.2 s at 1.22 (Shorts)
        os.makedirs(cdir, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=frequency=300:duration=10", os.path.join(cdir, "000.mp3")], check=True)
        S = {"_name": name, "lang": "en", "voice": "x", "scenes": [{"v": "vis", "say": "Mock sentence.", "sub": "Mock sentence."}]}
        R.apply_style(dict(theme="neon", motion="smooth", format="9:16", music=None))
        w = R.get_audio(0, S["scenes"][0], S, tmp); d = R.dur_of(w); exp = 10 / R.voice_tempo("en")
        print(f"tempo test: 10.00 s -> {d:.2f} s (expected {exp:.2f})"); ok &= abs(d - exp) < 0.12
        # 2) no audio + no key -> exit != 0 with a clear message (never a silent video)
        script = os.path.join(tmp, "t.en.json"); json.dump({"lang": "en", "voice": "x", "series": "S", "ep": "EP 1", "steps": ["A"], "scenes": [{"v": "vis", "step": 1, "say": "Hello there.", "sub": "Hello there.", "visual": {"kind": "shock", "value": "1"}}]}, open(script, "w"))
        r1 = sh(script, os.path.join(tmp, "o.mp4"), "--audio-only", "--approved"); print("guard (no audio):", r1.returncode, (r1.stdout + r1.stderr).strip().splitlines()[-1][:120]); ok &= r1.returncode == 2 and "AUDIO MISSING" in r1.stdout
        r2 = sh(script, os.path.join(tmp, "o.mp4"), "--audio-only", "--silent-ok", "--approved"); print("guard (--silent-ok):", r2.returncode); ok &= r2.returncode == 0
        # 3) budget guard: not enough characters left -> stop early, before any API call
        bf = os.path.join(tmp, "budget.json"); json.dump({"used": 9990}, open(bf, "w"))
        r3 = sh(script, os.path.join(tmp, "o.mp4"), "--audio-only", "--approved", env={"EL_BUDGET_FILE": bf, "EL_MONTHLY_BUDGET": "10000", "ELEVENLABS_API_KEY": "fake", "EL_VOICE_EN": "fake"})
        print("guard (budget):", r3.returncode, [l for l in r3.stdout.splitlines() if "BUDGET" in l][:1]); ok &= r3.returncode == 3 and "ELEVENLABS BUDGET" in r3.stdout
        # 4) final needs approval; draft spends 0 characters, has no audio, writes timing + sheet
        r4 = sh(script, os.path.join(tmp, "o.mp4")); print("final without --approved:", r4.returncode); ok &= r4.returncode == 2 and "approved" in r4.stdout
        r5 = sh(script, os.path.join(tmp, "o.mp4"), "--stage", "draft"); dm = os.path.join(tmp, "o.draft.mp4"); print("draft:", r5.returncode, R.audio_streams(dm) if os.path.exists(dm) else "no mp4")
        ok &= r5.returncode == 0 and os.path.exists(dm) and R.audio_streams(dm) == 0 and os.path.exists(os.path.join(tmp, "o.draft.timing.json")) and os.path.exists(os.path.join(tmp, "o.draft.sheet.png"))
    finally:
        try: os.remove(R.audio_store_path(S["scenes"][0], S))   # the legacy file was adopted into the content-addressed store
        except Exception: pass
        shutil.rmtree(tmp, ignore_errors=True); shutil.rmtree(cdir, ignore_errors=True)
        try: os.remove(os.path.join(HERE, "..", "out", "state", "t.en.json"))
        except OSError: pass
    print("ALL OK" if ok else "FAILED"); sys.exit(0 if ok else 1)

if __name__ == "__main__": main()
