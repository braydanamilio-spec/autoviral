#!/usr/bin/env python3
"""9 channels: text splitting (ja/hi), free-voice chains, channel config, upload rotation, Facebook gate. No network, no audio."""
import collections, datetime, glob, json, os, sys, unittest

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in ("render", "scripts"):
    sys.path.insert(0, os.path.join(R, p))
import langs, tts, release_gate as RG, schedule_plan as SP, gc_release as GC, auto_draft as AD   # noqa: E402


def load(p):
    return json.load(open(os.path.join(R, p), encoding="utf-8"))


class Langs(unittest.TestCase):
    def test_latin_unchanged(self):
        for p in glob.glob(os.path.join(R, "render/long/*.vi.json")):
            for ch in json.load(open(p, encoding="utf-8"))["chapters"]:
                for sc in ch["scenes"]:
                    s = sc.get("say", "")
                    self.assertEqual(langs.split(s), s.split())
                    self.assertEqual(langs.join(s.split()), " ".join(s.split()))

    def test_japanese(self):
        s = "AIはなぜ忘れるのでしょうか。コンテキストウィンドウは、机の大きさです。"
        w = langs.split(s)
        self.assertGreater(len(w), 3)
        self.assertEqual(langs.join(w), s)
        self.assertTrue(all(x[0] not in "。、" for x in w))

    def test_hindi_marks_stay_in_words(self):
        import re
        self.assertEqual(re.findall(langs.WORD, "कॉन्टेक्स्ट विंडो भूल जाती है।"), ["कॉन्टेक्स्ट", "विंडो", "भूल", "जाती", "है"])

    def test_voice_chains(self):
        for l in langs.NEW:
            plan = tts._plan("auto", l, "volume", False)
            self.assertTrue(plan, l)
            self.assertNotIn("edge", plan)
            self.assertNotIn("elevenlabs", plan)

    def test_channels(self):
        man = load("brand/manifest.json")["channels"]
        ch = {c["id"]: c for c in load("config/channels.json")["channels"]}
        sched = load("config/publish_schedule.json")["channels"]
        self.assertEqual(set(sched), set(man))
        for l in man:
            for k in ("ytTokenEnv", "fbPageEnv", "fbTokenEnv"):
                self.assertTrue(ch[l][k].endswith(l.upper().replace("-", "_")), (l, k))
        wf = open(os.path.join(R, ".github/workflows/publish-approved.yml"), encoding="utf-8").read()
        for l in man:
            for k in ("YT_REFRESH_TOKEN", "FB_PAGE_ID", "FB_PAGE_TOKEN"):
                self.assertIn("secrets.%s_%s " % (k, l.upper().replace("-", "_")), wf)

    def test_calendar(self):
        slots = SP.build(datetime.date(2026, 12, 7), 18, {("vi", "long"): [{"id": "a%d" % i} for i in range(9)]})
        times = sorted(datetime.datetime.fromisoformat(s[k]) for s in slots for k in ("publish_at", "fb_publish_at"))
        self.assertTrue(all((b - a).total_seconds() >= 600 for a, b in zip(times, times[1:])))
        for key in ("publish_at", "fb_publish_at"):
            for c in SP.CFG["channels"]:
                t = sorted(datetime.datetime.fromisoformat(s[key]) for s in slots if s["channel"] == c)
                self.assertTrue(all((b - a).total_seconds() >= 4 * 3600 for a, b in zip(t, t[1:])), c)
        self.assertTrue(all(v <= 36 for v in collections.Counter(s["date"] for s in slots).values()))
        own = [s for s in slots if s["own_api_turn"]]
        self.assertTrue(all(v == 5 for v in collections.Counter(s["date"] for s in own).values()))
        per = collections.Counter(s["channel"] for s in own)
        self.assertEqual(max(per.values()), min(per.values()))
        self.assertEqual(len([s for s in slots if s["id"]]), 9)
        self.assertEqual(max(collections.Counter(s["date"] for s in slots if s["id"]).values()), 1)

    def test_private_test_is_private_and_gated(self):
        import contextlib, io, tempfile
        from unittest import mock
        G = GC.GP
        d = tempfile.mkdtemp(); v = os.path.join(d, "x.mp4"); open(v, "wb").write(b"0")
        posts = []

        def gc(method, path, body=None, **kw):
            if path == "posts":
                posts.append(body)
            return 200, {"post": {"id": "1", "status": "draft"}}

        def run(env, *extra):
            argv = ["g", "--story", "long-x", "--lang", "en", "--kind", "long", "--video", v, "--title", "t", "--platforms", "yt", "--send", "--private-test", *extra]
            with mock.patch.object(sys, "argv", argv), mock.patch.object(G, "ENV", env), mock.patch.object(G, "gc", gc), mock.patch.object(G, "upload", lambda *a: "m"), \
                    mock.patch.object(G, "accounts", lambda: [{"id": 43, "platform": "youtube"}]), mock.patch.object(G, "QF", os.path.join(d, "q.json")), contextlib.redirect_stdout(io.StringIO()):
                G.main()
        ok = {"GRABCAST_ACC_YT_EN": "43", "GRABCAST_API_KEY": "k", "GRABCAST_WORKSPACE": "w"}
        with self.assertRaises(SystemExit):
            run(ok)                                                   # not approved
        with self.assertRaises(SystemExit):
            run({}, "--approved-id", "long-x:en.long")                # no account mapped
        self.assertEqual(posts, [])
        run(ok, "--approved-id", "long-x:en.long")
        opt = posts[0]["targets"][0]["options"]
        self.assertEqual((opt["privacy_status"], opt["contains_synthetic_media"]), ("private", True))

    def test_grabcast_off_and_gated(self):
        c = GC.cfg()
        self.assertFalse(GC.enabled(dict(c, owner_ok=None)))
        self.assertFalse(GC.enabled(dict(c, enabled=False)))
        self.assertEqual(GC.published_id({"status": "scheduled", "targets": [{"status": "scheduled", "platform_post_id": "x"}]}), "")
        self.assertEqual(GC.published_id({"targets": [{"status": "published"}]}), "")
        self.assertEqual(GC.published_id({"targets": [{"status": "published", "platform_post_id": "abc"}]}), "abc")
        with self.assertRaises(GC.Defer):
            GC.check_response(422, {"error": {"code": "rate_cap"}}, "schedule")
        with self.assertRaises(GC.Stop):
            GC.check_response(503, {"error": "db_budget_guard"}, "create")
        at = datetime.datetime(2026, 12, 8, 4, tzinfo=datetime.timezone.utc)
        done = [{"id": "x%d" % i, "lang": "vi", "upload": {"state": "scheduled", "publish_at": (at + datetime.timedelta(hours=5 * i + 5)).isoformat()}} for i in range(4)]
        self.assertIn("account cap", GC.over_cap(done, {"id": "n", "lang": "vi"}, at, c))
        self.assertEqual(GC.over_cap(done, {"id": "n", "lang": "en"}, at, c), "")

    def test_rolling_production(self):
        c = [{"id": "%s%d" % (l, i), "lang": l, "kind": "long", "pre": {"score": 99}} for l in ("vi", "es") for i in range(9)]
        got = AD.rolling(c, [{"lang": "vi", "stage": "draft_silent"}] * 5)
        self.assertEqual([x["lang"] for x in got[:5]], ["es"] * 5)
        self.assertEqual(sum(x["lang"] == "vi" for x in got), 2)

    def test_facebook_off_and_gated(self):
        self.assertFalse(RG.facebook_enabled())
        now = datetime.datetime.now(datetime.timezone.utc)
        self.assertIn("already", RG.facebook_check({"facebook": {"state": "scheduled"}}, None, now))
        self.assertIn("not on YouTube", RG.facebook_check({"id": "x.es"}, None, now))
        self.assertIn("not approved", RG.facebook_check({"id": "x.es", "upload": {"state": "uploaded", "yt_id": "abc"}}, None, now))


if __name__ == "__main__":
    unittest.main()
