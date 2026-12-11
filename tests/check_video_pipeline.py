#!/usr/bin/env python3
"""State transitions of scripts/video_pipeline.py. No network."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import video_pipeline as V

CFG = V.config()
NOW = "2026-12-06T12:00:00Z"
PRE = lambda p: {"score": 99, "pass": True, "critical": 0}
SIG = lambda p: "s1"
DONE = {"status": "completed", "conclusion": "success"}


def q(visual=26, critical=()):
    s = {"technical": (6, 6), "layout": (4, 4), "frames": (4, 4), "brand": (6, 6), "thumbnail": (4, 4), "visual": (visual, 28),
         "pacing": (8, 8), "loudness": (0, 10), "voice_asr": (0, 16)}
    return {"criteria": {k: {"score": a, "max": b} for k, (a, b) in s.items()}, "critical": list(critical)}


def running(state, **kw):
    return dict({"state": state, "run": 1, "since": "2026-12-06T11:00:00Z", "sig": "s1"}, **kw)


class T(unittest.TestCase):
    def test_config_covers_nine_languages(self):
        self.assertEqual(len(CFG["languages"]), 9)
        self.assertEqual([x[2] for x in V.videos(CFG)[:9]], CFG["languages"])
        self.assertEqual({x[1] for x in V.videos(CFG)[:9]}, {CFG["topics"][0]})

    def test_happy_path(self):
        self.assertEqual(V.next_action(None, "s1"), "draft")
        p = V.transition(running("draft_running"), DONE, q(), NOW, CFG)
        self.assertEqual(p["state"], "draft_ok")
        self.assertEqual(V.next_action({"stage": "draft_silent", "pipe": p}, "s1"), "voice")
        self.assertEqual(V.next_action({"stage": "draft_silent", "pipe": p}, "s2"), "draft")
        p = V.transition(running("voice_running"), DONE, {"status": "pass", "score": 95, "critical": []}, NOW, CFG)
        self.assertEqual((p["state"], p["stored"], p["alert"]), ("done", True, False))
        self.assertIsNone(V.next_action({"stage": "final_review", "pipe": p}, "s2"))

    def test_qc_failure_is_not_retried_until_something_changes(self):
        for p in (V.transition(running("draft_running"), DONE, q(20), NOW, CFG),
                  V.transition(running("voice_running"), DONE, {"status": "qc_failed", "score": 91, "critical": []}, NOW, CFG)):
            self.assertEqual(p["state"], "qc_failed")
            self.assertTrue(p["reason"])
            self.assertIsNone(V.next_action({"pipe": dict(p, sig="s1")}, "s1"))
            self.assertEqual(V.next_action({"pipe": dict(p, sig="s1")}, "s2"), "draft")

    def test_fail_closed(self):
        self.assertFalse(V.draft_screen({})[0])
        self.assertFalse(V.draft_screen(q(28, ["pacing: picture static 6 s"]))[0])
        self.assertTrue(V.draft_screen(q(28, ["loudness -inf", "voice missing: x"]))[0])
        self.assertEqual(V.transition(running("voice_running"), DONE, {"score": 99}, NOW, CFG)["state"], "qc_failed")
        self.assertEqual(V.config("/nonexistent"), {})

    def test_infra_retry_is_limited(self):
        p = running("voice_running")
        for n, want in ((1, "infra_retry"), (2, "infra_retry"), (3, "blocked")):
            p = V.transition(dict(p, state="voice_running"), {"status": "completed", "conclusion": "failure"}, {}, NOW, CFG)
            self.assertEqual((p["state"], p["tries"], p["alert"]), (want, n, n == 3))
        self.assertEqual(V.next_action({"pipe": {"state": "infra_retry", "step": "voice"}}, "s1"), "voice")

    def test_stuck_and_not_stored_alert(self):
        live = {"status": "in_progress"}
        self.assertEqual(V.transition(running("draft_running"), live, {}, NOW, CFG)["state"], "draft_running")
        p = V.transition(running("draft_running", since="2026-12-06T01:00:00Z"), live, {}, NOW, CFG)
        self.assertEqual((p["state"], p["alert"]), ("blocked", True))
        p = V.transition(running("voice_running"), DONE, {"status": "pass", "score": 95}, NOW, CFG, stored=False)
        self.assertEqual((p["state"], p["alert"], p["stored"]), ("store_pending", False, False))   # kept, not re-rendered, no alert yet
        self.assertEqual(V.next_action({"pipe": p}, "s1"), None)
        late = V.transition(dict(p, store_since="2026-12-04T00:00:00Z"), DONE, {"status": "pass", "score": 95}, NOW, CFG, stored=False)
        self.assertEqual((late["state"], late["alert"]), ("store_pending", True))   # still pending after a day: red
        done = V.transition(p, DONE, {"status": "pass", "score": 95}, NOW, CFG, stored=True)
        self.assertEqual((done["state"], done["stored"], done["alert"]), ("done", True, False))

    def test_limits_and_isolation(self):
        first = V.plan(CFG, [], None, NOW, pre=PRE, sig=SIG)
        lim = V.day_limits(CFG, [], NOW)
        self.assertEqual(len(first), lim["in_flight"])
        vids = V.videos(CFG)
        items = [{"id": vids[0][0], "pipe": {"state": "qc_failed", "sig": "s1"}}, {"id": vids[1][0], "pipe": {"state": "draft_running"}}]
        nxt = V.plan(CFG, items, None, NOW, pre=PRE, sig=SIG)
        self.assertEqual([x[1] for x in nxt], [v[0] for v in vids[2:2 + lim["in_flight"] - 1]])   # the failed one does not block, the running one takes a slot
        full = [{"id": "x%d" % i, "pipe": {"voiced": [NOW]}} for i in range(lim["long"])]
        full.append({"id": vids[0][0], "pipe": {"state": "draft_ok", "sig": "s1"}})
        longs = [x for x in V.plan(CFG, full, None, NOW, pre=PRE, sig=SIG) if not x[3].endswith(".v3")]
        self.assertEqual(longs, [])   # long voice quota used up and a render waits for a voice slot: no long voice and no new long draft takes a slot

    def test_voice_machinery_failure_refunds_quota_and_screen_matches_post_gate(self):
        p = {"state": "voice_running", "run": 1, "since": "2026-12-06T11:00:00Z", "voiced": [NOW, NOW]}
        self.assertEqual(len(V.transition(p, DONE, {}, NOW, CFG)["voiced"]), 1)
        self.assertAlmostEqual(V.SCREEN, 0.6083, places=3)
        self.assertEqual(V.PASS, 75)

    def test_failure_kind_decides_draft_or_voice(self):
        f = {"state": "qc_failed", "step": "voice", "sig": "old", "script_sha": "A", "fail_kind": "audio", "fails": 1, "updated": NOW}
        self.assertEqual(V.next_action({"pipe": f}, "new", "A", CFG, NOW), "voice")                     # only the sound failed: new voice
        self.assertEqual(V.next_action({"pipe": f}, "new", "B", CFG, NOW), "draft")                     # the script changed: draw it again
        self.assertEqual(V.next_action({"pipe": dict(f, fail_kind="visual")}, "new", "A", CFG, NOW), "draft")   # picture/pace/layout: silent draft first
        self.assertEqual(V.next_action({"pipe": dict(f, sig="new")}, "new", "A", CFG, NOW), None)
        self.assertEqual(V.next_action({"lang": "vi.v3", "pipe": dict(f, fail_kind="visual")}, "new", "A", CFG, NOW), "voice")   # Shorts have no silent draft
        locked = dict(f, fails=CFG.get("max_fails", 3))
        self.assertIsNone(V.next_action({"pipe": locked}, "new", "A", CFG, NOW))                       # the max_fails lock still wins
        aud = {"criteria": {"loudness": {"score": 2, "max": 10}, "visual": {"score": 27, "max": 28}, "layout": {"score": 4, "max": 4}}, "critical": []}
        vis = {"criteria": {"loudness": {"score": 10, "max": 10}, "visual": {"score": 21, "max": 28}}, "critical": []}
        self.assertEqual((V.fail_kind(aud), V.fail_kind(vis)), ("audio", "visual"))

    def test_overlay_edit_changes_only_that_videos_signature(self):
        vids = V.videos(CFG); long_ = [v for v in vids if not v[3].endswith(".v3")]
        a, b = long_[0][3], long_[1][3]
        pa, pb = V.signature_parts(a), V.signature_parts(b)
        ov = V.overlay_path(a); had = os.path.exists(ov)
        old = open(ov, "rb").read() if had else None
        try:
            open(ov, "wb").write((old or b"{}") + b" ")
            self.assertNotEqual(V.signature_parts(a)["visual"], pa["visual"])
            self.assertEqual(V.signature_parts(b)["visual"], pb["visual"])
            self.assertNotEqual(V.signature(a), V.combine(pa))
        finally:
            if had: open(ov, "wb").write(old)
            else: os.remove(ov)

    def test_draft_screen_checks_each_picture_criterion(self):
        rows = {"technical": (6, 6), "layout": (4, 4), "frames": (4, 4), "brand": (6, 6), "thumbnail": (4, 4), "visual": (28, 28), "pacing": (8, 8)}
        mk = lambda **kw: {"criteria": {k: {"score": kw.get(k, a), "max": b} for k, (a, b) in rows.items()}, "critical": []}
        self.assertTrue(V.draft_screen(mk())[0])
        ok, share, _ = V.draft_screen(mk(visual=20))
        self.assertFalse(ok); self.assertGreater(share, 60.8)       # the total alone would let it through
        self.assertFalse(V.draft_screen(mk(pacing=5.5))[0])
        self.assertTrue(V.draft_screen(mk(visual=26, pacing=7.5))[0])

    def test_signature_parts_are_separate(self):
        parts = V.signature_parts(V.videos(CFG)[0][3])
        self.assertEqual(sorted(parts), ["qc", "render", "script", "visual"])

    def test_ramp_goes_up_only_when_stable(self):
        late = "2026-12-21T12:00:00Z"
        self.assertEqual(V.day_limits(CFG, [], NOW)["step"], 0)
        self.assertEqual(V.day_limits(CFG, [], late)["step"], 0)               # no finished renders yet: stay at the first step
        good = [{"id": "g%d" % i, "updated": "2026-12-20T00:00:00Z", "pipe": {"state": "done", "step": "voice"}} for i in range(5)]
        self.assertEqual(V.day_limits(CFG, good, late), dict(long=9, short=18, in_flight=6, step=2))
        bad = good[:2] + [{"id": "b%d" % i, "updated": "2026-12-20T00:00:00Z", "pipe": {"state": "qc_failed", "step": "voice"}} for i in range(3)]
        self.assertEqual(V.day_limits(CFG, bad, late)["step"], 1)              # too many QC failures: one step down

    def test_a_renderer_change_does_not_send_a_screened_draft_back(self):
        it = {"stage": "draft_silent", "pipe": {"state": "draft_ok", "sig": "old", "script_sha": "s1"}}
        self.assertEqual(V.next_action(it, "new", "s1"), "voice")               # same script, new renderer: go on to the voice
        self.assertEqual(V.next_action(it, "new", "s2"), "draft")               # the script changed: screen again
        self.assertEqual(V.next_action(it, "new"), "draft")

    def test_a_locked_video_needs_a_new_script_or_the_lock_to_run_out(self):
        c = {"max_fails": 3, "fail_lock_hours": 12}
        it = {"stage": "draft_silent", "pipe": {"state": "qc_failed", "sig": "old", "script_sha": "s1", "fails": 3, "updated": "2026-12-06T08:00:00Z"}}
        self.assertEqual(V.next_action(it, "new", "s1", c, "2026-12-06T10:00:00Z"), None)      # renderer push alone: stays locked
        self.assertEqual(V.next_action(it, "new", "s2", c, "2026-12-06T10:00:00Z"), "draft")   # new script: tries again
        self.assertEqual(V.next_action(it, "new", "s1", c, "2026-12-07T10:00:00Z"), "draft")   # lock ran out
        it["pipe"]["fails"] = 2
        self.assertEqual(V.next_action(it, "new", "s1", c, "2026-12-06T10:00:00Z"), "draft")   # fewer failures: not locked

    def test_a_video_that_keeps_failing_waits_behind_the_others(self):
        cfg = dict(CFG, topics=["tokens", "caching"], all_topics_after=False, shorts={"enabled": False}, languages=["vi"], max_fails=3, ramp=[], max_in_flight=1)
        failing = {"id": "tokens.vi", "stage": "draft_silent", "pipe": {"state": "qc_failed", "sig": "old", "fails": 3}}
        got = V.plan(cfg, [failing], None, NOW, pre=PRE, sig=SIG)
        self.assertEqual([x[1] for x in got], ["caching.vi"])                   # the slot goes to the next topic
        failing["pipe"]["fails"] = 1
        self.assertEqual([x[1] for x in V.plan(cfg, [failing], None, NOW, pre=PRE, sig=SIG)], ["tokens.vi"])   # fewer failures: still first in line

    def test_shorts_join_the_same_machine_without_a_silent_draft(self):
        cfg = dict(CFG, topics=[], all_topics_after=False, shorts={"enabled": True, "topics": ["agents"]})
        got = V.plan(cfg, [], None, NOW, pre=PRE, sig=SIG)
        self.assertTrue(got and all(x[0] == "voice" and x[3].endswith(".v3") for x in got))
        self.assertEqual(V.run_title("agents", "es.v3", False), "render-video agents es.v3 final")
        self.assertEqual(V.next_action({"lang": "es.v3", "kind": "short", "pipe": {"state": "qc_failed", "sig": "s1"}}, "s1"), None)
        self.assertEqual(V.status([], cfg, NOW)["kinds"]["short"]["in_scope"], 9)

    def test_hold_and_stage_respected(self):
        cid = V.videos(CFG)[0][0]
        for item in ({"id": cid, "hold": "x"}, {"id": cid, "stage": "final_review"}, {"id": cid, "stage": "visual_approved"}):
            self.assertNotIn(cid, [x[1] for x in V.plan(CFG, [item], None, NOW, pre=PRE, sig=SIG)])

    def test_caption_never_claims_a_person_reviewed_pipeline_videos(self):
        import grabcast_post as G
        real = G.json.load
        try:
            G.json.load = lambda f: {"items": [{"id": "context-windows.es", "pipe": {"state": "done"}}]}
            self.assertNotIn("persona", G.disclosure("long-context-windows", "es"))
            self.assertIn("persona", G.disclosure("long-rag", "es"))
        finally:
            G.json.load = real

    def test_next_wait_chains_a_tick_only_when_work_waits(self):
        self.assertEqual(V.next_wait(CFG, [{"id": "tokens.vi", "pipe": running("voice_running")}], None, NOW, PRE, SIG), 300)
        self.assertEqual(V.next_wait(CFG, [], None, NOW, PRE, SIG), 60)            # startable now
        real = V.plan
        try:
            V.plan = lambda cfg, items, rv, now, pre=None, sig=None: [1] if now.startswith("2026-12-07") else []   # quota spent today, free tomorrow
            self.assertEqual(V.next_wait(CFG, [], None, NOW, PRE, SIG), 12 * 3600 + 120)
            V.plan = lambda *a, **k: []
            self.assertEqual(V.next_wait(CFG, [], None, NOW, PRE, SIG), -1)        # nothing eligible even tomorrow: no chain
        finally:
            V.plan = real

    def test_step_summary_keeps_latest_table_under_limit(self):
        import tempfile
        f = os.path.join(tempfile.mkdtemp(), "sum.md"); open(f, "w").write("drive note\n")
        for k in range(12):
            V.write_summary(f, "| row %d |\n" % k + "| x |\n" * 30000)   # ~240 KB per tick
            if k == 3: open(f, "a").write("hf note\n")
        s = open(f, encoding="utf-8").read()
        self.assertTrue(s.startswith("drive note\n"))
        self.assertEqual(s.count(V.SUMMARY_MARK), 1)
        self.assertIn("| row 11 |", s); self.assertIn("hf note", s)
        self.assertLess(len(s.encode("utf-8")), V.SUMMARY_MAX)
        V.write_summary(f, "| row x |\n" * 200000)                       # one table over the limit is cut, not dropped
        s = open(f, encoding="utf-8").read()
        self.assertLess(len(s.encode("utf-8")), V.SUMMARY_MAX); self.assertIn("table cut", s)

    def test_render_lang_comes_from_the_id(self):
        # rag.de.v3 stored lang "de": the tick looked for artifact qc-post-rag-de and blocked a Short that had passed POST QC
        self.assertEqual(V.render_lang({"id": "rag.de.v3", "slug": "rag", "lang": "de", "kind": "short"}), "de.v3")
        self.assertEqual(V.render_lang({"id": "rag.pt-BR.v3", "slug": "rag", "lang": "pt-BR.v3"}), "pt-BR.v3")
        self.assertEqual(V.render_lang({"id": "rag.de", "slug": "rag", "lang": "de"}), "de")
        self.assertEqual(V.render_lang({"id": "x", "slug": "rag", "lang": "fr"}), "fr")


if __name__ == "__main__":
    unittest.main()
