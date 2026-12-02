#!/usr/bin/env python3
"""Contact sheet: every asset at real size + zoomed legibility checks. Output: contact-sheet.png"""
import os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); P = lambda *a: os.path.join(H, *a)
F = "/System/Library/Fonts/HelveticaNeue.ttc"
ft = lambda s, b=True: ImageFont.truetype(F, s, index=1 if b else 0)
W, Hh = 2000, 2330
sh = Image.new("RGB", (W, Hh), (24, 28, 44)); d = ImageDraw.Draw(sh)
def lab(x, y, t): d.text((x, y), t, font=ft(22, False), fill=(150, 165, 200))
def put(im, x, y, bg=None, size=None, label=None):
    im = (Image.open(im) if isinstance(im, str) else im).convert("RGBA")
    if size: im = im.resize(size, Image.LANCZOS if size[0] < im.width else Image.NEAREST)
    if bg: d.rectangle([x-8, y-8, x+im.width+8, y+im.height+8], fill=bg)
    sh.paste(im, (x, y), im)
    if label: lab(x, y + im.height + 14, label)
    return im.width
d.text((40, 24), "AI Step Guide — logo system contact sheet", font=ft(44), fill=(244, 247, 251))
# row 1: primary logos
x = 40; y = 100
for nm, w in (("logo-horizontal-dark", 560), ("logo-horizontal-light", 560), ("logo-stacked-dark", 300), ("logo-stacked-light", 300)):
    im = Image.open(P("png", nm + ".png")); h = int(im.height * w / im.width)
    put(im, x, y, size=(w, h), label=nm); x += w + 30
# row 2: mono + mark
x = 40; y = 420
for nm, bg in (("mark-dark", None), ("mark-light", (255,255,255)), ("mark-mono-black", (255,255,255)), ("mark-mono-white", (10,14,26))):
    im = Image.open(P("png", nm + ".png")); put(im, x, y, bg, (200, int(im.height*200/im.width)), nm); x += 260
for nm, bg in (("logo-horizontal-mono-black", (255,255,255)), ("logo-horizontal-mono-white", (10,14,26))):
    im = Image.open(P("png", nm + ".png")); put(im, x, y + 40, bg, (420, int(im.height*420/im.width)), nm); x += 460
# row 3: favicon legibility: real size on dark/light + 8x zoom
y = 720; lab(40, y - 36, "FAVICONS — real size (1x) on browser-tab greys, then 8x nearest-neighbour")
x = 40
for n in (16, 32, 48):
    im = Image.open(P("favicon", "favicon-%d.png" % n))
    for bg in ((32, 33, 36), (241, 243, 244)):
        put(im, x, y, bg); x += n + 30
x += 20
for n in (16, 32, 48):
    im = Image.open(P("favicon", "favicon-%d.png" % n)); put(im, x, y, (10,14,26), (n*8 if n < 48 else 192, n*8 if n < 48 else 192), "%dpx x8" % n); x += (n*8 if n < 48 else 192) + 30
# ico frames
from struct import unpack
data = open(P("favicon", "favicon.ico"), "rb").read(); cnt = unpack("<H", data[4:6])[0]
lab(x, y, "favicon.ico frames: %d" % cnt)
# row 4: touch/android/maskable/mstile
y = 1100; x = 40; lab(40, y - 36, "APP ICONS — real size")
put(P("favicon", "apple-touch-icon.png"), x, y, label="apple-touch 180"); x += 220
put(P("favicon", "android-chrome-192x192.png"), x, y, label="android 192"); x += 232
put(P("favicon", "android-chrome-512x512.png"), x, y, size=(256, 256), label="android 512 (@0.5)"); x += 296
mk = Image.open(P("favicon", "maskable-512x512.png")).convert("RGBA").resize((256, 256), Image.LANCZOS)
m = Image.new("L", (256, 256), 0); ImageDraw.Draw(m).ellipse([0, 0, 255, 255], fill=255); mk.putalpha(m)
put(mk, x, y, label="maskable 512, circle crop"); x += 296
put(P("favicon", "mstile-150x150.png"), x, y, label="mstile 150"); x += 190
d.rectangle([x, y, x+200, y+180], outline=(60, 70, 100)); pin = Image.new("RGBA", (200, 180), (255, 255, 255, 255))
x += 240
# pinned tab (render by drawing mark in black from png mark-mono-black)
mm = Image.open(P("png", "mark-mono-black.png")); put(mm, x, y, (255,255,255), (160, int(mm.height*160/mm.width)), "pinned-tab (mono)")
# row 5: social
y = 1480; lab(40, y - 36, "SOCIAL CARDS (@0.6)")
x = 40
for nm in ("og-default.png", "twitter-card.png"):
    im = Image.open(P("favicon", nm)); put(im.convert('RGBA'), x, y, size=(int(im.width*.6), int(im.height*.6)), label=nm); x += int(im.width*.6) + 40
# row 6: channels
y = 2010; lab(40, y - 36, "CHANNEL VARIANTS — avatar (@0.25 = 200px) and watermark 150px (on dark/light video)")
x = 40
for lg in ("pt-BR", "en", "de", "fr", "vi"):
    put(P("channels", "avatar.%s.png" % lg), x, y, size=(200, 200), label=lg)
    wm = Image.open(P("channels", "watermark.%s.png" % lg)).resize((150, 150), Image.LANCZOS)
    put(wm, x + 215, y, (60, 80, 60), None); x += 372
sh.save(P("contact-sheet.png")); print("sheet ok")
