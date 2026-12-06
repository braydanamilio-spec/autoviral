# GO-LIVE — is the web ready to be public? (audit 2026-12-06, live aistepguide.com)

Pass = verified live today or by a gate that ran green on main today. Fail = fixed in this change or owner step in `docs/HANDOFF.md` §15. Nothing here loosens a gate.

## Verdict
**Ready to be public** (indexable, secure, fast, 15 languages). Two legal gaps need the owner before targeting DE/AT/CH and FR audiences with promotion: the Impressum (de) and Mentions légales (fr) still have placeholders (pages are published but `noindex`, out of hreflang and sitemap, so nothing wrong is indexed). No ads, no tracking cookies, so no consent banner is required today.

## 1. Whole site
| Area | Result | Evidence |
|---|---|---|
| Privacy policy, 15 languages | Pass | `site/content/*/pages` privacy pages; states no ads, no tracking cookies, cookieless Cloudflare Web Analytics, localStorage `lang`/`theme` |
| Cookie policy vs real behaviour | **Fixed** | All 15 cookie policies said "no analytics" while the site loads Cloudflare Web Analytics (cookieless, in the privacy policy). Now both say the same |
| Consent banner (EU/UK, Brazil LGPD, VN) | Pass (not needed now) | Banner exists in code, only when ads are enabled (`consent_html`, `docs/ADS-READINESS.md`); today: no cookies, no ads, analytics without cookies or cross-site tracking. Before enabling ads: Google CMP (TCF) for EEA/UK/CH and the policy text change in ADS-READINESS §2 |
| AI disclosure | Pass | `/ai-content-disclosure/` in 15 languages, linked from every article's "how we write" box (`seo_policy.py`) |
| Affiliate disclosure | Pass | `/affiliate-disclosure/` in 15 languages |
| Impressum (de) | **Owner** | `[PLATZHALTER]` for name/address/etc. (§ 5 DDG). Page `noindex`, not in sitemap |
| Mentions légales (fr) | **Owner** | `[À COMPLÉTER]` (LCEN art. 6 III). Same handling |
| Terms, disclaimer, copyright/takedown, accessibility | Pass | present in every language |
| Security headers | Pass | live: HSTS 1y, nosniff, X-Frame SAMEORIGIN, COOP/CORP, Referrer-Policy, Permissions-Policy, CSP (header allows inline for the 3rd-party pages; each static page also pins its inline scripts by sha256 in a `<meta>` CSP, no `unsafe-eval`) |
| Redirects | Pass | http→https 301, www→apex 301, `/index.html` 308, `/guides`→`/guides/` 308, trailing slash canonical |
| 404 | Pass | unknown path returns 404 in all 15 languages (checked) |
| robots.txt | Pass | `Allow: /`; `/search/`, `/account/`, `/trap/` disallowed; both sitemap lines |
| Sitemap | Pass | `sitemap.xml` 1,525 URLs + `sitemap_index.xml`; hreflang symmetric (`seo_audit.py`, `check_seo_live.py`) |
| Canonical / hreflang | Pass | `seo_audit.py` FAIL=0 in CI; live sample in seo-watch |
| SEO policy / seo-watch | Pass | latest `seo-watch` green (docs/SEO-POLICY.md); no cloaking, hidden text, thin pages |
| Speed / Core Web Vitals | Pass | `lighthouse` gate (>= 0.95) green on the live deploy today |
| Accessibility (axe-core 4.14.1) | **Fixed** / report only | First live report (site-qa #201, 36 views): `link-name` on the logo link in light theme (the visible logo is `alt=""`; link now has `aria-label`), and `color-contrast` 177 nodes on 5 mobile views, all inside `.rv` blocks that are still fading in when axe runs (opacity 0, not a real contrast problem). axe now runs with reduced motion and also at 768 px (tablet); the next site-qa run confirms. Hover on the selected language and 10.5 px nav text were fixed earlier by the UI session (`impeccable-findings`) |
| Console errors / layout / i18n | Pass | `site-qa` green (home, guides, apps hub, tools, 404, 15 languages nightly, Chromium + WebKit, 375/1280 px, light/dark) |
| Broken links | Pass | `check_links` (internal, blocking) + lychee in site-deploy; external links soft |
| All page types × 15 languages | Pass | `lang_mix`, `seo_audit`, `article_qa`, `seo_policy` over every built page |
| Admin not public | Pass | `/admin/` 302 to Access, `/admin%2F` 403 (`live-check`, every 6 h) |
| DNS | Pass | NS Cloudflare; TXT `google-site-verification` present, SPF present; Bing verification CNAME is in the dashboard (do not delete) |
| Search Console / Bing / IndexNow | Pass | verified 2026-12-06, sitemaps sent (docs/HANDOFF.md §13) |
| Viewports | Pass | 375 (mobile), 768 (tablet, axe only), 1280 (desktop), dark and light: `site-qa` + axe; no horizontal overflow, no raw i18n keys |
| Ads slots | Pass (off) | `ads.enabled=false`: no ad markup, script, slot or banner on any page (live home has none); `tests/check_ads_policy.py` blocks regressions in `ci`. Slot layout and CMP plan ready in docs/ADS-READINESS.md |
| Size / deploy | Pass | CI build 74.5 MB of 200 MB, 4,444 files (Pagefind index not counted); full schedule about 180 MB (docs/HOSTING.md) |

## 2. /apps
(filled by the apps-upgrade session)

| Area | Result | Evidence |
|---|---|---|
| | | |
