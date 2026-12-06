#!/usr/bin/env python3
"""Size budgets: each HTML page < 150 KB raw, site/public < PUBLIC_MB (tests/budget_limits.py), tracked repo < 400 MB, <= 19,000 files, <= 25 MiB each. Usage: check_budget.py [public]"""
import collections, os, re, subprocess, sys
from budget_limits import PUBLIC_MB
PUB = sys.argv[1] if len(sys.argv) > 1 else "site/public"
err = []; big = []
tot = 0; count = 0
for r, _, fs in os.walk(PUB):
    for f in fs:
        p = os.path.join(r, f); s = os.path.getsize(p); tot += s; count += 1
        if s > 25 * 1024 * 1024: err.append("file over 25MiB (Cloudflare Pages limit): %s" % p)
        if f.endswith(".html") and s > 150 * 1024: big.append((s, p))
        if f.endswith((".png", ".jpg", ".jpeg", ".webp", ".mp4")) and s > 1.5e6: err.append("heavy media %s %.1fMB" % (p, s / 1e6))
for s, p in sorted(big, reverse=True)[:10]: err.append("page over 150KB: %s (%.0fKB)" % (p, s / 1024))
# early warning (annotation only): 85% of the size budget, and 17,000 of the 20,000 files Cloudflare Pages accepts
if PUBLIC_MB * 0.85e6 < tot <= PUBLIC_MB * 1e6: print("::warning title=size budget close::public/ %.1f MB is over 85%% of the %d MB budget; see docs/HOSTING.md 'If the budget runs out'" % (tot / 1e6, PUBLIC_MB))
if 17000 < count <= 19000: print("::warning title=file count close::public/ has %d files; Cloudflare Pages stops at 20,000 per deployment (docs/HOSTING.md)" % count)
if tot > PUBLIC_MB * 1e6: err.append("public/ %.1fMB > %dMB" % (tot / 1e6, PUBLIC_MB))
# Cloudflare Pages free: 20,000 files a deployment. Stop at 19,000 to leave room for the Pagefind index added after CI builds.
if count > 19000: err.append("public/ has %d files > 19000" % count)
files = subprocess.run(["git", "ls-files", "-z"], capture_output=True, text=True).stdout.split("\0")
repo = sum(os.path.getsize(f) for f in files if f and os.path.isfile(f))
if repo > 400e6: err.append("tracked repo %.0fMB > 400MB" % (repo / 1e6))
for f in files:
    if f and os.path.isfile(f) and os.path.getsize(f) > 25e6: err.append("tracked file >25MB: " + f)
# where the megabytes are (public annotation): by file type, by top folder, and inline <script> code inside HTML
ext, top, inline = collections.Counter(), collections.Counter(), collections.Counter()
for r, _, fs in os.walk(PUB):
    for f in fs:
        p = os.path.join(r, f); s = os.path.getsize(p)
        ext[f.rsplit(".", 1)[-1]] += s
        rel = os.path.relpath(p, PUB).split(os.sep)
        top["/".join(rel[:2]) if rel[0] in ("img", "assets", "apps") and len(rel) > 2 else (rel[0] if len(rel) > 1 else "(root)")] += s
        if f.endswith(".html"):
            h = open(p, encoding="utf-8", errors="replace").read()
            head = h.partition("</head>")[0]
            for k, t in (("head", head), ("body", h[len(head):])):
                inline[k] += sum(len(m.encode()) for m in re.findall(r"<script(?![^>]*(?:src=|json))[^>]*>.*?</script>", t, re.S))
            inline["inline svg"] += sum(len(m.encode()) for m in re.findall(r"<svg.*?</svg>", h, re.S))
mb = lambda c, n: ", ".join("%s %.1f" % (k, v / 1e6) for k, v in c.most_common(n))
print("::notice title=size breakdown MB::total %.1f, files %d | types: %s | folders: %s | in html: %s" % (tot / 1e6, count, mb(ext, 8), mb(top, 10), mb(inline, 3)))
print("budget: public=%.1fMB files=%d repo=%.0fMB pages>150KB=%d" % (tot / 1e6, count, repo / 1e6, len(big)))
for e in err: print("ERR", e)
if err: print("::error title=size budget::" + "%0A".join(err[:20]).replace("\n", " "))   # readable through the public check-run API
sys.exit(1 if err else 0)
