#!/usr/bin/env python3
"""Ping IndexNow (Bing, Yandex, Seznam, Naver...) with the URLs that changed in this deploy. stdlib only.
Usage: indexnow.py --snapshot live.json (before deploy) | --diff live.json [built page-hashes.json [due-now.txt]] (after) | [file]. Never fails the pipeline."""
import json, os, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))
base = cfg["base_url"].rstrip("/")
host = base.split("//", 1)[1]
key = cfg.get("indexnow_key", "")

def lines(p):
    return [u.strip() for u in open(p, encoding="utf-8") if u.strip()] if os.path.exists(p) else []


def load(p):
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


args = sys.argv[1:]
if args[:1] == ["--snapshot"]:   # run BEFORE deploy: keep the hashes of what is live now
    try:
        with urllib.request.urlopen(urllib.request.Request(base + "/page-hashes.json", headers={"Cache-Control": "no-cache", "User-Agent": "site-deploy"}), timeout=30) as r:
            open(args[1], "wb").write(r.read())
        print("indexnow: snapshot saved")
    except Exception as e:
        print("indexnow: no live snapshot (%s)" % e)
    sys.exit(0)
if args[:1] == ["--diff"]:   # run AFTER deploy: new, changed and removed URLs only
    old, new = load(args[1]), load(args[2] if len(args) > 2 else os.path.join(HERE, "public", "page-hashes.json"))
    if old and new:
        urls = sorted(u for u in set(old) | set(new) if old.get(u) != new.get(u))
    else:
        urls = lines(args[3] if len(args) > 3 else os.path.join(HERE, "due-now.txt"))   # first run: only what just became due
    print("indexnow: %d changed URLs" % len(urls))
else:
    urls = lines(args[0] if args else os.path.join(HERE, "due-now.txt"))
urls = [u for u in urls if u.startswith(base)]
if not key or not urls:
    print("indexnow: nothing to send"); sys.exit(0)
body = json.dumps({"host": host, "key": key, "keyLocation": "%s/%s.txt" % (base, key), "urlList": urls[:10000]}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", body, {"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print("indexnow: %d URLs sent, HTTP %s" % (len(urls), r.status))
except Exception as e:   # 202/200 are fine; anything else is only logged
    print("indexnow: not sent (%s)" % e)
