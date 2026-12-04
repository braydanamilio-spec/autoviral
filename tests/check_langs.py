#!/usr/bin/env python3
"""9 channels: text splitting (ja/hi), free-voice chains, channel config, upload rotation, Facebook gate. No network, no audio."""
import collections, datetime, glob, json, os, sys, unittest

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in ("render", "scripts"):
    sys.path.insert(0, os.path.join(R, p))
import langs, tts, release_gate as RG   # noqa: E402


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

    def test_rotation_in_plan(self):
        plan = load("pipeline/data/schedule/plan.json")
        api = [s for s in plan["slots"] if s["route"] in ("api", "api_skipped")]
        self.assertTrue(all(v == 5 for v in collections.Counter(s["date"] for s in api).values()))
        per = collections.Counter(s["channel"] for s in api)
        self.assertLessEqual(max(per.values()) - min(per.values()), 1)
        times = sorted(datetime.datetime.fromisoformat(s[k]) for s in plan["slots"] for k in ("publish_at", "fb_publish_at"))
        self.assertTrue(all((b - a).total_seconds() >= 600 for a, b in zip(times, times[1:])))
        ids = [s["id"] for s in plan["slots"] if s["id"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_facebook_off_and_gated(self):
        self.assertFalse(RG.facebook_enabled())
        now = datetime.datetime.now(datetime.timezone.utc)
        self.assertIn("already", RG.facebook_check({"facebook": {"state": "scheduled"}}, None, now))
        self.assertIn("not on YouTube", RG.facebook_check({"id": "x.es"}, None, now))
        self.assertIn("not approved", RG.facebook_check({"id": "x.es", "upload": {"state": "uploaded", "yt_id": "abc"}}, None, now))


if __name__ == "__main__":
    unittest.main()
