#!/usr/bin/env bash
# Pre-push gate (also run by .githooks/pre-push): the fast checks in tests/fast_map.json that match what you changed, in parallel, under 60 s.
# Missing tools (pyyaml, pillow, ...) are a FAIL with the install command, not a skip. Manual run: bash tests/prepush.sh   (all: bash tests/prepush.sh --all)
cd "$(dirname "$0")/.." || exit 1
rc=0
python3 tests/fast_run.py "$@" || rc=1
changed=$( { git diff --name-only origin/main...HEAD; git diff --name-only HEAD; git ls-files --others --exclude-standard; } 2>/dev/null | sort -u)
if echo "$changed" | grep -q '^site/content/'; then echo "== seo-gate"; python3 scripts/seo_gate.py || { echo "FAIL: seo-gate"; rc=1; }; fi
scripts=$(echo "$changed" | grep -E '^render/[^/_][^/]*\.json$' | grep -v 'voice\.json$' | sed 's#^render/##' | while read -r f; do [ -f "render/$f" ] && echo "$f"; done)
if [ -n "$scripts" ]; then
  if python3 -c 'import PIL' 2>/dev/null; then echo "== render collision"; (cd render && python3 render.py --check $scripts) || { echo "FAIL: render --check"; rc=1; }
  else echo "FAIL: render collision needs Pillow (pip install pillow)"; rc=1; fi
fi
[ $rc = 0 ] && echo "prepush: OK" || echo "prepush: FAILED"
exit $rc
