#!/usr/bin/env python3
"""Weekly CTR review from a Search Console export (Performance -> Export -> CSV / the zip's Queries.csv, Pages.csv). stdlib only.
No Search Console data is fetched here (that needs the owner's login); drop the export in a folder or pass the files.

  gsc_ctr.py <export dir | Queries.csv> [--min-impr 50] [--max-ctr 2] [--pages Pages.csv] [--keep] [--md out.md]

* Queries with >= min-impr impressions and CTR < max-ctr %  -> rewrite title/description of the page that ranks (list, best first by lost clicks).
* Position 8-20 with impressions                            -> "striking distance": improve content/internal links first.
* --keep (needs Pages.csv): pages with any impression that a thin-page rule would noindex (tag < 3 articles, /apps/c/) are printed as
  paths for config/seo_keep_indexed.txt, so the rule never cuts a page that already has impressions.
Never reads CTR as a promise: low impressions are noise; act only on queries over the threshold."""
import argparse, csv, glob, io, os, re, sys

ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("--min-impr", type=int, default=50)
ap.add_argument("--max-ctr", type=float, default=2.0)
ap.add_argument("--pages")
ap.add_argument("--keep", action="store_true")
ap.add_argument("--md")
o = ap.parse_args()


def rows(path):
    raw = open(path, encoding="utf-8-sig").read()
    return list(csv.DictReader(io.StringIO(raw)))


def num(x):
    x = (x or "").replace("%", "").replace(",", "").strip()
    try: return float(x)
    except ValueError: return 0.0


def col(r, *names):
    for k in r:
        if k.strip().lower() in names: return r[k]
    return ""


qf = o.src if os.path.isfile(o.src) else next(iter(glob.glob(os.path.join(o.src, "Quer*.csv")) + glob.glob(os.path.join(o.src, "*uer*.csv"))), None)
pf = o.pages or (next(iter(glob.glob(os.path.join(o.src, "Pag*.csv"))), None) if os.path.isdir(o.src) else None)
if not qf: sys.exit("no Queries.csv found in " + o.src)
out = ["# CTR review", ""]
Q = []
for r in rows(qf):
    q = col(r, "top queries", "query", "queries")
    im, ck, pos = num(col(r, "impressions")), num(col(r, "clicks")), num(col(r, "position"))
    ctr = num(col(r, "ctr")) if col(r, "ctr") else (100 * ck / im if im else 0)
    if q and im: Q.append((q, ck, im, ctr, pos))
low = sorted((x for x in Q if x[2] >= o.min_impr and x[3] < o.max_ctr), key=lambda x: -(x[2] * (o.max_ctr - x[3])))
out += ["## CTR < %.1f%% with >= %d impressions (%d of %d queries)" % (o.max_ctr, o.min_impr, len(low), len(Q)), "", "| query | impressions | clicks | CTR % | position |", "|---|---|---|---|---|"]
out += ["| %s | %d | %d | %.2f | %.1f |" % (q, im, ck, c, p) for q, ck, im, c, p in low[:50]]
sd = sorted((x for x in Q if 8 <= x[4] <= 20 and x[2] >= o.min_impr), key=lambda x: -x[2])
out += ["", "## Striking distance (position 8-20, >= %d impressions)" % o.min_impr, "", "| query | impressions | position |", "|---|---|---|"] + ["| %s | %d | %.1f |" % (q, im, p) for q, ck, im, c, p in sd[:30]]
if o.keep and pf:
    keep = []
    for r in rows(pf):
        u = col(r, "top pages", "page", "pages")
        path = re.sub(r"^https?://[^/]+", "", u)
        if num(col(r, "impressions")) > 0 and (re.search(r"/tags/[^/]+/$", path) or re.search(r"/apps/c/[^/]+/$", path)):
            keep.append(path)
    out += ["", "## Add to config/seo_keep_indexed.txt (thin-rule pages that already have impressions)", ""] + (keep or ["(none)"])
txt = "\n".join(out) + "\n"
if o.md: open(o.md, "w", encoding="utf-8").write(txt)
print(txt)
