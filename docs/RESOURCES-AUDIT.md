# Resources audit (2026-12-02) — 12 EN + 12 VI pages, BEFORE rewrite
Rubric (CONTENT-STANDARD §3, 0–2 each, need ≥11/14, no zero on Verifiable/Original). Same score applies to every page (all share one skeleton).

| Criterion | Score | Why |
|--|--|--|
| New value | 1 | only a checklist; no analysis, example, numbers |
| Depth for experts | 0 | no expert layer |
| Clarity for beginners | 1 | items stated, not explained (what/why/how to verify missing) |
| Verifiable sources | 0 | no sources, no `verified:` date |
| Original | 1 | derivative of its sister article |
| Actionable | 1 | tickable, but no worked example or verification step |
| Honest/limits | 0 | no limits / when-not-to-use |
| **Total** | **4/14 — FAIL** | |

Other defects: 257–435 words (EN avg ~320, VI similar); no image; no tags/format/value/verified/image front matter; no intro answer, FAQ, sources or related links; identical skeleton on all 12 (Variety rule); build renders none of tags/figure/TOC/FAQ/schema for resources (see docs/RESOURCES-BUILD-REQUESTS.md).
Target after rewrite: 1,100–1,800 words, all front matter, 1 original SVG each, FAQ + sources + related + printable checklist kept at the end, a different format per page.

## After (EN+VI rewritten, 2026-12-02)
Words (wc, incl. front matter + printable checklist): EN 3,857 -> 21,657 (avg ~1,800/page); VI 5,006 -> 27,041 (Vietnamese syllables count as words). 24 original SVGs in site/static/resources/. Every page: tags (5-6), format (12 different), value, verified, image/image_alt, FAQ, sources, related, printable checklist last.
Validated in a private copy (public/ is shared with the website session, concurrent builds collide) with requests 1+2 of RESOURCES-BUILD-REQUESTS.md patched in: seo_audit FAIL=0 normal and BUILD_NOW=2027-06-01. Against the unpatched build.py: FAIL=0 but 24 "broken link /img/resources/..." warnings until requests 1+2 are applied.
Open: source URLs for batches A/B/C were written from memory (A/D partly WebFetched) -> spot-check; SVG text fit estimated by hand, not rendered.
