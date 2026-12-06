# Public site hosting: move from Firebase Hosting to Cloudflare Pages (free)

Why Pages and not Workers static assets: the existing `CLOUDFLARE_API_TOKEN` already deploys Pages (media-deploy); Workers needs an extra token permission. Static requests and bandwidth are unlimited; limits are 20,000 files per deployment, 25 MiB per file, 500 builds a month (direct uploads by wrangler are not builds). Gate: `tests/check_budget.py` (19,000 files, 25 MiB). With every scheduled article published (BUILD_NOW=2027-06-01): 9,139 files, 136 MB, before Pagefind.

- `cf-pages.yml` uploads the exact `gate-site` artifact of the last green site-deploy to `aistepguide.pages.dev` (noindex).
- `site/cf_pages.py` generates `_headers`, `_redirects` from `site/firebase.json`.
- `/admin` is uploaded only with `CF_ADMIN=1` (set 2026-12-05 after the owner added Access for the pages.dev hosts). It stays out without Access: Access covers only the custom domain, and a Pages Function path check was bypassed with `/%61dmin/` (found on the first preview, 2026-12-05).
- Firestore and Auth stay on Firebase.

## Cut-over plan (as written before; status below)
1. Green cf-pages run and the preview comparison accepted.
1b. Owner: Zero Trust > Access: add `aistepguide.pages.dev` and `*.aistepguide.pages.dev` (path `admin`) to the admin application; then set `CF_ADMIN=1` in cf-pages.yml and confirm `/admin/` and `/%61dmin/` on pages.dev ask for login. Delete the first preview deployment (commit 1e3c617), which still contains the admin shell.
2. Cloudflare dashboard > Pages > aistepguide > Custom domains: add `aistepguide.com` (Cloudflare replaces the current DNS record; write the old record down first) and `www` as it is set up today.
3. Check: headers, sample pages per language, 404, `/admin/` still asks for Access login, sign-in on `/account/`.
4. Then make site-deploy deploy to Pages in its gated `deploy` job and stop the Firebase hosting step (a code change, after step 3).

## Roll back
Remove the custom domain from the Pages project and restore the old DNS record (Firebase target). Firebase keeps its last release as long as it is not disabled, so keep deploying to Firebase until a week of clean operation.

## Preview comparison, 2026-12-05 (commit 0b941e94, aistepguide.pages.dev vs live)
- `page-hashes.json`: 1,518 pages, all identical. All 1,518 sitemap URLs answer 200 on the preview.
- CSP, Permissions-Policy, X-Frame-Options, HSTS identical on home, vi, th, apps hub and tools, robots, sitemap, Pagefind.
- Differences: directory redirects are 308 (Firebase 301); preview sends `x-robots-tag: noindex` (intended); `/404.html` redirects to `/404`; live `robots.txt`, `sw.js`, `pagefind.js`, favicon carry a 4 h browser cache from the Cloudflare zone setting, which will still apply after cut-over (Caching > Browser Cache TTL > "Respect existing headers" restores the configured values, owner).
- `/account/` is 404 on both today; on Pages its 404 gets the account CSP. Range requests return 200 (the build has no audio or video files).
- Not checked: sign-in (needs the custom domain), `/admin/` behind Access on Pages (not uploaded).
- Post-deploy audits (site-qa, lighthouse, apps-ui-sweep) are unchanged: their download volume was not measured, and stops counting against Firebase at cut-over.

## CF_ADMIN attempt, 2026-12-05 (reverted)
With Access on `pages.dev/admin`, `/admin%2Fconfig.js`, `/admin%2Fjs/app/main.js` and `/admin%2F` still served the files without login (encoded slash: Access does not match the path, Pages decodes it). Delete deployment 9c4e7f0b (and the first one, 1e3c617). Before cut-over, test the same paths on aistepguide.com; protect the whole pages.dev hosts with Access, or keep /admin off Pages.

### Fix (owner approved "Vá ngay", 2026-12-05; verified the same day)
- Zone aistepguide.com, WAF custom rule `block-encoded-slash` (Block): raw URI path contains `%2f` or `%5c`. `/admin%2F...` now 403, `/admin/` still asks for Access login, normal pages 200. Keep this rule: without it `/admin` is open again on the custom domain, whatever the origin.
- Access now covers the whole of `aistepguide.pages.dev` and `*.aistepguide.pages.dev` (zone WAF rules do not apply there), including old deployments. Do not narrow it back to the `admin` path.
- `CF_ADMIN=1` is set again. The preview is therefore no longer publicly readable; the pages.dev `noindex` and the comparison above predate this.

## Status: cut over on 2026-12-05
- `aistepguide.com` is a custom domain of the Pages project `aistepguide`; apex DNS is a CNAME to `aistepguide.pages.dev` (proxied). `www` is still a CNAME to web.app and 301s to the apex, so Firebase must stay up.
- Publish path: site-deploy (gates, then Firebase) -> cf-pages (same artifact, checks live `deploy-sha.txt`) -> site-qa, lighthouse, apps-ui-sweep.
- Checked after the switch: `/`, `/vi/`, `/ja/`, `/apps/`, sitemap 200; 404 correct; `/admin/` 302 to Access; `/admin%2F...` 403; no `x-robots-tag`.
- IndexNow is pinged by cf-pages after the domain serves the new build (moved 2026-12-05).
- Monitoring: `live-check.yml` (`tests/check_live.py`) after each publish and every 6 h; a failure opens the issue "Live site check failed". If an ADMIN line fails, check the WAF rule and Access first.
- Owner, optional: Caching > Browser Cache TTL > "Respect existing headers" (the zone still gives `sw.js`, `robots.txt` 4 h instead of the configured values; service-worker update checks bypass it).
- `/account/` is 404 (not built), so sign-in is untested.
- Open: step 4 of the plan (deploy to Pages inside site-deploy, stop Firebase) is not done.

### Roll back
DNS: replace the apex CNAME with the old record `A 199.36.158.100` (proxied), after removing the custom domain from the Pages project. Firebase still receives every deploy. Keep the `block-encoded-slash` WAF rule and the Access applications.

## Size work 2026-12-06 (measured with the breakdown notice from `tests/check_budget.py`)
- Before: CI build 74.5 MB (4,444 files); full schedule (BUILD_NOW=2027-06-01) 180.0 MB / 14,625 files, of which 9.5 MB inline `<script>` in HTML (language-redirect script ~7 MB: same code plus a 15-URL map on every page; apps PWA script 1.2 MB; theme script 1.1 MB).
- Change (22fe1728): the language redirect reads URLs from the hreflang links, so it is one file `assets/js/lang-<hash>.js`; the apps head script is `assets/js/pwa-<hash>.js`. The tiny theme script stays inline (no flash), CSP unchanged (`'self'` already allowed).
- After: CI-equivalent build 68.9 MB (4,271 files, -3.2 MB local); full schedule 171.9 MB (-8.1 MB). The earlier "~15 MB" estimate was not supported. The 193 MB figure is probably the full schedule plus the Pagefind index (not re-measured).
- minify-html: not adopted. Built HTML has no comments and ~0.05 MB of removable whitespace out of 41 MB; the rest would be quote/closing-tag removal for a few percent at the risk of seo_audit and Pagefind changes. Revisit only if the budget gets tight again.
- Pagefind 1.3.0 -> 1.6.0 (d7d95074): CI green, live search works (en `prompt` 46 hits, vi `token` 35 hits).
- axe-core 4.14.1: `site/qa/axe_report.mjs`, report only, runs in site-qa after the QA step (first report appears in the next site-qa run).

## If the budget runs out (size forecast, 2026-12-06)
Facts: Cloudflare Pages (production) has **no total-size limit**; its hard limits are 20,000 files per deployment and 25 MiB per file (`cf-pages.yml` stops at 20,000; `check_budget.py` at 19,000 files, which leaves room for the ~0.9k Pagefind files). The 200 MB `PUBLIC_MB` is our own budget (`tests/budget_limits.py`), kept so the Firebase fallback and deploy times stay small. The full schedule (BUILD_NOW=+120 days) is about 172-186 MB and ~14.6k files, so size is the closer ceiling, files second.
Where the bytes are (CI build 74.5 MB): HTML 50.3 (68%, 15 languages x every page; inline SVG 4.3, head 3.9), PNG 7.8, SVG 4.5, md 3.4, xml 2.9, js 1.6. HTML scales with every new article, media does not.
Early warning: `check_budget.py` prints a `::warning::` over 170 MB (85%) or 17,000 files; `size-forecast.yml` builds today+120 days with Pagefind every Monday and runs the same gate, opening an issue when it fails.
Order of retreat, cheapest first (all free, none needs an account):
1. Shrink the HTML: one shared inline-SVG sprite instead of repeated icons, less repeated head markup, no duplicated per-page JSON (each saves a few MB at full schedule).
2. Move heavy static media (`img/fig` PNG, apps assets, already done for vendor libraries) to the existing media host `media.aistepguide.com` (media-deploy; `APPS_VENDOR_HOST` is the model). Pages there are a separate project with their own file budget.
3. Convert remaining PNG/illustrations to WebP/AVIF (the budget gate already refuses media over 1.5 MB).
4. Only with the owner's say-so: raise `PUBLIC_MB` (Pages itself would accept it) or put media in Cloudflare R2. Do not create the account from an agent; the owner does it, then record it in docs/PRIVATE-ACCOUNTS.md.
