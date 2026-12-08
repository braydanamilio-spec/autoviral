# CI flow: who pushes how (2026-12-06)

| Layer | What | When | Replaced by a newer push? |
|---|---|---|---|
| Local `pre-push` hook | `tests/prepush.sh` = entries of `tests/fast_map.json` matching your changed files, in parallel, < 60 s | every `git push` | n/a |
| `ci-fast` | every entry of `tests/fast_map.json`, one runner each (workflow lint with cron collisions, json, secrets, shell, js, python, tokens, licenses, QC self-tests, video pipeline, voiced scripts, admin i18n, apps calc, ci-flow self-test) | every push to main and every PR | **Never**: concurrency group is the commit sha, so each commit gets its own verdict |
| `ci` | heavy gates: render shards, pipeline, site build + SEO audit + links + budget + ads policy, content lint, lighthouse | every push, on the newest commit | Yes, by design: a waiting run is replaced by the newest commit, a running one always finishes |
| `site-deploy` -> `cf-pages` -> audits | publish and live checks | after green gates | no cancels (serialised) |
| `ci-sweeper` | every 15 min: one re-run for infrastructure failures, one issue per red workflow, **an issue when main has no full `ci` green for 30+ minutes** | schedule | ignores cancelled / superseded runs |

## Rules
1. Once per checkout: `bash scripts/install-hooks.sh` (sets `core.hooksPath=.githooks`). Push only when `tests/prepush.sh` is green; `git push --no-verify` skips it but CI runs the same checks.
2. No waiting for earlier runs and no "one push per N minutes": that old convention is gone. Batch related commits to save CI minutes, not to avoid collisions.
3. A missing tool (pyyaml, pillow, numpy, ...) is a **fail**, never a skip: install it (`pip install -r` the hint in the message).
4. Red `ci-fast` on your commit: fix it before anything else. Red `ci` on the newest commit: the owner of the job fixes it (render/** render session; site, workflows, tests ci-web). Never widen a gate to turn green.
5. Add a new fast check by adding one entry to `tests/fast_map.json` (name, cmd, optional `paths`, `deps`). `tests/check_fast_map.py` verifies the file, the hook and `ci-fast.yml` stay consistent.

## Why two workflows
GitHub keeps one waiting run per concurrency group and replaces older waiting runs, so with many sessions pushing, a single heavy `ci` left most commits without any verdict. The light checks are cheap and per commit; the heavy ones only matter on the newest tree.
`ci-ok` (heavy) and `ci-fast-ok` are the aggregate statuses. On main `ci-ok` is red unless every gate really ran and succeeded (a skipped gate is not green there), so a green status cannot hide work that did not run.
Not enabled (owner decision): branch protection, merge queue. If the owner turns on branch protection later, require `ci-fast-ok` and `ci-ok`.

## Red CI: anti-loop rule (2026-12-08)
Repeated reds came from debugging on main: ui-overlap, lang-mix and lighthouse had no local or single-page repro, so every guess was a push.
- **Attempt 0 never pushes.** Read the log and the failure bundle first, then reproduce locally: `bash tests/prepush.sh`, build with
  `SITE_OUT=$TMPDIR/site /usr/bin/python3 site/build.py` (never into the tracked `site/public`; `/usr/bin/python3` has Pillow).
- **Failure bundles** (artifacts of the red job, 14 days; thresholds unchanged):
  - ui-overlap: `ui-overlap-<shard>/failure.json` = page URL, width, selector, page box `[x, y, w, h]`, marked screenshot, trace, repro command.
  - lang-mix: `lang-mix-failure/failure.json` = page, rule (vi / en / same-as-en / leak), text, selector, page box, marked screenshot, repro command.
  - lighthouse: `lh-failure-<form>-<shard>/failure.json` = failed assertion, expected vs actual, culprit selectors + boxes, weakest audits of a failed category, final screenshot, repro command.
- **Re-run one page (~2-3 min) instead of pushing:** workflow_dispatch inputs
  - ui-overlap `page=/fr/apps/qr-code/` (or `lang=fr`; dispatch records a Playwright trace)
  - lang-mix `page=/fr/apps/qr-code/` (comma list) or `lang=fr` (local: `PAGES=... TRACE=1 node site/qa/lang_mix.mjs <base>`)
  - lighthouse `url=/vi/guides/ai-agent-la-gi/`, `form=mobile|desktop|both`
- **At most 2 fix pushes per failure signature** (signature = job + failing assertion/key). Each commit message states the root-cause hypothesis
  it tests. No diagnostic-only pushes to main (debug prints, probes): use dispatch inputs, artifacts or a local run.
- **3rd time the same signature is red: stop** and hand over to Opus. If Opus fails once, or the failure spans workflows, ask Fable for the root
  cause, then Opus implements it.
- **Handover packet:** run id + URL; the failing assertion (10-20 log lines); last good and first bad commit; the diff of both attempts; the repro
  command; flaky or deterministic (did a re-run or the single-page dispatch reproduce it?).
- **Infrastructure / queue failures** (startup failure, runner lost, apt or registry outage, cancelled by concurrency) are not code: leave them
  to ci-sweeper, never push for them.
