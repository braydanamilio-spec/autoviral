#!/usr/bin/env python3
"""Cover art must not drop table columns: every content file (all languages) whose first table is drawn as a table or
cards/tree shows every column of its header. Also synthetic 2/3/4-column cases and the 5-column fallback."""
import glob, html, os, re, sys
ROOT = os.path.join(os.path.dirname(__file__), "..", "site"); sys.path.insert(0, ROOT)
import art

def words(svg): return re.sub(r"\s+", "", html.unescape(" ".join(re.findall(r"<text[^>]*>(.*?)</text>", svg, re.S))))

bad, n = [], 0
for cols in (2, 3, 4, 5):
    head = ["Col%d" % i for i in range(cols)]
    c = art.Canvas(False); ok = art.lay_table(c, {"table": [head, ["a"] * cols, ["b"] * cols]}, "#fff")
    if ok != (cols <= 4) or (ok and any(h not in words(c.svg("#fff", "t")) for h in head)): bad.append("synthetic %d columns" % cols)
for f in glob.glob(os.path.join(ROOT, "content", "*", "*", "*.md")):
    t = art.tables(open(f, encoding="utf-8").read())
    if not t or not 2 <= len(t[0][0]) <= 4: continue
    c = art.Canvas(False)
    if not art.lay_table(c, {"table": t[0]}, "#fff"): bad.append(f); continue
    n += 1; w = words(c.svg("#fff", "t"))
    missing = [h for h in t[0][0] if h.strip() and re.sub(r"\s+", "", h)[:2] not in w]
    if missing: bad.append("%s: columns missing %s" % (os.path.relpath(f, ROOT), missing))
print("covers: %d content tables checked, %d problems" % (n, len(bad)))
for b in bad[:20]: print("  " + b)
sys.exit(1 if bad else 0)
