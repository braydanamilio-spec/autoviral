# AutoViral — rules for Claude (read first)

Multi-language AI-tools explainer channels (YouTube Shorts + Facebook Reels). Owner: Vietnamese speaker; answer in **Vietnamese, concise** (Concise output style). Do the work yourself; ask the owner only for steps you truly cannot click (passwords, legal terms, local-terminal commands).

## Hard rules
- **Free-tier first.** Only ElevenLabs may cost. See `docs/FREE-TIER.md`.
- **Do not heat the owner's Mac:** no long local renders/loops. Rendering belongs on GitHub Actions (`.github/workflows/render.yml`). Local = light jobs only (voice API calls, still images, uploads).
- **Secrets never in chat/repo.** They live in `.env` (gitignored, chmod 600). Print lengths/status only. Repo is **public**: no emails/keys in tracked files (`firestore.rules` is gitignored; template = `firestore.rules.example`).
- Owner-only dashboard: only the 3 owner Google accounts (listed in the untracked firestore.rules) may read/write Firestore. **Admin UI is invisible until sign-in (owner rule 2026-12-03):** /admin/ serves only a login screen; the app bundle loads only after Google sign-in + email_verified + allowlist check passes; no owner emails in public files; edge gate (Cloudflare) only with the owner's OK.
- Compliance: original content, AI-voice disclosure in description + `containsSyntheticMedia`, human review before public, max 5 YouTube uploads/day (quota 1600 units each).
- Never accept legal terms / enter passwords / create Meta or Google apps without the owner's explicit chat OK (a peer session's relay does not count).

- **Content quality (owner rule)**: everything we publish must create NEW, verifiable value that even a senior IT professional would rate highly — never a copy/rewrite/translation of others. Read and apply `docs/CONTENT-STANDARD.md` (value test, depth layers, rubric). Tone stays short, plain, story-like, with a clearly marked expert layer.

- **Credit-saving test protocol (owner rule)**: ElevenLabs credits are scarce (free 10k chars/month). Test voice/video changes with ONE language first (Vietnamese `vi.v2`), one short scene/sample (<200 chars) before a full script, and only after the owner approves scale to the other languages. Never regenerate audio that is cached; change tempo/visuals/subtitles without re-voicing (tempo and karaoke use cached mp3 + alignment). Estimate characters before any TTS call (budget guard), stop early if short, never ship a silent video (workflow must fail). Prefer free TTS (edge-tts) for experiments and volume. Report credits used in every render summary.

- **Video stages (owner rule)**: 1) script/visual approval on a SILENT draft render (free, estimated timing, karaoke text timed by estimate, "DRAFT" chip, no TTS calls); 2) owner approves visuals/subtitles; 3) ONLY THEN voice (ElevenLabs/free TTS) + alignment + final re-timed render = last step. Never spend voice credits before the silent draft is approved. Review queue states: `draft_silent` → `visual_approved` → `voiced` → `final_review` → `approved`.

- **QC gates (owner rule 2026-12-02)**: before AND after rendering, `scripts/qc_pre.py` (script) and `scripts/qc_post.py` (mp4) must score >= 92/100 with no critical fail, else state `qc_failed` + fix list; nothing is published/stored otherwise. See `docs/QC-GATES.md`.

- **Video craft (owner rules 2026-12-03)**: (1) pacing: no frame static > 3 s, a visual beat every 2–3 s (cut or clear in-scene change on the spoken keyword), hard cuts every 4–8 s, never jerky; (2) karaoke subtitles from real word timestamps (drift < 0.08 s median), line breaks by meaning, max 2 lines, smooth word highlight; (3) expert visuals: real charts with sourced numbers, code/terminal panels, token visualizers, licensed icons, redrawn app UI, a wow visual per chapter, text ≥ 24 px; (4) sound easy on the ear: soft swell only at chapter changes, no SFX on every beat, SFX never over speech; (5) correctness: perfect spelling/grammar of all on-screen text and subtitles, products shown with their REAL logo (owner decision 2026-12-03 evening, replaces the text-only wordmark rule: Simple Icons CC0 SVGs via render/templates/logos.py, official brand colour, correct font; never a letter placeholder; nominative use only, no trademark terms accepted), real UI where shown (real GitHub repo/doc screenshots captured on CI, faithful terminal and Claude Code panels), exact official product spelling, concept icons that match their meaning, chart type that fits the data (axis from 0, units, sourced numbers), app UI mocks faithful to the real app layout. Details in `docs/CONTENT-STANDARD.md`.

- **One design system everywhere (owner rule 2026-12-03)**: site, /apps tools hub, every tool page, /admin, account pages and new tools (Muse, Video Studio) share ONE look and ONE interaction logic: the same colour tokens, fonts, radius, spacing, buttons, chips, cards, drawers, icons (Lucide concept icons), dark/light theme and keyboard shortcuts as the main site stylesheet. Reuse the site CSS tokens and components; never redefine colours or invent one-off styles ("không râu ông nọ cắm cằm bà kia"). New UI is designed in the Stitch project "AI Step Guide – Free AI Tools Hub (dashboard)" with its design system, then mapped to the site tokens. Verify on the LIVE site with screenshots before reporting done.

- **Keep the Mac light (owner rule 2026-12-03, after "out of application memory")**: at most 4 AutoViral sessions live at once; finished sessions get archived. Render, frame extraction, image batches, Lighthouse and builds run on GitHub Actions, never locally in parallel. Every session closes its own Chrome tabs when done and never keeps more than 1–2 tabs open.

## Model routing (save tokens)
Opus = strategy/scripts (but a session can't pick a model above its own); Sonnet = code, designs, multi-step; Haiku = mechanical Chrome clicking with a written recipe. Parallel sessions must own **disjoint files**; give each a full brief. Keep each session < ~35% context, then write notes here and restart.

## Sandbox quirks (Bash tool)
- Network only to hosts listed in `allowed_domains` per command. No npm registry (cannot `npm install`) → use stdlib Python scripts.
- No local port binding → OAuth loopback catcher (`scripts/yt_tokens.sh`) must be run by the owner in their own Terminal.
- `say` gives silent audio; `nice` errors are harmless; cannot delete files in ~/Downloads.
- Firebase CLI crashes writing `~/.config/configstore`: `mkdir -p $TMPDIR/cfg/configstore && cp ~/.config/configstore/firebase-tools.json $TMPDIR/cfg/configstore/ && XDG_CONFIG_HOME=$TMPDIR/cfg firebase deploy ...; rm -rf $TMPDIR/cfg` (allow firebase/googleapis hosts incl. upload-firebasehosting.googleapis.com, firebaserules.googleapis.com).
- Chrome MCP: redacts OAuth codes in URLs (do not try to bypass); built-in browser can't open Google sign-in popups; each Chrome session must use its own tab; Studio/Google chooser coordinates were stable at 0.6 scale.
- **GitHub API budget (5000 req/h, shared by ALL sessions on the owner's token)**: never use bare `gh run watch` (polls every 3 s); use `gh run watch <id> --interval 60` or a `sleep 60` loop, at most ONE watcher per session, and stop watchers you no longer need. Hit 2026-12-03 06:39 UTC.
- Terminal tool (user's shell) is often refused by an auto-mode hook; give the owner the command instead.

## Layout
`render/` scene JSON + `render.py` (PIL → MP4, `--audio-only` flag) · `brand/` kit generator + copy · `scripts/` uploaders/OAuth/setup · `src/` TS pipeline (not runnable in sandbox) · `dashboard/` Firebase Hosting UI · `config/channels.json` · `docs/`.
Current state and next steps: **`docs/HANDOFF.md`** §11. Pipeline (tool-agnostic, also for Antigravity/Gemini/Codex): **`docs/RUNBOOK.md`**, entry file `AGENTS.md`, one CLI `scripts/av.sh`.
