#!/usr/bin/env bash
# Run a command; on failure publish the last lines as a GitHub error annotation (readable via the public API, logs are not) and exit nonzero.
# Usage: tests/ci_run.sh <title> <command...>
title="$1"; shift
out=$(mktemp); "$@" >"$out" 2>&1; rc=$?
cat "$out"
if [ $rc -ne 0 ]; then
  msg=$(grep -v '^\s*$' "$out" | tail -n 12 | cut -c1-300 | sed ':a;N;$!ba;s/%/%25/g;s/\r//g;s/\n/%0A/g')
  echo "::error title=${title} failed (rc=${rc})::${msg}"
fi
exit $rc
