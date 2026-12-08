#!/usr/bin/env bash
# Scripts of one render CI leg (ci.yml job render), run from render/: render_shard.sh <short|long> <i> <n>
# short = render/*.json without voice.json and _*.json, long = render/long/*.json; leg i takes every script whose position % n == i
# (sorted by name, C locale). tests/check_render_shards.py proves the legs cover every script exactly once.
set -euo pipefail
kind=$1 i=$2 n=$3
case "$kind" in
  short) ls *.json | LC_ALL=C sort | grep -v -e '^voice\.json$' -e '^_' ;;
  long)  ls long/*.json | LC_ALL=C sort ;;
  *)     exit 0 ;;
esac | awk -v i="$i" -v n="$n" '(NR - 1) % n == i'
