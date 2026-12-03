# CONTENT STANDARD — mandatory for every article, script, video, tool page, doc (owner rule 2026-12-02)

**Goal:** every piece must give a real reader a NEW, useful result — good enough that a senior, long-time IT professional would rate it highly. Never a copy, light rewrite or translation of someone else's article/video.

## 1. Value test (a piece must pass ALL; the QA reviewer and the drafting gate check them)
1. **New value**: contains at least 2 of: original analysis or opinion with reasoning, a tested example/benchmark/measurement we ran ourselves, a working code/config/template people can copy, a decision framework (when to use A vs B, with trade-offs), a pitfall/failure-mode list from practice, a real calculation with stated assumptions, a clear comparison table, a checklist/runbook.
2. **Depth layers**: story-style hook and plain explanation first (owner tone: short sentences, everyday words), then a clearly marked **"Go deeper" / expert section** (internals, edge cases, numbers, limits, security/cost implications, links to primary sources). Beginners and veterans both get value in the same piece.
3. **Verifiable**: every factual claim, number, price, limit or date has a source URL (official docs/papers/repos first) and a "last verified" date; never invent statistics, quotes, benchmarks or "studies show". Uncertain → say so or cut it.
4. **Original work, not copying**: no paraphrase-by-sentence of a single source; synthesise ≥3 sources, add our own angle; short quotes only with attribution; code snippets must be written/tested by us or properly licensed with attribution. Similarity gate vs sources stays on.
5. **Actionable**: the reader can do something in ≤10 minutes (run this command, copy this template, use this tool, apply this checklist) and knows how to verify it worked.
6. **Honest**: state limits and when our advice does NOT apply; disclose AI assistance and affiliate/sponsor links; correct mistakes publicly (changelog line).
7. **Experience signals (E-E-A-T)**: show what we actually ran (command output, screenshot, repo link, dates, versions), name versions/environments, author/reviewer line, update date.

## 2. Formats
- **Article**: hook → plain explanation → worked example (real, runnable) → "Go deeper" → pitfalls → checklist/template download → FAQ → sources. ≥1200 words (or equivalent) only if the content earns it; no padding.
- **Short video (≤60–90s)**: one surprising, true insight + one concrete takeaway; the on-screen demo/logo/screenshot must be real (see shots/logos); source chip at the end.
- **Long video (5–8 min)**: a problem story → real demo → expert-level lesson → what to do next; show real terminal/UI captures, not slides only.
- **Tools/templates**: solve a real job better than the generic alternatives; data tables carry source + verified date.
- **News stories**: never just restate the press release: add "what changed technically, who it affects, what to do this week, what is still unknown".

## 3. Reviewer rubric (score 0–2 each; publish only if total ≥ 11/14 and no zero on Verifiable/Original)
New value · Depth for experts · Clarity for beginners · Verifiable sources · Original (not copied) · Actionable · Honest/limits.

## 4. Where enforced
`pipeline/prompts/` (drafting prompts + `gates.py` value gate), `site/seo_audit.py` + QA rubric (`docs/QA.md`), script templates in `render/`, the review queue in admin (reviewer sees the rubric), CLAUDE.md hard rules.

## Variety rule (owner, 2026-12-02)
Owner: "kêu viết chất lượng mà bài nào cũng na ná cùng 1 motif". Articles, guides, cards and videos must NOT share one template.
- Rotate **formats**: story/case study, head-to-head comparison with measured numbers, teardown of a real prompt/workflow, troubleshooting ("why it broke"), myth-vs-fact, benchmark/experiment, glossary with examples, interview-style Q&A, mini-project walkthrough, decision tree, "mistakes I made".
- Rotate **openings** (situation, surprising number, question, mistake, quote from docs) and **structures** (no fixed "checklist + 4 bullets" pattern; checklists only when the topic is truly a checklist, max 1 in 5 pieces).
- Rotate **visual types**: screenshots, diagrams, tables, code diffs, charts, before/after; not the same card layout.
- Gate: before publishing, compare against the last 10 items (title pattern, first sentence, section skeleton, format tag); if 3+ share the skeleton, rewrite. Record `format:` in front matter.

## Top-1 bar for video (owner rule, 2026-12-02)
Target is the best explainer in the world on each topic, not "good enough automation". Therefore: no generic stock-footage filler, no auto "keyword -> video" tools (e.g. MoneyPrinterTurbo-style) as the main look; every scene must be purpose-built (real screen captures, original diagrams/animations, verified numbers) and pass the rubric. Stock b-roll or music only as a minor, licensed accent, never as the core.

## Pacing rule (owner rule, 2026-12-03)
- No frame may stay visually static for more than 3 s. Every 2–3 s there is a visual beat: a cut, or a clear in-scene change (new element, chart step, code line, token split, gentle push/pan, highlight move), timed to the spoken keyword.
- Hard cuts every 4–8 s; in-scene beats fill the gaps so the pace is quick but never jerky (no run of cuts under 1 s).
- Sound does not follow every beat: soft swell only at chapter changes, at most a very light tick about every 10 s.
- Enforced by the `pacing` check in `scripts/qc_post.py` (max static ≤ 3.5 s, critical > 5 s, 20–30 beats/min).
