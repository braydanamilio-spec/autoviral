#!/usr/bin/env python3
"""Push every branch and tag to the off-GitHub mirror. Never deletes or silently overwrites there.
Env: MIRROR_URL (https://host/ns/repo.git), MIRROR_TOKEN. Logs carry no URL or token."""
import base64, os, subprocess, sys, time


def auth_env():
    basic = base64.b64encode(("oauth2:" + os.environ["MIRROR_TOKEN"]).encode()).decode()
    print("::add-mask::" + basic)
    return dict(os.environ, GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="http.extraHeader",
                GIT_CONFIG_VALUE_0="Authorization: Basic " + basic, GIT_TERMINAL_PROMPT="0")


def git(args, env=None):
    return subprocess.run(["git"] + args, env=env, capture_output=True, text=True)


def main():
    url, env = os.environ["MIRROR_URL"].strip(), auth_env()
    if not url.startswith("https://"):
        sys.exit("BACKUP_MIRROR_URL must start with https://")
    specs = ["refs/remotes/origin/*:refs/heads/*", "refs/tags/*:refs/tags/*"]
    git(["symbolic-ref", "--delete", "refs/remotes/origin/HEAD"])
    if git(["push", "--quiet", url] + specs, env).returncode == 0:
        print("mirror: branches and tags pushed")
        return
    # Rejected (history rewritten on the source, or a bad token): keep the old history, save the new one aside.
    side = "refs/heads/rewritten/%d/*" % int(time.time())
    if git(["push", "--quiet", url, "refs/remotes/origin/*:" + side], env).returncode == 0:
        sys.exit("mirror: normal push rejected (rewritten history?); new state saved under rewritten/ on the mirror. See docs/BACKUP.md")
    sys.exit("mirror: push failed (check BACKUP_MIRROR_URL, token scope write_repository, token expiry)")


if __name__ == "__main__":
    main()
