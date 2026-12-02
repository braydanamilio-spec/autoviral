#!/usr/bin/env python3
"""Presentation sheet of the 2 finalist kits -> ../v3/finalists.png"""
import os
from PIL import Image, ImageDraw, ImageFont
import build_logo as L
R = os.path.abspath(os.path.join(L.HERE, "..", "v3")); fnt = lambda s: ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", s, index=1)
sh = Image.new("RGB", (2000, 2100), (24, 28, 44)); d = ImageDraw.Draw(sh)
def P(c, *a): return Image.open(os.path.join(R, c, *a)).convert("RGBA")
def put(im, x, y, size=None):
    if size: im = im.resize(size, Image.LANCZOS)
    sh.paste(im, (x, y), im)
for col, (c, title) in enumerate((("c2", "A — Stair tile (gradient app-icon)"), ("c3", "B — Stepped S (monogram)"))):
    x0 = 30 + col*1000; d.text((x0, 20), title, font=fnt(40), fill=(244, 247, 251))
    x = x0; y = 90
    for n in (16, 32, 48):
        for bg in ((32, 33, 36), (241, 243, 244)):
            d.rectangle([x-6, y-6, x+n+6, y+n+6], fill=bg); put(P(c, "favicon", "favicon-%d.png" % n), x, y); x += n + 22
    put(P(c, "favicon", "apple-touch-icon.png"), x + 10, y - 6, (110, 110)); put(P(c, "favicon", "maskable-512x512.png"), x + 140, y - 6, (110, 110)); put(P(c, "favicon", "android-chrome-192x192.png"), x + 270, y - 6, (110, 110))
    y = 240; put(P(c, "logo", "logo-horizontal-dark.png"), x0, y, (460, int(460*P(c, "logo", "logo-horizontal-dark.png").height/1600*1600/1600*1600/P(c, "logo", "logo-horizontal-dark.png").width)))
    put(P(c, "logo", "logo-horizontal-light.png"), x0 + 480, y, (460, int(460*P(c, "logo", "logo-horizontal-light.png").height/P(c, "logo", "logo-horizontal-light.png").width)))
    y = 440
    for i, (lg, sfx) in enumerate((("en", ""), ("en", "-alt"))):
        a = P(c, "channels", lg, "yt-avatar-800%s.png" % sfx); m = Image.new("L", (800, 800), 0); ImageDraw.Draw(m).ellipse([0, 0, 799, 799], fill=255); a.putalpha(m)
        put(a, x0 + i*250, y, (230, 230))
        for j, sz in enumerate((96, 48)): put(a, x0 + 520 + i*200 + j*110, y + 50, (sz, sz))
    y = 700
    for i, (lg, nm) in enumerate((("de", "yt-banner-2560x1440"), ("vi", "yt-banner-2560x1440-alt"))):
        im = P(c, "channels", lg, nm + ".png").crop((507, 508, 2053, 931)); put(im, x0, y + i*290, (960, int(960*423/1546)))
    y = 1290
    put(P(c, "channels", "fr", "fb-cover-1640x624.png"), x0, y, (960, 365)); put(P(c, "channels", "pt-BR", "fb-cover-1640x624-alt.png"), x0, y + 385, (960, 365))
sh.save(os.path.join(R, "finalists.png")); print("ok")
