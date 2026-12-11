#!/usr/bin/env python3
"""scripts/hf_store.py: private repo only, path layout, retries; render-long stores to Drive or HF and fails when stored = 0."""
import os, sys, tempfile
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(R, "scripts"))
import hf_store as H

class Info:
    def __init__(self, private): self.private = private
class API:
    def __init__(self, private=True, fail=0): self.private, self.fail, self.calls = private, fail, []
    def repo_info(self, repo, repo_type=None): return Info(self.private)
    def upload_file(self, **kw):
        if self.fail: self.fail -= 1; raise OSError("boom")
        self.calls.append(kw)
H.time.sleep = lambda s: None
f = tempfile.mktemp(suffix=".mp4"); open(f, "wb").write(b"video")
os.environ["HF_BACKUP_REPO"] = "me/backup"
a = API(); out = H.store("vi", "tokens", [f], api=a)
assert a.calls[0]["path_in_repo"] == "videos/vi/tokens/" + os.path.basename(f) and a.calls[0]["repo_type"] == "dataset" and out[os.path.basename(f)]["sha256"]
assert H.store("vi", "tokens", [f], api=API(fail=2))                 # two failures, third try works
for bad in (API(private=False), API(fail=9)):
    try: H.store("vi", "tokens", [f], api=bad); raise SystemExit("must refuse / fail")
    except RuntimeError: pass
wf = open(os.path.join(R, ".github/workflows/render-long.yml"), encoding="utf-8").read()
assert "scripts/hf_store.py" in wf and "stored=0" in wf and "force_drive_defer" in wf and "DRIVE_FORCE_DEFER" in wf
# owner 2026-12-11: only a Drive DEFER (step success, no links) without HF secrets may end as store_pending; a Drive error or a configured HF that fails stays red
assert 'elif [ "$DEFERRED" = true ] && [ "$HF_SET" != true ]; then' in wf and "steps.drive.outcome == 'success'" in wf and "title=store_pending" in wf
du = open(os.path.join(R, "scripts/drive_upload.py"), encoding="utf-8").read()
assert "time.sleep(60 * 2 ** i)" in du and 'DRIVE_FORCE_DEFER' in du
print("ok: HF second home, Drive backoff, stored=0 fails unless Drive deferred without HF (store_pending)")
