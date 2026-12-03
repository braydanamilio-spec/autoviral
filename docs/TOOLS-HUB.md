# TOOLS-HUB: free client-side AI tools for aistepguide.com (2026-12-02)

Owner of this doc and of `site/apps/`: session `free-tools`. `site/tools/` (video maker) belongs to `video-tool`; `site/build.py` belongs to `website`.
Rules kept: 100% free, client-side only (no server, no billing, no analytics, no data collection), original code, every price/limit cites an official URL + verified date, accessible; **BYOK (bring your own API key) is optional only (decision 2026-12-03):** every tool must work fully in the default no-key mode; a key field, where offered, shows an explicit consent notice saying which provider receives the text, stores the key in localStorage only (`apps:` prefix, never in the URL or share links) and calls the provider directly from the browser (CSP connect-src permitting); accessible, each page ~6 KB gzip HTML (+ ~4 KB shared CSS/JS, cached), EN + VI now, pt/de/fr hooks ready.

## 1. Research and ranking

### What the evidence shows (and what it does not)
Method: public web searches on 2026-12-02 (Product Hunt, Hacker News, dev.to, vendor tool pages) plus the competitor notes in `docs/COMPETITORS.md`. **Limit: I had no access to search-volume data (Google Trends, Ahrefs, Search Console are not available here), so "demand" below is inferred from how many independent free tools exist and are being launched, not from measured volumes. Re-rank with real Search Console data after the site is indexed.**

| Evidence found | What it tells us |
|---|---|
| Many free token counters / LLM cost calculators: Aiven, Inventive HQ, Trevor Fox, LLMKit, itoolverse, several dev.to launch posts ("token counter that works offline", "updated … every major 2026 model with real prices"), a Product Hunt "Context Budget Planner" | Strong, proven demand; also crowded. Differentiators we can win on: cited official prices + verified date, caching math, Vietnamese UI, honest "estimate" labelling (competitors admit counts are estimates for Claude/Gemini). |
| Many llms.txt generators on Product Hunt (llms-txt.io, Ahrefs, Geekflare, Fibr, Cited By AI, WordPress plugins) | Topical, "AI SEO" crowd; mostly URL-crawlers. A form-based generator + AI-crawler robots.txt in one page is cheap and fits publishers. |
| AI-crawler robots.txt generators (Fibr, XML Schemata, dirjournal, llmpulse) | Same audience; we add per-bot purpose and official source links. |
| Show HN "Codebase-md" creates CLAUDE.md / .cursorrules / AGENTS.md from a repo | Developers using AI coding tools want these files; a no-upload form generator is complementary. |
| Competitor channels in `docs/COMPETITORS.md` push model comparisons, "which AI to choose", free-tool workflows | Comparison/picker content matches current audience interest. |

### Scoring (traffic potential 1-5, effort 1-5 where 5 = easy, fit with our audience 1-5)
| # | Tool | Traffic | Effort | Fit | Total | Status |
|---|---|---|---|---|---|---|
| 1 | AI token counter + API cost calculator | 5 | 4 | 5 | 14 | **built** |
| 2 | AI model price comparison / picker | 5 | 4 | 5 | 14 | **built** |
| 3 | Prompt caching savings calculator | 4 | 4 | 5 | 13 | **built** |
| 4 | Context window checker ("will it fit?") | 4 | 5 | 5 | 14 | **built** |
| 5 | Prompt builder (role/task/format), EN+VI | 4 | 5 | 5 | 14 | **built** |
| 6 | CLAUDE.md / AGENTS.md generator | 3 | 5 | 4 | 12 | **built** |
| 7 | llms.txt + AI-crawler robots.txt generator | 4 | 4 | 3 | 11 | **built** |
| 8 | Prompt-injection checklist + prompt linter | 3 | 4 | 4 | 11 | **built** |
| 9 | MCP server config helper | 3 | 3 | 4 | 10 | **built 2026-12-03** `/apps/mcp-config-generator/` (Claude Code, Claude Desktop, VS Code, Gemini CLI, Codex; formats in `data/mcp-clients.json` with source + verified date; Cursor/Windsurf pending re-check) |
| 10 | Agent cost/latency estimator (loops x tokens) | 3 | 4 | 3 | 10 | **built 2026-12-03** `/apps/agent-cost-estimator/` (cost only; latency not estimated) + agent preset in #1 |
| 11 | JSON schema / structured-output checker | 3 | 3 | 3 | 9 | later (many incumbents) |
| 12 | Free-tier tracker for AI tools | 4 | 2 | 4 | 10 | later: goes stale fast; needs the news pipeline to keep sources fresh (see `docs/FREE-TIER.md`) |
| 13 | AI usage-limit/quota planner | 3 | 1 | 3 | 7 | skip: consumer plan limits are not published as stable numbers |
| 14 | "AI explained" interactive demos (tokenizer visual, temperature slider) | 3 | 2 | 5 | 10 | **built 2026-12-03** `/apps/tokenizer-visualizer/` (heuristic split, illustrative logits) |

Build order used: 1, 4, 3, 2 (all share the price data file), then 5, 6, 7, 8. Next: 9, 10 (+ add agent preset to #1), then 14.

## 2. The tools (URLs; EN at `/apps/...`, VI at `/vi/apps/...`; same slugs in both languages)

| Tool | URL slug | Related guides |
|---|---|---|
| Index | `/apps/` | n/a |
| AI Token Counter & Cost Calculator | `/apps/ai-token-counter/` | tokens, context, caching |
| Context Window Checker | `/apps/context-window-checker/` | context, tokens, rag |
| Prompt Caching Savings Calculator | `/apps/prompt-caching-calculator/` | caching, tokens, system-prompts |
| AI Model Price Comparison & Picker | `/apps/ai-model-price-compare/` | compare, tokens, context |
| Prompt Builder | `/apps/prompt-builder/` | prompts, system-prompts, hallucination |
| CLAUDE.md & AGENTS.md Generator | `/apps/claude-md-generator/` | claude-code, system-prompts, agents |
| llms.txt & AI Crawler robots.txt Generator | `/apps/llms-txt-robots-generator/` | system-prompts, safety, mcp |
| Prompt Injection Checklist & Linter | `/apps/prompt-injection-checklist/` | safety, system-prompts, agents |

Every page has: H1, intro, the tool (one primary action), How to use, "How it works and its limits", FAQ (+ FAQPage JSON-LD), SoftwareApplication + BreadcrumbList JSON-LD, related guides (resolved from `site/content/<lang>/articles/*.md` ids), "more free tools", privacy note, share link (state in the URL `#hash`, never sent to a server), copy and download buttons, example presets, hreflang EN<->VI, 44px touch targets, labelled inputs, `aria-live` results, keyboard reachable, `prefers-reduced-motion`.

### Honesty rules built in
- **Token counts are estimates.** No Claude or Gemini tokenizer can run locally as public code, so `AppKit.estimate()` (`static/apps.js`) is a documented rule of thumb (4 letters/token for English-like words, 3 digits/token, 1 per CJK char, 2.5 chars/token for accented words such as Vietnamese, 1-2 per symbol/emoji). The UI says "estimate", shows a deliberately wide *assumed* range (not measured error) and lets users type an exact count from the provider's API. If we later vendor an MIT/Apache tokenizer (for example tiktoken-compatible o200k) we can label OpenAI counts "exact"; not done now (needs license + size check).
- **Prices come from `data/models.json`** (USD per 1M tokens, standard tier, text): per provider `price_src`, `limits_src`, `cache_src`, `verified`; the page shows "Prices last verified: <date>" and links the sources. Long-context tiers (`long`) and scheduled changes (`sched`, for example Gemini 3.8 Flash doubling on 2027-01-01) are applied automatically by date.
- Prices were read from the providers' official pages on 2026-12-02 (Anthropic pricing + models + prompt-caching docs, OpenAI pricing + model pages, Google AI Studio pricing + model pages). None of those pages showed a "last updated" date, so `verified` is the date *we* read them. Mythos models (limited access), image/audio/embedding models and Gemini 4 Argon (same price as Carbon) are not listed; batch and fast-mode prices are not modelled.
- Crawler list (`data/crawlers.json`): tokens and purposes copied from OpenAI, Anthropic, Google, Perplexity, Apple, Meta and Common Crawl documentation (URL per row). robots.txt is described as advisory.

**Added 2026-12-02 (WP-A upgrade):**
- **Model comparison pages** from `data/models.json` (`compare.py`): hub `/apps/compare/` and 13 head-to-head pairs `/apps/compare/<a>-vs-<b>/` (EN+VI, 28 pages). Each has a spec table, two sample monthly workloads computed from list prices, price-tier notes (long-context / scheduled changes), "what this does not compare", FAQ + JSON-LD, source links and the verified date. To add a pair edit `PAIRS` in `compare.py`, then re-run `make_og.py`.
- **Share cards** (Canvas, 1200x630 PNG, never leaves the browser): buttons "Download share card" / "Copy card image" in the token counter and price compare (`AppKit.card/cardPng/cardCopy`).
- **OG images**: `static/og/*.png` (33 files: hub, compare hub and every tool in EN+VI, plus one per comparison pair). Regenerate with `python3 site/apps/make_og.py` (needs Pillow + macOS Arial; PNGs are committed so the build stays stdlib-only). Pages reference `/apps/assets/og/<name>.png` with width/height and `twitter:image`.
- **State**: URL hash wins; otherwise the last state is restored from `localStorage` (key `apps:<path>`, every access in try/catch, works with storage blocked). Token counter input is debounced.
- **Theme (2026-12-02):** `apps.css` is token-based (`--bg --s1 --s2 --bd --text --muted --acc` + `--inp --code --hbg --onacc --hov`); light = `:root[data-theme=light]`. The standalone page head carries the same boot script as build.py (right after `theme-color`); with the build hook the site header's `.themebtn` toggles it. Share-card PNGs stay dark by design. Light mode not yet eyeballed (browser preview unavailable).
- **Hub dashboard (`/apps/`, `/vi/apps/`):** build-time cards (category, one-liner, verified badge) + `hub/hub.js`: search (`/` to focus, accent-insensitive, synonyms from `meta.json -> lang.<l>.kw`), category chips (`meta.json -> cat`), favorites (star, `localStorage apps:fav`), "Continue" row (`apps:recent`, written by each tool page), filter in the URL hash, empty states. Light mode checked on standalone pages (desktop + 375 px, no horizontal scroll). `/tools/` is built by build.py: ask `website` to point it to `/apps/`.
- **Tests:** `node site/apps/tests/test_calc.cjs` (89 checks: plain cost, long-context and scheduled tiers, caching, agent loop, estimate/pieces, softmax, every model in models.json). Pure math lives in `AppKit.calc` (apps.js) so the tests and the tools share one implementation. CI hook needed: add `- { name: apps-calc, cmd: 'node site/apps/tests/test_calc.cjs', pip: '', apt: '' }` to the lint matrix in `.github/workflows/ci.yml` (owner of ci.yml).
- **Per-model `verified`** in `models.json` (shown as a column and in the CSV); `check_data.py` warns per model.

## 3. Files (all under `site/apps/`)
```
build_apps.py          generator (stdlib). build(out_dir, base, header_fn, footer_fn, ap, head_extra) -> list of built URLs
check_data.py          validates data/*.json; warns if a provider was verified > 14 days ago (exit 1 on errors)
data/models.json       prices/limits (source + verified per provider)
data/crawlers.json     AI crawler tokens + purpose + source
i18n/{en,vi}.json      shared UI strings for EN/VI
lang/<l>.json          one bundle per other language (13): common + compare + tools.<slug>.{lang,ui}; built only if `i18n_tool.py check <l>` passes
lang/_source.en.json   export of every EN string (`python3 i18n_tool.py export`); translate from this
static/apps.css|js     shared UI kit (dark neon tokens from site/static/style.css) and helpers (state in hash, copy, download, estimate, price tiers)
tools/<slug>/          body.html (markup with {{keys}}), tool.js, meta.json (per-language name/title/desc/intro/how/method/FAQ + UI strings + related guide ids)
dist/                  preview build (gitignored): python3 site/apps/build_apps.py --out site/apps/dist
```
Data is inlined into each page (no fetch, no CORS, works offline once loaded). `python3 site/apps/build_apps.py --inline --out <dir>` inlines CSS+JS too (used for file:// screenshots).

## 4. Data refresh procedure
Prices drift. Rule: re-verify at least every 14 days and always when a provider announces a model or price change.
1. `python3 site/apps/check_data.py` prints WARN for stale providers and scheduled prices that are now in effect.
2. Open the three official pages (links in `data/models.json -> providers`), copy changed numbers into `data/models.json`, set `providers.<id>.verified` and top-level `updated` to today. Add new models (fields: `id`, `p`, `n`, `in`, `out`, `cr`, optional `cw`/`cw1` (Anthropic cache writes), `min` (min cacheable tokens), `stor` (Gemini storage $/1M-token-hour), `ctx`, `max`, `long`, `sched`, `dep`). Never invent a number: if a page does not state it, leave the field out.
3. `python3 site/apps/check_data.py && python3 site/build.py` then the site SEO audit, deploy.
Automation (no secrets, free): a weekly GitHub Action (`.github/workflows/apps-data.yml`, owned by whoever owns workflows) that runs `check_data.py` and opens/updates an issue when it prints WARN, so the news pipeline or a human refreshes the JSON:
```yaml
name: apps-data-freshness
on: { schedule: [{ cron: "0 6 * * 1" }], workflow_dispatch: {} }
permissions: { contents: read, issues: write }
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 autoviral/site/apps/check_data.py --max-age 14 | tee out.txt || true
      - run: |
          if grep -q '^WARN\|^ERROR' out.txt; then
            gh issue create --title "AI tools data needs refresh" --body "$(cat out.txt)" || true
          fi
        env: { GH_TOKEN: "${{ github.token }}" }
```
The news pipeline (`docs/NEWS-PIPELINE.md`) already watches provider announcements: have it append "price/model change" items to that issue instead of editing JSON automatically (scraping prices unattended risks publishing wrong numbers).

## 5. Integration request for the `website` session (site/build.py)
1. **Build call.** In `build.py`, after the normal build:
   ```python
   sys.path.insert(0, str(HERE / "apps")); import build_apps
   built = build_apps.build(out_dir=str(PUBLIC), base=BASE_URL,
       header_fn=lambda lang, ui: header(lang, ALT_FOR_APPS, active="tools"),   # real site header/footer
       footer_fn=lambda lang, ui: footer(lang),
       head_extra='<link rel="stylesheet" href="/assets/%s">' % CSS_HASHED_NAME)  # optional: site CSS for the header/footer
   ```
   Output lands in `public/apps/**` and `public/vi/apps/**` (plus `public/apps/assets/apps.css|js`, `public/apps/sitemap-apps.xml`). `apps.css` is self-contained (same tokens), so the default header/footer also works if you skip the hooks.
2. **Nav / Tools index.** `/tools/` today = token estimator (+ video maker). Add "Free AI tools" cards linking `/apps/` and each tool (title + one-line from `meta.json -> lang.<l>.name/card`), and put a "Free AI tools" link in the header and footer "Explore" column in both languages. The `/apps/` index page already lists the cards if you prefer linking only to it.
3. **Sitemap.** Append the `<url>` entries from `public/apps/sitemap-apps.xml` into `sitemap.xml` (they already carry EN<->VI hreflang), then delete the fragment. `lastmod` = `data/models.json -> updated` for price pages.
4. **hreflang slugs.** Slugs are identical in EN and VI (`/apps/<slug>/` <-> `/vi/apps/<slug>/`); localized slugs are optional later. For pt/de/fr: add `i18n/<l>.json` + `meta.json -> lang.<l>` + `ui.<l>` and append the code to `LANGS`; until then those languages should link the EN tools (labelled "(EN)").
5. **Search index.** Add one entry per tool to `/search-index.json` (title, URL, description, group = Tools).
6. **SEO audit.** Treat `/apps/**` as tool pages: titles <= 60 and descriptions <= 155 already hold (checked); they are not articles, so exempt them from the 1200-word / 3-figure rules.
7. **Hosting headers.** `apps.css`/`apps.js` are not content-hashed: give `/apps/assets/**` a short cache (for example 1 day) or hash the filenames in your build; HTML as for other pages. Everything stays on Firebase Spark: no functions, no external requests.
8. **Privacy / AI-content pages.** Add one sentence to the Privacy policy (EN+VI): "Our tools under /apps/ run entirely in your browser. What you type is not sent to us. Share links keep settings in the URL fragment (after #), which browsers do not send to servers." (Each tool page already shows this note.)
9. **Related guides.** Each tool links 3 guides; please add a reciprocal "Try the tool" link from `what-are-tokens`, `context-window-explained`, `prompt-caching-explained`, `chatgpt-vs-claude-vs-gemini`, `write-better-prompts`, `claude-code-beginner-guide`, `system-prompts-explained`, `using-ai-safely` (and VI equivalents).

10. **Ship (updated).** `python3 site/apps/build_apps.py` writes a clean production build to `site/apps/dist/` (46 pages: `dist/apps/**`, `dist/vi/apps/**`, `dist/apps/assets/{apps.css,apps.js,og/*.png}`, `dist/apps/sitemap-apps.xml` with all comparison pages). Either call `build_apps.build(out_dir=PUBLIC, ...)` as in item 1 or copy `dist/apps` and `dist/vi` into `public/`. Largest page 30 KB. Also add the comparison hub (`/apps/compare/`) to the Tools nav/cards and search index.

## 6. Promotion ideas (free)
- **YouTube/Shorts hook per tool**: "Will your PDF fit in Claude? 10-second check" (context checker), "I cached a 20K-token prompt and paid 73% less" (caching calculator; numbers from the tool itself), "ChatGPT vs Claude vs Gemini: what 1M tokens costs today" (price compare). Pin the tool URL in the first line of the description of every video, in all 5 languages.
- **Facebook Reels / Page posts**: screen-record the tool with a preset; link in the first comment.
- **Communities where self-promotion is allowed** (check each rule first): r/ClaudeAI, r/LocalLLaMA, r/ChatGPT weekly "tools" threads, Show HN (client-side, no tracking, open data file is the angle), Product Hunt launch of the bundle, dev.to post "I built free token/cost tools; here is how the estimator works" (explain the heuristic honestly), Vietnamese groups (AI/dev communities on Facebook, Voz, Viblo).
- **Earned links**: each tool has a stable "Prices last verified" page; ask AI newsletters/blogs that quote prices to cite it. Offer the CSV download of the price table.
- **Cross-linking**: guides link to tools, tools link to guides, article end-cards "Try the calculator".
- **Freshness as a feature**: post a short "price changes this week" note each time `models.json` changes (news pipeline item) with link to the comparison.
- Do not buy traffic or backlinks. Add analytics only after the privacy policy is updated (Search Console is enough to start; use it to re-rank section 1).

## 7. Known limits / follow-ups
- **2026-12-02 upgrade, tested:** all 8 tools + the compare pages built for EN+VI; the browser smoke test (click every button/chip, no console errors, no `localStorage` crash under `data:` URLs) passed for token counter (VI), price compare, context checker, caching calculator, prompt builder, CLAUDE.md generator and llms.txt generator. The in-app browser then refused to open files (it also never opened the injection-checklist pages), so the injection checklist logic was tested in node (rules/regex) and the compare pages by a static check (46 pages: no unfilled `{{}}`, valid tag nesting, JSON-LD parses, one H1, internal links resolve, all <150 KB). Visual/mobile check of the compare pages and share-card PNG appearance is still open; do a pass on the deployed site.
- **All 15 languages are built (2026-12-03):** `/<l>/apps/...` for pt de fr es it ru ja ko hi id th tr ar (ar with dir=rtl), 390 pages, all in `sitemap-apps.xml`. Sample texts (prompt-injection examples, English token sample) stay English on purpose. OG images: one per page and language (390, `static/og/<key>-<lang>.png`), drawn by `og_render.swift` (macOS CoreText shapes Arabic/Hindi/Thai/CJK) from `make_og.py`; re-run on a Mac after price or copy changes. site/build.py must list these codes in APPS_LANGS so header/nav point to `/<l>/apps/`.
- **Per-tool layout variety** (Variety rule) is not done: tools share the card/kpi kit, only content differs.
- Pages were tested by loading the built pages in the in-app browser (desktop + 375 px mobile, no console errors, no horizontal scroll) and by checking the calculators' arithmetic by hand (for example caching example: 200 calls, 20K prefix, Sonnet 5.5 -> $9.00 without vs $2.40 with 90% hit rate). Share-link (`#hash`) restore could not be exercised in the preview (it renders pages as data: URLs); the code path is guarded with try/catch and should be smoke-tested on the deployed site. VI pages build with no missing strings but were not opened visually.
- Headless Chrome/local servers are blocked in the sandbox, so no automated screenshot pipeline exists yet.
- No OpenAI/Gemini caching modelling beyond the listed read prices and Gemini storage fee; the tool says so.
- Vietnamese copy was written by Claude: have a native speaker skim it before promoting.

## UX conventions (2026-12-03)
- Keyboard: `?` shortcuts dialog (button in each tool's badge row), `/` focuses the main input (hub: search), Ctrl/Cmd+Enter runs the tool's `.btn.primary`, Esc closes. Strings `kb_*` in common.
- Errors: any uncaught JS error shows one `role=alert` banner (`err_js`) above the tool; `<noscript>` note (`noscript`). Tool state stays in localStorage.
- Non-English pages open with the page-language sample (token counter `pre2_text`, tokenizer `ex2_text`).
- RTL: logical properties (`inset-inline-end`, `margin-inline-start`, `text-align:start`); `.note` border flips under `[dir=rtl]`. Arabic numbers use Latin digits (`ar-u-nu-latn`).
- Checked at 375 px: no horizontal overflow (MCP generator, price compare, tokenizer TH); contrast tokens >= 4.5:1 on all surfaces in dark; light mode uses the site tokens.
- Prices re-verified 2026-12-03 against the three official pages (all 26 match; the 2 Gemini preview rows keep 2026-12-02 because only a summary of that part of the page could be read).

## Dashboard (/apps/) — registry-driven (2026-12-03)
- `site/apps/registry.json` is the single list: id, cat, icon (Lucide key in `static/icons.json`, concept icons only, ISC licence in `static/LICENSE-lucide.txt`), tags, status (new/beta/popular), rank, added, est (seconds to result), offline, signup, optional href (cards for pages built elsewhere). It drives the dashboard, category pages, `TOOLS` (pages built), sitemap and OG list. **Add a tool = one registry entry + `tools/<id>/`.**
- Categories: tokens, models, prompt, agents, dev, safety, video ("Video & Muse"), create (empty = hidden); strings `d_cat_<id>` in every language. Each has a crawlable page `/<l>/apps/c/<cat>/` with CollectionPage + ItemList JSON-LD (the hub has the full ItemList).
- `dashboard.py` renders the layout server-side (sidebar with counts, command bar, cards); `hub/hub.js` adds fuzzy search (substring + in-order letters within a 2x window), filters (offline / no signup / new), sort (popular / newest / A–Z), grid/list toggle, pins (`apps:fav`), recently used (`apps:recent`), view prefs (`apps:dash`). All keys use the `apps:` prefix.
- Mobile (≤900 px): sidebar becomes a horizontal chip row. RTL checked (ar) at desktop and 375 px.
- Next waves: ⌘K palette + quick-open drawer (same-origin iframe `?embed=1`, sandboxed), continue-where-you-left-off snippets; chains between tools; PWA (versioned cache, never /admin/).
- **Language gating:** registry `"langs": ["en","vi"]` ships a tool only in those languages (pages, cards, hreflang, sitemap, OG); `i18n_tool.py check` ignores it for other bundles, so a new tool never knocks a language out. Tools in `tools/` without a registry entry are not built. Widen `langs` once `lang/<l>.json` has `tools.<id>` (send fragments to free-tools; do not edit lang/*.json or registry.json directly).
- **Wave 2 (2026-12-03):** Ctrl/⌘+K command palette on every /apps/ page (tools, categories, languages; index inlined as `#apps-idx`), quick-open drawer on the dashboard (`<dialog class="drw">`, iframe `?embed=1` with `sandbox="allow-scripts allow-same-origin allow-forms allow-downloads"`, `allow="clipboard-write"`; links inside the embed ask the parent to navigate via postMessage, origin-checked; 10 s timeout shows a "open full page" fallback; "Open full page" carries the tool's current #state). Embed mode hides header/footer/`.xhead`/`.xtra`. Frame protection: apps.js hides the page and breaks out if the parent is not same-origin (CSP `frame-ancestors 'self'` must come as an HTTP header from firebase.json: requested from website). "Continue where you left off": after the user changes an input, apps.js stores the first KPI + chosen model in `apps:snap`; the card shows it. Tools can call `AppKit.snap(text)` for a custom summary.

## Video & Muse tools (2026-12-03, session muse-video)
Category `video` ("Video & Muse"). All client-side, free, 15 languages (registry `langs` = all 15). Facts and sources: `tools/muse-model-compare/muse.json` (verified 2026-12-03, re-check every 14 days; after editing run `python3 site/apps/tools/muse-model-compare/embed.py` to re-embed it into both Muse body.html files). Tests: `node site/apps/tests/test_muse_video.cjs`.
| Tool | Slug | What is new / verifiable |
|---|---|---|
| Script to Video Studio | `/apps/script-to-video-studio/` | 5-step stepper (Script · Scenes · Voice · Preview · Export) with sticky preview + clickable timeline. Script: template (default, no network), copy-paste prompt for any chatbot incl. Muse in the Meta AI app, or "Optional: your own AI key" = Gemini `gemini-3.8-flash` via `generativelanguage.googleapis.com` (Generate disabled until the "sent directly from your browser to Google; we never see it" box is ticked; key in localStorage only if ticked, Forget key button; no analytics) → scenes ≤ 7 s, beat every ≤ 2.5 s on the spoken keyword (max gap ≤ 3 s, tested), icons (Lucide ISC), sourced bar charts, code panels, count-up stats, meaning-based ≤ 2-line karaoke captions, soft crossfades, slow push-in (no static frame), craft checks panel, MediaRecorder render (MP4 where supported, else WebM; 720p/1080p, 9:16/16:9), SRT + script JSON export. Voice: browser voice for preview/timing only (pages cannot record speechSynthesis), uploaded voice-over is muxed and the timeline is fitted to it. Mic recording impossible: site Permissions-Policy `microphone=()`. |
| Muse Model Compare | `/apps/muse-model-compare/` | every Muse model (Spark 1.3 + Contributor, Wonder, Ember incl. >200K tier, Glimmer, Spark Open) next to Claude/GPT/Gemini from `data/models.json`: monthly cost for a workload, context, open weights + licence links, family map (Image, Voice Transcribe, Code = product, Muse agent = app, Muse Video = not released). |
| Muse API Request Builder | `/apps/muse-api-request-builder/` | Meta Model API (`https://api.meta.ai/v1`) request for Responses / Chat Completions / Messages with the field names Meta documents per protocol, warnings for rejected values (max_output_tokens < 16, Messages temperature clamp, Contributor data use, no `max` effort on Contributor), curl/Python/Node/JSON, max cost per call. Server-side code only: Meta says keys must not be in browser code, so no tool calls api.meta.ai from the page. |
Corrections found while researching (do not repeat the old claims): "Muse Code" is a product, not a model; "Spark Open" is "Muse Spark Open" (Muse Model License, not Apache); Muse Glimmer is Apache 2.0; Muse Spark (Apr 2026) had only a private API preview, public API from Spark 1.1 (2026-07-09); Muse Ember exists (no dated Meta page; press says 2026-11-09).
Follow-ups: OG images for the 3 tools (`make_og.py` on a Mac); add Meta as a provider in `data/models.json` so the other cost tools include Muse; add `/apps/script-to-video-studio/` to `tests/lighthouserc.json`; CSP `connect-src` would need `https://api.openai.com`-style hosts before any other BYOK provider can be offered.

## AI connections (shared BYOK, 2026-12-03)
- One panel for all tools: gear button "Connections" in the /apps command bar, or Ctrl/⌘K → Actions → AI connections. Side sheet, site tokens only.
- Providers (`AppKit.keys.providers` in `static/apps.js`): gemini, anthropic (`anthropic-version: 2026-10-21` + `anthropic-dangerous-direct-browser-access`), openai (OpenAI-compatible: OpenAI or OpenRouter base URL), elevenlabs, pexels. CORS preflight from aistepguide.com verified for all five on 2026-12-03. Pixabay is not offered (key goes in the URL; error responses have no CORS). Muse only once Meta has an official, browser-callable API.
- Storage: localStorage `apps:keys` = `{"<id>": {"k": "...", "base"?: "...", "t": <last ok ms>}}`, written only after the consent box ("saved only in this browser; requests go directly to <host>") is ticked; "Forget key" removes it. Never in a URL, the share hash, `K.state`, snapshots or analytics. `fetch` uses `credentials: "omit"` and `referrerPolicy: "no-referrer"`.
- Tool API: `AppKit.keys.has(id)`, `.get(id)`, `.fetch(id, path, init)` (adds base URL + auth headers), `.test(id)` (cheapest authenticated GET), `.open(id?)`; event `apps:keys` on `window` when keys change (also across tabs and the drawer iframe via `storage`).
- "AI mode ✦": registry field `"ai": ["anthropic", "gemini"]` shows a badge on the dashboard card when one of those keys is saved. Tools must keep working without a key; AI mode is an extra button. First user: AI token counter (exact count via Anthropic `POST /v1/messages/count_tokens` or Gemini `models/{id}:countTokens`, result goes into the "exact tokens" field).
- CSP: `connect-src` must list each provider host (Gemini is covered by `*.googleapis.com`); requested from website for api.anthropic.com, api.openai.com, openrouter.ai, api.elevenlabs.io, api.pexels.com.

## Hook for the site "Listen" player (2026-12-03)
- Readable text on tool pages is marked `[data-listen]`, in reading order: `.xhead` (title and intro), then `.xtra` (how-to, method, FAQ). The tool UI itself and the chain bar `.nx` are not marked, so the player never reads form controls.
- Inside the quick-open drawer, pages run with `html.embed`. The player must not render there; the drawer is a modal side sheet in the top layer, so it already sits above a bottom player bar.
- The keys API is stable: `AppKit.keys.has/get/fetch/test/forget/open(id)`, ids `gemini|anthropic|openai|elevenlabs|pexels`, plus the window event `apps:keys`. `AppKit.ai` (run/count) builds on it.
