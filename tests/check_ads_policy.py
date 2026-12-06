#!/usr/bin/env python3
"""Ad-slot policy gate. Builds the site twice in private dirs:
 1. ads OFF (the real config): no slot, no ad script, no AdSense host anywhere (nothing live without owner's publisher id).
 2. ADS_PREVIEW=1: slots appear ONLY on indexable guides/tools/apps pages, never on home, hubs, search, 404, legal, contact, offline, admin, account;
    then seo_audit enforces <=3 slots/page, >=400 words per slot, min-height (CLS), label, not beside buttons/CTAs/forms."""
import os, re, subprocess, sys, tempfile, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEGAL = re.compile(r"(^|/)(privacy|terms|cookie|disclaimer|dmca|contact|about|imprint|accessibility|affiliate-disclosure|ai-content-disclosure|search|offline|404|admin|account|tools|topics|resources)(/|\.html|$)")
fails = []
def build(out, preview):
    env = dict(os.environ, SITE_OUT=out)
    env.pop("ADS_PREVIEW", None)
    if preview: env["ADS_PREVIEW"] = "1"
    r = subprocess.run([sys.executable, os.path.join(ROOT, "site", "build.py")], env=env, capture_output=True, text=True)
    if r.returncode: fails.append("build failed (preview=%s): %s" % (preview, r.stderr[-300:])); return False
    return True
with tempfile.TemporaryDirectory() as off, tempfile.TemporaryDirectory() as on:
    if build(off, False):
        for f in glob.glob(off + "/**/*.html", recursive=True):
            t = open(f, encoding="utf-8").read()
            if 'class="adslot' in t or "adsbygoogle" in t or "googlesyndication" in t or 'id="cb"' in t:
                fails.append("ads markup while ads disabled: " + os.path.relpath(f, off))
    if build(on, True):
        n = 0
        for f in glob.glob(on + "/**/*.html", recursive=True):
            rel = os.path.relpath(f, on).replace(os.sep, "/")
            t = open(f, encoding="utf-8").read()
            if 'class="adslot' not in t: continue
            n += 1
            top = re.sub(r"^[a-z]{2}(-[A-Za-z]+)?/", "", rel)
            if rel in ("index.html",) or LEGAL.search(top) or not re.search(r"(^|/)guides/[^/]+/index\.html$", top):
                fails.append("ad slot on forbidden page type: " + rel)
        if n == 0: fails.append("preview build produced no slots at all (policy test is vacuous)")
        r = subprocess.run([sys.executable, os.path.join(ROOT, "site", "seo_audit.py")], env=dict(os.environ, SITE_OUT=on), capture_output=True, text=True)
        for l in r.stdout.splitlines():
            if "ad slot" in l or "content/ad ratio" in l or "ad slots" in l: fails.append(l.strip()[:200])
print("ads policy: %d problem(s)" % len(fails))
for x in fails[:30]: print("FAIL", x)
sys.exit(1 if fails else 0)
