#!/usr/bin/env python3
"""Banner/cover on top of the ChatGPT-made art (brand/art/banner-bg-stairs-1672x941.png).
Run: python3 brand/logo/build_final3.py   -> brand/final2/<lang>/{yt-banner-2560x1440,fb-cover-1640x624}.png
(the earlier procedural versions are kept as *-procedural.png)"""
import os, shutil
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import build_final2 as F
ART = os.path.join(F.ROOT, "..", "art", "banner-bg-stairs-1672x941.png")

def art_bg(W, H, crop_y=None):
    a = Image.open(ART).convert("RGBA")
    if crop_y is None:                       # full 16:9
        im = a.resize((W, H), Image.LANCZOS)
    else:                                    # wide crop (FB cover): scale to width, take a band
        s = W / a.width; r = a.resize((W, int(a.height*s)), Image.LANCZOS); y0 = int(crop_y*s); im = r.crop((0, y0, W, y0 + H))
    return im.filter(ImageFilter.UnsharpMask(radius=2, percent=40, threshold=2))

def scrim(im, W, H, sw, sh, strength):
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    d.ellipse([(W - sw)/2 - sw*0.04, (H - sh)/2 - sh*0.45, (W + sw)/2 + sw*0.04, (H + sh)/2 + sh*0.45], fill=int(255*strength))
    m = m.filter(ImageFilter.GaussianBlur(sh*0.55))
    dark = Image.new("RGBA", (W, H), (4, 7, 18, 255)); dark.putalpha(m); im.alpha_composite(dark)

def banner(lang, W, H, sw, sh, crop_y=None):
    acc = F.ACC[lang]; im = art_bg(W, H, crop_y)
    tint = Image.new("RGBA", (W, H), F.rgb(acc) + (20,)); im.alpha_composite(tint)          # subtle per-language colour overlay
    F.glow(im, W*0.5, H*0.5, sh*1.8, acc, 0.09)
    scrim(im, W, H, sw, sh, 0.6)
    F.lockup2(im, W, H, sw, sh, lang, acc)
    return im

def main():
    for lang in F.NAMES:
        d = os.path.join(F.ROOT, lang)
        for nm in ("yt-banner-2560x1440", "fb-cover-1640x624"):
            p = os.path.join(d, nm + ".png"); q = os.path.join(d, nm + "-procedural.png")
            if os.path.exists(p) and not os.path.exists(q): shutil.copy(p, q)
        banner(lang, 2560, 1440, 1546, 423).convert("RGB").save(os.path.join(d, "yt-banner-2560x1440.png"), optimize=True)
        banner(lang, 1640, 624, 1000, 400, crop_y=100).convert("RGB").save(os.path.join(d, "fb-cover-1640x624.png"), optimize=True)
    # before/after sheet
    sh = Image.new("RGB", (1920, 1500), (24, 28, 44))
    for i, l in enumerate(("vi", "en")):
        sh.paste(Image.open(os.path.join(F.ROOT, l, "yt-banner-2560x1440-procedural.png")).resize((960, 540)), (i*960, 20)); sh.paste(Image.open(os.path.join(F.ROOT, l, "yt-banner-2560x1440.png")).resize((960, 540)), (i*960, 580))
    for i, l in enumerate(("de", "fr")):
        sh.paste(Image.open(os.path.join(F.ROOT, l, "fb-cover-1640x624.png")).resize((960, 365)), (i*960, 1130))
    sh.save(os.path.join(F.ROOT, "compare-art.png"))
    for i, l in enumerate(F.NAMES):   # safe-area crops
        Image.open(os.path.join(F.ROOT, l, "yt-banner-2560x1440.png")).crop((507, 508, 2053, 931)).save(os.path.join(F.ROOT, "safe-%s.png" % l))
    print("ok")
if __name__ == "__main__": main()
