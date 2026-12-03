# Third-party brand logos — REAL logos since 2026-12-03 evening (owner decision, CLAUDE.md commit 26a5c888)

**Rule:** products are shown with their real logo (nominative use: to identify the product the scene talks about), on a neutral
card in the brand's official colour, exact product name next to/under it. Never our own branding, never implying endorsement,
never a letter placeholder or a look-alike icon. No brand terms are accepted by us. Details: `docs/CONTENT-STANDARD.md`
("Real products on screen").

| What | Source | Licence |
|---|---|---|
| Logo SVG files in `render/assets/logos/*.svg` | Simple Icons v16.30.0 (https://github.com/simple-icons/simple-icons); `openai.svg` from v15.0.0 (removed from later releases) | Icon files CC0-1.0; the marks remain trademarks of their owners (Simple Icons disclaimer) |
| Official colours | `hex` field of the same Simple Icons release (registry.json); ChatGPT/OpenAI drawn black as in their apps; Gemini gradient #4796E3 → #9177C7 → #CA6673 | — |
| Products without a Simple Icons icon (VS Code, Groq, xAI Grok) | no logo drawn: neutral card with the exact product name in Inter | — |

Adding a brand: only CC0/public-domain SVG sources (Simple Icons first); drop the file in `render/assets/logos/`, add the
entry (name, aliases, hex, file, source, version) to `registry.json`, list it in the table above if it is not from Simple Icons.

History: 2026-12-03 morning the owner chose text-only wordmarks (official press-kit terms were not accepted);
the same evening the owner reversed it: real logos, nominative use, CC0 icon files, no brand terms accepted.
