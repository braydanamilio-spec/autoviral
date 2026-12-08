#!/usr/bin/env python3
"""Run the fast checks listed in tests/fast_map.json.
  python3 tests/fast_run.py                 local pre-push: entries whose paths match the files changed vs origin/main (+ worktree)
  python3 tests/fast_run.py --all           every entry
  python3 tests/fast_run.py --only NAME     one entry (CI matrix leg)
  python3 tests/fast_run.py --plan          print the CI matrix as JSON
  --ci                                      install missing deps (pip / apt) instead of failing
A missing dependency is a FAIL (with the install command), never a skip. Entries run in parallel."""
import argparse, concurrent.futures as cf, importlib.util, json, os, re, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = os.path.join(ROOT, "tests", "fast_map.json")


def load():
    return json.load(open(MAP, encoding="utf-8"))["checks"]


def changed_files(base):
    def git(*a):
        r = subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)
        return r.stdout.split("\n") if r.returncode == 0 else []
    files = set(git("diff", "--name-only", base + "...HEAD")) | set(git("diff", "--name-only", "HEAD")) | set(git("ls-files", "--others", "--exclude-standard"))
    return sorted(f for f in files if f)


def selected(checks, files, everything):
    return [c for c in checks if everything or not c.get("paths") or any(re.search(p, f) for p in c["paths"] for f in files)]


def have(dep):
    if "import" in dep: return importlib.util.find_spec(dep["import"]) is not None
    if "bin" in dep: return shutil.which(dep["bin"]) is not None
    return True


def ensure(check, install):
    miss = [d for d in check.get("deps", []) if not have(d)]
    msgs = []
    for d in miss:
        if install and d.get("pip"):
            subprocess.run([sys.executable, "-m", "pip", "install", "-q", d["pip"]], check=False)
        elif install and d.get("apt"):
            subprocess.run("sudo apt-get update -qq && sudo apt-get install -y -qq " + d["apt"], shell=True, check=False)
        if not have(d):
            msgs.append("missing %s: %s" % (d.get("import") or d.get("bin"), ("pip install " + d["pip"]) if d.get("pip") else ("apt/brew install " + d.get("apt", d.get("bin", "?")))))
    return msgs


def run(check, install):
    t = time.time()
    msgs = ensure(check, install)
    if msgs:
        return check["name"], 1, "\n".join("FAIL " + m for m in msgs), time.time() - t
    r = subprocess.run(check["cmd"], shell=True, cwd=ROOT, capture_output=True, text=True)
    return check["name"], r.returncode, (r.stdout + r.stderr).strip(), time.time() - t


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--all", action="store_true"); p.add_argument("--only", default=""); p.add_argument("--plan", action="store_true")
    p.add_argument("--ci", action="store_true"); p.add_argument("--base", default="origin/main")
    o = p.parse_args()
    checks = load()
    if o.plan:
        print(json.dumps({"include": [{"name": c["name"], "apt": " ".join(d["apt"] for d in c.get("deps", []) if d.get("apt"))} for c in checks]})); return 0   # apt: installed by ci-fast.yml from the .deb cache before the check
    if o.only:
        todo = [c for c in checks if c["name"] == o.only]
        if not todo: print("FAIL: no check named", o.only); return 1
    else:
        todo = selected(checks, changed_files(o.base), o.all)
    if not todo: print("fast checks: nothing matches the changed files"); return 0
    t0, bad = time.time(), 0
    with cf.ThreadPoolExecutor(max_workers=min(8, len(todo))) as ex:
        for name, rc, out, dur in ex.map(lambda c: run(c, o.ci), todo):
            print("%s %-15s %5.1fs" % ("ok  " if rc == 0 else "FAIL", name, dur))
            if rc != 0:
                bad += 1; print("\n".join("    " + l for l in out.splitlines()[-25:]))
    total = time.time() - t0
    print("fast checks: %d run, %d failed, %.0fs%s" % (len(todo), bad, total, "  (over the 60 s budget)" if total > 60 and not o.ci else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
