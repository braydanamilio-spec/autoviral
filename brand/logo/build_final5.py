#!/usr/bin/env python3
"""final4: avatar art + 'AI/KI/IA' monogram text; favicon: 16px = big AI + spark, 32px = AI + steps, >=48px = glass art with AI.
Run: python3 brand/logo/build_final5.py -> brand/final4/"""
import os, shutil
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import build_final2 as F, build_final4 as B, build_v3 as V
ROOT = os.path.abspath(os.path.join(F.ROOT, "..", "final4")); os.makedirs(ROOT, exist_ok=True)
SRC = Image.open(os.path.join(F.ROOT, "..", "art", "avatar-glass-tile.png")).convert("RGB")
MONO = {"pt-BR": "IA", "en": "AI", "de": "KI", "fr": "IA", "vi": "AI"}
FONT = "/System/Library/Fonts/HelveticaNeue.ttc"

def art_text(code):
    """glass tile art + big white bold monogram in the empty top-left zone (clear of the sparkle and the steps)"""
    im = SRC.copy().convert("RGBA"); f = ImageFont.truetype(FONT, 360, index=1); bb = f.getbbox(code)
    x = 205 - bb[0]; y = 232 - bb[1]
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x + 7, y + 12), code, font=f, fill=(10, 20, 120, 150)); sh = sh.filter(ImageFilter.GaussianBlur(11)); im.alpha_composite(sh)
    gl = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(gl).text((x, y), code, font=f, fill=(190, 240, 255, 150)); gl = gl.filter(ImageFilter.GaussianBlur(16)); im.alpha_composite(gl)
    ImageDraw.Draw(im).text((x, y), code, font=f, fill=(255, 255, 255, 255))
    return im.convert("RGB")

def main():
    for lang in F.NAMES:
        B.ART = art_text(MONO[lang]); d = os.path.join(ROOT, lang); os.makedirs(d, exist_ok=True)
        B.avatar(lang, 800).convert("RGB").save(os.path.join(d, "yt-avatar-800.png"), optimize=True); B.avatar(lang, 1080).convert("RGB").save(os.path.join(d, "fb-avatar-1080.png"), optimize=True)
    # vector kits: c7 (AI + steps) for logo + 32px, c8 (big AI) for 16px / favicon.svg / pinned tab
    V.kit("c7", channels=False); V.kit("c8", channels=False)
    for sub in ("favicon", "logo"):
        dst = os.path.join(ROOT, sub); shutil.rmtree(dst, ignore_errors=True); shutil.copytree(os.path.join(V.ROOT, "c7", sub), dst)
    fav = os.path.join(ROOT, "favicon"); c8 = os.path.join(V.ROOT, "c8", "favicon")
    for n in ("favicon.svg", "safari-pinned-tab.svg", "favicon-16.png"): shutil.copy(os.path.join(c8, n), os.path.join(fav, n))
    B.ART = art_text("AI")
    B.tile_icon(48).save(os.path.join(fav, "favicon-48.png"))
    B.tile_icon(512).save(os.path.join(fav, "android-chrome-512x512.png")); B.tile_icon(192).save(os.path.join(fav, "android-chrome-192x192.png"))
    B.tile_icon(180, radius=0.0, opaque=True, scale=0.86).convert("RGB").save(os.path.join(fav, "apple-touch-icon.png"))
    B.tile_icon(512, opaque=True, scale=0.62).convert("RGB").save(os.path.join(fav, "maskable-512x512.png"))
    B.tile_icon(150, opaque=True, scale=0.80).convert("RGB").save(os.path.join(fav, "mstile-150x150.png")); B.tile_icon(310, opaque=True, scale=0.80).convert("RGB").save(os.path.join(fav, "mstile-310x310.png"))
    V.write_ico(os.path.join(fav, "favicon.ico"), [os.path.join(fav, "favicon-%d.png" % n) for n in (16, 32, 48)])
    sheet()

def sheet():
    sh = Image.new("RGB", (1920, 1180), (24, 28, 44)); dd = ImageDraw.Draw(sh)
    def put(path, x, y, sizes=(300, 96, 48)):
        a = Image.open(path).convert("RGB"); xx = x
        for n in sizes:
            m = Image.new("L", (n*4, n*4), 0); ImageDraw.Draw(m).ellipse([0, 0, n*4-1, n*4-1], fill=255); m = m.resize((n, n), Image.LANCZOS)
            sh.paste(a.resize((n, n), Image.LANCZOS), (xx, y + (300 - n)//2), m); xx += n + 24
    dd.text((20, 10), "BEFORE (final3)", font=F.fnt(30), fill=(244, 247, 251)); dd.text((980, 10), "AFTER (final4: monogram AI/KI/IA)", font=F.fnt(30), fill=(244, 247, 251))
    for i, l in enumerate(("en", "de")):
        put(os.path.join(ROOT, "..", "final3", l, "yt-avatar-800.png"), 20, 55 + i*320); put(os.path.join(ROOT, l, "yt-avatar-800.png"), 980, 55 + i*320)
    fav = os.path.join(ROOT, "favicon"); x = 20; y = 700
    dd.text((20, y - 34), "favicon 16 / 32 / 48 (1x on dark+light, then 8x) + apple / android / maskable", font=F.fnt(24), fill=(200, 210, 230))
    for n in (16, 32, 48):
        for bg in ((32, 33, 36), (241, 243, 244)):
            dd.rectangle([x-6, y-6, x+n+6, y+n+6], fill=bg); im = Image.open(os.path.join(fav, "favicon-%d.png" % n)).convert("RGBA"); sh.paste(im, (x, y), im); x += n + 26
    for n in (16, 32):
        im = Image.open(os.path.join(fav, "favicon-%d.png" % n)).convert("RGBA").resize((n*8, n*8), Image.NEAREST); sh.paste(im, (x + 10, y - 10), im); x += n*8 + 30
    for nm in ("apple-touch-icon.png", "android-chrome-192x192.png", "maskable-512x512.png"):
        im = Image.open(os.path.join(fav, nm)).convert("RGBA").resize((130, 130), Image.LANCZOS); sh.paste(im, (x + 10, y - 20), im); x += 150
    for i, nm in enumerate(("logo-horizontal-dark.png", "logo-horizontal-light.png")):
        im = Image.open(os.path.join(ROOT, "logo", nm)).convert("RGB"); sh.paste(im.resize((460, int(460*im.height/im.width))), (20 + i*480, 900))
    for i, l in enumerate(F.NAMES):
        a = Image.open(os.path.join(ROOT, l, "fb-avatar-1080.png")).convert("RGB"); sh.paste(a.resize((170, 170), Image.LANCZOS), (980 + i*185, 900))
    sh.save(os.path.join(ROOT, "compare-avatar.png")); print("ok")
if __name__ == "__main__": main()
