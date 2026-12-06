# RUNBOOK — the automated production pipeline (tool-agnostic)

Any agent (Claude Code, Antigravity/Gemini, Codex, Cursor) or human can continue the work from this file alone.
Read order: `AGENTS.md` → this file → `docs/HANDOFF.md` §11 (latest state) → the doc of the area you touch.

## 1. What the system produces
| Output | Where | Cadence |
|---|---|---|
| Long video 16:9 (~4–8 min) per channel | YouTube (5 channels) + Facebook Pages (5) | 1/day/channel |
| Short 9:16 | YouTube Shorts + Facebook Reels | 1/day/channel |
| Blog article (15 languages) | https://aistepguide.com | daily, gated by `publish_date` |
| Free tools | https://aistepguide.com/apps/ | on demand |
| Admin (owner only) | https://aistepguide.com/admin/ | always |
Channels: pt-BR, en, de, fr, vi. Everything free tier (ElevenLabs only for hero videos, owner told first).

## 2. Pipeline stages (in order) and the gate after each
```
topic → script JSON → [QC PRE ≥ 92] → voice (TTS) + word timestamps → render (PIL + HyperFrames visuals, sound)
      → [QC POST ≥ 92, no critical] → store (Google Drive via Lexkite) → owner review in /admin → schedule → publish
```
| # | Stage | How (command / workflow) | Code / data | Gate / state |
|---|---|---|---|---|
| 1 | Topic + research | news-crawl/news-draft workflows (every 30 min / on demand) or `docs/BENCHMARK-TOPICS.md` | `pipeline/`, `pipeline/data/` | CONTENT-STANDARD value test |
| 2 | Script | edit `render/long/<slug>.<lang>.json` (scenes, say, src, beats) | owner of file: `longform` | `zsh scripts/av.sh qc <slug> <lang>` → PRE ≥ 92 |
| 3 | Silent draft (optional) | `render-long.yml` with `draft=true` (no TTS) | | owner approves visuals (`draft_silent → visual_approved`) |
| 4 | Voice | inside `render-long.yml` job `tts` (`render/tts.py`, provider per language) | voices FINAL in HANDOFF §11 | silence = hard fail |
| 5 | Render | `zsh scripts/av.sh render <slug> <lang> true true` (hf, sound) | `render/render_long.py`, `render/beats.py`, `render/hf_scenes/`, `render/sound/` | |
| 6 | QC POST | job `qc-post` (loudness, ASR CER, subtitle sync, layout, visual, pacing, OCR spelling, audio mix) | `scripts/qc_post.py`, `docs/QC-GATES.md` | ≥ 92 and no critical, else `qc_failed` + fix list |
| 7 | Store | job `store-drive` → `Lexkite Library/AutoViral/<lang>/<slug>/` | `scripts/drive_upload.py` | only if POST passed |
| 8 | Fetch for review | `zsh scripts/av.sh fetch <runId>` → `voice-samples/review/<runId>/` (mp4, srt, qc.txt) | | |
| 9 | Owner review | /admin → Video queue: Approve / Request changes | `dashboard/` | `final_review → approved` |
| 10 | Schedule + publish | YouTube `scripts/yt_upload.py` (≤ 6 uploads/day, one GCP project only), Facebook `scripts/fb_reel_post.py --send`, GrabCast `publish-grabcast.yml` | `docs/YT-PUBLISH.md`, `docs/GRABCAST.md` | nothing public without owner approval |
| 10b | Companion blog post + link comment | after QC POST ≥ 92: `video-post.yml` → draft (`draft_post`, same review item); on video approval `av.sh post approve/publish`; after both live `av.sh describe` / `av.sh comment` (dry-run unless `--send`) | `scripts/video_to_post.py`, `scripts/social_link.py`, `docs/VIDEO-POST.md` | post public only after the owner approved the video; first real comment run needs the owner's OK |
| 11 | Blog + site | push to `site/**` or `dashboard/**` → `site-deploy.yml` (also every 3 h for due posts) | `site/build.py`, `site/seo_audit.py` (FAIL=0) | Lighthouse ≥ 0.95 in `ci.yml` |
States: `draft_silent → visual_approved → voiced → final_review → approved` (plus `qc_failed`).

## 3. Quality rules (summary; full text CLAUDE.md + docs/CONTENT-STANDARD.md)
QC ≥ 92 honest (never loosen thresholds) · new verifiable value, sources for every number · visual beat every 2–3 s, no still > 3 s · karaoke from real word timestamps · expert visuals (charts, code, token visualizer, icons), text ≥ 24 px · perfect spelling · brand names text-only (no third-party logos) · soft sound, never over speech · test 1 language (vi) first, scale after owner approval.

## 4. How to work without conflicts
- One owner per area (map in HANDOFF §11 "File ownership"); change another area only by asking its owner.
- Commit only your files: `zsh scripts/av.sh push "msg" <files…>` (never `git add -A`).
- Heavy compute only on GitHub Actions (owner's Mac overheats). Local = light scripts.
- Poll CI lightly (≥ 60–90 s) — `gh run watch` from several shells hit the GitHub API rate limit (5,000/h) on 2026-12-03.
- Secrets: `.env` (local, gitignored) and GitHub secrets only; repo is PUBLIC; scan runs in CI (`tests/scan_secrets.sh`). Account map with emails: local-only `docs/PRIVATE-ACCOUNTS.md`.
- Never: accept terms, enter passwords, buy, publish publicly, or create Google Cloud projects/accounts without the owner's explicit OK.

## 5. Typical day (orchestrator loop)
1. `zsh scripts/av.sh status` — anything red? read its log, send the fix to the owning area.
2. For each new topic: script → `av.sh qc` → `av.sh render` → `av.sh fetch` → if POST < 92 apply fix list and re-render; if ≥ 92 send to owner review.
3. After owner approval: schedule uploads within quota; update HANDOFF §11 state in ≤ 5 lines.
4. Site: check `site-deploy` and `ci` green; Lighthouse ≥ 0.95.

## Duyệt -> giọng -> tải lên (2 cổng của chủ)

Luồng: `auto-draft` (nháp câm) -> **chủ duyệt visual trong /admin** -> `voice-approved` (giọng free, `qc=enforce`, QC POST >= 92, `video-post`) -> `final_review` -> **chủ duyệt final** -> `publish-approved` (YouTube private + publishAt). Logic: `scripts/release_gate.py`, test `tests/check_release_gate.py`.

- Duyệt chỉ có hiệu lực cho đúng bản đã xem: kịch bản không đổi (sha) **và** bấm duyệt sau lúc nháp/bản giọng được tạo. Đổi kịch bản: chạy `auto-draft` với `redo` rồi duyệt lại.
- `voice-approved` chạy mỗi 3 giờ (tay: mặc định `dry_run=true`). Chỉ video dài có `tts: auto`; không bao giờ ElevenLabs. Short chưa có đường giọng free nên bị bỏ qua. Render lỗi/QC trượt: ghi `fixes`, chờ duyệt lại mới thử lại.
- **Tự động hoàn toàn, không cần terminal:** workflow `video-pipeline` (docs/VIDEO-PIPELINE.md). Không đăng gì.
- `publish-approved`: mặc định **dry-run**. Bật thật cần `config/upload.json` `real_uploads_enabled=true` + `owner_ok` (tay thêm `send=true`; lịch tự chạy sẽ upload khi công tắc ON). Giờ đăng lấy từ `pipeline/data/schedule/plan.json` (chạy lại `scripts/schedule_plan.py` khi hết slot). Tối đa 5/ngày (giờ Thái Bình Dương). Video private + publishAt **tự công khai đúng giờ đó**.
- Chống trùng: `item.upload` được push vào `videos.json` trước khi tải. `uploading` / `check_studio`: kiểm tra YouTube Studio, chỉ xoá `upload` khi chắc video chưa tồn tại.
- Artifact render giữ 14 ngày; quá hạn phải render giọng lại.
- /admin: sau khi pipeline render giọng, trạng thái hiển thị vẫn theo quyết định cũ trong Firestore; bấm tiến tới `approved` (voiced -> final_review -> approved) sau khi đã xem bản giọng.

### Secrets (GitHub repo -> Settings -> Secrets and variables -> Actions -> New repository secret)

| Tên | Dùng cho |
|---|---|
| `REVIEW_FIREBASE_SA` | JSON của service account chỉ có vai trò *Cloud Datastore Viewer* (đọc `reviews`) |
| `YT_CLIENT_ID`, `YT_CLIENT_SECRET` | OAuth client (hoặc riêng từng kênh: thêm hậu tố `_VI`, `_EN`, `_PT_BR`, `_DE`, `_FR`) |
| `YT_REFRESH_TOKEN_VI` (+ `_EN`, `_PT_BR`, `_DE`, `_FR`) | refresh token từng kênh (`zsh scripts/yt_tokens.sh <KEY>`, docs/YOUTUBE-SETUP.md) |

Thiếu secret: workflow tự bỏ qua, không báo đỏ. Cập nhật `docs/PRIVATE-ACCOUNTS.md` khi thêm key.

## 9 kênh (thêm es, id, hi, ja)
- Nguồn kênh: `brand/manifest.json`; env từng kênh: `config/channels.json`; múi giờ: `config/publish_schedule.json`.
- Giọng free (chủ CHƯA nghe duyệt): es Kokoro `em_alex`, hi Kokoro `hm_omega`, ja Kokoro `jf_alpha` (Apache-2.0; nguồn dữ liệu của `jf_alpha` không được ghi rõ), id Supertonic 3 `M1` (OpenRAIL-M: dùng thương mại được, BẮT BUỘC ghi giọng do máy/AI tạo; đã có trong disclosure + DISC). Không dùng edge-tts, MMS (phi thương mại), Piper id (giấy phép dữ liệu không rõ). Không chọn giọng `jf_gongitsune/nezumi/tebukuro`, `jm_kumo` (phải ghi công Koniwa).
- Nghe mẫu: Actions -> `tts-sample` -> lang = es/id/hi/ja (artifact `tts-sample`). Chủ nghe và đồng ý rồi mới duyệt bản giọng.
- Chữ: `render/langs.py` (ja không có dấu cách, dấu nguyên âm Devanagari); font CI: FreeSans (hi, cần raqm), Noto Sans CJK (ja). HyperFrames tắt cho hi/ja.
- Kịch bản mẫu `render/long/context-windows.{es,id,hi,ja}.json`: bản địa hoá bằng AI, CHƯA có người bản xứ kiểm (`native_review: false`). Cổng PRE >= 92; từ khoá/ngưỡng CER cho ngôn ngữ mới chưa hiệu chỉnh bằng lần chạy thật.
- Hạn mức và lịch: GrabCast trần 36/ngày (TẮT), project riêng trần 5/ngày (TẮT); chỉ xếp video đã duyệt. Chi tiết: docs/PUBLISH-PLAN.md, docs/GRABCAST.md.
- Facebook Page: bước 2 của `publish-approved` (video dài, hẹn giờ trùng YouTube), chỉ sau upload YouTube của bản đã duyệt; công tắc `facebook_enabled` + `facebook_owner_ok` trong `config/upload.json` (mặc định OFF); mỗi video đăng tối đa 1 lần (`item.facebook`). Reels/Shorts chưa nối tự động (chưa có đường giọng free cho Short); đăng tay bằng `scripts/fb_reel_post.py`.

### Secret chủ cần thêm (GitHub repo -> Settings -> Secrets and variables -> Actions)
Chung: `REVIEW_FIREBASE_SA`, `YT_CLIENT_ID`, `YT_CLIENT_SECRET`.
Mỗi kênh, với `<K>` = VI, EN, PT_BR, DE, FR, ES, ID, HI, JA: `YT_REFRESH_TOKEN_<K>`, `FB_PAGE_ID_<K>`, `FB_PAGE_TOKEN_<K>` (Page access token có quyền `pages_manage_posts`, `pages_read_engagement`, `pages_show_list`). Dùng OAuth client riêng cho kênh thì thêm `YT_CLIENT_ID_<K>`, `YT_CLIENT_SECRET_<K>`.

## CI sweeper (`ci-sweeper.yml`, every 15 min)
- Open issues with label `ci-sweeper`: one per red workflow on main (also labelled `ci-failure`, with the workflow file and run URL: https://github.com/braydanamilio-spec/autoviral/issues?q=is%3Aopen+label%3Aci-failure), closed automatically when green; the pinned "CI status (auto)" lists red workflows and overdue or disabled schedules.
- Re-runs failed jobs once, only for the read-only workflows in `RERUN_OK` (`scripts/ci_sweeper.py`) and only when the failure looks like runner/network trouble. Publishing, video, GrabCast, render and deploy workflows are never re-run: look at the issue and decide.
