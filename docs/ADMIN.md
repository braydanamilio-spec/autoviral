# AutoViral Admin Console (`dashboard/`)

Owner-only static app (no build step): `index.html` + `css/app.css` + `js/{i18n,demo,core,views,app}.js` + `config.js`.
Live: https://autoviral-studio-qk.web.app and (via `site/build.py`) https://aistepguide.com/admin/ (noindex). Firestore rules are owner-only and unchanged.
Design: Stitch project **AutoViral Admin Console** `8905538697921374939` (desktop pipeline+calendar, review+quota, mobile overview); reference PNG `docs/admin-design/stitch-review-quota.png`; port screenshots `docs/admin-design/shots/`.
Preview without Firebase: `python3 scripts/bundle_dash.py out.html` (single file) or open `dashboard/index.html?demo=1`.

## Cost model (free tier)
No realtime listeners, no Functions. One-shot reads on load, cached in `localStorage` 10 min, manual refresh (button or `r`). Per refresh ≈ channels(≤30)+videos(≤200)+activity(30)+stats(≤30)+3 docs. The dashboard counts its own reads/writes per day (Quota page). Writes only on owner actions (approve, reschedule, drag, settings) + 1 activity doc.
Empty collections fall back to **demo data** (banner lists which); actions on demo data stay in the browser (`av2local`). Button "Nạp dữ liệu mẫu" writes the demo set into Firestore (only when you want it).

## Data model (Firestore)
| Path | Written by | Fields |
|---|---|---|
| `channels/{id}` id=`yt-<lang>` / `fb-<lang>` | seed / pipeline | `platform` youtube\|facebook, `lang`, `name`, `handle`, `url`, `status` active\|pending\|error, `last_post_at`, `next_post_at` (ISO) |
| `videos/{id}` | pipeline sessions | `title`, `lang`, `channel` (channel id), `platform`, `format` short\|long, `stage`, `duration_s`, `voice`, `file` (URL; `.mp4` is previewed inline), `desc`, `scheduled_at` (ISO = publishAt), `published_at`, `disclosure{voice,synthetic,source,original}`, `yt_id`/`fb_id`, `updated_at`; dashboard adds `approved_by`, `approved_at` |
| `activity/{auto}` | everyone | `at` ISO, `msg` |
| `meters/current` | pipeline | `elevenlabs{used,limit}`, `ytQuota{used,limit}`, `ytUploads{used,limit}`, `ghMinutes`, `fsReads`, `fsWrites`, `hosting{used,limit}` (GB), `updated_at` |
| `stats/{channelId}` | pipeline (daily) | `views7d`, `subs`, `posts`, `series[7]`, `updated_at` |
| `site/state` | website session/CI | `deploy_at`, `deploy_note`, `sitemap_count`, `articles[{title,url,lastmod}]` |
| `settings/main` | dashboard | `cadence{long,short}`, `times{long:"19:00",short:"08:00"}`, `languages[]`, `voice`, `links{site,sitemap,github,studio,elevenlabs}` |

Legacy docs (`videos` without `format/channel/platform`) still render: format is inferred from duration (>180s = long), channel = `yt-<lang>`.

## Stages
`idea → script → voice → render → review → scheduled → published` (+ `failed` = rejected; legacy `approved` shows in *scheduled*).

## How pipeline sessions write status
Use the Firestore REST API / Admin credentials (owner token), merge-patching only fields you own:
1. New idea/script: create `videos/{slug}-{lang}-{format}` with `stage:'idea'|'script'`, `lang`, `channel`, `platform`, `format`, `title`.
2. After each step update `stage` (`voice`, `render`) and `updated_at`; when the MP4 is ready set `file`, `duration_s`, `voice`, `stage:'review'`, and `desc` (must contain the AI-voice line).
3. Owner approves in the dashboard → `stage:'scheduled'`, `scheduled_at` (use it as `--publish-at` for `scripts/yt_upload.py`), `disclosure.*=true`. Uploaders then set `stage:'published'`, `published_at`, `yt_id`.
4. After every run append `activity` `{at,msg}` and overwrite `meters/current` (ElevenLabs characters, YouTube units = uploads×1600, uploads today, Actions minutes) and `stats/{channelId}` (daily).
Never change `firestore.rules`; every doc stays owner-only.

## Compliance in the UI
Approve requires all four AI-disclosure checkboxes and a future `publishAt`. Cadence target: 1 Long + 1 Short per channel per day (Facebook = Short/Reel only); max 5 YouTube uploads/day shown on the review page.

## Shortcuts / i18n
`g1…g9` pages, `/` filter, `r` refresh, `t` theme, `Esc` closes dialogs. Strings in `js/i18n.js` (`vi` default, `en` ready; toggle VI/EN in the sidebar).

## Deploy note
`site/build.py:build_admin()` currently copies only `index.html` + `config.js`; it must also copy `dashboard/css/` and `dashboard/js/` (and must not rely on `OWNER_EMAILS`: the client no longer checks emails, Firestore rules enforce access).

## UX v2 (2026-12-02)
Home = "Hôm nay cần làm": hero "Cần duyệt" (1-click approve when the AI checklist is already complete, otherwise "Kiểm tra & duyệt"), today's publishing timeline (done/upcoming/late), alert cards only when a quota ≥70% (amber) / ≥90% or channel error (red). Colour semantics: cyan = primary action, amber = needs attention, red = error/limit, green = OK. Stitch: "Hôm nay cần làm" desktop+mobile screens in project 8905538697921374939. Screenshots `docs/admin-design/shots/v2-*`.
