# SEO launch checklist (owner actions; nothing here needs a password from Claude)

Prereq: `aistepguide.com` is live on Firebase Hosting (see `docs/SITE.md`, "DNS records"). Then rebuild with the default base URL and redeploy so canonical/sitemap use the real domain.

## 1. Google Search Console (free)
1. https://search.google.com/search-console -> Add property -> **Domain** -> `aistepguide.com`.
2. Copy the TXT record Google shows -> Dynadot -> DNS Settings -> add a TXT record on host `@` (keep the existing Firebase TXT too) -> Verify.
3. Sitemaps -> add `https://aistepguide.com/sitemap.xml` (contains EN, VI and pt/de/fr landing pages with hreflang).
4. URL inspection -> paste `https://aistepguide.com/` and `https://aistepguide.com/vi/` -> "Request indexing".
5. After a few days check: Pages (indexed vs not), Core Web Vitals, Search results (queries). Fill the keyword table in `docs/COMPETITORS.md` (W10) with real numbers.

## 2. Bing Webmaster Tools (free; also feeds DuckDuckGo/Yahoo)
1. https://www.bing.com/webmasters -> sign in -> **Import from Google Search Console** (fastest) or add the site and verify by DNS TXT.
2. Submit the same sitemap URL.

## 3. IndexNow (optional, instant pings to Bing/Yandex etc.)
1. Generate any 32-character hex key, create a file `site/public/<key>.txt` containing the key (add it to `site/static` handling or tell Claude to wire it into `build.py`).
2. After each deploy ping: `https://api.indexnow.org/indexnow?url=https://aistepguide.com/guides/what-are-tokens/&key=<key>`.

## 4. Link the hub everywhere
- YouTube: each of the 5 channels -> Customize -> Basic info -> Links -> add `https://aistepguide.com` (vi channel: `https://aistepguide.com/vi/`). Put the matching guide URL in the first lines of each video description.
- Facebook: each Page -> Edit -> Website. Then put the Page URLs into `site/config.json -> facebook_pages` and rebuild (buttons appear on the site).

## 5. Ongoing habits
- Publish 1-2 guides a week, keep `date`/`updated` honest, re-verify facts monthly (`verified` in `site/taxonomy.json`).
- Re-run `python3 site/build.py && python3 site/seo_audit.py` before every deploy (must print FAIL=0).
- Do not buy backlinks. Earn them: free cheat-sheets, the token estimator, answering questions with links on communities where it is allowed.
- Add analytics only after updating the privacy policy (Firebase/Google Analytics free tier, cookie notice if required in your target countries).
