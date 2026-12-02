# Ads readiness (AdSense and others): OFF by default

Nothing is live. `site/config.json -> ads` has `enabled: false` and an empty `publisher_id`, so the build emits no ad markup, no ad script, no consent banner. `ads.txt` is a comment-only file. Turning ads on later is a config change plus the owner steps below. Test layout without an account: `ADS_PREVIEW=1 python3 site/build.py` (renders labelled placeholders), then `python3 site/seo_audit.py`.

## 1. Where slots appear (when enabled)
```
ARTICLE (/guides/*)                 LIST / HUB                TOOLS (/tools, /apps/*)
┌────────────────────────┐          no ads in v1 (planned:    no ads in v1 (planned: one slot
│ H1, meta, share bar     │          one slot after every     BELOW the result panel, never
│ takeaways               │          6-8 cards)               between inputs and buttons)
│ para 1-4                │
│ [ AD middle 280px ]     │ <- after paragraph 4, only if the article has > 9 paragraphs
│ rest of article, FAQ    │
│ sources                 │
│ [ AD end 280px ]        │
└────────────────────────┘  sidebar (>= 1060 px only): [ AD side 600px, sticky ]  (hidden on mobile, never sticky on mobile)
```
Rules built in: every slot is an `<aside class="adslot">` with a fixed `min-height` (CLS = 0), a visible localized "Advertisement" label (15 languages, string `ad_label`), no ad above the first screen of content, never on legal pages, contact, search, 404, offline, admin, account (the audit fails the build otherwise: `seo_audit.py` "ad slot on a page not eligible", missing label, missing min-height). The ad script loads only after the visitor presses Accept.
Not yet built (needs real traffic data first): list-page slots, tool-result slot, "top" slot under the title. Slot ids go in `config.json -> ads.slot_ids`.

## 2. Consent
- Banner (only when ads enabled): Accept and Reject are equal-weight buttons, text in 15 languages (`consent_*` strings), choice kept in `localStorage.consent` (granted/denied), reject = no ad script, the site works the same.
- EEA / UK / Switzerland: Google requires a **Google-certified CMP (IAB TCF 2.2)** for personalized ads. Free option: Google's own "Privacy & messaging" (Funding Choices) CMP inside the AdSense account; it replaces our banner for those regions (turn our banner off for them or in general when you adopt it). Alternatives: Cookiebot free tier (small sites), Klaro/Osano are not TCF-certified. Consent Mode v2: the Google CMP sets it; if you ever add gtag, set `ad_storage`, `ad_user_data`, `ad_personalization`, `analytics_storage` default to `denied` and update on Accept.
- CSP when ads go live (update `site/firebase.json` `**` header and re-test on a preview channel): `script-src` += `https://pagead2.googlesyndication.com https://*.google.com https://*.googletagservices.com https://tpc.googlesyndication.com`, `img-src` += `https: data:`, `frame-src` += `https://googleads.g.doubleclick.net https://tpc.googlesyndication.com https://*.google.com`, `connect-src` += `https://pagead2.googlesyndication.com https://*.google.com`. The per-page `sha256` CSP meta must be relaxed for the ad script (meta `script-src` += the same hosts) or removed on ad pages.
- Privacy + Cookie pages: today they say "no advertising, no ad cookies" (accurate). BEFORE enabling ads replace those sentences in all 15 languages with the draft below (and have a lawyer review).
> Draft: "We show ads served by Google and its partners. They may use cookies or similar identifiers to show and measure ads; in the EEA/UK/Switzerland this only happens after you accept. You can reject at any time via our cookie banner or manage Google's settings at https://adssettings.google.com. We do not sell your personal information. Ads are marked 'Advertisement'."

## 3. AdSense / Publisher policy checklist (status)
| Requirement | Status |
|---|---|
| Original, valuable content (no scraped, rewritten, thin, machine-translated filler) | Articles >= 1200 words with sources, Go-deeper, formats varied (audit gate). 15 languages were written natively then reviewed by native-reviewer agents; AI-assisted content is disclosed on `/ai-content-disclosure/`. A human owner review of each language is still advisable before applying. |
| About, Contact, Privacy, Terms, Cookie, Disclaimer, DMCA, Accessibility pages | Present in 15 languages. **Imprint/operator identity is a placeholder** until the owner supplies real details (legal entity, address). AdSense expects clear ownership info. |
| Navigation clear, no empty/under-construction pages | OK; channel pages removed; `/account/` not shipped; admin not linked. |
| No prohibited content (hacking/cracking, copyright, adult, dangerous, deceptive) | Content is educational AI guidance. Review `claude-code` / MCP / prompt-injection articles: they discuss security defensively only. |
| Copyright / user images | All figures are self-drawn SVG or generated OG images; no stock photos. Real screenshots (session `shots`) must be our own captures with source noted. |
| Affiliate links | Not used yet. When added: `rel="sponsored nofollow"`, visible disclosure (page `/affiliate-disclosure/` exists). |
| Ad / content ratio, no intrusive formats | Max 2 in-article slots + 1 sticky desktop sidebar slot per article; no popup, no interstitial, no anchor/vignette ads (switch those OFF in the AdSense auto-ads settings; do NOT enable auto ads at first, use manual slots). |
| Site must be live >= some weeks with real traffic | Owner step (see below). |
| ads.txt | `https://aistepguide.com/ads.txt` exists (comment only). Auto-filled with the Google line when `publisher_id` is set. |

## 4. Risky pages (word counts of rendered text, EN)
Thin or tool-like pages should be enriched BEFORE showing ads on them (they currently get no slots): `/tools/` (~160 words), the four `/topics/*` hubs (~180 each: add an intro and a learning path), `/apps/compare/` (~235) and the comparison pair pages (mostly tables: add a written verdict and method), tool pages (utility with little supporting text: each needs a "how it works / when to use / limits" section, already partly present). Resources are checklist downloads with a short body: keep them ad-free. The audit rule for article pages (>= 1200 words, one H1, author, dates, sources) already gates article eligibility.

## 5. Owner steps (when ready)
1. Let the site accumulate content and some organic traffic first (AdSense reviews quality, usually wants weeks of real pages; there is no fixed traffic minimum for AdSense itself).
2. Provide real operator/imprint details (entity, address, contact) for the Imprint and About pages.
3. Sign up at adsense.google.com with the domain `aistepguide.com`; verify ownership (meta tag/ads.txt). Do not paste the code snippet in pages manually.
4. After approval: set `ads.enabled=true`, `ads.publisher_id="ca-pub-XXXXXXXXXXXXXXXX"`, create ad units (Display, responsive) and put ids in `ads.slot_ids`; update CSP (section 2), privacy/cookie wording, adopt the Google CMP for EEA/UK/CH; run build + audit; deploy to a preview channel; check console, CLS, Lighthouse.
5. Measure before/after (PageSpeed: CLS must stay 0, LCP unchanged). If ads slow the site, drop the sidebar slot first.

## 6. Experience warnings
No popups that block the page, no interstitials, no ads near download buttons or the video-maker controls, no ads in the first screen on mobile, no "sticky footer" ad. Keep the 1:5 ad-to-content feel; fewer, labelled slots perform better and keep Core Web Vitals green.

## 7. Alternatives and extras (traffic expectations are approximate, check each network's current terms)
- **EthicalAds** (developer/AI audience, privacy-friendly, no cookie banner needed): accepts small developer-focused sites; good fit for the tools hub.
- **Carbon Ads**: curated, for design/developer sites with an established audience; invitation-style approval.
- **Ezoic / Mediavine / Raptive**: ad management with higher RPM; they set traffic minimums (Mediavine and Raptive: tens of thousands of monthly sessions; Ezoic has a low entry bar but adds scripts that hurt speed). Not before real traffic.
- **Direct sponsorship + affiliate**: usually best for a niche AI audience: a "Sponsored by" block on tools or a newsletter slot; use `rel="sponsored"` and a disclosure.
- Free tools that need no ads: donations (Ko-fi/GitHub Sponsors), the newsletter (planned).
