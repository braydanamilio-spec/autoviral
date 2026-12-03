#!/usr/bin/env python3
"""Generate 1200x630 OG images for every language into static/og/ (PNGs are committed; run on demand on macOS).
Text is drawn by og_render.swift (CoreText), so Arabic, Hindi, Thai and CJK are shaped correctly.
  python3 site/apps/make_og.py"""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_apps as B
import compare
from PIL import Image
OUT = os.path.join(HERE, "static", "og"); os.makedirs(OUT, exist_ok=True)
J = lambda *p: json.load(open(os.path.join(HERE, *p), encoding="utf-8"))
M = {m["id"]: m for m in J("data", "models.json")["models"]}
cards = []
for lang in B.LANGS:
    rtl = lang in B.RTL
    if lang in ("en", "vi"):
        ui = J("i18n", lang + ".json"); s = compare.S[lang]
        tool = lambda t: J("tools", t, "meta.json")["lang"][lang]
    else:
        bd = B.BUNDLES[lang]; ui = bd["common"]; s = bd["compare"]
        tool = lambda t, bd=bd: bd["tools"][t]["lang"]
    num = lambda n: compare.num(n, lang)
    badge = "%s · %s" % (ui["free_badge"], ui["local_badge"])
    def card(name, kicker, title, sub, big=None, foot="aistepguide.com"):
        cards.append(dict(name="%s-%s" % (name, lang), kicker=kicker, title=title, sub=sub, big=big, foot=foot, badge=badge, rtl=rtl))
    card("hub", "AI Step Guide", ui["idx_h1"], ui["idx_sub"])
    for t in B.TOOLS:
        if not os.path.exists(os.path.join(HERE, "tools", t, "meta.json")) or not B._dash.allowed(t, lang): continue
        c = tool(t)
        card("tool-" + t, "AI Step Guide · " + ui["nav_apps"], c["h1"], c["card"])
    card("compare", "AI Step Guide", s["hub_h1"], s["hub_sub"])
# model-pair cards carry no words (names, prices, ISO date): one image serves all 15 languages
for a, b in compare.PAIRS:
    A, Bm = M[a], M[b]
    cards.append(dict(name="cmp-%s-vs-%s" % (a, b), kicker="AI Step Guide", title="%s  ↔  %s" % (A["n"], Bm["n"]),
                      sub="$%s · $%s   ↔   $%s · $%s   / 1M" % (A["in"], A["out"], Bm["in"], Bm["out"]),
                      big="$%s  ↔  $%s" % (A["in"], Bm["in"]), foot="aistepguide.com · %s" % max(A["verified"], Bm["verified"]), badge="", rtl=False))
spec = os.path.join(tempfile.gettempdir(), "og_spec.json")
json.dump(cards, open(spec, "w", encoding="utf-8"), ensure_ascii=False)
env = dict(os.environ, CLANG_MODULE_CACHE_PATH=os.path.join(tempfile.gettempdir(), "swift-mc"))
subprocess.run(["swift", os.path.join(HERE, "og_render.swift"), spec, OUT], check=True, env=env)
for c in cards:   # 16-colour palette PNG: flat design, keeps public/ under the size budget
    p = os.path.join(OUT, c["name"] + ".png")
    Image.open(p).convert("RGB").quantize(colors=16, method=Image.Quantize.MEDIANCUT).save(p, optimize=True)
keep = {c["name"] + ".png" for c in cards}
for f in os.listdir(OUT):
    if f.endswith(".png") and f not in keep: os.remove(os.path.join(OUT, f))
print(len(cards), "images")
