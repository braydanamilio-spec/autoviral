#!/usr/bin/env python3
"""Unit tests for scripts/qc_scenes.py (PySceneDetect AdaptiveDetector + ffmpeg splitter, duplicates, frozen scenes, cut list).
Synthetic 640x360 clips from ffmpeg lavfi sources; the scenedetect tests are skipped when the package is not installed.
Usage: python3 tests/check_qc_scenes.py"""
import json, os, subprocess, sys, tempfile, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import qc_scenes, qc_post

try:
    import scenedetect  # noqa: F401
    HAVE_SD = True
except Exception:
    HAVE_SD = False

TD = tempfile.mkdtemp()
SRC = {"bars": "smptebars=s=640x360:r=24", "rgb": "rgbtestsrc=s=640x360:r=24", "grad": "testsrc2=s=640x360:r=24", "yuv": "yuvtestsrc=s=640x360:r=24"}

def clip(parts, name, xfade=None):
    """parts: [(source key, seconds)] joined by hard cuts (or one crossfade of `xfade` s between the first two)."""
    out = os.path.join(TD, name)
    args = ["ffmpeg", "-v", "error", "-y"]
    for k, d in parts: args += ["-f", "lavfi", "-t", str(d), "-i", SRC[k]]
    if xfade:
        fc = "[0:v][1:v]xfade=transition=fade:duration=%g:offset=%g,format=yuv420p[v]" % (xfade, parts[0][1] - xfade)
    else:
        fc = "".join("[%d:v]" % i for i in range(len(parts))) + "concat=n=%d:v=1:a=0,format=yuv420p[v]" % len(parts)
    subprocess.run(args + ["-filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-preset", "ultrafast", out], check=True)
    return out


class Merge(unittest.TestCase):
    def test_union_and_min_len(self):
        segs = qc_scenes.merge_cuts([[3.0, 6.0], [3.2, 9.0, 11.5]], 12.0)
        self.assertEqual([a for a, _ in segs], [0.0, 3.0, 6.0, 9.0])      # 3.2 collapses into 3.0; 11.5 leaves a 0.5 s tail -> dropped
        self.assertEqual(segs[-1][1], 12.0)

    def test_no_cuts(self):
        self.assertEqual(qc_scenes.merge_cuts([None, []], 5.0), [(0.0, 5.0)])


class Hash(unittest.TestCase):
    def test_dhash_same_and_different(self):
        from PIL import Image, ImageDraw
        a = Image.new("L", (320, 180), 0); ImageDraw.Draw(a).rectangle((0, 0, 160, 180), fill=255)
        b = a.copy(); c = Image.new("L", (320, 180), 0); ImageDraw.Draw(c).rectangle((160, 0, 320, 180), fill=255)
        self.assertEqual(qc_scenes.hamming(qc_scenes.dhash(a), qc_scenes.dhash(b)), 0)
        self.assertGreater(qc_scenes.hamming(qc_scenes.dhash(a), qc_scenes.dhash(c)), qc_scenes.DUP_DIST)

    def test_duplicates_skip_neighbours(self):
        d = qc_scenes.duplicates([0, 0, 2**64 - 1, 0])
        self.assertEqual(d, [(0, 3, 0), (1, 3, 0)])    # 0-1 are neighbours (one scene split by a cut): not a repeat


class Beats(unittest.TestCase):
    def test_frozen(self):
        self.assertEqual(qc_scenes.frozen([(0, 2), (2, 8), (8, 12)], [1.0, 9.0, 10.5]), [(2, 8)])

    def test_beat_stats(self):
        s = qc_scenes.beat_stats([2.5, 5.0, 7.5], 10.0)
        self.assertEqual(s["median_gap"], 2.5); self.assertEqual(s["share_gt_3_5"], 0.0); self.assertEqual(s["per_min"], 18.0)


class Video(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.hard = clip([("bars", 3), ("rgb", 3), ("grad", 3), ("bars", 3)], "hard.mp4")
        cls.fade = clip([("bars", 4), ("rgb", 4)], "fade.mp4", xfade=1.0)

    def test_fallback_without_scenedetect(self):
        orig = qc_scenes.adaptive_cuts; qc_scenes.adaptive_cuts = lambda p: None
        try:
            old = qc_post.scene_times(self.hard, 12.0)
            segs, info = qc_scenes.cuts(self.hard, 12.0, old)
        finally: qc_scenes.adaptive_cuts = orig
        self.assertEqual(info["detector"], "ffmpeg"); self.assertEqual(len(segs), 4)

    def test_duplicate_scene_found(self):
        segs = [(0, 3), (3, 6), (6, 9), (9, 12)]
        hs = qc_scenes.hashes(self.hard, segs, 640)
        self.assertIn((0, 3), [(i, j) for i, j, _d in qc_scenes.duplicates(hs)])

    def test_export_json(self):
        out = os.path.join(TD, "cuts.json"); segs = [(0.0, 3.0), (3.0, 6.0)]
        qc_scenes.export(out, self.hard, segs, {"detector": "x"}, [1, 2], [1.0, 4.0, 5.0])
        d = json.load(open(out))
        self.assertEqual([r["beats"] for r in d["segments"]], [1, 2]); self.assertEqual(d["segments"][1]["hash"], "%016x" % 2)

    @unittest.skipUnless(HAVE_SD, "scenedetect not installed")
    def test_adaptive_hard_cuts(self):
        c = qc_scenes.adaptive_cuts(self.hard)
        for t in (3.0, 6.0, 9.0): self.assertTrue(any(abs(x - t) < 0.15 for x in c), (t, c))

    @unittest.skipUnless(HAVE_SD, "scenedetect not installed")
    def test_crossfade_found_by_merged_splitter(self):
        segs, info = qc_scenes.cuts(self.fade, 7.0, qc_post.scene_times(self.fade, 7.0))
        self.assertEqual(info["detector"], "adaptive+ffmpeg")
        self.assertTrue(any(2.5 < a < 4.5 for a, _b in segs[1:]), segs)


if __name__ == "__main__":
    unittest.main(verbosity=2)
