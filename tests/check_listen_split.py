#!/usr/bin/env python3
"""listen_tts.split() and static/listen.js split() must cut the same sentences (the player maps clips by index)."""
import json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "site"))
import listen_tts as L
SAMPLES = [
    ("en", "The U.S. economy grew. Dr. Smith said so, e.g. in May. Is it true? Yes: it is."),
    ("en", "Yes: no. " + "word, " * 40 + "end."),
    ("en", "One long clause " + "alpha beta gamma; " * 14 + "done. Next one."),
    ("en", "x" * 60 + " " + "y" * 200 + " tail."),
    ("pt", "Em 2024, o Sr. Silva pagou R$ 2.50. Fim! Acabou?"),
    ("vi", "Giá là 2.00 USD, rẻ lắm. Bạn thấy sao? Tốt."),
    ("ja", "これはテストです。次の文です！本当ですか？"),
    ("en", "Price v1.5 costs $2.00 per M tokens... ok. Done."),
]
js = open(os.path.join(ROOT, "site/static/listen.js"), encoding="utf-8").read()
a = js.index("var ABBR="); b = js.index("function collect(){")
code = "var CJK=false;\n" + js[a:b] + "\nvar S=JSON.parse(process.argv[1]);console.log(JSON.stringify(S.map(function(x){CJK=/^(ja|zh|ko)/.test(x[0]);return split(x[1])})));"
r = subprocess.run(["node", "-e", code, json.dumps(SAMPLES)], capture_output=True, text=True)
if r.returncode: print(r.stderr); sys.exit(1)
got = json.loads(r.stdout); bad = 0
for (lang, t), g in zip(SAMPLES, got):
    p = L.split(t, lang)
    if p != g: bad += 1; print("MISMATCH", lang, t[:50], p, g)
assert not any(len(x) > 220 for x in L.split(SAMPLES[3][1], "en")), "overlong sentence"
assert L.split(SAMPLES[0][1], "en")[0] == "The U.S. economy grew."
assert len(L.split(SAMPLES[1][1], "en")) >= 3
print("listen split: %d samples, %d mismatches" % (len(SAMPLES), bad)); sys.exit(1 if bad else 0)
