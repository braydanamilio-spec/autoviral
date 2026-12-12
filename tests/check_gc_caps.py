#!/usr/bin/env python3
"""GrabCast caps in scripts/gc_release.py (no network): 300 waiting posts per owner, 36 a day, horizon ~4.5 days."""
import json, os, sys, time, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import gc_release as G
import release_gate as RG

C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "config", "publish_schedule.json")))["grabcast"]


def iso(t): return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))


class T(unittest.TestCase):
    def test_horizon_and_limits_in_config(self):
        self.assertGreaterEqual(C["schedule_ahead_hours"], 96)
        self.assertEqual(C["max_pending"], 300)
        self.assertLessEqual(C["total_per_day"], 100)

    def test_dead_api_host_is_detected(self):
        self.assertTrue(G.host_gone('upload-url: 404 {"raw": "\\n<html><head>\\n<meta http-equiv=..."}'))
        self.assertFalse(G.host_gone('upload-url: 404 {"error": {"code": "not_found"}}'))
        self.assertFalse(G.host_gone("upload-url: 503 <html>"))

    def test_pending_cap(self):
        now = time.time()
        items = [{"id": "x%d" % i, "lang": "l%d" % (i % 40), "upload": {"state": "scheduled", "publish_at": iso(now + 3600 * (30 + i))}} for i in range(300)]
        it = {"id": "new", "lang": "vi"}
        self.assertIn("pending cap", G.over_cap(items, it, RG.ts(iso(now + 3600 * 400)), dict(C, per_account_youtube=99, min_hours_same_channel=0)))
        self.assertEqual(G.over_cap(items[:-1], it, RG.ts(iso(now + 3600 * 400)), dict(C, per_account_youtube=99, min_hours_same_channel=0)), "")

    def test_shorts_share_the_channel_caps(self):
        c = dict(C, min_hours_same_channel=0, facebook=False)
        day = RG.ts("2026-12-20T12:00:00Z")
        up = lambda i, k, lang, h: {"id": "%s%d" % (k, i), "kind": k, "lang": lang, "upload": {"state": "scheduled", "publish_at": iso(day.timestamp() + 3600 * h)}}
        short = {"id": "new.en.v3", "kind": "short", "lang": "en.v3"}
        three = [up(i, "short", "en.v3", i - 3) for i in range(3)]
        self.assertIn("short cap 3/day", G.over_cap(three, short, day, c))                       # max_shorts per channel and day
        self.assertEqual(G.over_cap(three[:2], short, day, c), "")
        self.assertEqual(G.over_cap([up(0, "short", "de.v3", 0)] * 3, short, day, c), "")      # other channel
        self.assertIn("long cap 1/day", G.over_cap([up(0, "long", "en", -2)], {"id": "x.en", "lang": "en"}, day, c))
        self.assertEqual(G.over_cap([up(0, "long", "en", -2)], short, day, c), "")             # a long does not use a Short turn
        four = [up(0, "long", "en", -4)] + three
        self.assertIn("account cap", G.over_cap(four, dict(short, id="y"), day, dict(c, max_shorts=9)))   # long + Shorts <= per_account
        self.assertEqual(G.artifact_name({"slug": "rag", "lang": "en.v3", "kind": "short"}), "videos-rag")
        self.assertEqual(G.artifact_name({"slug": "rag", "lang": "en"}), "long-rag-en")

    def test_facebook_counts_in_the_total(self):
        c = dict(C, min_hours_same_channel=0, per_account_youtube=99, max_shorts=99, max_longs=99, total_per_day=4,
                 facebook=True, facebook_owner_ok="2026-12-11 test")
        at = RG.ts("2026-12-20T12:00:00Z")
        fb = {"via": "grabcast", "state": "scheduled", "publish_at": "2026-12-20T13:30:00Z"}
        items = [{"id": "a", "lang": "l1", "upload": {"state": "scheduled", "publish_at": "2026-12-20T12:00:00Z"}, "facebook": fb}]
        self.assertEqual(G.over_cap(items, {"id": "n", "lang": "vi"}, at, c), "")                   # 2 + 2 = 4
        items.append({"id": "b", "lang": "l2", "upload": {"state": "scheduled", "publish_at": "2026-12-20T11:00:00Z"}})
        self.assertIn("total cap", G.over_cap(items, {"id": "n", "lang": "vi"}, at, c))


if __name__ == "__main__":
    unittest.main()
