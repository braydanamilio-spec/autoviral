#!/usr/bin/env bash
# Cheap pre-push check (seconds, no site build): the failures that most often turn CI red. Usage: bash tests/prepush.sh
# Render collision check runs only for render/*.json changed against origin/main (needs Pillow; CI's Linux fonts may differ).
cd "$(dirname "$0")/.." || exit 1
fail=0
run() { echo "== $1"; shift; "$@" || { echo "FAIL: $*"; fail=1; }; }
changed=$( { git diff --name-only origin/main...HEAD; git diff --name-only HEAD; git ls-files --others --exclude-standard; } 2>/dev/null | sort -u)
if python3 -c 'import yaml' 2>/dev/null; then run workflow-lint python3 tests/check_workflows.py; else echo "SKIP workflow-lint (pip install pyyaml)"; fi
run json python3 tests/check_json.py
run js bash tests/check_js.sh
run shell bash tests/check_shell.sh
run secrets bash tests/scan_secrets.sh
if echo "$changed" | grep -q '^site/content/'; then run seo-gate python3 scripts/seo_gate.py; fi
scripts=$(echo "$changed" | grep -E '^render/[^/_][^/]*\.json$' | grep -v 'voice\.json$' | sed 's#^render/##' | while read -r f; do [ -f "render/$f" ] && echo "$f"; done)
if [ -n "$scripts" ]; then
  if python3 -c 'import PIL' 2>/dev/null; then echo "== render collision"; (cd render && python3 render.py --check $scripts) || { echo "FAIL: render --check"; fail=1; }; else echo "SKIP render collision (pip install pillow)"; fi
fi
[ $fail = 0 ] && echo "prepush: OK" || echo "prepush: FAILED"
exit $fail
