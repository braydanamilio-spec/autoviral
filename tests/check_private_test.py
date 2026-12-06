#!/usr/bin/env python3
"""--private-test must never produce a public YouTube post: privacy_status is public only for a plain scheduled post."""
import os, re, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(R, "scripts"))
src = open(os.path.join(R, "scripts/grabcast_post.py"), encoding="utf-8").read()
wf = open(os.path.join(R, ".github/workflows/publish-grabcast.yml"), encoding="utf-8").read()
errs = []
m = re.search(r'"privacy_status":\s*([^,}]+),', src)
if not m: errs.append("privacy_status not found in grabcast_post.py")
else:
    expr = m.group(1).strip()
    for sched, priv in ((True, False), (True, True), (False, False), (False, True)):
        a = type("A", (), {"private_test": priv})
        got = eval(expr, {"sched": sched, "a": a})
        if priv and got != "private": errs.append("private_test=%s sched=%s gives %r" % (priv, sched, got))
        if not sched and got != "private": errs.append("unscheduled post gives %r" % got)
if "--private-test" not in src or 'a.platforms != "yt"' not in src: errs.append("private test must stay YouTube-only")
if "gc_release" in wf: errs.append("publish-grabcast must not call gc_release (always public)")
if 'response body: " + detail(d)' not in src: errs.append("a failed validate must print the whole response body")
import grabcast_post as G
d = {"ok": False, "problems": [{"code": "rate_cap", "level": "error", "message": "You can upload up to 10 YouTube videos per 24 hours"}]}
if G.problem_codes(d) != ["rate_cap"] or G.problem_codes({"ok": True}) != []: errs.append("problem_codes must find rate_cap")
if G.RATE_CAP_EXIT != 75: errs.append("rate cap has its own exit code")
if errs: print("FAIL:\n  " + "\n  ".join(errs)); sys.exit(1)
print("ok: private test is always privacy_status=private")
