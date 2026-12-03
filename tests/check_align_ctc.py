#!/usr/bin/env python3
"""Unit tests for render/align_ctc.py (numpy CTC Viterbi + tokenizer + out-of-vocab interpolation). No model download:
emissions are synthetic. Usage: python3 tests/check_align_ctc.py"""
import os, sys, unittest
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "render"))
import align_ctc as A

VOCAB = {"[PAD]": 0, "|": 1, "a": 2, "b": 3, "c": 4, "à": 5}


def emis(path, V=len(VOCAB), hi=0.0, lo=-8.0):
    """log-probs where frame t strongly predicts token path[t]."""
    lp = np.full((len(path), V), lo, dtype=np.float32)
    for t, k in enumerate(path): lp[t, k] = hi
    return lp


class Tok(unittest.TestCase):
    def test_spans_and_oov(self):
        ids, spans = A.tokenize(["ab", "42", "Cà"], VOCAB)
        self.assertEqual(ids, [2, 3, 1, 4, 5]); self.assertEqual(spans, [(0, 1), None, (3, 4)])


class Viterbi(unittest.TestCase):
    def test_simple_path(self):
        #        0  1  2  3  4  5  6  7  8
        path = [0, 2, 2, 3, 0, 1, 4, 4, 0]
        fr = A.viterbi(emis(path), [2, 3, 1, 4], blank=0)
        self.assertEqual(fr, [(1, 2), (3, 3), (5, 5), (6, 7)])

    def test_repeated_label_needs_blank(self):
        path = [2, 2, 0, 2, 0]                 # "aa": the two a's must be split by the blank at t=2
        fr = A.viterbi(emis(path), [2, 2], blank=0)
        self.assertEqual(fr, [(0, 1), (3, 3)])

    def test_leading_silence(self):
        path = [0] * 10 + [2, 3] + [0] * 5
        fr = A.viterbi(emis(path), [2, 3], blank=0)
        self.assertEqual(fr, [(10, 10), (11, 11)])


if __name__ == "__main__":
    unittest.main(verbosity=2)
