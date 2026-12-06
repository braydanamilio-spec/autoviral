# UI upgrades: audit, fixes, open-source options

## Live audit 2026-12-06 (aistepguide.com)
Method: same-origin iframes at 375 / 768 / 1280 px, dark + light, English + vi, de, ja, ar (RTL); 9 page types (home, guides hub, guide, tools hub, 2 tools, 404, search, privacy) = 198 loads. Checked: horizontal overflow, broken images, text < 12 px, WCAG contrast, touch targets < 44 px. Spot screenshots at 375 (home, tools, ar guides) read by eye.

| Finding | Count | Status |
|---|---|---|
| Horizontal overflow | 0 | none |
| Broken images | 0 | none |
| Text < 12 px: language headings (11 px), footer headings (11.2), bottom-nav labels (11), tags/Free pills (11-11.5), TOC summary (11.8) | every page | fixed: .75rem |
| Touch targets < 44 px (<= 1024 px / coarse pointer): logo, theme button (36), language button (32-36), language search + list (40-41), main nav (34-36), chips, small buttons, share buttons, Listen, tabs, summaries | every page | fixed: min-height 44 |
| Light theme step numbers `.pn` contrast 2.3:1 | home | fixed: mixed with `--text` (token based, no new hex) |
| `.dside` filter links/buttons on /apps/ (38 px), `a.chip` on tool pages (36 px) | tools | open: stylesheet belongs to the apps bundle (apps session) |
| In-text breadcrumb links 16 px high | all | accepted (WCAG 2.5.8 inline-link exception) |
| Contrast "failures" on nav in light theme, bottom nav | n/a | false positives (translucent backgrounds), real ratio >= 4.5 |

Added: `@view-transition{navigation:auto}` (native cross-document fade, motion-safe, 0 bytes of JS).

## Open-source options (licence checked in each repo's LICENSE file, 2026-12-06)
| Repo | Licence | Use | Verdict |
|---|---|---|---|
| CloudCannon/pagefind | MIT | static full-text search UI + index, ~30 KB JS, wasm index per language | candidate for /search/ if the home-grown index gets too big; not now (new runtime) |
| dequelabs/axe-core | MPL-2.0 | a11y rules, already used by `tests/` axe report | keep as test dependency only (not shipped to visitors) |
| GoogleChromeLabs/quicklink | Apache-2.0 | viewport link prefetch, 1 KB | skipped: native Speculation Rules do the same, but need a CSP hash change; revisit with security |
| instantpage/instant.page | MIT | hover prefetch, ~1 KB | skipped, same reason |
| lovell/sharp | Apache-2.0 | AVIF/WebP covers | skipped: covers are SVG, photos are rare |
| GoogleChrome/lighthouse-ci | Apache-2.0 | already in CI | in use |
| Noto CJK / Noto Sans (OFL) | OFL-1.1 | fonts | already loaded; keep `font-display:swap` and subsets |
Rule: only free, tiny, no new runtime on pages. Nothing was added to page JS in this pass.
