#!/usr/bin/env python3
"""All tracked-ish *.json must parse (skips node_modules/out/.git)."""
import json, os, sys
bad = 0
for r, ds, fs in os.walk("."):
    ds[:] = [d for d in ds if d not in ("node_modules", ".git", "out", ".firebase", "__pycache__")]
    for f in fs:
        if f.endswith(".json"):
            p = os.path.join(r, f)
            try: json.load(open(p, encoding="utf-8"))
            except Exception as e: bad += 1; print("BAD JSON", p, str(e)[:100])
print("json check: bad=%d" % bad); sys.exit(1 if bad else 0)
