#!/usr/bin/env python3
"""Owner gates of scripts/release_gate.py + auto_draft redo (no network, no upload)."""
import contextlib, datetime, io, json, os, sys, tempfile, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import auto_draft as AD
import release_gate as G

NOW = datetime.datetime(2026, 12, 4, 12, tzinfo=datetime.timezone.utc)
PLAN = {"slots": [{"id": "tokens.vi", "kind": "long", "own_api_turn": True, "publish_at": "2026-12-08T11:00:00+07:00"}]}
SHA = AD.sha(os.path.join(ROOT, "render/long/tokens.vi.json"))


def draft(**kw):
    return dict({"id": "tokens.vi", "slug": "tokens", "lang": "vi", "kind": "long", "stage": "draft_silent", "script_sha": SHA, "drafted_at": "2026-12-04T01:00:00Z"}, **kw)


def final(**kw):
    return dict(draft(stage="final_review", voiced_sha=SHA, voiced_at="2026-12-04T03:00:00Z", run_id=1, qc={"post": {"score": 95, "pass": True, "critical": 0}}), **kw)


def ok(stage, at="2026-12-04T05:00:00.000Z", **kw):
    return dict({"stage": stage, "at": at, "fix": False}, **kw)


class Voice(unittest.TestCase):
    def test_approved_current_version(self):
        self.assertEqual(G.voice_check(draft(), ok("visual_approved")), "")

    def test_short_item(self):   # items store lang "vi"; the script and workflow suffix come from the id
        it = {"id": "agents.vi.v3", "slug": "agents", "lang": "vi", "kind": "short", "stage": "draft_silent", "drafted_at": "2026-12-04T01:00:00Z"}
        it["script_sha"] = G.AD.sha(G.script_path(it))
        self.assertEqual(G.suffix(it), "vi.v3")
        self.assertEqual(G.voice_check(it, ok("visual_approved")), "")

    def test_blocks(self):
        import auto_gate as A   # these cases are about the human-approval path: pin auto publishing off
        old, A.config = A.config, lambda: {"stop": False, "enabled": False}
        self.addCleanup(setattr, A, "config", old)
        for it, rv in ((draft(), None), (draft(), ok("draft_silent")), (draft(), ok("visual_approved", fix=True)),
                       (draft(), ok("visual_approved", "2026-12-03T00:00:00Z")), (draft(script_sha="old"), ok("visual_approved")),
                       (draft(drafted_at=None), ok("visual_approved")), (draft(kind="short"), ok("visual_approved")),
                       (final(), ok("visual_approved")), (draft(voice_failed_at="2026-12-04T06:00:00Z"), ok("visual_approved"))):
            self.assertNotEqual(G.voice_check(it, rv), "", (it, rv))


class Upload(unittest.TestCase):
    def test_approved_final(self):
        self.assertEqual(G.upload_check(final(), ok("approved"), PLAN, NOW), "")

    def test_blocks(self):
        for it, rv in ((final(), ok("final_review")), (final(), ok("approved", "2026-12-04T02:00:00Z")), (final(voiced_sha="old"), ok("approved")),
                       (final(voiced_sha=None), ok("approved")), (final(upload={"state": "uploading"}), ok("approved")),
                       (final(qc={"post": {"score": 91, "pass": False, "critical": 0}}), ok("approved"))):
            self.assertNotEqual(G.upload_check(it, rv, PLAN, NOW), "", (it, rv))
        self.assertIn("API turn", G.upload_check(final(), ok("approved"), {"slots": []}, NOW))

    def test_daily_count_and_secrets(self):
        items = [{"upload": {"at": "2026-12-04T09:00:00Z"}}, {"upload": {"at": "2026-12-02T09:00:00Z"}}, {}]
        self.assertEqual(G.uploads_today(items, NOW), 1)
        self.assertEqual(G.yt_secrets_missing("vi", {}), ["YT_REFRESH_TOKEN_VI", "YT_CLIENT_ID", "YT_CLIENT_SECRET"])
        self.assertEqual(G.yt_secrets_missing("pt-BR", {"YT_REFRESH_TOKEN_PT_BR": "x", "YT_CLIENT_ID": "y", "YT_CLIENT_SECRET": "z"}), [])

    def test_switch_ships_off(self):
        self.assertEqual(G.upload_config(), (False, 5))

    def test_send_stays_dry_while_switch_is_off(self):
        with tempfile.TemporaryDirectory() as td:
            old = AD.VIDEOS, G.PLAN, G.utcnow, G.gh
            AD.VIDEOS, G.PLAN, G.utcnow = os.path.join(td, "v.json"), os.path.join(td, "p.json"), lambda: NOW
            G.gh = lambda *a, **k: self.fail("dry-run must not call gh")
            try:
                json.dump({"items": [final()]}, open(AD.VIDEOS, "w")); json.dump(PLAN, open(G.PLAN, "w"))
                rv = os.path.join(td, "r.json"); json.dump({"tokens.vi": ok("approved")}, open(rv, "w"))
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    self.assertEqual(G.main(["upload", "--send", "--reviews", rv]), 0)
                self.assertIn("DRY-RUN tokens.vi -> private", out.getvalue())
                self.assertNotIn("upload", AD.load()["items"][0])
            finally:
                AD.VIDEOS, G.PLAN, G.utcnow, G.gh = old

    def test_no_secret_is_a_quiet_skip(self):
        old = os.environ.pop("REVIEW_FIREBASE_SA", None)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(G.main(["voice", "--send"]), 0)
        finally:
            if old is not None:
                os.environ["REVIEW_FIREBASE_SA"] = old


if __name__ == "__main__":
    unittest.main()
