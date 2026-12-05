# QA / CI guide

`.github/workflows/ci.yml` runs on push to main (bot data commits ignored), on PRs, nightly (03:17 UTC) and weekly (Mon 04:41 UTC, price/limit freshness). Never run these heavy checks on the owner's Mac; use Actions (or the cheap ones below).

| Job | What it checks | Local cheap equivalent |
|---|---|---|
| lint | workflow YAML + injection/pin lint, JSON validity, py compile, pyflakes, shell syntax, JS syntax (worker, sw.js), secret/email scan, logo/shot licence manifests | `python3 tests/check_workflows.py`, `python3 tests/check_json.py`, `bash tests/scan_secrets.sh`, `python3 tests/check_licenses.py` |
| render | `render.py --check` collisions on all scripts, `--direct` lint | (heavy) |
| pipeline | `pipeline/selftest.py` | `python3 pipeline/selftest.py` |
| site | build, `seo_audit.py` FAIL=0, broken links, size budget (<150KB/page) | `python3 tests/check_links.py`, `python3 tests/check_budget.py` |
| content-lint | `docs/CONTENT-STANDARD.md` mechanical checks on EN articles: Go deeper section, external source + verified date, worked example, AI-filler phrases, duplicate paragraphs (report-only; `--strict` later) | `python3 tests/check_content.py` |
| lighthouse | home, article, tools, ar, ja, 404: perf>=95, a11y>=95 (seo/best-practices warn) | Actions only |
| ui-overlap (own workflow `ui-overlap.yml`) | 15 langs x 375/768/1440 on home, guides hub, guide, resources hub+detail, apps hub+tool, admin login: text overlapping text/badges/icons, clipped text (no ellipsis), horizontal scroll, overlapping <44px tap targets, clipped focus rings; plus every diagram SVG (badge/label collisions, labels out of their box). Fails only on keys not in `tests/ui_overlap_baseline.json`; delete keys when fixed. Annotated screenshots + report.json as artifacts | `python3 tests/ui_overlap.py --dir site/public --langs en` (needs Playwright) |
| data-freshness | `site/apps/check_data.py --max-age 14` | `python3 site/apps/check_data.py` |

Rules: add a test in `tests/` when fixing a bug found by QA; keep the secret regex in `scripts/sync.sh`, `scripts/make-public.sh`, `tests/scan_secrets.sh` identical. Findings and status: `docs/QA-FINDINGS.md`.

## Before pushing
`bash tests/prepush.sh` (seconds): workflow lint, JSON, JS/shell syntax, secret scan, SEO gate if articles changed, `render.py --check` for changed render scripts.

## Deploy gate (site-deploy)
One build (SEO audit, internal links) → `seo-gate`, `article-qa`, `lang-mix`, `ui-overlap` on that artifact → deploy only when all are green. This also applies to the 3-hourly publishing runs. Emergency: run `site-deploy` manually with `skip_gates=true` (SEO audit and links still block). External links warn only on this path. After a real deploy, `lighthouse` (1/3 of URLs) and `site-qa` (en, vi, ar, Chromium) run as smoke; their nightly runs are the full sets.

## Content value rubric (docs/CONTENT-STANDARD.md §3)
Score 0-2 each: New value · Depth for experts · Clarity for beginners · Verifiable sources · Original (not copied) · Actionable · Honest/limits. Publish only if total >= 11/14 and no 0 on Verifiable or Original. Reviewers (blog, video scripts, tools) apply it by sampling; the mechanical part runs in `content-lint`.

## Rule: "done" means a green run
Never report a fix as finished until the matching run is green on Actions. Check with `curl -s https://api.github.com/repos/braydanamilio-spec/autoviral/actions/runs?per_page=5` (conclusion per run) and `.../runs/<id>/jobs` (failed step). Never loosen an audit to turn a run green; a failing audit is either a real defect (send it to the owning session) or a narrowly-scoped, commented exemption.
