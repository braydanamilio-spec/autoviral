#!/usr/bin/env python3
"""Size budgets: each HTML page < 150 KB raw, site/public < PUBLIC_MB (tests/budget_limits.py), tracked repo < 400 MB, <= 19,000 files, <= 25 MiB each. Usage: check_budget.py [public]"""
import os, subprocess, sys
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
if tot > PUBLIC_MB * 1e6: err.append("public/ %.1fMB > %dMB" % (tot / 1e6, PUBLIC_MB))
# Cloudflare Pages free: 20,000 files a deployment. Stop at 19,000 to leave room for the Pagefind index added after CI builds.
if count > 19000: err.append("public/ has %d files > 19000" % count)
files = subprocess.run(["git", "ls-files", "-z"], capture_output=True, text=True).stdout.split("\0")
repo = sum(os.path.getsize(f) for f in files if f and os.path.isfile(f))
if repo > 400e6: err.append("tracked repo %.0fMB > 400MB" % (repo / 1e6))
for f in files:
    if f and os.path.isfile(f) and os.path.getsize(f) > 25e6: err.append("tracked file >25MB: " + f)
print("budget: public=%.1fMB files=%d repo=%.0fMB pages>150KB=%d" % (tot / 1e6, count, repo / 1e6, len(big)))
for e in err: print("ERR", e)
if err: print("::error title=size budget::" + "%0A".join(err[:20]).replace("\n", " "))   # readable through the public check-run API
sys.exit(1 if err else 0)
