#!/usr/bin/env python3
"""qc_pre pace/density advice: flags thin and still scenes, never changes the score."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import qc_pre as Q


class T(unittest.TestCase):
    def test_thin_and_still(self):
        long = " ".join(["word"] * 60)                # ~24 s
        n = Q.pace_notes([{"v": "quote", "say": long}, {"v": "points", "say": long, "items": ["a", "b"]},
                          {"v": "points", "say": long, "items": list("abcdefg")}], "en")
        self.assertEqual(len(n), 2)
        self.assertIn("thin card", n[0]); self.assertIn("hold still", n[1])

    def test_dominant_type(self):
        self.assertTrue(any("dominates" in x for x in Q.pace_notes([{"v": "quote", "say": "hi"}] * 10, "en")))

    def test_advice_does_not_score(self):
        p = os.path.join(Q.os.path.dirname(Q.os.path.abspath(Q.__file__)), "..", "render", "long", "context-windows.es.json")
        r = Q.evaluate(p)
        self.assertIn("advice", r)
        self.assertEqual(r["score"], round(sum(v["score"] for v in r["criteria"].values()), 1))


if __name__ == "__main__":
    unittest.main()
