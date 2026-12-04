#!/usr/bin/env python3
"""qc_pre hard fails and the illustration label on written terminal examples."""
import os, sys, unittest

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(R, "scripts")); sys.path.insert(0, os.path.join(R, "render"))
import langs, qc_pre as Q


class Hard(unittest.TestCase):
    def test_foreign_sentence(self):
        self.assertTrue(Q.foreign_sentence("This is what you get with the cache", "de"))
        self.assertTrue(Q.foreign_sentence("Mỗi lượt gửi lại toàn bộ cuộc trò chuyện", "fr"))
        self.assertFalse(Q.foreign_sentence("Der Prompt Cache spart Tokens with Claude", "de"))
        self.assertFalse(Q.foreign_sentence("The phrase tiếng Việt takes more bytes", "en"))
        self.assertFalse(Q.foreign_sentence("Bạn gửi lại toàn bộ cuộc trò chuyện", "vi"))

    def test_example_title(self):
        self.assertEqual(langs.example_title("MEASURE IT", "en"), "MEASURE IT (illustration)")
        self.assertEqual(langs.example_title("VÍ DỤ: SỬA LỖI", "vi"), "VÍ DỤ: SỬA LỖI")
        self.assertEqual(langs.example_title("", "de"), "Beispiel")


if __name__ == "__main__":
    unittest.main()
