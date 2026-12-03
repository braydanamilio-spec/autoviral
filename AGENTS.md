# AGENTS.md — start here (any AI agent: Claude Code, Antigravity, Gemini, Codex, Cursor)

AutoViral = 5 AI-explainer channels (pt-BR, en, de, fr, vi) on YouTube + Facebook, and the hub site https://aistepguide.com (15 languages, free tools, owner-only /admin). Free tier everywhere.

## Read in this order
1. `CLAUDE.md` — hard rules (security, money, compliance, video craft). They apply to every agent, not only Claude.
2. `docs/RUNBOOK.md` — the full automated pipeline, commands, gates, states.
3. `docs/HANDOFF.md` §11 — latest state, file ownership, what is in flight.
4. The doc of the area you will touch (`docs/LONGFORM.md`, `docs/QC-GATES.md`, `docs/SITE.md`, `docs/ADMIN.md`, `docs/TOOLS-HUB.md`, ...).

## Non-negotiables
- Owner speaks Vietnamese: reply in Vietnamese, short, result first.
- Repo is PUBLIC: never commit secrets or emails; secrets live in `.env` / GitHub secrets.
- Heavy work runs on GitHub Actions, not on the owner's Mac.
- QC PRE and POST ≥ 92/100 with no critical before anything is stored or published; never loosen a threshold to pass.
- Nothing public, no terms accepted, no purchases, no new Google Cloud projects/accounts without the owner's explicit OK in chat.
- Commit only the files you own: `zsh scripts/av.sh push "msg" <files…>`.

## One-entry commands
`zsh scripts/av.sh status | qc <slug> <lang> | render <slug> <lang> [hf] [sound] | fetch <runId> | deploy | push "<msg>" <files…>`

## Before you stop
Write ≤ 5 lines of state into `docs/HANDOFF.md` §11 (what changed, what is pending, run ids) so the next agent continues without re-reading history.
