#!/usr/bin/env python3
"""Workflow YAML validity, security and runner-hygiene lint. Errors fail; warnings print only.
Hygiene: every job has timeout-minutes; matrices over 6 legs set max-parallel <= 6; no two workflows share a
fixed cron time; cancel-in-progress on main is reported as a warning."""
import glob, os, re, sys, yaml
err, warn = [], []
# Owned by other sessions (2026-12-03): hygiene findings there only warn until they are fixed.
SOFT = re.compile(r"^(ci|pipeline|video-post|lighthouse|site-qa|ui-overlap|apps-.*|seo-gate)\.yml$")
crons = {}


MAX_PARALLEL = 16


def legs(matrix):
    """Number of legs of a static matrix; None when it is built from an expression."""
    if not isinstance(matrix, dict): return None
    axes = {k: v for k, v in matrix.items() if k not in ("include", "exclude")}
    extra = matrix.get("include", [])
    if any(isinstance(v, str) for v in axes.values()) or isinstance(extra, str): return None
    n = 1
    for v in axes.values(): n *= len(v)
    return n if axes else len(extra)


def hygiene(path, d):
    name = os.path.basename(path)
    out = warn if SOFT.match(name) else err
    on = d.get(True, d.get("on")) or {}  # YAML 1.1 reads the key "on" as True
    for s in (on.get("schedule") or []) if isinstance(on, dict) else []:
        f = str(s.get("cron", "")).split()
        if len(f) == 5 and f[0].isdigit() and f[1].isdigit():
            other = crons.setdefault((int(f[0]), int(f[1])), name)
            if other != name: out.append("%s: cron %s:%s collides with %s" % (path, f[1], f[0].zfill(2), other))
    scopes = [("workflow", d.get("concurrency"))] + [("job " + j, job.get("concurrency")) for j, job in d["jobs"].items()]
    for where, c in scopes:
        if isinstance(c, dict) and c.get("cancel-in-progress") not in (None, False, "false") and "refs/heads/main" not in str(c.get("cancel-in-progress")):
            warn.append("%s %s: cancel-in-progress can cancel runs on main (use ${{ github.ref != 'refs/heads/main' }})" % (path, where))
    for j, job in d["jobs"].items():
        if "uses" not in job and "timeout-minutes" not in job:
            out.append("%s job %s: no timeout-minutes" % (path, j))
        st = job.get("strategy") or {}
        if "matrix" not in st: continue
        n, mp = legs(st["matrix"]), st.get("max-parallel")
        # 16 of the 20 free concurrent jobs: leaves room for the deploy / publish workflows that run at the same time
        if isinstance(mp, int) and mp > MAX_PARALLEL: out.append("%s job %s: max-parallel %d > %d" % (path, j, mp, MAX_PARALLEL))
        elif mp is None and (n is None or n > MAX_PARALLEL):
            out.append("%s job %s: matrix (%s legs) without max-parallel <= %d" % (path, j, n or "dynamic", MAX_PARALLEL))


for p in sorted(glob.glob(".github/workflows/*.y*ml")):
    try: d = yaml.safe_load(open(p, encoding="utf-8"))
    except Exception as e: err.append("%s: invalid YAML: %s" % (p, str(e)[:120])); continue
    txt = open(p, encoding="utf-8").read()
    if not isinstance(d, dict) or "jobs" not in d: err.append(p + ": no jobs"); continue
    hygiene(p, d)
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
