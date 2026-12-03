#!/usr/bin/env bash
# Push the bot's local commit(s) on top of a moving main. Aborts a conflicted rebase before retrying, and fails loudly
# (a loop ending in `sleep` exits 0, so lost commits used to look green).
for i in 1 2 3 4 5 6; do
  if git pull --rebase --autostash -q; then git push -q && exit 0; else git rebase --abort 2>/dev/null || true; fi
  sleep $((i * 5 + RANDOM % 10))
done
echo "::error::could not push after 6 attempts (conflict or push rejected)"; exit 1
