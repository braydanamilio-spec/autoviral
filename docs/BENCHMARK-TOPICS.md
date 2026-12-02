# BENCHMARK-TOPICS — what already exists vs what we must beat (2026-12-02)

Input for the pre-edit QC gate (`qc-gate`, `docs/QC-GATES.md`). Analysis only; nothing copied. Owner: competitors session (this file only).

## 0. Method, assumptions, limits (read first)
- **The 10 topics are my assumption** (no explicit list was given): 6 from existing scripts in `render/` (tokens, context windows [`render/long/context-windows`], prompt caching, CLAUDE.md/ctx-tips, agents, RAG) + 4 from `docs/CONTENT-CALENDAR.md`/site guides (MCP, hallucinations, prompt engineering, free tools / ChatGPT-vs-Claude-vs-Gemini). If the real list differs, reuse §1 matrix + §3 method.
- **Top-5 per topic** = first relevant results of YouTube search (public, relevance order, snapshot 2026-12-02; views as shown) + blog/paper results from web search. "Strengths / weaknesses" are **inferred from title, age, views, channel type and search snippets — I did NOT watch the videos or read every blog**. The QC gate must spot-check transcripts before claiming a competitor is "wrong". Where I call something "old/outdated" it is because of its age (e.g. "1y ago"), not a verified error.
- Facts we may state in videos need a primary source; I fetched these on 2026-12-02 (re-check at production, they change): Claude docs [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), [context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows), [Claude Code memory](https://code.claude.com/docs/en/memory), [MCP intro](https://modelcontextprotocol.io/docs/getting-started/intro), [Anthropic "Building effective agents"](https://www.anthropic.com/research/building-effective-agents), [OpenAI tokens help](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens), papers [Lost in the Middle](https://arxiv.org/abs/2307.03172), [RAG (Lewis 2020)](https://arxiv.org/abs/2005.11401), [Why LMs hallucinate (Kalai 2025)](https://arxiv.org/abs/2509.04664).
- Our rules (`docs/CONTENT-STANDARD.md`): ≥2 of {own measurement, working template, decision framework, pitfall list, real calculation, comparison table, checklist}; no invented numbers; sources + "last verified" date; **no prices/model versions baked into video text** (say "check the provider page").

## 1. Cross-topic findings
1. **Language gap is the biggest opening.** Best localized results seen: tokens — fr 6.7K views (Leon–Naleo), vi 2.1K (Hỏi Dân IT), de ~0.5K (apart from a translated Azure video 137K); prompt caching — **no pt/de/fr video found**, vi: Mì AI 6.3K (1y); RAG — vi Việt Nguyễn AI 56K, pt Código Fonte TV 73K (2y); agents — de Jonas Keil 391K, fr theyo 339K, pt Código Fonte 183K / LABS 493K. English tokens/context/agents/RAG are saturated (IBM, Jeff Su, Matt Pocock, NetworkChuck all 200K–6M).
2. **Age**: most English explainers are 1–3 years old ("1y ago", "3y ago"); AI products and docs have moved (1M-token windows, new cache pricing, MCP spec revisions). A dated, re-verified explainer beats them on accuracy even before style.
3. **Shape of the winners**: talking head/whiteboard, 2–20 min, no measurements. Nobody in these results shows a self-run measurement; that is our opening (we can run stdlib/Actions jobs at zero cost).
4. **Agent/RAG/MCP videos explain "what", rarely "when NOT / what breaks"** (see per-topic gaps).

## 2. Per-topic benchmark

Legend: V = YouTube result (title — channel — views — age). B = blog/paper.

### T1 Tokens (our EP "Why does AI forget the start of your chat?")
**Top-5 seen**
1. "What is an AI Token? LLM Tokens explained in 2 minutes" — Azure Innovation Station — 137K — 1y (translated into de/fr titles too)
2. "Most devs don't understand how LLM tokens work" — Matt Pocock — 464K — 1y
3. "Tokenomics 101: What Are Tokens & Why They Matter" — NVIDIA — 539K — 3mo (cost/throughput angle)
4. "AI Foundations: Tokens & Pricing" — Grok Build — 63K — 1y
5. B: [Together AI docs](https://docs.together.ai/learn/tokens-and-tokenization), DZone "LLM tokenization costs/performance", dev.to "Which LLM is cheapest for your language" (tokenizer costs by language).
**Strengths**: short, simple "pieces of words" metaphor; NVIDIA covers cost. **Weak/missing (inferred)**: the "≈4 characters/token" rule is English-only (OpenAI says other languages differ); almost nobody shows the same sentence in several languages; localized versions are tiny.
**(a) Value gap**: *measured* token counts of the **same sentence in en/pt-BR/de/fr/vi** with 2+ tokenizers, plus what that means for context limit and cost for a Vietnamese vs English user. Our audience is exactly the affected one. Context from [Tom's Hardware on Oxford study](https://tomshardware.com/news/ai-usage-fees-favor-english-over-other-languages) (secondary; the paper's figures not verified by me).
**(b) Must-haves**: (1) our own table: sentence × language × tokenizer (run `tiktoken` on Actions over our 5 scripts' `say` lines; publish script + CSV; state tokenizer names/versions); (2) the "4 chars" myth corrected per language; (3) one practical tip with before/after token count (shorter prompt, language choice) and "what to do tomorrow".
**(c) Sources**: OpenAI tokens help (above); tokenizer docs of the provider used; our CSV (own measurement).

### T2 Context windows (long-form `context-windows`; Short "AI forgets")
**Top-5 seen**: "What is a Context Window?" IBM Technology 176K (1y) · "Why LLMs get dumb (Context Windows Explained)" NetworkChuck 215K (1y) · "Most devs don't understand how context windows work" Matt Pocock 314K (1y) · "AI Interview #6 – 1M context window" Gaurav Sen 233K (2mo) · "Context Engineering Simply Explained" codebasics 60K (1y).
**Strengths**: clear "working memory" analogy; NetworkChuck's hook on "dumb" behaviour matches user pain. **Weak/missing**: mostly pre-1M-era framing; few connect *why chats get worse* to **resend-all-history cost** and **context rot** (Claude docs now state accuracy/recall degrade as tokens grow, and that curating context matters as much as size).
**(a) Value gap**: a **calculation**: if each turn resends all prior text, cumulative input tokens over N turns grows ~quadratically — show a 20-turn example with stated assumptions; + position effect from *Lost in the Middle* (2023, older models → say so) and the doc's context-rot statement; + what to do (new chat, summary, compaction).
**(b) Must-haves**: (1) worked arithmetic with assumptions on screen; (2) honest scope of the "lost in the middle" result (2023 models; "often", not "always"); (3) a 3-step "reset checklist" viewers can use in ChatGPT/Claude/Gemini apps.
**(c) Sources**: Claude context-windows doc; arXiv 2307.03172; provider docs for window sizes (re-check, they change).

### T3 Prompt caching (EP "How to pay less for AI?")
**Top-5 seen**: "What is Prompt Caching?" IBM Technology 133K (9mo) · "Why agents recompute the same prompt…" Efficient NLP 5K (5mo) · "Prompt Caching with Anthropic Claude API" Design Solve & Code 1.5K (7mo) · "The Hidden Cost of Claude Code (Prompt Caching Explained)" 0.5K (7mo) · "Stop Burning API Credits! How Claude Code Prompt Caching Works" 0.5K (1mo). Localized: vi Mì AI 6.3K (1y); pt/de/fr: none found. B: [Firecrawl](https://www.firecrawl.dev/blog/prompt-caching), [OpenAI Prompt Caching 201](https://developers.openai.com/cookbook/examples/prompt_caching_201), [Vercel cross-provider](https://vercel.com/i/prompt-caching-across-providers), dev.to posts ("saves 90%", "my change made the bill go up").
**Strengths**: IBM = clean concept; blogs list mistakes. **Weak/missing**: the oft-repeated "~90% cheaper" is **model-dependent**: on the Claude pricing page I read, cache-hit price was a fixed fraction of base input that differs by model row (from about 2.5% to 10% of base input in the rows I read; footnotes not read), 5-min write ≈1.25× and 1-h write 2× base in the rows I checked → state "check the page". Common blog mistakes: dynamic content (timestamps/IDs) early in the prompt, reordering tools, prompts below the minimum cacheable length (minimum not read by me → verify), not measuring hit rate.
**(a) Value gap**: a **break-even calculator** (write premium vs read discount → how many reuses within the 5-min TTL pay off) + **the 4 prefix-killers** with a before/after prompt layout; docs facts: prefix order is tools → system → messages; TTL 5 min is measured from the start of the request and refreshed free on each hit.
**(b) Must-haves**: (1) calculator as printable resource + one worked example using ratios *read from the page that day* (no $ amounts in the video); (2) before/after prompt layout showing the prefix break; (3) "how to check you got a hit" (usage fields `cache_read_input_tokens` / `cache_creation_input_tokens` per docs).
**(c) Sources**: Claude prompt-caching doc; OpenAI cookbook; our calculator (own arithmetic).

### T4 CLAUDE.md / project memory (EP "How to give your AI project a memory?")
**Top-5 seen**: "Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic" AI Engineer 1.23M (2w) · "The CLAUDE.md file" Claude (official) 639K (6mo) · "How to Use CLAUDE.md in Claude Code in 5 Minutes" GritAI Studio 124K (10mo) · "CLAUDE.md Best Practices" Nick Babich 18K (8mo) · "CLAUDE md Explained… Teams" 0.9K (1mo).
**Strengths**: official + Anthropic engineer = authority. **Weak/missing**: (inferred) beginner-oriented "what to put in" lists. Docs facts that many explainers skip: **CLAUDE.md is context, not enforced config — use a hook to block actions**; keep specific & concise; auto-memory loads only the first 200 lines/25 KB of MEMORY.md; AGENTS.md can be used instead.
**(a) Value gap**: a **real before/after**: our own `autoviral/CLAUDE.md` (hard rules, sandbox quirks) as an annotated example of "what earns a line" vs "move to a skill/rule", with a checklist "when to add a line (2nd mistake rule)" taken from the docs.
**(b) Must-haves**: (1) annotated real file (redact secrets); (2) "CLAUDE.md ≠ enforcement → hooks" with 1 concrete example; (3) size/budget rule (what to cut) + link to docs.
**(c) Sources**: Claude Code memory doc; our repo file.

### T5 AI agents (EP "What is an AI agent? Agent vs chatbot")
**Top-5 seen**: "AI Agents, Clearly Explained" Jeff Su 5.88M (1y) · "What are AI Agents?" IBM 1.82M (2y) · "AI Agents Explained… (Real Examples, Not Hype)" Tech With Tim 528K (4mo) · "AI Agents Explained: A Comprehensive Guide" AI Alfie 629K (2y) · localized: de "KI Agenten für Beginner" Jonas Keil 391K, fr "Comprendre les Agents IA en 10 min" theyo 339K, pt "AI Agents in 18 Minutes" LABS 493K, vi "AI Agent là gì…5 tuổi" Huy Dao 82K. B: Salesforce, Retool "AI workflows vs agents", dev.to "When not to use an AI agent".
**Strengths**: huge reach, level-by-level framing (Jeff Su). **Weak/missing**: definitions drift; most marketing blogs push agents. Anthropic: separate **workflows (predefined code paths)** from **agents (LLM directs its own process/tools)**, "find the simplest solution possible", agents trade latency and cost for performance.
**(a) Value gap**: **decision test "Do you need an agent?"** (can you list every step? → code/workflow; ambiguous & open-ended → agent) + a **cost/latency tally** of the same task as 1 call vs workflow vs agent loop (assumptions shown; counts of calls, not dollars).
**(b) Must-haves**: (1) the 3-way table chatbot/workflow/agent with one example each; (2) "when NOT to use an agent" (3 reasons incl. cost/latency/unpredictability); (3) one safe real example viewers can replicate for free.
**(c) Sources**: Anthropic "Building effective agents" (note on the page: tooling landscape has changed since Dec 2024 — mention); Retool/other blogs as secondary only.

### T6 RAG (EP "How does AI read your documents?")
**Top-5 seen**: "What is RAG?" IBM 2.14M (3y) · "RAG Explained For Beginners" KodeKloud 998K (1y) · "RAG Explained" codebasics 144K (6mo) · "RAG Explained in 8 Minutes" ritvikmath 20K (2y) · vi "Tất tần tật về RAG cơ bản trong 20 phút" Việt Nguyễn AI 56K (8mo); pt Código Fonte TV 73K (2y). B: [Redis RAG vs long context](https://redis.io/blog/rag-vs-large-context-window-ai-apps/), [SitePoint](https://www.sitepoint.com/long-context-vs-rag-1m-token-windows/), two arXiv surveys.
**Strengths**: IBM/KodeKloud = clear pipeline (embed → retrieve → generate). **Weak/missing**: many predate 1M-token windows, so "why not just paste everything?" is unanswered; failure modes (retrieval miss vs generation error; chunking) thin in the search results I saw (blogs: consensus = hybrid; RAG wins for large/growing corpora, attribution, per-user access).
**(a) Value gap**: a **RAG vs long-context decision table** + a **tiny live demo** in pure Python (stdlib TF-IDF or BM25) over our own site's guides: show one query where retrieval **finds** the right chunk and one where chunk size makes it **miss** → "your bug is usually retrieval, not the model". Zero cost, reproducible, script published.
**(b) Must-haves**: (1) demo with real retrieved chunks on screen (≥1 hit, ≥1 miss); (2) decision table (corpus size, update frequency, citations needed, permissions, latency/cost); (3) 3-item failure checklist (chunking, missing metadata, no "I don't know" fallback).
**(c) Sources**: Lewis et al. 2020; Claude docs (retrieval vs context); Redis/SitePoint as secondary; our script output.

### T7 MCP (site guide `what-is-mcp`)
**Top-5 seen**: "Model Context Protocol (MCP), clearly explained" Greg Isenberg 1.34M (1y) · "What is MCP? Integrate AI Agents with Databases & APIs" IBM 845K (1y) · "MCP Beyond the Hype" codebasics 671K (1y) · "MCP Explained in 20 Minutes" Shaw Talebi 226K (1y) · "MCP Explained in 2 Minutes" 9x 61K (1y).
**Strengths**: "USB-C for AI" analogy is in the official intro. **Weak/missing**: all ~1 year old; spec has revised (official docs now show dated versions); security is the under-explained part: research (e.g. [arXiv 2603.22489](https://arxiv.org/html/2603.22489v1) on tool poisoning in MCP clients; [SoK arXiv 2512.08290](https://arxiv.org/pdf/2512.08290); [Elastic Security Labs](https://www.elastic.co/security-labs/mcp-tools-attack-defense-recommendations)) says malicious instructions can hide in tool descriptions and clients may not show full definitions. MCP-vs-function-calling comparison not found in my search (verify before claiming).
**(a) Value gap**: **"before you install an MCP server" 6-point safety checklist** + what a tool description really is (show a real one) + when plain function calling/API is enough.
**(b) Must-haves**: (1) real tool-description example on screen; (2) checklist (source trust, permissions, read-only first, review tool text, no secrets, pin versions); (3) dated "spec version checked" tag.
**(c) Sources**: MCP docs (intro + security page, not fully read — read the Security page at production); the arXiv/Elastic items.

### T8 Hallucinations (site guide)
**Top-5 seen**: "Why do AI models hallucinate?" Claude/Anthropic 402K (7mo) · "Why LLMs Hallucinate" IBM 384K (3y) · "AI Hallucinations Explained" Moveworks 78K (3y) · "How AI Hallucinates (& Why ChatGPT, Gemini & Claude Get Things Wrong)" Learn with Whiteboard 6K (3mo).
**Strengths**: official Anthropic video; IBM clear. **Weak/missing**: classic framing "model makes things up / predicts next word". A 2025 paper argues models hallucinate because **training and benchmark scoring reward guessing over saying "I don't know"** (Kalai et al.).
**(a) Value gap**: the **"test-taker" explanation** + a **same-5-questions experiment** (3 answerable, 2 unanswerable/false-premise) on 3 free chatbots, scoring guess vs abstain; show a prompt change that raises abstention ("answer only from the text; say I don't know").
**(b) Must-haves**: (1) our run with dates, model/app names, exact prompts, raw screenshots (owner runs; human QC); (2) 3 user-side defences (ask for quotes/sources, give source text, verify with a 2nd source); (3) honest limit: prompts reduce, don't eliminate.
**(c) Sources**: arXiv 2509.04664; our experiment log.

### T9 Prompt engineering (site guide `write-better-prompts`)
**Top-5 seen**: "Prompt Engineering Tutorial – Master ChatGPT" freeCodeCamp 2.88M (3y) · "Google's 9 Hour AI Prompt Engineering Course In 20 Minutes" Tina Huang 2.39M (1y) · "You SUCK at Prompting AI" NetworkChuck 945K (1y) · "Prompt Engineering Full Course" Tech With Tim 458K (8mo) · Matthew Berman 230K (1y).
**Strengths**: big reach, frameworks. **Weak/missing**: (inferred) 1–3y old; frameworks without evidence they help; few test prompts side-by-side.
**(a) Value gap**: **A/B/C test** of one task with 3 prompts (vague / structured / structured + example) judged with a 4-item rubric, outputs published; conclusion with caveats (n small).
**(b) Must-haves**: (1) rubric + raw outputs; (2) a copy-paste template (with the variable parts marked); (3) "when more prompt doesn't help" (needs data/tool, not wording).
**(c) Sources**: provider prompting docs (fetch Anthropic/OpenAI/Google prompting guides at production — **not fetched by me**); our outputs.

### T10 Free AI tools / ChatGPT vs Claude vs Gemini
**Top-5 seen**: "ChatGPT vs Claude vs Gemini: Which $20 AI Plan Is Worth It?" Parker Prompts 275K (3mo) · "I Tested Gemini vs Claude vs ChatGPT" Parker Prompts 216K (7mo) · "The Best FREE AI Tools Right Now (2026)" Parker Prompts 86K (3mo) · "Claude vs Grok vs ChatGPT vs Gemini: Best $20 Plan In 2026?" 84K (13d) · "5 AI Video Generators for 100% FREE & UNLIMITED Videos" Malva AI 34K (2d).
**Strengths**: freshness, concrete tests. **Weak/missing**: limits/plans change monthly, so any list rots; "FREE & UNLIMITED" claims are volatile (a risk for us too).
**(a) Value gap**: a **dated limits table** (free-tier limits taken from each provider's official page that day, with link + "last verified") + **same prompt, same rubric** test + "which to use for X" decision.
**(b) Must-haves**: (1) "Last verified: <date>" burned into the video and the site page; (2) official-page links for every limit; (3) a refresh trigger: re-verify before each publish (QC gate item).
**(c) Sources**: official pricing/plan pages at production time (not fetched).

## 3. Gate checklist the QC session can reuse
- ≥2 of the 7 value types from CONTENT-STANDARD; for each topic above the (a) item is the **mandatory** one.
- Every number on screen → a source URL in the description + "last verified".
- Own measurement scripts live in repo (`scripts/` or `render/measure/`), stdlib or Actions only, outputs committed as CSV/MD; if it needs a model call, owner/human runs and logs it (no paid calls).
- Competitor claims: do not say "X is wrong" unless the transcript was read; say "often skipped".
- Localization: adapt examples per language (esp. T1 tokens — show that language's cost), not word-for-word translation.

## 4. Suggested hand-offs (disjoint)
- **scripts / vi-scripts**: add (a)+(b) items to the 6 existing topics (T1–T6) before render.
- **video-tool / graphics-v2**: scene types for tables, token-count bars, prefix before/after, terminal/code (see COMPETITORS §F V12–V13).
- **website**: printable resources: token-count table (T1), break-even calculator (T3), decision tables (T5/T6), MCP checklist (T7), limits table with verified date (T10).
- **news-pipeline**: schedule re-verification of docs facts used in T2/T3/T10 (pages listed in §0).
- **owner/human**: run the T8/T9 experiments and the tokenizer job's review.

## 5. Open items / uncertain
- Not read: Claude prompt-caching minimum cacheable length and table footnotes; MCP Security page; provider prompting guides; free-plan pages. Do before publishing the related claims.
- YouTube results are relevance-ranked and region-biased; there may be stronger videos not surfaced. Views/ages are snapshots.
- The Oxford token-cost study was cited via secondary coverage, not read.
