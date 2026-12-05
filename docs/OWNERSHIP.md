# Who owns which area (parallel sessions)

One writer per area. To change another area, message its session; do not edit it in parallel. Work in your own `git worktree`/clone from fresh `origin/main`; never `git add -A`.

| Area | Paths | Owner session |
|---|---|---|
| Web CI + UI tests | web workflows (`ci`, `site-*`, `lighthouse`, `ui-*`, `lang-mix`, `seo-gate`, `article-qa`, `apps-*-sweep/smoke` wiring), `tests/ui_*`, `tests/prepush.sh` | web CI (site-checks) |
| Home page and design | `site/home*.py`, `site/static/style.css`, `site/art.py`, `design/**` | design |
| Free tools | `site/apps/**` | apps-upgrade |
| Video, render, pipeline | `render/**`, `pipeline/**`, video workflows | ci-video / video-scripts |
| SEO and growth tooling | `scripts/growth*`, SEO/analytics scripts | growth-seo |
| Admin | `dashboard/**` | admin |
| Security | `.github/workflows/security.yml`, `docs/SECURITY*.md` | security |

Needs the owner's OK: deleting data, media, voice samples, brand files, backups or unmerged branches; rewriting git history.
