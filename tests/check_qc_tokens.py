#!/usr/bin/env python3
"""qc_post.token_check (numbers / abbreviations heard as written), qc_pre hook + word-cap rules, no dead branch left in the HUD check."""
import os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(R, "scripts"))
import qc_post as Q
assert Q.token_check("Dùng API với 50000 token", "dung a p i voi 50000 token") == (2, [])
assert Q.token_check("Dùng API với 50000 token", "dung api voi năm mươi nghìn token") == (2, [])   # written out as words: nothing proven
assert Q.token_check("Dùng API với 50000 token", "dung api voi 5000 token") == (2, ["50000"])      # a conflicting number is a miss
assert Q.token_check("Dùng API và GPU", "dung api va")[1] == ["GPU"]
assert Q.token_check("Hello world", "hello world") == (0, [])
assert Q.token_check("Giá 1.200 đô", "gia 1200 do")[1] == []
src = open(os.path.join(R, "scripts/qc_post.py"), encoding="utf-8").read()
assert 'titles and hud and "/" in hud or' not in src
assert callable(Q.ctc_words)
pre = open(os.path.join(R, "scripts/qc_pre.py"), encoding="utf-8").read()
assert "SCENE_WORDS_HARD = STDS" in pre and "def is_protected" in pre and "a concrete number in the first sentence" in pre
print("ok: qc token check, hook/word-cap rules")
