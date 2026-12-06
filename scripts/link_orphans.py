#!/usr/bin/env python3
"""Every article needs >= 2 inbound editorial links (other articles' body @guide: links or front-matter `related:`) before it is published.
  link_orphans.py            report articles (en = reference language) with < 2 inbound, exit 1 if any
  link_orphans.py --apply    add each one to the `related:` of its 2 best topical neighbours (same category, shared tags),
                             as the 3rd entry so the neighbour's own top picks stay; the same id edit is applied in every language.
Neighbour choice: tag overlap, same category, least-loaded first. Ids are shared across languages, so one decision covers all 15."""
import collections, glob, os, re, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APPLY = "--apply" in sys.argv
NEED = 2


def load(lang="en"):
    M = {}
    for f in glob.glob(os.path.join(R, "site", "content", lang, "articles", "*.md")):
        t = open(f, encoding="utf-8").read()
        parts = t.split("---", 2)
        if len(parts) < 3: continue
        fm, body = parts[1], parts[2]
        g = lambda k: (re.search(r"^%s:\s*(.*)$" % k, fm, re.M) or [0, ""])[1].strip()
        if g("publish_at").startswith("2099"): held = True
        else: held = False
        M[g("id")] = {"f": f, "rel": [x.strip() for x in g("related").split(",") if x.strip()], "tags": set(filter(None, g("tagkeys").split("|"))), "cat": g("category"), "body": body, "held": held}
    return M


M = load()
inb = collections.defaultdict(set)
for i, m in M.items():
    for x in re.findall(r"@guide:([\w-]+)", m["body"]) + m["rel"]:
        if x != i: inb[x].add(i)
low = sorted((i for i in M if len(inb[i]) < NEED), key=lambda i: len(inb[i]))
if not low:
    print("every article has >= %d inbound editorial links" % NEED); sys.exit(0)
print("%d articles with < %d inbound: %s" % (len(low), NEED, ", ".join("%s(%d)" % (i, len(inb[i])) for i in low)))
if not APPLY: sys.exit(1)
load_ = collections.Counter()
edits = collections.defaultdict(list)     # source id -> orphan ids to insert
for i in low:
    need = NEED - len(inb[i])
    cands = sorted((j for j in M if j != i and not M[j]["held"] and i not in M[j]["rel"] and M[j]["cat"] == M[i]["cat"] or (j != i and not M[j]["held"] and i not in M[j]["rel"] and M[i]["tags"] & M[j]["tags"])),
                   key=lambda j: (-len(M[i]["tags"] & M[j]["tags"]), load_[j]))
    for j in cands[:need]:
        edits[j].append(i); load_[j] += 1
for lang in sorted(os.listdir(os.path.join(R, "site", "content"))):
    L = load(lang) if os.path.isdir(os.path.join(R, "site", "content", lang, "articles")) else {}
    for j, ids in edits.items():
        if j not in L: continue
        f = L[j]["f"]; t = open(f, encoding="utf-8").read()
        rel = L[j]["rel"][:]
        for i in ids:
            if i not in rel: rel.insert(min(2, len(rel)), i)
        t = re.sub(r"^related:.*$", "related: " + ", ".join(rel), t, count=1, flags=re.M)
        open(f, "w", encoding="utf-8").write(t)
print("edited related: in %d articles per language" % len(edits))
