#!/usr/bin/env zsh
# One-time: create a Firebase CI token and store it as the GitHub secret FIREBASE_TOKEN
# (value is never printed). Run in your own Terminal; a browser opens, sign in with the owner Google account and click Allow.
set -e
cd "${0:A:h}/.."
OWNER="$(gh api user -q .login)"; REPO="${REPO:-autoviral}"
tmp="$(mktemp)"; trap 'rm -f "$tmp"' EXIT
firebase login:ci > "$tmp"
tok="$(grep -Eo '1//[A-Za-z0-9_./-]+' "$tmp" | head -n1)"
[ -n "$tok" ] || { echo "No token captured. Run again."; exit 1; }
gh secret set FIREBASE_TOKEN --repo "$OWNER/$REPO" --body "$tok" >/dev/null
echo "FIREBASE_TOKEN set (length ${#tok})."
