#!/usr/bin/env python3
"""Selftest: scripts/article_qa.py (offline)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import article_qa as Q

a = {"key": "en/x", "meta": {"code_test": "run", "sources": "A|https://a.org/p;;B|https://b.org/q."}, "body": "[l](https://c.org/z)\n```python\nx = 1\n```\n```python\nassert x == 2\n```\n```json\n{bad}\n```\n"}
bad = Q.check_code([a])
assert any("json block 1" in b for b in bad) and any("code failed" in b for b in bad), bad
assert Q.urls_of(a) == {"https://a.org/p", "https://b.org/q", "https://c.org/z"}
assert Q.check_page("p", '<img src="a" alt=""><script type="application/ld+json">{}</script>') == []
assert len(Q.check_page("p", '<img src="a"><script type="application/ld+json">{</script>')) == 2
assert Q.blocks_bots("https://www.ftc.gov/x") and not Q.blocks_bots("https://notftc.gov/x")
q = lambda raw: Q.check_quiz([{"key": "en/q", "meta": {"quiz": raw}, "body": ""}])
good = ";;".join("What does one token equal %d?|2|It is a piece of text, not always a word.|A word|A piece of text|A page" % i for i in range(3))
assert q(good) == [], q(good)
assert any("3-5 questions" in b for b in q(good.split(";;")[0]))
assert any("out of range" in b for b in q(good.replace("|2|", "|4|", 1)))
assert any("duplicate options" in b for b in q(good.replace("A page", "A word", 1)))
assert q("") == []
print("article qa OK")
