# GROWTH — free organic growth for aistepguide.com (plan, 2026-12-03)

## What already exists
`site/seo_audit.py` (whole built site, pass/fail), `pipeline/keywords.py` (free autosuggest/trends), `scripts/collect_metrics.py` (`pipeline/data/metrics/*`), `scripts/video_to_post.py` (video → post drafts), `tests/check_content.py` (report-only content lint).

## What this adds
1. **SEO article gate** `scripts/seo_gate.py` + workflow `seo-gate` — 0–100 per article, fix list, fails below **85**. Weights: title 10, description 10, headings 12, internal links 15, sources 15, hreflang 8, structured data 12, readability 10, value 8. Scheduled drafts are scored from source; built pages also get hreflang/JSON-LD checks.
2. **Growth report** `scripts/growth_report.py` + nightly workflow `growth` → `pipeline/data/metrics/growth.json` (for `/admin`) and `growth.md` (readable): keyword ideas, translation gaps, SEO score per article, traffic when connected.
3. **Content**: publish only pieces that pass the gate and `docs/CONTENT-STANDARD.md`. Drafts wait in `site/drafts` and publish through `docs/WEB-AUTO-PUBLISH.md` (no owner approval).

## Weekly loop (10 minutes)
1. Open `growth.md`. Pick one keyword idea where we can add our own test or measurement (autosuggest is noisy: skip off-topic queries, and "new_article" only means no title covers the words).
2. Write it, run `python3 scripts/seo_gate.py --only vi/<slug>`.
3. Fix the lowest-scoring existing articles when traffic shows they matter.

Limits: autosuggest gives no search volume. Search Console (free) is the next data source and needs the owner to verify the domain. No social posting is automated here.

## `growth.json`
Envelope as in `docs/METRICS.md` (`schema, kind, generated_at, last_ok_at, status, reason?`), plus `pass_mark`, `summary{articles,avg_score,below_pass,by_lang}`, `traffic{status,reason?,views_28d?,visits_28d?,top_pages?}`, `keywords{vi,en}[{query,seed,hits,weight,coverage,closest,action}]`, `translation_gaps[{id,have,missing}]`, `articles[{key,url,title,publish_at,score,fixes,views_28d?}]`.
Raw URL: `https://raw.githubusercontent.com/braydanamilio-spec/autoviral/main/pipeline/data/metrics/growth.json`. The admin card is not built yet.

## Owner step: turn on traffic (`web.json` is `not_connected`)
1. Cloudflare → My Profile → API Tokens → Create Token → Custom. Permission: `Account` · `Account Analytics` · `Read`. Account Resources: Include → your account. Create, then copy.
2. In your Terminal (token goes from clipboard to `.env` and GitHub secrets):
```bash
cd "/Users/mrquyenbk/Documents/Brazil TECH AI /autoviral" && printf 'CF_ANALYTICS_TOKEN=%s\n' "$(pbpaste)" >> .env && zsh scripts/set-secrets.sh
```
3. Check `.env` also has `CF_ACCOUNT_ID` (non-secret, see `docs/METRICS.md`).
4. GitHub → Actions → `metrics` → Run workflow (`web`), then `growth` → Run workflow.
5. Update `docs/PRIVATE-ACCOUNTS.md` with which Cloudflare account owns the token.
