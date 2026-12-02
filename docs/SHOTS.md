# Real screenshots in videos (render/assets/shots/)

Rule (owner): when a video talks about the Claude interface, setup/installation, code or a GitHub repo, show the REAL, current page/output. Never mock a UI that we claim is real.

Files: `render/assets/shots/manifest.json` (+ PNGs, `raw/*.txt` real command output) · `scripts/capture_shots.py` · `.github/workflows/capture-shots.yml`. Owner of these: shots session; `render.py`/templates: graphics-v2.

## Legal / safety rules
- Public pages only, fresh logged-out browser (Playwright context = no cookies). Never capture the owner's accounts, chats, mail, tokens, keys, account names. Manual (Chrome) captures: mask logged-in UI with `mask_rects` (e.g. GitHub header avatar).
- Short-lived, fair-use style commentary; crop to the relevant part, never bulk-copy articles; no more than one short quoted line in captions.
- Every shot carries `source_url`, `attribution`, `captured_at`. The pipeline MUST add `attribution` of every shot used to the video description ("Screenshots: ...").
- Re-capture after `expires_days` (docs 14-30 d, repo pages 7 d, API numbers 3 d). Expired shots must not be used in a new upload (`capture_shots.py --expired` refreshes them).
- Prices/claims must match the screenshot (see `check.notes`, e.g. caching: say "up to 90% or more less").

## Manifest entry
```json
{
 "id": "ep2-caching-pricing-docs",       // = file name without .png
 "episode": "caching", "lang": "en", "scene_hint": [7],
 "claim": "what the scene says this image proves",
 "source_url": "...", "source_title": "...", "publisher": "Anthropic",
 "method": "page|element|region|terminal",
 "viewport": {"w":1280,"h":720,"dpr":2},   // 390x844 for phone view; manual shots: window size, dpr 1
 "wait_for": "css", "scroll_to": {"selector":"h2","text":"Pricing","offset":-60}, "scroll_y": 0,
 "element": "css (method=element)", "region": [x,y,w,h] /* css px (method=region) */,
 "hide": ["css"], "blur": ["css"],         // cookie banners are always hidden
 "mask_rects": [[x,y,w,h,[r,g,b]]],        // NORMALISED 0-1, painted into the PNG (personal UI)
 "terminal": {"command":"curl -s ...","output_file":"raw/x.txt","lines":[1,16],"max_cols":72,"font_px":19,"rerun":true},
 "file": "ep2-caching-pricing-docs.png", "image_size": {"w":1512,"h":807},
 "focus_box": [x,y,w,h],                   // NORMALISED: the part that matters (zoom target)
 "highlights": [{"type":"box","box":[x,y,w,h],"label":"cache hit"}],   // NORMALISED, drawn by render.py
 "captured_at": "2026-12-02", "capture_tool": "...",
 "attribution": "Source: ...", "license_note": "...", "expires_days": 14,
 "check": {"status":"ok|needs-review|capture-failed","checked_at":"2026-12-02","notes":"..."}
}
```
All boxes are normalised 0-1 so they survive re-captures at another resolution. Terminal shots are only built from REAL command output (command is whitelisted: `curl -s`, `gh api`, `git ls-remote`, `python3 -c`; read-only, public).

## Commands
```
python3 scripts/capture_shots.py --expired            # re-capture what is stale (needs: pip install playwright pillow; playwright install chromium)
python3 scripts/capture_shots.py --only id1,id2
python3 scripts/capture_shots.py --import ID=/path/img.jpg   # register a hand-made capture (applies mask_rects)
python3 scripts/capture_shots.py --terminal ID               # re-render a terminal frame from raw output (no network)
```
GitHub Actions: `capture-shots.yml` (workflow_dispatch; `workflow_call` with inputs `only`, `expired_only`, `commit`). Not run yet on Actions (Playwright path untested locally: no browser in the sandbox) — first run: dispatch with `only=ep1-context-window-docs` and check the artifact. After auto capture `check.status` becomes `needs-review`: a human/Claude reads the PNG before use.

## Daily news pipeline
For a new story the pipeline appends entries to the manifest (id `news-YYYYMMDD-<slug>-N`, `method: page|element`, `source_url` = the story's public page, `viewport` 390x844 or 1280x720, `scroll_to`/`element` for the paragraph, `focus_box` guessed or `[0,0,1,1]`, `expires_days: 7`, `claim`), runs `capture-shots.yml` with `only=<ids>`, then references `shot.id` in scene JSON. Without a PNG on disk render.py must skip the shot scene (fallback to the normal visual) rather than fail.

## Scene-JSON contract (for render.py / graphics-v2)
```json
{"v":"vis","step":2,"say":"...","sub":"...","caption":"BIG PHRASE",
 "shot":{"id":"ep2-caching-pricing-docs","zoom":1.6,"focus_box":[0.27,0.20,0.44,0.30],"caption":"CACHE HIT = CHEAPER","frame":"browser|phone|none"}}
```
- `id` -> manifest entry (PNG `render/assets/shots/<file>`); unknown id or missing file -> fall back, log a warning.
- `focus_box` optional override of the manifest one; `zoom` optional (default derived from focus_box); `caption` optional pill (same pill rules as `vis`); `frame` default `browser` for 16:9 and docs/GitHub shots, `phone` for 9:16 when the shot is a 390x844 capture, `none` for terminal frames (they already have a window chrome).
- Placement (9:16 = 720x1280): inside the content zone y170-1000, margin 40, never touching the subtitle zone y1030-1210 or HUD y<150. Fit the whole frame in the zone width (<= 640 px wide); a rounded 16 px card with a thin border + drop shadow; browser frame = 28 px top bar with 3 dots + host name from `source_url` (never the full URL). 16:9: content zone y108-596, margin 60.
- Ken-Burns: start showing the full image, ease (scene motion curve) to a crop around `focus_box` (+10% padding) at `zoom` over the scene length (scale <= 2.2, keep >= 70% of the focus box inside the frame; crop must keep aspect of the frame). Text in shots is small: if zoom would be < 1.3 for a wide docs shot, crop to `focus_box` from the start.
- Highlights: draw manifest `highlights` boxes after the zoom starts (fade in ~0.4 s): 3 px accent-yellow rounded rect + soft glow, optional label chip (`label`) above the box; optional arrow. Coordinates are normalised to the image; transform with the same zoom/crop.
- Source credit chip: bottom-left of the card, small (`publisher` + host, e.g. "Anthropic - platform.claude.com"), 60% opacity, inside the card (so it is not hidden by subtitles). Required for every shot scene.
- `--check`: register the card, the chip and highlight labels via `reg()`; the shot card must not collide with `headline`/`caption`.
- Pipeline output: collect `attribution` of every used `shot.id` and append "Screenshots: ..." (+ capture dates) to the description.
- Do NOT draw over / blur things inside the screenshot beyond the highlights (it is evidence).

## Current inventory (EN, 2026-12-02)
| id | episode / scenes | shows |
|---|---|---|
| ep1-context-window-docs | tokens 11,15-19 | context window = working memory + turn diagram |
| ep2-caching-pricing-docs | caching 7 | cache hit vs base price table (14 d expiry) |
| ep3-memory-docs | ctx-tips 4-5 | CLAUDE.md = persistent instructions |
| ep3-claudemd-real-excerpt | ctx-tips 4,5,9-10 | real CLAUDE.md lines (terminal frame) |
| ep4-agents-effective-agents | agents 4,5,7 | "LLMs using tools in a loop" + diagram |
| ep5-rag-contextual-retrieval | rag 4,5,7 | RAG definition paragraph |
| setup-install-claude-code-docs | setup/any | official install command |
| gh-claude-code-repo / gh-claude-code-readme | setup/any | real public GitHub repo + README |
| setup-github-api-repo | setup/any | real GitHub API numbers (3 d expiry) |

Not captured: `claude.ai/install.sh` raw text (empty response in the sandbox; the docs shot shows the same command), the real Claude app UI (needs login: forbidden), episodes 1-5 in other languages (reuse EN shots; docs pages have language variants: add `lang` entries later).

## Article images (website, added 2026-12-02)
Same manifest; an entry gets an `article` block:
```json
"article": {"article_id":"prompt-caching-explained","paragraph_hint":"How much does caching save?",
            "alt":"what the image shows (for alt text)","crop":[x,y,w,h],"arrows":[{"from":[x,y],"to":[x,y]}],"out_name":"optional.webp"}
```
(`crop`/`arrows` normalised 0-1; highlights come from the entry's `highlights`; `claim`, `source_url`, `attribution`, `captured_at` as usual; sensitive areas via `mask_rects`.)
Export: `python3 scripts/capture_shots.py --export-article ID|ALL --out-dir <dir given by the website session> [--width 1400]` -> WebP q90, 1280-1600 px wide, highlights/arrows drawn, size recorded in `article.exported`. Default out dir `render/assets/shots/articles/` (never writes into `site/`). The site shows the `attribution` as a figure caption (source link + capture date) and uses `alt`.
Quality: Playwright captures use dpr 2 (crisp); hand captures from Chrome are dpr 1 and look soft above ~1000 px: prefer `capture-shots.yml` for final article images. Requests from the website session: `docs/ARTICLE-SHOTS-REQUEST.json` (list: article_id, paragraph_hint, claim, source_url|command, highlight, out_dir). Sample: `articles/prompt-caching-explained-ep2-caching-pricing-docs.webp`.
