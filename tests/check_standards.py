#!/usr/bin/env python3
"""scripts/qc_data/standards.json: the scene-count x words-per-scene corridor gives a duration inside the window in every language."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import qc_standards as S

st = S.load(); k = st["long"]; lo, hi = k["duration_s"]; (n_lo, n_hi), (w_lo, w_hi) = k["scene_count"], k["scene_words_target"]
assert w_hi <= k["scene_words_max"] <= k["scene_words_max_legacy"] and n_lo < n_hi and lo < hi
bad = []
for lang in st["wpm"]:
    short = S.estimate_s(n_lo * w_lo, n_lo, 6, lang, "long", st)          # fewest scenes with the fewest words: must still reach the minimum
    longest = S.estimate_s(n_hi * w_lo, n_hi, 6, lang, "long", st)        # most scenes at the low word target: must stay inside the maximum
    mid = S.estimate_s(((n_lo + n_hi) // 2) * (w_lo + w_hi) // 2, (n_lo + n_hi) // 2, 6, lang, "long", st)
    for name, v in (("min corridor", short), ("max corridor", longest), ("middle", mid)):
        if not (lo <= v <= hi): bad.append("%s %s: %.0f s not in %d-%d" % (lang, name, v, lo, hi))
if bad: print("FAIL: standards give a duration outside the window:\n  " + "\n  ".join(bad)); sys.exit(1)
assert "270" in S.prompt_text() and "48-70" in S.prompt_text()
print("ok: scenes x words corridor stays inside %d-%d s in all %d languages" % (lo, hi, len(st["wpm"])))
