#!/usr/bin/env python3
"""QC for render/thumbs.py output: type size, safe area, overlap, contrast, word count, spelling source, file size.
  python3 scripts/qc_thumb.py out/thumbs/*.png      exit 1 if any image fails"""
import json, os, sys, unicodedata

MIN_MAIN = {"thumb": 110, "poster": 100}   # px at full size; 110 px on 1280 wide is still ~10 px cap height at 168 px wide
MIN_OTHER = 36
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


def check(png):
    from PIL import Image
    meta = json.load(open(png[:-4] + ".layout.json", encoding="utf-8")); kind = meta["kind"]; errs = []
    if Image.open(png).size != SIZE[kind]: errs.append("wrong size")
    if os.path.getsize(png) >= MAX_BYTES: errs.append("file >= 2 MB")
    texts = [i for i in meta["items"] if "text" in i]; main = [i for i in texts if i["role"] == "main"]
    if not main: errs.append("no headline")
    s = meta["safe"]
    for i in meta["items"]:
        x0, y0, x1, y1 = i["box"]; name = i.get("text") or i.get("logo")
        if x0 < s[0] or y0 < s[1] or x1 > s[2] or y1 > s[3]: errs.append(f"outside safe area: {name}")
    for i in texts:
        need = MIN_MAIN[kind] if i["role"] == "main" else MIN_OTHER
        if i["px"] < need: errs.append(f"type too small ({i['px']}<{need}px): {i['text']}")
        need_cr = 4.5 if i["role"] == "main" else 3.0
        cr = contrast(i["fg"], i["bg"])
        if cr < need_cr: errs.append(f"low contrast {cr:.1f}<{need_cr}: {i['text']}")
    for k, a in enumerate(meta["items"]):
        for b in meta["items"][k + 1:]:
            if _hit(a["box"], b["box"]): errs.append(f"overlap: {a.get('text') or a.get('logo')} / {b.get('text') or b.get('logo')}")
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
