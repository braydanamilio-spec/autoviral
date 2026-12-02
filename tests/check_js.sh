#!/usr/bin/env bash
# node --check on shipped JS (worker, SW, site static, dashboard, tools); skips ES-module/odd files that fail only as scripts
fail=0
for f in $(git ls-files 'cloudflare/*.js' 'site/static/*.js' 'dashboard/*.js' 'dashboard/js/*.js' 'site/apps/**/*.js' 'site/tools/**/*.js' 'site/account/*.js'); do
  [ -f "$f" ] || continue
  node --check "$f" 2>"${TMPDIR:-/tmp}/js.err" || { echo "JS SYNTAX $f"; head -3 "${TMPDIR:-/tmp}/js.err"; fail=1; }
done
exit $fail
