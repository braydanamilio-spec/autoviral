# /admin: audit and plan (2026-12-04)

Deployed copy = `dashboard/` (built into `site/public/admin` by `site/build.py` in `site-deploy`; the committed `site/public/admin` is stale output, do not edit). Edit `dashboard/src/*`, run `python3 scripts/build_admin.py`.

## Audit per menu
| Menu | Data source | Works | Shell / missing |
|---|---|---|---|
| Today | review JSON, Firestore, metrics JSON | review list, alerts | traffic tile empty until Cloudflare token |
| Analytics | `metrics/web.json`, GSC CSV | CSV import, setup steps | `CF_ANALYTICS_TOKEN`, `CF_ACCOUNT_ID` missing |
| Users & roles | Firestore `users`, `admins` | counts, block, roles (UI only) | sign-up is OFF on the site; roles not enforced by rules |
| Inbox | Firestore `inbox` | list, mark read | **nothing writes it**; contact Worker only emails |
| Reports & DMCA | Firestore `reports` | list | **nothing writes it** |
| Send to users | `notices`, `subscribers` | save draft | **no sending**; no subscriber writer |
| Video studio | review JSON + `reviews` | board/list, QC, next step | no MP4 link in JSON, so no preview |
| Schedule | `reviews.sched` | plan slots | **no publisher reads it** |
| Review queue | review JSON, news index | stage decisions, QC gate | pipeline does not read decisions back automatically |
| Articles & news | public GitHub | list, edit links | approval = copied `gh` command |
| Channels | `channels`, `stats` | cards | empty: YouTube API suspended, FB tokens expired |
| Alerts / Health | GitHub API, `system.json`, probe | real | `system.json` may be old |
| Accounts & keys | `connections`, `vault` | metadata, encrypted vault | key health only for GitHub/Firebase |
| Quotas | `meters/current`, `quota.json` | advisor, own counters | no pipeline writes `meters/current` |
| Settings | `settings/main` | saved | cadence/times are used by the UI only, not the pipeline |

## Fixed in this round (v18)
- Users: rules list is never generated without your own owner record (was `in []`); inviting before creating the owner record (would demote you to viewer) is blocked; last owner cannot be removed.
- Video studio: cards show QC, stage, preview availability, failure reason, next step; click opens the review; review-backed cards are not draggable.
- QC gate now also covers board, list and bulk approve (bulk approve bypassed it).
- Analytics setup guide used the wrong secret name; now step by step with the right ones.
- "Why empty" notes for Inbox, Reports, Users (live probe of the accounts switch), Channels; load errors no longer look like empty lists; Quotas no longer says "all OK" with no data.
- Mobile overflow on Users; duplicate review badge on Today.

## Next, by priority
1. Pipeline: put an MP4 preview link and PRE score into `pipeline/data/review/videos.json` (video session).
2. Pipeline: read `reviews` decisions and `sched` (needs a service account: owner step), then publish.
3. Contact Worker writes `inbox`/`reports` (needs service account secret: owner step).
4. Enable accounts (owner: review and deploy user rules).
5. Cleanup: `R.analytics` is defined three times (views, views2, views3); remove the dead two.
6. Not reviewed in depth: Settings, Keys, Articles interactions with a real sign-in.

## Owner steps
- Cloudflare read token + Account ID into GitHub Secrets (steps shown on Analytics).
- Users: press "Create owner record for me" before inviting anyone.
- Decide: accounts on/off; inbox stored in admin or email only.
- Renew Facebook tokens; follow the YouTube API appeal.
