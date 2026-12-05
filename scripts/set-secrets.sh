#!/usr/bin/env zsh
# Push selected keys from .env to GitHub Actions secrets (values never printed). Run in your own Terminal.
set -e
cd "${0:A:h}/.."
OWNER="$(gh api user -q .login)"; REPO="${REPO:-autoviral}"
set -a; . ./.env; set +a
for k in ELEVENLABS_API_KEY EL_VOICE_PT_BR EL_VOICE_EN EL_VOICE_DE EL_VOICE_FR EL_VOICE_VI GEMINI_API_KEY \
  FB_PAGE_ID_PT_BR FB_PAGE_ID_EN FB_PAGE_ID_DE FB_PAGE_ID_FR FB_PAGE_ID_VI FB_PAGE_TOKEN_PT_BR FB_PAGE_TOKEN_EN FB_PAGE_TOKEN_DE FB_PAGE_TOKEN_FR FB_PAGE_TOKEN_VI \
  GRABCAST_API_KEY GRABCAST_API_BASE GRABCAST_WORKSPACE GRABCAST_ACC_YT_PT_BR GRABCAST_ACC_YT_EN GRABCAST_ACC_YT_DE GRABCAST_ACC_YT_FR GRABCAST_ACC_YT_VI \
  GRABCAST_ACC_YT_ES GRABCAST_ACC_YT_ID GRABCAST_ACC_YT_HI GRABCAST_ACC_YT_JA \
  GRABCAST_ACC_FB_VI GRABCAST_ACC_FB_EN GRABCAST_ACC_FB_PT_BR GRABCAST_ACC_FB_DE GRABCAST_ACC_FB_FR GRABCAST_ACC_FB_ES GRABCAST_ACC_FB_ID GRABCAST_ACC_FB_HI GRABCAST_ACC_FB_JA \
  CF_ANALYTICS_TOKEN CF_ACCOUNT_ID YT_API_KEY; do
  v="${(P)k}"
  if [ -n "$v" ]; then gh secret set "$k" --repo "$OWNER/$REPO" --body "$v" >/dev/null && echo "set $k"; else echo "skip $k (empty)"; fi
done
echo "Done. Secrets listed on: https://github.com/$OWNER/$REPO/settings/secrets/actions"
