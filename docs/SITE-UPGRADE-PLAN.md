# SITE UPGRADE PLAN — aistepguide.com (audit 2026-12-02, read-only)

Scope: live site https://aistepguide.com + `site/`, `site/apps/`, `dashboard/`. Nothing was edited or deployed. Screenshots: `docs/audit/` (home-en-desktop, article-en-desktop, home-ar-rtl-desktop).

**Limits (honest):** the Chrome window would not resize below desktop width, so true 390 px mobile rendering was NOT visually checked (mobile numbers below come from PageSpeed's mobile run and CSS review: breakpoints 600/640/760/900/1060 exist, `pointer:coarse` handled). Keyboard-tab walk-through and dark-mode toggle were checked by code/DOM only (site is dark-only; no `prefers-color-scheme` rules). Competitor data: Simon Willison's site was read live; Zapier and Futurepedia/TAAFT blocked or were not opened, so those rows are from general knowledge and marked (K). `docs/COMPETITORS.md` already notes Futurepedia returns a Cloudflare 403.

## 1. Scorecard (what is already good)
- PageSpeed (pagespeed.web.dev, 2026-12-02): **Home** mobile 100/100/100/100, FCP 0.9 s, LCP 0.9 s, TBT 0, CLS 0 (desktop LCP 0.3 s). **Article** `/guides/what-are-tokens/` mobile 100 ×4, LCP 1.7 s, CLS 0. **Tool** `/tools/video-maker/` mobile Perf 96, A11y/BP/SEO 100, **CLS 0.126** (needs-improvement, >0.1), LCP 0.8 s. Only recurring audits: cache lifetimes (~4-5 KiB), legacy JS (~10 KiB, probably the Cloudflare beacon), forced reflow.
- 751 URLs in sitemap, 15 languages, hreflang complete (16 alternates + x-default), JSON-LD Article+FAQ+Breadcrumb on all 14 EN guides, per-article OG image, CSP/HSTS headers, RSS, offline page, no console errors on checked pages, no mixed-language text found on vi/ar/ja/de/pt/hi/th landing pages (0 English hits in main text), RTL `dir="rtl"` correct on /ar/.
- EN guides: 14, 1,550-2,190 words each, ≥3 figures, TOC, FAQ, sources, "last verified".

## 2. Findings

Severity: **P0** bug · **P1** high impact · **P2** polish. Effort S/M/L. Owner: `build` = site/build.py+static, `apps` = site/apps, `dash` = dashboard, `content` = site/content.

| # | Sev | Finding | Evidence | Eff | Owner |
|---|---|---|---|---|---|
| 1 | **P0** | **8 finished tools are not live.** `/apps/`, `/apps/ai-token-counter/`, `/vi/apps/` return 404; `apps/dist/` is not merged into `site/public/`. `/tools/` shows only video maker + a rough token estimator. Biggest traffic lever is sitting unshipped. | fetch `/apps/` → 404; `site/apps/dist/apps/*` exists; `docs/TOOLS-HUB.md` | S-M | build (merge dist into public, sitemap, nav, hreflang) + apps |
| 2 | **P0** | **robots.txt blocks GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot, Amazonbot, meta-externalagent** while the plan is to win AI-answer traffic and the site ships an llms.txt generator. Blocks citations in ChatGPT/Claude/Perplexity-style answers (Google-Extended only affects Gemini training, safe either way). Owner decision, but it contradicts the growth goal. | `/robots.txt` | S | build (owner decides policy) |
| 3 | P1 | **No `/llms.txt`** (404) though a generator tool exists; dogfood it. | `/llms.txt` 404 | S | build |
| 4 | P1 | **No share UI anywhere on articles/tools**: no Web Share, copy-link, X/LinkedIn/WhatsApp/Reddit/FB-share. Only 4/14 pages mention the word "share" in text. | DOM scan of `/guides/what-are-tokens/` (no share buttons; `Facebook` is a channel link) | M | build |
| 5 | P1 | **No newsletter / email capture / "follow" CTA**; no `/newsletter/`, no changelog, no Atom. Competitors (Simon Willison: Atom + newsletter + Tools + TILs in top nav) own the return-visit loop. | 404s for /newsletter/ /changelog/ /atom.xml; Simon nav | M | build + dash (free provider TBD, see §5) |
| 6 | P1 | **`/account/` is 404 on live** though `site/account/` code exists and localStorage keys `av2*` exist on origin (from admin). Account/login promised in the brief is not reachable; decide: ship or remove references. | `/account/` 404; `site/account/*.js` (47 KB, Firestore SDK from CDN `CFG.sdk`) | M | build + dash. CSP check: `script-src` has no gstatic, so SDK import from CDN would be **blocked by the public CSP** (admin has its own CSP) |
| 7 | P1 | **Service worker: cache-first for every `.js/.png/.svg/.webmanifest` and `/img/` URL, and `c.put` caches non-OK (404/500) responses**; trim logic evicts oldest 8th entry recursively (OK but unbounded fetch handlers re-run). Non-hashed `/tool.js`-style or `/img/og-*.png` updates stay stale until SW version bumps; navigations are network-first (good). | `/sw.js` (`respondWith(caches.match(r).then(m=>m||fetch…))`, no `x.ok` guard) | S | build |
| 8 | P1 | **Search UX**: `?q=token` works but the input is empty (not prefilled); index is only 30 docs (guides+resources, no tools/pages/tags); no suggestions, no keyboard shortcut (`/`), no "no results" help observed. | `/search/?q=token`: input value "", 6 results; `/search-index.json` 30 items | S-M | build |
| 9 | P1 | **Article metadata inconsistency**: JSON-LD `dateModified` = `datePublished` (2026-11-18) while the page says "Last verified 2026-12-02" → freshness signal lost. | `/guides/what-are-tokens/` JSON-LD vs byline | S | build |
| 10 | P1 | **Thin "channels" and `/guides/` hub pages**: `/channels/` has 24 words of text; no social proof anywhere (no subs, views, testimonials, "used by"). | word count scan | S-M | build + content |
| 11 | P1 | **Video-maker mobile CLS 0.126** (layout-shift culprit flagged by PSI). | PSI mobile `/tools/video-maker/` | S | video-maker owner (`site/tools/`) |
| 12 | P1 | **Tools have generic OG image** (`/img/og-default.png`), so link previews of tools look identical. Same for guides hub/topics. | `build_apps.py:74` | S | apps + build |
| 13 | P1 | **Sitewide nav has 84 internal links per article** (mega header+footer); weak topical hub linking: no "Next/Previous", no series path beyond "Start here" 3 guides; cross-language guide counts differ (EN 14, others 12-13). | link counts per article | M | build + content |
| 14 | P2 | `/guides/` hub: one image missing alt, home has 1 `<img>` w/o alt; 50 tap/click targets <24 px on an article (footer/tag chips) — below WCAG 2.2 target-size minimum for some. | DOM scan | S | build |
| 15 | P2 | **Dark-only theme**: no light mode, no `prefers-color-scheme`; some users (and print) prefer light; meta `theme-color` fixed. Contrast of body text is fine; two green "free download" surfaces use translucent green bg with green text/near-1:1 on my naive check (verify by eye). | style.css grep: 0 `prefers-color-scheme`, 2 `prefers-reduced-motion`, 1 `focus-visible` | M | build |
| 16 | P2 | Only 1 `:focus-visible` rule: check that every link/button/chip and the `<summary>` TOC shows a visible focus ring; add skip-link target verification. | style.css | S | build |
| 17 | P2 | `Install app` button visible at all times (also on desktop Chrome); no PWA update prompt; offline page exists but search/tools not cached offline. | home DOM + sw.js | S-M | build |
| 18 | P2 | No `humans.txt`, `/.well-known/` only security.txt (fine). Cache-Control `max-age=300` on all HTML is OK; static non-hashed `/img/*` 7 days; PSI wants longer cache on hashed assets (already immutable under `/assets/`). | headers fetch | S | build |
| 19 | P2 | Public `av2*` localStorage keys (`av2cache`, `av2ci`, `av2login`, `av2r2026-12-02`) appear in the public origin because admin lives on the same origin; if XSS ever lands on a public page it can read admin session cache. Consider moving admin to a subdomain or ensure no secrets in these keys. | `localStorage` keys on `/guides/what-are-tokens/` | M | dash + build |
| 20 | P2 | Firestore quota risk (admin): 7 `onSnapshot/getDocs` call sites, 7 `limit(` uses in 153 KB of dashboard JS; free tier = 50k reads/day. Verify listeners are detached on view change and demo data does not loop. Not measured live (admin needs login). | grep in `dashboard/js` | M | dash |
| 21 | P2 | Contact flow depends on `contact-api.aistepguide.com` / `*.workers.dev` (CSP allows). Not exercised (would send data). | firebase.json CSP | - | - |

**Not verified / needs owner or logged-in session:** admin UI behavior, contact form submit, account/login, real-device mobile layout, screen-reader pass, Core Web Vitals field data (PSI said "No Data": too little traffic).

## 3. Competitor comparison (what to copy, free)
| Site | Nav / search | Share & growth | Newsletter / feed | Tool UX | Freshness |
|---|---|---|---|---|---|
| Simon Willison (read live) | Search box, top nav About/Newsletter/TILs/Tools | Plain, no share widgets; Atom feed (`/atom/everything/`) is the growth engine | Newsletter link in nav | Dedicated Tools section (small single-purpose apps) | Daily posts, dated, tags |
| Futurepedia / There's An AI For That (K) | Category + search + filters, "new this week" | Upvote/save, per-tool pages, comparison pages | Email digest | n/a (directory) | "New today" feed |
| Zapier AI blog (K) | Search, hub pages per use case | Strong internal linking, "updated" labels | Newsletter + product CTA | Templates/zaps | Frequent "updated" |
| Anthropic docs (K) | Cmd-K search, versioned | "Copy page as markdown", llms.txt, per-page "ask Claude" | Changelog/release notes | Interactive prompt/console | Public changelog |
| Fireship (K) | Video-first | Memes, code-snippet cards, newsletter | Newsletter | n/a | Fast news cadence |

Takeaways for us: ship the tools (they are our "Tools" section), add Atom + newsletter + changelog, per-page "copy as markdown"/llms.txt, "updated" dates in schema, and a "new this week" strip fed by the news pipeline.

## 4. SEO review vs CONTENT-STANDARD
- Titles 47-60 chars, meta 130-152 chars: all within limits. One H1 per page. Canonical + hreflang correct. Article+FAQPage+Breadcrumb schema present. Sources lists present (≈7-14 external links per guide).
- **Variety rule**: EN guide titles now vary ("6 Myths", "Teardown", "Decision Tree", "Mini-Project"): good. Remaining risk: same skeleton (Key takeaways box → H2s → Go deeper → Key takeaways → FAQ → Sources) on all 14; "Key takeaways" appears twice per article (top box + bottom H2) — redundant, and checklist-like. Add `format:` badge visible on cards and vary the end-of-article module.
- **E-E-A-T gaps**: byline is "AI Step Guide editorial team" (no named author/reviewer, no author page, no Person schema, no `reviewedBy`). About page is 320 words. Add real author/reviewer line + methodology link (page "How we work" exists in footer). Show test evidence (screenshots/output) as the standard demands.
- **Topical authority gaps** (EN has only 14 guides on 5 topic hubs): no comparison/"vs" pages per model, no "AI glossary", no per-tool how-to (n8n, NotebookLM named on home but no guides in the 14 listed), no news section live on the site (news pipeline exists, site has none), no "prompt of the day".
- OG: per-article PNG exists; hubs/tools/topics use default.
- Sitemap: 751 URLs incl. `/search/` is noindex in robots but also listed? (robots blocks `/search/`; check sitemap excludes it).
- Orphan/internal links: 84 links per page mostly chrome; in-body contextual links exist ("Keep reading", related). Add topic hub intro text (topic pages exist: /topics/basics/ etc.).

## 5. Free growth / sharing features (ranked by impact/effort)
1. Ship the 8 tools with **URL-hash state** (already in `apps.js`) + "Copy result", "Copy link", "Share" (Web Share API with clipboard fallback); per-tool OG image generated at build time with Pillow (already used for article OGs).
2. **Share card generator** (Canvas, client-side): turns a tool result (token count, cost, price compare) into a 1200×630 PNG the user can download/share; zero server.
3. **Atom/RSS + newsletter**: Atom for all langs; newsletter via a free tier (Buttondown free ≤100 subs, or Cloudflare Worker + KV + weekly digest via MailChannels-style provider, check current free status before choosing) or Firestore email list + admin export; double opt-in; no PII in repo.
4. **`/llms.txt` + `/llms-full.txt` + "Copy page as Markdown"** on every guide (we already publish `.md` for resources).
5. **Public changelog `/changelog/`** generated from the verified-date fields; shows freshness, feeds RSS.
6. **Comparison pages** (`/compare/chatgpt-vs-claude/`, etc.) driven by `apps/data/models.json` (has verified dates + source URLs): high-intent SEO.
7. **Calculators** as landing pages: API cost per 1k requests, prompt caching ROI (exists), "will it fit in context" (exists).
8. **Prompt of the day** on home (static, rotated by build date from `calendar.json`), with copy button and share.
9. **Embeddable widgets** (iframe-able token counter/price table): requires relaxing `X-Frame-Options`/`frame-ancestors` only for `/embed/**` headers; includes backlink.
10. **Bookmarklet/PWA share-target**: share text to the token counter (`share_target` in manifest).
11. Community leaderboard: skip (needs backend, moderation, quota; revisit later).
12. Social proof: show YouTube sub counts as static numbers updated by a workflow (no live API call at runtime).

## 6. Reliability review
- SW: stale-asset and cached-error risks (finding 7). SW version hash now covers all files (QA fix), good; add `x.ok` guard, cap size by bytes, add `navigationPreload`.
- CSP: public pages disallow external script origins except Cloudflare; the **account SDK import from CDN will break under it** (finding 6). Tools are self-contained, fine. `connect-src` has `*.workers.dev` wildcard (broad; narrow to the real worker).
- localStorage: tools wrap URL state in try/catch (good); `tool.js` has no localStorage use; `av2*` keys belong to admin (finding 19).
- Race: SW `skipWaiting()+clients.claim()` with network-first navigations and cache-first JS can serve new HTML with old JS for one load; hash JS filenames or version query.
- Heavy JS: public pages ship only ~5 inline scripts and 1 beacon; no lag found. Video maker: 33 KB app + many `vm-i18n-*.js` per language (11 files); verify only the active language file loads.
- Admin: 153 KB dashboard JS, Firestore listeners (finding 20); needs a logged-in profile test with network tab.

## 7. Ranked top-20 backlog
| Rank | Item | Sev | Eff | Owner |
|---|---|---|---|---|
| 1 | Merge/deploy the 8 tools (`/apps/`, `/vi/apps/`), add to nav, tools hub, sitemap, hreflang | P0 | M | build + apps |
| 2 | Decide AI-bot policy in robots.txt; allow search/answer bots | P0 | S | build (owner) |
| 3 | `llms.txt` + "Copy as Markdown" per guide | P1 | S | build |
| 4 | Share bar on articles/tools (Web Share, copy link, X, LinkedIn, WhatsApp, Reddit, FB) | P1 | M | build |
| 5 | Per-tool + hub OG images | P1 | S | apps + build |
| 6 | Newsletter + Atom feed + signup block | P1 | M | build + dash |
| 7 | SW fixes (ok-guard, hashed JS, stale control) | P1 | S | build |
| 8 | Search: prefill `?q=`, index tools/pages, `/` shortcut, empty-state | P1 | S-M | build |
| 9 | `dateModified` = last verified in JSON-LD; visible "Updated" | P1 | S | build |
| 10 | Named author/reviewer + author page + Person schema | P1 | M | content + build |
| 11 | Comparison pages from `models.json` | P1 | M | apps + content |
| 12 | Share-card generator (Canvas) in token counter/price compare | P1 | M | apps |
| 13 | Video-maker CLS fix (reserve preview/canvas height) | P1 | S | video-maker owner |
| 14 | Resolve `/account/`: ship (CSP + Firestore rules) or remove | P1 | M | build + dash |
| 15 | Public `/changelog/` + "new this week" strip from news pipeline | P1 | M | build + content |
| 16 | Light theme + `prefers-color-scheme`, focus rings, target sizes, missing alts | P2 | M | build |
| 17 | Vary article skeleton: drop duplicate Key takeaways, format badge | P2 | M | content |
| 18 | Topic hub pages with intro text + learning paths; expand EN to n8n/NotebookLM guides | P1 | L | content |
| 19 | Prompt of the day + social-proof strip (static numbers) | P2 | S | build |
| 20 | Dashboard Firestore listener audit (detach, limits) + admin-origin isolation | P2 | M | dash |

## 8. Disjoint work packages (files owned; no overlaps)
- **WP-A Tools ship** (apps + minimal build hook): `site/apps/**` (build_apps.py, tools/, static/, i18n/, data/), plus a one-line merge step. Owns items 1, 5(tools part), 11, 12. Output goes to `site/apps/dist`; the `build` WP only copies it.
- **WP-B Site shell** (`site/build.py`, `site/static/style.css`, `site/strings*.json`, `site/public/sw.js` template inside build.py, `site/firebase.json`): items 2, 3, 4, 7, 8, 9, 14(remove/ship), 16, 19, 5(hubs). Single owner because build.py is monolithic (1,768 lines).
- **WP-C Content** (`site/content/**`, `site/taxonomy*.json`, `site/calendar*.json`): items 10, 17, 18; no code edits.
- **WP-D Growth infra** (new files only: `site/growth/` worker/scripts, `.github/workflows` for newsletter/feeds, `docs/`): item 6 backend, 15 generator inputs. Hands a data file to WP-B for rendering.
- **WP-E Dashboard** (`dashboard/**`, `firestore.rules*`, root `firebase.json` admin headers): items 20, admin isolation, newsletter list view.
- **WP-F Video maker** (`site/tools/video-maker/**`): item 13 only.
Order: WP-B first for headers/robots/SW (small), WP-A in parallel, WP-C/D/E/F independent. Conflicts only if two WPs touch `build.py`: forbid except WP-B.
