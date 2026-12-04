# UI plan: visuals and layout, mobile + desktop (reviewed 2026-12-04 on the live site, English, dark)

Order follows the owner's request. Language mixing is handled by the SEO session, not here. Admin is behind Cloudflare Access and was not reviewed.

| # | Page | Problem | Fix | State |
|---|------|---------|-----|-------|
| 1 | /guides/ | cards were gradient + icon + one word | per-article cover from its own table/code/steps/checklist (site/art.py) | done |
| 2 | /resources/ | CSS "paper" mock: cut words, white-on-white title | the sheet's own diagram, else art from its text | done |
| 3 | home | no visual problem seen above the fold; lower sections not reviewed | review full scroll | open |
| 4 | /apps/, /tools/, /apps/* | no bottom tab bar on phones (every other page has it) | add the shared tab bar to apps pages | done |
| 5 | /apps/ | search toolbar has a darker box on the page gradient | transparent toolbar when not stuck | open |
| 6 | /apps/compare/ | tall empty cards, "$2/$10 · $2/$10" unlabelled | labelled price bars from data/models.json | done |
| 7 | /about/, /partnerships/ | text only; collapsed TOC box floats mid-page on partnerships | fact tiles from real counts; move TOC up | open |
| 8 | /search/ | plain link list, no type or thumbnail | type chip + cover thumbnail | open |
| 9 | guide pages | og:image is still a title card (default image for ar/hi/th); in-body figures are plain boxes | raster the cover to 1200x630; restyle figures | open |

Not verified yet: light theme, 1280 px full scroll, non-English layouts of the new covers on the live site, Lighthouse after the covers.
