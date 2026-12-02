#!/usr/bin/env python3
"""Ping IndexNow (Bing, Yandex, Seznam, Naver...) with the URLs that just became due. stdlib only.
Usage: python3 site/indexnow.py [file]   (default site/due-now.txt). Never fails the pipeline."""
import json, os, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))
base = cfg["base_url"].rstrip("/")
host = base.split("//", 1)[1]
key = cfg.get("indexnow_key", "")
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "due-now.txt")
urls = [u.strip() for u in open(path, encoding="utf-8")] if os.path.exists(path) else []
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
