#!/usr/bin/env python3
"""Weekly restore drill. `mirror`: clone the off-GitHub mirror, check it is not > 26 h behind, build the site.
`media`: check the manifest age and re-download a sample, comparing sha256. Public logs: counts only."""
import os, random, subprocess, sys, tempfile, time

MAX_AGE = 26 * 3600


def out(args, **kw):
    return subprocess.run(args, check=True, capture_output=True, text=True, **kw).stdout.strip()


def mirror():
    from backup_mirror import auth_env
    d = os.path.join(tempfile.mkdtemp(), "restore")
    env = auth_env()
    if subprocess.run(["git", "clone", "--quiet", "--branch", "main", os.environ["MIRROR_URL"].strip(), d],
                      env=env, capture_output=True).returncode:
        sys.exit("drill: cannot clone the mirror")
    tip = out(["git", "-C", d, "rev-parse", "HEAD"])
    if subprocess.run(["git", "merge-base", "--is-ancestor", tip, "origin/main"], capture_output=True).returncode:
        sys.exit("drill: mirror main is not part of GitHub main")
    newer = out(["git", "log", "--format=%ct", tip + "..origin/main"]).split()
    if newer and time.time() - min(map(int, newer)) > MAX_AGE:
        sys.exit("drill: mirror is more than 26 h behind (%d commits)" % len(newer))
    clean = {k: v for k, v in os.environ.items() if not k.startswith("MIRROR_")}
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "site/requirements.txt"], cwd=d, env=clean, check=True)
    subprocess.run([sys.executable, "site/build.py"], cwd=d, env=clean, check=True, stdout=subprocess.DEVNULL)
    pages = sum(f.endswith(".html") for _, _, fs in os.walk(os.path.join(d, "site", "public")) for f in fs)
    if pages < 10:
        sys.exit("drill: restored site built only %d pages" % pages)
    print("drill mirror OK: %d commits behind, site built from the clone (%d pages)" % (len(newer), pages))


def media():
    from backup_media import Store, sha256
    store = Store()
    m = store.manifest
    age = time.time() - m.get("completed_at", 0)
    if age > MAX_AGE:
        sys.exit("drill: last complete media backup is older than 26 h (or none yet)")
    for name, state in m.get("sources", {}).items():
        if state != "ok":
            print("::warning::%s is not backed up (%s)" % (name, state))
    files = m["files"]
    db = [p for p in files if p.startswith("db/")]
    rest = [p for p in files if p not in db and files[p]["size"] < 200 * 1024 * 1024]
    sample = db + random.sample(rest, min(5, len(rest)))
    bad = sum(sha256(store.fetch(p)) != files[p]["sha256"] for p in sample)
    if bad:
        sys.exit("drill: %d of %d restored files fail the checksum" % (bad, len(sample)))
    print("drill media OK: age %.1f h, %d/%d files restored and verified" % (age / 3600, len(sample), len(files)))


if __name__ == "__main__":
    try:
        {"mirror": mirror, "media": media}[sys.argv[1]]()
    except SystemExit:
        raise
    except Exception as e:
        sys.exit("drill failed: " + type(e).__name__)
