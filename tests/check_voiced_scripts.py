#!/usr/bin/env python3
"""A video in final_review/approved must still match the script it was voiced from (voiced_sha == sha of the file).
Otherwise release_gate/schedule_plan/auto_gate reject it and nothing re-renders it. Restore the file, or re-voice first."""
import json, os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(R, "scripts"))
import auto_draft as AD
import release_gate as RG

bad = []
for it in json.load(open(os.path.join(R, "pipeline/data/review/videos.json"), encoding="utf-8"))["items"]:
    if it.get("stage") in ("final_review", "approved") and it.get("voiced_sha"):
        p = RG.script_path(it)
        if not os.path.exists(p) or AD.sha(p) != it["voiced_sha"]:
            bad.append("%s: voiced %s, file %s" % (it["id"], it["voiced_sha"], AD.sha(p) if os.path.exists(p) else "missing"))
if bad:
    print("FAIL: script changed after voicing (restore it from git history, or re-voice first):\n  " + "\n  ".join(bad)); sys.exit(1)
print("ok: every final_review/approved video matches its voiced script")
