#!/usr/bin/env bash
# syntax (ast.parse, writes nothing) + pyflakes (undefined names; unused-import noise filtered)
python3 - <<'P' || exit 1
import ast, subprocess, sys
bad = 0
for f in subprocess.run(["git", "ls-files", "*.py"], capture_output=True, text=True).stdout.split():
    try: ast.parse(open(f, encoding="utf-8").read(), f)
    except SyntaxError as e: bad += 1; print("SYNTAX", f, e)
print("python syntax: bad=%d" % bad); sys.exit(1 if bad else 0)
P
python3 tests/check_covers.py || exit 1   # cover art never drops table columns
out="${TMPDIR:-/tmp}/pyflakes.txt"
git ls-files '*.py' | xargs python3 -m pyflakes 2>&1 | grep -v -e 'imported but unused' -e 'assigned to but never used' -e 'unable to detect undefined names' -e 'f-string is missing placeholders' > "$out"
cat "$out"; test ! -s "$out"
