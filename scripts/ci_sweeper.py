#!/usr/bin/env python3
"""CI sweeper (.github/workflows/ci-sweeper.yml, docs/RUNBOOK.md). Uses only `gh` (preinstalled on Actions runners).
- A red run that looks like runner/network trouble is re-run with --failed exactly once, only for the read-only
  workflows in RERUN_OK. Publishing, video, GrabCast, render and deploy workflows are never re-run.
- Everything else: one issue per red workflow, closed when the workflow is green again.
- A run replaced or cancelled by a newer push is superseded, never red: only success and failure count (see verdict()).
- One issue when main has had no full (ci) green run for 30+ minutes while a run is waiting, running or red (stale_main()).
- One issue per hung workflow (hung()): a job running past the largest timeout-minutes of its workflow + 10 min, or a run queued for
  30+ min. Report only: nothing is cancelled or re-run (publish / render / deploy runs are never touched). Closed when no longer hung.
- One pinned status issue: red workflows and overdue / disabled schedules.
The repo is public: issues hold only workflow, job and step names and run links, never log or annotation text."""
import datetime as dt, glob, json, os, re, subprocess, sys

REPO = os.environ.get("GITHUB_REPOSITORY", "")
# Allow-list: checks that publish nothing, spend nothing and may safely run twice. Never add anything that posts or renders.
RERUN_OK = {"ci", "ci-fast", "workflow-lint", "site-checks", "check-links", "seo-gate", "article-qa", "lang-mix", "ui-overlap", "ui-webkit",
            "site-qa", "lighthouse", "apps-ui-sweep", "apps-smoke", "live-check", "brand-check", "backup-mirror", "impeccable"}
INFRA = re.compile(r"lost communication|runner has received a shutdown signal|hosted runner|not acquired by Runner|No space left on device|"
                   r"ECONNRESET|ETIMEDOUT|EAI_AGAIN|Could not resolve host|Connection reset by peer|Failed to download action|"
                   r"Unable to download artifact|(HTTP|status code|error:?) *(502|503|504)\b|Service Unavailable|Bad Gateway", re.I)
SETUP_STEP = re.compile(r"^(Set up job|Initialize containers|(Run )?actions/(checkout|setup-\w+|cache|download-artifact)|Run \./\.github/actions/apt|Post )", re.I)
LABEL, STATUS_TITLE = "ci-sweeper", "CI status (auto)"
FAIL_LABEL = "ci-failure"   # fixed label of every red-workflow issue: the public list to pick fixes from
RED = {"failure", "timed_out", "startup_failure"}


def is_infra(jobs):
    """jobs: [{failed_steps: [names], annotations: [messages]}] of the failed jobs. Every failed job must look like infrastructure."""
    return bool(jobs) and all(
        any(INFRA.search(m or "") for m in j["annotations"]) or (j["failed_steps"] and all(SETUP_STEP.search(s) for s in j["failed_steps"]))
        for j in jobs)


def field(spec, lo, hi):
    out = set()
    for part in spec.split(","):
        rng, _, step = part.partition("/")
        if rng == "*":
            a, b = lo, hi
        elif "-" in rng:
            a, b = map(int, rng.split("-"))
        else:
            a = int(rng)
            b = hi if step else a
        out.update(range(a, b + 1, int(step or 1)))
    return out


def last_due(cron, before, days=8):
    """Latest minute <= before (UTC) matching a 5-field numeric cron, or None within `days`."""
    mi, ho, dom, mon, dow = cron.split()
    mis, hos, doms, mons = field(mi, 0, 59), field(ho, 0, 23), field(dom, 1, 31), field(mon, 1, 12)
    dows = {d % 7 for d in field(dow, 0, 7)}
    t = before.replace(second=0, microsecond=0)
    for _ in range(days * 1440):
        d_ok, w_ok = t.day in doms, (t.weekday() + 1) % 7 in dows
        day = (d_ok or w_ok) if dom != "*" and dow != "*" else (d_ok and w_ok)
        if day and t.month in mons and t.hour in hos and t.minute in mis:
            return t
        t -= dt.timedelta(minutes=1)
    return None


def verdict(runs):
    """Newest run that really finished green or red. Cancelled / skipped / replaced runs are ignored (superseded by a newer push)."""
    return next((r for r in runs if r["conclusion"] in RED or r["conclusion"] == "success"), None)


def stale_main(runs, now, minutes=30):
    """runs: ci push runs on main, newest first, any status. Returns the age in minutes of the oldest run still unresolved since the last
    green one (queued, running or red), when that is over `minutes`; None when main is green or only recently pending. Cancelled = superseded."""
    live = [r for r in runs if r["status"] != "completed" or r["conclusion"] in RED or r["conclusion"] == "success"]
    pending = []
    for r in live:
        if r["status"] == "completed" and r["conclusion"] == "success":
            break
        pending.append(r)
    if not pending:
        return None
    age = (now - min(when(r["created_at"]) for r in pending)).total_seconds() / 60
    return int(age) if age > minutes else None


DEFAULT_TIMEOUT, HUNG_GRACE, QUEUED_MAX = 360, 10, 30   # minutes; 360 = GitHub's job limit when a workflow sets none


def max_timeout(path, seen=None):
    """Largest timeout-minutes of a workflow file, including the local reusable workflows it calls (their jobs run inside this run).
    No timeout anywhere = GitHub's 360. An upper bound for every job of the run."""
    seen = seen if seen is not None else set()
    if path in seen or not os.path.exists(path):
        return 0
    seen.add(path)
    txt = open(path, encoding="utf-8").read()
    vals = [int(x) for x in re.findall(r"^\s+timeout-minutes:\s*(\d+)", txt, re.M)]
    vals += [max_timeout(c, seen) for c in re.findall(r"uses:\s*\./(\.github/workflows/[\w.-]+\.ya?ml)", txt)]
    return max(vals) if any(vals) else DEFAULT_TIMEOUT


def hung(run, jobs, limit, now):
    """run: a queued / in_progress run; jobs: its jobs. Returns a reason string when it looks stuck, else None.
    A job cannot legally run longer than its own timeout, and `limit` is the largest one in the workflow, so limit + grace is safe."""
    if run["status"] in ("queued", "waiting", "pending", "requested"):
        age = (now - when(run["created_at"])).total_seconds() / 60
        return "queued for %d min" % age if age >= QUEUED_MAX else None
    for j in jobs:
        if j.get("status") == "in_progress" and j.get("started_at"):
            age = (now - when(j["started_at"])).total_seconds() / 60
            if age > limit + HUNG_GRACE:
                return "job `%s` running for %d min (largest timeout in the workflow: %d)" % (j["name"], age, limit)
        if j.get("status") == "queued" and j.get("created_at"):
            age = (now - when(j["created_at"])).total_seconds() / 60
            if age >= QUEUED_MAX:
                return "job `%s` queued for %d min" % (j["name"], age)
    return None


def gh(*args, check=True):
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    if check and r.returncode:
        raise RuntimeError("gh %s: %s" % (" ".join(args[:3]), r.stderr.strip()[:200]))
    return r.stdout if r.returncode == 0 else ""


def api(path):
    return json.loads(gh("api", "repos/%s/%s" % (REPO, path)))


def when(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def failed_jobs(run_id):
    out = []
    for j in api("actions/runs/%s/jobs?per_page=100" % run_id)["jobs"]:
        if j.get("conclusion") not in RED:
            continue
        notes = api("check-runs/%s/annotations?per_page=50" % j["id"])
        out.append({"name": j["name"], "failed_steps": [s["name"] for s in j.get("steps", []) if s.get("conclusion") in RED],
                    "annotations": [a.get("message", "") for a in notes if a.get("annotation_level") == "failure"]})
    return out


def main():
    now = dt.datetime.now(dt.timezone.utc)
    flows = {w["path"]: w for w in api("actions/workflows?per_page=100")["workflows"] if w["path"].startswith(".github/")}
    gh("label", "create", LABEL, "-R", REPO, "--color", "B60205", "--force", check=False)
    gh("label", "create", FAIL_LABEL, "-R", REPO, "--color", "D93F0B", check=False)
    issues = {i["title"]: i for i in json.loads(gh("issue", "list", "-R", REPO, "--label", LABEL, "--state", "open", "--limit", "100", "--json", "number,title,body,labels"))}
    red, late = [], []
    for path in sorted(glob.glob(".github/workflows/*.yml")):
        w = flows.get(path)
        name = os.path.basename(path)[:-4]
        if not w or name == "ci-sweeper":
            continue
        crons = re.findall(r"""^\s*-?\s*(?:\{\s*)?cron:\s*['"]([^'"]+)['"]|schedule:\s*\[\{\s*cron:\s*['"]([^'"]+)['"]""", open(path, encoding="utf-8").read(), re.M)
        crons = [a or b for a, b in crons]
        if w["state"] != "active":
            late.append("%s: workflow is %s" % (name, w["state"]))
            continue
        if crons:   # GitHub starts schedules late; allow 3 hours before calling one overdue
            due = max(filter(None, (last_due(c, now - dt.timedelta(hours=3)) for c in crons)), default=None)
            last = api("actions/workflows/%s/runs?event=schedule&per_page=1" % w["id"])["workflow_runs"]
            if due and (not last or when(last[0]["created_at"]) < due):
                late.append("%s: due %s, last scheduled run %s" % (name, due.strftime("%m-%d %H:%M"), last[0]["created_at"] if last else "never"))
        runs = api("actions/workflows/%s/runs?branch=main&status=completed&per_page=10" % w["id"])["workflow_runs"]
        run = verdict(runs)
        title = "CI red: " + name
        if not run:
            continue
        if run["conclusion"] == "success":
            if title in issues:
                gh("issue", "close", str(issues[title]["number"]), "-R", REPO, "--comment", "Green again: " + run["html_url"])
            continue
        jobs = failed_jobs(run["id"])
        fresh = now - when(run["updated_at"]) < dt.timedelta(hours=12)
        if name in RERUN_OK and run["run_attempt"] == 1 and fresh and is_infra(jobs):
            gh("run", "rerun", str(run["id"]), "--failed", "-R", REPO)
            print("rerun once:", name, run["html_url"])
            continue
        red.append("[%s](%s)" % (name, run["html_url"]))
        marker = "<!-- run %s/%s -->" % (run["id"], run["run_attempt"])
        body = "%s\nworkflow: `.github/workflows/%s.yml`\nrun: %s\nresult on main: %s (attempt %s)\n\n%s\n\nClosed automatically when the workflow is green again." % (
            marker, name, run["html_url"], run["conclusion"], run["run_attempt"],
            "\n".join("- job `%s`: %s" % (j["name"], ", ".join("`%s`" % s for s in j["failed_steps"]) or "no step recorded") for j in jobs[:15]))
        if title not in issues:
            gh("issue", "create", "-R", REPO, "--label", LABEL, "--label", FAIL_LABEL, "--title", title, "--body", body)
        elif marker not in (issues[title]["body"] or "") or FAIL_LABEL not in [x["name"] for x in issues[title]["labels"]]:
            gh("issue", "edit", str(issues[title]["number"]), "-R", REPO, "--add-label", FAIL_LABEL)
            gh("issue", "edit", str(issues[title]["number"]), "-R", REPO, "--body", body)
    stuck = {}
    for status in ("in_progress", "queued"):
        for r in api("actions/runs?status=%s&per_page=100" % status)["workflow_runs"]:
            path = r.get("path", "").split("@")[0]
            name = os.path.basename(path)[:-4] if path.endswith((".yml", ".yaml")) else r.get("name", "?")
            if name == "ci-sweeper" or name in stuck:
                continue
            jobs = api("actions/runs/%s/jobs?per_page=100" % r["id"])["jobs"] if status == "in_progress" else []
            why = hung(r, jobs, max_timeout(path), now)
            if why:
                stuck[name] = (r, why)
    for name, (r, why) in sorted(stuck.items()):
        late.append("%s: hung, %s" % (name, why))
        title = "CI hung: " + name
        if title not in issues:
            gh("issue", "create", "-R", REPO, "--label", LABEL, "--label", FAIL_LABEL, "--title", title, "--body",
               "run: %s\n%s.\n\nReport only: the sweeper never cancels or re-runs it. Cancel it by hand if it is really stuck.\n\nClosed automatically when it is no longer hung." % (r["html_url"], why))
    for title, i in issues.items():
        if title.startswith("CI hung: ") and title[len("CI hung: "):] not in stuck:
            gh("issue", "close", str(i["number"]), "-R", REPO, "--comment", "No longer hung.")
    ci = flows.get(".github/workflows/ci.yml")
    if ci:
        pushes = api("actions/workflows/%s/runs?branch=main&event=push&per_page=20" % ci["id"])["workflow_runs"]
        age = stale_main(pushes, now)
        title = "CI: main has no full green run for 30+ minutes"
        if age is not None:
            late.append("ci: main has had no full green run for %d minutes" % age)
            text = "The newest `ci` runs on main have been waiting, running or red for %d minutes (last check %s). Look at the run list: https://github.com/%s/actions/workflows/ci.yml\n\nClosed automatically when a full run is green." % (age, now.strftime("%m-%d %H:%M UTC"), REPO)
            if title not in issues:
                gh("issue", "create", "-R", REPO, "--label", LABEL, "--label", FAIL_LABEL, "--title", title, "--body", text)
        elif title in issues:
            gh("issue", "close", str(issues[title]["number"]), "-R", REPO, "--comment", "A full ci run on main is green again (or nothing is pending).")
    body = "Red on main: %s\n\nOverdue or disabled schedules:\n%s\n" % (", ".join(red) or "none", "\n".join("- " + x for x in late) or "- none")
    if STATUS_TITLE not in issues:
        url = gh("issue", "create", "-R", REPO, "--label", LABEL, "--title", STATUS_TITLE, "--body", body).strip()
        gh("issue", "pin", url, "-R", REPO, check=False)
    elif (issues[STATUS_TITLE]["body"] or "").replace("\r", "").strip() != body.strip():
        gh("issue", "edit", str(issues[STATUS_TITLE]["number"]), "-R", REPO, "--body", body)
    print("::notice title=ci-sweeper::%d red, %d overdue/disabled" % (len(red), len(late)))


if __name__ == "__main__":
    sys.exit(main())
