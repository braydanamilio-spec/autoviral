#!/usr/bin/env python3
"""scripts/auto_gate.py must stay fail-closed."""
import datetime, json, os, sys, unittest

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(R, "scripts"))
import auto_gate as A

NOW = datetime.datetime(2026, 12, 5, tzinfo=datetime.timezone.utc)
ON = {"stop": False, "enabled": True, "owner_ok": "x", "private_test_ok": "x", "heard_languages": ["vi"], "source_max_age_days": 90}
PRE = lambda p: {"score": 99, "pass": True, "critical": 0}


def item(**kw):
    it = {"id": "tokens.vi", "slug": "tokens", "lang": "vi", "kind": "long", "stage": "final_review", "title": "T",
          "qc": {"post": {"score": 95, "pass": True, "critical": 0, "incomplete": False, "criteria": {k: 1.0 for k in A.MIN_SHARE}}}}
    it["voiced_sha"] = A.AD.sha(A.script_path(it))
    it.update(kw)
    return it


def why(it=None, c=ON, review=None, others=()):
    it = it or item()
    return A.reasons(it, review, [it] + list(others), c, NOW, PRE)


class Gate(unittest.TestCase):
    def test_all_proven(self):
        self.assertEqual(why(), [])

    def test_repo_switch_needs_dated_owner_ok(self):
        c = json.load(open(os.path.join(R, "config/auto_publish.json"), encoding="utf-8"))
        if c["enabled"]:   # on since 2026-12-10 (owner): never without a dated record
            self.assertRegex(c["owner_ok"] or "", r"^20\d\d-\d\d-\d\d ")
            self.assertRegex(c["private_test_ok"] or "", r"^20\d\d-\d\d-\d\d ")

    def test_switches(self):
        for k, v in (("stop", True), ("stop", None), ("enabled", False), ("owner_ok", None), ("private_test_ok", None), ("heard_languages", [])):
            self.assertTrue(why(c=dict(ON, **{k: v})), k)
        self.assertTrue(A.stopped(A.config("/nonexistent")))

    def test_blocks(self):
        good = item()["qc"]["post"]
        bad = [item(hold="x"), item(kind="short"), item(stage="draft_silent"), item(voiced_sha="old"), item(title=""), item(qc={}),
               item(qc={"post": dict(good, incomplete=True)}), item(qc={"post": dict(good, score=74)}), item(qc={"post": dict(good, criteria={})}),
               item(qc={"post": dict(good, criteria=dict(good["criteria"], sync=.5))})]
        for it in bad:
            self.assertTrue(why(it), it)
        self.assertTrue(why(review={"fix": True, "stage": "final_review"}))
        self.assertTrue(why(review={"stage": "rejected"}))
        self.assertTrue(why(others=[{"id": "other", "title": "t", "upload": {"state": "uploaded"}}]))
        self.assertTrue(A.reasons(item(), None, [], ON, NOW + datetime.timedelta(days=200), PRE))
        self.assertTrue(A.reasons(item(), None, [], ON, NOW, lambda p: None))

    def test_unreviewed_video_never_claims_a_human_review(self):
        import long_release as LR
        S = json.load(open(os.path.join(R, "render/long/tokens.en.json"), encoding="utf-8"))
        make = lambda **k: LR.meta("tokens", "en", {}, S, [], "https://x", "t", **k)
        for k in ("description", "fb_caption"):
            self.assertIn("reviewed by a person", make()[k])
            self.assertNotIn("reviewed by a person", make(reviewed=False)[k])
            self.assertIn("AI-generated narration.", make(reviewed=False)[k])
            self.assertIn("trademarks", make(reviewed=False)[k])
        self.assertEqual(set(LR.AI_ONLY), set(LR.disc_lines()))

    def test_grabcast_and_facebook_need_dated_owner_ok(self):
        import gc_release as G
        c = json.load(open(os.path.join(R, "config/publish_schedule.json"), encoding="utf-8"))["grabcast"]
        if c["enabled"]:
            self.assertRegex(c["owner_ok"] or "", r"^20\d\d-\d\d-\d\d ")
        if c["facebook"]:   # on since 2026-12-11 (owner): never without a dated record
            self.assertRegex(c.get("facebook_owner_ok") or "", r"^20\d\d-\d\d-\d\d ")
        for bad in ({"facebook": True}, {"facebook": True, "facebook_owner_ok": "yes"}, {"facebook": "true", "facebook_owner_ok": "2026-12-11 x"}):
            self.assertFalse(G.facebook_on(bad), bad)
        self.assertTrue(G.facebook_on({"facebook": True, "facebook_owner_ok": "2026-12-11 owner"}))

    def test_short_has_the_same_gate(self):
        sid = "context-windows.en.v3"
        short = item(id=sid, slug="context-windows", lang="en.v3", kind="short")
        short["voiced_sha"] = A.AD.sha(A.script_path(short))
        c = dict(ON, heard_languages=["en"])
        self.assertEqual(A.reasons(short, None, [short], c, NOW, PRE), [])          # channel "en" was heard -> its Shorts too
        self.assertTrue(A.reasons(short, None, [short], ON, NOW, PRE))               # "en" not heard
        for bad in (dict(short, voiced_sha="old"), dict(short, qc={"post": dict(short["qc"]["post"], score=74)}), dict(short, hold="x")):
            self.assertTrue(A.reasons(bad, None, [bad], c, NOW, PRE), bad)
        twin = {"id": "other", "title": "x", "slug": "context-windows", "lang": "en.v3", "kind": "short", "upload": {"state": "scheduled"}}
        self.assertTrue(A.reasons(short, None, [short, twin], c, NOW, PRE))         # never the same Short twice

    def test_short_meta(self):
        import long_release as LR
        S = json.load(open(os.path.join(R, "render/context-windows.en.v3.json"), encoding="utf-8"))
        m = LR.short_meta("context-windows", "en", {}, S, "https://x", "t", reviewed=False)
        self.assertIn("#Shorts", m["description"])
        self.assertIn("AI-generated narration.", m["description"])
        self.assertNotIn("reviewed by a person", m["fb_caption"])
        self.assertEqual(m["title"], S["title"][:100])

    def test_facebook_without_page_id_is_skipped(self):
        import argparse, gc_release as G
        calls = []
        saved = G.GP.gc, G.GP.upload, G.RG.update_item, os.environ.pop("GRABCAST_ACC_FB_EN", None)
        G.GP.gc = G.GP.upload = G.RG.update_item = lambda *a, **k: calls.append(a)
        try:
            it = {"id": "x.en", "lang": "en", "voiced_sha": "s"}
            self.assertEqual(G.facebook_post(argparse.Namespace(push=False), it, {"fb_publish_at": "2026-12-07T10:00:00Z"}, {}, "v"), 0)
        finally:
            G.GP.gc, G.GP.upload, G.RG.update_item = saved[:3]
            if saved[3]:
                os.environ["GRABCAST_ACC_FB_EN"] = saved[3]
        self.assertEqual(calls, [])

    def test_synthetic_flag_is_sent(self):
        for f, s in (("scripts/yt_upload.py", '"containsSyntheticMedia": True'), ("scripts/gc_release.py", '"contains_synthetic_media": True')):
            self.assertIn(s, open(os.path.join(R, f), encoding="utf-8").read())


if __name__ == "__main__":
    unittest.main()
