#!/usr/bin/env zsh
# One-time: Google Drive (drive.file) consent -> GitHub secrets GDRIVE_CLIENT_ID / GDRIVE_CLIENT_SECRET / GDRIVE_REFRESH_TOKEN.
# Run in your own Terminal: `zsh scripts/drive-setup.sh`. A browser opens: sign in with the Drive owner account and click Allow. Values are never printed.
# Client: GDRIVE_CLIENT_ID/SECRET from .env, else reuses the existing YT_CLIENT_ID/SECRET (same Google Cloud project; no new project).
set -e
cd "${0:A:h}/.."
getv() { grep -E "^$1=" .env 2>/dev/null | head -n1 | cut -d= -f2-; }
export GDRIVE_CLIENT_ID="${GDRIVE_CLIENT_ID:-$(getv GDRIVE_CLIENT_ID)}"; export GDRIVE_CLIENT_SECRET="${GDRIVE_CLIENT_SECRET:-$(getv GDRIVE_CLIENT_SECRET)}"
[ -n "$GDRIVE_CLIENT_ID" ] || { GDRIVE_CLIENT_ID="$(getv YT_CLIENT_ID)"; GDRIVE_CLIENT_SECRET="$(getv YT_CLIENT_SECRET)"; export GDRIVE_CLIENT_ID GDRIVE_CLIENT_SECRET; echo "Using the existing YouTube OAuth client."; }
[ -n "$GDRIVE_CLIENT_ID" ] && [ -n "$GDRIVE_CLIENT_SECRET" ] || { echo "No OAuth client in .env (GDRIVE_* or YT_*)."; exit 1; }
OWNER="$(gh api user -q .login)"; REPO="${REPO:-autoviral}"
tmp="$(mktemp)"; trap 'rm -f "$tmp"' EXIT
python3 scripts/drive_oauth.py "$tmp" || { echo "No token captured (timeout or consent error). Run again."; exit 1; }
gh secret set GDRIVE_CLIENT_ID --repo "$OWNER/$REPO" --body "$GDRIVE_CLIENT_ID" >/dev/null
gh secret set GDRIVE_CLIENT_SECRET --repo "$OWNER/$REPO" --body "$GDRIVE_CLIENT_SECRET" >/dev/null
gh secret set GDRIVE_REFRESH_TOKEN --repo "$OWNER/$REPO" --body "$(cat "$tmp")" >/dev/null
echo "GDRIVE_CLIENT_ID / GDRIVE_CLIENT_SECRET / GDRIVE_REFRESH_TOKEN set on $OWNER/$REPO."
