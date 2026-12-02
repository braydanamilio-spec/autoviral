# Style guide (distilled from reference videos — recreate the FORMULA, never the content)

Output: a JSON video script. 9:16, 60–120s, 25–40 scenes, 1 concept, 1 analogy, 1 hard number per step.

Structure:
1. `hook` (≤5s): pain + emoji, concrete ("Claude Code gasta tokens à toa? 💸").
2. `interrupt` (~3s): stamp "PARE!" + teaser of the trick.
3. `steps` ×3–4: each has `title` (①…), 2–4 `scenes`; each scene = one visual + one short narration sentence (≤14 words) + optional big number.
4. `midQuestion`: one curiosity question before the last step.
5. `recap`: 3–4 line summary.
6. `cliffhanger`: "Próximo episódio" + riddle/comment CTA.

Rules: simple words, short sentences, numbers over adjectives, no unverifiable claims, cite source for news, original wording, no copying any creator's script. News: state date + source name; label opinion.

Scene visual types (renderer components): `terminal`, `bigNumber`, `bars`, `grid`, `compare`, `stamp`, `checklist`, `question`.

Layout rules (render.py): 720×1280, side margin 40, HUD y<150, content y170–1000, subtitle zone y1030–1210 reserved (nothing else may enter). No element boxes may overlap; run `python3 render/render.py --check render/*.json` after any scene/script change.


## Voice & tone (owner decision 2026-12-02): short, friendly STORYTELLING, not expert jargon
- Sound like a friend telling a story, not a tech lecturer. Open with a situation or question everyone knows ("Ever told your AI something, and it forgot?").
- Short everyday sentences: <= 10 words each (hard limit 14), one idea per scene, no jargon in `say`. Explain a technical word with a close-to-home example (token = LEGO brick, context window = a desk, cache = a bookmark).
- Almost no statistics. Keep ONE memorable number per video (e.g. "one token is about four letters"). Prefer words like tiny / small / big / huge; show quantities in the picture, not in the sentence.
- The picture must show what the sentence says (scene.visual), the caption is the one big takeaway, `*highlight*` the 1-2 words in `sub` that carry the meaning.
- Structure unchanged: hook situation -> "wait, it's not your fault" interrupt -> 3-4 steps (each: analogy, picture, consequence) -> question -> easy fixes -> recap -> next-episode riddle.
- `python3 render/render.py --direct <script>` lints this: sentences >14 words, jargon words, number-dense scenes, repeated visual kind, missing recap/cliffhanger.
