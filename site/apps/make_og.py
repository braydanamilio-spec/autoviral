#!/usr/bin/env python3
"""Generate 1200x630 OG images into static/og/ (needs Pillow + Arial; run on demand, PNGs are committed).
  python3 site/apps/make_og.py"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import compare
FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"; FR = "/System/Library/Fonts/Supplemental/Arial.ttf"
OUT = os.path.join(HERE, "static", "og"); os.makedirs(OUT, exist_ok=True)
W, H = 1200, 630
f = lambda p, n: ImageFont.truetype(p, n)

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur); return lines

def base():
    im = Image.new("RGB", (W, H), "#0a0e1a"); d = ImageDraw.Draw(im)
    for x in range(0, W, 48): d.line([(x, 0), (x, H)], fill="#0e1a2c")
    for y in range(0, H, 48): d.line([(0, y), (W, y)], fill="#0e1a2c")
    d.rectangle([0, 0, 14, H], fill="#22d3ee")
    return im, d

def card(name, kicker, title, sub, big=None, foot="aistepguide.com"):
    im, d = base()
    d.text((64, 52), kicker, font=f(FB, 30), fill="#22d3ee")
    y = 120 if not big else 110
    ft = f(FB, 64 if len(title) < 40 else 52)
    for ln in wrap(d, title, ft, W - 140)[:3]:
        d.text((64, y), ln, font=ft, fill="#e8edf8"); y += ft.size + 12
    if big:
        d.text((64, y + 16), big, font=f(FB, 110), fill="#facc15"); y += 150
    fs = f(FR, 30)
    for ln in wrap(d, sub, fs, W - 140)[:3]:
        d.text((64, y + 20), ln, font=fs, fill="#a3b0cb"); y += 42
    d.text((64, H - 70), foot, font=f(FR, 26), fill="#7d8bab")
    d.rounded_rectangle([W - 330, H - 84, W - 64, H - 40], 22, outline="#4ade80", width=2)
    d.text((W - 313, H - 77), "100% free · in your browser", font=f(FR, 22), fill="#4ade80")
    im.save(os.path.join(OUT, name + ".png"), optimize=True)

IDX = {"en": ("Free AI tools", "Token counter, cost calculator, prompt builder"), "vi": ("Công cụ AI miễn phí", "Đếm token, tính chi phí, tạo prompt")}
for lang in ("en", "vi"):
    ui = json.load(open(os.path.join(HERE, "i18n", lang + ".json"), encoding="utf-8"))
    card("hub-" + lang, "AI Step Guide", ui["idx_h1"], ui["idx_sub"])
    for t in os.listdir(os.path.join(HERE, "tools")):
        mp = os.path.join(HERE, "tools", t, "meta.json")
        if not os.path.exists(mp): continue
        c = json.load(open(mp, encoding="utf-8"))["lang"]; c = c.get(lang) or c["en"]
        card("tool-%s-%s" % (t, lang), "AI Step Guide · " + ui["nav_apps"], c["h1"], c["card"])
    s = compare.S[lang]
    card("compare-" + lang, "AI Step Guide", s["hub_h1"], s["hub_sub"])
M = {m["id"]: m for m in json.load(open(os.path.join(HERE, "data", "models.json"), encoding="utf-8"))["models"]}
for a, b in compare.PAIRS:
    A, B = M[a], M[b]
    card("cmp-%s-vs-%s" % (a, b), "AI model comparison", "%s vs %s" % (A["n"], B["n"]), "Output per 1M tokens: $%s vs $%s · Context: %s vs %s tokens" % (A["out"], B["out"], "{:,}".format(A["ctx"]), "{:,}".format(B["ctx"])),
         big="$%s vs $%s" % (A["in"], B["in"]), foot="aistepguide.com · big numbers = input $ per 1M tokens · verified %s" % max(A["verified"], B["verified"]))
print(len(os.listdir(OUT)), "images")
