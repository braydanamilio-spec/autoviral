#!/usr/bin/env python3
"""Broken internal link check on site/public (href/src). Usage: check_links.py [public_dir]"""
import os, re, sys, urllib.parse
PUB = sys.argv[1] if len(sys.argv) > 1 else "site/public"
exists = lambda p: os.path.isfile(p) or os.path.isfile(os.path.join(p, "index.html"))
bad = {}; n = 0
for r, _, fs in os.walk(PUB):
    for f in fs:
        if not f.endswith(".html"): continue
        fp = os.path.join(r, f); h = open(fp, encoding="utf-8", errors="ignore").read()
        h = re.sub(r"<script.*?</script>|<!--.*?-->", "", h, flags=re.S)
        for m in re.finditer(r'(?:href|src)="([^"#?]+)', h):
            u = m.group(1).strip()
            if re.match(r"^(https?:|//|mailto:|tel:|data:|javascript:)", u): continue
            n += 1
            t = os.path.join(PUB, u.lstrip("/")) if u.startswith("/") else os.path.normpath(os.path.join(r, u))
            t = urllib.parse.unquote(t)
            if not exists(t): bad.setdefault(u, os.path.relpath(fp, PUB))
for u, src in sorted(bad.items())[:60]: print("BROKEN %s  (first seen in %s)" % (u, src))
print("links checked=%d broken=%d" % (n, len(bad))); sys.exit(1 if bad else 0)
