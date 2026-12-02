#!/usr/bin/env zsh
# Push selected keys from .env to GitHub Actions secrets (values never printed). Run in your own Terminal.
set -e
cd "${0:A:h}/.."
OWNER="$(gh api user -q .login)"; REPO="${REPO:-autoviral}"
set -a; . ./.env; set +a
for k in ELEVENLABS_API_KEY EL_VOICE_PT_BR EL_VOICE_EN EL_VOICE_DE EL_VOICE_FR EL_VOICE_VI GEMINI_API_KEY; do
  v="${(P)k}"
  if [ -n "$v" ]; then gh secret set "$k" --repo "$OWNER/$REPO" --body "$v" >/dev/null && echo "set $k"; else echo "skip $k (empty)"; fi
done
echo "Done. Secrets listed on: https://github.com/$OWNER/$REPO/settings/secrets/actions"
