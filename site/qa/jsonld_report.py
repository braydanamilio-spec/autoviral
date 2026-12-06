#!/usr/bin/env python3
"""JSON-LD report for the LIVE site (report only, always exits 0). stdlib only.
Samples URLs from /sitemap.xml (every k-th, per page kind), parses every <script type="application/ld+json">,
and reports types per kind, invalid JSON, and articles missing Article/BreadcrumbList (or FAQPage when the page has a FAQ).
Usage: jsonld_report.py [base_url] [max_pages]"""
import json, re, subprocess, sys

BASE = (sys.argv[1] if len(sys.argv) > 1 else "https://aistepguide.com").rstrip("/")
MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 150


def get(u):
    r = subprocess.run(["curl", "-sL", "--max-time", "30", "--retry", "3", "--retry-all-errors", "-A", "site-qa-jsonld", u], capture_output=True)
    return r.stdout.decode("utf-8", "replace")


def kind(path):
    p = [x for x in path.split("/") if x]
    if p and len(p[0]) == 2 and p[0].isalpha() and p[0] != "en":
        p = p[1:]
    if not p:
        return "home"
    if p[0] == "guides" and len(p) >= 2:
        return "article"
    if p[0] == "apps" and len(p) >= 2:
        return "tool"
    if p[0] in ("topics", "tags"):
        return "hub"
    return "other"


def types(node, out):
    if isinstance(node, list):
        for x in node:
            types(x, out)
    elif isinstance(node, dict):
        t = node.get("@type")
        for x in ([t] if isinstance(t, str) else t or []):
            out.add(x)
        for v in node.values():
            if isinstance(v, (list, dict)):
                types(v, out)


locs = re.findall(r"<loc>([^<]+)</loc>", get(BASE + "/sitemap.xml"))
if not locs:
    print("no sitemap URLs fetched; nothing to report")
    sys.exit(0)
by = {}
for u in locs:
    by.setdefault(kind(u.replace(BASE, "")), []).append(u)
pick = []
for k, v in sorted(by.items()):
    step = max(1, len(v) // max(1, MAX // 5))
    pick += [(k, u) for u in v[::step][: MAX // 5 + 10]]
pick = pick[:MAX]
stat, bad, miss = {}, [], []
for k, u in pick:
    html = get(u)
    found, ok = set(), True
    for blk in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', html, re.S):
        try:
            types(json.loads(blk), found)
        except ValueError:
            ok = False
    s = stat.setdefault(k, {"n": 0, "types": {}})
    s["n"] += 1
    for t in found:
        s["types"][t] = s["types"].get(t, 0) + 1
    if not ok:
        bad.append(u)
    if k == "article":
        need = {"Article", "BreadcrumbList"} | ({"FAQPage"} if 'id="faq"' in html else set())
        if not need <= found:
            miss.append("%s lacks %s" % (u, ", ".join(sorted(need - found))))
lines = ["## JSON-LD report (live, report only)", "", "Sampled %d of %d sitemap URLs." % (len(pick), len(locs)), ""]
for k, s in sorted(stat.items()):
    lines.append("- **%s** (%d pages): %s" % (k, s["n"], ", ".join("%s %d" % (t, c) for t, c in sorted(s["types"].items())) or "no JSON-LD"))
lines += ["", "Invalid JSON-LD blocks: %d" % len(bad)] + ["  - " + u for u in bad[:20]]
lines += ["", "Articles missing required types: %d" % len(miss)] + ["  - " + m for m in miss[:20]]
print("\n".join(lines))
