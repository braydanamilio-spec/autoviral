# Capacity for 9 channels x (1 long + 1-2 Shorts) a day (measured 2026-12-06)

## CI cost (free: public repo, standard runners, no minute cap; limit = 20 concurrent jobs)
| item | runner-min | wall | source |
|---|---|---|---|
| long, silent draft | ~20 | ~20 min | render-long run 47594302351 (render 16.7 + QC 2.6) |
| long, voiced (de, 4 TTS shards) | ~82 | ~42 min | run 47596018357 (TTS 12-17 per shard, render 20, POST QC 4) |
| one long end to end | ~102 | ~62 min | draft + voiced |
| Short (voiced, free voice, POST QC) | 4-5 | ~5 min | render.yml runs 47048947364 / 47294760671 |

9 longs + 18 Shorts a day = about 920 + 90 = 1,010 runner-min (~30k a month), all free. Peak concurrency at `in_flight` 6 is about 6 x 3 jobs, under the 20 cap. Time is not the limit: 6 videos in flight can finish over 100 long-equivalents a day. The ramp in `config/video_pipeline.json` is the real throttle.

## Real bottlenecks, in order
1. **YouTube.** Our own API project: 10,000 units a day, upload 1,600: at most 6 uploads a day (CLAUDE.md's 5 is the owner's older rule; the coordinator is asking the owner to update it, not edited here). Through **GrabCast** (the route in use) the cap is 100 `videos.insert` a day for the whole project: 27 a day is fine. Thumbnails and captions cost extra units: keep captions <= 10 a day.
2. **GrabCast.** 100 posts per 24 h per data owner (our plan: 54-60 a day for YouTube + Facebook, inside it) and at most **300 waiting posts per owner**: schedule only ~4.5 days ahead (`grabcast.schedule_ahead_hours` 108, `max_pending` 300, enforced in `gc_release.over_cap`), never a whole month. Posts later than 15 min are "missed": keep >= 30 min of lead. Facebook: 30 Reels per page per 24 h, far above 1-2 Shorts + 1 long.
3. **Drive `429 d1-budget`.** A daily guard inside the Lexkite Drive API (GrabCast cannot raise it), threshold not visible from here. Each stored file costs 2 Lexkite calls (`upload_session` + `complete`; the bytes go straight to Google). Done on our side: **mp4 only** by default (`DRIVE_EXTRAS=1` adds srt + thumbnail): 2 calls a video instead of 6, 27 videos = ~54 calls a day; a passed render is kept and stored again later (`store_pending`, no re-render, every 3 h); uploads are retried with back-off. A free private alternative inside the repo does not exist (GitHub Releases of a public repo are public); Cloudflare R2 (10 GB free) would need an account from the owner, and ~27 videos a day needs a delete-after-publish rule there and on Drive (15 GB).
4. **QC pass rate.** Only a render with POST QC >= 92 is kept; draft visuals are the weak part (de, hi: many empty cards). More capacity does not help until those pass.

## Plan (config `ramp`, moves up only while the last 7 days are stable)
| from | longs/day | Shorts/day | in flight |
|---|---|---|---|
| 2026-12-06 | 3 | 3 | 3 |
| 2026-12-13 | 6 | 9 | 4 |
| 2026-12-20 | 9 | 18 | 6 |

Stable = at least `ramp_min_samples` (4) finished voiced renders in 7 days and >= `ramp_min_pass_pct` (75) % of them passed; fewer than 4 finished renders keeps step 0, a bad rate goes one step down. Publishing stays OFF (`grabcast.enabled`, `owner_ok`).

Admin numbers (passed QC, stored, scheduled, per kind): `pipeline/data/review/pipeline-status.json`, written by the tick.
