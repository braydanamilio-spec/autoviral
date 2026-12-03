# Night plan (unattended CI, free tier only)

Rules: no social publishing, no secrets in logs, no paid calls, no run left red or hung. Lint: `python3 tests/check_workflows.py` (CI: `workflow-lint.yml`).

## Done (2026-12-03)
- Timeouts, matrix `max-parallel` <= 6 and non-cancelling concurrency groups on the render/voice/QC/check workflows.
- Crons offset: security daily 05:33 UTC, metrics daily 04:27 UTC (both were 05:23).

## Open on CI hygiene
- `cancel-in-progress: true` can cancel runs on main: `ci`, `pipeline`, `seo-gate`, `apps-smoke`, `apps-ui-sweep`.
  Fix: `cancel-in-progress: ${{ github.ref != 'refs/heads/main' }}`.
- Missing `timeout-minutes`: `ci` ci-ok, `lighthouse`/`site-qa`/`ui-overlap` alert jobs. Matrices without `max-parallel: 6`: `ci` lint, `ui-overlap` audit.
- Once fixed, drop the `SOFT` list in `tests/check_workflows.py`.
- GitHub keeps 1 running + 1 pending run per concurrency group; a third replaces the pending one. The shared `news-data` group (news-*, metrics, growth) can therefore drop a queued run.
- `growth.yml` comment still says metrics runs at 05:23 (now 04:27).

## W2
- **Single writer lock for `pipeline/data/review/videos.json`**: concurrency group `review-data` (`cancel-in-progress: false`) on every job that writes it (`auto-draft` record step, `video-post`, any admin-approve writer). Put it on a small commit-only job, not on the 120 min wait job. Keep the fetch + reapply retry loop, because a pending run in the group can still be replaced.
- **Visual kit for caching / rag / tokens** long scripts (`render/long/*.vi.json`): silent drafts only (`draft=true`, 0 TTS characters).
- **qc_pre**: skip code / terminal panels in prose checks (see `PANEL_KEYS`, `UI_KINDS` in `scripts/qc_pre.py`). Do not loosen any threshold (stays >= 92, no critical fail); add a test in `tests/check_qc.py`.
- **Backup workflows**: git mirror on push, nightly media/Firestore export, weekly restore drill. Free storage only; no secrets or private data in public artifacts.

## W3
- Vietnamese guide images.
- Listen: free fallback voice when the primary engine fails (never ElevenLabs).
- `site-qa` with `FULL=1`.
