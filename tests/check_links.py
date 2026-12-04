#!/usr/bin/env python3
"""Broken internal link + raw markdown check on site/public (href/src). Usage: check_links.py [public_dir]"""
import os, re, sys, urllib.parse
PUB = sys.argv[1] if len(sys.argv) > 1 else "site/public"
exists = lambda p: os.path.isfile(p) or os.path.isfile(os.path.join(p, "index.html"))
bad = {}; n = 0; raw = []
RAW = re.compile(r"!<a |!\[[^\]<>]*\]\(|\]\((?:https?:/|/)[^)\s<]*\)")   # markdown that reached the page as text
for r, _, fs in os.walk(PUB):
    for f in fs:
        if not f.endswith(".html"): continue
        fp = os.path.join(r, f); h = open(fp, encoding="utf-8", errors="ignore").read()
        h = re.sub(r"<script.*?</script>|<!--.*?-->", "", h, flags=re.S)
        m = RAW.search(re.sub(r"<(pre|code|style|textarea)\b.*?</\1>|<[a-z][^>]*>", lambda x: x.group(0) if x.group(0).startswith("<a ") else " ", h, flags=re.S))
        if m: raw.append((os.path.relpath(fp, PUB), m.group(0)[:80]))
        for m in re.finditer(r'(?:href|src)="([^"#?]+)', h):
            u = m.group(1).strip()
            if re.match(r"^(https?:|//|mailto:|tel:|data:|javascript:)", u): continue
            n += 1
            t = os.path.join(PUB, u.lstrip("/")) if u.startswith("/") else os.path.normpath(os.path.join(r, u))
            t = urllib.parse.unquote(t)
            if not exists(t): bad.setdefault(u, os.path.relpath(fp, PUB))
for u, src in sorted(bad.items())[:60]: print("BROKEN %s  (first seen in %s)" % (u, src))
for p, x in raw[:30]: print("RAW-MARKDOWN %s  %s" % (p, x))
print("links checked=%d broken=%d raw_markdown=%d" % (n, len(bad), len(raw))); sys.exit(1 if bad or raw else 0)
