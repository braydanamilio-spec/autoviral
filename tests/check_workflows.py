#!/usr/bin/env python3
"""Workflow YAML validity + security lint. Errors fail; warnings print only."""
import glob, re, sys, yaml
err, warn = [], []
for p in sorted(glob.glob(".github/workflows/*.y*ml")):
    try: d = yaml.safe_load(open(p, encoding="utf-8"))
    except Exception as e: err.append("%s: invalid YAML: %s" % (p, str(e)[:120])); continue
    txt = open(p, encoding="utf-8").read()
    if not isinstance(d, dict) or "jobs" not in d: err.append(p + ": no jobs"); continue
    if "permissions" not in d and not all("permissions" in j for j in d["jobs"].values()):
        warn.append(p + ": no explicit permissions (defaults may be write)")
    for m in re.finditer(r"uses:\s*([\w./-]+)@(\S+)", txt):
        if m.group(2) in ("main", "master"): err.append("%s: unpinned action %s@%s" % (p, m.group(1), m.group(2)))
    # script injection: untrusted ${{ }} directly inside run: blocks
    for j, job in d["jobs"].items():
        for s in job.get("steps", []):
            r = s.get("run", "")
            for m in re.finditer(r"\$\{\{\s*((?:github\.event\.(?:issue|pull_request|comment|head_commit|commits|review)|github\.head_ref|inputs\.|github\.event\.inputs\.)[^}]*)\}\}", r):
                warn.append("%s job %s: '${{ %s }}' in run: (use env: to avoid injection)" % (p, j, m.group(1).strip()))
    if re.search(r"pull_request_target", txt) and "checkout" in txt: warn.append(p + ": pull_request_target + checkout (pwn-request risk)")
for w in warn: print("WARN", w)
for e in err: print("ERR ", e)
print("workflows: errors=%d warnings=%d" % (len(err), len(warn))); sys.exit(1 if err else 0)
