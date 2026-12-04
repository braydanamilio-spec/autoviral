#!/usr/bin/env python3
"""QC for render/thumbs.py output: type size, safe area, overlap, contrast, word count, spelling source, file size.
  python3 scripts/qc_thumb.py out/thumbs/*.png      exit 1 if any image fails"""
import json, os, sys, unicodedata

MIN_MAIN = {"thumb": 110, "poster": 100}   # px at full size; 110 px on 1280 wide is still ~10 px cap height at 168 px wide
MIN_OTHER = 36
MIN_ART = {"thumb": .25, "poster": .15}   # share of the frame the focal illustration must occupy
MIN_ART_INK = .12                      # share of that box that must visibly differ from the background
SIZE = {"thumb": (1280, 720), "poster": (1080, 1920)}
MAX_BYTES = 2_000_000


def _lum(c):
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    r, g, b = (f(x / 255) for x in c)
    return .2126 * r + .7152 * g + .0722 * b


def contrast(a, b):
    hi, lo = sorted((_lum(a), _lum(b)), reverse=True)
    return (hi + .05) / (lo + .05)


def _hit(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def art_ink(png, box):
    """Share of pixels inside the art box that are clearly brighter than the dark background."""
    from PIL import Image
    g = Image.open(png).convert("L").crop(tuple(box)); h = g.histogram()
    return sum(h[60:]) / max(1, g.width * g.height)


def check(png):
    from PIL import Image
    meta = json.load(open(png[:-4] + ".layout.json", encoding="utf-8")); kind = meta["kind"]; errs = []
    if Image.open(png).size != SIZE[kind]: errs.append("wrong size")
    if os.path.getsize(png) >= MAX_BYTES: errs.append("file >= 2 MB")
    texts = [i for i in meta["items"] if "text" in i]; main = [i for i in texts if i["role"] == "main"]
    if not main: errs.append("no headline")
    s = meta["safe"]; arts = [i for i in meta["items"] if "art" in i]
    W, H = SIZE[kind]
    area = max([(b[2] - b[0]) * (b[3] - b[1]) / (W * H) for b in (a["box"] for a in arts)] or [0])
    if area < MIN_ART[kind]: errs.append(f"focal art too small ({area:.0%}<{MIN_ART[kind]:.0%})")
    elif Image.open(png).size == (W, H):
        ink = max(art_ink(png, a["box"]) for a in arts)
        if ink < MIN_ART_INK: errs.append(f"focal art nearly empty ({ink:.0%})")
    for i in meta["items"]:
        x0, y0, x1, y1 = i["box"]; name = i.get("text") or i.get("logo") or i.get("art")
        if x0 < s[0] or y0 < s[1] or x1 > s[2] or y1 > s[3]: errs.append(f"outside safe area: {name}")
    for i in texts:
        need = MIN_MAIN[kind] if i["role"] == "main" else MIN_OTHER
        if i["px"] < need: errs.append(f"type too small ({i['px']}<{need}px): {i['text']}")
        need_cr = 4.5 if i["role"] == "main" else 3.0
        cr = contrast(i["fg"], i["bg"])
        if cr < need_cr: errs.append(f"low contrast {cr:.1f}<{need_cr}: {i['text']}")
    for k, a in enumerate(meta["items"]):
        for b in meta["items"][k + 1:]:
            if {a.get("role"), b.get("role")} & {"label"} and ("art" in a or "art" in b): continue   # labels live inside the art
            if _hit(a["box"], b["box"]): errs.append(f"overlap: {a.get('text') or a.get('logo') or a.get('art')} / {b.get('text') or b.get('logo') or b.get('art')}")
    norm = lambda s_: unicodedata.normalize("NFC", s_).split()
    drawn = [w for i in main for w in norm(i["text"])]; want = [w for l in meta["words"] for w in norm(l)]
    if drawn != want: errs.append(f"headline differs from script: {' '.join(drawn)!r}")
    n = len(want); lo, hi = (2, 6) if kind == "thumb" else (2, 12)
    if not lo <= n <= hi: errs.append(f"headline has {n} words (want {lo}-{hi})")
    return errs


def main(paths):
    bad = 0
    for p in paths:
        e = check(p); bad += bool(e)
        print(("FAIL " if e else "PASS ") + os.path.basename(p) + ("" if not e else ": " + "; ".join(e)))
    return 1 if bad or not paths else 0


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
