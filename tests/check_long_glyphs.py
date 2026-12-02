#!/usr/bin/env python3
"""Long-form HUD/label font must have every accented glyph of vi / pt-BR / de / fr (no .notdef boxes, no mono fallback).
Also renders a sample PNG with hỏi/ngã/nặng + pt/de/fr accents when --png DIR is given. Run: python3 tests/check_long_glyphs.py [--png DIR]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "render"))
import render_long as L, render as R
from PIL import Image, ImageDraw
SAMPLES = {
 "vi": "sổ nháp, trở nên, hỏi đáp, ngã ba, nặng nề, đường dẫn, Ý CHÍNH, ƯỚC ĐỒNG ỔN ẶNG",
 "pt-BR": "ação, coração, não, você, é, à, ê, ô, ü, ç, ÃÕ ÇÃO",
 "de": "ä ö ü Ä Ö Ü ß Größe, Übung, für",
 "fr": "é è ê ë à â î ï ô û ù ç œ Œ Ç, où, être",
}
bad = []; im = Image.new("RGB", (1500, 80 * len(SAMPLES) + 20), (10, 14, 26)); d = ImageDraw.Draw(im)
for k, (lang, txt) in enumerate(SAMPLES.items()):
    R.VI_MODE = lang != "en"
    for size in (26, 30, 44, 96):
        f = L.font(size, True, True)                      # the HUD / label call used by chrome(), tags, kicker
        nd = f.getmask("￿").getbbox(), f.getmask("￾").getbbox()
        for ch in set(txt) - set(" ,"):
            m = f.getmask(ch)
            if m.getbbox() is None or (m.getbbox() == nd[0] and bytes(m) == bytes(f.getmask("￿"))): bad.append((lang, size, ch))
    d.text((20, 20 + 80 * k), f"{lang}: {txt}", font=L.font(34, True, True), fill=(235, 240, 255))
if "--png" in sys.argv:
    out = sys.argv[sys.argv.index("--png") + 1]; os.makedirs(out, exist_ok=True); im.save(os.path.join(out, "glyphs.png")); print("wrote", out + "/glyphs.png")
print("missing glyphs:", sorted(set(bad)) or "none"); sys.exit(1 if bad else 0)
