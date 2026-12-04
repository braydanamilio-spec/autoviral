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
def q(i, at):
    return {"key": "vi/%d" % i, "lang": "vi", "meta": {"publish_at": at}}


daily = [q(i, "2026-12-%02dT01:00" % (7 + i)) for i in range(14)]
moved = Q.repace(daily)
after = [moved.get(a["key"], a["meta"]["publish_at"]) for a in daily]
assert after == sorted(after) and len(set(after)) == 14
weeks = [Q.week(Q.dt.date.fromisoformat(x[:10])) for x in after]
assert max(weeks.count(w) for w in weeks) <= 4
assert Q.repace([q(0, "2026-12-07T01:00")]) == {}
full = [q(i, "2026-12-%02dT01:00" % (7 + i)) for i in range(5)]
assert Q.next_slot("vi", full)[:10] == "2026-12-14"
print("publish queue OK")
