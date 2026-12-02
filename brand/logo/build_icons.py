#!/usr/bin/env python3
"""Simplified favicon glyph (stairs + sparkle on the glass gradient, no text) for 16/32px + favicon.svg + pinned tab + .ico.
>=48px icons keep the full glass art (build_final5.py). Run: python3 brand/logo/build_icons.py -> brand/final4/favicon/"""
import os
from PIL import Image, ImageDraw
import build_v3 as V
FAV = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "final4", "favicon"))
STEPS = [(8, 47, 24, 55), (18, 38, 34, 46), (28, 30, 44, 38), (38, 22, 54, 30)]   # (x0,y0,x1,y1) rising left->right
SPARK = [(50, 2), (52, 8), (58, 10), (52, 12), (50, 18), (48, 12), (42, 10), (48, 8)]
STOPS = ((0x19, 0xe8, 0xff), (0x3b, 0x74, 0xff), (0x86, 0x3c, 0xff))

def svg():
    st = "".join('<rect x="%d" y="%d" width="%d" height="%d" rx="3" fill="#fff"/>' % (a, b, c - a, d - b) for a, b, c, d in STEPS)
    sp = "M" + "L".join("%s %s" % p for p in SPARK) + "Z"
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64"><title>AI Step Guide</title><defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="4" y1="4" x2="60" y2="60">'
            '<stop offset="0" stop-color="#19e8ff"/><stop offset=".55" stop-color="#3b74ff"/><stop offset="1" stop-color="#863cff"/></linearGradient></defs>'
            '<rect width="64" height="64" rx="17" fill="url(#g)"/><path d="M6 20C14 8 34 5 58 8" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2.4" stroke-linecap="round"/>%s<path d="%s" fill="#fff"/></svg>\n') % (st, sp)

def raster(n):
    S = n * 8; k = S / 64; im = Image.new("RGBA", (S, S))
    px = im.load()
    for y in range(S):
        for x in range(S):
            t = min(1, max(0, ((x + y) / 2 / S - 0.03) / 0.94)); a, b = (STOPS[0], STOPS[1]) if t < .55 else (STOPS[1], STOPS[2]); u = t / .55 if t < .55 else (t - .55) / .45
            px[x, y] = tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3)) + (255,)
    m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, S - 1, S - 1], radius=17 * k, fill=255); im.putalpha(m)
    d = ImageDraw.Draw(im)
    for a, b, c, e in STEPS: d.rounded_rectangle([a * k, b * k, c * k, e * k], radius=3 * k, fill=(255, 255, 255, 255))
    d.polygon([(x * k, y * k) for x, y in SPARK], fill=(255, 255, 255, 255))
    return im.resize((n, n), Image.LANCZOS)

def main():
    s = svg(); open(os.path.join(FAV, "favicon.svg"), "w").write(s)
    sp = "M" + "L".join("%s %s" % (x / 4, y / 4) for x, y in SPARK) + "Z"
    pin = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><title>AI Step Guide</title>%s<path d="%s"/></svg>\n' % ("".join('<rect x="%g" y="%g" width="%g" height="%g" rx=".75"/>' % (a / 4, b / 4, (c - a) / 4, (d - b) / 4) for a, b, c, d in STEPS), sp)
    open(os.path.join(FAV, "safari-pinned-tab.svg"), "w").write(pin)
    for n in (16, 32): raster(n).save(os.path.join(FAV, "favicon-%d.png" % n), optimize=True)
    V.write_ico(os.path.join(FAV, "favicon.ico"), [os.path.join(FAV, "favicon-%d.png" % n) for n in (16, 32, 48)])
main()

def apple():
    """apple-touch 180: full-bleed glass tile (iOS rounds corners itself); uses the AI-monogram art from build_final5"""
    import build_final4 as B, build_final5 as A
    art = A.art_text("AI"); x0, y0, x1, y1 = B.TB; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; h = (x1 - x0) / 2 * 1.12
    art.crop((int(cx - h), int(cy - h), int(cx + h), int(cy + h))).resize((180, 180), Image.LANCZOS).convert("RGB").save(os.path.join(FAV, "apple-touch-icon.png"), optimize=True)
apple()
