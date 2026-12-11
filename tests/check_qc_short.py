#!/usr/bin/env python3
"""QC measures a 9:16 Short in its own content zone (not the 16:9 one), and render.py delivers Shorts at 1080x1920 / -16 LUFS."""
import os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(R, "scripts"))
import qc_post as Q

sx, zone = Q.zone_scale(1080, 1920)
assert (sx, zone) == (1.0, Q.ZONE_SHORT), (sx, zone)
sx, zone = Q.zone_scale(1920, 1080)
assert (sx, zone) == (1.0, Q.ZONE_LONG), (sx, zone)
assert Q.zone_scale(1280, 720)[0] == 1280 / 1920.0

rs = open(os.path.join(R, "render/render.py"), encoding="utf-8").read()
assert "OUT_W, OUT_H = 1080, 1920" in rs and "loudnorm=I=-16:TP=-1.5" in rs and "scale={OUT_W}:{OUT_H}" in rs, "render.py must deliver 1080x1920 at -16 LUFS"

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("ok (zone + render checks; PIL missing, frame check skipped)"); sys.exit(0)
im = Image.new("RGB", (1080, 1920), (11, 18, 38)); d = ImageDraw.Draw(im)
x0, y0, x1, y1 = Q.ZONE_SHORT
for k in range(11):                      # eleven text-like lines inside the Shorts content zone; staggered so no column is a "border"
    y = y0 + 40 + k * 110
    xa = x0 + 40 + (k % 4) * 130; xb = x0 + 560 + (k % 3) * 100
    d.rectangle((xa, y, xa + 120, y + 60), fill=(240, 240, 240)); d.rectangle((xb, y, xb + 100, y + 60), fill=(240, 240, 240))
m = Q.frame_visual(im, 1.0, Q.ZONE_SHORT)
assert m["fill"] >= 0.36 and not m["dots"], "a full Shorts frame must not read as an empty card: %r" % m["fill"]
print("ok: Shorts are measured in the 9:16 zone; render.py delivers 1080x1920 at -16 LUFS")

# safe-area ink on light themes (paper/candy): the light background is not text, dark text in the gutter still is
for bg, ink in (((11, 18, 38), (240, 240, 240)), ((252, 232, 240), (50, 30, 70)), ((244, 238, 224), (34, 32, 40))):
    im = Image.new("RGB", (1080, 1920), bg); box = (0, 225, 40, 1815)
    assert Q.bright_count(im, box) == 0, ("empty gutter read as text", bg)
    ImageDraw.Draw(im).rectangle((5, 900, 30, 960), fill=ink)
    assert Q.bright_count(im, box) > 25, ("text in the gutter missed", bg)
print("ok: safe-area ink is measured against the frame's own background (dark and light themes)")
