# NEWS-PIPELINE — automated news → blog + Short + Long (2026-12-02)

Code: `pipeline/` (stdlib Python, 3.9+; no pip). Workflows: `.github/workflows/news-{crawl,draft,approve,publish}.yml`. Data (public, committed JSON): `pipeline/data/`. NB: the repo `.gitignore` ignores every `out/` folder, so committed data lives in `pipeline/data/`, not `pipeline/out/`.
Offline tests (no network): `python3 pipeline/selftest.py` → 10 × OK (crawl parser/ETag/idempotence, dedupe, score, keywords, gates, state machine, budget, drafter, hand-off, sources.json).

## 1. Architecture
```
 sources.json (48)            every 30 min (news-crawl.yml)                       daily 05:15 UTC + on "breaking" (news-draft.yml)
 ┌───────────────┐   ┌─────────────────────────────────────────┐   ┌─────────────────────────────────────────────────────┐
 │ RSS/Atom/HN/  │──▶│ crawl.py  conditional GET, robots, delay │   │ draft.py  fact sheet (EN, 1 call) ─▶ per-language   │
 │ GitHub rel.   │   │   ▼ data/items.json (7-day rolling)      │   │   package (1 call/lang): blog JSON + Short JSON +   │
 └───────────────┘   │ dedupe.py  URL+title clusters            │   │   Long JSON + YT/FB metadata   [provider: gemini |  │
                     │   ▼ data/clusters.json                   │──▶│   openai_compat | inbox(Claude) | fixture]          │
                     │ score.py  fresh/corrob/HN/trust/fit      │   │ keywords.py  autosuggest/Trends/HN → tags (validated)│
                     │   ▼ data/stories.json  (+ breaking flag) │   │ gates.py  schema│similarity│facts│banned│lang│compl.│
                     └─────────────────────────────────────────┘   └───────────────┬─────────────────────────────────────┘
                                                                                    ▼ state.py (data/items/<story>/state.json, data/index.json)
   queued ─▶ drafted ─▶ needs_review ─▶ approved ─▶ scheduled ─▶ published        gates fail ─▶ blocked      owner ─▶ rejected
                            ▲   owner: news-approve.yml (GitHub login)  │
                            │                                          ▼
              dashboard (public raw JSON, read-only)     news-publish.yml: budget.py plan (YouTube units, breaking first)
                                                          ─▶ handoff.py: render/news-<id>.<lang>.json, render/long/news-<id>.<lang>.json,
                                                             site/content/<lang>/articles/<slug>.md ─▶ gh workflow run render*.yml
                                                          ─▶ upload (scripts/yt_upload.py, private + --publish-at) ─▶ state.py published
```
Human gate: nothing leaves `needs_review` without the owner (`config.json → auto_approve` all `false`; flip per content type only on the owner's explicit word). Fixture/test drafts can never reach `needs_review` (gate `compliance`).

## 2. Sources (`pipeline/sources.json`, 48)
Fields: `id,name,org,url,kind(rss|atom|hn),category (official_blog, release_notes, research, dev_tools, community, media),trust 0-1,lang,poll_minutes,max_items,must_match(regex),enabled,note`.
Coverage: OpenAI, Anthropic (GitHub releases; no official RSS), Google (Keyword, DeepMind, Research, Developers, Gemini CLI), Meta (Engineering, PyTorch, llama-models), Microsoft (AI, Research, Foundry), NVIDIA (2), Apple ML, Mistral/xAI (GitHub only – no RSS exists), Hugging Face (blog+transformers), GitHub (changelog+AI blog), Vercel, Cloudflare, AWS ML, Databricks, Ollama, arXiv cs.AI/cs.CL (low trust, need HN/keywords), Hacker News (official Firebase API), Reddit ×4, Product Hunt AI, Lobsters, Simon Willison, 4 media feeds (headline+link only), 4 local-language trend feeds (vi/pt/de/fr).
ToS stance: only public RSS/Atom/official APIs; honest UA `AutoViralNewsBot/1.0 (+https://aistepguide.com/about/)`; robots.txt honoured (unreadable robots ⇒ skip that run); ≥2 s between hits to a host; per-source poll intervals; we store ≤400 chars of feed summary per item (for dedupe/grounding), never article bodies in the repo; media/Reddit are used as *signals and links only*, never as text to rewrite.
Verified on 2026-12-02 from the sandbox (real network): `deepmind`, `hf-blog`, `hn-top`, `github-changelog`, `simonw` crawled OK. All other URLs are from public documentation/knowledge and **unverified here** (the workflow's first run proves them): a source failing 8 times in a row is auto-disabled and listed in `data/source_health.json` / `data/status.json`.

## 3. Scoring (`score.py`, config in `config.json → scoring`)
`score = 100·(0.25·freshness + 0.25·corroboration + 0.15·HN + 0.20·trust + 0.15·topic-fit)`. freshness = 0.5^(age/14 h); corroboration = distinct orgs (community counts ½); HN = log(points+comments/4); fit = weighted keyword table (positive/negative) ; research-only without HN/fit ×0.5; bad topics (crypto/stocks/election/NSFW) ⇒ skip. `breaking` = age ≤ 8 h ∧ score ≥ 62 ∧ (official source trust ≥ 0.85 ∧ fit ≥ 0.5 **or** HN ≥ 150 pts **or** ≥ 3 corroborating orgs). Priority: `skip` (<40) | `normal` | `breaking`. Tune only in `config.json`.

## 4. Keywords / tags (`keywords.py`, `glossary.json`)
Per story × language: entities (product dictionary + versioned names) → `primary`, `secondary[≤10]`; signals = Google autosuggest, YouTube autosuggest, Google Trends RSS (only a *boost counter*, never a tag source), HN title; all cached 24 h in `pipeline/.cache` (Actions cache) and rate-limited (1.2 s). Offline it still works from entities + glossary suffixes. Output: SEO title ≤ 60, meta 90–160, YouTube title ≤ 95, tags ≤ 480 chars, ≤ 3 hashtags (YouTube), 3–5 (Facebook), `#Shorts` for Shorts. **Validation** (`validate_tags/validate_meta`): a tag must share a content token with the story (or be in the per-language generic allowlist), no clickbait terms in 5 languages, lengths/budget enforced. Unrelated autosuggest/trend hits are discarded (tested).

## 5. Drafter (`draft.py`, `prompts/`)
Two stages: (1) **fact sheet** in English from titles/summaries: 6–12 claims, each with an allowed `source_url`; (2) per language one call returns `{article, short, long, meta}` using only the claims. Prompts: `prompts/system.md` (rules), `master.md`, `adapt.md` (schemas, char limits, required H2s `What is new / Why it matters / How to try it / FAQ / Sources` localised). Structure: *what is new → why it matters → how to try it*. Output formats: `article` = site format (front matter added at hand-off: `id,title,description,date,order,related`; FAQ `###` entries → FAQPage JSON-LD), `short` = render.py scene JSON (templates `hook,stamp,big,question,checklist,recap,next`; 4 `steps`), `long` = render_long.py JSON (`title,stat,flow,points,compare,meter,quote`; `thumb`; chapters, first `intro:true`), narration only in `say`. Pipeline appends mandatory footer if the model forgot it (sources list, AI disclosure, article AI-note, `containsSyntheticMedia:true`, `human_review_required:true`).
Providers (`NEWS_LLM_PROVIDER` or auto): `gemini`, `openai_compat`, `inbox`, `fixture`.

### Free LLM options (limits change often — re-check the linked page before relying on numbers)
| Option | Free limits (as I know them; **verify**) | Quality for this job | Fit |
|---|---|---|---|
| **Gemini API free tier** (Google AI Studio key, `gemini-2.5-flash` default, `GEMINI_MODEL` to change) | roughly 10 requests/min and a few hundred requests/day for Flash class models, ~250k tokens/min; free-tier prompts may be used by Google to improve products (our prompts are only public source snippets); not offered in every region for the free tier; ai.google.dev/gemini-api/docs/rate-limits | Good JSON mode, solid multilingual (vi/pt/de/fr), long outputs OK (≤ 64k tokens) | **Recommended**: runs unattended on Actions with one secret. Need ≈ 6 calls/story ⇒ ≤ 18-24 calls/day, far below limits. Paced at 7 s/call |
| Groq / OpenRouter `:free` / Mistral La Plateforme free (via `openai_compat`: `LLM_BASE_URL`,`LLM_API_KEY`,`LLM_MODEL`) | all have per-minute and per-day caps (OpenRouter free ≈ tens of req/day without credit) | Open models; vi/de quality and strict-JSON adherence vary, long outputs may truncate | Fallback; more retries/gate failures expected |
| **Claude routine / session** (`inbox` provider; owner's Claude subscription, scheduled task reads `pipeline/inbox/*.prompt.md`, writes `*.response.json`, commits) | counts against the owner's Claude usage limits; no API key; needs a scheduled routine/Claude Code session running | Best writing quality, strong vi/pt | Backup / for flagship stories; can't be fully unattended on Actions |
| Local models (Ollama on the Mac) | free but heats the Mac (against CLAUDE.md) | – | Not used |
**Owner steps (Gemini, ~3 min)**: (1) open https://aistudio.google.com/apikey with a Google account, create a key (free tier, no card). (2) GitHub repo → Settings → Secrets and variables → Actions → *New repository secret* `GEMINI_API_KEY`. (3) Settings → Actions → General → Workflow permissions = **Read and write**. (4) Optional variable `GEMINI_MODEL` (e.g. a newer Flash), `NEWS_LLM_PROVIDER`. Do not paste the key in chat.

### Voice (owner decision, 2026-12-02): friend telling a story, not a tech expert
Applies to blog, Short and Long in all 5 languages (native adaptation, never word-for-word). Rules live in `prompts/system.md` (rule 6) and `prompts/adapt.md`: short everyday sentences (aim ≤ 15 words), open with a situation/question, flow *what happened → why care → what you can try*, jargon explained by comparison or dropped, **one memorable number per video/article**, sources/no-invention/no-copying rules unchanged. Enforced softly by gate `style` (warn-level, shown in `gates.<lang>.json`, does not block): average sentence > 18 words (narration) / 22 (article), any sentence > 32, jargon > 2.5 per 100 words, > 3 distinct numbers in narration. Tune `JARGON`/limits in `gates.py`.

### Value standard (docs/CONTENT-STANDARD.md) — enforced in prompts + `value` gate
- **Prompts**: news is never a press-release retelling. Article H2s are now `What is new · Why it matters · Go deeper (expert, ≥150 words) · How to try it · What to do this week (checklist) · What we don't know yet · FAQ · Sources`; output also carries `value: {elements[≥2 of analysis|framework|pitfalls|calculation|table|checklist|code|template], notes, tested}`. The model may only show commands from official docs (with URL) or label them "untested template" and must never claim we ran/measured something. Friendly story voice stays in the first layer.
- **Claims** carry `source_url` + `verified` date (set by the pipeline on the day of drafting).
- **`value` gate** (`gates.check_value`, rubric 0–2 × 7 = new_value, depth, clarity, verifiable, original, actionable, honest): heuristics (declared elements must be physically present — table/code/`- [ ]`; Go-deeper word count; style result; fact_check + dated claims; similarity + ≥3 distinct source URLs; "this week" steps; unknown/limits section + AI note) **plus a critic pass** (`prompts/critic.md`, a second LLM call per language; set `NEWS_CRITIC_PROVIDER` to use a different provider, otherwise the same one with an adversarial prompt). Per criterion the lower score wins. Pass = total ≥ 11/14 (`config.json → value.min_total`) and no zero on verifiable/original.
- **Effect**: never blocks. Below standard ⇒ stays `needs_review` with the concrete reasons in the state history note (`value 8/14 BELOW STANDARD: …`, `value_score`/`value_ok` in `index.json`) and is **never auto-approved**, even if `auto_approve` is on. Cost: +1 LLM call per language (`llm_critic: false` to disable; cap raised to 60 calls/day).
- Limits: the gate checks structure and consistency, not real expertise; a model can still write plausible but shallow "analysis". The owner/QA rubric (docs/QA.md) remains the final reviewer; no measurements are fabricated, so "tested by us" elements only exist when a human adds them during review.

### Content-standard hard gate `standard` (QA request, error-level)
Fail ⇒ artifact `blocked` with reasons (shown in the admin queue via `index.json`/state history; `blocked` is this pipeline's name for "failed the gate", `failed` is reserved for technical errors). Checks: ≥2 distinct cited source URLs, ≥1 official (blog/release notes/docs/paper), every claim has a `verified` date; Go-deeper has ≥1 concrete number/limit/pitfall and ≥2 `###` sub-sections (what changed technically / who it affects); a copyable artifact (code, table, `- [ ]` checklist) or `value.artifact_none_reason`; `value.limits` (when NOT to apply, ≥20 chars) present verbatim in the article; AI-filler phrase list (synced with `tests/check_content.py`); Short's second-to-last scene is a SOURCES stamp; no invented percentages (long `meter` pct and Short `big` values must appear in the sources). Stories with <2 distinct source URLs are skipped before any LLM call. The softer rubric (`value`, 0–2×7) still only routes to `needs_review` without auto-approve.

## 6. Quality gates (`gates.py`) → `data/items/<story>/gates.<lang>.json`
`schema` (article ≥ 700 words, required H2s, slug, Short 6–11 scenes/≤1100 narration chars/field limits, Long 4–7 chapters/550–1200 narration words/thumb) · `similarity` (6-gram shingles vs source titles, summaries and fetched page text: fail on a verbatim run ≥ 9 words or > 4 % overlap) · `fact_check` (≥ 3 claims, every claim URL ∈ story sources, article cites ≥ 3 claims `[c1]`, only source URLs linked, every number > 12 / decimal / %, appearing in prose or narration must exist in claims or sources) · `banned` (hype/clickbait, financial/medical advice, leaks, partnership implication; 5 languages) · `language` (stopword-ratio language ID, vi diacritics, placeholders, sentence-final punctuation) · `style` (warn only, see Voice) · `value` (warn-level, see Value standard) · `compliance` (AI disclosure in YT description, article AI-note, source URL in description, `containsSyntheticMedia`, `human_review_required`, metadata/tags validation, fixture ⇒ never). Any failure ⇒ `blocked` with the reasons in `history[].note`. Optional extra in Actions: `python3 render/render.py --check render/news-*.json` and `render_long.py --check` after hand-off (layout overflow) — fix scene text and re-run if flagged.
Limit of automation: gates catch copying, invented numbers, wrong language and policy phrases — they cannot prove a claim is *true*; the owner review of the cited sources is the final fact-check.

## 7. State machine & dashboard contract (`state.py`)
Key = `<lang>.<kind>` (`en.short`, `vi.long`, `de.article`…). Legal moves: `queued→drafted→needs_review→approved→scheduled→published`; `drafted→blocked→queued|rejected`; `needs_review→rejected|queued`; `scheduled→approved` (unschedule); `failed`, `expired`.
Files (all public, no secrets): `data/index.json` (dashboard feed: `paused`, `counts`, `stories[]`, `artifacts[]` with state/gates_ok/title/path/publish_at/video_id), `data/status.json` (counts, breaking ids, disabled sources), `data/items/<id>/{state.json,factsheet.json,draft.<lang>.json,gates.<lang>.json}`, `data/budget.json`, `data/plan.json`.
**Interface request for `dashboard/` (not touched by me):**
- Read `https://raw.githubusercontent.com/braydanamilio-spec/autoviral/main/pipeline/data/index.json` (CORS open, ~5 min CDN cache) and `.../items/<id>/draft.<lang>.json` + `gates.<lang>.json` for the review view (render `article.body_md`, Short/Long `say` text, gate messages, source URLs).
- Approve/reject = deep link to `https://github.com/braydanamilio-spec/autoviral/actions/workflows/news-approve.yml` (owner is logged into GitHub; inputs: `story_id`, `pattern` e.g. `en.*`, `action`). No token in the dashboard. (Alternative later: dashboard writes a Firestore doc and a local script syncs it — not needed now.)
- Show `paused` and the breaking queue first (`stories[].priority=="breaking"`).

## 8. Budgets and priority rule
**YouTube Data API: 10,000 units/day/project.** `videos.insert` 1,600; `thumbnails.set` 50; `captions.insert` 400 (we burn subtitles in ⇒ skip); `videos.update/list` ≈ 50/1. Short = 1,600, Long = 1,650 (with thumbnail). Hard cap 6 uploads/day (9,600–9,900); our guard = **5/day (≈ 8,000–8,250 units)**, leaving ~1,750 for status/reschedule calls. Target 10 videos/day = ~16,500 units ⇒ **impossible without a quota extension** (audit form, see `docs/YT-PUBLISH.md`; ask for ≥ 20,000/day). Until then: **4 normal slots + 1 slot reserved for breaking** (`budget.plan_day`): one long + one short per channel per day max, languages rotate by day so each channel gets ≈ equal share (≈ 28 normal videos/week across 5 channels ≈ 40 % of the 70/week goal) + up to 1 breaking Short/day.
**Priority rule:** breaking Shorts sort first, publish_at = now + 30 min (YouTube needs > 15 min) in the channels' languages; normal items get the channel's prime-time slot (UTC: pt-BR 00:00, en 17:00, de 16:00, fr 17:00, vi 13:00; Shorts +3 h). Latency for a breaking story: crawl ≤ 30 min → draft triggered immediately (≈ 5–10 min with LLM pacing) → **owner approval** (the only unbounded step; push-notify later via an owner-created webhook if wanted) → publish run (every 3 h or manual `news-publish`) → render (3–10 min) → upload. Realistic "within hours" only if the owner approves promptly.
**LLM:** ≈ 6 calls/story; cap `max_stories_drafted_per_day: 3`, `max_llm_calls_per_day: 40` (+8 for breaking). **Voice:** ElevenLabs free = 10k chars/month ≈ 11 Shorts ⇒ pipeline emits `"tts":"edge"` (free, no quota); Long uses it already; Shorts need the `render.py` hook (§9). **Actions minutes:** public repo = free; crawl ≈ 3 min × 48 runs/day ≈ 2.4 h/day, draft ≈ 10–20 min/day, renders ≈ 40 min/day; each job has a timeout. Note: GitHub disables scheduled workflows after 60 days without repo activity — bot commits count as activity, but check Actions → workflow list after a quiet period.

## 9. Requests to other owners (I did not edit these files)
1. `render/render.py`: `get_audio()` → `tts.synth(sc["say"], S["lang"], S.get("tts","elevenlabs"), "out/audio-long")` so `"tts":"edge"` Shorts cost 0 ElevenLabs chars; ignore the unused `voice` key. The hand-off writes `"voice":"Samantha"` only to satisfy the existing schema.
2. `scripts/yt_upload.py`: read creds from env as well as `.env` (so Actions can upload), add `--thumb`/`--srt` for long videos, accept path `out/long/<slug>.<lang>.mp4`, and call `python3 pipeline/state.py published <story> <key> <videoId>` after success (records quota in `data/budget.json`). Until then `news-publish` stops after render dispatch; `data/plan.json → upload[]` lists the exact commands. Owner/uploader session runs them locally (light job).
3. `site/build.py`: articles with `related:` empty are fine; pt-BR/de/fr articles are written to `pipeline/data/export/<lang>/` until `site/content/<lang>/` exists. Deploy after the hand-off commit is a separate step (Firebase). Optional: show news articles in a "News" list (front matter `order: 500`, id prefix `n-`).
4. Add a link "News" to the dashboard (see §7).

## 10. Owner one-time checklist
1. Push `pipeline/`, `docs/NEWS-PIPELINE.md`, `.github/workflows/news-*.yml` (included in the next `make-public.sh` push / normal commit).
2. Secret `GEMINI_API_KEY` + workflow permission "Read and write" (§5).
3. Run Actions → **news-crawl** manually once (`force`), check `pipeline/data/source_health.json` for failing sources; run **news-draft** manually once with provider `gemini`, `max_stories=1`, then read the result in `data/items/<id>/` and approve with **news-approve**.
4. Decide when (if ever) to enable `auto_approve` per type; default is off.
5. Quota extension / API audit (YT-PUBLISH.md) before raising cadence above 5/day.

## 11. Failure modes
| Symptom | Cause | What happens / fix |
|---|---|---|
| Source 403/robots disallow/XML error | site changed | skipped; 8 failures ⇒ auto-disabled (`source_health.json`); edit `sources.json` |
| Same story drafted twice | title drift | stable cluster ids reuse older id; if duplicated, `state.py reject <id> "*"` |
| LLM returns invalid JSON / 429 / safety block | free-tier limits | retried with back-off; then artifact `failed`; story re-drafted next run (`queued`) |
| Gates `blocked` | copying, unsourced number, wrong language, policy phrase | reasons in state history; fix by re-draft (delete the `draft.<lang>.json` and set state `queued` via editing) or reject |
| `inbox` provider | no routine answered | prompts in `pipeline/inbox/*.prompt.md`; story stays queued |
| Duplicate render/upload | publish rerun | `scheduled` state + `changed` output prevent re-dispatch; upload script guard 5/day |
| Quota exceeded | too many uploads | `budget.plan_day` stops at 5 uploads / 10k units; `data/budget.json` |
| Git push conflicts | concurrent workflows | one `news-data` concurrency group + `pull --rebase` |
| Schedules stop | repo idle 60 days | re-enable in Actions tab |
| Wrong/misleading claim got through | gates can't verify truth | owner review is mandatory; reject + note |

## 12. Pause / resume
Any of: repo variable `NEWS_PAUSED=true` (Settings → Secrets and variables → Actions → Variables; stops all four workflows at job level), `"paused": true` in `pipeline/config.json` (stops crawl/draft/publish scripts; dashboard shows it), disable a workflow in the Actions tab, or remove a source (`"enabled": false`). Resume = reverse. State files are kept.

## 13. Local commands
```bash
python3 pipeline/selftest.py                       # offline tests
python3 pipeline/run.py crawl [--force]            # crawl+dedupe+score+index (network)
python3 pipeline/draft.py --auto --provider fixture --max 1   # fixture: lands in 'blocked' by design
python3 pipeline/state.py list | approve <story> "en.*" | reject <story> "*" --note why
python3 pipeline/budget.py plan | python3 pipeline/handoff.py --dry
```


## Variety rule (anti-template gate)
Owner complaint: every piece looked the same. Rule from `docs/CONTENT-STANDARD.md` "Variety rule", enforced in the `standard` gate (error -> `blocked`):
- `value.format` is **mandatory**, one of `case_study, comparison, teardown, troubleshooting, myth_vs_fact, benchmark, qa, mini_project, decision_tree, mistakes, glossary, explainer`.
- The drafter reads the last 10 same-language drafts (`gates.recent_history`, newest first, fixtures excluded) and passes them to the prompt (`$avoid`) plus a deterministic `$suggested_format` (first format unused in the last 6, offset by story id). The model reshapes opening, `###` titles, artifact and the "try / this week" forms around the format.
- Gate fails when: format is outside the list or was used in the last 3; the skeleton (artifact kinds + `###` count under "go deeper" + opener type) equals 2+ of the last 10 (i.e. 3+ share it); the first sentence repeats an earlier opening (token Jaccard >= 0.6 or same first 25 chars); the title starts with the same two words as 2+ earlier titles; the `###` titles equal an earlier set; a `- [ ]` checklist appears within 5 pieces of another one (allowed for `mini_project` / `decision_tree`).
- The H2 headings stay fixed (needed by the site, FAQ JSON-LD and gates); variety comes from format, openings, `###` titles, artifacts and the "this week" form. The "this week" section no longer has to be a checklist.
- Blocked pieces show the reason (`variety: ...`) in the admin queue; re-run drafting after other pieces are published to get a fresh rotation.
- Hand-off to render owners: visual variety (card layout, screenshots, diagrams, before/after) belongs to `render.py`/templates; the pipeline only supplies `value.format` and varied scene mixes. Request: `render.py` may read `value.format` from `pipeline/data/items/<id>/draft.<lang>.json` to pick a visual template.

## 14. Content radar (`pipeline/radar.py` -> `data/radar.json` -> admin page "Radar")
- Runs inside `news-crawl` (no extra runner). News/research/community rows come from `stories.json`; repos from the official GitHub search API (read-only job token), refreshed every 6 h.
- Stored per row: title, link(s), organisation, topic tags, score parts, channel ids; repos also stars/language/license. Feed summaries and repo descriptions are never stored; the one-line note in the admin is built from these facts.
- Score = 25 % freshness + 30 % heat (HN/corroboration, or stars per day) + 20 % trust (source, or total stars) + 15 % topic fit + 10 % channel reach. These are ranking heuristics, not a quality judgement; star counts can be gamed. "average" stars/day = stars / repo age; "measured" once two snapshots at least a day apart exist.
- Dedupe: news by the crawler's clusters, repos by full name.
- Draft on demand: `news-draft` inputs `story_id`, `kinds` (`article` or `short,long`), `langs`. Same budget, corroboration rule (>= 2 URLs) and gates; kinds not requested are marked `expired`. One LLM call still writes the whole package. A repo draft is grounded only on repo facts (name, stars, language, license) and its links, so expect the gates to block thin drafts.
- Limit: draft languages are the 5 in `common.LANGS`, not every channel.
- Test: `python3 pipeline/radar.py --selftest` (part of `selftest.py`); UI: `node tests/check_admin.cjs`.
