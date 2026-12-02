#!/usr/bin/env python3
"""Brand kit generator: avatar 800x800 + banner 2560x1440 per channel (light PIL job, ~10 s total)."""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.join(os.path.dirname(__file__), "out"); os.makedirs(OUT, exist_ok=True)
BG, GRID = (10, 14, 26), (20, 28, 50)
F = "/System/Library/Fonts/HelveticaNeue.ttc"
M = "/System/Library/Fonts/Menlo.ttc"
def font(s, b=True, mono=False): return ImageFont.truetype(M if mono else F, s, index=1 if b else 0)

CH = {
  "pt-BR": dict(name="IA na Prática", mono="IA", tag="IA explicada em 60 segundos", sub="Ferramentas e dicas, passo a passo", acc=(34, 211, 238)),
  "en":    dict(name="AI Step by Step", mono="AI", tag="AI explained in 60 seconds", sub="Tools and tips, one step at a time", acc=(250, 204, 21)),
  "de":    dict(name="KI Schritt für Schritt", mono="KI", tag="KI einfach erklärt in 60 Sekunden", sub="Tools und Tipps, Schritt für Schritt", acc=(74, 222, 128)),
  "vi":    dict(name="AI Từng Bước", mono="AI", tag="AI giải thích trong 60 giây", sub="Công cụ và mẹo, từng bước một", acc=(192, 132, 252)),
  "fr":    dict(name="L'IA pas à pas", mono="IA", tag="L'IA expliquée en 60 secondes", sub="Outils et astuces, pas à pas", acc=(251, 146, 60)),
}

def grid(w, h, step):
    im = Image.new("RGB", (w, h), BG); d = ImageDraw.Draw(im)
    for x in range(0, w, step): d.line([(x, 0), (x, h)], fill=GRID)
    for y in range(0, h, step): d.line([(0, y), (w, y)], fill=GRID)
    return im

def glow(im, draw_fn, color, radius):
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(layer), color + (255,))
    blur = layer.filter(ImageFilter.GaussianBlur(radius))
    im.paste(blur, (0, 0), blur); im.paste(layer, (0, 0), layer)

def center(d, txt, cx, y, f, fill):
    w = d.textbbox((0, 0), txt, font=f)[2]; d.text((cx - w / 2, y), txt, font=f, fill=fill)

def avatar(c):
    S = 800; im = grid(S, S, 40)
    box = (130, 130, 670, 670)
    glow(im, lambda d, col: d.rounded_rectangle(box, 70, outline=col, width=14), c["acc"], 18)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, 70, fill=(14, 22, 42), outline=c["acc"], width=10)
    f = font(250, True, True); center(d, c["mono"], S / 2, 250, f, c["acc"])
    # play triangle accent
    d.polygon([(560, 540), (560, 600), (612, 570)], fill=c["acc"])
    im.save(f"{OUT}/avatar.{c['k']}.png")

def banner(c):
    W, H = 2560, 1440; im = grid(W, H, 80)
    # safe area (visible on all devices): 1235x338 centered; keep text inside ~1546x423
    glow(im, lambda d, col: d.rounded_rectangle((W / 2 - 760, H / 2 - 190, W / 2 + 760, H / 2 + 190), 40, outline=col, width=6), c["acc"], 14)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((W / 2 - 760, H / 2 - 190, W / 2 + 760, H / 2 + 190), 40, fill=(14, 22, 42), outline=c["acc"], width=5)
    fn = 118
    while d.textbbox((0, 0), c["name"], font=font(fn))[2] > 1380: fn -= 6
    center(d, c["name"], W / 2, H / 2 - 150, font(fn), (232, 237, 248))
    center(d, c["tag"], W / 2, H / 2 + 5, font(60), c["acc"])
    center(d, c["sub"], W / 2, H / 2 + 100, font(42, False), (138, 151, 184))
    im.save(f"{OUT}/banner.{c['k']}.png")

for k, c in CH.items():
    c["k"] = k; avatar(c); banner(c)
print(sorted(os.listdir(OUT)))

def fbcover(c):
    W, H = 1640, 624; im = grid(W, H, 52)
    glow(im, lambda d, col: d.rounded_rectangle((W / 2 - 560, H / 2 - 150, W / 2 + 560, H / 2 + 150), 34, outline=col, width=5), c["acc"], 12)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((W / 2 - 560, H / 2 - 150, W / 2 + 560, H / 2 + 150), 34, fill=(14, 22, 42), outline=c["acc"], width=4)
    fn = 96
    while d.textbbox((0, 0), c["name"], font=font(fn))[2] > 1020: fn -= 4
    center(d, c["name"], W / 2, H / 2 - 118, font(fn), (232, 237, 248))
    center(d, c["tag"], W / 2, H / 2 + 8, font(44), c["acc"])
    center(d, c["sub"], W / 2, H / 2 + 76, font(32, False), (138, 151, 184))
    im.save(f"{OUT}/fbcover.{c['k']}.png")
for k, c in CH.items(): c["k"] = k; fbcover(c)
