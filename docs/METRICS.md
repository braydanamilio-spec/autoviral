# METRICS — real data layer for /admin (owner: session `metrics`, 2026-12-02)

Script `scripts/collect_metrics.py` (stdlib) → `pipeline/data/metrics/*.json` (public repo: **aggregates only**, no IPs/users/secrets) → read by `/admin/` from
`https://raw.githubusercontent.com/braydanamilio-spec/autoviral/main/pipeline/data/metrics/<file>.json` (no credentials in the browser, CORS ok, ≤5 min CDN cache).
Workflow `.github/workflows/metrics.yml`: hourly `:17` = `web`; daily 05:23 UTC = everything; manual "Run workflow" (`all|web|daily`). Same concurrency group `news-data` + rebase-retry push as news-crawl; commits only if content changed (daily files ignore `generated_at`-only changes).

## Common envelope (every file)
`{schema:1, kind, generated_at (UTC ISO), last_ok_at, status: "ok"|"not_connected"|"error", reason?}`. On error/not_connected the previous good data is **kept** and only `status/reason/generated_at` change → the admin shows stale data + a red/amber badge using `last_ok_at`. Staleness rule for UI: `now - generated_at > 3h` (web) / `> 36h` (others) = "stale".
`status:"not_connected"` ⇒ show a setup card with `reason` + the steps below. Demo data only with `?demo=1`.

## Files
| File | Refresh | Contents / how computed |
|---|---|---|
| `web.json` | hourly | Cloudflare GraphQL `rumPageloadEventsAdaptiveGroups` (views = `count`, visits = `sum.visits`) for site tag of aistepguide.com. `daily[{d,views,visits}]` (90d), `hourly_48h[{t,views,visits}]`, `windows{"14"|"28"|"90"}{views,visits,pages[{path,views,visits}],countries[{name,…}],devices,browsers,os,referrers}` (top 25 each; referrer `(direct/unknown)`), `web_vitals_p75_28d{lcp_ms,inp_ms,cls,fcp_ms,ttfb_ms,samples}` (best effort; `web_vitals_error` if the field is unavailable). Sample: `fixtures/web.sample.json`. "Online now" is NOT provided (would need per-minute polling; use `hourly_48h` last bucket). |
| `facebook.json` | daily | per Page (`pages[lang]`): `connected, name, fans, followers, insights_daily{metric:[{d,v}]}` (last 28 days; only metrics Graph still serves, others listed in `unsupported_metrics`), `recent_posts[{id,at,title(≤70 chars),url,reactions,comments,shares}]`, `app_usage` (x-app-usage header %), `totals{fans,followers,pages_connected}`. |
| `youtube.json` | daily | `channels[lang]{connected,grabcast_status,stats?{subs,views,videos}}`, `grabcast{reachable,autoviral_accounts,posts_by_status}`, `channel_stats{status,reason}`. While API projects are suspended: **channel stats = not_connected** (GrabCast API exposes no analytics). Optional later path: repo var `YT_PUBLIC_API=1` + secrets `YT_API_KEY`, `YT_CHANNEL_ID_<LANG>` → `channels.list statistics` (no OAuth) — do NOT create new Google Cloud projects; wait for the appeal. |
| `system.json` | daily | GitHub public API: `ci{failed_24h (main), runs_24h, in_progress}`, `workflows_7d[{name,runs,failed,avg_s,last{at,conclusion,url}}]`, `repo{size_kb,pushed_at,…}`, `commits_per_day_14d[{d,n}]`; `uptime{probes[{path,http,ms,ok}], ssl{expires,days_left,issuer}}`; `status_overall: ok|attention`. |
| `content.json` | daily | `stories{total,by_state,breaking}` from `pipeline/data/index.json`; `site{pages_total,pages_by_lang,articles,sections}` from live `sitemap.xml`; `deploy.last_modified` = homepage `Last-Modified`. Lighthouse: not collected yet (CI does not publish scores). |
| `quota.json` | daily | `gemini{llm_calls_today}` (budget.json), `elevenlabs{used,limit,reset_unix}` (needs key with `user_read`; else `status:unreadable`), `facebook_app_usage`, `grabcast` limits (static text: 60 req/min, 3000/day, YT 10 uploads/24h/account), `youtube_api{status:"suspended"}`. |

## Owner setup (one-time) — what is NOT live until done
1. **Beacon** (website session adds the snippet + CSP; request sent). Token (public): `c50b0fe0a1b047e2bac8e3e7d7875e54`; site already created in Cloudflare (Web Analytics → aistepguide.com, mode "JS Snippet installation" because DNS is grey-cloud). Site tag/id `18fe93ee3f6d4320998a4bafe2cab9b9`, account id `e34e14b7ab35eaf2b3d9d84fcce011f7` (both non-secret).
2. **Read-only API token** (secret, only you can create/paste it): Cloudflare → My Profile → API Tokens → Create Token → Custom → Permissions: `Account` · `Account Analytics` · `Read` → Account Resources: Include → your account → Create. Copy it, then in your Terminal:
```bash
cd "/Users/mrquyenbk/Documents/Brazil TECH AI /autoviral" && printf 'CF_ANALYTICS_TOKEN=%s\n' "$(pbpaste)" >> .env && zsh scripts/set-secrets.sh
```
(`.env` already has `CF_ACCOUNT_ID`; `set-secrets.sh` now also pushes `FB_PAGE_ID_*`, `FB_PAGE_TOKEN_*`, `GRABCAST_*`, `CF_*`, `YT_API_KEY`.) The account also hosts lexkite.com's analytics: the token is account-wide read, but the script filters by the aistepguide site tag and writes only that site.
3. **Facebook tokens EXPIRED** (checked 2026-12-02: "Session has expired"): re-run the page-token step of session `fb-connect` (prefer long-lived/never-expiring Page tokens from a long-lived user token), then `zsh scripts/set-secrets.sh`. Until then `facebook.json` is `not_connected`.
4. Run once: GitHub → Actions → metrics → Run workflow (`all`); verify `pipeline/data/metrics/*.json` changed.

## Local/CI usage
`python3 scripts/collect_metrics.py {web|facebook|youtube|system|content|quota|daily|all} [--out DIR]`; reads env or `.env`; never prints secrets. Needs network to api.cloudflare.com, graph.facebook.com, api.github.com, aistepguide.com, GrabCast base, api.elevenlabs.io.
Privacy: output holds counts by country/device/path only; Facebook post titles are public page text truncated to 70 chars; no cookies/IDs.
