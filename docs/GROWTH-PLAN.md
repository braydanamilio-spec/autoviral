# GROWTH-PLAN — 90 days to scale aistepguide.com (written 2026-12-06)

Free tier only. Content must add new value (our own test, calculation or tool), never copy or rewrite. Gates stay: `seo_gate` ≥ 85, `article_qa`, `web_gate` (fail-closed), CI green for real.

## 1. Targets (visits per day, all languages)
| Day | Target | What has to be true |
|---|---|---|
| 30 (≈ 2027-01-05) | ~1,000 | ≥ 70% of the 3,205 sitemap URLs indexed; first 22 en/vi gate articles live; Search Console + Bing verified |
| 60 (≈ 2027-02-04) | ~10,000 | 13 weeks × 5 articles × 15 languages rolling out (≈ 650 new pages by day 60); Shorts feeding the site; tools ranking for tool queries |
| 90 (≈ 2027-03-06) | 50,000–100,000 | long-tail pages mature (new pages need 2–4 months to rank); 3–5 evergreen tools bring return visits |
| stretch | 1,000,000 | **not a forecast.** See assumptions |

**Honest assumptions.** 1M/day needs about 10–20M organic impressions/day at 5–10% CTR, i.e. top-3 rankings for many head terms in several languages. A new domain with AI-assisted content and no backlinks does not get there in 90 days; typical new sites reach hundreds to a few thousand visits/day in that time, and the 50–100k target already needs the content, video and tool flywheel to work together. We keep 1M as a direction (capacity is built for it, section 7), but judge progress only against the day 30/60/90 rows, measured from Search Console, not from guesses. If a milestone is missed by 2×, we do not add volume; we look at which pages get impressions without clicks and fix titles/snippets first.

## 2. Six pillars
1. **Fast indexing.** Sitemap index + per-language sitemaps with hreflang (tested by `site/seo_audit.py` on every build); IndexNow ping of only the changed URLs after a deploy (cf-pages, `site/indexnow.py --diff`, public key file, no secret); every page reachable in ≤ 3 clicks (topic hubs, related, keep-reading); Search Console and Bing Webmaster submitted by the owner (see `docs/HANDOFF.md`).
2. **Content.** Calendar: 5 articles/week per language × 15 languages through 2027-03-17 (65 per language in the first 13 weeks; checked 2026-12-06), plus 22 en/vi articles through the web-publish gate (`docs/WEB-AUTO-PUBLISH.md`). Upgrade existing weak pages before adding new ones. Tools × languages: 33 tools in `/apps` in all 15 languages.
3. **Distribution.** 9 YouTube channels + 9 Facebook pages (cadence in `docs/PUBLISH-PLAN.md`); each long video embedded in its article; each Short links to a page on the site (description + pinned comment). Nothing public is automated beyond what the video pipeline gates already allow.
4. **Retention.** Evergreen tools in `/apps` (linked from 74 guides by `config/article_tools.json`, one box per article), related + keep-reading blocks, topic hubs (`/topics/<category>/`), tag pages, RSS, PWA/offline.
5. **Technical.** Core Web Vitals (Lighthouse workflow, lean pages, hashed immutable CSS, SVG/WebP, no layout shift); Cloudflare cache (static HTML on Pages, long cache for hashed assets); size ceiling 200 MB (full-schedule build 172 MB).
6. **Measurement.** `metrics` workflow → `pipeline/data/metrics`, nightly `growth` report, weekly review (section 5), site-qa nightly (+ JSON-LD report, report only).

## 3. Automation shipped for this plan
| Item | State |
|---|---|
| IndexNow after deploy, changed URLs only | existing: cf-pages, `site/indexnow.py --diff`; key is public by the standard; no token |
| Per-language sitemaps + hreflang test | existing: `site/seo_audit.py` (sitemap = pages, hreflang reciprocity, noindex excluded) runs in site-deploy |
| JSON-LD check (Article, FAQ, HowTo, VideoObject) | new: `site/qa/jsonld_report.py`, report-only step in `site-qa` (live sample; counts every type; flags Article/Breadcrumb/FAQ gaps). The build gate for Article/Breadcrumb/FAQ stays in `seo_audit.py` |
| Third-party SEO audit | evaluated, not wired: `seo-analyzer` 3.2.0 is MIT (maddevsio/seo-analyzer) but its last release is 2024 and it would run third-party npm code in CI; our own `seo_audit.py` already covers titles, descriptions, canonical, hreflang, JSON-LD. Revisit only if the owner wants it |
| Automatic internal links + related | existing: related + category fill + "keep reading" top-up so each article has ≥ 3 guide links; new: tool box per article |
| Topic hubs | existing: `/topics/<category>/` and tag pages (≥ 2 articles) |

## 4. Content rules that protect rankings
- One new fact per article (own run, calculation, comparison or a primary-source finding). Thin or duplicate pages are noindexed or merged, not multiplied.
- No translation farm output without the translation QA gates; language mix checked by `lang_mix`.
- Do not publish more than the calendar (5/week/language); quality first, rate second.

## 5. Weekly loop (15 minutes)
1. Search Console: queries with impressions but CTR < 2% → rewrite title/description of those pages.
2. Pages at position 8–20 → add the missing section, our own number or a tool link.
3. `growth.md`: lowest SEO-score pages, translation gaps.
4. site-qa summary: JSON-LD and seo-analyzer findings.
5. Update the day-30/60/90 table below with real numbers.

| Date | Indexed pages | Impressions/day | Visits/day | Note |
|---|---|---|---|---|
| (fill from Search Console once verified) | | | | |

## 6. Risks
- AI-written content at scale can trigger quality filters: keep the gates fail-closed and do not loosen them for volume.
- Rankings take months; the first 30 days mostly show indexing, not traffic.
- Social traffic is volatile; the site must stand on search + tools.
- Single point of failure: owner-only steps (verification, tokens). They are listed in `docs/HANDOFF.md` and nothing waits on them.

## 7. Capacity for 1M visits/day
1M visits/day ≈ 12 visits/s average (~60/s peak), roughly 400 requests/s average with assets. The site is static files on Cloudflare Pages behind the CDN (`docs/HOSTING.md`): static requests and bandwidth are unlimited on the free plan. The limits that matter are 20,000 files per deployment (gate: 19,000; full schedule today ≈ 9,100 files before Pagefind) and 25 MiB per file (largest page raw ≈ 96 KB). Deploys are direct uploads by wrangler, which do not count as the 500 builds/month. No server-side code runs per page view. Forms and accounts run on Firebase free tier and would need a paid plan long before that traffic. Re-check the file count when adding pages; `tests/check_budget.py` and `tests/budget_limits.py` guard it.

## 9. Measured 2026-12-06 (full-schedule build, `BUILD_NOW=2027-06-01`; no traffic data exists yet)
| Measure | Value |
|---|---|
| Indexable pages / sitemap URLs | 2,425 (policy gate) / 3,209 (SEO audit); public/ 172.5 MB of the 200 MB limit |
| Articles | 1,287 (en 91, vi 91, 13 other languages 85 each) |
| Topic hubs | 4 category hubs + hub index in each of 15 languages; 44–49 tag pages per language |
| Breadcrumb (BreadcrumbList) | on every article (1,287 of 1,287) and on all 3,061 listing/article pages that have a path |
| Related / keep-reading block | on every article (min 3, mean 3 links); every article has >= 3 internal inbound links, none orphaned |
| Tool box to /apps | 62 articles in en/vi, 56 in each other language |
| Structured data types | Article 1,287 (all with image, dateModified, publisher), FAQPage 1,921, BreadcrumbList 3,061, CollectionPage 150, WebSite 180. No HowTo, Review or AggregateRating anywhere (gate fails if one appears) |
| FAQ markup matches visible text | 8,161 FAQ items; 1 not matching (ko). Gate: notes each mismatch, fails above 1% of articles |
| Thin pages (report only) | 1,732 of 3,209 under 600 unique words: tags 686, apps 720, resources 144, topic hubs 75. Open question: noindex tag pages with < 3 articles once Search Console shows what Google indexes |

Done this round: hub/listing meta descriptions no longer a run of article titles cut mid-title (whole titles, <= 150 chars); `seo_policy.py` now also enforces Article image + dateModified, BreadcrumbList, no HowTo/Review/Rating markup, FAQ items visible on the page and <= 10 per page; `site/qa/query_gaps.py` + `docs/CONTENT-GAPS.md` (real autocomplete gaps, no volumes); Cloudflare free-plan recommendations in `docs/SEO-POLICY.md` §5.1 (documented only: no dashboard access).

## 10. Thin pages and the weekly CTR loop (2026-12-06)
Biggest SEO risk found in §9: 1,732 of 3,209 URLs under 600 words. Fix (count-based, no Search Console data yet): tag pages with < 3 articles and the /apps/c/ category listings are `noindex,follow` and leave the sitemap. Sitemap 3,209 -> 2,655 URLs; indexable pages 2,425 -> 1,989; thin share of indexable pages 54% -> 44% (1,178 of 2,655; the rest are tool pages, which are interactive and carry a FAQ, resources and hubs). Details and the keep-list override: `docs/SEO-POLICY.md` §3.1.

Weekly loop (owner exports from Search Console, ~2 min): Performance -> Queries and Pages -> Export -> `python3 scripts/gsc_ctr.py <folder> --keep --md ctr.md`. It lists queries with >= 50 impressions and CTR < 2% (rewrite title/description of the ranking page), queries at position 8-20 (improve content and internal links first), and thin-rule pages that already have impressions (add to `config/seo_keep_indexed.txt`). Without an export nothing is invented; the script only reads real numbers.

## 11. Honesty, quality gates and a proposal for the owner (2026-12-06)
Done (no schedule or translation decision changed):
- **Honest AI disclosure.** `method_text_auto` exists in all 15 languages; the build falls back to the neutral `method_text` (never "reviewed by a person"). The AI-disclosure, about, imprint, partnerships, privacy, terms and copyright pages in 15 languages now say: checked by a second AI and automated tests, a person reads the reports and handles corrections, translations have no native-speaker review. Not read by a native speaker.
- **New gates.** `article_qa.py parity`: translation length vs en (warn below 0.75 of the language norm; 0 found), same number of code blocks and tables as en (42 old differences grandfathered in `config/parity_known.txt`, new ones fail); `link_orphans.py`: every article needs >= 2 inbound editorial links (32 en articles had fewer; each now sits in the `related:` of 2 topical neighbours in all 15 languages; web-publish does it automatically for new articles); `keyword_map_check.py` + `docs/KEYWORD-MAP.md`: one primary query per article, duplicates fail; `seo_policy.py`: dateModified never before datePublished.
- **Tools and resources outside en/vi are `noindex,follow`** until Search Console shows impressions (`config/seo_keep_indexed.txt` overrides); hreflang only between indexable pages. Sitemap 2,655 -> 1,940 URLs, indexable pages 1,846.
- **hreflang groups.** hreflang is only emitted between pages that are live, so every build is reciprocal. 33 ids go live more than 7 days apart across languages (e.g. `ai-crawlers`: ar 9 Dec ... en 30 Dec); reported as a warning by `article_qa.py parity`. Not changed: it would move the owner's calendar.

**Proposal "repace" (owner decides; nothing applied):** 13 translated languages publish 1-2 articles per week each instead of the current 3-5 (about 72 queued per language until 2027-03-16), release more only when Search Console shows those languages being indexed and getting impressions (rule of thumb: >= 70% of a language's live URLs indexed and any impressions on its pages). Why: (1) 13 x 85 near-parallel pages with AI-only review is the pattern Google's scaled-content-abuse policy looks at, and we have no index data yet to show they are wanted; (2) crawl budget and index slots go first to en/vi, which have the original tests and tools; (3) it keeps the whole translated set small enough to re-check and fix when a gate or policy changes; (4) en/vi keep the full 5 per week; (5) same-id translations released on the same day or week would also fix the hreflang spread above. Cost: slower coverage of 13 languages; the calendar is easy to restore. If accepted: change the per-language quota in the publish queue and re-date by id so one id goes live in all languages within the same week.
