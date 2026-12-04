#!/usr/bin/env python3
"""final6: circle-safe channel avatars. Full-bleed gradient (no squircle frame, no dark corners);
white steps + sparkle lifted from the glass-tile art, crisp monogram (IA/AI/KI) drawn on top;
all content inside the central 70% circle; small language badge inside the safe circle.
Run: python3 brand/logo/build_final7.py -> paths from brand/manifest.json (brand/final6/<lang>/ avatars, watermark) + final6/preview-circle.png"""
import os, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
import build_final2 as F
import sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import manifest as MF
F.CODES.update({"es": "ES", "id": "ID", "hi": "HI", "ja": "JA"})
F.ACC.update({"es": "#f87171", "id": "#2dd4bf", "hi": "#f472b6", "ja": "#a3e635"})
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "final6")); os.makedirs(ROOT, exist_ok=True)
ART = Image.open(os.path.join(HERE, "..", "art", "avatar-glass-tile.png")).convert("RGB")
MONO = {"pt-BR": "IA", "en": "AI", "de": "KI", "fr": "IA", "vi": "AI", "es": "IA", "id": "AI", "hi": "AI", "ja": "AI"}
FONT = "/System/Library/Fonts/HelveticaNeue.ttc"
ROI = (250, 245, 1040, 935)          # steps + sparkle region inside the art tile (clear of the rim)

def rim_scraps(a):
    """mask of keyed blobs that touch the ROI edge: leftovers of the glass rim, not steps or sparkle"""
    m = a.point(lambda v: 255 if v > 0 else 0); w, h = m.size
    for p in [(x, y) for x in range(w) for y in (0, h - 1)] + [(x, y) for y in range(h) for x in (0, w - 1)]:
        if m.getpixel(p) == 255: ImageDraw.floodfill(m, p, 128)
    return m.point(lambda v: 255 if v == 128 else 0)

def foreground(code, clean=True):
    """RGBA layer in art coordinates (ROI-cropped): white steps/sparkle keyed out of the art + monogram"""
    crop = ART.crop(ROI); r, g, b = crop.split()
    mn = ImageChops.darker(ImageChops.darker(r, g), b)                     # min channel: high only on the white shapes
    a = mn.point(lambda v: 0 if v < 120 else min(255, int((v - 120)*255/110)))
    if clean: a.paste(0, (0, 0), rim_scraps(a))
    fg = Image.new("RGBA", crop.size, (255, 255, 255, 0)); fg.putalpha(a)
    # keep a soft cool glow around the white shapes
    gl = Image.new("RGBA", crop.size, (210, 240, 255, 0)); gl.putalpha(a.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v*0.55)))
    out = Image.new("RGBA", crop.size, (0, 0, 0, 0)); out.alpha_composite(gl); out.alpha_composite(fg)
    # monogram (same place/size as the final4 avatar: top-left empty zone)
    f = ImageFont.truetype(FONT, 360, index=1); bb = f.getbbox(code); x = 205 - ROI[0] - bb[0]; y = 232 - ROI[1] - bb[1]
    big = Image.new("RGBA", (crop.width + 0, crop.height), (0, 0, 0, 0))
    pad = 60; canvas = Image.new("RGBA", (crop.width + pad, crop.height + pad), (0, 0, 0, 0)); canvas.alpha_composite(out, (pad, pad))
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x + pad + 7, y + pad + 12), code, font=f, fill=(10, 20, 110, 140)); canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(11)))
    ImageDraw.Draw(canvas).text((x + pad, y + pad), code, font=f, fill=(255, 255, 255, 255))
    return canvas            # uncropped: avatar() crops clean and reference with the same box

def background(S):
    """full-bleed diagonal gradient sampled from the art: cyan (top-left) -> blue -> violet (bottom-right) + glossy sheen"""
    stops = [(0.0, (0, 214, 250)), (0.5, (30, 128, 249)), (1.0, (150, 60, 251))]
    lin = Image.linear_gradient("L").resize((S, S))                                   # top->bottom 0..255
    t = ImageChops.add(lin, lin.rotate(90, expand=False).transpose(Image.FLIP_LEFT_RIGHT), scale=2.0)   # diagonal
    def col(v):
        p = v/255
        for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
            if p <= p1: k = (p - p0)/(p1 - p0); return tuple(int(c0[i] + (c1[i] - c0[i])*k) for i in range(3))
        return stops[-1][1]
    lut = [col(v) for v in range(256)]
    im = Image.merge("RGB", [t.point([lut[v][i] for v in range(256)]) for i in range(3)]).convert("RGBA")
    sheen = Image.new("L", (S, S), 0); ImageDraw.Draw(sheen).ellipse([-S*0.35, -S*0.55, S*0.95, S*0.42], fill=46); sheen = sheen.filter(ImageFilter.GaussianBlur(S*0.08))
    w = Image.new("RGBA", (S, S), (255, 255, 255, 0)); w.putalpha(sheen); im.alpha_composite(w)
    return im

def avatar(lang, S, badge=True):
    im = background(S); fg = foreground(MONO[lang]); ref = foreground(MONO[lang], clean=False)
    box = ref.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox(); fg, ref = fg.crop(box), ref.crop(box)
    # scale so every content pixel sits inside the 70% circle (radius 0.35 S) around the canvas centre
    a = ref.getchannel("A"); w, h = ref.size
    pts = [(x, y) for y in range(0, h, 6) for x in range(0, w, 6) if a.getpixel((x, y)) > 40]
    cx = (min(p[0] for p in pts) + max(p[0] for p in pts))/2; cy = (min(p[1] for p in pts) + max(p[1] for p in pts))/2
    rmax = max(math.hypot(x - cx, y - cy) for x, y in pts)
    k = 0.335*S/rmax; fg2 = fg.resize((int(w*k), int(h*k)), Image.LANCZOS)
    assert fg.size == ref.size, (fg.size, ref.size)
    im.alpha_composite(fg2, (int(S/2 - cx*k), int(S/2 - cy*k)))
    if badge:   # bottom-right empty quadrant, inside the safe circle
        acc = F.ACC[lang]; t = F.CODES[lang]; f = F.fnt(S*0.066); d = ImageDraw.Draw(im); tw = d.textlength(t, font=f)
        pw, ph = tw + S*0.06, S*0.10; bx, by = S*0.5 + S*0.16, S*0.5 + S*0.19
        lay = Image.new("RGBA", (S, S), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle([bx - pw/2, by - ph/2, bx + pw/2, by + ph/2], radius=ph/2, fill=F.rgb("#0a0e1a") + (235,), outline=F.rgb(acc) + (255,), width=max(2, int(S*0.006)))
        bb = f.getbbox(t); dl.text((bx - tw/2 - bb[0], by - (bb[3] + bb[1])/2), t, font=f, fill=F.rgb(acc) + (255,)); im.alpha_composite(lay)
        assert math.hypot(pw/2 + S*0.16, ph/2 + S*0.19) < 0.36*S
    return im

def circ(img, n):
    m = Image.new("L", (n*4, n*4), 0); ImageDraw.Draw(m).ellipse([0, 0, n*4 - 1, n*4 - 1], fill=255); return img.convert("RGB").resize((n, n), Image.LANCZOS), m.resize((n, n), Image.LANCZOS)

def watermark(lang, S=300):
    n = S*2; im = avatar(lang, n, badge=False); m = Image.new("L", (n, n), 0); ImageDraw.Draw(m).ellipse([0, 0, n - 1, n - 1], fill=255); im.putalpha(m)
    return im.resize((S, S), Image.LANCZOS)

def main():
    for lang in MF.CHANNELS:
        for S, key in ((800, "yt_avatar"), (1080, "fb_avatar")):
            p = MF.path(lang, key); os.makedirs(os.path.dirname(p), exist_ok=True)
            avatar(lang, S).convert("RGB").save(p, optimize=True)
            avatar(lang, S, badge=False).convert("RGB").save(p.replace(".png", "-nobadge.png"), optimize=True)
        watermark(lang).save(MF.path(lang, "watermark"), optimize=True)
    # contact sheet, circle-cropped: 300 / 98 / 40 px
    sh = Image.new("RGB", (1500, 1380), (255, 255, 255)); d = ImageDraw.Draw(sh)
    for i, lang in enumerate(MF.CHANNELS):
        a = Image.open(MF.path(lang, "yt_avatar")); x, y = 20 + (i % 3)*500, 20 + (i // 3)*450
        for n, ox, oy in ((300, 0, 0), (98, 330, 60), (40, 359, 200)):
            im, m = circ(a, n); sh.paste(im, (x + ox, y + oy), m)
        w = Image.open(MF.path(lang, "watermark")).resize((80, 80), Image.LANCZOS); sh.paste(w, (x + 340, y + 270), w)
        d.text((x + 150, y + 325), lang, font=F.fnt(34), fill=(20, 20, 20), anchor="mt")
    sh.save(os.path.join(ROOT, "preview-circle.png"), optimize=True); print("ok")
if __name__ == "__main__": main()
