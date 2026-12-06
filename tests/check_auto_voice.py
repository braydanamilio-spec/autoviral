#!/usr/bin/env python3
"""Auto voiced renders (scripts/auto_voice.py): screen, language allow-list, no re-render, daily cap. No network."""
import json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import auto_voice as V

PRE = lambda p: {"score": 99, "pass": True, "critical": 0}


def q(visual, critical=()):
    s = {"technical": (6, 6), "layout": (4, 4), "frames": (4, 4), "brand": (6, 6), "thumbnail": (4, 4), "visual": (visual, 28),
         "pacing": (8, 8), "loudness": (0, 10), "voice_asr": (0, 16)}
    return {"criteria": {k: {"score": a, "max": b} for k, (a, b) in s.items()}, "critical": list(critical)}


class T(unittest.TestCase):
    def test_screen(self):
        self.assertTrue(V.draft_screen(q(25, ["loudness -inf", "voice missing: x"]))[0])
        self.assertFalse(V.draft_screen(q(21))[0])
        self.assertFalse(V.draft_screen(q(28, ["pacing: picture static 6 s"]))[0])
        self.assertFalse(V.draft_screen({})[0])

    def test_config_keeps_unheard_voices_out(self):
        c = V.config()
        self.assertEqual(set(c["languages"]), {"vi", "en", "pt-BR", "de", "fr"})
        todo, skip = V.candidates(c, [], None, pre=PRE)
        self.assertTrue(todo and all(x["lang"] in c["languages"] for x in todo))
        self.assertTrue(any(i.endswith(".es") for i, _ in skip))

    def test_never_renders_twice(self):
        c = V.config(); first = V.candidates(c, [], None, pre=PRE)[0][0]
        for item in ({"stage": "final_review"}, {"stage": "draft_silent", "auto_voice": {"sig": first["sig"]}}, {"stage": "draft_silent", "hold": "x"}):
            todo, _ = V.candidates(c, [dict(item, id=first["id"], lang=first["lang"])], None, pre=PRE)
            self.assertNotIn(first["id"], [x["id"] for x in todo])

    def test_daily_cap_counts_voiced_only(self):
        items = [{"auto_voice": {"voiced": True, "at": "2026-12-06T01:00:00Z"}}, {"auto_voice": {"voiced": False, "at": "2026-12-06T02:00:00Z"}}]
        self.assertEqual(V.voiced_today(items, "2026-12-06T09:00:00Z"), 1)

    def test_off_when_unreadable(self):
        self.assertEqual(V.config("/nonexistent"), {})


if __name__ == "__main__":
    unittest.main()
