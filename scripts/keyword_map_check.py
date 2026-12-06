#!/usr/bin/env python3
"""docs/KEYWORD-MAP.md: every article owns ONE primary query; two articles in the same language must not own the same (or a near-identical) one.
Fails (exit 1) on: an identical primary keyword, token overlap >= 0.8 (Jaccard) between two primaries.
Warns on clusters (agent, MCP, n8n, prompt, model) with 3+ primaries and on articles missing from the map (--fix appends them from their first anchor). Usage: keyword_map_check.py"""
import collections, glob, itertools, os, re, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STOP = set("a an the to of for in on and or is are how what with your you my vs la là gì và của cho với một các cách bằng khi không có cần".split())
tk = lambda s: frozenset(w for w in re.findall(r"\w+", s.lower()) if w not in STOP)
sec, rows = None, collections.defaultdict(list)
for line in open(os.path.join(R, "docs", "KEYWORD-MAP.md"), encoding="utf-8"):
    m = re.match(r"## (\w\w): ", line)
    if m: sec = m.group(1); continue
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if sec and len(c) >= 4 and not c[0].startswith(("article", "---")):
        rows[sec].append((c[0], c[2]))
fails = []
for lang, rs in rows.items():
    seen = collections.defaultdict(list)
    for a, k in rs:
        if k: seen[tk(k)].append(a)
    for t, v in seen.items():
        if len(v) > 1: fails.append("%s: same primary query owned by %s" % (lang, ", ".join(v)))
    for (a, x), (b, y) in itertools.combinations([(a, k) for a, k in rs if k], 2):
        p, q = tk(x), tk(y)
        if p and q and p != q and len(p & q) / len(p | q) >= 0.8: fails.append("%s: near-identical primary queries: %s '%s' / %s '%s'" % (lang, a, x, b, y))
    for topic in ("agent", "mcp", "n8n", "prompt", "model"):   # clusters the audit flagged: several articles can drift to one intent
        v = [(a, k) for a, k in rs if topic in k.lower()]
        if len(v) >= 3: print("::warning title=keyword-map::%s: %d primary queries mention '%s' (check each has its own intent): %s" % (lang, len(v), topic, "; ".join("%s = %s" % x for x in v[:6])))
mapped = {l: {a for a, _ in rs} for l, rs in rows.items()}
for lang in ("en", "vi"):
    miss = [os.path.basename(f)[:-3] for f in glob.glob(os.path.join(R, "site", "content", lang, "articles", "*.md")) if os.path.basename(f)[:-3] not in mapped.get(lang, set())]
    if miss: print("::warning title=keyword-map::%d %s articles not in docs/KEYWORD-MAP.md: %s" % (len(miss), lang, ", ".join(sorted(miss)[:8])))
if "--fix" in sys.argv:
    doc = open(os.path.join(R, "docs", "KEYWORD-MAP.md"), encoding="utf-8").read()
    for lang in ("en", "vi"):
        add = []
        for f in sorted(glob.glob(os.path.join(R, "site", "content", lang, "articles", "*.md"))):
            slug = os.path.basename(f)[:-3]
            if slug in mapped.get(lang, set()): continue
            fm = open(f, encoding="utf-8").read().split("---", 2)[1]
            an = [x.strip() for x in ((re.search(r"^anchors:\s*(.*)$", fm, re.M) or [0, ""])[1]).split("|") if x.strip()]
            pa = (re.search(r"^publish_at:\s*(\S+)", fm, re.M) or [0, "live"])[1][:10]
            if an: add.append("| %s | %s | %s | %s | (not queried) | do a task |" % (slug, pa, an[0], ", ".join(an[1:])))
        if add:
            m = re.search(r"(## %s: .*?\n(?:.*\n)*?)(\n## |\Z)" % lang, doc)
            doc = doc[:m.end(1)].rstrip("\n") + "\n" + "\n".join(add) + "\n" + doc[m.end(1):]
    open(os.path.join(R, "docs", "KEYWORD-MAP.md"), "w", encoding="utf-8").write(doc)
    print("appended missing rows; re-run to check")
for f in fails: print("::error title=keyword-map::" + f)
print("keyword map: %d languages, %d problem(s)" % (len(rows), len(fails)))
sys.exit(1 if fails else 0)
