#!/usr/bin/env python3
"""FULL-BLEED channel avatars + watermark for every language (replaces the dark-framed glass tile).
Owner rule: no tile-inside-a-navy-square, no frame, no dark rim; everything inside the circle crop.
Run: python3 brand/logo/build_avatars.py -> brand/final5/<lang>/{yt-avatar-800,fb-avatar-1080,yt-watermark-300}.png
+ brand/final5/avatars-circle-preview.png. Fails if QC fails."""
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "final5")
FONT = "/System/Library/Fonts/HelveticaNeue.ttc"
# lang: (monogram, badge code, badge colour)
LANGS = {"vi": ("AI", "VI", "#d8b4fe"), "en": ("AI", "EN", "#fde047"), "pt-BR": ("IA", "PT", "#67e8f9"), "de": ("KI", "DE", "#86efac"),
         "fr": ("IA", "FR", "#fdba74"), "es": ("IA", "ES", "#fca5a5"), "id": ("AI", "ID", "#5eead4"), "hi": ("AI", "HI", "#f9a8d4"), "ja": ("AI", "JA", "#bef264")}
STOPS = [(0.0, (0, 224, 255)), (0.5, (37, 99, 255)), (1.0, (139, 44, 245))]   # cyan -> blue -> violet
INK = (13, 16, 54)

def gradient(n):
    """diagonal, top-left -> bottom-right"""
    g = Image.new("RGB", (256, 256)); px = g.load()
    for y in range(256):
        for x in range(256):
            t = (x + y) / 510
            for (a, ca), (b, cb) in zip(STOPS, STOPS[1:]):
                if t <= b: break
            k = (t - a) / (b - a); px[x, y] = tuple(round(ca[i] + (cb[i] - ca[i]) * k) for i in range(3))
    return g.resize((n, n), Image.BICUBIC).convert("RGBA")

def star(cx, cy, r, w=0.24):
    return [(cx + math.cos(a) * (r if i % 2 == 0 else r * w), cy + math.sin(a) * (r if i % 2 == 0 else r * w))
            for i, a in ((i, -math.pi / 2 + i * math.pi / 4) for i in range(8))]

def art(n, mono, badge=None):
    """layout in unit coordinates; every element stays within radius 0.45 of the centre"""
    im = gradient(n); fg = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(fg); u = lambda v: v * n
    dy = 0 if badge else 0.045                     # watermark has no badge: recentre
    f = ImageFont.truetype(FONT, int(u(0.335)), index=1); bb = d.textbbox((0, 0), mono, font=f)
    d.text((u(0.43) - (bb[0] + bb[2]) / 2, u(0.16 + dy) - bb[1]), mono, font=f, fill="white")
    d.polygon(star(u(0.755), u(0.245 + dy), u(0.095)), fill="white")
    for i in range(4):                              # four rising steps
        x, y = 0.205 + i * 0.1425, 0.660 - i * 0.050 + dy
        d.rounded_rectangle([u(x), u(y), u(x + 0.1625), u(y + 0.062)], radius=u(0.02), fill="white")
    shadow = Image.new("RGBA", (n, n), INK + (0,))
    shadow.putalpha(fg.getchannel("A").point(lambda a: a * 90 // 255).filter(ImageFilter.GaussianBlur(u(0.012))))
    im.alpha_composite(shadow, (0, int(u(0.01)))); im.alpha_composite(fg)
    if badge:
        code, col = badge; d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, int(u(0.10)), index=1)
        d.rounded_rectangle([u(0.38), u(0.765), u(0.62), u(0.895)], radius=u(0.065), fill=col)
        bb = d.textbbox((0, 0), code, font=f); d.text((u(0.5) - (bb[0] + bb[2]) / 2, u(0.83) - (bb[1] + bb[3]) / 2), code, font=f, fill=INK)
    return im

def avatar(lang, S):
    mono, code, col = LANGS[lang]
    return art(S * 4, mono, (code, col)).resize((S, S), Image.LANCZOS).convert("RGB")

def watermark(lang, S=300):
    """same art, no badge, cut to a disc on transparency"""
    n = S * 4; im = art(n, LANGS[lang][0]); m = Image.new("L", (n, n), 0); ImageDraw.Draw(m).ellipse([0, 0, n - 1, n - 1], fill=255); im.putalpha(m)
    return im.resize((S, S), Image.LANCZOS)

def qc(im, name):
    """full bleed: corners, edge midpoints and the whole border must be bright gradient, never the old navy (0,5,27)"""
    n = im.width; px = im.load()
    pts = [(x, y) for x in range(0, n, 8) for y in (0, n - 1)] + [(x, y) for y in range(0, n, 8) for x in (0, n - 1)]
    pts += [(0, 0), (n - 1, 0), (0, n - 1), (n - 1, n - 1), (n // 2, 0), (n // 2, n - 1), (0, n // 2), (n - 1, n // 2)]
    bad = [p for p in pts if max(px[p][:3]) < 180]
    assert not bad, "%s: dark border pixels %s" % (name, bad[:5])
    # circle safety: no white/badge content outside radius 0.47
    base = gradient(n).load()
    for y in range(0, n, 4):
        for x in range(0, n, 4):
            if math.hypot(x - n / 2, y - n / 2) > n * 0.47:
                assert sum(abs(a - b) for a, b in zip(px[x, y][:3], base[x, y][:3])) < 45, "%s: content outside circle at %s" % (name, (x, y))

def preview():
    W, H = 1500, 1560; sh = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(sh); d.rectangle([0, 1170, W, H], fill=(15, 15, 15))
    def circle(im, s):
        m = Image.new("L", (s * 4, s * 4), 0); ImageDraw.Draw(m).ellipse([0, 0, s * 4 - 1, s * 4 - 1], fill=255)
        return im.resize((s, s), Image.LANCZOS), m.resize((s, s), Image.LANCZOS)
    f = ImageFont.truetype(FONT, 30, index=1)
    for i, lang in enumerate(LANGS):
        a = Image.open(os.path.join(OUT, lang, "yt-avatar-800.png")).convert("RGB")
        x, y = 100 + (i % 3) * 480, 30 + (i // 3) * 380
        im, m = circle(a, 300); sh.paste(im, (x, y), m); d.text((x + 150, y + 320), lang, font=f, fill=(20, 20, 20), anchor="mt")
        for row, s in enumerate((96, 48, 32)):
            im, m = circle(a, s); sh.paste(im, (60 + i * 160 + (96 - s) // 2, 1195 + (0, 130, 215)[row]), m)
        w = Image.open(os.path.join(OUT, lang, "yt-watermark-300.png")).resize((80, 80), Image.LANCZOS); sh.paste(w, (68 + i * 160, 1465), w)
    sh.save(os.path.join(OUT, "avatars-circle-preview.png"), optimize=True)

def main():
    for lang in LANGS:
        d = os.path.join(OUT, lang); os.makedirs(d, exist_ok=True)
        for S, nm in ((800, "yt-avatar-800"), (1080, "fb-avatar-1080")):
            im = avatar(lang, S); qc(im, lang + "/" + nm); im.save(os.path.join(d, nm + ".png"), optimize=True)
        watermark(lang).save(os.path.join(d, "yt-watermark-300.png"), optimize=True)
    preview(); print("QC pass: %d avatars" % (len(LANGS) * 2))

if __name__ == "__main__": main()
