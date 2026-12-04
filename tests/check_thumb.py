"""Thumbnails/posters pass their own QC. Run: python3 -m unittest tests.check_thumb"""
import glob, json, os, sys, tempfile, unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [os.path.join(ROOT, "render"), os.path.join(ROOT, "scripts")]
import thumbs, qc_thumb  # noqa: E402

VI = [f"{s}.vi.json" for s in ("rag", "caching", "tokens", "agents")]


class Thumbs(unittest.TestCase):
    def test_vi_long_and_short_pass_qc(self):
        with tempfile.TemporaryDirectory() as d:
            for name in VI:
                for src in (os.path.join(ROOT, "render", "long", name), os.path.join(ROOT, "render", name)):
                    for png in thumbs.render(src, d):
                        self.assertEqual(qc_thumb.check(png), [], os.path.basename(png))

    def test_qc_catches_bad_output(self):
        with tempfile.TemporaryDirectory() as d:
            png = thumbs.render(os.path.join(ROOT, "render", "long", "rag.vi.json"), d)[0]
            side = png[:-4] + ".layout.json"; m = json.load(open(side, encoding="utf-8"))
            head = next(i for i in m["items"] if i.get("role") == "main")
            head.update(px=40, fg=head["bg"], box=[0, 0, 2000, 100])
            json.dump(m, open(side, "w", encoding="utf-8"))
            errs = " ".join(qc_thumb.check(png))
            for word in ("too small", "contrast", "safe area"):
                self.assertIn(word, errs)


if __name__ == "__main__":
    unittest.main()
