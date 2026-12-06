# Video pipeline (no terminal, no publishing)

## Gaps found (2026-12-06)
1. `render-long` is dispatch-only; the only automatic voicing (`voice-approved`) needs an /admin approval read with `REVIEW_FIREBASE_SA`, which is not set: nothing was ever voiced automatically.
2. State was spread over run pages, `videos.json` stages and artifacts; no per-language step, score or failure reason.
3. `voice-approved` waits inside one job for every render (timeouts, one failure stops the rest) and finds runs as "the latest one" (can pick another job's run).
4. No difference between an infrastructure failure and a QC failure; no retry limit; no stuck alert.
5. GrabCast planning exists (`publish-grabcast-plan`) and stays a dry run while its switch is off.

## Design
`video-pipeline` (every 30 min) runs one tick of `scripts/video_pipeline.py`; settings in `config/video_pipeline.json`.

| state (`item.pipe.state` in `pipeline/data/review/videos.json`) | next |
|---|---|
| none | PRE >= 92 -> silent draft -> `draft_running` |
| `draft_running` | non-audio criteria >= 92 %, no non-audio critical -> `draft_ok`, else `qc_failed` |
| `draft_ok` | (script/renderer unchanged, else draft again) free-voice render, `qc=enforce` -> `voice_running` |
| `voice_running` | POST >= 92, no critical -> `done` (Drive; stage `final_review`), else `qc_failed` |
| `qc_failed` | nothing until the script or the renderer changes |
| `infra_retry` | no QC report: same step again, 3 tries, then `blocked` |
| `blocked` | red run + reason; retried only after a change |

Rules: never waits for a render; adopts an already queued run with the same title (no duplicates); a `done` video is never rendered again; `hold` / admin rejection wins; at most 2 renders in flight and 6 voiced per day; any missing report or unreadable config means nothing moves. Table per language: run summary and the "Video pipeline" annotation of each tick.

Publishing is outside this pipeline: `publish-grabcast-plan` reads `final_review` items and keeps its own gates and switches (off). Voices: vi en pt-BR de fr were chosen by the owner by ear (`heard`). es id (Supertonic 3, OpenRAIL-M) and hi ja (Kokoro, Apache-2.0) are `approved_by_gate`: owner delegation of 2026-12-06, automatic gates only, **no person has listened**; descriptions must not say a person reviewed them. Not changed: `config/auto_publish.json` `heard_languages` (owner only).
Off switch: `enabled: false`, or `stop: true` in `config/auto_publish.json`.

Triggers: a completed `auto-draft` or `render-long` run (any result) ticks the pipeline; cron 13,43 is the fallback; manual dispatch defaults to dry run. Stop it with `enabled: false` in config/video_pipeline.json. A push touching the pipeline runs tests and the plan only (dry run).

Drive 429 (Lexkite d1-budget, daily quota): a render that passed POST QC becomes `store_pending`; every tick after `store_wait_hours` (3) downloads that run's `long-<slug>-<lang>` artifact and uploads it again (no re-render). Red alert only after `store_alert_hours` (26) or when the artifact expired.

Shorts (`config.shorts`): `render/<slug>.<lang>.v3.json` run through `render.yml` (title `render-video <slug> <lang>.v3 final`, free voice, `approved_visual=true` is set by the pipeline because Shorts have no silent draft: the POST QC `--short` >= 92 gate is the only approval). They use the same states, store retry and ramp (`shorts_per_day`); longs are started before Shorts. Drive folder: `AutoViral/<lang>/<slug>-short`. Capacity and limits: docs/CAPACITY.md.
