#!/usr/bin/env zsh
# One-time: share Lexkite's Drive pool with AutoViral (no new Google project/app, no consent screen).
# Copies the Lexkite Drive CLI key (~/.config/lexkite/drive-cli-key) into the GitHub secret LEXKITE_DRIVE_CLI_KEY of this repo. Value is never printed.
# Prerequisite: the Lexkite Drive is connected (lexkite.com/admin.html#drive) - it already is for Lexkite's own CI.
set -e
OWNER="$(gh api user -q .login)"; REPO="${REPO:-autoviral}"
KEYFILE="${LEXKITE_DRIVE_KEYFILE:-$HOME/.config/lexkite/drive-cli-key}"
[ -s "$KEYFILE" ] || { echo "Missing $KEYFILE (Lexkite Drive CLI key)."; exit 1; }
gh secret set LEXKITE_DRIVE_CLI_KEY --repo "$OWNER/$REPO" < "$KEYFILE" >/dev/null
echo "LEXKITE_DRIVE_CLI_KEY set on $OWNER/$REPO (length $(tr -d '\n' < "$KEYFILE" | wc -c | tr -d ' '))."
