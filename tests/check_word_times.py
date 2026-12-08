#!/usr/bin/env python3
"""tts.word_times: words the listener did not match before the first heard word sit just before it (not from 0.0 s of the clip)."""
import os, sys, types
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(R, "render"))
W = lambda w, s, e: types.SimpleNamespace(word=w, start=s, end=e)
class Model:   # fake faster-whisper: "Cùng" misheard as "Cô"; the clip has 0.8 s of lead-in silence
    def __init__(self, *a, **k): pass
    def transcribe(self, *a, **k):
        return [types.SimpleNamespace(words=[W("Cô", 0.80, 1.0), W("một", 1.0, 1.25), W("prompt", 1.25, 1.6), W("rẻ", 1.6, 1.85)])], None
sys.modules["faster_whisper"] = types.SimpleNamespace(WhisperModel=Model)
import tts
tts.duration = lambda p: 6.0
r = tts.word_times("x.wav", "vi", "Cùng một prompt rẻ hơn")
assert [w for w, _, _ in r] == ["Cùng", "một", "prompt", "rẻ", "hơn"]
assert 0.6 <= r[0][1] <= 0.8, r[0]          # was 0.0: the caption opened at the clip's silence
assert r[1][1] == 1.0 and r[3][2] == 1.85
assert r[4][1] == 1.85 and r[4][2] <= 2.2, r[4]   # trailing unmatched word: a word-length after the last heard one, not stretched to 6.0 s
print("ok: word_times edge words")
