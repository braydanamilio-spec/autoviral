# Public site hosting: move from Firebase Hosting to Cloudflare Pages (free)

Why Pages and not Workers static assets: the existing `CLOUDFLARE_API_TOKEN` already deploys Pages (media-deploy); Workers needs an extra token permission. Static requests and bandwidth are unlimited; limits are 20,000 files per deployment, 25 MiB per file, 500 builds a month (direct uploads by wrangler are not builds). Gate: `tests/check_budget.py` (19,000 files, 25 MiB). With every scheduled article published (BUILD_NOW=2027-06-01): 9,139 files, 136 MB, before Pagefind.

- `cf-pages.yml` uploads the exact `gate-site` artifact of the last green site-deploy to `aistepguide.pages.dev` (noindex).
- `site/cf_pages.py` generates `_headers`, `_redirects`, `_routes.json` from `site/firebase.json`.
- `cloudflare/pages/admin-middleware.js`: `/admin` answers 404 on any host other than aistepguide.com, because Access protects only the custom domain.
- Firestore and Auth stay on Firebase.

## Cut-over (owner's OK required; not done)
1. Green cf-pages run and the preview comparison accepted.
2. Cloudflare dashboard > Pages > aistepguide > Custom domains: add `aistepguide.com` (Cloudflare replaces the current DNS record; write the old record down first) and `www` as it is set up today.
3. Check: headers, sample pages per language, 404, `/admin/` still asks for Access login, sign-in on `/account/`.
4. Then make site-deploy deploy to Pages in its gated `deploy` job and stop the Firebase hosting step (a code change, after step 3).

## Roll back
Remove the custom domain from the Pages project and restore the old DNS record (Firebase target). Firebase keeps its last release as long as it is not disabled, so keep deploying to Firebase until a week of clean operation.
