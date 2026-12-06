# TREND-RADAR — daily topic ideas from public signals (2026-12-06)

Goal: every day, 10–20 scored ideas for guides (15 site languages) and videos (long/short), each with an original angle, keywords, priority languages, video type and a 3-second hook. **Nothing is published by this tool.** Ideas go to the admin page *Trends* (`/admin/` → Content → Trends); the owner copies an idea or sends it to the review queue; briefs then feed `guides-writer` and `video-scripts`.

## Flow
```
news crawl (items.json) ─┐
radar.json repos (GitHub)─┤
trend_sources.json feeds ─┼─► pipeline/trends.py ─► pipeline/data/trends/latest.json (+ ideas-YYYY-MM-DD.json, 30 days)
   + sitemaps (lastmod)   │       keywords → clusters → score → ideas
HN Algolia API ───────────┤
Google autosuggest/Trends ┘   (free, cached, via keywords.py)
admin > Trends ─ "Add to review queue" copies `gh workflow run trend-radar.yml -f pick=<id>` ─► queue.json + briefs/<id>.md
```
Workflow: `.github/workflows/trend-radar.yml`, daily 04:53 UTC (after the 30-minute news crawl has data), free Actions minutes (~3 min). Pause with repo variable `TRENDS_PAUSED=true`. Manual run with input `pick` queues ideas and writes briefs, nothing else.

## Files
| Path | Content |
|---|---|
| `pipeline/trends.py` | collector, keyword extraction, clustering, scoring, idea builder, `pick`, `--selftest` |
| `pipeline/trend_sources.json` | extra public feeds / sitemaps / HN queries (edit this to add sources) |
| `pipeline/data/trends/latest.json` | today's ideas + source health (`sources.ok/total/failed`) + limits note |
| `pipeline/data/trends/ideas-YYYY-MM-DD.json` | daily archive (30 days) so a picked id from an older day still resolves |
| `pipeline/data/trends/queue.json` | ideas sent to review (full snapshot), status `queued` |
| `pipeline/data/trends/briefs/<id>.md` | brief for guides-writer + video-scripts (angle, keywords, languages, hook, signals, gates) |
| `dashboard/src/views10.js` | admin page (read-only + safe copy actions); tests in `tests/check_admin.cjs` |

## Scoring (all from public titles and counts, no invented numbers)
- **Heat** 0–1: 40 % best engagement (HN points/comments, repo stars/day, log-scaled) + 25 % freshness (36 h half-life) + 20 % breadth (distinct sources) + 15 % items in the last 24 h.
- **Niche fit** 0–1: regex weights for AI assistants, prompts/tokens/cost, agents/MCP/automation, dev tools, local/open models, tutorials. Signals with fit < 0.2 are dropped; clusters with fit < 0.25 are dropped.
- **Competition** 0–1 (proxy): distinct news/competitor sources covering the cluster (cap 6) plus a penalty when guide/how-to sources ("competitor" role) cover it. A topic we already cover (English article slug contains the keyword) is flagged `covered_by_us` and scored ×0.6, so the writer updates instead of duplicating.
- **Demand** (proxy): Google autosuggest completions for the keyword and country Trends RSS mentions add up to +8 and +2 per country. These are **not** search volumes.
- **Score** = 35 % heat + 30 % fit + 20 % (1 − competition) + 15 % signal-type diversity, ×100.
- Variety rule: at most 5 repo ideas per day; pure academic (arXiv-only) clusters are skipped (not guide material).

Angles are *templates for hypotheses* (release / repo / debate / gap / how-to / explainer). The author must verify every claim against primary sources and add a measurement or example of their own (`docs/CONTENT-STANDARD.md`). Signals show topic and a fact-check link only.

## Feedback from our own web metrics (`pipeline/data/metrics/web.json`)
`trends.py` reads the 14-day page list (`windows["14"].pages`: path, views, optional `impressions`/`clicks`) and matches each idea's keyword to our page slugs (all keyword words in the slug, any language):
- **Page exists** → idea gets `feedback.action = "update"`, `covered_by_us` and the ×0.6 score factor: the brief says *update that page instead of writing a new guide*.
- **Shown but not clicked** → if the page has ≥ 100 impressions and CTR < 2 % (`clicks / impressions`) the action is `"retitle"` (+5 score, quick win): rewrite title/description.
- Cloudflare Web Analytics has **no impressions**, so CTR appears only after a search-impressions source (e.g. Search Console) is merged into `web.json` with `impressions`/`clicks` per page. Until then only `update` can fire. While the metric is `not_connected` there is no feedback at all (`latest.json.feedback_status` shows why); nothing is guessed.
- The admin Trends page shows the action, page path, views and CTR on the idea.

## Legal and ToS limits (hard)
- Only public, intended-for-machines sources: RSS/Atom feeds, sitemaps, the official Hacker News Algolia API, the official GitHub REST search (already used by `radar.py`), Google autosuggest / Trends RSS endpoints used by `keywords.py`. No login, no cookies, no API key created, no HTML scraping of pages, no headless browser.
- `robots.txt` honoured for every feed/sitemap (a disallowed or unreadable host is skipped and listed under failed sources). ≥ 1.5 s per host, descriptive User-Agent with contact page, retry with back-off, response size cap.
- Store only: headline (≤ 200 chars), URL, date, counts. No article body, no summaries in outputs (`radar.py` rule). Our text (title, angle, hook) is generated from templates + our keyword, never copied.
- Competitor channels: only if they publish a public RSS (`https://www.youtube.com/feeds/videos.xml?channel_id=UC…`, official feed). We read titles only, to extract topics and what is saturated. Add channel ids to `trend_sources.json`; none are seeded because ids must come from the channel pages the owner/QA confirms.
- Free tier, no spend. Output is a suggestion list; publishing stays behind the existing QC/content gates and the owner's review.

## Add a source
1. Open `pipeline/trend_sources.json`, add `{ "id": "x", "url": "https://…", "kind": "rss|atom|sitemap", "role": "competitor|media", "lang": "en", "must_match": "regex on title" }` (sitemaps: `days`, `max_items`).
2. `python3 pipeline/trends.py --selftest`, then run the workflow (or `python3 pipeline/trends.py run`). The new id appears in `sources.health` in `latest.json`; a failing source shows in the admin page and never stops the run.
3. Check its robots.txt/terms first; if it disallows automated reading, do not add it (`makeuseof.com` and `the-decoder.com` returned robots.txt disallow/unreadable and were removed; `latent.space` and the LangChain blog redirect to hosts we did not clear, also removed).

## Repos and licences checked (GitHub API / PyPI, 2026-12-06)
| Repo | Licence | Decision |
|---|---|---|
| `kurtmckee/feedparser` | BSD-2-Clause (LICENSE file; GitHub shows NOASSERTION) | Clean, **not installed**: `crawl.py` already has a stdlib RSS/Atom parser with XML-entity rejection; swap in only if a feed breaks it |
| `csurfer/rake-nltk` | MIT | Clean. We **re-implemented the RAKE idea** (stop-word-delimited runs, co-occurrence frequency) in ~40 lines of stdlib, no dependency, nothing vendored |
| `MaartenGr/KeyBERT` | MIT | Clean but needs torch/sentence-transformers (hundreds of MB): too heavy for free Actions every day; candidate for a later weekly job |
| `scikit-learn/scikit-learn` | BSD-3-Clause | Clean; TF-IDF/clustering possible later, unnecessary now |
| `adbar/trafilatura` | Apache-2.0 | Clean, but it downloads and extracts page bodies: out of scope (we read titles only) |
| `INESCTEC/yake` | licence not machine-readable (NOASSERTION; historically LGPL/custom) | **Not used**: unclear licence |
| `boudinfl/pke` | GPL-3.0 | **Not used**: copyleft |
| `GeneralMills/pytrends` | Apache-2.0 on PyPI, archived 2024-08 | **Not used**: unofficial scraper of Google Trends, ToS risk, unmaintained. We use the public Trends RSS + autosuggest instead |

Used at runtime: **none of the above** (stdlib only, as in the rest of `pipeline/`). Idea source: RAKE (Rose et al., 2010).

## Known limits
- Titles only: clusters can merge or split imperfectly; the owner picks, the writer verifies.
- Autosuggest/Trends are sampled from the CI runner's region (US); `trending_in` is often empty.
- Competition is a count of covering sources in *our* feed set, not the whole web.
- Some feeds fail on any day (HTTP 429, truncated reads); see `sources.failed` in `latest.json` and the admin page.
- Hooks exist in EN and VI; other languages are produced by the writer/translation pipeline after approval.
