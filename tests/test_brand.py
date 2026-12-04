#!/usr/bin/env python3
"""Brand manifest check: files exist with the right size, avatars are the approved final6 set (full bleed, no dark rim),
and names/handles agree with the copy files. Run: python3 tests/test_brand.py"""
import json, os, sys
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brand"))
import manifest as MF

SIZES = {"yt_avatar": (800, 800), "fb_avatar": (1080, 1080), "banner": (2560, 1440), "cover": (1640, 624), "watermark": (300, 300)}
errors = []
for lang, c in MF.CHANNELS.items():
    for key, size in SIZES.items():
        p = c.get(key, "")
        if not p or not os.path.isfile(MF.path(lang, key)):
            errors.append("%s %s: missing %s" % (lang, key, p)); continue
        if key in ("yt_avatar", "fb_avatar", "watermark") and not p.startswith("brand/final6/%s/" % lang):
            errors.append("%s %s: old or foreign avatar path %s" % (lang, key, p))
        im = Image.open(MF.path(lang, key))
        if im.size != size:
            errors.append("%s %s: size %s, want %s" % (lang, key, im.size, size))
        elif key.endswith("avatar"):
            im = im.convert("RGB"); n = im.width
            edge = [(i, j) for i in range(0, n, 4) for j in (0, n - 1)] + [(j, i) for i in range(0, n, 4) for j in (0, n - 1)]
            if min(max(im.getpixel(q)) for q in edge + [(n - 1, n - 1)]) < 180:
                errors.append("%s %s: dark rim" % (lang, key))
seen = {}
for f in ("channels.copy.json", "channels.new.copy.json"):
    seen.update(json.load(open(os.path.join(MF.ROOT, "brand", f), encoding="utf-8")))
if set(seen) != set(MF.CHANNELS):
    errors.append("languages differ between manifest and copy files: %s" % (set(seen) ^ set(MF.CHANNELS)))
for lang, c in MF.CHANNELS.items():
    for k in ("name", "handle"):
        if lang in seen and seen[lang][k] != c[k]:
            errors.append("%s: %s differs from copy file" % (lang, k))
print("\n".join(errors) or "brand manifest OK (%d channels)" % len(MF.CHANNELS))
sys.exit(1 if errors else 0)
