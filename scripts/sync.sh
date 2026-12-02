#!/usr/bin/env zsh
# Safe sync to GitHub: secret scan of all non-ignored files, commit, pull --rebase (bots commit data), push. Run in your own Terminal.
set -e
cd "${0:A:h}/.."
if git ls-files -co --exclude-standard -z | xargs -0 grep -InE 'sk_[a-f0-9]{20,}|AIza[0-9A-Za-z_-]{20}|AQ\.Ab8R|gh[op]_[A-Za-z0-9]{20}|GOCSPX|EAA[A-Za-z0-9]{40,}|[A-Za-z0-9._-]+@gmail\.com|-----BEGIN [A-Z ]*PRIVATE|refresh_token.{0,5}[A-Za-z0-9_-]{30,}' | grep -v -e 'scripts/make-public.sh' -e 'scripts/sync.sh' -e 'email@gmail.com'; then
  echo "STOP: possible secret found above. Fix it, then rerun."; exit 1; fi
git add -A
git commit -qm "${1:-AutoViral: sync}" || echo "(nothing new to commit)"
# bots only touch pipeline/data: on conflict the remote (bot) version of data wins, local code wins elsewhere
if ! git pull -q --rebase -X ours origin main; then echo 'REBASE FAILED:'; git status --short | head; git rebase --abort 2>/dev/null; exit 1; fi
git push origin main
echo "Pushed: $(git rev-parse --short HEAD)"
