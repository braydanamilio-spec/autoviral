#!/usr/bin/env python3
"""Validate site/apps/data/*.json. Exit 1 on errors; warns when data is older than --max-age days (default 14).
Run by the weekly refresh Action / before every deploy:  python3 site/apps/check_data.py"""
import json, os, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
max_age = int(sys.argv[sys.argv.index("--max-age") + 1]) if "--max-age" in sys.argv else 14
err, warn = [], []
today = datetime.date.today()
m = json.load(open(os.path.join(HERE, "data", "models.json"), encoding="utf-8"))
for k, p in m["providers"].items():
    for f in ("price_src", "limits_src", "verified"):
        if not p.get(f): err.append("provider %s missing %s" % (k, f))
    if not p.get("price_src", "").startswith("https://"): err.append("provider %s price_src not https" % k)
    try:
        age = (today - datetime.date.fromisoformat(p["verified"])).days
        if age > max_age: warn.append("provider %s verified %d days ago (limit %d): re-check %s" % (k, age, max_age, p["price_src"]))
    except Exception:
        err.append("provider %s bad verified date" % k)
ids = set()
for x in m["models"]:
    i = x.get("id")
    if i in ids: err.append("duplicate id " + str(i))
    ids.add(i)
    try:
        if (today - datetime.date.fromisoformat(x["verified"])).days > max_age: warn.append("%s verified %s (older than %d days)" % (i, x["verified"], max_age))
    except Exception:
        err.append("%s missing/bad verified" % i)
    if x.get("p") not in m["providers"]: err.append("%s unknown provider" % i)
    for f in ("n", "in", "out", "ctx", "max"):
        if x.get(f) is None: err.append("%s missing %s" % (i, f))
    if x.get("in") is not None and x.get("out") is not None and not (0 < x["in"] <= x["out"] * 1.0 + 1e-9) and x["in"] > x["out"]:
        warn.append("%s input price above output price (check)" % i)
    for tier in ("long", "sched"):
        t = x.get(tier)
        if t and not ("over" in t or "from" in t): err.append("%s %s tier needs 'over' or 'from'" % (i, tier))
    s = x.get("sched")
    if s:
        try:
            d = datetime.date.fromisoformat(s["from"])
            if d <= today: warn.append("%s scheduled price from %s is now in effect (verify the base price is still current)" % (i, s["from"]))
        except Exception:
            err.append("%s bad sched date" % i)
c = json.load(open(os.path.join(HERE, "data", "crawlers.json"), encoding="utf-8"))
for x in c["crawlers"]:
    if not x.get("src", "").startswith("https://"): err.append("crawler %s missing https src" % x.get("ua"))
    if x.get("purpose") not in ("training", "search", "user", "dataset"): err.append("crawler %s bad purpose" % x.get("ua"))
try:
    age = (today - datetime.date.fromisoformat(c["updated"])).days
    if age > 90: warn.append("crawlers.json is %d days old" % age)
except Exception:
    err.append("crawlers.json bad updated date")
mc = json.load(open(os.path.join(HERE, "data", "mcp-clients.json"), encoding="utf-8"))
for x in mc["clients"]:
    if not x.get("src", "").startswith("https://"): err.append("mcp client %s missing https src" % x.get("id"))
    try:
        if (today - datetime.date.fromisoformat(x["verified"])).days > 90: warn.append("mcp client %s verified %s: re-check %s" % (x["id"], x["verified"], x["src"]))
    except Exception:
        err.append("mcp client %s bad verified" % x.get("id"))
for w in warn: print("WARN", w)
for e in err: print("ERROR", e)
print("models=%d crawlers=%d errors=%d warnings=%d" % (len(m["models"]), len(c["crawlers"]), len(err), len(warn)))
sys.exit(1 if err else 0)
