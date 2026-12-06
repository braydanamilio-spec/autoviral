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

## v3: login, roles, connections, content, analytics (2026-12-02)
Stitch screens: Login, Users, Connections, Analytics (project `8905538697921374939`). Screenshots `docs/admin-design/shots/v3-*`. Reference studied (read-only): Lexkite admin (`docs/ADMIN-SECURITY.md`, `web/js/admin-keys.js`); we copy the ideas, not code/secrets, and use **no Functions** (client + Firestore only).

### Login & session
`/admin/` shows the login card (Google, `prompt=select_account`); `login.html` just redirects to `./` (the site should link `https://aistepguide.com/admin/` with `rel="nofollow"` in the footer). The client never lists owner emails: it only calls Firebase Auth; **Firestore rules are the gate** (`permission-denied` → "tài khoản không có quyền" + "Dùng tài khoản khác"). Session = 12 h (`localStorage av2login`, checked on load and every 5 min → "Phiên đã hết hạn"); sign-out button in the sidebar. Needs `aistepguide.com` in Firebase Auth → Authorized domains (already added).

### Roles (`admins/{email}`)
`{email, role: owner|editor|viewer, status: active|invited, invited_by, created_at, last_seen}`. UI enforcement (client): viewer = read only; editor = approve/schedule/pipeline/analytics import; owner = also users, settings, connections metadata, vault. If `admins` is empty the signed-in rules-allowed user acts as owner and can press "Tạo bản ghi owner". Users not in a non-empty `admins` collection are treated as viewers.
**Server-side enforcement is optional and needs a rules deploy** (do not loosen; current owner-only rules keep working). Proposed hardening (put the private email list in the gitignored `firestore.rules`; the Users page generates the `in [...]` list):
```
function email(){return request.auth.token.email}
function isAdmin(){return request.auth!=null && request.auth.token.email_verified==true && email() in [/* generated list */]}
function role(){return get(/databases/$(database)/documents/admins/$(email())).data.role}
match /admins/{id}  { allow read: if isAdmin(); allow write: if isAdmin() && role()=='owner'; }
match /vault/{id}   { allow read, write: if isAdmin() && role()=='owner'; }
match /videos/{id}  { allow read: if isAdmin(); allow write: if isAdmin() && role()!='viewer'; }
match /{doc=**}     { allow read: if isAdmin(); allow write: if isAdmin() && role()=='owner'; }
```
Pipeline writers use owner credentials. Audit log: every dashboard write adds an `activity` doc `{at,msg,by,action,target}` (shown on Users page; "Tải 100 mục" reads 100 docs).

### Connections & keys (`connections/{id}`, `vault/*`)
Ids: `youtube-<lang>`, `facebook-<lang>`, `meta`, `elevenlabs`, `gemini`, `stitch`, `cloudflare`, `github`, `firebase`. Doc: `{status: ok|missing, created_at, expires_at, scopes[], checked_at, note}` — **metadata only, never secret values** (notes that look like keys are rejected). "Kiểm tra" is client-safe only (GitHub repo reachability, Firebase session); key health checks that need secrets must run in the pipeline/Actions, which then write `connections/<id>.checked_at/status`. Each row links to the platform page for creating/rotating the key plus a step guide.
**Encrypted vault (optional).** Default: store nothing; real secrets stay in GitHub Secrets / `.env` / Cloudflare. If the owner wants secrets in the admin: WebCrypto AES-GCM-256, key from PBKDF2-SHA256 (310k iterations) of the owner passphrase + random salt (`vault/_meta` holds salt + a check ciphertext). Only `{iv, ct, label, provider}` reach Firestore; passphrase and plaintext live in memory, are never persisted; copy puts the value on the clipboard for 30 s then overwrites it. Risks: forget the passphrase = secrets lost (no recovery); a malicious script running on the admin origin could read an unlocked vault (keep the origin script-clean, the page loads only Firebase from gstatic and Google Fonts); anyone with Firestore access gets the ciphertext (offline brute force on a weak passphrase) → use ≥ 16 random characters. Round-trip tested in Node (encrypt/decrypt, wrong passphrase rejected, no plaintext in ciphertext).

### Content
*Bài viết*: lists `site/content/{en,vi}/articles/*.md` via the GitHub API + raw files (public repo, 60 req/h, cached in memory); links "Sửa ↗" to the GitHub editor. *Tin tức*: reads `pipeline/data/index.json` from raw GitHub (see `docs/NEWS-PIPELINE.md` §7); approve/reject = deep link to `news-approve.yml` (the dashboard holds no GitHub token); demo data until the file is pushed. *Deploy & SEO*: sitemap loader + quick links.

### Analytics (`analytics/summary`, `stats/{channelId}`)
Dashboard reads **one** doc per refresh: `{updated_at, days:[{d,visits,yt_views,fb_reach}] (≤90), top:[{title,url,views}], sources|countries|devices:[{name,n}], gsc:{clicks,impressions,ctr,position,queries:[{q,clicks,imp}]}}`. Writers (daily Actions job, owner credentials): Cloudflare Web Analytics GraphQL (`rumPageloadEventsAdaptiveGroups` by date/path/referrer/country/device; needs token with *Account Analytics: Read* + account id), YouTube Analytics/Data API (views, subs, watch time) per channel, Facebook Insights (`page_impressions`, `page_fans`). Search Console: use the "Nhập CSV" button (Queries export) until an API token exists. Owner steps: enable Cloudflare Web Analytics for `aistepguide.com` (Analytics & Logs → Web Analytics → Add site, automatic setup or beacon snippet); create the token; add `CLOUDFLARE_API_TOKEN`/`CLOUDFLARE_ACCOUNT_ID` to GitHub Secrets.

## v4 (2026-12-02) — Lexkite-style IA
- **Sidebar groups**: Hôm nay · Người dùng & khán giả (Lưu lượng, Người dùng, Hộp thư, Báo cáo & DMCA, Gửi thông báo) · Nội dung & video (Studio video, Lịch, Duyệt, Bài viết & tin) · Phân phối (Kênh) · Hệ thống (Cảnh báo, Sức khoẻ, Tài khoản & khoá, Hạn mức, Cài đặt). Shortcuts `g1…g9` follow this order; **⌘/Ctrl+K** opens the command palette (go to page/channel/review item, open Actions, refresh, theme, language).
- **Banner hệ thống (đỏ)**: GitHub Actions public API `repos/braydanamilio-spec/autoviral/actions/runs?status=failure&branch=main` (1 call / 10 min, cached; if the repo is private the call 404s → shown as "không đọc được"; then have Actions write status into `meters/current`/`connections/*`), plus quota ≥90 % and expired tokens. Alert center lists all; System health adds uptime/SSL/DNS probe of aistepguide.com (browser `no-cors` fetch — only proves reachable+valid TLS), hosting size, token status.
- **Lưu lượng**: tiles (today views/visitors/pages per visitor/14-day total), dual-line 14-day chart, countries/languages/devices from `analytics/summary`. "Đang online" needs a Cloudflare token (not in the browser); no auto-refresh by design (free tier). Shows "chưa kết nối" while data is demo.
- **Hộp thư / Báo cáo / Gửi thông báo**: Firestore collections `inbox`, `reports`, `notices` (read lazily when the page is opened, ≤50 docs; demo rows when empty). Current rules already allow owner-only read/write on all docs. Producers: contact Worker (see docs/CONTACT.md) writes `inbox/{id}` via Firestore REST with a service account kept as a Cloudflare secret — the free option; email-only remains the default. "Gửi thông báo" only saves drafts (no sending yet; Brevo/Resend free tier = owner decision).
- Web user accounts (docs/ACCOUNTS.md) not present yet → the Users page still shows admins/roles/audit only.

- Security (QA): su() allows only http(s)/site-relative URLs for every data-driven href/src; root firebase.json has CSP + frame/nosniff/referrer headers. Same headers must be added for /admin/** in site/firebase.json (owned by website); script-src needs unsafe-inline for the inline module loader.

## v5 (2026-12-02) — UX pass
- Overview = "Hôm nay": 3 task cards (review/slot-or-news/alerts), 5 big KPIs (views today, active channels, today schedule, lowest quota left, system errors), review + today lists, recent activity. Pipeline bar and chips removed.
- One compact demo strip (overview only); red system banner only on overview/alerts/health.
- Design tokens (4/8 spacing, 3 elevations, 44px rows, 150-250ms motion, reduced-motion respected); view fade, skeleton on first paint; undo toast after quick-approve.
- Before/after: docs/admin-design/shots/v5-*.jpg. Not done yet: bulk actions, per-table sort/filter, offline shell (service worker).

## v6 (2026-12-02) — state notes
- Stitch (project 8905538697921374939): Overview `74838c2eb20a4f4db93793f827bb7ac5`, Pipeline list+bulk `f4a1e9b3d1f8465cbc6decdc2cc4bb31`, Analytics `d2761c98b2104435aaa1a994bcf18f0a`; reference PNG docs/admin-design/stitch-v5-overview.png. Review + mobile screens not regenerated.
- Done: Pipeline Board|List (js/views3.js) with sortable header, stage chips, filters, 48px rows, sticky header, bulk approve/move/reject + undo; undo toast on quick approve; quota-warning card on Today.
- Not done: sort/filter/bulk on other tables (users, keys, articles), service-worker offline shell, Review screen redesign, mobile Stitch designs, Analytics visual polish vs Stitch.
- Files: dashboard/js/views3.js (v4+v5+v6 views), css/app.css (v4–v6 blocks at end), js/app.js (nav groups, banner, undo toast).

## v7 theme + auth (2026-12-02)
- Default theme is dark regardless of OS; only an explicit light choice (localStorage `avt`, try/catch) switches. `js/theme.js` (blocking, external) sets data-theme before paint; login gate is dark too; meta color-scheme/theme-color = dark.
- Sign-in: popup first, fallback `signInWithRedirect` on popup-blocked / unsupported.
- CSP sources needed for Google/Firebase auth (no wider): script-src https://www.gstatic.com https://apis.google.com; frame-src https://*.firebaseapp.com https://accounts.google.com; connect-src https://identitytoolkit.googleapis.com https://securetoken.googleapis.com https://firestore.googleapis.com. If redirect/popup still fails, the blocked host is in the browser console CSP violation.

## v8 real data only (2026-12-02)
- Live (real Firebase) no longer falls back to demo data: empty collections stay empty (S.empty flags), demo only with ?demo=1 / no Firebase. Seed-demo button removed from live (banner shows only in demo).
- Metrics layer (js/views3.js): reads raw.githubusercontent.com/<repo>/main/pipeline/data/metrics/{web,facebook,system,content,quota}.json, 5-min localStorage cache `av2met`, manual refresh, 404 = "Chưa kết nối". Schema is mapWeb() in views3.js (web.json: today, days[date,views,visitors], countries[code,name,n], languages, devices, browsers, sources, top[title,url,views], cwv{lcp,inp,cls}); quota.json = meters shape; system.json failures_24h/workflows. Pending: confirm schema with `metrics` session; Facebook/content cards not yet wired.
- Analytics rebuilt: 6 big KPI tiles, 14/28/90 dual-axis chart with hover tooltips, countries top10 with flags, top posts, sources/devices/browsers/languages, Core Web Vitals, Search Console CSV.

- v9: mapper now follows docs/METRICS.md real schema (web.daily/hourly_48h/windows[14|28|90]/web_vitals_p75_28d, system.ci.failed_24h + workflows_7d). CI banner reads cached system.json (no GitHub API call from the browser on live). status not_connected → honest card with `reason`; status error → "dữ liệu cũ từ last_ok_at". Not wired yet: facebook.json, youtube.json, content.json, quota.json cards; no "online now" (shows 48h views).

## v10 hardening (WP-E)
- Listener audit: dashboard uses **no** onSnapshot/realtime listeners (grep clean); all reads are one-shot with limit() (channels 30, videos 200, activity 30, stats 30, admins 50, connections 60, lazy lists 50–100). Nothing to detach.
- Isolation: CSP without unsafe-inline scripts, frame-ancestors none, COOP same-origin-allow-popups (popup sign-in), CORP same-origin, no third-party scripts except gstatic/apis.google.com for Firebase auth. `website` must mirror root firebase.json headers on /admin/**.
- Errors: global error/unhandledrejection handlers (toast); network failure on live keeps live mode, shows last cached data or empty states + red notice (never demo data); skeleton while loading; list views cap rows (150/100).
- Brand: favicon + sidebar/login mark from brand/final3/favicon (dashboard/img).
- Newsletter: Send page lists `subscribers` (≤50 lazy, demo only in ?demo=1); fields email, lang, at, status — adjust when WP-D data exists.
- Rules: firestore.rules.proposal (not deployed).

## v11 semantic colour system
- Colour per section via `data-sec` on #view + nav icons: traffic blue, content purple, video orange, distribution green, system red, money amber. Card titles get a section-colour marker; KPI tiles have section top border; charts/bars use var(--sec).
- Analytics: KPI tiles with sparkline + "?" plain-language tips, line chart, 48h column chart, donut (devices), ranked lists. Live Firestore `analytics/summary` is ignored except `gsc` (legacy demo seed could show fake numbers); real traffic comes only from metrics web.json.
- Sidebar group headings no longer clip (nowrap + ellipsis). Not done: heatmap, sparklines in rankings (no per-page daily data), Stitch redesign this round (reused earlier layouts).

## v12 P0 security: nothing before login (2026-12-02)
- Public static files now contain **no data and no demo**: `dashboard/js/demo.js` moved to `dashboard-dev/demo.js` (not copied by build; only `scripts/bundle_dash.py` local preview includes it, with `window.__DEV`). `?demo=1` does nothing on the public build.
- Public before login: index.html (login card only; `.app`/tab bar `display:none` until `body.authed`), css, theme.js, boot.js, gate.js, config.js (public Firebase web config, required), favicon. App modules (i18n/vault/core/views*/app) are fetched **only after** Google sign-in + a Firestore probe `getDoc(settings/main)` succeeds; anyone else gets permission-denied -> signOut -> generic "Không có quyền truy cập." No emails are compared in JS; `OWNER_EMAILS` removed from source config.js too.
- Modules still sit at static URLs (hosting is static) but contain only UI code: no channel/Page names (INTEG labels come from Firestore channels at runtime), no ids/tokens/emails, no sample rows. They do reference the public repo name and public docs/secret *names* (e.g. CLOUDFLARE_API_TOKEN) only as help text.
- Headers (root firebase.json, website must mirror on /admin/**): CSP, DENY, nosniff, COOP/CORP, `X-Robots-Tag: noindex, nofollow, noarchive`, `Cache-Control: no-store`. Needs from website: robots.txt `Disallow: /admin/`, not in sitemap, no public link (footer link removed — recheck).
- Rules: unchanged and owner-only; firestore.rules.proposal lists the rules tests to run (not run here: no emulator available in this session).

## v13 i18n (2026-12-02)
- Single vi/en table in `dashboard/js/i18n.js`; ~400 hard-coded strings moved out of views*/app/gate into keys `xNNN`/`yNNN` (scripts/i18n_extract.py did the move; dashboard-dev/i18n-vi.json = source list). Static HTML uses `data-i18n`/`data-i18n-ph` (applied on load and on language switch).
- Default language = browser (vi*, else en); choice saved in localStorage `av2lang`; switching re-renders immediately (no reload). Dates/numbers follow the language. Metrics/CI messages go through t() as well; only user data (video titles, channel names) keeps its own language.
- Guard: `python3 scripts/test_i18n.py` fails on Vietnamese diacritics outside i18n.js (mark exceptions with `i18n-allow`), vi/en key mismatch, or t(key) not defined. Add it to CI.

## v14 (2026-12-03) — real review queues, accounts, completion checklist
**New** (`js/views4.js`, loaded after views3): Review page now has tabs **Long video | Blog | Schedule | Shorts (legacy)**; Users page starts with **Website accounts** (ACCOUNTS.md).

### Video review data contract (pipeline → admin)
Pipeline writes `pipeline/data/review/videos.json` (public repo, read via raw.githubusercontent, cache 10 min). **No secrets, no emails; Drive links must be restricted to owner accounts** (the URL is public, the file is not).
```json
{"schema":1,"updated":"ISO","items":[{"id":"<slug>.<lang>","slug":"…","lang":"vi","title":"…","stage":"draft_silent",
 "run_id":47008244814,"run_url":"optional","qc":{"pre":{"score":95.1,"pass":true,"critical":0},"post":{"score":94.3,"pass":true,"critical":0}},
 "fixes":["string or {msg}"],"mp4":"https://drive.google.com/… (restricted)","thumb":"https://… (optional)","duration_s":512,"updated":"ISO"}]}
```
Stages: `draft_silent → visual_approved → voiced → final_review → approved`. The owner's decisions live in Firestore `reviews/{id}` `{stage, fix:bool, note, by, at, history[≤30], sched{<channelId>: ISO}}` (owner-only via the catch-all rule; no rules change). `final_review → approved` is blocked in the UI unless QC POST ≥ 92 with no critical. The pipeline reads decisions back either with a service account (`reviews` collection) or the owner copies them; see "Open items".
Schedule tab: 7-day grid of 5 YT + 5 FB lanes (from `channels`, else `yt-<lang>`/`fb-<lang>` for vi/en/pt-BR/de/fr); limits from `settings.limits.{yt_per_day, fb_per_page_day}` else YT 6/day project-wide (or `meters.ytUploads.limit`), FB 10/day/page; over-limit cells turn red and need a confirm.

### Blog review
Reads `pipeline/data/index.json` + `items/<id>/state.json` (public). Approve/Reject buttons copy `gh workflow run news-approve.yml -f story_id=… -f pattern=… -f action=…` (approval stays behind GitHub login; admin never holds a GitHub token).

### Website accounts (Users)
`getCountFromServer` for total / new 7 d / newsletter / blocked / active today (5 aggregate reads), 50 users per page ordered by `createdAt desc` with cursor, exact-email search, Block/Unblock (`blocklist/{uid}`), Delete data (`users/{uid}/data/main` + `users/{uid}`; Auth record removed in Console), kill switches `publicConfig/accounts {signIn, sync}`. Personal data is kept in memory only (never localStorage). No `data/main` reads.

### Completion checklist (audit 2026-12-03)
| Area | Source | Status |
|---|---|---|
| Login gate, owner-only, no demo in public build | gate.js + rules | ✅ live (non-owner rejection and rules emulator tests **not run**) |
| i18n vi/en | i18n.js + test_i18n.py | ✅ 699 keys, CI guard |
| Review → Long video | `pipeline/data/review/videos.json` | ⚠️ UI done; **file not written by render-long yet** (empty state shown) |
| Review → Blog | news-pipeline index/state | ✅ real data; approve = copied gh command |
| Review → Schedule | Firestore `reviews.sched` | ✅ UI; **publishing does not read it yet** |
| Review → Shorts (legacy) | Firestore `videos` | ⚠️ nothing writes `videos` (no service account in CI) |
| Today / Video studio / Calendar | Firestore `videos` | ⚠️ empty on live for the same reason; should switch to review JSON |
| Users → Website accounts | Firestore `users`, `blocklist`, `publicConfig` | ✅ UI; depends on accounts rules deployed |
| Analytics | metrics/web.json | ⚠️ `CF_ANALYTICS_TOKEN` missing → no data |
| Channels | metrics/youtube.json, facebook.json | ⚠️ YT API suspended; FB tokens invalid |
| Quota | metrics/quota.json | ⚠️ partial (ElevenLabs 401) |
| Alerts / Health | metrics/system.json + GitHub API | ✅ real |
| Inbox / Reports / Send | Firestore `inbox`,`reports`,`notices`,`subscribers` | ⚠️ nothing writes them yet (needs Worker for site forms); Send only drafts |
| Keys (vault) | Firestore `vault` | ✅ client-side AES-GCM |
| Settings | Firestore `settings/main` | ✅ |
| Speed < 2 s | — | not measured with login yet |

## v15 (2026-12-03) — Today / Video studio / Calendar from the review JSON
On live, items of `pipeline/data/review/videos.json` are merged into the video list (`src:'review'`): stage map draft_silent/visual_approved→voice, voiced→render, final_review/approved→review, fix requested→render; each `reviews.sched[channel]` of an approved item becomes a scheduled slot (one per channel). Calendar edits (drag, reschedule, approve & schedule) on these items write `reviews/{id}` instead of `videos`. Facebook lanes now accept long videos. Mobile: stage tiles 3 per row at ≤600 px.

## v16 (2026-12-03) — login-only public page (L1), rules proposal (L2), edge gate design (L3)
**L1 (live after deploy).** Public, pre-auth files are only: `index.html` (login card, no app markup), `js/theme.js`, `config.js` (public Firebase web config), `js/boot.js` (loads Firebase from gstatic, then `js/login.js`), `js/login.js` (login strings vi/en + gate), `css/app.css`, `img/*`. Everything else lives in `dashboard/src/` (`shell.html`, `i18n.js`, `vault/core/views*/app.js`) and is bundled by `python3 scripts/build_admin.py` into **`js/app/main.js`**, which `login.js` injects **only** after: Google sign-in → `emailVerified` → `getDoc(settings/main)` succeeds (owner-only by rules). Otherwise: `signOut` + "Access denied" + "Use another account"; the bundle is never requested. No email list in any client file (rules decide). Session 12 h (`av2login`, checked before loading), idle logout 30 min, sign-out reloads the page so no app code/state stays in memory. CI (`scripts/test_i18n.py`) now also fails if: the public files contain app markup or an email, `js/app/main.js` is stale vs `src/`, or a data field is concatenated into HTML without `esc()`/`su()`. Edit `src/*`, then run `build_admin.py` (commit both). Preview: `scripts/bundle_dash.py OUT.html`.
Residual risk until L3: `/admin/js/app/main.js` can still be downloaded by URL (UI code, collection names, public repo path; **no data**, Firestore denies). Static hosting cannot hide it; L3 does.

**L2.** `firestore.rules.proposal` (local, gitignored): owner() = verified + provider google.com + 3 emails; one owner-only catch-all; accounts' per-user blocks may only grant `request.auth.uid == uid`; 7 emulator tests listed. Not deployed.

### Edge gate (L3) — design only, nothing changed on Cloudflare
Prerequisite for both options (owner approval): `aistepguide.com` proxied through Cloudflare (orange cloud) with SSL **Full (strict)** (SECURITY.md §3.2).

**Option A — Cloudflare Access, recommended (Zero Trust Free, $0, no code).**
1. Zero Trust → create team (Free plan; owner accepts terms / card prompt).
2. Settings → Authentication → add **One-time PIN** (no Google OAuth client, no GCP change).
3. Access → Applications → Add → Self-hosted: domain `aistepguide.com`, path `admin` (covers `/admin*`); session 12 h.
4. Policy "owners": Action Allow, Include → Emails = the 3 owner emails (typed in the dashboard, never in git).
5. Test: incognito `/admin/` and `/admin/js/app/main.js` → Cloudflare PIN page; non-owner email gets no PIN; owner → PIN → login card → Google sign-in → app.
Effect: no admin byte (HTML, JS, CSS) is served without the PIN; Firebase sign-in and rules stay as layers 2–3. Rollback: disable the application.

**Option B — Worker verifying the Firebase ID token (only the app bundle).** `login.js` already sets the cookie `av_admin=<Firebase ID token>` (`Path=/admin/js/app/; Secure; SameSite=Strict; Max-Age=3300`) right before requesting `js/app/main.js`; the Worker on route `aistepguide.com/admin/js/app/*` lets the request through only if the token is valid and the email is in the `OWNERS` secret (`wrangler secret put OWNERS` → "a@x.com,b@y.com,c@z.com"). Needs a security review + tests before use.
```js
// worker.js — route: aistepguide.com/admin/js/app/*   (Free: 100k req/day)
const PROJECT = 'autoviral-studio-qk';
const JWKS = 'https://www.googleapis.com/service_accounts/v1/jwk/securetoken@system.gserviceaccount.com';
let keys = null, keysAt = 0;
const b64u = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/').padEnd(Math.ceil(s.length / 4) * 4, '=')), c => c.charCodeAt(0));
async function jwk(kid) {
  if (!keys || Date.now() - keysAt > 3600e3) { keys = (await (await fetch(JWKS)).json()).keys; keysAt = Date.now(); }
  return keys.find(k => k.kid === kid);
}
async function verify(tok, owners) {
  const [h, p, s] = (tok || '').split('.'); if (!s) return false;
  const head = JSON.parse(new TextDecoder().decode(b64u(h))), pay = JSON.parse(new TextDecoder().decode(b64u(p)));
  if (head.alg !== 'RS256') return false;
  const k = await jwk(head.kid); if (!k) return false;
  const key = await crypto.subtle.importKey('jwk', k, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
  if (!await crypto.subtle.verify('RSASSA-PKCS1-v1_5', key, b64u(s), new TextEncoder().encode(h + '.' + p))) return false;
  const now = Date.now() / 1000;
  return pay.aud === PROJECT && pay.iss === 'https://securetoken.google.com/' + PROJECT && pay.exp > now && pay.iat <= now + 60
    && pay.email_verified === true && pay.firebase?.sign_in_provider === 'google.com' && owners.includes((pay.email || '').toLowerCase());
}
export default {
  async fetch(req, env) {
    const c = (req.headers.get('Cookie') || '').match(/(?:^|;\s*)av_admin=([^;]+)/);
    const owners = (env.OWNERS || '').toLowerCase().split(',').map(s => s.trim()).filter(Boolean);
    if (!c || !(await verify(c[1], owners).catch(() => false))) return new Response('Not found', { status: 404, headers: { 'Cache-Control': 'no-store' } });
    const r = await fetch(req); const out = new Response(r.body, r); out.headers.set('Cache-Control', 'no-store'); return out;
  }
};
```
Option B hides only the app bundle (the login card stays public, which is fine); Option A hides everything and needs no code. Recommendation: A, keep B as fallback if Zero Trust onboarding is not acceptable.

**L3 status (2026-12-03): DONE.** Cloudflare Access app `aistepguide-admin` protects `aistepguide.com/admin*` (One-time PIN, 3 owner emails); anonymous `/admin`, `/admin/`, `/admin/index.html`, `/admin/js/app/main.js` → 302 to Access, rest of the site 200. Firebase default hosts (`aistepguide.web.app`, `aistepguide.firebaseapp.com`) bypass Cloudflare: `js/host.js` (first script in `<head>`, a file not inline because the CSP forbids inline scripts) redirects any non-`aistepguide.com` host to `https://aistepguide.com/admin/`; `boot.js` and `login.js` also refuse to start / load the bundle off-host. Residual: a direct HTTP GET of `https://aistepguide.web.app/admin/js/app/main.js` still returns the bundle (code only, no data; Firestore rules deny). Full fix = stop serving `/admin` on the default hosts (e.g. Hosting `redirects` by host are not supported; options: a second Hosting site for the public site only, or disable the default `web.app` domain is not possible) — accepted risk, documented.

## v17 (2026-12-03) — one design system with the site
Admin tokens now map onto `site/static/style.css` v2: system-ui / ui-monospace (Google Fonts removed), bg `#0a0e1a`, surfaces `#111a2e`/`#16213a`, border `#243049`, accent `#22d3ee`, ok `#4ade80`, warn `#facc15`, bad `#fb7185`, site light-theme tokens; cards 14 px, buttons 11 px + weight 700, primary = site `.btn.primary` (cyan glow, `.primary` alias), pills = site `.tag` style, chips/segments 999 px, site background grid. Theme key shared with the site (`theme`, old `avt` read once). Shortcuts aligned: ⌘K, `/`, `?` (help sheet), ⌘↵ (primary action) + admin extras `r`, `t`, `g 1–9`, Esc. Density unchanged (13 px, 44–48 px rows). Next: swap the 16 nav icons for Lucide (site `apps/static/icons.json`). Shots: `docs/admin-design/shots/v17-*.jpg`.
**v17b:** nav/topbar icons are now Lucide (lucide-static 0.460.0, ISC; `src/icons.js`, stroke 2) — no hand-drawn icons left. Admin CSP (`site/firebase.json` `/admin/**` + root `firebase.json`) tightened: no Google Fonts hosts, and **no `'unsafe-inline'` in script-src** (the admin has no inline scripts).

## v18 (2026-12-04) honest states and guards
`src/views6.js` (loaded after views5): QC/next-step on video cards, QC gate in `patchVideo` for review-backed items, safe rules list, "why empty" notes, Cloudflare setup steps. Audit and plan: `docs/ADMIN-PLAN.md`. Test: `node tests/check_admin.cjs` (CI `lint-admin-i18n`).

## v19: Content radar
Page "Radar" (`dashboard/src/views7.js`): filter by type/topic/channel, search, sort, detail with score parts and sources, "Make SEO article" / "Make video script" buttons. The buttons copy a `gh workflow run news-draft.yml` command (the admin holds no GitHub token); the draft then appears in Review queue > Blog. Data: `pipeline/data/radar.json`, see NEWS-PIPELINE section 14.

## v21: Pipeline A-Z (`#flow`, `src/views8.js`)
Read-only page for the whole automation; no tokens, no writes, no switch buttons. Sources: `pipeline/data/review/videos.json` (per video x language: `pipe.state/step`, PRE/draft/POST scores, reason, run link, `store_pending` age), `config/video_pipeline.json`, `pipeline/data/schedule/plan.json` (script queue by day, approved stock, ceiling), `config/auto_publish.json` + `config/web_publish.json` (switches shown on/off only), `/admin/flow.json` (written by `site/build.py`: web articles per language per week for 90 days, behind Access like `build-stats.json`), `/admin/build-stats.json` (size against `tests/budget_limits.py`), and the public GitHub issues API (`ci-failure`, open).
Red alerts: video `qc_failed`/`blocked`/`infra_retry`/`alert`, running longer than `stuck_hours`, `store_pending` older than `store_alert_hours`, build >= 90 % of the limit (amber from 80 %), open `ci-failure` issues. Amber: emergency stop on, video pipeline off, empty publish stock, thin web calendar for vi/en in the next 2 weeks.
Checks: `tests/check_admin.cjs` renders it with stuck/failed data in vi and en; workflow `admin-shots` (`tests/admin_shots.py`) takes desktop and mobile screenshots (artifact `admin-shots`) and fails on console errors, horizontal overflow or a missing red alert.

## v22 (2026-12-06): "Today" and "Growth" pages, mobile-first
- **Today** (`#today`, new default): one screen, read-only. Red/amber alerts, counters, things to fix (failed / stuck / store-pending videos with run links, open `ci-failure` issues), 9 languages × 30 days (made, passed QC, stored on Drive, scheduled, per-day strip), 7-day script queue, site health (live probes of `/`, `/vi/`, `/sitemap.xml`, `/robots.txt` from the browser, the hourly `/admin/` probe, last `seo-watch` run, SSL days, Search Console + Bing marked verified per `docs/HANDOFF.md`), publish switches (display only), video table with language chips and slug search.
- **Growth** (`#growth`): day counter, 30/60/90 milestones from `docs/GROWTH-PLAN.md` (1,000 / 10,000 / 50,000 visits/day) against `web.json` (7-day average; "no data yet" while Cloudflare Analytics is not connected), pages built vs sitemap, `growth.json` SEO scores by language, lowest-scoring articles, keyword ideas, translation gaps. Indexed pages have no API: copy the Search Console number into GROWTH-PLAN section 5.
- Safe actions: the only buttons are reload and "open a GitHub page" behind a `confirm()`. No delete, cancel, toggle or write. No token or new permission.
- Mobile: 44 px tap targets, sticky first column in tables, horizontal scroll inside the card only, 2-column counters under 600 px, reduced-motion respected.
- A11y (checked in `tests/admin_shots.py` on every run, vi/en × desktop/mobile × flow/today/growth): every button/link/input has a name, tables have headers, no duplicate ids, tap targets ≥ 40 px on mobile, no horizontal page overflow, progress bars have `role=progressbar` + values.
- Live check 2026-12-06: `/admin` → 302 (Access), `/admin%2Fconfig.js` → 403 (WAF). Still guarded in CI by `tests/check_live.py`.
- Licence review of open-source dashboards (ideas only, **no code copied**): Tabler MIT, CoreUI MIT, AdminLTE MIT (all fine to borrow layout ideas); axe-core is MPL-2.0 (not added; our own a11y checks cover the basics, and we could run it in CI later without bundling it).
- **v22b (Today, daily operations):** "Needs attention" is now three groups (waiting review, QC failed/stuck, waiting for Drive), each row with slug, language, state, full reason, next store retry, run link, "open review page" (in-app link) and "copy slug". A Drive line shows `429` (quota/`d1-budget`) with a note that the pipeline retries by itself. Nothing switches publishing on or changes data. Traffic and indexed pages stay empty with a note (no token created).

## v22c (2026-12-06): UI audit + licence review
- `tests/admin_shots.py` now audits 8 pages × 375/768/1280 × light/dark (vi; en for Today/Growth): WCAG contrast, tap targets < 40 px (inline text links exempt), element overflow, empty states, JS errors. Findings are grouped into `::warning title=admin-audit::` annotations (readable without a download) and `audit.txt` + 100+ screenshots in the `admin-shots` artifact. First run: no contrast failures; tap targets < 44 px on phones/tablets and one overflow (`.fl-sw`, en, 375) → fixed with theme-variable CSS only (no new colours).
- Candidate open-source pieces, licences checked on GitHub 2026-12-06 (nothing added; each would be a new runtime file):
  | Repo | Licence | Use |
  |---|---|---|
  | leeoniya/uPlot | MIT | tiny time-series chart (~45 KB) if the Growth page needs a real chart |
  | tristen/tablesort | MIT | ~1 KB table sorting |
  | grid-js/gridjs | MIT | heavier table widget; not needed |
  | picocss/pico, argyleink/open-props | MIT | ideas for tokens/reset only |
  | tabler/tabler-icons | MIT | icon source if our inline SVGs run out |
  | GoogleChrome/lighthouse | Apache-2.0 | already in CI |
  | dequelabs/axe-core | MPL-2.0 | CI-only a11y run possible; never bundled |
  | pa11y/pa11y | LGPL-3.0 | avoid |
  | fiduswriter/simple-datatables | NOASSERTION | avoid (licence unclear) |
  Rule: only add if it is small, MIT/Apache/BSD, loaded after sign-in, and lint-licenses stays green.
