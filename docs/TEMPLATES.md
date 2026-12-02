# Scene template system (render/render.py + render/templates/)

Stills only locally; MP4 renders run on GitHub Actions. Contact sheets: `out/preview/sheet_{templates,themes,16x9}.png`.

## Commands (no video)
```
python3 render/render.py --check render/*.json            # collisions: all scripts + all template fixtures, 4 font faces, 9:16 and 16:9, 3 hook variants
python3 render/render.py --plan render/*.json              # variety plan (theme/motion/transition/music/hook) per script
python3 render/render.py --still render/tokens.en.json out/preview 0,3,9 [--theme paper] [--format 16:9] [--hook shock]
python3 render/render.py --sheet templates|themes|16x9 out/preview/sheet_x.png
python3 render/render.py render/tokens.en.json out.mp4 [--theme X --motion X --transition X --music X --hook X --format 16:9]   # Actions only
```
`--check` fails loudly (exit 1) listing: element overlap (siblings), element outside its zone (HUD / content / reserved subtitle), child overflowing its parent card. Every template registers its boxes through `reg()`; new templates MUST do the same and be added to `templates/samples.py` (normal + stress text).

## Layout grid
9:16 = 720×1280: margin 40, HUD y<150, content y170–1000 (auto-centred), subtitle zone y1030–1210 reserved.
16:9 = 1280×720: margin 60, HUD y<92, content y108–596, subtitle zone y612–702. Legacy types are aliased in 16:9 (hook→hookq, stamp→shock, tokens→chips, big→counter, bar→gauge, blocks→gauge, question→hookq, checklist/recap→steps, next→cta).

## Themes (10, `templates/themes.py`)
neon (default look) · sunrise · matrix (mono, scanlines) · blueprint · paper (serif, light) · aurora · arcade (pixel, mono) · minimal · candy (light) · ember.
Semantic colours (cyan=primary, yellow=highlight, green=good, red=bad, orange, white=ink, dim) are remapped per theme, so any scene works in any theme. Fonts are system faces (sans/serif/round/mono, Linux fallbacks DejaVu/Liberation).

## Scene types
Legacy 9:16 (unchanged JSON): hook, stamp, tokens, big, bar, blocks, question, checklist, recap, next.
New (9:16 + 16:9), common keys `v, step, say, sub`:
| v | fields |
|---|---|
| hookq | `text` or `lines[]` |
| shock | `word`+`sub` (stamp-like) · `value`+`label`+`color` · `lines[]` |
| versus | `a`,`b` = `{title,color?,items[]}` |
| beforeafter | `before`,`after` = `{label?,text}` |
| mythfact | `myth`,`fact`,`myth_label?`,`fact_label?` |
| steps | `title`,`items[]`,`show?`,`check?` (checklist look) |
| code | `title`,`lines[]` (typed; `$`/`>` green, `#` dim) |
| race | `title`,`items[{label,value}]`,`unit?` |
| quote | `text`,`who?` |
| timeline | `items[{t,label}]`,`show?` |
| flow | `title?`,`nodes[]`,`show?` |
| mascot | `text`,`mood` happy\|shock\|think |
| cta | `title`,`hint`,`buttons[3]?`,`icons[]?` (heart chat bell star…) |
| donut / gauge | `pct`,`label`,`color?` |
| statgrid | `items[{value,label}]` (2–4) |
| counter | `value` (e.g. "200,000"),`label`,`color?` |
| chat | `msgs[{who:user\|ai,text}]`,`show?` |
| table | `title?`,`cols[]`,`rows[[]]` |
| tipcard | `n`,`title`,`text`,`color?` |
| chips | `words[]`,`label?` |
| iconrow | `title?`,`items[{icon,label}]` (bolt dollar clock shield doc heart chat star gear lock bell check cross arrow) |
Fixtures for every type: `render/templates/samples.py`.

## Variety (anti-boredom)
`templates/variety.py` picks, per episode, from seed (slug, language, episode number): theme, motion (smooth/pop/snap/spring easing), transition (fade/slide/wipe/cut, 0.28 s), music name (+bpm → HUD beat pulse; mixes `assets/music/<name>.mp3` at 10% only if the file exists) and hook type (hook/hookq/shock, swaps scene 0 when it is a `hook`). Stateless rotation guarantees consecutive episodes of the same channel (same language) differ in theme, hook, motion and transition. Override in the script JSON: `"style": {"theme":"paper","motion":"pop","transition":"slide","music":"lofi","hook":"hookq","format":"16:9"}` (any subset). Scripts without `style` still render (auto plan; ep-1 pt-BR resolves to the original neon look).

## Writing a script that uses the new types
Mix 3–5 different visual types per video (not only bars/big); open with hook/hookq/shock, one pattern interrupt around scene 2, `versus`/`beforeafter`/`mythfact` for contrast, `code`/`flow`/`chat` for how-it-works, `race`/`statgrid`/`donut` for numbers, `cta` to end. Keep text short: long text shrinks, then wraps, then is clipped with an ellipsis (the checker still passes, so read the stills).

## Notes
- Audio cache path is now `out/audio/<script-file-name>/NNN.mp3` (was hard-coded `tokens.<lang>`, which would have reused ep-1 audio for ep 2–5).
- Stitch MCP project "AutoViral Scenes v2" holds the first layout reference; two later theme/catalogue generations timed out and were not retrieved, so the 10 themes/22 templates are coded directly from the style guide.


## Illustration kit + visual director (added 2026-12-02, "make visuals match what is said")
Reference study: frames of the two owner sample videos (Quantization, CUDA) were extracted once to `out/ref/{q,c}` (+ `sheet_*.png`). Formula learned (recreated, not copied): persistent topic mock-ups (laptop+terminal, RAM/VRAM slot bars, bit/byte cells, number lines, CPU/GPU core grids, code window with highlighted line, library/runtime pipeline), ONE big yellow caption pill per scene, subtitle with highlighted key words, red error states vs green OK, "?" placeholders, recap list, cliffhanger with Like/Share/Save. Side-by-side: `out/preview/compare_1.png`, `compare_2.png`; all 36 scenes of the gold script: `out/preview/sheet_tokens_en_all.png`; kit catalogue: `sheet_kit.png`.

One scene type does it all: `{"v":"vis","step":2,"say":"...","sub":"... *highlight* ...","caption":"BIG KEY PHRASE","tone":"yellow|red|green|cyan","headline":["hook","lines"],"tag":"[concerned]","visual":{"kind":"...", ...params}}`.
`*word*` in `sub` = yellow highlight (never in `say`: TTS reads `say`). `caption` is the bottom-anchored pill, `headline` big hook text on top; the visual is centred between them and collision-checked.

Native kinds (kit.py): `laptop` {lines,status ok|error|loading,progress,title} · `editor` {file,lines,hl} (syntax highlight, typing) · `membar` {label,total,unit,segments[{label,value,color}]} (overflow turns red) · `ctxgrid` {cells,cols,segments[{label,count,color}],drop,drop_label} · `tokenize` {pieces,text,count_label} · `bits` {token,id,bits,label} · `network` {layers,in,out} (animated signal) · `cpugpu` {a,b={name,cores,color,note}} · `flowicons` {nodes[{icon,label}]} (icons: user tokens brain file api agent db cloud server key chip gpu ram folder + all scene icons) · `bars` {items[{label,value,color,note}],unit,log,limit} · `equation` {terms[str|{t,s,c}]} · `cache` {rows[{label,hit,cost}],saved} · `agent_loop` {nodes,center}.
Any other template name is also a valid `kind` and receives the same area: donut gauge counter race versus statgrid timeline flow chat table mascot quote tipcard beforeafter mythfact steps code shock iconrow chips hookq cta.

Gold standard: `render/tokens.en.json` (31 scenes, ~115 s, 23 distinct visual kinds, storytelling voice: LEGO bricks + a desk). Old 16-scene version: `render/legacy/tokens.en.v1.json`; its Brian audio moved to `out/audio_old/tokens.en.v1/` (new script = new narration; audio cache is now hash-stamped, so a changed `say` regenerates only that scene).
Other languages: `python3 render/render.py --i18n render/tokens.en.json pt-BR` writes `tokens.pt-BR.v2.json` (`"base":"tokens.en.json"` + say/sub/caption/headline/visual texts to translate); at load time the base visuals are deep-merged, so layout/animation stay identical and only words change. (Old pt-BR/de/fr files are untouched until translated.)

### Visual-director checklist (`python3 render/render.py --direct render/tokens.en.json`, warnings only)
28-45 scenes · 70-150 s · each scene 3-6 s (≈ 6-10 spoken words, never > 14) · storytelling voice, no jargon, ONE memorable number (see prompts/style.md → Voice & tone) · hook ≤ 5 s with headline + mock-up · pattern-interrupt (shock/stamp) in scenes 1-4 · every scene has a `visual` that shows what is being said · few numbers in the sentences (one memorable figure), concrete things in the pictures · a different visual kind than the previous scene · mid-video question · recap (steps titled RECAP) · last scene = cliffhanger/cta. 
Limits: scenes are single-state visuals (no persistent cumulative "stage" like the reference, where panels stay and fill across scenes); that would be the next upgrade.


## Voice (owner decision)
Voice **Adam** (ElevenLabs premade `pNInz6obpgDQGcFmaJgB`, set for every `EL_VOICE_*` in `.env`), model `eleven_v3`, audio tags per scene (`tag` field or TAGS by type). Speed is changed AFTER generation with ffmpeg `atempo` (free, no characters): `render/voice.json` -> `tempo` per format (9:16 Shorts 1.22, 16:9 longform 1.15) and `lang_override` per language (e.g. `{"de":1.15,"fr":1.15}` if hard to follow). The cached eleven_v3 mp3 (`out/audio/<script-name>/NNN.mp3`, stamped by text hash in `NNN.txt`) is never modified; the sped-up WAV is made in the work dir at render time, and scene durations / subtitles / transitions are computed from the sped-up audio. `--direct` uses the same tempo for its duration estimate. Changing `voice.json` re-times videos without re-voicing.

## Translations of the gold script (2026-12-02)
`render/tokens.{pt-BR,de,fr,vi}.v2.json` = `"base":"tokens.en.json"` + translated say/sub/caption/headline/visual texts (storytelling voice, same 31 visuals). Render with e.g. `python3 render/render.py render/tokens.de.v2.json out/tokens.de.v2.mp4` (audio cache dir = `out/audio/tokens.de.v2/`). The old `tokens.<lang>.json` (16 scenes) are unchanged. `--direct` OK for all, `--check` 0 collisions. Spot-check wording with a native speaker before publishing.


## Brand logos (render/assets/logos + templates/logos.py)
**Rule:** whenever the voice-over names a product, the scene shows THAT product's logo (or an honest neutral badge). `--direct` enforces it.
- Library: `render/assets/logos/*.svg` = Simple Icons (CC0 files; pinned v16.30.0, `openai` from v15.0.0 because later releases dropped it; downloaded once with curl from cdn.jsdelivr.net/npm/simple-icons@<version>/icons/<slug>.svg) + `registry.json` (41 products: id, display name, aliases in any language, brand colour hex, file, source/version/licence note, `case:true` for ambiguous words such as "Cursor"/"React"/"Meta" which only match with that capitalisation). Products with no icon (VS Code, Groq, xAI Grok) get a NEUTRAL text badge (initials in slate + exact name) - we never draw look-alike logos. To add a product: drop `<slug>.svg`, add an entry in `registry.json` (or edit `templates/_make_registry.py`). Contact sheet: `out/preview/sheet_logos.png` (`render.py --sheet logos out/x.png`).
- The rasteriser is our own (SVG path -> PIL polygons, even-odd, 4x supersampling): no cairo/inkscape needed on GitHub Actions.
- Scene JSON: `"brand": ["claude","chatgpt"]` forces the list, `"brand": []` shows none, omitted = AUTO-DETECT from `say`/`sub`/`caption`/`headline` via aliases (longest alias wins: "Claude Code" before "Claude"). `brand_ok: [ids]` whitelists a logo the voice-over does not name (e.g. the mascot of a demo). Logos appear as a chip strip (tile + name) at the top of the visual area, inside the safe area, centred between headline and caption, collision-checked; kind `brands` {items:["chatgpt","claude",{id,label}]} shows big tiles; `iconrow` items and `flowicons` nodes accept `"brand":"docker"` to use the logo instead of a generic glyph.
- Honest mock-ups (generic, not copies of any vendor UI): `chatui` {brand?,title?,msgs[],placeholder?}, `cli_agent` {brand?,title?,prompt,steps[]} (terminal window with prompt box and tool-call steps), plus `laptop`, `editor`, `membar`, `ctxgrid`. Do not invent features, prices or screenshots.
- Lint (`python3 render/render.py --direct <script>`): prints the table "product mentioned <-> logo shown" per scene and exits 1 with `ERROR` if (a) a mentioned registry product has no logo (legacy non-`vis` scene types can never show one), or (b) a logo is shown that the voice-over does not mention (wrong logo).
- Trademark note (put in every video description, all languages): "Product names and logos are trademarks of their respective owners; they appear only to identify the products being explained. No affiliation, sponsorship or endorsement is implied." (EN) / "Los nombres..." etc. Use product identity inside explanatory content only; no endorsement claims.
- Applied: tokens ep 1 (EN + pt-BR/de/fr/vi v2: new scene 3 "It happens in ChatGPT, Claude, Gemini" with the three logos) and ctx-tips scene 4 (CLAUDE.md -> Claude logo, 5 languages). Other ep 2-5 scripts mention no registry product; they are still the old 14-scene format and need a rewrite in the `vis` format (see prompts/style.md).


## Real screenshots (`shot`) - contract in docs/SHOTS.md
Scene: `{"v":"vis","say":..,"sub":..,"shot":{"id":"ep2-caching-pricing-docs","zoom":1.6,"focus_box":[x,y,w,h],"caption":"PILL","frame":"browser|phone|none"}}` (boxes normalised 0-1). `id` -> `render/assets/shots/manifest.json`. Rendered by `visual.kind = shot` (templates/kit.py): rounded card with shadow inside the content zone (9:16 <= 640 px wide, 16:9 fits the zone), browser frame = top bar with dots + host only (terminal captures: `none`), Ken-Burns from the full image to a crop around `focus_box` (+10% padding, zoom <= 2.2; if the derived zoom would be < 1.3 it starts already cropped), manifest `highlights` fade in after the zoom starts (3 px yellow box + glow + optional label chip, same transform), mandatory source-credit chip bottom-left inside the card ("Publisher - host"). Card, credit chip, host and label chips are registered for `--check` (fixtures `vis_shot`, both formats, 4 font faces). Unknown id / missing file -> warning + fallback to the scene's `visual` (or a plain card), never a failure. `shot.caption` becomes the normal caption pill unless the scene has its own `caption`.
Description helper: `python3 render/render.py --attrib render/<script>.json ...` prints "Screenshots: <attribution> (captured <date>) | ..." for every used `shot.id`; `--direct` warns on unknown ids / missing files. We never draw over screenshots except the highlights.


## Content-value lint + sources chip (CONTENT-STANDARD)
- `--direct` prints `WARNING: N/M scenes carry no new information` (info_score = +1 each for: a number in say/caption, a named product/real screenshot/source, real code or command on screen, a data visual whose labels contain values, a concrete named example). Exempt: scene 0, `hookq`, `steps` (recap), `cta`. Warning only; fix by replacing generic sentences with a number/command/comparison/real screenshot.
- Kind `sources` {title?, items:[{"shot":id} | {"label","publisher","host","date"}]}: end-of-video source chips (title, publisher - host, "checked <date>"); shot items read `render/assets/shots/manifest.json`. Put it before the cliffhanger. Tokens ep 1 (all 5 languages, 34 scenes) now has a real-docs `shot` scene ("working memory", Anthropic docs) and a closing `sources` scene.
- Still open for a "value" rewrite: ep 1 is mostly the beginner story; the expert layer (limits, measured numbers, trade-offs) and ep 2-5 rewrites need researched, sourced content from the scripts sessions.

## Motion smoothness (owner complaint: "hơi giật", 2026-12-02)
Cause measured on the first EN render: >100 identical-frame stretches (all animation ended ~1 s into a 3-4 s scene). Fixes in render.py:
- Always-on subtle motion (video render only; stills/--check stay static): background pattern drifts with absolute time (grid/dots/scanlines/diagonals/pixels, flicker-free), whole-frame Ken-Burns push-in 1.00 -> 1.035 over each scene (easeInOut, around the content centre, HUD/subtitles drawn on top unzoomed) + ~2 px float, card glow "breathing" (box glow pulses), terminal cursors blink. Content never freezes.
- Transitions 0.35 s: `fade` = crossfade + small 28 px slide-in, `slide`, `wipe`; style `"cut"` is now a 0.15 s crossfade (no jarring hard cut); `"hard"` = real cut. Entrance animations keep easeOutCubic/pop/spring presets with 0.15-0.3 s stagger; subtitles fade in 200 ms.
- Timing with tempo: every scene's length = its audio AFTER atempo + 0.45 s, the voice track is padded to exactly that length per scene, so subtitle/scene changes follow each sentence (error < 1 frame, 33 ms).
- Tools (no video file): `python3 render/render.py --freeze render/tokens.en.json 12 6` (30 fps, in memory; FAIL if any run of byte-identical frames > 0.4 s; keep windows <= 8 s to spare the Mac) and `--strip render/tokens.en.json 13 out/preview/strip.png` (10 fps x 5 s contact strip). Measured on tokens.en @12 s + 4 s: longest identical run 0.00 s. Cost ~36 ms/frame (~2 min for a 100 s video on Actions).
- Not done: count-up/bars still finish early inside the scene (the global motion keeps the frame alive, but a per-visual "keeps running" pass would be a later polish).

## Trying another voice on Actions
`render-video` workflow input `voice_id` (optional): overrides every EL_VOICE_* for that run and caches audio in `out/audio/<script>.v-<first 10 chars of id>/` (Adam's cache untouched; tempo still from voice.json). Scripts: `langs` now accepts suffixes like `vi.v2` (-> `tokens.vi.v2.json`, output `tokens.vi.v2.mp4`). Example: slug `tokens`, langs `vi.v2`, voice_id `bIHbv24MWmeRgasZH58o`.

## Karaoke captions (Shorts/Reels) + SRT/VTT
- Config `render/voice.json` -> `subtitles["9:16"] = {karaoke:true, mode:"chunk", burn_in:true}`, `subtitles["16:9"] = {karaoke:false, mode:"sentence", burn_in:true, word_highlight:false}`, per-language override in `subtitles_lang_override` (`{"vi":{"9:16":{"karaoke":false}}}`), CLI `--karaoke on|off`, `--sub-mode`.
- Look (9:16, `vis` scenes): 2-4 word chunks, <= 2 lines, 52 px (shrinks to 36), heavy black outline, current word accent colour + 1.08 pop (120 ms ease), read words bright, unread dim, keywords (`*highlight*` in `sub`) and numbers yellow, 100 ms fade-in / 80 ms fade-out between chunks, centred slightly left, captions sit in y900-1060 (about 220 px above the bottom edge: clear of platform UI; content zone shrinks to y170-880 for these scenes). Legacy non-`vis` scenes keep the old caption bar. Never covers logos/screenshots because they live in the content zone.
- Word timing: ElevenLabs `/with-timestamps` (same character cost) is requested first; the alignment is cached as `NNN.align.json` next to the mp3 and mapped from the spoken text (with audio tag offset) to the displayed `sub` words, divided by the tempo factor. If the endpoint/model refuses (eleven_v3 support is UNVERIFIED), the plain endpoint is used and timing is estimated from syllable weights inside each scene's audio length (punctuation pauses included). Not handled: CJK/Thai segmentation and RTL (word = whitespace token).
- Longform: sentence captions (1-2 lines); `word_highlight:true` tints the current word; set `burn_in:false` to ship only the uploaded captions.
- Every render also writes `<video>.srt` and `<video>.vtt` (one cue per scene, first spoken word -> just after the last); `python3 render/render.py --srt render/tokens.en.json out/dir` makes estimated ones without rendering. Upload the .srt/.vtt as YouTube captions (SEO/accessibility); Shorts keep the burned-in karaoke.
- Lint: `--direct` and `--check` assert <= 2 lines, <= 5 words per chunk and that every chunk box stays inside the safe caption zone (right margin kept free).

## Audio guard (never a silent video)
Cause of the silent "Will" run: ElevenLabs 401 `quota_exceeded` -> old code warned and wrote a silent video with estimated timing, job "success". Now:
- Missing audio / TTS error / quota -> `render.py` exits non-zero (`ERROR: AUDIO MISSING ... ELEVENLABS QUOTA: <api body>`); allowed silent only with `--silent-ok`.
- Before any API call: characters of uncached scenes (hash-stamped cache) are compared with the shared monthly counter (`render/tts.py`, `EL_MONTHLY_BUDGET`); not enough -> exit 3 `ELEVENLABS BUDGET: N needed, M left` without spending leftover credits.
- `--fallback-free` (workflow input `fallback_free`): if the budget is short or ElevenLabs fails, the WHOLE video is voiced with free edge-tts (one consistent voice, tempo from voice.json) and the artifact is named `*.tempvoice.mp4`.
- Every render writes `<video>.audio-stats.json` (mode, cache hits/rate, chars needed, el used/limit/left, api error, tempo); the workflow prints a table in the job summary and uploads mp4/srt/vtt/stats. Per-scene log line `[audio] scene i: Xs x atempo 1.220 -> Ys`.
- Tests: `python3 render/test_audio.py` (offline, spends nothing): 10 s mock voice -> 8.20 s at 1.22; no audio -> exit 2; `--silent-ok` -> exit 0; short budget -> exit 3. The 112 s vs 85 s mismatch was the silent video's estimated timing, not a tempo bug (tempo is applied to every cached/new mp3, also with `voice_id`).

## Viral karaoke v2 + credit-saving protocol (2026-12-02)
- Captions (9:16 `vis` scenes): bundled heavy condensed font **Anton** (`render/assets/fonts`, OFL; Latin + Vietnamese verified) in CAPS (`subtitles["9:16"].upper`), 1-3 words / <= 18 characters / ~0.3-0.6 s per chunk, 7 px black outline + drop shadow, centred slightly left at ~62-72% of the height (captions y790-952, content zone y170-780, bottom ~330 px clear), <= 2 lines, current word yellow + 1.12 "pop" (ease-out-back 120 ms) exactly at its start time, other words white, numbers/`*keywords*` cyan accent, instant chunk swap with an 80 ms scale-in (no fade/flash), captions drawn after the scene transition so they never ghost. Starts at 0.0 s. Emoji: not done (fonts lack colour emoji). Demo strips: `out/preview/karaoke_viral_strip.png` (10 fps x 5 s) and `karaoke_viral_frames.png`.
- Credit saving: (1) audio cache is content-addressed: `out/audio/_by_text/<sha1(text+tag | voice id | model)>.mp3` (+ `.align.json`), so fixing one sentence re-voices only that sentence and inserting/moving scenes costs nothing; old per-script `NNN.mp3` files are adopted automatically. (2) tempo, karaoke, hook/visual changes never touch audio (ffmpeg on the cache). (3) `--estimate-only` / workflow input `estimate_only` prints characters needed, uncached scenes, budget left, tempo - no TTS, no render. (4) workflow default langs = `vi.v2` only; `--voice-sample LANG "one sentence < 150 chars" [voice_id]` for trying a voice. (5) `fallback_free` uses edge-tts for experiments. (6) job summary + `*.audio-stats.json` list chars needed / generated now / used / left / cache hit rate.

## Video stages: silent draft first, voice LAST (owner rule)
`python3 render/render.py <script>.json out/x.mp4 --stage draft|final` (CLI default `final`, which refuses to run without `--approved` / `APPROVED_VISUAL=true`).
1. **draft** (0 TTS characters, one language first = vi): timing estimated from the text (`SPEECH_WPS` per language x voice.json tempo), karaoke/captions follow it, DRAFT chip + clock (bottom-left), optional `--draft-music`, outputs `<base>.draft.mp4` (no audio stream; checked), `<base>.draft.timing.json` (per scene start/dur + word times, reused by the final stage for comparison), `<base>.draft.sheet.png` (one frame per scene), `.draft.srt/.vtt`. `--no-video` = only timing + sheet (cheap, local).
2. **approval** (owner/admin): visuals, captions, pacing.
3. **final** (`--approved`): runs the credit-guard (`--estimate-only` first in the workflow), voices scenes (sentence-level cache), alignment, rebuilds the timeline from the REAL durations (visuals identical, scenes just stretch/shrink), tempo, exact karaoke, `.srt/.vtt`, then lints that the audio is audible (mean volume > -50 dB, else exit 1).
4. Workflow `render-video`: inputs `stage` (default draft), `approved_visual` (must be `true` for final), draft = exactly one language; draft job fails if the mp4 has an audio stream.
5. Review-queue state file `out/state/<script>.json` (written by render.py; admin-ui/news-pipeline read it):
```json
{"script":"tokens.vi.v2","state":"draft_silent","history":[{"state":"draft_silent","at":"2026-12-02T10:00:00"}],
 "draft":{"mp4":"out/tokens.vi.v2.draft.mp4","timing":"out/tokens.vi.v2.draft.timing.json","sheet":"out/tokens.vi.v2.draft.sheet.png","seconds":97.3,"chars_spent":0,"at":"..."},
 "visual_approved":{"by":"owner","at":"..."}, "final":{"mp4":"out/tokens.vi.v2.mp4","mode":"elevenlabs","chars_generated":1408,"at":"..."}}
```
States: `draft_silent` (render.py) -> `visual_approved` (set by admin/review queue) -> `voiced` (render.py after final) -> `final_review` -> `approved` (queue). render.py only writes `draft_silent` and `voiced`; the others belong to the queue. **QC gates (docs/QC-GATES.md)**: `draft_silent` is allowed only with `qc_pre` >= 92 and no critical fail; `final_review` only with `qc_post` >= 92 and no critical fail (and complete run). Otherwise the item is `qc_failed` with the fix list from the QC JSON.

Vietnamese fonts: Menlo/DejaVu-mono lack many tone-mark glyphs (tofu boxes in HUD/caption pills were found in the first draft sheet). For `lang: vi` render.py now uses the sans face for labels and bundled IBM Plex Mono (`assets/fonts`, OFL) for code windows; karaoke uses Anton (full Vietnamese). Known gap: arrows/check glyphs inside vi code windows.

## Checking with the Linux fonts the Actions runner uses
Mac-only calibration hid overflows (QA, 2026-12-02: German token chips poked out of the margins on Linux). Production fonts on the runner: Liberation Sans/Serif (first choice now, Helvetica-like metrics) then DejaVu; mono = DejaVu Sans Mono; captions = bundled Anton; Vietnamese code = bundled IBM Plex Mono. Emulate the runner locally: download the Liberation 2.1.5 and DejaVu 2.37 ttf archives into a folder laid out as `<dir>/liberation/*.ttf` and `<dir>/dejavu/*.ttf`, then
`AUTOVIRAL_LINUX_FONTS=<dir> python3 render/render.py --check render/*.json` (Mac font paths are skipped, only those files are used). Verified 0 collisions with (a) Liberation+DejaVu and (b) DejaVu only (the widest case) and with the Mac fonts. Fixes: legacy `tokens` chip rows now include the 12 px spread animation in the wrap width and shrink the font until each chip fits; `chips` template same; hook-as-`shock` line pitch 1.3.
