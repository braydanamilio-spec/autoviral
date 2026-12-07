# SEO-POLICY — stay inside Google's rules, and notice early if something drifts (2026-12-06)

Rules come from Google Search Essentials, the spam policies and the guidance on AI-generated content (re-read them before changing any rule here). Nothing below loosens an existing gate. `docs/SECURITY.md` §6 holds the older self-review.

## 1. Rules, and the test that enforces each
| Rule | Enforced by |
|---|---|
| No cloaking: every user agent gets the same text; the language redirect is client-side JS, language URLs stay crawlable | `site/seo_policy.py` (no `User-Agent` branching in `_headers`/`_redirects`); live: `tests/check_seo_live.py` fetches pages as Googlebot, bingbot and a browser and compares the text |
| No hidden text or links (display:none, off-screen, 0 font size, 0 opacity) | `site/seo_policy.py` fails on any visible-text node under an element hidden by inline style, on every built page |
| No keyword stuffing | `site/seo_policy.py`: a word of 5+ letters above 6% of an article's words fails (spaced languages) |
| No thin or duplicate pages | `site/seo_policy.py`: article < 300 words (< 700 characters for ja/ko/th) fails; same title in one language, same text on two articles, one description on > 3 pages fail. Thin hubs/tags: `seo_audit.py` reports; pages under the minimum are `noindex` |
| Search and utility pages not indexed | `/search/` is `noindex` + `Disallow` (policy test + live watch); `/account/` disallowed; `/trap/` disallowed and never in a sitemap |
| Canonical and hreflang for 15 languages, symmetric | `site/seo_audit.py` (self canonical, reciprocity, x-default, sitemap = page, noindex pages excluded); live sample in `check_seo_live.py` |
| Content has real value, sources, author and date | `seo_gate` ≥ 85, `article_qa`, `web_gate`; `seo_policy.py` requires on every article: Article JSON-LD with `datePublished` and author/publisher, a `#sources` section, the how-we-write box |

## 2. AI-generated content, declared the way Google asks
Google allows AI-assisted content when it is helpful, original and not made mainly to rank. So: every article carries our own test/number/tool (`docs/CONTENT-STANDARD.md`), cites primary sources, shows author/publisher and dates, and links the AI disclosure (`/ai-content-disclosure/`) from the "how we write" box. Pages published by the automatic gate say plainly that no person reviewed them before publishing (`method_text_auto`); translations are labelled by their own method text. `method_text` (articles and translations without the auto gate) now says only what is true in all 15 languages: written or translated with AI assistance and checked by automated tests; it never claims a person reviewed it. The footer sentence about videos says "automated quality checks" for the same reason. The legal and about pages (privacy, terms, imprint, partnerships, about, AI-content disclosure, copyright) in all 15 languages were corrected on 2026-12-06 to the same statement; `method_text_auto` exists in all 15 languages and the build never falls back to a human-review claim. Volume is capped by the calendar (≤ 5 new per language per week).

## 3. Indexing hygiene
`noindex,follow` for search, placeholder legal pages (Impressum / Mentions légales until filled), thin hubs. Placeholder pages are also excluded from hreflang and sitemaps. 404s return 404; `www`/`http` 301 to the apex; trailing-slash URLs are canonical.

### 3.1 Thin pages (rule added 2026-12-06)
- **Tag pages** need >= 3 articles (`TAG_MIN_INDEX` in `site/build.py`). Fewer (436 of 686 had exactly 2): still built and linked (`noindex,follow`), no hreflang, out of the sitemap. Indexable tag pages only point hreflang at languages where the tag is also indexable, so reciprocity holds.
- **/apps/c/<category>/** listings (1-9 tool cards, 146-353 words): `noindex,follow`, out of the sitemap, all 15 languages. Tool pages stay indexable only with a real FAQ (`seo_audit.py` fails on an indexable tool page without FAQPage).
- **Never cut a page that has impressions:** `config/seo_keep_indexed.txt` (one path per line) overrides both rules. `scripts/gsc_ctr.py <GSC export> --keep` prints the lines to add. Until a Search Console export exists the rule is count-based only.
- **Tool pages (/apps/) and /resources/ outside en/vi** are `noindex,follow`, out of the sitemap and without hreflang until Search Console shows impressions; add the paths to `config/seo_keep_indexed.txt` to index them. `seo_audit.py` fails on an indexable one.
  - Lighthouse follows this policy: `tests/lh_policy.py` builds the live assertions from `CORE_LANGS` and `config/seo_keep_indexed.txt`. For those noindex URLs only, `is-crawlable` cannot pass, so the SEO category is replaced by every other SEO audit at 1.0; all other categories and every indexable URL (en/vi, kept paths) keep SEO >= 0.95 plus `is-crawlable`. `lh-policy` in ci-fast self-tests that en/vi URLs stay gated.
- `seo_audit.py` fails if an indexable tag page lists < 3 articles or an indexable /apps/c/ page exists (unless kept).

## 4. Early warning (after every deploy and every 6 h)
Workflow `seo-watch` runs `tests/check_seo_live.py` against the live domain and opens/updates the issue "SEO watch failed" on any deviation: robots.txt (sitemap line, no `Disallow: /` for `*`/Googlebot/bingbot, `/search/`, `/account/`, `/trap/` disallowed), sitemap index and per-language sitemaps (HTTP 200, > 1,000 URLs, no search/trap URLs), a sample of ~50 URLs plus all 15 home pages (200, no noindex in header or meta, self canonical, hreflang with itself and x-default), search and trap not indexable, crawler UAs get the same text. A fake crawler UA challenged by Cloudflare from CI is a warning, not a failure. First live run (2026-12-06): 54 URLs, 0 failures, Googlebot UA gets HTTP 200 with the same text.

## 5. Negative SEO (what we can and cannot do from the repo)
- **Scrapers and clones.** Pages carry a self-referencing absolute canonical and `og:url`, so a verbatim copy points back to us. Copies are reported to Google (spam/copyright report; legal page `/copyright-and-takedown/`) by the owner. Live probe 2026-12-06: `/wp-login.php`, `/xmlrpc.php`, `/.env`, `/.git/config`, `/trap/do-not-follow/` all answer 404 (not 403): the Cloudflare custom rules R3/R4 in `docs/SECURITY.md` §3.2 are either not active or Pages answers first; either way nothing is exposed. Owner can check Cloudflare → Security → WAF custom rules and rate limiting (one free rule) and Bot Fight Mode; do **not** challenge or block verified bots (Googlebot, Bingbot) and keep the ACME skip rule. This repo cannot read the dashboard, so that state is unverified.
- **HTML cache.** HTML shows `cf-cache-status: DYNAMIC` (served by Pages, not edge-cached). It is fast enough (0.2–0.6 s sampled earlier); a Cache Rule for HTML would cut origin hits only if load grows.
- **Honeypot.** `/trap/` is disallowed in robots.txt, linked nowhere, absent from sitemaps; a request to it is a bad bot by definition. The policy test and the live watch both fail if it ever becomes indexable.
- **Spam backlinks.** Google ignores most of them; do not disavow routinely. Disavow only after a manual action or a clear link scheme aimed at us. Owner-only steps: Search Console → Links to find odd domains; write a UTF-8 text file with one `domain:example.com` per line (comments start with `#`), upload at Google's Disavow tool for the property, keep a copy in `docs/` without secrets. No automation does this.
- **Fake "SEO" or takedown emails, injected links.** Nothing user-generated is published (contact form only), so there is no comment spam surface; `seo_policy.py` would flag injected hidden text in our own output.

### 5.1 Cloudflare recommendations (free plan) — documented, not configured
This repo has no Cloudflare dashboard access, so nothing below is changed; the owner applies it in the dashboard (all free). Keep verified bots allowed (Googlebot, Bingbot), keep the ACME/`.well-known` skip.
1. **Hotlink Protection** (Scrape Shield, free): on. Stops other sites embedding our images and fonts from our bandwidth; does not affect search crawlers or image search.
2. **Bot Fight Mode** (Security → Bots, free): on. Challenges obvious automated scrapers; verified bots are not challenged. Watch the `seo-watch` issue after enabling: it fails if Googlebot/Bingbot UAs stop getting the same page.
3. **Rate limiting** (one free rule): `/search/` and any query-string URL, e.g. > 60 requests per 10 s per IP -> block 10 minutes. Protects against crawl-flood and fake-query spam.
4. **WAF custom rule** (5 free rules): block `/wp-login.php`, `/xmlrpc.php`, `/.env`, `/.git`, `/wp-admin` (these already answer 404; blocking saves the origin lookup). Do not add user-agent allow/deny lists for search engines.
5. **Canonical + clone defence** is in the HTML already (absolute self canonical, `og:url`, `max-image-preview:large`); the `seo_policy.py` gate and `seo-watch` check it every build and every 6 h.
6. **Email/DMARC for the domain** and the DNS verification records (Search Console TXT, Bing CNAME) stay as they are.
No cloaking: do not serve different content by user agent anywhere (`seo_policy.py` fails on UA rules in `_headers`/`_redirects`).

## 6. Owner-only
Search Console and Bing Webmaster are verified (2026-12-06); never delete their DNS records (TXT `google-site-verification`, Bing CNAME → `verify.bing.com`). IndexNow uses the public key file; check Bing Webmaster → IndexNow after the first submission. Review Cloudflare WAF/rate-limit state against `docs/SECURITY.md` §3.2. Fill the Impressum/Mentions légales pages.
