#!/usr/bin/env python3
"""Channel brand kit v2 (YouTube + Facebook), one accent colour (cyan) for all 5 channels.
Output: brand/v2/<lang>/{yt-avatar-800,yt-banner-2560x1440,fb-avatar-1080,fb-cover-1640x624}[-alt].png + brand/v2/preview.png
Run: python3 brand/logo/build_channels_v2.py"""
import os, json
from PIL import Image, ImageDraw, ImageFont
import build_logo as L

ROOT = os.path.abspath(os.path.join(L.HERE, ".."))
F = "/System/Library/Fonts/HelveticaNeue.ttc"
fnt = lambda s, b=True: ImageFont.truetype(F, int(s), index=1 if b else 0)
copy = json.load(open(os.path.join(ROOT, "channels.copy.json")))
NAMES = {"pt-BR": "IA na Prática", "en": "AI Step by Step", "de": "KI Schritt für Schritt", "fr": "L'IA pas à pas", "vi": "AI Từng Bước"}
TAGS = {"pt-BR": "IA explicada em 60 segundos", "en": "AI explained in 60 seconds", "de": "KI einfach erklärt in 60 Sekunden",
        "fr": "L'IA expliquée en 60 secondes", "vi": "AI giải thích trong 60 giây"}
CODES = {"pt-BR": "PT", "en": "EN", "de": "DE", "fr": "FR", "vi": "VI"}
DARK = dict(bg=L.BG, grid="#0d1324", ghost=("#0e2a36", "#16303f"), name=L.WHITE, tag=L.MUTED, bar=L.CYAN, spark="#ffffff", code=L.CYAN)
LIGHT = dict(bg="#f4f7fb", grid="#e8edf5", ghost=("#d4eef2", "#dde6f0"), name=L.INK, tag="#5b6788", bar=L.TEAL, spark=L.INK, code=L.TEAL)
rgb = L.hexrgb

def canvas(W, H, th, grid=None):
    im = Image.new("RGBA", (W, H), rgb(th["bg"]) + (255,))
    if grid:
        d = ImageDraw.Draw(im)
        for x in range(0, W, grid): d.line([(x, 0), (x, H)], fill=rgb(th["grid"]))
        for y in range(0, H, grid): d.line([(0, y), (W, y)], fill=rgb(th["grid"]))
    return im

def put_mark(im, x, y, h, th, ss=3, bar=None, spark=None):
    """visible mark box top-left (x,y), visible height h"""
    el, w = L.mark_at(0, 0, h, bar=bar or th["bar"], spark=spark or th["spark"])
    el = L.tf(el, x, y, 1)
    pad = int(h * 0.05)
    layer = L.raster(el, im.width, im.height, None, ss=ss if im.width <= 1700 else 2)
    im.alpha_composite(layer); return w

# ---------- avatars ----------
def avatar(lang, S, variant):
    th = DARK if variant == "a" else dict(DARK, bg=L.CYAN, bar=L.INK, spark=L.INK, code=L.INK)
    im = canvas(S, S, th)
    h = S * 0.50; s = h / L.MH; w = L.MW * s
    y = S * (0.19 if variant == "a" else 0.25)
    put_mark(im, (S - w) / 2, y, h, th)
    if variant == "a":
        d = ImageDraw.Draw(im); t = CODES[lang]; ft = fnt(S * 0.095)
        tw = d.textlength(t, font=ft); d.text(((S - tw) / 2, S * 0.755), t, font=ft, fill=rgb(L.CYAN))
    return im

# ---------- banners ----------
def banner(lang, W, H, safe_w, safe_h, variant, ghost=True):
    th = DARK if variant == "a" else LIGHT
    im = canvas(W, H, th, grid=int(H / 18))
    if False:   # large low-contrast steps on the right, outside the safe area
        gh = H * 0.78; gs = gh / L.MH; gx = W - (W - safe_w) / 2 + (W - safe_w) * 0.02 - 0.0
        el = L.tf(L.mark(bar=th["ghost"][0], spark=th["ghost"][1]), gx - L.X0 * gs, H * 0.12 - L.Y0 * gs, gs)
        im.alpha_composite(L.raster(el, W, H, None, ss=2))
        gx2 = (W - safe_w) / 2 - L.MW * gs * 0.80
        el = L.tf(L.mark(bar=th["ghost"][0], spark=th["ghost"][1]), gx2 - L.X0 * gs, H * 0.12 - L.Y0 * gs, gs)
        im.alpha_composite(L.raster(el, W, H, None, ss=2))
    d = ImageDraw.Draw(im)
    name, tag = NAMES[lang], TAGS[lang]
    mh = safe_h * 0.62; ms = mh / L.MH; mw = L.MW * ms; gap = safe_h * 0.16
    nsz = safe_h * 0.40
    while True:
        fn = fnt(nsz); fg = fnt(nsz * 0.36, False)
        tw = max(d.textlength(name, font=fn), d.textlength(tag, font=fg))
        if mw + gap + tw <= safe_w * 0.96: break
        nsz *= 0.96
    total = mw + gap + tw; x0 = (W - total) / 2; cy = H / 2
    my = cy - mh / 2
    put_mark(im, x0, my, mh, th)
    tx = x0 + mw + gap
    nb = fn.getbbox(name); gb = fg.getbbox(tag)
    block = (nb[3] - nb[1]) + nsz * 0.28 + (gb[3] - gb[1])
    ty = cy - block / 2
    d.text((tx, ty - nb[1]), name, font=fn, fill=rgb(th["name"]))
    d.text((tx, ty + (nb[3] - nb[1]) + nsz * 0.28 - gb[1]), tag, font=fg, fill=rgb(th["tag"]))
    return im

def save(im, lang, name):
    p = os.path.join(ROOT, "v2", lang); os.makedirs(p, exist_ok=True)
    im.convert("RGB").save(os.path.join(p, name + ".png"), optimize=True)

def main():
    for lang in NAMES:
        for v, sfx in (("a", ""), ("b", "-alt")):
            save(avatar(lang, 800, v), lang, "yt-avatar-800" + sfx)
            save(avatar(lang, 1080, v), lang, "fb-avatar-1080" + sfx)
            save(banner(lang, 2560, 1440, 1546, 423, v), lang, "yt-banner-2560x1440" + sfx)
            save(banner(lang, 1640, 624, 1000, 400, v, ghost=True), lang, "fb-cover-1640x624" + sfx)
    preview()

def preview():
    langs = list(NAMES); pv = Image.new("RGB", (2000, 2300), (24, 28, 44)); d = ImageDraw.Draw(pv)
    d.text((30, 20), "Brand kit v2 — main (top) vs alt, avatar 48px tests, banner safe-area 1546x423 (red = safe box)", font=fnt(30), fill=(244, 247, 251))
    y = 80
    for lang in langs:
        p = os.path.join(ROOT, "v2", lang); x = 30
        for sfx in ("", "-alt"):
            av = Image.open(os.path.join(p, "yt-avatar-800%s.png" % sfx)).convert("RGB")
            m = Image.new("L", (800, 800), 0); ImageDraw.Draw(m).ellipse([0, 0, 799, 799], fill=255)
            for sz in (160, 96, 48):
                t = av.resize((sz, sz), Image.LANCZOS); mm = m.resize((sz, sz), Image.LANCZOS); pv.paste(t, (x, y), mm); x += sz + 14
            x += 10
        for sfx in ("", "-alt"):
            bn = Image.open(os.path.join(p, "yt-banner-2560x1440%s.png" % sfx)).convert("RGB").resize((256, 144), Image.LANCZOS)
            # safe box overlay
            dd = ImageDraw.Draw(bn); sx = (256 - 154.6) / 2; sy = (144 - 42.3) / 2; dd.rectangle([sx, sy, sx + 154.6, sy + 42.3], outline=(255, 60, 60))
            pv.paste(bn, (x, y)); x += 270
            fc = Image.open(os.path.join(p, "fb-cover-1640x624%s.png" % sfx)).convert("RGB").resize((300, 114), Image.LANCZOS); pv.paste(fc, (x, y)); x += 314
        y += 170
    # large views of main banner/cover for en and vi
    for lang in ("de", "vi"):
        bn = Image.open(os.path.join(ROOT, "v2", lang, "yt-banner-2560x1440.png")).convert("RGB").resize((960, 540), Image.LANCZOS); pv.paste(bn, (30 if lang == "de" else 1010, y + 10))
    y += 560
    for lang in ("en", "fr"):
        fc = Image.open(os.path.join(ROOT, "v2", lang, "fb-cover-1640x624-alt.png")).convert("RGB").resize((960, 365), Image.LANCZOS); pv.paste(fc, (30 if lang == "en" else 1010, y + 10))
    pv.crop((0, 0, 2000, y + 400)).save(os.path.join(ROOT, "v2", "preview.png"))

if __name__ == "__main__":
    main(); print("ok")
