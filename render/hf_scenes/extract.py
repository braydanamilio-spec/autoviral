#!/usr/bin/env python3
"""Cut the HyperFrames hero composition into per-scene raw frame files for render_long.py.
Usage: python3 hf_scenes/extract.py DIR/hero.mp4 DIR/manifest.json OUTDIR   -> OUTDIR/<sceneIdx>/<n>.png (n < ANIM*FPS) + last.png (settled)."""
import json, os, subprocess, sys
mp4, man, out = sys.argv[1:4]; M = json.load(open(man)); fps, slot, anim = M["fps"], M["slot"], M["anim"]
for n, idx in enumerate(M["scenes"]):
    d = os.path.join(out, str(idx)); os.makedirs(d, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{n * slot:.3f}", "-t", f"{slot:.3f}", "-i", mp4, "-vf", f"fps={fps}", "-start_number", "0", f"{d}/%03d.png"], check=True)
    last = sorted(f for f in os.listdir(d) if f[0].isdigit())[-1]; os.replace(f"{d}/{last}", f"{d}/last.png")
print(f"extracted {len(M['scenes'])} scenes -> {out}")
