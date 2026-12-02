# ACCOUNTS: free user accounts for aistepguide.com (owner: `accounts` session)

Status 2026-12-02: code + rules proposal ready, NOT deployed, NOT integrated into `site/build.py`. Logged-out visitors keep everything in `localStorage`; accounts only add sync + management. Free tier only: Firebase Auth Google + email link (no phone/SMS), Firestore Spark.

## Files
- `site/account/` (copy as-is to `/account/` assets): `config.example.js` (tracked template; real `config.js` is GITIGNORED because the repo scan forbids Firebase API keys in tracked files: build/deploy copies the web config from `dashboard/config.js`, same values; kill switch, limits), `disposable.js`, `i18n.js` (EN + VI; other 13 languages fall back to full English until a `S.<code>` object is added; never mixed), `account.js` (store + lazy Firebase), `account-ui.js` (modal, nav slot, page, auto-wiring), `account.css`, `page-fragment.html`, `preview.html` (standalone demo).
- `docs/firestore-user-rules.proposal.txt` (parent reviews/merges into untracked `firestore.rules`; admin collections stay owner-only via the unchanged catch-all).
- Stitch project "AI Step Guide Accounts" `12458122124096541609` (generation timed out twice; no screens saved. UI follows SITE.md tokens directly).

## Integration for the `website` session
1. Page `/account/` (all 15 langs, `noindex`, no hreflang): shell + `page-fragment.html`; CSS `account.css`; scripts in order, `defer`: `config.js disposable.js i18n.js account.js account-ui.js`. Optional `<html data-av-privacy=… data-av-cookies=… data-av-account=…>` (defaults: `/<lang>/privacy/`, `/cookie-policy/`, `/account/`).
2. Header: add `<span data-av-nav></span>` (renders "Sign in" button or avatar link). Load the 5 scripts on every page (about 12 KB gzip, Firebase SDK is NOT loaded for anonymous visitors; only after a prior sign-in or a click on Sign in).
3. Buttons (auto-wired, `aria-pressed`): `<button data-av-save="guide:<id>" data-av-title="…" data-av-url="/guides/x/">`, `<button data-av-fav="tool:<id>">`, checklists: `<div data-av-progress="res:<id>"><input type=checkbox data-av-i="1">…</div>`.
4. Tools (`site/apps`, `site/tools`): call `AV.store.setPreset('tool:<id>', obj)` / `AV.store.getPreset(id)` and `AV.store.savePrompt(null,title,body)`; the account page lists/edits/exports prompts. (Not wired into the tools by me: files owned by free-tools/video-tool.)
5. Privacy pages: paste the text below. Cookie policy: add keys `av_acct_v1`, `av_acct_hint`, `av_email_pending`, `av_pending_action` (localStorage, first-party, functional) and sessionStorage `av_flags`. Firebase Auth also stores its session in IndexedDB (`firebaseLocalStorageDb`).
6. Service worker: do not cache `gstatic.com` or `/account/` HTML network-first is fine; never cache Firebase responses.

## Data model (reads minimised)
- `users/{uid}`: `{v,email,name,prefs{lang,news,sync,avatar},consent{at,ver},createdAt,updatedAt}` (no block flag here: a user could delete and recreate it).
- `users/{uid}/data/main`: `{v,saved,fav,progress,presets,prompts,updatedAt}`; each section is a map `id -> {t:ms, v?, d?:1(tombstone)}`; merge = per-item last-write-wins, tombstones pruned after 30 days. Caps (client / rules): saved 500/600, fav 100/150, progress 200/250, presets 100/150, prompts 100/150, 4000 chars per prompt.
- Photo URL is never stored (read live from the provider only if the user opts in).
- Per session: 2 reads (profile + data) + optional 1 (kill switch, cached in sessionStorage) = 3; writes only on change, debounced 20 s, flushed on tab hide, min 10 s gap per doc (rules), max 30 writes/day/device (client), 3 email links/day/device.

## Budget (Spark: 50k reads, 20k writes/day; Auth free)
Assumptions per DAU: 1.5 sessions, 3 reads each = 4.5 reads (+1 per write if `notBlocked()` kept, ≈ +1.5), 1.5 writes (profile only on pref change).
| Registered | DAU 10% | Reads/day | Writes/day | Fit |
|---|---|---|---|---|
| 10,000 | 1,000 | ~6k | ~1.5k | yes (12% / 8%) |
| 100,000 | 10,000 | ~60k | ~15k | writes ok (75%), reads exceed 50k → drop `notBlocked()` (45k) and cache flags; at DAU 8% fits |
Hard ceiling ≈ 13k DAU for writes (1.5/DAU) and ≈ 11k DAU for reads; beyond that flip the kill switch (`sync:false`: accounts keep working locally) or move Firestore to Blaze with budget cap. Admin Users tab uses aggregate `count()` (1 read per 1000 docs) and one page of 50 docs per view, cached 10 min like the rest of admin.
**Verify before launch (owner, Console → Authentication → Usage/Quotas):** Firebase documents a low daily cap for **email-link sign-in emails on Spark** (about 5/day per project at last check, I could not confirm today's value). If so, email link is unusable at scale: keep Google as the main path, show email link only until quota errors (`e_limit` message already points to Google), or send links through our own Cloudflare Worker + Email Routing (custom flow, needs a Function-less token design; future work).

## Abuse and cost safety
- Gate 1 (client): consent checkbox, disposable-domain list (`disposable.js`, ~65 domains) plus rules regex (10 domains), 3 link emails/day/device, optional Cloudflare Turnstile widget on the email form (set `turnstileSiteKey` in `config.js`; same site key as contact form needs `aistepguide.com` hostname; soft gate only, no server verification without Functions).
- Gate 2 (free, real): **Firebase App Check** with reCAPTCHA v3/Enterprise (free tier) in the Console for Firestore + Auth; enable "Monitor" first, then "Enforce". Needs a site key from the owner (not in repo; public key can go in `config.js`; I did not wire `initializeAppCheck` because it needs that key; one line in `loadSDK()`).
- Gate 3: Firestore rules (verified email only, schema, caps, 10 s gap, owner-only `blocklist/{uid}`).
- Gate 4: Auth: Console → Authentication → Settings → "User account management": limit accounts per IP is automatic; use "Disable user" for abuse.
- Kill switch: (a) `enabled:false` in `config.js` + redeploy = UI gone, no SDK; (b) Firestore doc `publicConfig/accounts` `{signIn:false}` (stops new sign-ins) / `{sync:false}` (read once per session; owner edits it in Console/admin); (c) hard stop: AND `writesOn()==false` into the rules.

## Admin integration request (for `admin-ui`; I do not edit `dashboard/`)
New tab **Users** (owner-only, same one-shot cached reads as other tabs):
1. Counters: total registered (`count()` aggregate on `users`), new in last 7 days (`where createdAt >= …` + count), newsletter opt-ins (`where prefs.news == true` count), blocked (count). 1 aggregate read each (cache 10 min).
2. List: latest 50 `users` ordered by `createdAt desc` (fields shown: email, display name, createdAt, lang, news flag, blocked). No `data/main` reads, no saved items/prompts (personal content stays private). "Load more" with a cursor.
3. Search by exact email (`where email == x`, 1 read).
4. Actions: Block/Unblock = create/delete doc `blocklist/{uid}` `{at, reason?}` (owner-only via catch-all; rules deny that user's create/update) AND Disable/Enable the user in Firebase Console → Authentication (stops token refresh); Delete data (rare, support requests) = delete `users/{uid}/data/main` and `users/{uid}` (Auth record must be removed in Console → Authentication, document that button as a link).
5. Deletion requests: users delete themselves in-app, so no queue. For emailed requests use action 4 + Console.
6. Usage counters: reuse the Quota page's read/write counters; add a line "accounts: est. reads/writes today = DAU × 4.5 / 1.5" from `count()` of users with `updatedAt >= today`.
7. Kill switch toggles: edit `publicConfig/accounts` `{signIn,sync}` with two switches.
8. Consent: show `consent.at` only in detail view.
Demo data: add 5 fake users to `demo.js` so the tab works with `?demo=1`.

## Privacy policy additions (text for `website`; translate to 15 languages; replace [operator]/[contact])
> **Accounts (optional).** You can use this site without an account. If you create one, we store: your email address, an optional display name, your language/notification preferences, the date you accepted this policy, and the items you choose to sync (saved guides, favorite tools, checklist progress, tool presets and your prompt library). We do not store your Google password (we never see it), phone number, payment data, IP-based profiles or advertising identifiers, and we do not track you across sites.
> **Why / legal basis.** To provide the account and sync you requested (contract, GDPR Art. 6(1)(b)); to keep the service secure and prevent abuse (legitimate interest, Art. 6(1)(f)); newsletter notifications only if you opt in (consent, Art. 6(1)(a)), which you can withdraw any time on the Account page. LGPD and CCPA equivalents apply; we do not sell or share personal information.
> **Processors.** Google Ireland/LLC (Firebase Authentication and Cloud Firestore, hosting of the data, sign-in with Google) and, if you use the email form protection, Cloudflare (Turnstile). Data may be processed in the United States under Google's standard contractual clauses / Data Privacy Framework.
> **Retention.** Account data is kept until you delete your account. Accounts unused for 24 months may be deleted after a notice by email. Server logs of Firebase are kept by Google according to its terms.
> **Your rights.** On the Account page you can download all your data (JSON), edit it, turn off sync, and delete your account and data immediately (you are asked to sign in again to confirm). You can also write to [contact]. You may complain to your data protection authority (ANPD in Brazil, your EU authority, the California AG).
> **Children.** Accounts are for people aged 16+ (13+ where local law allows); we do not knowingly collect data from younger children.
> **Local storage.** Without an account, saved items stay in your browser's localStorage and are never sent to us.

## Owner steps
1. Firebase Console → Authentication → Sign-in method → enable **Email/Password → "Email link (passwordless sign-in)"** (Google already on). Check Authentication → Settings → Authorized domains includes `aistepguide.com` (done per handoff). Check the email-link daily quota (see Budget).
2. Review `docs/firestore-user-rules.proposal.txt`, merge into `firestore.rules`, deploy rules only (`firebase deploy --only firestore:rules`, CLI workaround in CLAUDE.md). Create `publicConfig/accounts` = `{signIn:true,sync:true}` in the Console.
3. (Recommended) App Check: Console → App Check → register web app with reCAPTCHA v3 (free) → send me/`website` the site key; Monitor 1 week, then Enforce for Firestore.
4. Tell `website` to integrate, `admin-ui` to build the Users tab, and approve the privacy text.

## CSP request for `/account/**` (security session §5.3; website to add in `site/firebase.json`)
`Content-Security-Policy: default-src 'self'; script-src 'self' https://www.gstatic.com https://apis.google.com https://challenges.cloudflare.com; connect-src 'self' https://*.googleapis.com https://*.firebaseio.com https://identitytoolkit.googleapis.com https://securetoken.googleapis.com https://firestore.googleapis.com; frame-src https://autoviral-studio-qk.firebaseapp.com https://accounts.google.com https://challenges.cloudflare.com; img-src 'self' data: https://*.googleusercontent.com; style-src 'self'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'` (+ `Cache-Control: no-store`, `Referrer-Policy: same-origin`). Site-wide script tags on other pages need `https://www.gstatic.com` only after sign-in (dynamic import).
Export + delete are on the account page (GDPR runbook): JSON download of local + server data; delete needs re-auth and removes `data/main`, `users/{uid}`, Auth user. `publicConfig/accounts` holds booleans only.

## Test status
Static: `node --check` on all JS; node harness (stubbed DOM) passed for store (save/unsave tombstones, fav, progress, prompts, presets, 500-cap), disposable list, validation errors, i18n (vi, full-EN fallback for other languages). NOT done: real browser rendering/screenshots (sandbox blocks Chrome; the in-app browser shows `file://` as a static snapshot without scripts and cannot bind a port), real Google/email-link sign-in, rules emulator (no npm). No test users created in production. First live test must be done after deploy with one clearly named test user, then delete it via the Account page.

**Key hygiene:** restrict the Firebase browser key in Google Cloud Console → Credentials: HTTP referrers `https://aistepguide.com/*`, `https://www.aistepguide.com/*`, `https://autoviral-studio-qk.firebaseapp.com/*`, `https://autoviral-studio-qk.web.app/*`; APIs: Identity Toolkit, Token Service, Firestore, Firebase Installations (owner step; SECURITY.md §4.3).
