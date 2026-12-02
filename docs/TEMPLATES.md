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
