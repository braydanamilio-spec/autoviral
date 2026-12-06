#!/usr/bin/env python3
"""ASR comparison normalisation: spelling variants match, wrong audio still fails."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import qc_post as Q


def cer(ref, hyp):
    r, h = Q.norm(ref), Q.norm(hyp)
    return Q.edit_distance(r, h) / max(1, len(r))


class T(unittest.TestCase):
    def test_variants_match(self):
        self.assertEqual(cer("ChatGPT reads 50000 tokens", "Chat GPT reads 50,000 tokens"), 0)
        self.assertEqual(cer("1000000 Token", "1.000.000 Token"), 0)

    def test_decimals_and_wrong_numbers_still_count(self):
        self.assertNotEqual(Q.norm("version 2.5"), Q.norm("version 25"))
        self.assertGreater(cer("you pasted 50000 tokens", "you pasted 15,000 tokens"), 0)

    def test_wrong_audio_still_fails(self):
        self.assertGreater(cer("The context window is the maximum text per request", "Subscribe to my channel for more cooking videos"), 0.5)


if __name__ == "__main__":
    unittest.main()
