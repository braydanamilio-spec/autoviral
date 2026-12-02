#!/usr/bin/env zsh
# Make the repo public SAFELY: fresh single-commit history (drops old cache files), hardened Actions, then flip visibility.
# Run:  zsh "/Users/mrquyenbk/Documents/Brazil TECH AI /autoviral/scripts/make-public.sh"
set -e
cd "${0:A:h}/.."
OWNER="$(gh api user -q .login)"; REPO="${REPO:-autoviral}"; SLUG="$OWNER/$REPO"

echo "== 1. Final secret scan of files that will be published =="
if git ls-files -co --exclude-standard -z | xargs -0 grep -InE 'sk_[a-f0-9]{20,}|AIza[0-9A-Za-z_-]{20}|AQ\.Ab8R|gh[op]_[A-Za-z0-9]{20}|GOCSPX|EAA[A-Za-z0-9]{40,}|[A-Za-z0-9._-]+@gmail\.com|-----BEGIN [A-Z ]*PRIVATE|refresh_token.{0,5}[A-Za-z0-9_-]{30,}' | grep -v 'scripts/make-public.sh'; then
  echo "STOP: possible secret found above. Fix it, then rerun."; exit 1; fi
git ls-files -co --exclude-standard | grep -E '(^|/)\.env$|service-account|\.pem$|\.key$' && { echo "STOP: sensitive file tracked"; exit 1; } || true
echo "clean."

echo "== 2. Rewrite history to ONE commit (old commits contained local cache files) =="
git checkout -q --orphan clean-main
git add -A
git commit -qm "AutoViral: video pipeline, renderer, dashboard"
git branch -M main
git push -f origin main

echo "== 3. Harden Actions =="
gh api -X PUT "repos/$SLUG/actions/permissions/workflow" -f default_workflow_permissions=write -F can_approve_pull_request_reviews=false >/dev/null
gh api -X PUT "repos/$SLUG/actions/permissions/fork-pr-contributor-approval" -f approval_policy=all_external_contributors >/dev/null 2>&1 || echo "(set 'Require approval for all outside collaborators' manually: Settings > Actions > General)"
gh api -X PATCH "repos/$SLUG" -F security_and_analysis[secret_scanning][status]=enabled -F security_and_analysis[secret_scanning_push_protection][status]=enabled >/dev/null 2>&1 || true

echo "== 4. Flip to public =="
gh repo edit "$SLUG" --visibility public --accept-visibility-change-consequences
echo "Public: https://github.com/$SLUG   (secrets stay encrypted in Settings > Secrets; .env is never committed)"
