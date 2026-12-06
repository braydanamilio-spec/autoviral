#!/usr/bin/env python3
"""Run every unit self-test (no network, stdlib only):  python3 pipeline/selftest.py"""
import subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__))
bad = 0
for m in ["crawl", "dedupe", "score", "keywords", "gates", "state", "budget", "draft", "handoff", "radar", "trends", "sources"]:
    if m == "sources":
        import json, re
        S = json.load(open(os.path.join(here, "sources.json")))["sources"]
        ids = [s["id"] for s in S]
        assert len(ids) == len(set(ids)) and 30 <= len(S) <= 50, len(S)
        for s in S:
            assert s["url"].startswith("https://") and 0 < s["trust"] <= 1 and s["kind"] in ("rss", "atom", "hn"), s["id"]
            if s.get("must_match"): re.compile(s["must_match"])
        print("sources OK (%d)" % len(S)); continue
    r = subprocess.run([sys.executable, os.path.join(here, m + ".py"), "--selftest"], capture_output=True, text=True, cwd=here)
    print((r.stdout.strip().splitlines() or ["(no output)"])[-1] if r.returncode == 0 else "FAIL %s\n%s" % (m, r.stdout + r.stderr))
    bad += r.returncode != 0
sys.exit(1 if bad else 0)
