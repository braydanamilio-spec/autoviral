#!/usr/bin/env bash
# zsh -n for .sh files using zsh shebang, bash -n otherwise; shellcheck (bash/sh only) as warnings.
fail=0
for f in $(git ls-files '*.sh'); do
  if head -1 "$f" | grep -q zsh; then zsh -n "$f" || { echo "SYNTAX $f"; fail=1; }
  else bash -n "$f" || { echo "SYNTAX $f"; fail=1; }; command -v shellcheck >/dev/null && shellcheck -S warning -s bash "$f" | head -20; fi
done
exit $fail
