#!/usr/bin/env python3
"""ci_sweeper.py: infrastructure detection, cron arithmetic and the never-re-run rule. Fail closed."""
import datetime as dt, glob, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from ci_sweeper import RERUN_OK, hung, is_infra, last_due, max_timeout, stale_main, verdict

j = lambda steps, notes=(): {"failed_steps": list(steps), "annotations": list(notes)}
assert is_infra([j(["Run actions/checkout@v4"])])
assert is_infra([j(["Build"], ["The hosted runner lost communication with the server."])])
assert not is_infra([j(["Build"], ["Process completed with exit code 1."])])
assert not is_infra([j(["Run actions/setup-python@v5"]), j(["Tests"])])   # one real failure blocks the re-run
assert not is_infra([])
at = lambda *a: dt.datetime(*a, tzinfo=dt.timezone.utc)
assert last_due("*/15 * * * *", at(2026, 12, 6, 10, 7)) == at(2026, 12, 6, 10, 0)
assert last_due("10 */3 * * *", at(2026, 12, 6, 2, 0)) == at(2026, 12, 6, 0, 10)
assert last_due("0 5 * * 1", at(2026, 12, 6, 12, 0)) == at(2026, 11, 30, 5, 0)   # 2026-12-06 is a Sunday
assert last_due("40 0 * * 1-5", at(2026, 12, 6, 12, 0)) == at(2026, 12, 4, 0, 40)
bad = ("publish", "video", "grabcast", "render", "news", "draft", "voice", "post", "deploy", "pipeline", "facebook", "listen")
assert not [n for n in RERUN_OK if any(b in n for b in bad)], "publishing/render workflows must never be re-run"
have = {os.path.basename(p)[:-4] for p in glob.glob(".github/workflows/*.yml")}
assert RERUN_OK <= have, RERUN_OK - have
# superseded runs are not red; stale main needs an unresolved run older than 30 minutes
now = at(2026, 12, 6, 12, 0)
run = lambda status, concl, mins: {"status": status, "conclusion": concl, "created_at": (now - dt.timedelta(minutes=mins)).strftime("%Y-%m-%dT%H:%M:%SZ")}
assert verdict([run("completed", "cancelled", 1), run("completed", "skipped", 2)]) is None
assert verdict([run("completed", "cancelled", 1), run("completed", "failure", 9), run("completed", "success", 30)])["conclusion"] == "failure"
assert stale_main([run("completed", "success", 5), run("completed", "success", 50)], now) is None            # green
assert stale_main([run("in_progress", None, 10), run("completed", "success", 90)], now) is None              # pending, still young
assert stale_main([run("in_progress", None, 5), run("completed", "cancelled", 40), run("completed", "success", 90)], now) is None   # cancelled = superseded
assert stale_main([run("in_progress", None, 5), run("completed", "failure", 45), run("completed", "success", 90)], now) == 45        # red since 45 min
assert stale_main([run("queued", None, 40), run("completed", "success", 90)], now) == 40
assert stale_main([run("completed", "cancelled", 100)], now) is None
assert "ci-fast" in RERUN_OK
# hung runs: report only; a job past the workflow's largest timeout + 10 min, or 30+ min queued
ts = lambda mins: (now - dt.timedelta(minutes=mins)).strftime("%Y-%m-%dT%H:%M:%SZ")
live = {"status": "in_progress", "created_at": ts(60)}
assert hung(live, [{"name": "a", "status": "in_progress", "started_at": ts(24)}], 15, now) is None          # 24 < 15 + 10
assert "running for 26" in hung(live, [{"name": "a", "status": "in_progress", "started_at": ts(26)}], 15, now)
assert hung(live, [{"name": "a", "status": "completed", "started_at": ts(90)}], 15, now) is None
assert "queued for 31" in hung({"status": "queued", "created_at": ts(31)}, [], 15, now)
assert hung({"status": "queued", "created_at": ts(29)}, [], 15, now) is None
assert "queued for 35" in hung(live, [{"name": "b", "status": "queued", "created_at": ts(35)}], 15, now)
assert max_timeout(".github/workflows/site-deploy.yml") >= max_timeout(".github/workflows/ui-overlap.yml") > 0   # follows workflow_call
assert max_timeout(".github/workflows/does-not-exist.yml") == 0
src = open(os.path.join(os.path.dirname(__file__), "..", "scripts", "ci_sweeper.py"), encoding="utf-8").read()
assert '"cancel"' not in src and "run cancel" not in src, "the sweeper reports hung runs, it never cancels"
print("check_ci_sweeper: ok")
