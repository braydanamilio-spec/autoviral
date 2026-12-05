# SITE — AI Step Guide hub website

Static site, stdlib-Python generator. Source: `site/`, output: `site/public/` (not committed; site-deploy builds it).

## Layout
```
site/build.py          generator (python3 site/build.py)
site/config.json       base_url (default https://aistepguide.com), facebook_pages (empty = hidden)
site/strings.json      UI strings en/vi + stub pt/de/fr
site/static/style.css  dark-neon theme (hashed filename on build)
site/content/<lang>/{articles,resources,pages}/*.md   front matter + markdown subset
site/firebase.json     hosting config (site id `aistepguide`, clean URLs, cache + security headers)
site/public/           generated output
```
Languages: `en` at `/`, `vi` at `/vi/` (16 guides, 12 resources, 6 pages each), stub landing pages `/pt/ /de/ /fr/` (hreflang + switcher). Pairs across languages are matched by the `id` front-matter field. Channel names/handles come from `config/channels.json` + `brand/channels.copy.json` (no owner emails are copied). Avatars/OG image are generated from `brand/out/` with Pillow if available.

## SEO features (generator)
- Per page: unique title (<=60) + description (<=155), canonical, hreflang (EN<->VI, plus pt/de/fr on home), OG/Twitter (own 1200x630 image per article), JSON-LD (Organization, WebSite+SearchAction, Article, BreadcrumbList, FAQPage), inline CSS, manifest, favicon.
- Articles: 3 self-drawn SVG figures (flow, at-a-glance, key takeaways; generated from `site/taxonomy.json`), TOC, tags + category pages (`/topics/`, `/tags/`), "Last verified", method box, sources list (verified authoritative links), auto contextual internal links (anchors in `taxonomy.json`), "Keep reading".
- Site: `/tools/` token estimator (client JS, nothing sent anywhere), `/search/` client-side search over `/search-index.json` (noindex), sitemap with lastmod + hreflang, robots, RSS per language, 404.
- Audit: `python3 site/seo_audit.py` (stdlib) checks titles/descriptions/H1/heading order/canonical/hreflang reciprocity/OG/JSON-LD/images/links/orphans/sitemap/size/word count (>=1200)/figures (>=3)/internal links (>=5). Must print FAIL=0 before deploy. Launch steps: `docs/SEO-LAUNCH.md`.

## Build / change base URL
```bash
python3 site/build.py                                  # base https://aistepguide.com
SITE_BASE_URL=https://aistepguide.web.app python3 site/build.py   # for a preview deploy
```
The build checks internal links, article length (>= 900 words) and meta lengths; WARN lines = fix before deploy.

## Add content
- New guide: `site/content/en/articles/<slug>.md` + `.../vi/articles/<vi-slug>.md` with the same `id`; front matter: `id,title,description,date,order,resource,related`. FAQ = last section `## FAQ` (vi: `## Câu hỏi thường gặp`) with `### question` entries -> FAQPage JSON-LD.
- Resource: `resources/<slug>.md` with the same `id` as the article; published as printable page `/resources/<slug>/` and download `/resources/<slug>.md`.
- Facebook Pages: put full URLs in `site/config.json -> facebook_pages` and rebuild; buttons appear automatically.
- Affiliate links: when real ones exist, add them with `rel="sponsored"` text in the article and update `affiliate-disclosure`.

## DNS records (status: NOT yet confirmed from Firebase Console)
The domain has not been added in Firebase yet: the Chrome session is signed in to the wrong Google account and switching accounts was blocked by the permission classifier. The Firebase project owner account (the one that owns `autoviral-studio-qk`) must open Console -> Hosting -> site `aistepguide` -> **Add custom domain** -> `aistepguide.com` (then `www.aistepguide.com` -> "Redirect to aistepguide.com"). Console then shows the authoritative records; copy those into Dynadot. Firebase normally asks for: `@` TXT `hosting-site=aistepguide` (verification), `@` A `199.36.158.100` (current IP shown by Console), `www` CNAME `aistepguide.web.app.` (or the redirect option). Remove Dynadot Parking/forwarding records first.

## Hosting plan (recommended: Firebase Hosting, free Spark plan)
Same project as the dashboard: `autoviral-studio-qk` (second site, so the dashboard URL stays unchanged).

1. Create the site once: `firebase hosting:sites:create aistepguide --project autoviral-studio-qk` (URL becomes `https://aistepguide.web.app`; if the ID is taken pick another and edit `site/firebase.json` -> `hosting.site`).
2. Deploy (Firebase CLI crash workaround from CLAUDE.md):
```bash
cd autoviral/site
mkdir -p $TMPDIR/cfg/configstore && cp ~/.config/configstore/firebase-tools.json $TMPDIR/cfg/configstore/
XDG_CONFIG_HOME=$TMPDIR/cfg firebase deploy --only hosting --project autoviral-studio-qk
rm -rf $TMPDIR/cfg
```
3. Custom domain (after the owner buys `aistepguide.com` at Dynadot): Firebase Console -> Hosting -> site `aistepguide` -> **Add custom domain** -> enter `aistepguide.com`. Console shows the exact records to add (it is authoritative; the values below are what it normally asks for):

| Host | Type | Value |
| --- | --- | --- |
| `@` | TXT | verification string shown by Firebase (`hosting-site=aistepguide`) |
| `@` | A | `199.36.158.100` (Firebase shows the current IP(s); use those) |
| `www` | CNAME | `aistepguide.web.app.` (or add `www.aistepguide.com` in Console and choose "Redirect to aistepguide.com") |

Dynadot: My Domains -> Manage -> **DNS Settings** -> Dynadot DNS -> add the rows above, remove any parked/forwarding A records first, save. Propagation can take minutes to a few hours; Firebase then issues the HTTPS certificate automatically. Then rebuild with the default base URL (`python3 site/build.py`) and redeploy so canonical/sitemap use `https://aistepguide.com`.

### Alternative: GitHub Pages
Repo `braydanamilio-spec/autoviral`, publish `site/public` via a Pages workflow, add `CNAME` file `aistepguide.com`. Dynadot records: `@` A `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`; `www` CNAME `braydanamilio-spec.github.io.`. Firebase is preferred (no workflow, headers, instant rollbacks).

## Free-tier budget (keep 100% free)
- Plan: Firebase **Spark** only, no billing account linked. No Cloud Functions, Storage or any metered service. Fonts = system stack, no JS framework, no video.
- Weight (measured 2026-12-02): `site/public` about 1.4 MB total; the heaviest page is about 7 KB gzip HTML + 2.8 KB gzip CSS (+ <6 KB avatars, OG image 31 KB only fetched by crawlers). So one visit is roughly 10-20 KB over the wire.
- Caching: `/assets/**` immutable 1 year (hashed filename), `/img/**` 7 days, HTML 5 min (see `site/firebase.json`). Firebase serves gzip/brotli automatically.
- Spark Hosting limits (check current values at firebase.google.com/pricing): about 10 GB storage and about 360 MB/day transfer. At ~15 KB per visit that is on the order of 20k+ page views/day before hitting the cap. If it is ever hit, the site just returns an error until the next day, nothing is billed.
- Free fallback if traffic outgrows it: deploy the same `site/public` to **Cloudflare Pages** (free, unmetered bandwidth) or GitHub Pages and point the DNS there (A/CNAME records in Dynadot; Firebase can stay as the `/admin/` host).
- `/admin/` + Firestore (owner only): Spark gives 50k reads / 20k writes / 20k deletes per day. The dashboard uses 3 `onSnapshot` listeners (billed per document read when data changes, not polling), fine for one user; avoid adding `setInterval` polling or full-collection re-reads.

## After going live (owner)
1. Google Search Console: add property `aistepguide.com` (DNS TXT verify) and submit `https://aistepguide.com/sitemap.xml`.
2. Put `https://aistepguide.com` in the YouTube channel link section and Facebook Page "Website" field (5 channels / 5 Pages).
3. Optional later: Bing Webmaster Tools, a real contact form (replace the "coming soon" text in `pages/contact`), analytics (update the privacy policy first).

## Rules kept
Free-tier only, no secrets or emails in tracked files, no external JS/CSS frameworks (system fonts, one hashed CSS file, no JS except the print button), Pillow only at build time.

## Legal pages and placeholders (REFERENCE TEMPLATES, not legal advice)
EN + VI: Privacy, Terms, Cookie policy, Affiliate and earnings disclosure, AI-content disclosure, Disclaimer, Copyright/DMCA and takedown, Imprint and contact, Accessibility statement (footer "Legal" column; each has effective date, last updated, TOC, WebPage JSON-LD, hreflang, in the sitemap). pt/de/fr footers link the English versions and label them "(EN)".
**These are reference drafts. Have a local lawyer review them before commercial use, before adding analytics/ads/affiliate links/forms, and when the operator or country is known.**
Owner must fill (in `site/config.json`, then rebuild): `operator` (legal name of the person/entity), `country`, `governing_law` (law + courts), `contact_email` (shown obfuscated as `name [at] domain [dot] tld`; use an email at the new domain, do not commit a personal one without deciding to). Empty values render a visible "[... to be completed]" placeholder. Also: register a DMCA designated agent with the US Copyright Office if you want the safe harbor, and update `legal_effective`/page dates when text changes.
No cookies are set today; the only browser storage is `localStorage` keys `lang` (manual language choice) and `langbar` (banner dismissed), described in the privacy and cookie pages. If analytics or ads are added later, update both pages first and add a consent banner.

## Language detection (client-side, no IP geolocation)
Inline script on pages that have alternates: reads `navigator.languages` (time zone only as fallback when no supported language is listed). Auto-redirect happens only from an English page, only on the first visit (no stored `lang`), never for bots/webdriver/empty language list/same-site referrer, and only to a fully translated language (vi). pt/de/fr show a dismissible banner linking to their landing page. No 301/302 by IP; hreflang + x-default=EN stay in the HTML. The header dropdown and footer list are plain links (work without JS) and save the manual choice in `localStorage.lang`.
Test (mocked navigator on the deployed page, 2026-12-02): vi-VN -> redirect /vi/; en-US -> stay; pt-BR/de/fr -> banner to /pt/ /de/ /fr/; ja + UTC -> stay EN; ja + Asia/Ho_Chi_Minh -> /vi/ (fallback); empty list -> stay; Googlebot UA -> stay; stored lang=en -> stay; internal referrer -> stay; already on /vi/ -> stay. All as designed.

## Domain status
`aistepguide.com` serves HTTPS 200 from Firebase Hosting; http redirects 301 to https. `www.aistepguide.com` returned 502 on 2026-12-02 (add/redirect www in Firebase Console). `aistepguide.web.app` still serves the same site (canonical points to .com); a host-specific 301 is not possible in one Hosting site.

## Languages (5 full sites) and localization rules
- Languages: EN (root), VI `/vi/`, PT-BR `/pt/`, DE `/de/`, FR `/fr/`. A language is built as "full" automatically when `content/<lang>/articles/` has content (pt/de/fr need all 12 core guides, otherwise it stays a landing stub). `SITE_LANGS=en,vi python3 site/build.py` builds only the listed languages (the rest become stubs).
- Per-language files: `strings.<lang>.json` (all UI strings), `taxonomy.<lang>.json` (category names, tags, diagram steps, glance cards, auto-link anchors), `content/<lang>/{articles,resources,pages}/`. EN+VI UI strings live in `strings.json`. Native slugs; hreflang pairs are matched by `id`.
- Coverage: EN/VI 16 guides + 12 resources + 12 pages; PT/DE/FR 12 guides + 10 resources + 12 pages (settings, system-prompts, automation, choose-approach exist only in EN/VI; their language-switch link falls back to that language's guides index, no hreflang is emitted for them).
- Register (decision): **pt-BR "você"**; **de "du"** in UI/articles/about, **"Sie" only in legal pages**; **fr "tu"** in UI/articles/about (matches the channel voice), **"vous" only in legal pages**; vi "bạn". Product names are never translated. Articles are localized (native SEO keywords from Google autosuggest, local examples, native terms), not literal translations; no invented numbers.
- Language switcher: header dropdown + footer list are plain links to the matching page (fallback: same section index, then home); the choice is saved in `localStorage.lang`. Auto-detection (first visit, only from an English page, never for bots, redirects to any built language) is described above. 404 page localizes itself from the URL prefix.
- `seo_audit.py` also checks: every language-switch link exists, no English UI strings on translated pages, unique titles (a duplicate title gets the language name appended), descriptions <= 155 chars (longer ones are trimmed at build as a safety net).
- Brand: logo, favicon set, manifest, OG/Twitter default images come from `brand/logo/` (copied by `build_assets`).
- Admin: `/admin/` (+ `login.html` -> `/admin/`) copied from `dashboard/`, noindex, nofollow footer link "Admin" (localized), `OWNER_EMAILS` stripped from the public `config.js`.

## Contact form, emails, Facebook, legal assumptions (2026-12-02)
- Contact form (Cloudflare Worker + Turnstile, see `docs/CONTACT.md`) is generated on the Contact and Partnerships pages in all 5 languages (`contact_form()` in `build.py`, labels/messages per language). Endpoint = `contact_endpoint` in `site/config.json` (currently the workers.dev URL; switch to `https://contact-api.aistepguide.com/` once that certificate is active). Turnstile shows a human-verification checkbox, so an end-to-end test needs a human click; Claude did not complete it. Check: open /contact/, fill, tick the box, send; mail arrives at the owner's mailbox with Reply-To = visitor.
- Public role addresses: `contact_email` = hello@ (other aliases are derived per page: partners@ for partnerships/affiliate, legal@ for privacy/terms/cookies/DMCA). Cloudflare Email Routing forwards them to the owner's mailbox.
- Facebook buttons use `https://www.facebook.com/profile.php?id=<PAGE_ID>` for the five Pages (IDs only, no tokens) in `site/config.json`.
- **Assumptions the owner must confirm** (placeholders filled by default): operator = "AI Step Guide", country = Vietnam, governing law = Vietnamese law. Change them in `site/config.json` (per-language dict or string) and rebuild. The Impressum (DE) and Mentions légales (FR) still contain clearly marked placeholders for the legal entity, address and registration data, which must be completed by the owner; no names or addresses were invented.

## Apps / tools integration
- `build_app_pages()` in `site/build.py` wraps client-side apps (registry `APPS`) in the site shell for all 5 languages: copies `site/tools/video-maker/{i18n,engine,app}.js` to `/tools/video-maker/`, extracts the app markup from its `index.html` (not edited), scopes its CSS under `.vm`, adds H1/lead/breadcrumb/WebApplication+BreadcrumbList JSON-LD, hreflang, sitemap entry, per-language title/description (`vm_*` keys in `strings*.json`). pt/de/fr app UI strings live in `site/static/vm-i18n-extra.js` (loaded after `i18n.js`). The Tools hub `/tools/` lists the video maker and the token estimator; the home page has a "make your own video" band; privacy pages (5 languages) say the tools run in the browser and nothing is uploaded.
- Add a new tool: put its folder under `site/tools/<name>/` (or `site/apps/`), append an entry to `APPS`, add `vm_`-style strings per language, rebuild, keep `seo_audit.py` FAIL=0.
- Not copied on purpose: `site/tools/ai-script-worker.js` (server code, optional AI helper is off). Impressum (DE) / Mentions légales (FR) are unchanged: still waiting for facts from the owner.

## 15 languages (2026-12-02)
- Live: en (root), vi, pt (pt-BR), de, fr, es, id, hi, ja, ko, ru, tr, it, ar (RTL), th. 12 guides + 10 resources + 12 pages per new language (EN/VI: 16 guides). Content/strings per language: `content/<l>/`, `strings.<l>.json` (incl. `form` dict for the contact form), `taxonomy.<l>.json`, `static/vm-i18n-<l>.js` (video-maker UI). A language is built only when `content/<l>/articles` has the 12 core guides (`SITE_LANGS=en,vi,... python3 site/build.py` builds a subset).
- Selection rationale (heuristic, no verified analytics): large internet populations + strong AI-tool demand + Google-search reach: es, hi, id, ja, ko, ru, tr, it, ar, th. Thai chosen over pl/nl (high AI adoption in South-East Asia, synergy with vi/id); **zh-Hans deliberately skipped**: Google search and Firebase-hosted sites are not reachable/ranked in mainland China (would need Baidu SEO + a China-reachable host); candidates for later: pl, nl, zh-Hant, uk, bn, fa, he. Re-check with Search Console data after 4-8 weeks.
- Infra: `LANGMETA` table in `build.py` (native name, hreflang, og:locale, dir, region, flag); hreflang for all built languages + x-default=EN; sitemap/RSS/search index per language; 404 and offline pages localize from the URL prefix; auto-detect (`navigator.languages`, time-zone fallback) covers all 15 (zh -> stays EN); dropdown switcher with search box + region groups, plain links, remembers choice; footer lists all languages; `dir="rtl"` for ar with CSS logical properties; system font stack with CJK/Devanagari/Thai/Arabic fallbacks; per-language short dates; word-count estimator handles CJK/Thai; OG title images are skipped for ar/hi/th (PIL cannot shape complex scripts: default OG image used); SVG diagrams wrap CJK text by character width.
- Authoring rules: links in markdown are `[text](@guide:ID)`, `(@res:ID)`, `(@page:ID)` (resolved per language, so slugs can be native/ASCII-romanized); the about page's "how we work" H2 ends with `{#how}`; FAQ = last H2 containing >= 3 `###` questions; takeaways = last bullet section before it.
- Legal pages in every language were drafted against the local framework (LGPD, DSGVO/DDG, RGPD/LCEN, LOPDGDD, UU PDP, DPDP Act, APPI, PIPA, 152-FZ, KVKK, Codice Privacy, Gulf/Egypt PDPLs, Thai PDPA...). **Reference drafts only: each needs review by a lawyer of that jurisdiction before commercial use.** Operator/country/governing law are the Vietnam assumption in `site/config.json`.
- Free-tier check: 757 HTML pages, ~1,900 files, ~48 MB in `public/` (Spark: 10 GB storage; no per-site file cap hit). Transfer: a typical page is 16-19 KB gzip HTML (CSS inline) + ~3 KB inline JS, so the 360 MB/day Spark cap is about 15-20k page views/day; fallback = Cloudflare Pages (same `public/`).
- Pipeline requirements (docs only; do not edit `pipeline/` from here): to publish blog posts in several languages, the news pipeline should write one Markdown per language to `site/content/<lang>/articles/<ascii-slug>.md` with front matter `id,title,description,date,order,related` (same `id` across languages), body with `@guide:`/`@page:` references, last section FAQ (5 `###`), a takeaways bullet section before it, and `taxonomy.<lang>.json` entries (`tags`,`flow`,`glance`,`anchors`) for each new id; slug ASCII; descriptions 50-150 chars (CJK/Thai 25-150), titles <= 60; one native review pass per language before publishing. Languages and registers are listed in `docs/SITE.md` and `site/content/*/pages/about`.

## Design system v2 (tokens and components)
- Tokens (`site/static/style.css`): bg `#0a0e1a`; surfaces `--s1 #111a2e`, `--s2 #16213a`; border `--bd #243049`; text `#e8edf8`, muted `#93a1bf`, dim `#6b7a99`; accents: cyan `--acc #22d3ee` (primary action), amber `--feat #facc15` (featured), green `--free #4ade80` (free/download), purple `#c084fc`; category colors: basics cyan, prompting purple, agents-tools orange `#fb923c`, workflows blue `#60a5fa`. Radius 14 px; spacing multiples of 4/8 px; type: system font stack, h1 clamp(1.8-2.6rem) 800, h2 clamp(1.3-1.65rem), card titles 1.02rem 650, body 16 px/1.65 (15.5 px on phones), mono labels `.7rem` uppercase. Motion 150 ms (disabled by `prefers-reduced-motion`). Dark theme only (brand decision); focus ring 3 px cyan; targets >= 44 px on touch (`pointer:coarse`).
- Components: header + language dropdown + install button, bottom tab bar (<= 640 px, safe-area aware), hero + mock card, role chips, featured card, guide card (icon art, category tag, read time, level, date), resource card (paper thumbnail + Download), tabs filter (progressive enhancement), article layout (hero banner, key takeaways, sticky TOC + download card, figures, FAQ, method box, sources, keep reading), tools hub, contact form, search page, footer.
- PWA: `site.webmanifest` (icons from `brand/logo`, shortcuts), `sw.js` (network-first pages with cache fallback + `offline.html`, cache-first for images/icons/js, 80-entry cap), install button via `beforeinstallprompt`, iOS meta tags, `viewport-fit=cover`. Not measured with Lighthouse (no DevTools access from here): by construction no webfonts, no third-party JS except Turnstile on the two form pages, CSS inline, images lazy with width/height; expected mobile score is high but should be confirmed in Chrome DevTools or PageSpeed Insights.

## Lighthouse / PageSpeed results (real, pagespeed.web.dev, Lighthouse 13.6, emulated Moto G Power, slow 4G; 2026-12-02)
| Page (mobile) | Performance | Accessibility | Best practices | SEO | FCP / LCP / TBT / CLS |
|---|---|---|---|---|---|
| Home `/` | 100 | 92 -> fixes below | 100 | 100 | 0.8 s / 0.8 s / 0 ms / 0 |
| Guide `/guides/what-are-tokens/` | 100 | 96 -> fix below | 100 | 100 | 0.9 s / 0.9 s / 0 ms / 0 |
- Findings and fixes (deployed after the measurement): low contrast of `--dim` text on dark surfaces (raised `--dim` to `#8e9cb8`); footer "Admin" link relied on colour only and had opacity .7 (now underlined, full opacity, `footer.site .copy a`); identical "Download"/"Open" links with different targets (now `aria-label="Download: <title>"`). "Identical links" is unscored. Not re-measured afterwards: pagespeed.web.dev stopped returning results for new runs (desktop home and tools were queued but never finished), so expect A11y 100 but confirm by re-running PageSpeed Insights or Chrome DevTools Lighthouse. Desktop and tools scores are therefore NOT measured.
- Manual lab checks in the browser (mobile 375 px, 6 pages incl. ja and ar): no horizontal overflow, 0 images without alt or width/height, 0 heading-order skips, 0 unlabeled inputs, canonical/description/title/viewport present, HTML 43-68 KB raw (11-19 KB gzip).

## Scheduled blog and auto-publish (daily, free)

**How scheduling works.** Every article has `publish_at: YYYY-MM-DDTHH:MM` (UTC; `publish_date: YYYY-MM-DD` also works = 00:00 UTC) in its front matter. `site/build.py` builds only items with `publish_at <= now`; later items are skipped completely (no page, sitemap, RSS, search index, tag/topic list or internal link; `seo_audit.py` fails the build if one leaks). `lastmod`/`datePublished` = the publish date. `BUILD_NOW=2026-12-10T12:00 python3 site/build.py` previews any day. Plan and day-by-day table: `docs/CONTENT-CALENDAR.md` (generated by `site/calendar_gen.py`; machine-readable `site/calendar.json`).

**Scheduled-style article front matter** (metadata that the 16 older articles keep in `taxonomy*.json`): `id, title, description, date, publish_at, order, category, tags (a|b|c), tagkeys (ascii|keys), flow (a>b>c>d), glance (Label=Value|x3), anchors (phrase|phrase...), sources (Title|https://url;;Title|https://url), related, level, verified`. Body links use `[text](@guide:ID)`, `(@res:ID)`, `(@page:ID)`.

**Automation: `.github/workflows/site-deploy.yml`.** Runs every 3 hours (UTC 00:10, 03:10, ...) and on push to `site/**`: build, `seo_audit` (must be FAIL=0), then deploy to Firebase Hosting (project `autoviral-studio-qk`, Spark plan, no new GCP project) only when an article became due in the last 3.5 h (or on manual run/push), then `cf-pages` publishes the live domain and pings IndexNow with the changed URLs (`site/indexnow.py`; key file `/<key>.txt` is generated by the build, key in `config.json`, public by design). Google discovers new URLs through the sitemap (Search Console sitemap already submitted: see `docs/SEO-LAUNCH.md`). Each language has its own posting hour (local morning), so languages never publish at the same moment; see the hour table in `docs/CONTENT-CALENDAR.md`.

**Owner step (one-time, one command):** create a CI token for the existing Firebase account and store it as a GitHub secret:

```bash
cd site && firebase login:ci   # copy the printed token, then:
gh secret set FIREBASE_TOKEN --repo braydanamilio-spec/autoviral   # paste the token
```

(Alternative without tokens: Firebase Console > Project settings > Service accounts > generate key, paste the JSON in secret `FIREBASE_SERVICE_ACCOUNT`; the workflow supports both.) Until the secret exists the scheduled run fails visibly with a message; nothing else breaks and the local `scripts/` deploy still works.

**Fallback (no Firebase):** Cloudflare Pages free plan: connect the repo, build command `python3 site/build.py`, output `site/public`, plus the same cron (or a Cloudflare Pages deploy hook called from the workflow) so due articles go live.

**News-pipeline posts** join the same schedule: write `site/content/<lang>/articles/<slug>.md` with the front matter above and `publish_at` (a past/now time publishes at the next run, a future time is held back). Do not put secrets or personal emails in the file.

## Design system v3 (home redesign, 2026-12)
Tokens in `static/style.css` (`v3` block): type scale 14/16/18/24/32/48/64, spacing 4/8 grid, elevations `--e1..e3`, motion `--m1 150ms / --m2 250ms / --m3 400ms` with `cubic-bezier(.215,.61,.355,1)`, accent cyan + violet secondary. Home: hero (H1 up to 68 px, 2-line subhead, 1 primary + 1 secondary CTA, interactive approximate token splitter, "Covers" text pills) then "Start here" (3 equal cards), featured guides, resources, one channel card for the page language. Scroll reveal via IntersectionObserver (skipped for reduced-motion; content visible without JS). Before/after screenshots: `docs/shots-redesign/`. Channels: only the page language's channel is shown on pages; all five live on `/channels/` (15 languages).

## Admin entry point (not advertised)
The public site never links to `/admin/` (no footer link, none in legal pages, sitemap, search index, JSON-LD or robots.txt; `seo_audit.py` fails if `/admin` appears in any public file except `sw.js`, which only uses it as a never-cache path). The route still works for the owner (bookmark it); it stays noindex + `X-Robots-Tag: noindex, nofollow` + strict CSP.

## Theme (dark default, light on request)
- **Default is dark for every first-time visitor** (the OS setting is ignored); only the visitor's saved choice (`localStorage.theme` = `light`/`dark`, try/catch) changes it. A tiny inline script in `<head>` (right after `<meta name="theme-color">`) sets `data-theme`, `color-scheme`, the `<html>` background and the `theme-color` meta before first paint, so there is no white flash on any page (home, guides, articles, resources, tools/apps, 404, offline, video-maker). The CSP `sha256` meta covers the script automatically.
- Toggle: `.themebtn` next to the language selector in the header (all pages, mobile too), `aria-label` + `aria-pressed`, label string `theme_toggle` (15 languages). Handler in `PWA_JS` (`THEME_JS`).
- Tokens live in `static/style.css`: dark = `:root`, light = `:root[data-theme=light]` (AA contrast, text on accent fills is white in light). For other generators (site/apps, video-maker shell): reuse the head script verbatim, style with `var(--bg --s1 --s2 --bd --text --muted --acc)`, never hard-code white/black, give `img,canvas,video` a `var(--s1)` placeholder background, and use `currentColor` or the vars in SVG.

## Completion checklist (website session, 2026-12-03)
Live audit of https://aistepguide.com (2026-12-03) + local build. [x] = done and checked; [ ] = open.
- [x] robots.txt (search/answer bots allowed, 13 training bots blocked, /account/ + /trap/ disallowed), lists `sitemap_index.xml` + `sitemap.xml`
- [x] llms.txt, per-article raw `.md` + "Copy as Markdown"
- [x] Sitemap index: `/sitemap_index.xml` → `/sitemaps/<lang>.xml` (15 files, hreflang + lastmod); `/sitemap.xml` kept as the full urlset (security/metrics monitors read it). Audit gate: per-language files == sitemap.xml
- [x] hreflang + x-default, canonical, schema Article/BreadcrumbList/FAQPage/Organization, OG/Twitter card on every article (live check)
- [x] 404 in 15 languages (one /404.html, localized by path prefix in JS); internal related links; seo_audit FAIL=0 (normal + `BUILD_NOW=2027-02-01T00:00`)
- [x] Blog: 30-day `publish_at` gating + daily deploy (site-deploy.yml) + IndexNow; TOC, reading time, share bar, related posts, client-side search per language (`/<lang>/search-index.json`)
- [x] Tool pages linking to still-scheduled guides: links become plain text until the guide publishes (build_apps_hub)
- [x] Mobile 375 px: no horizontal page scroll on sampled en/ar/ja/th/ru home, article, resource pages (in-app browser, scrollWidth = 375; wide tables/code scroll inside their own box)
- [x] Light + dark themes (toggle, no flash) — visual check of search/404/contact still owed
- [x] Lighthouse CI URLs: home, article, /apps/, /vi/apps/, ar, ja, vi home, 404 (perf/a11y ≥ 0.95 error, SEO ≥ 0.95 warn, BP ≥ 0.9 warn). Not measured locally (no Chrome in sandbox): see the `lighthouse` job
- [x] External links: `site/check_links.py` + `.github/workflows/check-links.yml` (weekly Mon 05:00 UTC, manual, PRs touching content; 404/410/DNS = fail, 401/403/429 = soft)
- [x] /account/ integrated in build (15 languages, noindex, not in sitemap), header nav slot, save/fav wiring via `data-av-*`, UI strings in 15 languages (`site/account_i18n/<lang>.json`), privacy section in 15 languages, CSP for `/account/**` and `/*/account/**`, global CSP allows gstatic/apis.google/googleapis. **OFF by default**: `config.json → accounts.enabled=false`; `ACCT_PREVIEW=1` builds it on for preview channels
- [ ] Accounts go-live (orchestrator/owner): deploy `docs/firestore-user-rules.proposal.txt`, enable Email-link sign-in, create `publicConfig/accounts`, then set `accounts.enabled=true`
- [ ] Cookie policy: list the account localStorage keys (av_acct_v1, av_acct_hint, av_email_pending, av_pending_action, sessionStorage av_flags, IndexedDB firebaseLocalStorageDb) in 15 languages
- [ ] Search empty-state suggestions (`search_try`)
- [ ] Native-speaker review of the 13-language rewrites; owner/lawyer review of the translated privacy text
- [ ] Owner: real operator/imprint data; ads account (docs/ADS-READINESS.md)

## Information architecture at scale — plan (owner 2026-12-03; thousands of articles, hundreds of tools)
Goal: one taxonomy and one logic for guides, tools, resources, news and admin; easy to find, uncluttered, fast, free.

**Today:** `site/taxonomy.json` has 4 categories (basics, prompting, agents-tools, workflows) and per-article overrides (`articles`). `/topics/<cat>/` = category page, `/tags/<tag>/` = tag pages, no pagination. Tools have their own `cat` + `tags` in `site/apps/registry.json`. Search: Pagefind full-text (15 langs, lazy) + the ⌘K palette.

1. **One taxonomy file** `site/taxonomy.json` v2 (single source; build.py, build_apps.py, dashboard read it):
   `categories{id:{label{15 langs}, color token, topics{id:{label, keywords[]}}}}`, `tags{id:{label}}`, `levels` (beginner/intermediate/advanced), `types` (guide, resource, tool, news, video). ~8–12 categories, each 4–10 topics; tags free but normalised. Auto-assign every item by rules: front matter → explicit; else keyword match on title/description/headings against topic `keywords` (stdlib scorer) → category + topic + tags; output `site/taxonomy.assign.json` (committed, owner edits override in admin). Tools map `registry.cat` → taxonomy category.
2. **Hubs (SSG, 15 langs):** `/<lang>/c/<category>/` and `/<lang>/c/<category>/<topic>/` listing guides + tools + resources together (type chips), 24 per page with `/page/N/` static pagination, `rel=prev/next`, breadcrumbs, `CollectionPage` + `BreadcrumbList` + `ItemList` JSON-LD. Keep `/topics/` and `/tags/` URLs as 301 redirects (firebase.json) to the new hubs. Empty topics are not generated (no thin pages).
3. **Search + filters, client-side, free:** keep Pagefind for full text; add Pagefind **filters** (`data-pagefind-filter="category:…, topic:…, type:…, level:…"`) and `data-pagefind-sort="date:…"` on every item, so the hub filter bar and `/search/` share one engine (sharded, lazy, per language; zero JSON up front). Filter bar = small native form (no framework), state in the URL (`?category=&type=&level=&sort=new`), works without JS (hub pages are the fallback).
4. **Performance:** no index loaded until the user touches search/filters; cards use lazy images from media.aistepguide.com (guides-redesign session) with width/height; budget check stays in seo_audit (public/ ≤ 200 MB: hubs are small HTML; pagination caps page size). Lighthouse mobile ≥ 0.95 on 1 hub + 1 topic page added to `lighthouse.yml`.
5. **One design system:** one card component (`.card` v2 from guides-redesign) and one filter bar, shared by guides, tools (/apps hub via free-tools' `AppKit`) and resources; tokens from Stitch → `style.css` vars; category colour = existing `[data-cat]` tokens.
**Order:** taxonomy v2 + auto-assign → hubs + pagination + redirects → Pagefind filters/sort + filter bar → plug in guides v2 cards (coordinate with the guides-redesign session; it owns `card_article`/`build_article` v2 and the `/* guides v2 */` CSS block) → tools hub alignment with free-tools → admin taxonomy editor (admin-ui).

## Homepage v4 (2026-12-03, home-redesign session)
Code: `site/home_v4.py` (sections) + `site/home_i18n.json` (15 languages, en fallback) + the `/* home v4 */` block at the end of `static/style.css`; `build.py build_home()` only calls `home_v4.body()`. Order: hero (one promise + search box → `/search/?q=` + 6 "I want to…" goal chips) → "Only here" tiles with live counts (Listen in 15 languages, free tools, cheat-sheets, 60-s videos; the video tile links only the page language's own channel or a same-language guide with video, never another language) → learning paths (Beginner/Builder tabs, Listen badge when `listen_audio/<lang>/<slug>.json` exists) → New & updated list (6 rows, no images) → free tools row (registry rank, /apps/ languages only) → topic hubs (`/topics/<cat>/`; switch to `/c/<cat>/` when taxonomy v2 hubs ship) → trust band (sources, last update date, about#how, AI disclosure) → offline/app card. Mobile page height ~5.3k px (was ~9.8k). Mockup: Stitch project "AI Step Guide hub redesign", screen "Homepage v4 (Mobile)".
