#!/usr/bin/env python3
"""Selftest: scripts/publish_queue.py approval hold."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import publish_queue as Q
import seo_gate as G

os.environ["BUILD_NOW"] = "2026-12-04T12:00"
a = next(x for x in G.load() if x["key"] == "vi/token-la-gi")
new = dict(a, key="vi/new", meta=dict(a["meta"], publish_at="2026-12-09T01:00"))
assert Q.problems([new], set()) == {"vi/new": "not approved by the owner"}
assert Q.problems([new], {"vi/new"}) == {}
assert "vi/new" not in Q.problems([dict(new, meta=dict(new["meta"], publish_at="2099-01-01T00:00"))], set())
ok = Q.problems([dict(new, body="short", meta={"title": "x", "approved": "2026-12-04 ok"})], set())
assert ok["vi/new"].startswith("SEO gate")
assert Q.set_meta("---\na: 1\n---\nb\n", "a", "2") == "---\na: 2\n---\nb\n"
assert Q.set_meta("---\na: 1\n---\nb\n", "c", "3") == "---\na: 1\nc: 3\n---\nb\n"
print("publish queue OK")
