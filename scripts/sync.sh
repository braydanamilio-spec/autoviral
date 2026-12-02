#!/usr/bin/env zsh
# Safe sync to GitHub: secret scan of all non-ignored files, commit, pull --rebase (bots commit data), push. Run in your own Terminal.
set -e
cd "${0:A:h}/.."
if git ls-files -co --exclude-standard -z | xargs -0 grep -InE 'sk_[a-f0-9]{20,}|AIza[0-9A-Za-z_-]{20}|AQ\.Ab8R|gh[opsu]_[A-Za-z0-9]{20}|github_pat_[A-Za-z0-9_]{20}|GOCSPX|EAA[A-Za-z0-9]{40,}|[A-Za-z0-9._-]+@gmail\.com|-----BEGIN [A-Z ]*PRIVATE|refresh_token.{0,5}[A-Za-z0-9_-]{30,}|ya29\.[0-9A-Za-z_-]{20,}|1//0[0-9A-Za-z_-]{30,}|[0-9]{8,10}:AA[A-Za-z0-9_-]{33}|AKIA[0-9A-Z]{16}|xox[bpa]-[0-9A-Za-z-]{10,}|(API_KEY|SECRET|TOKEN)[A-Z_]*=[A-Za-z0-9_./+-]{24,}' | grep -v -e 'scripts/make-public.sh' -e 'scripts/sync.sh' -e 'email@gmail.com' -e 'authDomain:' -e 'tests/scan_secrets.sh'; then
  echo "STOP: possible secret found above. Fix it, then rerun."; exit 1; fi
git add -A
git diff --cached --quiet || git commit -qm "${1:-AutoViral: sync}" || { echo "COMMIT FAILED"; exit 1; }
# Bots only touch pipeline/data. Rebase WITHOUT '-X ours' (in a rebase 'ours' = the remote, which would silently drop local code).
# On conflict: only pipeline/data may auto-resolve (remote bot version wins); any other conflicted file stops the sync.
if ! git pull -q --rebase origin main; then
  for i in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20; do
    bad=$(git diff --name-only --diff-filter=U | grep -v '^pipeline/data/' || true)
    if [ -n "$bad" ]; then echo "REBASE CONFLICT in code files (resolve by hand, nothing lost):"; echo "$bad"; git rebase --abort 2>/dev/null; exit 1; fi
    git checkout --ours -- pipeline/data 2>/dev/null; git add -A pipeline/data
    GIT_EDITOR=true git rebase --continue >/dev/null 2>&1 && break
  done
  if [ -d .git/rebase-merge ] || [ -d .git/rebase-apply ]; then echo 'REBASE FAILED'; git rebase --abort 2>/dev/null; exit 1; fi
fi
git push origin main
echo "Pushed: $(git rev-parse --short HEAD)"
