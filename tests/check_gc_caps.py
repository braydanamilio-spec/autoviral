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

    def test_pending_cap(self):
        now = time.time()
        items = [{"id": "x%d" % i, "lang": "l%d" % (i % 40), "upload": {"state": "scheduled", "publish_at": iso(now + 3600 * (30 + i))}} for i in range(300)]
        it = {"id": "new", "lang": "vi"}
        self.assertIn("pending cap", G.over_cap(items, it, RG.ts(iso(now + 3600 * 400)), dict(C, per_account_youtube=99, min_hours_same_channel=0)))
        self.assertEqual(G.over_cap(items[:-1], it, RG.ts(iso(now + 3600 * 400)), dict(C, per_account_youtube=99, min_hours_same_channel=0)), "")


if __name__ == "__main__":
    unittest.main()
