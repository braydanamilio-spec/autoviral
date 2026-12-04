# UI plan: visuals and layout, mobile + desktop (reviewed 2026-12-04 on the live site, English, dark)

Order follows the owner's request. Language mixing is handled by the SEO session, not here. Admin is behind Cloudflare Access and was not reviewed.

| # | Page | Problem | Fix | State |
|---|------|---------|-----|-------|
| 1 | /guides/ | cards were gradient + icon + one word | per-article cover from its own table/code/steps/checklist (site/art.py) | done |
| 2 | /resources/ | CSS "paper" mock: cut words, white-on-white title | the sheet's own diagram, else art from its text | done |
| 3 | home | no visual problem seen above the fold; lower sections not reviewed | checked 375 and 1280 px (top and middle): no fix made | no change |
| 4 | /apps/, /tools/, /apps/* | no bottom tab bar on phones (every other page has it) | add the shared tab bar to apps pages | done |
| 5 | /apps/ | search toolbar has a darker box on the page gradient | translucent header-style background with blur | done |
| 6 | /apps/compare/ | tall empty cards, "$2/$10 · $2/$10" unlabelled | labelled price bars from data/models.json | done |
| 7 | /about/, /partnerships/ | text only; collapsed TOC box floats mid-page on partnerships | fact tiles counted at build; TOC collapsed below the intro | done |
| 8 | /search/ | plain link list, no type or thumbnail | type label on every hit + guide cover thumbnail (instant matches; full-text hits keep text only) | done |
| 9 | guide pages | og:image is still a title card (default image for ar/hi/th); in-body figures are plain boxes | og:image = the cover rasterised to 1200x630 (Pillow); ar/hi/th keep the default image (no text shaping). In-body figures redrawn (rail, fact cards, checklist) with phone variants and RTL mirroring | done (ar/hi/th og still default) |

Checked on the live site: resources, compare, apps tab bar, about, partnerships, search, one og:image, in-body figures (en dark/light mobile and desktop, ar mobile light).

Not verified: hi/th/ja figures on the live site, Lighthouse on the commit with the new figures. Figures keep a dark card in the light theme. public/ is 79.7 of the 80 MB budget: it will cross it as scheduled articles publish.
