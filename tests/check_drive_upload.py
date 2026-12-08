#!/usr/bin/env python3
"""drive_upload: retries a broken transfer, and a failure is annotated without secrets or URLs. No network."""
import contextlib, io, json, os, sys, tempfile, unittest, urllib.error
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts", "drive_upload.py")).read()


class T(unittest.TestCase):
    def run_main(self, put_errors):
        ns = {"__name__": "x"}
        exec(src.replace("\nmain()\n", "\n"), ns)
        errors = list(put_errors)
        def put(url, path, mime):
            if errors: raise errors.pop(0)
            return "fid"
        ns["put"] = put
        ns["api"] = lambda key, op, **b: {"drive_id": "d", "upload_url": "https://www.googleapis.com/upload/SECRET"}
        ns["time"].sleep = lambda s: None
        f = os.path.join(tempfile.mkdtemp(), "v.mp4"); open(f, "w").write("x")
        os.environ["LEXKITE_DRIVE_CLI_KEY"] = "k" * 32; os.environ.pop("GITHUB_STEP_SUMMARY", None)
        argv, out, code = sys.argv, io.StringIO(), 0
        sys.argv = ["x", "es", "slug", f]
        try:
            with contextlib.redirect_stdout(out): ns["main"]()
        except SystemExit as e:
            code = e.code
        finally:
            sys.argv = argv
        return code, out.getvalue()

    def test_retry_then_success(self):
        self.assertEqual(self.run_main([urllib.error.URLError("x")])[0], 0)

    def test_failure_is_annotated_without_url(self):
        code, out = self.run_main([urllib.error.URLError("x")] * 3)
        self.assertTrue(code)
        self.assertIn("::error title=Drive upload failed::", out)
        self.assertNotIn("SECRET", out)

    def test_daily_quota_is_a_deferral_not_a_failure(self):
        ns = {"__name__": "x"}
        exec(src.replace("\nmain()\n", "\n"), ns)
        def boom(req, timeout=0):
            raise urllib.error.HTTPError("u", 429, "x", {}, io.BytesIO(b'{"error": "d1-budget"}'))
        ns["urllib"].request.urlopen = boom
        ns["time"].sleep = lambda s: None                            # the budget backoff waits 60 s + 120 s for real otherwise (181 s per pipeline tick)
        out, code = io.StringIO(), "unset"
        try:
            with contextlib.redirect_stdout(out): ns["api"]("k" * 32, "upload_session", name="v.mp4")
        except SystemExit as e:
            code = e.code
        self.assertEqual(code, 0)                                    # run stays green, no drive-links.json: the pipeline stores it again later
        self.assertIn("::warning title=Drive quota, will retry later::", out.getvalue())


if __name__ == "__main__":
    unittest.main()
