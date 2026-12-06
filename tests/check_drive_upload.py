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


if __name__ == "__main__":
    unittest.main()
