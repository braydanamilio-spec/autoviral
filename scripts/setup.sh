#!/usr/bin/env zsh
# One-shot setup: GitHub repo + Actions secrets + Cloudflare Pages dashboard.
# Run from anywhere:  zsh "/Users/mrquyenbk/Documents/Brazil TECH AI /autoviral/scripts/setup.sh"
set -e
cd "${0:A:h}/.."
bash scripts/install-hooks.sh   # core.hooksPath=.githooks: pre-push runs tests/prepush.sh
REPO="${REPO:-autoviral}"

echo "== GitHub =="
gh auth status
OWNER="$(gh api user -q .login)"
[ -d .git ] || git init -q -b main
git add -A && git commit -qm "AutoViral: pipeline, renderer, dashboard" || true
gh repo view "$OWNER/$REPO" >/dev/null 2>&1 || gh repo create "$OWNER/$REPO" --private --source=. --remote=origin --push
git push -u origin main 2>/dev/null || true

echo "== Secrets (values read from .env, never printed) =="
set -a; . ./.env; set +a
for k in ELEVENLABS_API_KEY EL_VOICE_PT_BR EL_VOICE_EN EL_VOICE_DE EL_VOICE_FR EL_VOICE_ES_MX GRABCAST_API_KEY GRABCAST_WORKSPACE; do
  v="${(P)k}"; [ -n "$v" ] && gh secret set "$k" --repo "$OWNER/$REPO" --body "$v" >/dev/null && echo "set $k" || echo "skip $k (empty)"
done

echo "Cloudflare skipped: dashboard is hosted on Firebase (autoviral-studio.web.app)."
echo "Done. Repo: https://github.com/$OWNER/$REPO"
