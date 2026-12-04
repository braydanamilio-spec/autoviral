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

    def test_line_breaks_keep_sense(self):
        self.assertEqual(thumbs.phrase_rows("2000 trang tài liệu?", 2), ["2000 trang", "tài liệu?"])
        self.assertEqual(thumbs.phrase_rows("tes documents ?", 2)[-1], "documents ?")
        th = json.load(open(os.path.join(ROOT, "render", "long", "context-windows.vi.json"), encoding="utf-8"))["thumb"]
        self.assertEqual((th["line1"], th["line2"]), ("VÌ SAO AI", "QUÊN?"))

    def test_qc_requires_focal_art(self):
        with tempfile.TemporaryDirectory() as d:
            png = thumbs.render(os.path.join(ROOT, "render", "long", "rag.vi.json"), d)[0]
            side = png[:-4] + ".layout.json"; m = json.load(open(side, encoding="utf-8"))
            m["items"] = [i for i in m["items"] if "art" not in i]
            json.dump(m, open(side, "w", encoding="utf-8"))
            self.assertIn("focal art too small", " ".join(qc_thumb.check(png)))

    def test_renderer_hooks(self):
        import render_long
        with tempfile.TemporaryDirectory() as d:
            S = json.load(open(os.path.join(ROOT, "render", "long", "rag.vi.json"), encoding="utf-8"))
            self.assertEqual(qc_thumb.check(render_long.thumbnail(S, os.path.join(d, "x.thumb.png"))), [])
            self.assertTrue(os.path.exists(os.path.join(d, "x.thumb-b.png")))
            short = json.load(open(os.path.join(ROOT, "render", "rag.vi.json"), encoding="utf-8"))
            made = thumbs.posters(short, os.path.join(d, "rag.vi.mp4"))
            self.assertEqual([os.path.basename(p) for p in made], ["rag.vi.poster.png", "rag.vi.poster-b.png"])
            self.assertEqual(thumbs.posters({}, os.path.join(d, "bad.mp4")), [])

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
