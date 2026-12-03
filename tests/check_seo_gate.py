#!/usr/bin/env python3
"""Self-test of scripts/seo_gate.py: a good article passes, a thin one fails with fixes."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import seo_gate as G

body = "\n\n".join(["## Một\n\nCâu ngắn [a](@guide:a) [b](@guide:b) [c](@guide:c) [d](@guide:d) [e](@guide:e).", "```\nrun\n```", "## Đi sâu hơn\n\nÝ.", "## Hỏi đáp\n\n### 1\n\nA.\n\n### 2\n\nB.\n\n### 3\n\nC."])
good = {"lang": "vi", "id": "x", "key": "vi/x", "slug": "x", "url": "/vi/guides/x/", "tax": {}, "body": body,
        "meta": {"id": "x", "title": "Đo token tiếng Việt: cách tự kiểm tra", "description": "d" * 120, "date": "2026-01-01", "verified": "2026-01-01",
                 "value": "v", "related": "a,b,c", "sources": "A|https://a.io;;B|https://b.io;;C|https://c.io"}}
thin = dict(good, meta={"title": "x"}, body="# x\n\nabc")
pairs = {"x": {"vi", "en"}}
g, t = G.score(good, pairs), G.score(thin, {})
assert g["score"] == 100, g
assert t["score"] < 40 and len(t["fixes"]) > 6, t
print("seo-gate selftest OK")
