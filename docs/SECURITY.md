# SECURITY — threat model, hardening plan, change log (owner: session `security`, 2026-12-02)

Free tier only. No secrets in this file (repo is public). Incident steps: `SECURITY-RUNBOOK.md`. Disclosure policy: `/SECURITY.md`.
Status legend: ✅ done · 🟡 ready, waits on someone · 🔴 not done / blocked · ⚠ residual risk.

## 0. Verified facts (curl/Chrome, 2026-12-02)
- Origin = Firebase Hosting (`x-served-by: cache-…`), DNS at Cloudflare **grey cloud** (A 199.36.158.100, `www` CNAME aistepguide.web.app). Only `contact-api` (Worker) is proxied. **No Cloudflare WAF/DDoS in front of the site today**; Firebase's Google edge absorbs L3/L4 floods; L7 abuse is only bounded by Spark quota (10 GB/month egress, 360 MB/day) → a cheap scraper loop can exhaust the quota and take the site down ("quota DoS").
- **Live response headers lack CSP, COOP, preload-grade HSTS** (live HSTS `max-age=31556926` = Firebase default). The hardened `site/firebase.json` in the repo is **not deployed yet** → `website` must deploy. `security.yml` will flag this until fixed.
- Cloudflare DNS: SPF `v=spf1 include:_spf.mx.cloudflare.net ~all`, DKIM `cf2024-1._domainkey` present, DMARC `p=none` (monitor-only), **no CAA**, DNSSEC state unverified (check the DNS → Settings page). SSL mode currently **Full** (not Strict).
- Firestore rules in `firestore.rules` (untracked): one catch-all `isOwner()` (email_verified + 3 owner emails). Public read/write = none. ✔ Good default; user rules proposal reviewed in §4.1.
- Pages inline 3 `<script>` blocks (one JSON-LD, language redirect, per-page language map) and inline CSS; no third-party scripts besides Cloudflare Turnstile on /contact. External links only to YouTube/Facebook.
- Cloudflare console change attempted: select **Full (Strict)** — the Save click was **refused by the session's auto-mode safety classifier**, nothing was changed. All Cloudflare/GitHub/Firebase console changes below therefore remain as **owner/parent one-clicks** (exact steps given). Do not treat any CF setting as applied unless §9 says so.

## 1. Threat model
| Asset | Threats | Today | Priority |
|---|---|---|---|
| Owner data (Firestore admin collections, inbox, keys metadata) | account takeover of 3 Google accounts, rules mistake, XSS in /admin | owner-only rules ✅; admin CSP header ✅(not deployed) | P0 |
| User accounts (users/{uid}, upcoming) | enumeration, mass signup/spam, rule bypass (delete→recreate), data requests | proposal only | P1 |
| API keys & tokens (`.env`, GitHub secrets: ElevenLabs, Gemini, GrabCast, FB page tokens, YouTube OAuth, FIREBASE_TOKEN) | leak via repo/log/PR, over-scoped tokens, long-lived CLI token | `.env` chmod 600, scanner in `sync.sh`; FIREBASE_TOKEN is a long-lived user token | P0 |
| Channel/Page tokens | Page hijack, spam posting | tokens only in `.env` | P0 |
| Content & brand | scraping/republishing, DMCA disputes, trademark claims | none | P2 |
| Uptime | L7 flood / quota exhaustion, bad deploy, cert expiry, DNS hijack | no WAF, no rate limit, cert auto | P0 |
| SEO reputation | negative SEO (spam backlinks, fake DMCA, injected links), hacked content, hreflang hijack, cloaking accusations, scaled-content-abuse | no monitoring | P1 |
| Supply chain | malicious Action/npm/pip update, compromised CDN | actions on floating tags | P1 |

## 2. Prioritised plan (who / when)
1. **P0 now (owner one-clicks, ≤15 min)**: Cloudflare: SSL mode Full (strict) → Always Use HTTPS → Min TLS 1.2 → HSTS → Bot Fight Mode → Security level Medium → (DNSSEC enable + Dynadot DS) → CAA + DMARC `p=quarantine` (§3.3). GitHub: 2FA enforced, secret scanning + push protection, branch protection (§4.6). Google accounts: 2FA with passkey/security key on the 3 owner Gmail accounts + Firebase owner account.
2. **P0 `website`**: deploy header set §5 (needs firebase.json ignore fix for `.well-known`), add `security.txt`/`ai.txt`, change `FIREBASE_TOKEN` → service account/OIDC (§4.5).
3. **P1**: Firebase Auth settings, App Check (Turnstile custom provider is NOT supported by App Check; use reCAPTCHA Enterprise free tier or skip until accounts launch), API-key referrer restriction (§4.2–4.3).
4. **P1 `cf-email`**: Worker hardening §4.4. **admin-ui**: XSS/CSP review §4.7. **accounts**: rule fixes §4.1.
5. **P2**: anti-scraping honeypot, license page, provenance log, disavow procedure (§6–7).

## 3. Edge / DDoS
### 3.1 Decision
| Option | Verdict |
|---|---|
| (a) Orange-cloud apex+www in front of Firebase Hosting, SSL Full (strict) | **CHOSEN, staged.** Free WAF managed ruleset, DDoS L7, bot fight, rate-limit rule (1 free rule), caching reduces Firebase egress (quota protection). Works with Firebase if (i) SSL = Full (strict) (Firebase serves a valid Google/LE cert), (ii) ACME HTTP-01 reaches the origin. Cloudflare auto-answers/forwards `/.well-known/acme-challenge/*` and exempts it from "Always Use HTTPS" and Bot/WAF — **do not add a custom rule that blocks or challenges that path** (add the skip rule in §3.2 as belt-and-braces). Firebase renews the cert ~30 days before expiry; with the proxy ON the public cert seen by visitors is Cloudflare's Universal cert, but Firebase still needs its own origin cert valid for Strict mode — if renewal ever fails: grey-cloud the two records (rollback ≤1 min), re-verify in Firebase Console, re-enable. |
| (b) Migrate to Cloudflare Pages | **Fallback** only if (a) breaks renewal twice. Pages (unlimited bandwidth, free) needs a CI deploy path (wrangler, secrets), Direct Upload from `site-deploy.yml`, Firebase headers → `_headers`, redirects → `_redirects`; ~half-day for `website`. Not needed now. |
| (c) Proxied subdomain only | Rejected: the canonical host is the apex; splitting hosts hurts SEO. |

### 3.2 Staged rollout (do in this order; test after each with the commands in §3.4)
1. SSL/TLS → Overview → Configure → **Full (Strict)** → Save. (Origin cert is valid, nothing changes for visitors.) Test.
2. SSL/TLS → Edge Certificates: **Always Use HTTPS = On**, **Minimum TLS = 1.2**, TLS 1.3 On, **Automatic HTTPS Rewrites On**, **HSTS**: enable, max-age 6 months, includeSubDomains On, preload **Off** until a week of clean runs, No-Sniff On. (HSTS header from Firebase already exists; Cloudflare HSTS is an extra.)
3. Security → Settings: **Security level = Medium**, **Browser Integrity Check = On**, Challenge passage 30 min, **Bot Fight Mode = On** (free; do NOT enable "Block AI bots" if we want AI search citations — decision §6.1: we use "Allow" for AI Crawl Control search crawlers, block training crawlers).
4. Security → Security rules → Custom rules (5 free): 
   - R1 `Skip ACME`: `(starts_with(http.request.uri.path, "/.well-known/acme-challenge/"))` → Skip all remaining custom rules, managed rules, rate limiting, Bot Fight (if offered).
   - R2 `Admin challenge`: `(starts_with(http.request.uri.path, "/admin"))` and `not cf.client.bot` → Managed Challenge.
   - R3 `Known bad paths`: `(http.request.uri.path contains "/wp-" or http.request.uri.path contains "xmlrpc" or http.request.uri.path contains ".env" or http.request.uri.path contains ".git/" or http.request.uri.path contains "phpmyadmin")` → Block.
   - R4 `Honeypot trap` (§6.2): `(http.request.uri.path eq "/trap/do-not-follow/")` → Block (verified bots never see the path: it is `Disallow`ed in robots.txt).
   - R5 `Country challenge` (only if abuse seen): `(ip.geoip.country in {…})` → Managed Challenge. **Not enabled by default.**
5. Security → Rate limiting rules (free: 1 rule, 10 s window): `starts_with(path,"/contact")` or `host eq contact-api.aistepguide.com` : 5 requests / 10 s per IP → Block 10 s (Worker already limits 5/hour/IP; this is the cheap outer shell). If only one rule is allowed, pick the Worker host.
6. Security → WAF → Managed rules: Cloudflare Free Managed Ruleset **On**. (OWASP is paid.)
7. Cache Rules (free): cache `*.html` Edge TTL 5 min respecting origin; static `/assets/*`, `/img/*` Cache Everything 1 month; this cuts Firebase egress and protects the 360 MB/day quota. Smart Tiered Cache On. Do **not** cache `/admin/*` or `/.well-known/acme-challenge/*`.
8. DNS → proxy ON for `aistepguide.com` (A) and `www` (CNAME). Keep MX/TXT/Worker records as they are. Wait 2 min; run §3.4.
9. Turn on **Always Online** only if needed; leave **Rocket Loader / Auto Minify / Email Obfuscation OFF** (they rewrite inline JS/HTML and break CSP hashes and JSON-LD).
10. Rollback: DNS → grey cloud both records (instant).

### 3.3 DNS / email authentication
- **CAA** (add via DNS → Records; CAA on apex covers subdomains). Include every CA Firebase/Cloudflare may use so nothing breaks: `0 issue "letsencrypt.org"`, `0 issue "pki.goog"`, `0 issue "ssl.com"`, `0 issue "sectigo.com"`, `0 issue "digicert.com"`, `0 iodef "mailto:security@aistepguide.com"`. (Cloudflare Universal SSL rotates among these; omitting one can break renewal.)
- **DMARC**: now `p=none`. After 2 weeks of reports and no legit failures → `v=DMARC1; p=quarantine; adkim=s; aspf=s; pct=100; rua=mailto:dmarc@aistepguide.com`. (Create alias `dmarc@` in Email Routing; or use a free reporter such as Cloudflare DMARC Management in the Email section — no extra mailbox needed.) `p=reject` after 4 more clean weeks.
- **SPF** `~all` is right while only Cloudflare routes mail; send-as from Gmail is not used. If Gmail "send as hello@" is ever enabled, add `include:_spf.google.com`.
- **DKIM**: `cf2024-1._domainkey` exists ✅.
- **DNSSEC**: Cloudflare → DNS → Settings → *Enable DNSSEC*, copy the DS record, add it at **Dynadot** (Domain → DNSSEC). Owner step (Dynadot login). Verify `dnsviz.net` or `delv`.
- **MTA-STS/TLS-RPT**: optional; skip (inbound only via Cloudflare).
- Subdomain takeover: no dangling CNAMEs today (`www`→web.app is live). Re-check after every DNS change.

### 3.4 Verification commands (run after each stage; expect 200, valid cert, intact SEO)
```bash
curl -sSI https://aistepguide.com/ | head -20             # 200, server: cloudflare after proxy
curl -sS  https://aistepguide.com/sitemap.xml | head -c 300
curl -sS  https://aistepguide.com/ | grep -c 'hreflang'    # >0
curl -sSI http://aistepguide.com/ | grep -i '^location'    # https://...
curl -sSI https://aistepguide.com/.well-known/acme-challenge/test | head -3   # not 403/1020
echo | openssl s_client -servername aistepguide.com -connect aistepguide.com:443 2>/dev/null | openssl x509 -noout -issuer -enddate
```
Firebase Console → Hosting → domain `aistepguide.com` must stay "Connected". The `security.yml` daily run alerts if TLS < 10 days or http→https breaks.

## 4. Data & identity security
### 4.1 Firestore rules audit
Current (untracked `firestore.rules`): single catch-all owner rule. ✅ No public access, `email_verified` enforced. Hardening and review of `docs/firestore-user-rules.proposal.txt` (owned by `accounts`):
1. **BUG — block bypass**: `allow delete: if isMe(uid)` + `blocked` flag inside `users/{uid}`: a blocked user deletes their doc, recreates it without `blocked`, and is unblocked. Fix: keep blocks in an owner-only collection `blocklist/{uid}` (covered by the catch-all), check `!exists(/databases/$(database)/documents/blocklist/$(uid))`; or disable the account in Firebase Auth (Console → Authentication → user → Disable) which also stops token refresh. Prefer both.
2. `gapOk()` is bypassed the same way (delete+create, 2 writes). Accept (cost is quota only) or add a `lastWrite` doc in an owner-only path; recommended: accept, rely on App Check + Firestore quota alerts.
3. `disposable()` regex list is client-visible, fine; the real control is *Email-link only after Turnstile/App Check*, plus Authentication → Settings → "Block sign-up of specific domains" is Identity Platform (paid) → not available on Spark; keep rules-based deny list.
4. Good: `hasOnly` key allow-lists, size caps, server-time `updatedAt`, uid-scoped reads, no list queries (rules only allow `get` on a path the user knows because the match is per-doc; `read` also allows list of `/users/{uid}` collection? — `match /users/{uid}` with `allow read: isMe(uid)` restricts queries to that doc id; OK).
5. `publicConfig/accounts` public read: acceptable (kill-switch flags only). Keep content to booleans.
6. Add explicit deny-by-default comment; add `request.resource.data.email == request.auth.token.email` on updates (already on create) — email field is immutable ✅ via affectedKeys.
7. Add **Firestore usage alert**: Firebase Console → Usage (Spark has hard caps: 50k reads/day, 20k writes/day) → a write flood by one signed-in user stops writes for everyone → keep `publicConfig/accounts.sync=false` kill switch documented (RUNBOOK §6).
8. Test in the Rules Playground / emulator before deploy: (a) anon read users/X denied; (b) uid A read users/B denied; (c) A create users/A with extra key denied; (d) A write `blocked` denied; (e) owner read any allowed; (f) unauthenticated read `publicConfig/accounts` allowed; everything else denied.

### 4.2 Firebase Auth
Console → Authentication → Settings: **User actions**: *Email enumeration protection = ON* (hides whether an email exists), *Delete account / create account* enabled only for the web client; **Authorized domains**: only `aistepguide.com`, `www.aistepguide.com`, `autoviral-studio-qk.firebaseapp.com`, `autoviral-studio-qk.web.app` — **remove `localhost`** in production (add back only while developing). Sign-in methods: Google + Email link only (disable password sign-in so no password policy/credential-stuffing surface; if password is ever enabled: min length 10 + require uppercase/lowercase/number). Email templates: sender name fixed, action URL domain `aistepguide.com`. Admin owners: 2-step verification on their Google accounts (Google Account → Security → passkey).
Status: 🔴 owner/parent in Firebase console (account `/u/4/`).

### 4.3 API key restriction (Firebase web key)
The Firebase web API key is public by design, but restrict it: Google Cloud Console → APIs & Services → Credentials → *Browser key (auto created by Firebase)* → Application restrictions **HTTP referrers**: `https://aistepguide.com/*`, `https://www.aistepguide.com/*`, `https://autoviral-studio-qk.firebaseapp.com/*`, `https://autoviral-studio-qk.web.app/*`; API restrictions: Identity Toolkit, Token Service, Firestore, Firebase Installations. **Do not create a project or a new key under a different project.** Consider the project's suspension incident: touch nothing else in Cloud Console. Status: 🔴 owner (needs the project owner Google login).

### 4.4 Contact Worker (`cloudflare/contact-worker.js`, owner `cf-email`) — review
✔ Origin allow-list, honeypot, Turnstile server-side, secrets in bindings, size caps, header-injection strip (`clean`), message length cap.
Change requests (send to `cf-email`):
1. `req.json()` has no body cap → check `Content-Length` ≤ 16 KB and `Content-Type: application/json` before parsing (else 413/415).
2. In-memory rate map resets per isolate; bind a **KV namespace `RATE`** (free) so 5/hour/IP persists; also add a global daily cap (e.g. 200 mails/day) to prevent mailbox flooding.
3. Validate Turnstile result `hostname == aistepguide.com` and `action` if set; send `idempotency_key`.
4. `ALLOWED_ORIGINS`: drop `www` only if `www` redirects; otherwise keep. Do not reflect `ALLOWED_ORIGINS[0]` for disallowed origins in `Access-Control-Allow-Origin` (it currently returns the primary origin on mismatch — harmless since POST is rejected with 403, but return no ACAO header).
5. Email body: strip/limit URLs? Keep plain text; neutralise `Reply-To` display name (already strips `<>"`); also strip `;` `,` `\0`.
6. Remove `workers.dev` route once the custom domain is live (`workers_dev=false`), so the WAF/rate-limit on `contact-api.aistepguide.com` is not bypassable.
7. Do not echo input in responses ✔ (only codes). Log nothing personal.
8. Add `Cache-Control: no-store`, `X-Content-Type-Options: nosniff` to responses.

### 4.5 Secrets and key hygiene (rotation calendar)
| Secret | Where | Scope/min privilege | Rotate |
|---|---|---|---|
| ELEVENLABS_API_KEY | `.env`, GH secret | no `voices_read`, usage cap alert | 90 d |
| GEMINI_API_KEY | `.env`, GH secret | AI Studio free key; restrict to Generative Language API only | 90 d |
| GrabCast key ("AutoViral publisher") | `.env` | workspace-scoped; create a second read-only key if supported | 90 d |
| FB page tokens | `.env` | page-level, long-lived; permissions = pages_manage_posts, pages_read_engagement only | on staff/app change; Meta "Debug token" check monthly |
| FB app secret | `.env` | never in Actions logs | on suspicion |
| YouTube OAuth refresh tokens | `.env` | scope youtube.upload/youtube only | revoke at myaccount.google.com/permissions on suspicion |
| FIREBASE_TOKEN | GH secret | **long-lived user token = full account power** → replace with a **service account JSON limited to roles `Firebase Hosting Admin`** (and `Firebase Rules` only if rules deploy from CI) stored as `FIREBASE_SERVICE_ACCOUNT` (workflow already supports it). Do **not** create a new GCP project; create the key inside `autoviral-studio-qk` IAM only with the owner's explicit OK. | 90 d |
| Turnstile secret, Worker bindings | Cloudflare | server-side only | 180 d |
| Cloudflare API token (if ever used) | — | zone-scoped, DNS edit only, IP-restricted | 90 d |
| `gh` token | owner terminal | fine-grained, repo-scoped; no admin:org, no delete_repo | 90 d |
Rules: `.env` mode 600 (`chmod 600 .env`; verify `stat -f %Lp .env`), encrypted backup: `tar c .env | gpg -c > ~/Backups/env-$(date +%F).gpg` on an external drive, never in cloud sync/iCloud Desktop; secrets as **GitHub Environment secrets** (`production`, required reviewer = owner) for publish workflows so a compromised branch/PR cannot read them; no secrets in `run:` interpolation (use `env:`); never echo; Actions log masking is automatic only for registered secrets (derived values are not masked).

### 4.6 GitHub / Actions hardening (settings verified/changed by owner; links in repo → Settings)
- Account: 2FA on `braydanamilio-spec` (passkey), recovery codes stored offline. Org-level n/a.
- Settings → Code security: **Secret scanning ON, Push protection ON, Dependabot alerts + security updates ON, private vulnerability reporting ON, Code scanning (CodeQL default setup) ON** (free for public repos).
- Branch protection / ruleset on `main`: require PR? The bots push to `main` (`pipeline/data/`, site content) so a PR requirement would stop automation — instead: **block force-push and deletion, require linear history, require status checks `ci` (not on bot paths)**, allow bypass for GitHub Actions only. Add `CODEOWNERS` (`* @braydanamilio-spec`, `/.github/ @braydanamilio-spec`, `firestore.rules*`, `cloudflare/`, `SECURITY.md`) — file owned by this session: create after owner confirms the handle (listed here, not created, to keep public handles out of tracked files only if the owner prefers).
- Settings → Actions → General: *Workflow permissions = Read repository contents* (**currently read/write at repo level — workflows that push set `permissions: contents: write` explicitly; ask qa-ci to verify every workflow has a top-level `permissions:`**), "Allow only actions created by GitHub + verified creators" or an allow-list, **"Require approval for all outside collaborators' workflow runs"**, fork PR workflows get no secrets (default).
- Pin third-party actions by commit SHA (Dependabot `github-actions` ecosystem now opens PRs; first-party `actions/*` may stay on major tags; `dorny/paths-filter` in `ci.yml` is third-party → pin first).
- No `pull_request_target`; no `${{ github.event.* }}` inside `run:` (checked daily by `security.yml`).
- Environments: `production` with required reviewer for publish-facebook / publish-grabcast / site-deploy secrets.
- **Public repo risk**: everything pushed is public — workflow logs too. Never `set -x`, never print `.env` values. Issue/PR templates must not ask for secrets.

### 4.7 Admin (`dashboard/`, owner `admin-ui`) review requests
1. Replace `'unsafe-inline'` in `/admin/**` CSP: move inline scripts to files or hash them; CSP currently allows `img-src https:` and `connect-src https://*.googleapis.com` (broad) — restrict to `firestore.googleapis.com identitytoolkit.googleapis.com securetoken.googleapis.com`.
2. All data rendered from Firestore/GitHub API/inbox (contact messages = **attacker-controlled text**) must use `textContent`/escape, never `innerHTML`; add Trusted Types report-only.
3. Sign-in: assert `email_verified` and the owner allow-list client-side AND rely on rules; log out after 12 h idle; no tokens in `localStorage` beyond Firebase SDK defaults; the optional WebCrypto vault must derive keys with PBKDF2 ≥ 310k iterations/Argon-like and never store the passphrase.
4. Add `rel="noopener noreferrer"` on external links; `Cache-Control: no-store` ✔.
5. Admin URL is unlisted: `noindex` + `X-Robots-Tag` ✔, not linked in footer/legal pages or robots.txt (owner decision; `seo_audit.py` fails if `/admin` appears in public files except sw.js), behind Cloudflare rule R2 (§3.2) once proxied.

### 4.8 App Check plan
Spark is free for Firestore enforcement. Providers: reCAPTCHA Enterprise (free ≤10k assessments/month) or reCAPTCHA v3. Turnstile is **not** a built-in App Check provider. Plan: register web app with reCAPTCHA v3 (needs a Google site key; the owner clicks through ToS), enable App Check **monitor mode** for Firestore + Auth first (1 week), then enforce. Only when `accounts` is live (no value before). Status: 🔴 later, owner click.

### 4.9 Supply chain
- `site-deploy.yml` installs `firebase-tools@13` (pinned major) and `pip install pillow` (unpinned) — pin both (`pillow==X`) in a `requirements.txt`; Dependabot pip then maintains it.
- No CDN scripts on the site (only Turnstile from Cloudflare, loaded from `challenges.cloudflare.com` which cannot use SRI by design). Any future CDN `<script>` must carry `integrity`+`crossorigin`.
- Daily `security.yml` runs `pip-audit` / `npm audit` and flags unknown external hosts in page HTML.

## 5. Headers / CSP — change request for `website` (`site/firebase.json`)
Deploy to a **preview channel first**: `firebase hosting:channel:deploy sec-test --expires 1d` (Spark allows channels), open the channel URL, load /, /contact/ (Turnstile), /admin/, /account/, install PWA, check console for CSP violations, then `firebase deploy --only hosting`.
1. Fix `ignore`: remove `"**/.*"` (it drops `.well-known/` from deployments) → `["firebase.json","**/node_modules/**","**/.git/**","**/.DS_Store"]`.
2. Global `**` block (replace values; keys not listed stay as today):
```json
{ "source": "**", "headers": [
 { "key": "Strict-Transport-Security", "value": "max-age=31536000; includeSubDomains" },
 { "key": "X-Content-Type-Options", "value": "nosniff" },
 { "key": "Referrer-Policy", "value": "strict-origin-when-cross-origin" },
 { "key": "X-Frame-Options", "value": "SAMEORIGIN" },
 { "key": "Permissions-Policy", "value": "camera=(), microphone=(), geolocation=(), payment=(), usb=(), serial=(), bluetooth=(), interest-cohort=()" },
 { "key": "Cross-Origin-Opener-Policy", "value": "same-origin-allow-popups" },
 { "key": "Cross-Origin-Resource-Policy", "value": "same-site" },
 { "key": "X-Permitted-Cross-Domain-Policies", "value": "none" },
 { "key": "Content-Security-Policy", "value": "default-src 'self'; script-src 'self' 'unsafe-inline' https://challenges.cloudflare.com; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; media-src 'self' blob:; font-src 'self' data:; connect-src 'self' https://contact-api.aistepguide.com https://*.workers.dev; frame-src https://challenges.cloudflare.com; worker-src 'self'; manifest-src 'self'; frame-ancestors 'self'; base-uri 'self'; object-src 'none'; form-action 'self'; upgrade-insecure-requests" }
]}
```
   Notes: HSTS `preload` is **not** added yet (preload is near-irreversible; add after the apex + every subdomain served HTTPS-only for 4 weeks, then submit at hstspreload.org). `unsafe-inline` for scripts stays until phase 2 because pages carry per-page inline JS; **phase 2**: `build.py` (website) computes `sha256` of each inline `<script>` and writes `<meta http-equiv="Content-Security-Policy" content="script-src 'self' 'sha256-…' https://challenges.cloudflare.com">` per page; the header then keeps `unsafe-inline` for style only (header+meta are intersected, so the stricter one wins; inline `style=""` attributes need `style-src 'unsafe-inline'` or `style-src-attr`). Nonces are impossible on static hosting. Remove `https://*.workers.dev` from `connect-src` when the custom domain is live.
3. **`/account/**`** (accounts session; Firebase Auth+Firestore) — add a more specific source with its own CSP: `script-src 'self' 'unsafe-inline' https://www.gstatic.com https://apis.google.com; connect-src 'self' https://*.googleapis.com https://firestore.googleapis.com https://identitytoolkit.googleapis.com https://securetoken.googleapis.com; frame-src https://autoviral-studio-qk.firebaseapp.com https://accounts.google.com; img-src 'self' data: https://lh3.googleusercontent.com` and COOP `same-origin-allow-popups` (needed for popup sign-in).
4. `/admin/**` keep the existing block but narrow `connect-src` per §4.7.
5. Cache: HTML `public, max-age=300, must-revalidate` ✔; `/assets/**` immutable 1 year ✔ (file names must be hashed); `/sw.js`, `/offline.html`, `/manifest.webmanifest`: `no-cache` ✔; `/.well-known/**`: `public, max-age=3600`; `/robots.txt`,`/sitemap.xml`: `public, max-age=3600`.
6. Service worker: never cache `/admin/**`, `/account/**` API calls or `contact-api` (verify in `sw.js` fetch handler).
7. GA-free analytics must be same-origin or Cloudflare Web Analytics (beacon from `static.cloudflareinsights.com` would need adding to `script-src`/`connect-src`; prefer the dashboard-only "Web analytics (no JS)" via edge).
Acceptance: securityheaders.com grade A+ (needs no `unsafe-inline` for A+; A with phase 1), Mozilla Observatory ≥ B+, zero CSP console errors on /, /contact/, a blog post, /vi/, /ar/ (RTL), /tools/video-maker/.

## 6. Anti-scraping & content theft (legit, low-risk, no cloaking)
1. **robots/AI policy decision**: allow Googlebot/Bingbot and AI *search* citations (Google-Extended = Gemini training control only; OAI-SearchBot, PerplexityBot allowed); **disallow training crawlers**: `GPTBot`, `CCBot`, `ClaudeBot`, `anthropic-ai`, `Google-Extended`, `Bytespider`, `Amazonbot`, `PetalBot`, `Applebot-Extended`, `meta-externalagent`, `Diffbot`, `ImagesiftBot`, `omgili`. Request to `website` (robots.txt generator in `build.py` line ~1594): append one `User-agent: X` / `Disallow: /` block per bot above, keep `Sitemap:`. Add `/.well-known/ai.txt` (provided) and `llms.txt` at root (allowed: summary of site for answer engines, links to canonical pages; **no hidden text**). Cloudflare AI Crawl Control (visible in the dashboard) can enforce "block AI training" for free → turn on *Block* for training category, *Allow* for search.
2. Rate-limit/bot rules: §3.2. Verified good bots (`cf.client.bot`) are never challenged. **Never serve different content to bots vs. users**; the language redirect is client-side `navigator.languages` JS (same HTML for everyone; Googlebot sees EN and every language is crawlable via hreflang + sitemap) → compliant, and `security.yml` checks UA parity daily.
3. **Honeypot** (optional, low risk): a link `<a href="/trap/do-not-follow/" rel="nofollow" aria-hidden="true" tabindex="-1" style="position:absolute;left:-9999px">` in the footer is **hidden text/links = risk of looking like cloaking** → do NOT use visible-hidden CSS. Alternative that is Google-safe: do not link it at all; list `Disallow: /trap/` in robots.txt and let rule R4 block clients that request it anyway (bad bots read robots.txt to find hidden paths). Included in §3.2.
4. Provenance/fingerprinting (legit): every article carries author, `datePublished`, `dateModified` in JSON-LD (`Article`, `author`, `publisher`, `isBasedOn`); keep an append-only **provenance log** `docs/PROVENANCE.md` (url, first-publish date, git commit SHA, draft source list); unique phrasing, a named coinage per article (e.g., "step-ladder prompt") makes copies searchable; Wayback Machine "Save Page Now" for each new article (free, dated proof) and Google Search Console URL inspection same day. Image/video: C2PA not available free; keep originals in `out/` and logo/shot source notes in `docs/SHOTS.md`.
5. Content theft response: **DMCA playbook** in RUNBOOK §7 (host abuse form → Google "Report scraper"/legal removal → Bing).
6. **License statement** (request to `website`: text for `/copyright-and-takedown/` and footer): "© AI Step Guide. Articles/scripts/images/tools text: all rights reserved. You may quote up to 100 words with a visible link to the source page; code snippets marked 'free to use' are MIT; no AI-training or bulk republishing without permission — legal@aistepguide.com."

## 7. Negative SEO / black-hat defence and self-compliance
- **Monitoring (owner steps → `docs/SEO-LAUNCH.md`)**: Google Search Console (Domain property via DNS TXT — can be added in Cloudflare by the owner), Bing Webmaster Tools; turn on email alerts for *Security issues*, *Manual actions*, *Coverage*; weekly 5-min review: Links report (top linking sites), Crawl stats, Pages → "Soft 404", "Duplicate, Google chose different canonical".
- Backlink spam: monthly look at Search Console → Links; disavow **only** for clear PBN/spam surges *with a manual action or measurable drop* (Google says routine disavow is unnecessary). Procedure: export domains → `disavow.txt` (`domain:evil.example`) → upload via Search Console disavow tool (owner login; link: https://search.google.com/search-console/disavow-links).
- Hacked-content/injection detection: **daily `security.yml` job** (sample 25 URLs + home): unknown external script/iframe hosts, hidden-link patterns, obfuscated JS, spam keywords, canonical host mismatch, home noindex, robots blanket disallow, sitemap size drop (<100), Googlebot-UA vs browser size parity, TLS, headers, uptime (hourly). Failure → GitHub issue labels `security`,`ci-failure`.
- Fake DMCA / hreflang hijack: hreflang uses absolute same-host URLs with return links (checked by `seo_audit.py`, FAIL=0); canonical check above.
- Self-compliance review (2026-12-02): (1) **no cloaking**: same HTML to all UAs; language redirect = JS on the client, home is EN default and every language URL is crawlable; (2) **no hidden text/PBN/doorway pages**: language versions are real translations with hreflang (Google: acceptable); (3) **scaled content abuse**: 15 languages × articles + daily news pipeline is the highest-risk area — mitigations already in CONTENT-STANDARD (new value, sources, human review) — require: no more than ~3 new articles/day/language in the first weeks, **no publication of machine-translated pages without review in that language** (use `noindex` until reviewed), every news piece has our original analysis, visible author/reviewer line, AI disclosure page exists (`/ai-content-disclosure/` ✔), no auto-generated thin tag/search pages indexed (`/search/` is disallowed ✔); (4) no comment/UGC inputs ✔ (contact form only; messages are not published); (5) affiliate disclosure page exists ✔; (6) `rel="sponsored nofollow"` on affiliate links (check `build.py`).

## 8. Disputes / legal
- **IP/provenance log**: `docs/PROVENANCE.md` (create when first entry: owner of `website` + `news-pipeline` append) with columns: asset/URL · type (own/AI-generated/licensed/fair-use screenshot) · source URL · license · date · AI disclosure Y/N. Logos: used nominatively only to identify the product; no implication of endorsement; add "All product names, logos and brands are property of their respective owners" in footer/disclaimer ✔ (`/disclaimer/`). Screenshots: product UI captured by us (`docs/SHOTS.md`), cropped, with attribution chip; remove on request within 48 h.
- Takedown intake: `legal@aistepguide.com` (Email Routing ✔) + `/copyright-and-takedown/` page ✔. SLA: ack 2 business days, action 5.
- Trademark: do not use others' marks in channel names/domains/logos; product comparisons are factual with sources.
- GDPR/CCPA requests (with `accounts`): access/export = account page "Download my data" (JSON from `users/{uid}`); erasure = account page delete → Firestore delete rules allow self-delete ✔ + Auth user delete; email-only requests to `privacy`-purpose alias `legal@` → verify via sign-in-from-account email, respond ≤30 days; contact form messages are kept ≤12 months then deleted from the mailbox. See RUNBOOK §6.
- Aliases requested: **`security@`** (Cloudflare Email Routing → owner mailbox) for SECURITY.md/security.txt; optional `dmarc@`. Ask the parent to create them (Email Routing → Routes → Create address). `cf-email` owns Email Routing.

## 9. Change log (what was actually changed)
| Date | Where | Change | Status |
|---|---|---|---|
| 2026-12-02 | repo | added `.github/workflows/security.yml`, `.github/dependabot.yml`, `SECURITY.md`, `site/.well-known/{security.txt,ai.txt,README.md}`, `docs/SECURITY*.md` | ✅ files (not yet pushed; `sync.sh` by owner) |
| 2026-12-02 | Cloudflare → SSL mode Full → Full (Strict) | selected in UI but **Save refused** by the auto-mode classifier; **no change was made** | 🔴 pending owner/parent |
| 2026-12-02 | all other CF/GitHub/Firebase console settings (§3.2, §4.6) | **not touched** (same safety gate) | 🔴 pending |
`security.yml` local dry-run against the live site passed (26 pages, 738 sitemap URLs, no spam/foreign hosts, UA parity OK).

## 10. Residual risks
⚠ Spark quota DoS until proxy+cache is on; ⚠ single-owner Google accounts (phishing/takeover) — passkeys essential; ⚠ long-lived FIREBASE_TOKEN until replaced; ⚠ 15-language machine content may trigger scaled-content demotion; ⚠ public repo logs; ⚠ Firestore Spark caps can be exhausted by a signed-in abuser (kill switch); ⚠ Cloudflare account itself (enable 2FA, API tokens scoped).

- 2026-12-02 update: `website` deployed §5 headers (verified live: CSP, HSTS 1y, COOP, CORP, Permissions-Policy), `.well-known/{security.txt,ai.txt}` (200), robots.txt blocks 13 training bots + `/trap/`, per-page CSP meta sha256, pinned pillow; /admin link removed from footer/legal pages and from robots.txt. Still open on website: /copyright-and-takedown/ license text, llms.txt, service account instead of FIREBASE_TOKEN.
