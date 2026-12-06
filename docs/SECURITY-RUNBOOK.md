# SECURITY RUNBOOK — incident response (owner: session `security`)
Golden rules: **contain first, then rotate, then investigate**. Never paste secrets into chat/issues. Work from `/Users/mrquyenbk/Documents/Brazil TECH AI /autoviral` (trailing space in parent path). Record every incident as a dated bullet at the bottom of this file (no secret values).
Console shortcuts: Cloudflare https://dash.cloudflare.com (zone aistepguide.com) · Firebase https://console.firebase.google.com/u/4/project/autoviral-studio-qk · GitHub repo `braydanamilio-spec/autoviral`.

## 1. Key / token leak (in repo, log, chat, screenshot)
1. Assume compromised. If it is in git history of the PUBLIC repo it is already scraped: **rotate first**, history rewrite is optional and secondary.
2. Rotate at the provider (table in `docs/SECURITY.md` §4.5):
   - ElevenLabs: profile → API keys → delete + create. Gemini: AI Studio → API keys → delete + create. GrabCast: grabcast.click/account.html#api → regenerate.
   - Facebook page token: developers.facebook.com → Graph API Explorer (or `fb-connect` flow) → new long-lived page token; revoke old via App → Settings → Advanced "Reset app secret" if the app secret leaked.
   - YouTube OAuth: https://myaccount.google.com/permissions → remove "AutoViral" → re-consent (`scripts/yt_tokens.sh` in owner's Terminal).
   - Firebase CI token: `firebase logout --token` impossible → revoke at https://myaccount.google.com/permissions ("Firebase CLI"), then create a service account key (owner OK) and update `FIREBASE_SERVICE_ACCOUNT`.
   - Cloudflare Turnstile secret: Turnstile → widget → Rotate secret; then `wrangler`/dashboard Worker secret `TURNSTILE_SECRET`.
3. Update `.env` (keep `chmod 600 .env`), then `zsh scripts/set-secrets.sh` to refresh GitHub secrets (owner Terminal). Check `gh secret list` shows new update times.
4. Purge: `git log -S'<first 6 chars>' --oneline` to locate; if needed `git filter-repo --replace-text` (owner Terminal) + force-push, then ask GitHub support to clear cached views (Settings → Security → "Report a leak" not needed once rotated).
5. Verify: failed old-key probe returns 401; run `security.yml` (workflow_dispatch) → secret scan green.

## 2. Defacement / injected content / hacked site
Signals: `security` issue from daily job, Search Console "Hacked content", visitor report.
1. Contain: Cloudflare → Security → **Under Attack mode** (if proxied) or Firebase Console → Hosting → *Release history* → **Roll back** to the last good release (one click, free).
2. Find the cause: who can deploy? (GitHub Actions `site-deploy` token, `FIREBASE_TOKEN`, owner machine). Review GitHub → Settings → Security log & Actions runs; Firebase → Project settings → Users and permissions; Cloudflare → Audit log.
3. Rotate FIREBASE_TOKEN/service account (§1), remove unknown collaborators, force-sign-out sessions (Google account → Security → Your devices).
4. Rebuild from clean git: `python3 site/build.py && python3 site/seo_audit.py` then deploy with the CLAUDE.md Firebase workaround.
5. Search Console: request review if flagged; resubmit sitemap; inspect URLs.

## 3. DDoS / traffic flood / quota exhaustion
Signals: Firebase Hosting quota warning, site 429/"Quota exceeded", Cloudflare Analytics spike.
1. If DNS is grey-cloud: **turn the orange cloud on** for `aistepguide.com` and `www` (needs SSL = Full (strict) first; docs/SECURITY.md §3.2) and set Security level **High** / **Under Attack** temporarily.
2. Security → Events: find dominant IP/ASN/country/UA → custom rule Block or Managed Challenge on that expression; add rate-limit rule.
3. Cache everything static (Cache Rules) to shield the 360 MB/day Spark egress limit.
4. If the Worker is flooded: Workers → `aistepguide-contact` → Settings → disable route; or set secret `CLOSED=1` (if implemented). The site stays up.
5. After: write the pattern into a permanent rule; keep Under Attack off (it hurts UX/SEO).

## 4. Account takeover (owner Google / GitHub / Cloudflare / Meta / user accounts)
Owner account suspected: 1) Change password from a clean device, revoke all sessions (Google → Security → "Sign out of all devices"), 2) remove unknown 2SV methods/app passwords/recovery numbers, 3) check forwarding/filters in Gmail (a hijacker's first move), 4) review Firebase/Cloudflare/GitHub audit logs, 5) rotate everything in §1, 6) re-run `security.yml`.
Public user account abuse: Firebase Console → Authentication → user → **Disable** (stops sign-in and token refresh), owner adds `blocklist/{uid}` doc (see SECURITY.md §4.1), delete data only on user request/legal need.
Mass signup spam: set `publicConfig/accounts` `{signIn:false, sync:false}` (Firestore console, owner) = kill switch; site keeps working local-only.

## 5. Email / domain incidents
- Spoofing seen (DMARC reports/bounces): move DMARC to `p=quarantine` then `reject` (SECURITY.md §3.3).
- Mailbox flooded via contact form: Worker route off + Turnstile secret rotate; Email Routing → Rules → drop rule for sender patterns.
- Domain hijack risk: Dynadot account 2FA, registrar lock ON, auto-renew ON (expiry in the Dynadot dashboard), DNSSEC on. If DNS records changed unexpectedly: Cloudflare → DNS → Audit log; restore from `Export` backup (do `DNS → Records → Export` monthly and keep the file out of git).

## 6. User data requests (GDPR / CCPA) — with session `accounts`
1. Intake: contact form or `legal@`; verify identity by asking them to send from the account email or via the signed-in account page. Log (date, type, outcome; no personal data) in `docs/PROVENANCE.md` footer section "DSR log".
2. Access/portability: account page export of `users/{uid}` + `users/{uid}/data/main` as JSON (≤30 days).
3. Erasure: user self-delete (rules allow delete) + delete Auth user (Console → Authentication) + confirm in writing; contact emails deleted from mailbox.
4. Do-not-sell: we sell nothing; say so. Breach notification: if personal data may be exposed → inform affected users within 72 h (EU) by email, state what/when/what to do.
5. Kill switch for the sync feature: `publicConfig/accounts.sync=false`.

## 7. Content theft / disputes
Incoming takedown (against us): ack ≤2 business days → check provenance (`docs/PROVENANCE.md`, asset source/licence) → if valid, remove/replace within 5 days, keep a record; if not valid, reply with the licence/provenance evidence. Do not argue publicly.
Outgoing (someone copies us): 1) Evidence: URL, screenshot, Wayback capture, our first-publish date (git commit + Search Console inspection), 2) contact site owner (`abuse@`/contact form), 3) host abuse (`whois`, Cloudflare abuse form https://abuse.cloudflare.com), 4) Google: Legal removal (https://support.google.com/legal/troubleshooter/1114905) and Search Console copyright report, "Report scraper" webform; Bing: https://www.bing.com/webmaster/tools/contentremoval, 5) YouTube: copyright takedown form in Studio (copied videos), Facebook: IP report form. Templates: statement of ownership, URL list, original URL, "good faith belief", signature (owner signs — legal statements are the owner's).
Fake/abusive DMCA against us: counter-notice only through owner decision.

## 8. Negative-SEO surge
Backlink spam wave or ranking drop: Search Console → Manual actions (none = fine) → Links → export → disavow only if pattern is clear (SECURITY.md §7). Check injection job results, hreflang/canonical audit (`python3 site/seo_audit.py`), `curl -A Googlebot` parity, robots.txt unchanged.

## 9. Cloudflare rollback quick card
DNS → grey-cloud `aistepguide.com` + `www` (instant). SSL mode back to Full if a handshake error (525/526) appears. Remove the last custom rule if legit users are blocked (Security → Events shows the matched rule). Firebase domain status must say "Connected".

## 10. Periodic checks (calendar)
Weekly: Search Console alerts, Actions `security` run green. Monthly: Cloudflare Security Events review, DNS export, `.env` encrypted backup, GitHub security overview. Quarterly: rotate keys (SECURITY.md §4.5), re-verify branch protection/2FA, run Lighthouse + securityheaders.com. Yearly: renew `security.txt` Expires, domain renewal check.

## Incident log
- (none yet)

## Known false positives of `security.yml` (checked 2026-12-06; issues #12, #13)
The daily full run stays red until the security owner updates the workflow (hourly runs only probe uptime, so a green hourly run proves nothing about these).
- Repo scan: `dashboard/config.js` is the Firebase **web** config (public by design); `scripts/sync.sh` matches its own scan pattern with a placeholder address. `pull_request_target` is no longer present.
- Live: `static.cloudflareinsights.com` is our Cloudflare Web Analytics beacon (missing from ALLOW); "robots blocks whole site" matches the intentional per-bot blocks of AI training crawlers (`User-agent: *` allows the site); `/admin/` now answers with the Cloudflare Access redirect, which has no `x-robots-tag` (nothing is served without login).
