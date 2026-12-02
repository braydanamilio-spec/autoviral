# Brief: rewrite one resource page into a real guide (EN and VI)
Repo: autoviral/. You edit ONLY site/content/{en,vi}/resources/<your files> and add SVGs in site/static/resources/. Never touch build.py, style.css, articles, other resources. Do not run site/build.py (the lead does). No heavy jobs. Read first: docs/CONTENT-STANDARD.md, docs/RESOURCES-BUILD-REQUESTS.md, one article e.g. site/content/en/articles/rag-for-beginners.md (style, link syntax) and your current page.

## Per page (EN first, then VI written natively, not word-by-word; VI pages use the VI slug/title in the mapping you get)
Target 1,100-1,800 words (Vietnamese ~ same). Plain short sentences, story-like tone; a clearly marked expert H2 ("Go deeper" / "Đào sâu cho người có kinh nghiệm"). Keep id: and date: from the old file. Front matter:
```
---
id: <same id>
title: <title ending "(printable)" may be dropped; keep a strong keyword title>
description: <120-160 chars, answer-first, with the key phrase>
date: <keep>
updated: 2026-12-02
verified: 2026-12-02
format: <assigned format>
tags: tag one | tag two | tag three   (3-6, lowercase, topical)
value: <one sentence: the new value this page gives>
image: /img/resources/<slug>.svg
image_alt: <meaningful alt, in page language>
---
```
Structure (vary by assigned format; do NOT reuse one skeleton across pages; no fixed H2 list): answer-first intro (2-4 sentences, a concrete number/scenario) -> figure line right after the intro: `![alt text|short caption](/img/resources/<slug>.svg)` on its own line -> body in the assigned format covering: why it matters (concrete scenario/number), explanation of EVERY item of the old checklist (what / why / how to verify), one worked example with real numbers or a real transcript/code (only numbers you can state with assumptions; never invent statistics, quotes, or benchmarks), common mistakes, expert section, `## FAQ` (3-5 real questions as `### question` + answer; heading text "FAQ" in EN, "Câu hỏi thường gặp" in VI), `## Sources` with 3-6 primary-source links (official docs/papers; only URLs you are confident exist; use WebFetch to verify when unsure) each followed by " (verified 2026-12-02)"? -> put verification once: "Last verified: 2026-12-02." plus the links, `## Related` with 3-5 internal links using `[text](@guide:<article id>)` / `[text](@res:<id>)` (ids from site/content/en/articles/*.md `id:`; VI articles share ids), and finally `## Printable checklist {#print}` containing the original checklist items (`- [ ] ...`, grouped by H3 is fine) kept complete. Where our advice does not apply, say so (Honest). No affiliate/promo claims. Avoid unverifiable claims about prices/limits unless sourced.
Language purity: EN fully English; VI fully Vietnamese (keep product names/code/terms like token, RAG, prompt, API in Latin script is fine). Internal link syntax only; external links http(s).
Markdown limits: only ## ### #### headings, paragraphs, - / 1. lists, `- [ ]` tasks, | tables (header + separator), > quotes, ``` code, **bold**, *em*, `code`, [text](url). No HTML, no nested lists, no images except the one figure line.

## Illustration per page (one SVG per page file, EN and VI separately, text in page language)
site/static/resources/<page-slug>.svg (EN slug / VI slug as named files). viewBox="0 0 760 430", width/height attrs 760x430, `<title>` and `<desc>` inside, self-drawn, informative (real flow, comparison, numbers from the page, decision tree, timeline, annotated example). Must be legible on both light and dark pages: draw an opaque rounded background rect (#0f172a or #f8fafc) with its own text colours, sans-serif font-family, min font-size 14, no external fonts/images/scripts, text must not overflow its boxes (estimate widths: ~0.55 x font-size per char; for Vietnamese keep lines short and wrap into separate <text> lines). XML-valid (escape & < >): check with `python3 -c "import xml.dom.minidom,sys;xml.dom.minidom.parse(sys.argv[1])" file.svg`.

## Done report (short, to the lead): per page EN/VI word counts (`wc -w`), format, tags. Write nothing else outside your files.
