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
# Hindi run 48599621716: the voice said "दो लाख"; Whisper wrote lakh grouping split into words "2 ,00 ,000" -> not a miss
assert Q.token_check("कुल 200000 टोकन और 62500 पन्ने", "कुल 2 ,00 ,000 टोकन और 62 ,500 पन्ने") == (2, [])
assert Q.token_check("कुल 200000 टोकन", "कुल 2,00,000 टोकन") == (1, [])
assert Q.token_check("कुल 200000 टोकन", "कुल 2 ,000 टोकन") == (1, ["200000"])          # a different number is still a miss
assert Q.join_digits("500, 200 and 2.5 and 1,200") == "500, 200 and 2.5 and 1,200"       # ordinary text untouched
# ending: Whisper stretches the last word over the end card's music; that is not speech (a real cut-off still fails)
cues = [(440.0, 450.0, "अगली बार देखेंगे चैनल सब्सक्राइब करें")]
assert max(Q.spoken_ends(cues, [("देखेंगे", 445.0, 445.6), ("चैन", 449.6, 457.19)])) <= 449.6 + Q.MAX_WORD_S
assert max(Q.spoken_ends([(450.0, 457.0, "चैनल सब्सक्राइब करें")], [("करें", 456.0, 457.19)])) == 457.19 and max(Q.spoken_ends(None, [("a", 456.5, 457.2)])) == 457.2
def cer(ref, heard, lang):   # the CER evaluate() computes: both sides in spoken form, then norm()
    rf, hy = Q.norm(Q.spoken_form(ref, lang)), Q.norm(Q.spoken_form(heard, lang)); return Q.edit_distance(rf, hy) / max(1, len(rf))
assert cer("mười nghìn token", "10.000 token", "vi") == 0          # script spells it out, Whisper writes digits: same speech
assert cer("10000 token", "mười nghìn token", "vi") == 0           # and the other way round
assert cer("31 500 unités", "trente et un mille cinq cents unités", "fr") == 0 and cer("trente et un mille cinq cents", "31.500", "fr") == 0
assert cer("mười nghìn token", "một nghìn token", "vi") > 0          # a different number is still an error
assert cer("abc", "abc", "ja") == 0 and Q.spoken_form("10.000", "ja") == "10.000"   # outside textnorm.LANGS: untouched
src = open(os.path.join(R, "scripts/qc_post.py"), encoding="utf-8").read()
assert 'titles and hud and "/" in hud or' not in src
assert callable(Q.ctc_words)
pre = open(os.path.join(R, "scripts/qc_pre.py"), encoding="utf-8").read()
assert "SCENE_WORDS_HARD = STDS" in pre and "def is_protected" in pre and "a concrete number in the first sentence" in pre
print("ok: qc token check, hook/word-cap rules")
