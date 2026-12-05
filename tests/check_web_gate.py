#!/usr/bin/env python3
"""scripts/web_gate.py refuses what it cannot verify (no network)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import web_gate as W

assert 0.05 in W.numbers("giá 0,05 lần", "vi") and 1000000 in W.numbers("1.000.000 token", "vi")
assert 1000000 in W.numbers("1,000,000 tokens", "en") and not W.numbers("3 steps", "en")
meta = {"title": "T", "description": "d", "code_test": "run", "sources": "A|https://a.invalid/x;;B|https://b.invalid/y"}
body = "We saw a 73% saving.\n\n```python\nprint(1)\n```\n"
d = {"lang": "en", "slug": "t", "key": "en/t", "id": "t", "meta": dict(meta), "body": body, "tax": {}, "url": "/guides/t/", "path": ""}
bad = " | ".join(W.check(d, [], get=lambda u: None))
for want in ("no independent AI review", "source cannot be read", "73%"):
    assert want in bad, (want, bad)
page = "word " * 40 + " saving of 73% measured"
bad = " | ".join(W.check(d, [], get=lambda u: page))
assert "source cannot be read" not in bad and "numbers not found" not in bad, bad
d["body"] = "This guide was reviewed by a person. Một người duyệt tin trước khi gửi.\n\n```python\nraise SystemExit(1)\n```\n"
bad = " | ".join(W.check(d, [], get=lambda u: page))
assert "claims human review" in bad and "code failed" in bad, bad
assert W.check(dict(d, lang="th"), [], get=lambda u: page)[0].startswith("language")
print("web gate: ok")
