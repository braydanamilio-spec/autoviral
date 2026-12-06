# Ad placement (AdSense-ready, OFF by default)

Nothing ad-related ships today: `site/config.json -> ads` has `enabled:false`, empty `publisher_id`. No AdSense code, no `<aside class="adslot">`, no consent banner, no layout shift. Owner steps to go live: see `docs/ADS-READINESS.md` §5. Preview layout without an account: `ADS_PREVIEW=1 python3 site/build.py`.

## Slots (guide articles only)
| Slot | Where | Size (fixed min-height, CLS 0) | Shows when |
|---|---|---|---|
| `middle` | after paragraph 4 of the article body | 280 px | article has > 9 paragraphs |
| `end` | after sources, end of article | 280 px | always (article) |
| `side` | top of the desktop sidebar, above the table of contents | 600 px | viewport >= 1060 px only, never sticky on its own, `display:none` on mobile |

Max 3 per page (2 on mobile). Every slot: `<aside class="adslot" data-ad min-height aria-label>` + visible localized "Advertisement" label (15 languages). The download button and share bar are never within 260 chars of a slot (the sidebar slot sits ABOVE the TOC, the download card is below it).

## Never a slot on
home, topic/hub pages, `/tools/`, tool pages, `/apps/*`, search, 404, offline, contact, about, privacy, terms, cookie, disclaimer, DMCA, accessibility, affiliate/AI disclosure, resources, admin, account, any `noindex` page, any page with fewer than 400 words of text per slot (content outweighs ads).

## Enforcement (tests)
- `tests/check_ads_policy.py` builds twice: (1) ads OFF = no `adslot`, no `adsbygoogle`/`googlesyndication`, no consent banner anywhere; (2) `ADS_PREVIEW=1` = slots only on `guides/<slug>/` pages, then `site/seo_audit.py` rules: indexable page, `min-height`, label, <= 3 slots, >= 400 words (CJK/Thai: chars/3) per slot, no `<button>`/`.btn`/`.cta`/`<form>`/`<input>`/`<nav>`/`download=` adjacent. Run before enabling ads: `python3 tests/check_ads_policy.py` (~75 s).
- Enabling ads still requires the owner steps (publisher id, CSP, privacy wording, Google CMP for EEA/UK/CH). No auto ads, anchors, vignettes or interstitials.
- After going live re-check CLS = 0 and LCP unchanged in Lighthouse; drop the `side` slot first if either regresses.
