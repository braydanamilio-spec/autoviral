# TOOLS-HUB-PLAN: from a thin tools page to a free AI dashboard (strategy, 2026-12-02)

Author: strategist session (plan only; no site code touched). Implementers: `free-tools` (owns `site/apps/**`), `website` (owns `site/build.py`, shell, `site/firebase.json`), `video-tool` (owns `site/tools/**`).
Rules kept: 100% free tier, no keys in client, repo public, content must pass `docs/CONTENT-STANDARD.md` (incl. Variety rule), short plain story tone with an expert layer, no heavy local compute, nothing deployed or published by this plan.

---
## 0. One-screen summary

**Problem.** `https://aistepguide.com/vi/tools/` shows 2 cards (video maker + a rough token estimator). The 8 finished tools + 28 comparison pages exist in `site/apps/` but return **404 live** (`/apps/`, `/vi/apps/`, checked 2026-12-02 in Chrome). `/en/tools/` is also 404 (EN lives at `/tools/`). Users get no reason to return.

**Bet.** Turn the hub into a *dashboard people use weekly*: (1) "What do you want to do?" wizard, (2) a **verified price/limits tracker with a changelog** nobody else keeps in 15 languages, (3) tools that fix the pains users actually report: bill shock, picking a model, "almost right" answers, privacy, context rot, prompt quality. Everything runs in the browser, no API keys, works offline, shareable by URL.

**What wins vs the big players.** Futurepedia/TAAFT = directories (breadth, newsletters, "Mini tools" tab); Artificial Analysis = deep benchmarks + cost-per-task + Model Recommender; OpenRouter = live prices/filters/Cmd-K; LMArena = human-preference votes. None offers: privacy-first client-side utilities in the user's own language, a *personal* arena (blind-compare YOUR outputs), PII redaction for VN/BR/DE/FR formats, bill-shock simulators with retry/agent loops, and a price tracker with verified dates + diffs. That is the niche.

**Top 6 to build first (Phase 1):** Hub dashboard + core kit, Price & Limits Tracker (changelog), Model Picker wizard, Privacy Redactor, Prompt Doctor, Plan-vs-API calculator. Then Phase 2: Hallucination Check Kit, Personal Arena, Context Health + Handoff, JSON Fixer, Agent Cost Simulator, Free-Tier Finder, Recipes, Playbooks, Tokenizer Visualizer. Phase 3: Agent Spec Canvas, Eval Set Builder, API Snippet Builder, Cost Log, Learning Path, embeds, 15-language rollout.

**Hard decisions for the owner (section 9):** URL scheme (`/tools/<slug>/` everywhere instead of `/apps/`), robots policy for AI bots, newsletter provider.

**Evidence honesty.** Search was done with a US-only web search tool; no Reddit/YouTube-comment/Trends data was retrievable (search returned dev.to, Product Hunt, vendor blogs, surveys). Pain points below are therefore backed by surveys + developer posts, not by search-volume. Rank must be re-checked with Search Console after launch. Futurepedia, Toolify, Product Hunt, Vercel/Linear/PostHog dashboards and PromptHero were *not* opened (blocked or not reached): rows marked (K) are general knowledge or secondary sources.

Stitch designs: section 4 (project `4717740549490644010`).

---
## 1. Audit of today's state

### 1.1 Live site (Chrome, 2026-12-02)
| URL | Result | Meaning |
|---|---|---|
| `/vi/tools/` | 200; H1 "Công cụ AI miễn phí", **2 cards** (video maker, token estimate) + an inline estimator with a black textarea | Thin; no search, no categories, no reason to return |
| `/tools/` (EN) | 200, 69 links | same thin page |
| `/en/tools/` | **404** | EN is unprefixed; any link to `/en/` breaks |
| `/apps/`, `/vi/apps/`, `/apps/compare/`, `/vi/apps/ai-token-counter/` | **404** | 8 tools + 28 compare pages never merged into `public/` (SITE-UPGRADE-PLAN finding 1) |
| `/llms.txt` | 200 (7.6 KB) | fixed since the audit |
| `/robots.txt` | blocks GPTBot, CCBot, ClaudeBot, anthropic-ai, Google-Extended, Applebot-Extended, meta-externalagent... | contradicts the "get cited by AI answers" goal; owner decision (section 9) |

### 1.2 Built but unshipped (`site/apps/`, read from disk)
- 8 tools: token counter + cost, context checker, caching calculator, model price compare/picker, prompt builder, CLAUDE.md/AGENTS.md generator, llms.txt + robots generator, injection checklist/linter. 28 comparison pages (hub + 13 pairs x EN/VI). Data in `data/models.json` (26 models, per-provider `price_src`/`verified`). Total JS/CSS tiny (apps.js 7 KB, apps.css 6.5 KB, tool.js 2-4.5 KB each) - **performance headroom is large**.
- Only EN + VI i18n. Same card/kpi layout for all tools (Variety rule open).
- State: URL hash + localStorage per path (`apps:<path>`). No shared store, no favorites, no history, no cross-tool handoff.

### 1.3 UX friction and missing value (ranked)
1. **Invisible** - the work is not live. (P0)
2. **No navigation model** - no categories, search, filters, "new", "recent".
3. **No task entry** - users arrive with a problem ("how much will this cost me?"), not a tool name.
4. **Tools are islands** - no handoff (token count -> price compare -> caching), no saved sessions, no collections.
5. **No reason to come back** - no changelog, no "what changed this week", no personal state.
6. **Share is weak** - hash links exist; share cards exist in 2 tools only; no OG per state.
7. **Trust gaps** - estimates labelled, but no exact tokenizers; no "verified N days ago" badge with color.
8. **15 languages** - only EN/VI exist; other languages fall to EN with no label.
9. **Dark-only**, one focus-visible rule site-wide (audit findings 15/16).

---
## 2. Benchmark: what to copy for free, what to avoid

Method: opened artificialanalysis.ai, openrouter.ai/models, theresanaiforthat.com in Chrome (2026-12-02) and read search results for the rest. (K) = not opened.

| Site | What brings users back / gets shared / bookmarked | Copy for free | Avoid |
|---|---|---|---|
| **Artificial Analysis** (opened) | Independent index + **Cost per Task** ("weighted average cost per task", so verbose reasoning models show their true cost), **Time per Task**, public **Changelog** with dated entries ("New language model evaluation . 1 Dec"), **Model Recommender** ("optimize your priorities across intelligence, speed, cost"), **MicroEvals / Optima** (build your own benchmark), Cmd-K, email "get notified about new articles", methodology page. Source: https://artificialanalysis.ai/ , https://artificialanalysis.ai/methodology | Cost-per-task idea (our Agent Cost Simulator), dated changelog, priority-slider recommender (our Model Picker), "build your own benchmark" (our Personal Arena + Eval Set Builder), visible methodology | Do not copy their scores or charts (their data/terms); link out. We cannot match lab evals; own the *user-side* layer |
| **OpenRouter models** (opened) | Huge filterable list (modalities, context length, prompt/output pricing, series, **zero data retention**, tool calling, throughput), **Pinned** models, **Compare** button, Cmd-K, "Newest" sort, table/list toggle. https://openrouter.ai/models | Filters as URL state, pinned = favorites, compare tray, privacy filter (ZDR) as a *column* in our tracker (only if the provider page states it) | Live prices from their API (not our data; ToS). Popularity ranks measure usage not quality (their own note, per secondary source) |
| **There's An AI For That** (opened) | Task-first taxonomy (**Tasks** 2,203), **Mini tools** tab, **Leaderboard**, **Collections**, Map, "live updating" counters, newsletter (claims 2.5M+ subscribers - their own claim), Cmd-K, save/follow with update alerts. https://theresanaiforthat.com/ | Task-first entry ("what do you want to do?"), Collections, "new today" strip, save/follow | Ads/sponsored slots, scraped listings, vanity counters |
| **Futurepedia / Toolify** (K, secondary only: poweredbyai.app/alternatives/futurepedia, thedailyworkflow.com/compare/futurepedia-vs-toolify) | Futurepedia: editor-curated categories + newsletter. Toolify: traffic/revenue estimates (third-party, reportedly inaccurate) | Curation voice; "why we picked it" notes | Traffic estimates; thin AI-written listings |
| **Product Hunt** (K) | Daily launches, upvotes, maker comments, collections; one PH thread titled "what's the most you've ever been surprised by an LLM API bill" shows the pain (https://www.producthunt.com/p/calcis/what-s-the-most-you-ve-ever-been-surprised-by-an-llm-api-bill) | Launch our tools there with a story; "daily pick" format | Gamified vote rings |
| **LMArena** (secondary: https://news.lmarena.ai/hello-from-lmarena , https://lmsys.org/blog/2024-08-28-style-control) | Blind side-by-side voting, Elo-like ranking, **style control** (separate substance from formatting), side-by-side mode where you pick models | **Blind compare of your own outputs** locally with your own Elo; style-control idea as "length-normalised" scoring | Pretending our local votes are a public leaderboard |
| **Simon Willison tools + llm-prices** (https://simonwillison.net/2025/Mar/13/tools-colophon/ , https://simonwillison.net/2025/May/7/llm-prices/) | 78+ tiny single-purpose HTML tools with a **colophon** (how each was built, commits); llm-prices graduated to its own domain, pricing as JSON | Colophon page ("how this tool was built and tested"), JSON export of our data, tiny tools | His data licensing is unverified here: do not reuse his JSON without checking its license |
| **Regex101 / client-side tools** (https://docs.regex101.com , https://dev.to/orthogonalinfo/i-built-a-regex-tester-because-regex101-sends-your-data-to-a-server-31cb) | **Permalink for every state**; "explain what this does"; library. Competitors win on *privacy*: share = base64 in URL fragment, nothing uploaded | Permalink-per-state (we have it), explain-mode, "nothing leaves your browser" badge as a feature | Public saved libraries (privacy leak) |
| **n8n / Zapier templates** (https://docs.n8n.io/workflows/templates) | Template browser by app/role/use case, in-editor templates, **import by copying JSON** (paste on canvas) | Playbooks = copy-paste artifacts, filter by role/use-case; optional n8n JSON export later | Unverified community templates; our playbooks must be tested |
| **Hugging Face Spaces / PromptBase / PromptHero** (K via search) | Spaces: likes, trending, iframe embed. PromptBase: paid prompts. PromptHero: free discovery | Embed iframes (with backlink) in Phase 3; "tested on <model> <date>" on every recipe | Paid marketplace; pasting prompts without testing |
| **Vercel / PostHog / Linear dashboards** (K) | Left nav, Cmd-K command menu, keyboard shortcuts, empty states with next action, dark/light, compact density. PostHog handbook: tools as SEO (https://posthog.com/handbook/content-and-docs/seo-guide ; strategy overview https://ahrefs.com/blog/the-free-tools-seo-strategy/) | The whole interaction grammar (sidebar, Cmd-K, `?` shortcut sheet, empty states) | Heavy SPA frameworks (we ship tiny static JS) |

**Synthesis - why people come back:** (a) a living, dated feed (changelogs, "new today"), (b) personal state (favorites, history, saved sessions), (c) a job-to-be-done they have monthly (budget, model choice), (d) social proof via shareable results. We can do all four with static files + localStorage.

---
## 3. Real user pain points (with evidence)

Language coverage: EN/dev (strong), pt-BR (articles only), de (surveys), fr (surveys), vi (thin). No Reddit threads were retrievable; evidence is surveys, developer posts, news. Treat as indicative.

| # | Pain | Evidence (URL) | Tool that answers it |
|---|---|---|---|
| 1 | **Bill shock / hidden cost** (retry loops, input vs output split, free tier silently rolls into paid) | https://dev.to/kimbeomgyu/7-things-i-learned-trying-to-stop-llm-api-bills-from-silently-exploding-3h0i ; https://dev.to/godnick/what-happened-when-i-got-a-surprise-80-claude-bill-5d83 ; https://www.digitalocean.com/community/tutorials/why-is-my-llm-bill-so-high ; https://www.cloudzero.com/blog/llm-api-pricing/ | Agent Cost Simulator, Plan-vs-API, Cost Log |
| 2 | **Cheapest per token is not cheapest per task** | https://www.cloudzero.com/blog/llm-api-pricing-comparison/ ; Artificial Analysis cost-per-task (https://artificialanalysis.ai/) | Agent Cost Simulator (retry multiplier), Model Picker |
| 3 | **Which model/plan?** (pt-BR: "qual IA assinar", free limits undisclosed; ~$20 plans; free-tier limits vague) | https://canaltech.com.br/inteligencia-artificial/por-quanto-tempo-voce-consegue-usar-as-ias-de-graca/ ; https://www.hashtagtreinamentos.com/qual-a-melhor-ia ; https://codecapital.substack.com/p/como-escolher-qual-ia-utilizar-sem-perder-a-sanidade | Model Picker wizard, Free-Tier Finder, Plan-vs-API |
| 4 | **"Almost right" answers / distrust** (66% cite almost-right; 46% distrust accuracy, SO 2025) | https://stackoverflow.blog/2025/07/29/developers-remain-willing-but-reluctant-to-use-ai-the-2025-developer-survey-results-are-here/ ; https://venturebeat.com/ai/stack-overflow-data-reveals-the-hidden-productivity-tax-of-almost-right-ai-code | Hallucination Check Kit, Personal Arena |
| 5 | **Privacy / DSGVO / shadow AI** (90% worried, 68% DE chatbot users shared a sensitive topic, per vendor/reader surveys; Bitkom 21% trained) | https://www.malwarebytes.com/de/blog/privacy/2026/03/90-of-people-dont-trust-ai-with-their-data ; https://borncity.com/news/ki-integration-in-deutschland-zwischen-euphorie-und-schattennutzung/ ; https://www.computerwoche.de/article/4212287/dsgvo-konforme-ki-workflows-in-der-praxis-umsetzen.html | Privacy Redactor, injection checklist |
| 6 | **Context rot / long chats get dumber; limits interrupt work** | https://www.producttalk.org/context-rot/ ; https://dev.to/amitba/claude-code-context-window-rot-why-sessions-get-dumber-and-how-to-fix-it-50ni ; https://www.oreilly.com/radar/so-long-and-thanks-for-all-the-context/ ; vi: https://quantrimang.com/han-che-claude-can-cai-thien-210077 | Context Health + Handoff generator |
| 7 | **Prompt writing / training gap** (fr: 27% need training, 22% privacy/trust, ClickUp vendor survey of 30k; vi: "context beats magic phrases") | https://clickup.com/fr-FR/blog/424848/sondage-sur-lutilisation-de-lia ; https://viblo.asia/p/viet-prompt-cho-ai-ngu-canh-quan-trong-hon-cau-than-chu-OXLA01xxJGr | Prompt Doctor, Recipes, Learning Path |
| 8 | **Reliability for students / verification** (vi: ChatGPT widely used, trust limits, advice to cross-check) | https://qldh.hueuni.edu.vn/data/2024/5/5__33_HTQG_2024__NGUYEN_DANG_NHAT.pdf | Hallucination Check Kit |
| 9 | **Automation/workflow building**: people copy templates (n8n JSON paste) | https://docs.n8n.io/workflows/templates | Playbooks (+ optional n8n export) |
| 10 | **Broken structured output** (agents/JSON) - inferred from tool ecosystem; no direct URL retrieved | (inference; validate with Search Console / user feedback) | JSON Fixer |

Not evidenced (do not claim): any Vietnamese quantitative survey on prompt pain; Reddit sentiment; search volumes.

---
## 4. Dashboard design

### 4.1 Information architecture
Left nav (collapses to bottom tab bar on mobile):
- **Bắt đầu / Start**: Home, "What do you want to do?" wizard
- **Chi phí / Cost**: Token counter, Price tracker, Compare, Caching, Plan-vs-API, Agent Cost Simulator, Free-Tier Finder
- **Prompt**: Doctor, Builder, Recipes, Eval Set
- **An toàn / Safety**: Redactor, Hallucination Kit, Injection checklist
- **Ngữ cảnh / Context**: Context checker, Context Health + Handoff, Tokenizer viz
- **Quy trình / Workflows**: Playbooks (collections), Agent Spec, CLAUDE.md, llms.txt
- **Của tôi / Mine**: Favorites, Recent, Saved sessions, Cost log (all local)
- Footer: theme (auto/dark/light), language, shortcuts `?`, "Privacy: nothing leaves your browser".

### 4.2 Hub page behaviour
- **Search**: `/` focuses; **Cmd/Ctrl-K** opens command palette (tools, collections, glossary, actions "toggle theme", "open favorites"). Index = one `tools.index.json` (<= 30 KB per language), fuzzy by name + synonyms + task phrases ("tôi bị tính phí quá nhiều"). Results show category + one-line.
- **Task wizard** ("Bạn muốn làm gì?"): 6-8 intents -> 1-2 follow-up questions -> 1 recommended tool + 2 alternatives, preset state in the URL. Rule-based JSON decision tree (no LLM).
- **Cards**: name, one-line problem it solves, badges (Offline, No API key, Verified <date>), star (favorite), **Run now** (opens with a preset) and a **live mini-preview** computed at *build time* (static numbers, no layout shift) and refreshed on hover/visibility only if cheap.
- **Continue** row = last 6 sessions (tool + state thumbnail + "resume").
- **Today strip** = tracker diffs ("Gemini X price changed - verified 2026-12-02") linking to changelog; empty if none (never fake news).
- **Collections** = Playbooks; progress ticks saved locally.
- **Compare tray** (bottom bar, max 3 models or 3 outputs): add from any tool; "Compare now" -> compare page or Personal Arena.
- **Share**: every tool has `Copy link` (URL fragment state), `Share card PNG` (Canvas), `Copy as Markdown`; OG image per tool (static) - state is never in OG.
- **Onboarding**: first visit 3-step coach marks (search `/`, wizard, favorites) - dismissible, stored; **empty states** with a next action ("No favorites yet - star a tool").
- **Keyboard**: `/` search, `Cmd-K` palette, `g h` home, `g f` favorites, `f` favorite current, `c` copy link, `s` share card, `t` theme, `?` shortcut sheet. All discoverable via `?`; no shortcut fires inside inputs.
- **A11y**: WCAG 2.2 AA; 44px targets; visible focus ring (single global style); roles for palette (`dialog`, `listbox`); `aria-live` results; reduced motion; contrast >= 4.5:1 in both themes; screen-reader labels per language.
- **Mobile-first**: 390 px design; bottom tab bar; palette becomes full-screen sheet; cards 1-col; tables get card-mode.
- **Theme**: `prefers-color-scheme` + manual toggle; tokens as CSS variables; no flash (inline 200-byte boot script is *not* allowed by CSP - use `color-scheme` meta + class set by first external script, accept 1 frame; or `<link>`ed critical CSS with both schemes, so no JS needed for auto).

### 4.3 Stitch screens (Google Stitch MCP, project `4717740549490644010`, design system `assets/16425213471224348840` "AISG Tools Hub")
**Status (honest):** Stitch generation kept returning "operation timed out" (8 calls: desktop hub, mobile hub, tool page, tool page retry, mobile retry x2). `list_screens` stays empty, but the project thumbnail updated, so **one desktop hub screen was rendered**; its screen id could not be retrieved. Saved image: `docs/tools-hub-designs/stitch-thumbnail-latest.png`. Open the project at https://stitch.withgoogle.com/projects/4717740549490644010 to see/export what landed.
**NOT produced:** mobile hub, tool-page template, wizard, compare tray, collection page. Re-run these prompts later (one at a time, wait 2-3 min each; do not retry in parallel):
1. Mobile hub 390 px: sticky search, category chips, hero "Bạn muốn làm gì?" with 4 intent buttons, "Tiếp tục" carousel, tool cards with mini preview, amber verified strip, bottom tab bar (Khám phá, Của tôi, So sánh, Quy trình).
2. Tool page template (Privacy Redactor): breadcrumb, favorite star, badges, two-pane input/output, action row (copy, restore, share card, add to compare), tabs (how-to, limits, FAQ, sources), related tools.
3. Wizard: step 1 of 3 "Bạn muốn làm gì?" big choice cards, progress dots, result screen with 1 recommended + 2 alternatives and monthly cost.
4. Compare tray: bottom bar with 3 chips and "So sánh ngay", expanded sheet with spec table.
5. Collection/playbook page: steps with checkboxes, time estimate, linked tools, "verify it worked", copy as Markdown.

**Review of the desktop screen that landed (use as inspiration only):** good - left nav groups match 4.1, search with `/` and `⌘K` hints, compare tray button, intent chips, "Tiếp tục" cards, amber verified strip, card grid with badges + mini previews + star + "Chạy ngay", playbooks column, "100% free, client-side" banner. **Fix before implementing:** broken logo image; invented model names (GPT-4o, Claude 3.5 Sonnet, Gemini 1.5: must use real `models.json` data); claims "BPE exact / tiktoken" (we label estimates); "Discord/GitHub" box and "BETA/v2.4" chip are invented; mono labels overused and some truncated text ("Chọn mô hình phù ..."); sidebar ends mid-page (make it sticky full height); add the light theme twin and an empty state.

---
## 5. New tools and features (22), ranked

Scoring: Impact (1-5), Effort (5 = easy), Uniqueness (1-5), total /15. Every tool: client-side, no API key, works offline after first load, data from our own JSON, i18n via per-tool strings.

| Rank | Tool | Imp | Eff | Uniq | Total | Phase |
|---|---|---|---|---|---|---|
| 1 | Price & Limits Tracker + Changelog | 5 | 4 | 4 | 13 | 1 |
| 2 | Model Picker wizard | 5 | 4 | 3 | 12 | 1 |
| 3 | Privacy Redactor (VN/BR/DE/FR formats) | 5 | 4 | 4 | 13 | 1 |
| 4 | Prompt Doctor | 4 | 4 | 3 | 11 | 1 |
| 5 | Plan-vs-API break-even | 4 | 4 | 3 | 11 | 1 |
| 6 | Agent Cost Simulator | 5 | 3 | 4 | 12 | 2 |
| 7 | Hallucination Check Kit | 5 | 3 | 5 | 13 | 2 |
| 8 | Personal Arena (blind compare your outputs) | 4 | 3 | 5 | 12 | 2 |
| 9 | Context Health + Handoff generator | 4 | 4 | 4 | 12 | 2 |
| 10 | JSON Fixer & schema check | 3 | 4 | 3 | 10 | 2 |
| 11 | Free-Tier Finder | 4 | 3 | 3 | 10 | 2 |
| 12 | Recipes (tested prompt templates, variables) | 4 | 3 | 3 | 10 | 2 |
| 13 | Playbooks / Collections (workflow chains) | 4 | 3 | 4 | 11 | 2 |
| 14 | Tokenizer Visualizer (exact for OpenAI if license ok) | 3 | 3 | 3 | 9 | 2 |
| 15 | Agent Spec Canvas | 3 | 3 | 4 | 10 | 3 |
| 16 | Eval Set Builder | 3 | 3 | 4 | 10 | 3 |
| 17 | API Snippet Builder (curl/JS/Python, verified params) | 3 | 3 | 3 | 9 | 3 |
| 18 | Cost Log (local CSV import, budget alert) | 4 | 2 | 4 | 10 | 3 |
| 19 | Learning Path generator (role quiz -> 7-day plan) | 3 | 4 | 3 | 10 | 3 |
| 20 | Embeds (price table, token counter) + Web Share target | 3 | 3 | 3 | 9 | 3 |
| 21 | Sampling playground (temperature/top-p toy demo) | 2 | 4 | 3 | 9 | 3 |
| 22 | Private mini-chat in browser (WebLLM) - **spike only, opt-in** | 2 | 1 | 3 | 6 | 3 spike |

### 5.1 Specs (problem / why now / free tech / data+license / differentiation / SEO / share / risk)

**1. Price & Limits Tracker + Changelog** - *Problem:* prices and limits change monthly; users cannot tell if a number is current (pain 1-3). *Why now:* models.json already holds 26 models with source+verified; Gemini scheduled price change (2027-01-01) proves drift. *Tech:* extend `data/models.json` with `history[]` (date, field, old, new, source URL); page renders table with sort/filter in URL state, "verified N days ago" colored chip (green <=7d, amber <=14d, red >14d), diff list, CSV/JSON download, Atom feed generated at build. Weekly check via GitHub Action (already specified in TOOLS-HUB.md section 4). No scraping unattended: human/agent updates JSON after reading official pages. *Data:* official provider pricing pages (facts; cite URL + date). Never copy AA/OpenRouter numbers. *Diff:* diffs + verified date + 15 languages + CSV. *SEO:* "gpt price per million tokens", per-model pages, "price changes this week". *Share:* card "Price changes this week". *Risk:* staleness -> enforced red chip + build warning; wrong number -> second-source check rule for any >20% change.

**2. Model Picker wizard** - *Problem:* "which model/plan for my task, budget, privacy?" (pain 3). *Tech:* 5 questions (task, volume, budget, need long context/vision/tools, privacy sensitivity) -> weighted score over our own fields (price, ctx, features, ZDR/data-use flags *only if documented*) -> top 3 with plain "why" and monthly cost estimate; sliders for priorities (like AA Recommender idea, our own formula, published). URL state. *Data:* models.json; quality tiers are **our editorial rating with stated rubric + date**, not copied benchmark scores; link to AA/LMArena for evidence. *Diff:* transparent formula, price math, localized. *SEO:* "which AI should I use for X" per task pages (generated from decision tree leaves). *Share:* result card. *Risk:* editorial bias -> show formula, allow weight edit, disclose no affiliate.

**3. Privacy Redactor** - *Problem:* people paste personal data into chatbots (pain 5). *Tech:* local regex + checksum detectors: email, phone (VN/BR/DE/FR/US), CPF/CNPJ (BR), VN CCCD, DE Steuer-ID/IBAN, FR NIR, credit card (Luhn), API-key patterns, IPs, JWTs; replace with `[EMAIL_1]`; **reversible local map** (kept only in memory, optional download) so you can restore the AI's answer; Web Worker for >100 KB. *Data:* none; format specs from public standards (cite). *Diff:* localized national IDs, restore step, no upload (regex101 lesson). *SEO:* "remove personal data before ChatGPT", "DSGVO KI prompt anonymisieren". *Share:* "I redacted N items" card (no content). *Risk:* false sense of safety -> honest banner "heuristics, not a guarantee; names not detected without a list"; never log.

**4. Prompt Doctor** - *Problem:* vague prompts (pain 7). *Tech:* rule-based linter (role/goal/context/format/constraints/examples/ambiguity/injection patterns, length), 0-100 score with reasons, one-click "add missing block" scaffolds, before/after diff, language-aware (vi/pt/de/fr rules). *Data:* our rules, sourced to vendor prompting docs (Anthropic/OpenAI/Google, cited). *Diff:* explains *why*; works offline; no LLM call. *SEO:* "prompt checker/improver". *Share:* before/after card. *Risk:* rules feel generic -> Variety rule: rule set tied to task type (email, code, summary, analysis).

**5. Plan-vs-API break-even** - *Problem:* $20 plan or API? (pain 3). *Tech:* inputs: messages/day, avg size, model -> API monthly cost vs plan price (plans from official pages, verified date) -> break-even line chart (canvas) and "limits unknown" flag when the provider does not publish limits (honest, per canaltech finding). *Risk:* plan limits unpublished -> show range + warning, never invent.

**6. Agent Cost Simulator** - *Problem:* loops, retries, tool calls multiply bills (pain 1-2). *Tech:* steps x (input grows each turn) with cache hit %, retry rate, tool output size, max-iterations stop; Monte-Carlo-free closed form + worst-case "runaway" bar; presets "Claude Code session", "RAG chatbot", "n8n AI agent". *Data:* models.json. *Diff:* cost per *task* not per token (AA idea, user-side). *SEO:* "claude code cost", "agent loop cost". *Share:* card. *Risk:* model of context growth is an assumption -> state it.

**7. Hallucination Check Kit** - *Problem:* "almost right" answers (pain 4, 8). *Tech:* paste AI answer -> extract checkable claims (numbers, dates, names, quotes, URLs, citations) with regex/heuristics -> generates a verification worksheet (what to search, source type to prefer, tick boxes), flags high-risk patterns (precise stats without source, fake-looking citations, DOI format check, URL syntax check, "as of" dates). No network. Risk score explained. *Diff:* nobody ships a client-side claim worksheet; teaches verification habit. *Share:* "checked N of M claims" card. *Risk:* cannot judge truth -> says so; never labels content "true/false".

**8. Personal Arena** - *Problem:* "which output is better?" without a leaderboard that fits my task (pain 4). *Tech:* paste 2-4 outputs (or import from tray) -> blind shuffled view -> pick winner / rate by own rubric -> local Elo per model label, length-normalised toggle (style-control idea), export CSV. *Diff:* LMArena-style experience for *your* prompts, private. *Risk:* tiny samples -> show confidence note.

**9. Context Health + Handoff** - *Problem:* long chats degrade (pain 6). *Tech:* paste chat or give turn count/tokens -> % of window used per model, "rot risk" band with our documented heuristics (cite O'Reilly/ProductTalk as explanation, not as measurement), generates a **handoff prompt** (summary skeleton: goal, decisions, open issues, files) and a "restart checklist". *Diff:* actionable output not a gauge.

**10. JSON Fixer** - repairs fenced/trailing-comma/single-quote/truncated JSON from LLMs, validates against a pasted or inferred JSON Schema (subset), shows diff, copies fixed. Worker for >200 KB. *Risk:* many incumbents -> differentiate on LLM-specific repairs and privacy.

**11. Free-Tier Finder** - matrix of free tiers (chat apps + APIs): what's free, limits *as published*, "not published" shown explicitly, verified date, source. Filter by task/country. *Risk:* goes stale -> same freshness chip + red when >14 d; shares data pipeline with #1.

**12. Recipes** - 60-100 tested prompt templates with variables (form -> filled prompt, copy, URL state). Each shows "tested on <model> <date>", a real sample output excerpt, known failure modes (CONTENT-STANDARD "tested example"). Written per language, not translated blindly. License: own work CC BY 4.0 declared.

**13. Playbooks / Collections** - step lists that chain hub tools and external free tools ("Reduce my API bill in 30 min": token counter -> caching -> picker -> plan-vs-api), with checkbox progress (local), time estimate, expected result, "verify it worked" step. Copyable as Markdown; later n8n JSON export for 3 patterns (validate against n8n docs).

**14. Tokenizer Visualizer** - colored token chips; exact for OpenAI encodings only if a permissively licensed JS tokenizer is vetted (license, size, WASM-free) and loaded lazily in a Worker; otherwise keep labelled estimate. *Gate:* license + <= 300 KB gz + no main-thread block > 50 ms.

**15. Agent Spec Canvas** - form -> AGENTS.md/system prompt/guardrail list/stop conditions/eval cases; links to Cost Simulator. **16. Eval Set Builder** - cases table (input, expected, rule), export JSON/CSV, manual pass-rate tracker locally. **17. API Snippet Builder** - curl/JS/Python for chat, streaming, caching with **verified** parameter names from official docs (date per provider); no keys ever typed (placeholder `$API_KEY`). **18. Cost Log** - paste/import provider usage CSV (formats verified per provider before building), local charts, budget alert in-page only. **19. Learning Path** - role quiz -> 7-day plan linking guides/tools, progress local. **20. Embeds** - sandboxed `/embed/<tool>/` iframes (headers relaxed only there) with backlink. **21. Sampling playground** - toy demonstration of temperature/top-p on a tiny fixed distribution (clearly labelled illustration). **22. Private mini-chat** - WebLLM/transformers.js spike (https://arxiv.org/abs/2412.15803 ; models ~750 MB for a 1B Q4 per a secondary source): **opt-in, desktop-only, warns about download and heat, never auto-loads**; decide after Phase 2 data.

Cross-cutting features (not tools): wizard, command palette, favorites/recent/sessions, compare tray, share cards, collections, onboarding, theme, shortcut sheet, error boundary, freshness chips, `/changelog/` feed, JSON export of data.

---
## 6. Reliability and performance (no lag, no crash, no conflicts)

### 6.1 Budgets (enforced in CI by `check_budget.py`, owner WP-0)
| Item | Budget |
|---|---|
| Hub HTML (gz) | <= 25 KB (cards pre-rendered at build) |
| Hub JS (gz) | <= 20 KB first load; palette/wizard lazy modules <= 8 KB each |
| Shared CSS (gz) | <= 12 KB, one file, both themes |
| Tool page JS (gz) | <= 30 KB; anything larger (tokenizer, diff) lazy + Worker |
| Heavy libs | <= 300 KB gz, loaded only on user action |
| LCP mobile (Moto G Power, 4G) | <= 1.5 s; CLS <= 0.05; INP <= 200 ms; TBT <= 100 ms |
| Main-thread task | <= 50 ms; input handlers debounced 150 ms; work > 20 ms -> Web Worker |
| Per-page total transfer (cold) | <= 150 KB (existing largest page 30 KB) |
| localStorage total | <= 1.5 MB under one namespace; per session <= 100 KB |

### 6.2 Rules
- **Static first**: all HTML generated at build; JS only enhances. Live previews are pre-computed numbers (no CLS).
- **Lazy**: `import()` for palette, wizard, card-canvas, each tool's heavy part; `IntersectionObserver` for previews; `requestIdleCallback` for prefetch of the likely next tool.
- **Workers**: Redactor, JSON Fixer, Tokenizer, diff, CSV parsing. Same-origin worker files; message protocol versioned; terminate on tool unload; fallback to chunked main-thread (`scheduler.yield`/`setTimeout`) if Worker blocked.
- **Error boundary** (`core/boundary.js`): every tool mounts inside `try/catch` + `window.onerror`/`unhandledrejection` handler scoped to the tool; on failure show plain-language panel (what happened, "copy debug info", "reset this tool's saved state", link to report) - never a blank page; no data sent anywhere.
- **Storage** (`core/store.js`): single namespace `aisg:v1:`; schema version + migrations; every access in try/catch; **quota handling** (catch `QuotaExceededError` -> evict oldest sessions first, then recents, never favorites; notify once); in-memory fallback when storage is blocked (private mode, `data:` previews); size cap per key; `navigator.storage.persist()` NOT requested (no prompts).
- **Conflicts**: multi-tab last-write-wins per key with `updatedAt`; `storage` event + `BroadcastChannel` to refresh lists; tool state keyed by `tool:<slug>:<sessionId>`; URL hash wins over stored state; never merge silently - if hash and stored state differ, hash is used and stored copy is kept as "previous session".
- **Service worker**: hashed asset names (website WP) so new HTML never pairs with old JS (audit finding 7); `x.ok` guard; do not precache tool data larger than 200 KB.
- **CSP-friendly**: no inline scripts/handlers, no `eval`/`new Function`, no external origins, `worker-src 'self'`, `img-src 'self' data: blob:` for share cards, `connect-src 'self'`. Data inlined as `<script type="application/json">` (non-executable, CSP-safe) or fetched from same-origin hashed JSON.
- **Share cards**: Canvas 1200x630, fonts system-only (no external font fetch), text measured with `measureText`, truncated with ellipsis; RTL aware; dispose canvas after export.
- **Memory**: cap pasted input (default 2 MB, message above), virtualise lists > 200 rows, no unbounded undo stacks (max 50).
- **Mac/CPU**: no polling timers, no animation loops; animations CSS-only and off under `prefers-reduced-motion`.

### 6.3 Internationalisation (15 languages, pure-language UI)
- One language per built page; strings come only from `strings/<lang>.json` for that page. **No runtime fallback to English**: the build fails if any key is missing in a language that is being published (`check_i18n.py`: key parity, placeholder parity `{n}`, no leftover EN via heuristic check of Latin words in non-Latin languages, length overflow warning at +40%).
- Languages not yet fully translated are **not built for that tool**; the hub card links to the EN tool with an explicit "EN" badge (honest, never mixed within a page).
- Terms glossary per language (`glossary.json`): decide once whether "token", "prompt", "context window" stay English or get a local term (vi keeps "token", "prompt"); used by the drafting prompt and by `check_i18n.py`.
- Numbers/dates/currency via `Intl` (`NumberFormat`, `DateTimeFormat`, `PluralRules`, `ListFormat`); prices stay USD with "approx. local" only if a verified rate source exists (probably skip).
- RTL (ar): logical CSS properties; share card mirrors; test with `dir=rtl`.
- Translation workflow: Claude drafts from EN/VI source + glossary; flag `needs_native_review` in meta; native review before promoting each language; keep a `review.json` with reviewer + date.
- Order: EN+VI (now) -> pt-BR, de, fr (strongest pain evidence + search markets) -> es, it, id, tr, ru, ja, ko, th, hi, ar.

---
## 7. Roadmap: 3 phases, disjoint work packages

Conflict rule: one writer per path. New tools live in their own directory; shared files change only through WP-0 (core) with a version bump. `site/build.py` only via `website`.

### Directory layout proposed (all under `site/apps/` unless stated)
```
core/            store.js share.js card.js boundary.js kbd.js palette.js (lazy) tray.js registry schema     [WP-0]
hub/             hub.html template, hub.js, hub.css, wizard.json, strings/                                   [WP-1]
data/            models.json (+history), plans.json, free-tiers.json, crawlers.json, pii-formats.json      [WP-2]
tools/<slug>/    body.html tool.js meta.json strings/en.json strings/vi.json   (one owner per slug)
collections/     playbooks/*.json                                                                           [WP-8]
lang/<l>/        all non-EN/VI strings for hub + tools                                                      [WP-9]
check_*.py       check_i18n.py check_budget.py check_a11y.py (static)                                       [WP-0]
```
Registry entry (one per tool, in `tools/<slug>/meta.json`): `id, category, tasks[] (intent phrases), synonyms{lang:[]}, badges[], preview{type,values}, related[], data_deps[], size_budget, since, updated`. Hub builds from it; no hand-edited lists.

### Phase 1 - ship + foundation (target 2 weeks)
| WP | Owner session | Files owned | Deliverable |
|---|---|---|---|
| WP-0 Core kit | free-tools (lead) | `site/apps/core/**`, `check_*.py`, `build_apps.py` registry hooks | store, share, card, boundary, kbd, tray, registry schema, budget/i18n checks, version tag `core@1` |
| WP-1 Hub | free-tools or new `hub` session | `site/apps/hub/**` | Dashboard from sections 4.1-4.2, search/palette, favorites/recent, wizard v1, empty states, onboarding, theme |
| WP-2 Data + Tracker | new `tracker` session | `site/apps/data/**`, `tools/price-tracker/**`, `/changelog/` generator input | tracker, history schema, freshness chips, Atom/CSV/JSON, weekly Action file (handed to workflow owner) |
| WP-3 Picker + Plan | new `picker` session | `tools/model-picker/**`, `tools/plan-vs-api/**`, `data/plans.json` (shared w/ WP-2: WP-2 creates schema first) | wizard-based picker + plan break-even |
| WP-4 Safety | new `safety` session | `tools/privacy-redactor/**`, `tools/prompt-doctor/**`, `data/pii-formats.json` | redactor + doctor |
| WP-S Shell (website) | `website` | `site/build.py`, `site/static/style.css`, `site/firebase.json` | decisions D1-D4 (section 9): `/tools/` hub integration, nav, sitemap, hreflang, CSP `worker-src`, hashed assets, robots |
Gate to leave Phase 1: all 8 existing tools + 6 new live under hub; budgets green; EN+VI complete; manual QA checklist (section 8) passed on deployed site.

### Phase 2 - depth (weeks 3-6)
| WP | Files owned | Tools |
|---|---|---|
| WP-5 Cost+ | `tools/agent-cost/**`, `tools/free-tier-finder/**`, `data/free-tiers.json` | #6, #11 |
| WP-6 Trust | `tools/hallucination-kit/**`, `tools/personal-arena/**`, `core/tray.js` extension request to WP-0 | #7, #8 |
| WP-7 Context & output | `tools/context-health/**`, `tools/json-fixer/**`, `tools/tokenizer-viz/**` | #9, #10, #14 |
| WP-8 Recipes & Playbooks | `tools/recipes/**`, `tools/playbook/**`, `collections/**`, content in `docs/` briefs | #12, #13 |
| WP-9 i18n wave 1 | `site/apps/lang/{pt,de,fr}/**` | translation of hub + all Phase 1-2 tools after each tool freezes |

### Phase 3 - moat and reach (weeks 7-12)
WP-10 Agent/Eval/API (`tools/agent-spec/**`, `tools/eval-set/**`, `tools/api-snippets/**`), WP-11 Cost Log + Learning Path (`tools/cost-log/**`, `tools/learning-path/**`), WP-12 Embeds + share target (`site/apps/embed/**`, manifest change requested from `website`), WP-13 i18n wave 2 (`lang/{es,it,id,tr,ru,ja,ko,th,hi,ar}/**`), WP-14 WebLLM spike (`spikes/webllm/**`, report only).

Dependencies: WP-0 before everything; WP-2 data schema before WP-3/5; each tool before its WP-9 translation; Phase gates per section 8.

### Content/marketing hooks (free; follow `docs/CONTENT-STANDARD.md`)
Each tool ships with: a 60-90 s video script ("I redacted a CV in 5 seconds"), a guide link, a "how it was built and tested" colophon (Simon Willison lesson), and a changelog line. Price tracker feeds weekly news items. No paid promotion.

---
## 8. Acceptance tests (per tool + platform)

Platform (every page): no console errors; no horizontal scroll at 360 px; Tab order sane; focus visible; `/` and Cmd-K work and are inactive inside inputs; theme toggle persists and respects `prefers-color-scheme`; works with storage blocked; works offline after first load (SW); hash state round-trips (copy link -> new tab -> same result); 200 KB paste does not freeze (>60 fps scroll, INP < 200 ms); JS disabled -> content, copy and sources still readable; CSP report clean; Lighthouse mobile >= 95 perf, 100 a11y/SEO; i18n check green; page language attr correct; no English strings on non-EN page.

| Tool | Must pass |
|---|---|
| Tracker | Every row has source URL + verified date; chip colors correct at 7/14/15 days (unit test with fake clock); history diff shows old->new; CSV round-trip; Atom validates; build fails when `updated` older than 30 d |
| Picker | 12 scripted scenarios return expected top-1 (golden file); changing a weight changes order deterministically; shows formula; "unknown limits" case flagged |
| Redactor | Golden set: valid/invalid CPF, CCCD, IBAN, NIR, Luhn cards, emails, phones, API keys; zero false positives on 20 clean paragraphs in each language; restore returns byte-identical text; 1 MB runs in Worker < 1.5 s |
| Prompt Doctor | 20 labelled prompts score within +-10 of expected; each reason has a fix; before/after diff correct; no network calls (test by blocking fetch) |
| Plan-vs-API | Hand-checked 5 examples to the cent; break-even matches formula; unknown-limit flag |
| Agent Cost | Closed form vs brute-force simulation within 1%; retry=0 equals token counter result; worst-case bar >= expected |
| Hallucination Kit | Extracts known claims from 10 fixtures (recall >= 90%); malformed DOI/URL flagged; never prints "true/false" verdicts |
| Personal Arena | Blind order randomised, Elo updates match reference calculation; CSV export complete; survives reload |
| Context Health | Window % matches models.json; handoff template contains all sections; 100 KB chat < 200 ms |
| JSON Fixer | 25 broken-JSON fixtures fixed or clearly rejected; output always parses; no data loss on valid input |
| Free-Tier Finder | "Not published" rendered, never blank; stale rows red |
| Recipes | Each has tested-on model+date, sample output, failure modes; variables validate; copy works |
| Playbooks | Progress persists; every step link resolves; Markdown export clean |
| Tokenizer Viz | Counts equal reference library on 50 samples (only if exact claimed), else label "estimate" |
| Others (15-22) | Spec in own WP brief; must add golden fixtures before merge |

Metrics (no new analytics; privacy policy stays true): Search Console impressions/clicks per tool URL, Cloudflare beacon page views already on site, count of share-card downloads is *not* collected. Review monthly; re-rank section 5 accordingly.

---
## 9. Decisions needed from the owner / `website`

1. **URL scheme (recommended):** publish tools at `/{lang}/tools/<slug>/` (EN `/tools/<slug>/`) and make `/tools/` the dashboard; keep `/tools/video-maker/`. `/apps/` was never indexed (404), so switching costs nothing now and avoids splitting authority between `/tools/` and `/apps/`. Needs `website` to route `/tools/` to the hub and `free-tools` to change base path in `build_apps.py`. Also fix `/en/tools/` -> redirect/alias to `/tools/`.
2. **robots.txt AI bots:** blocking GPTBot/ClaudeBot/etc. prevents citation in AI answers; recommend allowing search/answer bots (OAI-SearchBot, ChatGPT-User, PerplexityBot, Claude-SearchBot) and deciding training bots separately. Owner call.
3. **Newsletter** for "price changes this week" (free provider, double opt-in) - shared with the SITE-UPGRADE-PLAN item 6.
4. **CSP/headers** (`website`): `worker-src 'self'`, `img-src 'self' data: blob:`, hashed asset filenames, `/embed/**` frame-ancestors (Phase 3).
5. **Editorial ratings** in the Picker: owner approves the rubric wording; no affiliate links in rankings.

## 10. Risks
Stale data (mitigated by chips + CI), unverified legal claims in DE/FR privacy copy (add "not legal advice", native review), translation quality (review gate), scope creep (Phase gates), third-party data licensing (rule: only official facts + our own editorial layer), 15-language maintenance cost (only publish complete languages), Stitch designs are inspiration not spec (implementers follow section 4.2 and the design tokens).

## 11. Hand-over notes
Findings and raw evidence list also saved in the shared notes folder: `tools-hub-evidence.md`.
