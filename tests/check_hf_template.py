"""HyperFrames template layout guards (static; no browser). Run: python3 -m unittest tests.check_hf_template"""
import os, re, sys, unittest

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "render")
sys.path[:0] = [R, os.path.join(R, "hf_scenes")]
import build, expert  # noqa: E402


def top(css, cls):
    return int(re.search(r"\.%s\{[^}]*?top:(\d+)px" % cls, css).group(1))


class Template(unittest.TestCase):
    def test_chapter_card_text_clears_roadmap_and_keeps_dots(self):
        # roadmap node with a 4-line title ends near y=382
        self.assertGreaterEqual(top(build.CSS, "chk"), 400)
        self.assertGreaterEqual(top(build.CSS, "cht") - top(build.CSS, "chk"), 55)
        self.assertEqual(top(build.CSS, "dots"), 726)   # qc_post finds chapter cards by the dots at y740-752

    def test_chart_labels_end_before_bar_track(self):
        from PIL import ImageFont
        labels = ["Nhúng thông thường", "+ Ngữ cảnh + BM25", "Đầu vào thường"]
        h, _ = expert.chart({"title": "t", "bars": [{"label": x, "value": 1} for x in labels]}, "s0", 0)
        sizes = [int(x) for x in re.findall(r'<b style="font-size:(\d+)px', h)]
        self.assertEqual(len(sizes), len(labels))
        font = os.path.join(R, "assets", "fonts", "BeVietnamPro-ExtraBold.ttf")
        for text, px in zip(labels, sizes):
            self.assertLessEqual(130 + 44 + ImageFont.truetype(font, px).getlength(text), 660)


if __name__ == "__main__":
    unittest.main()
