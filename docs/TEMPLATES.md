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
