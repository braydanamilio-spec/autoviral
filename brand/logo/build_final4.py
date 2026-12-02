#!/usr/bin/env python3
"""final3: avatars + favicon set from the ChatGPT glass-tile art (brand/art/avatar-glass-tile.png).
Run: python3 brand/logo/build_final4.py  ->  brand/final3/{<lang>/yt-avatar-800.png,fb-avatar-1080.png, favicon/, logo/}, compare-avatar.png"""
import os, shutil, struct
from PIL import Image, ImageDraw, ImageFilter
import build_final2 as F, build_v3 as V
ROOT = os.path.abspath(os.path.join(F.ROOT, "..", "final3")); os.makedirs(ROOT, exist_ok=True)
ART = Image.open(os.path.join(F.ROOT, "..", "art", "avatar-glass-tile.png")).convert("RGB")
NAVY = (0, 5, 27); TB = (141, 153, 1101, 1095)      # tile bbox in the art

def avatar(lang, S, scale=1.0):
    """art scaled down on a flat navy canvas (seamless), tile centred -> safe in circle crop; language badge bottom-right of the tile"""
    im = Image.new("RGBA", (S, S), NAVY + (255,)); a = int(S*scale); art = ART.resize((a, a), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", (a, a), 255); ImageDraw.Draw(m).rectangle([0, 0, a-1, a-1], outline=0, width=2); m = m.filter(ImageFilter.GaussianBlur(a*0.02))
    art.putalpha(m); im.alpha_composite(art, ((S - a)//2, (S - a)//2))
    acc = F.ACC[lang]; d = ImageDraw.Draw(im); t = F.CODES[lang]; f = F.fnt(S*0.078); tw = d.textlength(t, font=f)
    pw, ph = tw + S*0.07, S*0.118; cx, cy = S*0.665, S*0.775
    lay = Image.new("RGBA", (S, S), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    gl = Image.new("RGBA", (S, S), (0, 0, 0, 0)); ImageDraw.Draw(gl).rounded_rectangle([cx - pw/2, cy - ph/2, cx + pw/2, cy + ph/2], radius=ph/2, fill=F.rgb(acc) + (170,)); gl = gl.filter(ImageFilter.GaussianBlur(ph*0.35)); im.alpha_composite(gl)
    dl.rounded_rectangle([cx - pw/2, cy - ph/2, cx + pw/2, cy + ph/2], radius=ph/2, fill=F.rgb(acc) + (255,), outline=(255, 255, 255, 230), width=max(2, int(S*0.004)))
    bb = f.getbbox(t); dl.text((cx - tw/2 - bb[0], cy - (bb[3] + bb[1])/2), t, font=f, fill=(8, 12, 28, 255)); im.alpha_composite(lay)
    return im

def tile_icon(size, radius=0.26, opaque=False, scale=1.0):
    """glass tile cropped from the art; transparent rounded corners (or navy square if opaque)"""
    x0, y0, x1, y1 = TB; w, h = x1-x0, y1-y0; side = max(w, h); cx, cy = (x0+x1)/2, (y0+y1)/2
    pad = side*0.012; box = (cx - side/2 + pad, cy - side/2 + pad, cx + side/2 - pad, cy + side/2 - pad)
    t = ART.crop(tuple(int(v) for v in box)).resize((int(size*scale), int(size*scale)), Image.LANCZOS).convert("RGBA")
    n = t.width; m = Image.new("L", (n*4, n*4), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, n*4-1, n*4-1], radius=n*4*radius, fill=255); t.putalpha(m.resize((n, n), Image.LANCZOS))
    if not opaque and scale == 1.0: return t
    bg = Image.new("RGBA", (size, size), NAVY + (255,)); bg.alpha_composite(t, ((size - n)//2, (size - n)//2)); return bg

def main():
    for lang in F.NAMES:
        d = os.path.join(ROOT, lang); os.makedirs(d, exist_ok=True)
        avatar(lang, 800).convert("RGB").save(os.path.join(d, "yt-avatar-800.png"), optimize=True); avatar(lang, 1080).convert("RGB").save(os.path.join(d, "fb-avatar-1080.png"), optimize=True)
    # vector kit (c6: simplified glass tile) -> favicon/logo
    V.kit("c6", channels=False); src = os.path.join(V.ROOT, "c6")
    for sub in ("favicon", "logo"):
        dst = os.path.join(ROOT, sub); shutil.rmtree(dst, ignore_errors=True); shutil.copytree(os.path.join(src, sub), dst)
    fav = os.path.join(ROOT, "favicon")
    # >=48px icons use the real glass art; 16/32 stay simplified vector
    tile_icon(48).save(os.path.join(fav, "favicon-48.png"))
    tile_icon(512, radius=0.26).save(os.path.join(fav, "android-chrome-512x512.png")); tile_icon(192).save(os.path.join(fav, "android-chrome-192x192.png"))
    tile_icon(180, radius=0.0, opaque=True, scale=0.86).convert("RGB").save(os.path.join(fav, "apple-touch-icon.png"))
    tile_icon(512, opaque=True, scale=0.62).convert("RGB").save(os.path.join(fav, "maskable-512x512.png"))
    tile_icon(150, opaque=True, scale=0.80).convert("RGB").save(os.path.join(fav, "mstile-150x150.png")); tile_icon(310, opaque=True, scale=0.80).convert("RGB").save(os.path.join(fav, "mstile-310x310.png"))
    V.write_ico(os.path.join(fav, "favicon.ico"), [os.path.join(fav, "favicon-%d.png" % n) for n in (16, 32, 48)])
    # before / after sheet
    sh = Image.new("RGB", (1920, 1100), (24, 28, 44)); dd = ImageDraw.Draw(sh); circ = lambda a, n: (a.resize((n, n), Image.LANCZOS), Image.new("L", (n, n), 0))
    def put(path, x, y, sizes=(300, 96, 48)):
        a = Image.open(path).convert("RGB"); xx = x
        for n in sizes:
            m = Image.new("L", (n*4, n*4), 0); ImageDraw.Draw(m).ellipse([0, 0, n*4-1, n*4-1], fill=255); m = m.resize((n, n), Image.LANCZOS)
            sh.paste(a.resize((n, n), Image.LANCZOS), (xx, y + (300 - n)//2), m); xx += n + 24
    dd.text((20, 10), "BEFORE (final2) — circle crop 300/96/48", font=F.fnt(30), fill=(244, 247, 251)); dd.text((980, 10), "AFTER (final3, ChatGPT glass tile)", font=F.fnt(30), fill=(244, 247, 251))
    for i, l in enumerate(("en", "vi")):
        put(os.path.join(F.ROOT, l, "yt-avatar-800.png"), 20, 60 + i*330); put(os.path.join(ROOT, l, "yt-avatar-800.png"), 980, 60 + i*330)
    x = 20
    for n in (16, 32, 48): 
        for bg in ((32, 33, 36), (241, 243, 244)):
            dd.rectangle([x-6, 740, x+n+6, 740+n+12], fill=bg); im = Image.open(os.path.join(fav, "favicon-%d.png" % n)).convert("RGBA"); sh.paste(im, (x, 746), im); x += n + 26
    for nm, sz in (("apple-touch-icon.png", 120), ("android-chrome-192x192.png", 120), ("maskable-512x512.png", 120)):
        im = Image.open(os.path.join(fav, nm)).convert("RGBA").resize((sz, sz), Image.LANCZOS); sh.paste(im, (x + 20, 730), im); x += sz + 30
    for i, nm in enumerate(("logo-horizontal-dark.png", "logo-horizontal-light.png")):
        im = Image.open(os.path.join(ROOT, "logo", nm)).convert("RGB"); sh.paste(im.resize((460, int(460*im.height/im.width))), (980 + i*470, 740))
    for i, l in enumerate(F.NAMES):
        a = Image.open(os.path.join(ROOT, l, "fb-avatar-1080.png")).convert("RGB"); sh.paste(a.resize((170, 170), Image.LANCZOS), (20 + i*190, 900))
    sh.save(os.path.join(ROOT, "compare-avatar.png")); print("ok")
if __name__ == "__main__": main()
