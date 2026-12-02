# QA findings — 2026-12-02 (20 read-only reviewers + CI)

Totals (deduplicated): **P0 1** (2 reports, same root cause) · **P1 41** · **P2 ≈126** · **P3 ≈97**. Full per-area reports (P2/P3 included, exploit detail) are kept outside the repo (public repo): session notes folder `qa/01..20-*.md`. CI that guards the fixes: `.github/workflows/ci.yml` + `tests/` (see `docs/QA.md`).
Status: `FIXED` (by QA session) · `SENT→<session>` (fix request sent, waiting) · `OWNER` (needs the owner) · `OPEN`.

## P0
| # | Where | Issue | Status |
|---|---|---|---|
| 1 | `render.yml`, `render-long.yml` | Audio cache restored AFTER render → every run re-spends ElevenLabs chars; `render-long` budget counter is per job and fail-open (cap 9000 is not monthly) | render.yml FIXED (cache moved before render); render-long.yml + `render/tts.py` SENT→longform |

## P1 (by owner)
**graphics-v2 (render.py / templates)**: ffmpeg Popen return code never checked (truncated mp4 uploaded with exit 0) `render.py:836,848` · `say` missing on Linux aborts render `:589` · corrupt cached mp3 kills render `:586` · Shorts `eleven()` has no budget accounting `:540` · logo `detect()` false positives (notion/mistral/llama/Meta/Cursor in fr/es/pt text) → bogus logos or `--direct` ERROR. SENT.
**longform**: `render-long.yml` cache saved only on success (use restore/save with `if: always()`); input injection in `run:` (use env + regex); missing voice → silent video exits 0 `render_long.py:305`; budget fail-open (P0 above). SENT.
**news-pipeline**: crawl auto-disable never fires (fails not persisted), etag saved before parse, no global run deadline `crawl.py/common.py` · `plan_day` ignores scheduled items → 5/day YouTube cap not enforced `run.py:40` / `state.py:147` · publish workflow re-dispatches stale `plan.json` · approve dispatch can be dropped by shared concurrency group · index truncation (80/400) hides approved items from handoff · `parse_json` errors escape (`ValueError`), draft commit step not `if: always()`, failed stories never retried, 429 retry ignores Retry-After, **fact-check gate grounds numbers on LLM-written claims (hallucinations pass)** `gates.py:154`. SENT.
**website**: SW cache version = hash(CSS + file count) → stale pages/JS after deploy, cache-first for js/img `build.py:1473` + `sw.js` · no CSP/HSTS headers `site/firebase.json` · Arabic `.mock/.paper` forced LTR `style.css:241` · DE Impressum / FR Mentions légales still contain placeholders (live) and operator/governing-law are assumptions. SENT (placeholder/entity facts = OWNER).
**admin-ui**: no security headers in root `firebase.json` hosting (CSP, frame-ancestors, nosniff) · `javascript:` hrefs from Firestore data in `views.js:85,108,109`, `views2.js:29,53` (`esc()` is HTML-only; add `safeUrl`). SENT.
**yt-quota**: `yt_upload.py` accepts `public` privacy with no approval gate/dry-run; no retry/resumable upload; `docs/YT-QUOTA.md` still documents 1-project-per-channel and appealing the 4 suspended projects (contradicts HANDOFF §5). SENT.
**grabcast-post**: `publish-grabcast.yml`/`publish-facebook.yml` take a repo path but `out/` is gitignored → always "video not found"; fetch the render artifact first. SENT.
**QA session (unowned)**: HANDOFF said Brian vs Adam → FIXED · `YOUTUBE-SETUP.md` suggested per-channel projects (the cause of the suspension) → FIXED · `render.yml` input injection → FIXED.

## Status updates (session confirmations)
- **news-pipeline: all 12 P1 (a-l) FIXED** by the session (selftest 10/10 offline; not yet run on Actions).
- **grabcast-post: P1 FIXED** (publish-grabcast/publish-facebook download the render artifact into out/ before posting).
- **news-pipeline: content-standard value gate DONE** (`standard` gate in gates.py + prompts; failure = artifact `blocked`, not `failed`; FILLER list duplicated in gates.py and tests/check_content.py, keep in sync).
- **website: site P1/P2 FIXED and deployed** (SW cache hashes all files, CSP/HSTS/COOP + /admin/** headers, RTL, og image JSON-LD, per-language WebSite @id, DE/FR imprint noindex). 142 new articles scheduled with Go deeper/sources/verified; 16 old EN/VI articles to be upgraded next. Legal entity facts still OWNER.
- **Verified in code by QA (2026-12-02, idle sessions had already fixed them):** render.py (ffmpeg return code, `say` fallback, corrupt mp3 quarantine), logos `case:true`, tts.py global monthly fail-closed budget, render-long.yml `if: always()`, render_long.py refuses silent video, yt_upload.py (dry-run default, `--send`, private/unlisted only), YT-QUOTA.md deprecated sections, admin `su()` safe-URL + root firebase.json headers.
- Not yet re-verified by a real Actions run: everything above (push + first `ci` run needed).

## Fixed by QA session this round
`ci.yml` + `tests/` (new) · `render.yml` (cache before render, inputs via env + regex) · `scripts/sync.sh` (`-X ours` dropped code on conflict: now only `pipeline/data` auto-resolves, code conflicts stop the sync; commit errors no longer hidden) · secret regex widened in `sync.sh`, `make-public.sh`, `tests/scan_secrets.sh` (Google OAuth/refresh, Telegram, AWS, Slack, GitHub PAT, *_KEY=… assignments) · `make-public.sh` needs `--yes` and keeps a backup branch · `.gitignore` (+`__pycache__`, `*.pyc`, `.lighthouseci`) and two tracked `.pyc` untracked · HANDOFF/YOUTUBE-SETUP accuracy.

## Content value (docs/CONTENT-STANDARD.md rubric, 0-14, pass >= 11)
| Area | Avg | Pass | Biggest gaps |
|---|---|---|---|
| EN blog (47 articles) | 8.4 | 7/47 | 16 have no sources (Verifiable = 0 = auto-fail); no "Go deeper"; no runnable artifact or own measurement; persona stories read as real experience (label illustrative); `verified:` dates are in the future; overlapping articles (prompts, agents, RAG, tokens/context/caching) |
| Shorts scripts (10) | 6.9 | 0/10 | no expert beat; only tokens.* has a source scene; invented bar percentages look like data; tips are slogans not real captures; "1 token ~ 4 letters" is English-only but repeated in vi/de/fr/pt-BR |
| Tools (9) | 10.4 | 4/9 | pass: llms.txt/robots 13, price compare 12, caching calc 12, token counter 11; fail: context checker, CLAUDE.md gen, prompt builder, injection checklist (generic), video-maker (7); token counter is a heuristic (no real tokenizer), `verified` per provider not per model |
Mechanical lint (`tests/check_content.py`): 30/31 EN articles lack "Go deeper", 17 lack a source link, 14 lack a verified date, 0 duplicate paragraphs. Detail: notes `qa/21-23`.

Upgrade requests: website (articles 1-7 above), graphics-v2 (script upgrades), news-pipeline (value gate), free-tools (tool upgrades). Status: SENT.

## Verified OK (no action)
No secrets in tracked files or git history; 940 FAQ JSON-LD entries match visible text; every JSON-LD block parses; canonical/og:url/sitemap agree; client-side tools make no network calls; `seo_audit.py` FAIL=0; pipeline selftests pass.

## Workflow input-injection lint (CI warns)
12 places across `capture-shots.yml`, `news-approve.yml`, `news-crawl.yml`, `render-long.yml` interpolate `inputs.*` straight into `run:`. Fix = pass through `env:` and quote. Once clean, `tests/check_workflows.py` can be turned into a hard failure.

## Tracking
Update the Status column when a session confirms. CI (`ci.yml`) nightly + on push is the regression guard; first Actions run after the owner syncs will show real results (Lighthouse and full `render --check` have not run yet).

## CI red on first push (2026-12-02 05:00 UTC) — root causes
- `lint` failed at setup-python: `cache: pip` needs a requirements file. FIXED in ci.yml (cache removed).
- `site` and `site-deploy` failed at `seo_audit.py`: reproduced on a clean `git ls-files` copy: `FAIL: public file links/mentions /admin: /sw.js` (the SW now mentions `/admin` to bypass caching; the audit forbids any public mention). Real conflict between two website-owned files: SENT→website (exempt exactly `/sw.js` in the audit with a comment, do not loosen the rule otherwise). Not fixed until a green run.
## Further hardening backlog (P2)
- CSP still has `script-src 'unsafe-inline'`: build.py should emit sha256 hashes for each inline script (or move inline JS to hashed files) and drop `unsafe-inline`; keep `frame-src challenges.cloudflare.com`.
- HTML cached 300 s: acceptable, but pair with SW network-first for navigations so stale pages never outlive a deploy; verify SW update flow (skipWaiting + clients.claim + version bump) after the hash change.
- CI run on main `a9d3ae1`: lint GREEN; pipeline GREEN; content-lint GREEN (report-only). `site` RED = CI env bug (Pillow/fonts missing so 242 OG images not generated): FIXED in ci.yml (installs site/requirements.txt + noto fonts like site-deploy.yml). `render` RED = REAL: on Linux fonts (DejaVu/Liberation, what Actions renders with) `tokens.de.json` chips `tok:chip0/chip3` overflow the 40px content margin (x=31..) — Mac passes. SENT→graphics-v2.

## CI triage 2026-12-02 (30+ red runs in 24h) and performance
Before: 56 failed `ci` runs (41 = Dependabot PRs, one per package, many on old code; 15 = pushes during the fixes), 10 `site-deploy`, 4 `pipeline.yml`/`render.yml` (invalid YAML earlier in the day, fixed), 3 `tts-sample`/`voice-lab`. Root causes: (1) CI env: `cache: pip` without requirements, zsh missing, Pillow/fonts missing for OG images (fixed in ci.yml); (2) real defects found by CI: Linux-font chip overflow in tokens.de (graphics-v2), untranslated video-maker strings failing `seo_audit` (website/video-tool), `/admin` mention in sw.js (fixed by website), tracked Firebase key (fixed by accounts); (3) Dependabot noise: now 1 grouped PR/ecosystem/week, majors ignored; (4) 4 cancelled = concurrency cancel-in-progress (intended).
After (ci.yml): 7 lint shards + 6 render shards (per episode) + pipeline + site + content-lint + lighthouse + data-freshness + ci-ok gate = up to ~20 parallel jobs; pip cache; fail-fast off; error annotations via tests/ci_run.sh. Remaining red: site (video-maker i18n), tts-sample (de, voice-test session).
