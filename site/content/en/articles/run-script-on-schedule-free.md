---
id: schedule-scripts
title: Run a Script on a Schedule for Free: A Runbook
seo_title: Run a Script on a Schedule for Free: A Runbook
description: Schedule a script with cron, launchd, Task Scheduler or GitHub Actions, add logs and a heartbeat, and follow a runbook when a job silently stops.
order: 232
category: workflows
tags: cron job|task scheduler|scripting
tagkeys: cron|task-scheduling|scripting
flow: Run by hand>Wrap with log and lock>Pick a scheduler>Test now>Watch the heartbeat
glance: Cost=Free on your own computer|Main risk=Silent failure|Check first=Was the machine awake
anchors: run a script on a schedule|cron job for beginners|schedule a Python script|launchd vs cron
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: Beginner
value: A runnable stdlib job wrapper with a lock, a log and a staleness check, plus a symptom-by-symptom runbook for jobs that did not run.
format: incident-runbook
opening: question
date: 2027-02-26
publish_at: 2027-02-26T14:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; reviewed, scheduled on request
---

How do you run a script every morning without paying for a server? Use the scheduler your system already has: **cron** on Linux, **launchd** on a Mac, **Task Scheduler** on Windows. If your computer is often off, a scheduled GitHub Actions workflow is the free alternative to look at. In every case, call the script by full path, write a log, and keep a record of the last success so you notice when it stops.

We ran the Python wrapper below. The cron, launchd, Task Scheduler and GitHub Actions snippets follow the linked documentation and manual pages, but we did not run them as scheduled jobs, so test each one on your own system.

This page is a runbook. First you set the job up so that failure is visible. Then, when something goes wrong, you work from the symptom to the cause.

## Pick where the job runs

| Option | Good for | Main catch |
| --- | --- | --- |
| cron | Linux machines that stay on | Runs missed while asleep are skipped |
| launchd | macOS | A property list file is more verbose |
| Task Scheduler | Windows | Account and logon settings matter |
| GitHub Actions | Jobs that need no local files | Runs can be late or dropped |

If the job reads files on your laptop, keep it on the laptop. If it only calls public web services, a hosted runner can work. For flows that connect apps without code, read [how AI automation works](@guide:automation) before you write a script at all. The [first automation planner](@res:automation) helps you write down the trigger, the steps and the failure plan.

## Before scheduling: make the job safe to run unattended

A scheduler starts your script with nobody watching. Check these points first:

- It runs from any folder, because it builds paths from its own location.
- It never waits for keyboard input.
- It exits with a non-zero code when it fails.
- It does no harm if it runs twice on the same day.
- It reads secrets from a protected place, not from the command line. See [how to store API keys safely](@guide:api-key-safety).

The wrapper below handles the parts people tend to skip. It takes a lock so two copies cannot overlap. It writes a log with rotation, so the file does not grow forever. It records the last success, and it can tell you when that record is too old. Save it as `job.py` and run `python3 job.py`. It uses only the standard library and needs no network.

```python
import logging
import os
import tempfile
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path


def make_logger(folder):
    log = logging.getLogger(str(folder))
    log.setLevel(logging.INFO)
    handler = RotatingFileHandler(folder / "job.log", maxBytes=200_000, backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(handler)
    return log


def run_job(task, folder, stale_lock_after=3600):
    """Return 0 on success, 1 on failure, 2 if another copy is running."""
    folder = Path(folder)
    log = make_logger(folder)
    lock = folder / "job.lock"
    if lock.exists() and time.time() - lock.stat().st_mtime > stale_lock_after:
        log.warning("removing old lock")
        lock.unlink(missing_ok=True)
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        log.warning("skipped: another run holds the lock")
        return 2
    try:
        log.info("start")
        log.info("done: %s", task())
        (folder / "last_success").write_text(str(time.time()))
        return 0
    except Exception:
        log.exception("failed")
        return 1
    finally:
        lock.unlink(missing_ok=True)
        for handler in list(log.handlers):
            handler.close()
            log.removeHandler(handler)


def is_stale(folder, max_age_hours, now=None):
    mark = Path(folder) / "last_success"
    try:
        last = float(mark.read_text())
    except (OSError, ValueError):
        return True
    now = time.time() if now is None else now
    return now - last > max_age_hours * 3600


def broken_task():
    raise RuntimeError("source file is missing")


with tempfile.TemporaryDirectory() as demo:
    print("before first run, stale:", is_stale(demo, 26))
    print("good run exit:", run_job(lambda: "3 files checked", demo))
    print("after success, stale:", is_stale(demo, 26))
    print("two days later, stale:", is_stale(demo, 26, now=time.time() + 48 * 3600))
    print("bad run exit:", run_job(broken_task, demo))
    (Path(demo) / "job.lock").write_text("")
    code = run_job(lambda: "never called", demo)
    print("overlap exit:", code)
    assert code == 2
    assert "source file is missing" in (Path(demo) / "job.log").read_text(encoding="utf-8")
```

It prints:

```text
before first run, stale: True
good run exit: 0
after success, stale: False
two days later, stale: True
bad run exit: 1
overlap exit: 2
```

For real use, replace the demo block with your own task. Use a fixed folder such as `Path(__file__).resolve().parent`, and end with `raise SystemExit(run_job(my_task, folder))`. A daily job can be checked with a limit of 26 hours, which leaves a little slack. The [RotatingFileHandler documentation](https://docs.python.org/3/library/logging.handlers.html) explains the two size settings.

## Set up cron on Linux

Open your table with `crontab -e`. Each line has five time fields and then the command: minute, hour, day of month, month, day of week. This line runs at 06:17 every day:

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

The [crontab manual](https://man7.org/linux/man-pages/man5/crontab.5.html) lists traps worth knowing. An unescaped `%` in the command becomes a newline, so write `\%`. The last line must end with a newline. If you restrict both day of month and day of week, the job runs when either one matches. Cron also sets `SHELL` to `/bin/sh`, not to the shell you type in. Do not rely on your terminal's `PATH`: use full paths, found with `which python3`.

## Set up launchd on a Mac

Apple's [archived guide to timed jobs](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) prefers launchd and calls cron deprecated. Save this as `~/Library/LaunchAgents/local.daily-job.plist`, with your own paths:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0">
<dict>
  <key>Label</key><string>local.daily-job</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/you/jobs/job.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key><integer>6</integer>
    <key>Minute</key><integer>17</integer>
  </dict>
  <key>StandardErrorPath</key><string>/Users/you/jobs/launchd.err</string>
</dict>
</plist>
```

Load it with `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist`. Start it at once with `launchctl kickstart gui/$(id -u)/local.daily-job`. Inspect it with `launchctl print` and the same target. `launchctl bootout` with that target removes it.

macOS may stop a background job from reading your Desktop, Documents or Downloads folders, so keep the script and its files somewhere else, such as `~/jobs`.

According to the `launchd.plist` manual on macOS, a calendar job missed during sleep starts when the Mac wakes. A `StartInterval` job misses that firing. Neither one runs while the Mac is switched off.

## Set up Task Scheduler on Windows

From a command prompt, this creates a daily task:

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

Replace the Python path with the one that `where python` shows. Keep paths free of spaces for your first attempt, which avoids nested quoting. Microsoft Learn's `schtasks create` reference notes that `schtasks` does not verify file locations or passwords, so a task can be created and still never work. In the `/v` output, check **Logon Mode**: `Interactive only` (which `/it` sets) means the task runs only while that user is logged on. On a laptop, also open the Task Scheduler app and check the task's **Conditions** tab (the AC power setting) and **Settings** tab (running a task after a missed start), or a run on battery or during sleep may simply not happen.

## Use GitHub Actions when your computer is off

Put a workflow file in `.github/workflows/`:

```yaml
name: daily-job
on:
  schedule:
    - cron: "17 6 * * *"
  workflow_dispatch:
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: python3 job.py
```

The [schedule event documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) says times are UTC unless you set a time zone, and the shortest interval is five minutes. Scheduled runs use the default branch only. They can be delayed under load, especially at the start of an hour, and some may be dropped. In a public repository, the schedule is disabled after 60 days without activity.

On cost, [GitHub's billing page](https://docs.github.com/en/billing/concepts/product-billing/github-actions) says standard hosted runners are free for public repositories. Private repositories on the free plan get a limited monthly allowance. Check the page before relying on it. Do not expect files written by one run to be there in the next, so save results somewhere durable. New to repositories? Start with [Git basics](@guide:git-for-ai-coding).

## Runbook: the job did not run

Work in this order and stop at the first answer.

1. **Run it by hand** with the exact command the scheduler uses. If it fails here, it is a script problem.
2. **Look at the logs.** No new line at all means the script never started. A "skipped" line means the lock was held. A "failed" line comes with the error. A "start" with neither "done" nor "failed" means it is still running, hung or was killed.
3. **Check the machine.** Was it on and awake at that time?
4. **Check the schedule.** Confirm the time zone and the five fields.
5. **Check the environment.** Compare full paths, working folder, user account and permissions.
6. **Trigger it now** with the scheduler's own run command, then read the log again.

## Runbook: it ran but did the wrong thing

| Symptom | Likely cause | First action |
| --- | --- | --- |
| "command not found" | Short `PATH` in the scheduler | Use full paths |
| "file not found" | Different working folder | Build paths from `__file__` |
| Always "skipped" | Lock left by a killed run | Confirm nothing runs, delete the lock |
| Works by hand only | Missing variables or permissions | Log the user and variables names, never values |
| Web calls fail in bursts | Rate limit | Add [retry with backoff](@guide:rate-limit-429) |
| Duplicate output | Two schedulers hold the same job | Remove one |

After each fix, trigger one run and read the log. Write one line about what broke and what you changed.

## Go deeper

The heartbeat file only helps if something reads it. A second, simpler scheduled job can call `is_stale` and notify you. If both live on one computer, both stop when it does. For anything important, put the check on a different machine or service.

The lock here is deliberately simple. It treats a lock older than an hour as abandoned, so raise that limit if your job can run longer. Two processes could also race to remove an old lock. If overlap would damage data, use a database transaction or an operating system lock instead.

Daylight saving changes can make a local time happen twice or not at all. Scheduling away from the changeover hours, or using UTC, avoids the question.

## Key takeaways

- Run the script by hand with the scheduler's exact command first.
- Log the start, the result and the last success.
- Assume the machine can be asleep, and decide whether a missed run matters.
- Review any script an AI wrote before leaving it unattended, using this [code review routine](@guide:review-ai-code).

## Frequently asked questions

### Does a cron job run if my computer is asleep?

Plain cron skips it and waits for the next scheduled time, according to Apple's guide. On macOS, a launchd calendar job runs after wake. Neither runs while the machine is off.

### Is cron or launchd better on a Mac?

Apple recommends launchd. Cron still suits a quick personal experiment, but launchd handles sleep better for calendar jobs.

### Can I schedule a Python script for free without a server?

Yes. Use your own computer's scheduler, or a scheduled GitHub Actions workflow within the limits described above.

### How do I know a scheduled job has silently stopped?

Record the time of each success and check its age from somewhere else. An empty inbox of errors does not prove the job ran.
