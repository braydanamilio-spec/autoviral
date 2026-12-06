#!/usr/bin/env python3
"""tests/fast_map.json, tests/fast_run.py, the pre-push hook and ci-fast.yml stay consistent. Offline, no deps."""
import json, os, re, stat, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "tests"))
import fast_run as F

checks = F.load()
names = [c["name"] for c in checks]
assert len(names) == len(set(names)), "duplicate check names"
for c in checks:
    assert re.fullmatch(r"[a-z0-9-]+", c["name"]), c["name"]
    for p in c.get("paths", []): re.compile(p)
    for tok in re.findall(r"(?:tests|scripts|design|site/apps/tests)/[\w./-]+\.(?:py|sh|cjs)", c["cmd"]):
        assert os.path.isfile(os.path.join(R, tok)), "%s: %s does not exist" % (c["name"], tok)
    for d in c.get("deps", []):
        assert d.get("import") or d.get("bin"), "%s: a dep must say how to detect it" % c["name"]
for must in ("workflow-lint", "qc", "video-pipeline", "voiced-scripts", "json", "secrets"):
    assert must in names, "missing check " + must
# path selection: a workflow edit runs workflow-lint and not qc; a qc script runs qc; a doc runs only the always-on checks
sel = lambda f: {c["name"] for c in F.selected(checks, [f], False)}
assert "workflow-lint" in sel(".github/workflows/ci.yml") and "qc" not in sel(".github/workflows/ci.yml")
assert "qc" in sel("tests/check_qc.py") and "qc" in sel("render/qc_post.py")
assert sel("docs/README.md") == {c["name"] for c in checks if not c.get("paths")}
assert {c["name"] for c in F.selected(checks, [], True)} == set(names)
# a missing dependency is reported, never skipped
assert F.ensure({"deps": [{"pip": "nope-x", "import": "definitely_not_a_module_x"}]}, False)
# hook wiring
hook = os.path.join(R, ".githooks", "pre-push")
assert os.stat(hook).st_mode & stat.S_IXUSR, "pre-push hook must be executable"
assert "tests/prepush.sh" in open(hook).read()
assert "core.hooksPath" in open(os.path.join(R, "scripts", "install-hooks.sh")).read()
assert "SKIP" not in open(os.path.join(R, "tests", "prepush.sh")).read(), "prepush must fail, not skip"
# ci-fast: one run per sha, never replaced
w = open(os.path.join(R, ".github", "workflows", "ci-fast.yml")).read()
assert "ci-fast-${{ github.sha }}" in w and "cancel-in-progress: false" in w and "queue" not in w
assert "fast_run.py --plan" in w and "--only" in w
# ci.yml no longer carries the lint matrix, and its aggregate lists every job it has
ci = open(os.path.join(R, ".github", "workflows", "ci.yml")).read()
assert "\n  lint:" not in ci
jobs = re.findall(r"^  ([a-z0-9-]+):\s*$", ci.split("\njobs:\n", 1)[1], re.M)
needs = re.search(r"ci-ok:.*?needs: \[([^\]]*)\]", ci, re.S).group(1).replace(" ", "").split(",")
assert sorted(set(jobs) - {"ci-ok"}) == sorted(needs), (jobs, needs)
print("check_fast_map: ok (%d checks)" % len(checks))
