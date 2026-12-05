# Web articles: automatic publishing, fail-closed

Owner decision 2026-12-04: web articles publish without owner review once every check passes, 3–5 per week per language. Not video, not social.
Code `scripts/web_gate.py`, switch and order `config/web_publish.json`, workflow `web-publish` (weekdays 00:40 UTC), last reasons `pipeline/data/web_gate.json`.

## What must pass (anything failing or unverifiable = not published)
| Check | How |
|---|---|
| Independent AI review of this exact text | `ai_review` stamp holds the text's hash; any later edit voids it |
| SEO | `seo_gate` ≥ 85 |
| Code | `code_test: run` required; runs on CI without secrets |
| Sources | at least 2; every cited URL downloads as readable text |
| Numbers | every decimal, percentage, price, multiplier or number ≥ 13 appears in a source or in the code or its output (years excepted) |
| Copying / duplicates | no 12 words in a row from a source; ≤ 20% shared 5-word runs with another article; unique title |
| Language | en and vi only; per-paragraph check, then `lang_mix` on the built site |
| Images, size | local images only; `seo_audit`, `check_budget`, page weight on the built site; then all `site-deploy` gates |
| Honesty | no claim of human review; the page says it was written and checked by AI and automated tests |
| Cadence | weekdays, 1 a day per language, at most 5 a week. New pages share that limit with the queued articles; upgrades of live URLs count on their own (they add no page, and the queue already fills 5 a week) |

Limits: the number check proves the number appears in a source, not that the sentence is supported; that rests on the AI review. No person reads these before they go live.

## Take an article down
GitHub → Actions → `web-publish` → Run workflow, `takedown` = `vi/<slug>`, give a reason. An upgrade goes back to the previous version, a new article is withheld, and the key is blocked until removed from `config/web_publish.json`. Stop all publishing: set `"enabled": false`.

## Writing a candidate
Put it in `site/drafts/<en|vi>/<slug>.md`; have someone other than the author review it, then `python3 scripts/web_gate.py stamp <lang>/<slug> --reviewer "…"`.
