#!/usr/bin/env python3
"""Validate every site/apps/data/*.json. Exit 1 on errors; warns when price data is older than --max-age days (default 14),
and prints a hard "STALE>90d" warning for any dated fact in any file past 90 days (the age at which pages say "may be outdated").
Run by the weekly refresh Action / before every deploy:  python3 site/apps/check_data.py
Tests only: --data-dir DIR, --today YYYY-MM-DD."""
import json, os, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
def opt(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default
max_age = int(opt("--max-age", 14))
DATA = opt("--data-dir", os.path.join(HERE, "data"))
HARD_DAYS = 90
err, warn = [], []
today = datetime.date.fromisoformat(opt("--today", datetime.date.today().isoformat()))
load = lambda n: json.load(open(os.path.join(DATA, n), encoding="utf-8"))
m = load("models.json")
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
c = load("crawlers.json")
for x in c["crawlers"]:
    if not x.get("src", "").startswith("https://"): err.append("crawler %s missing https src" % x.get("ua"))
    if x.get("purpose") not in ("training", "search", "user", "dataset"): err.append("crawler %s bad purpose" % x.get("ua"))
try:
    datetime.date.fromisoformat(c["updated"])
except Exception:
    err.append("crawlers.json bad updated date")
mc = load("mcp-clients.json")
for x in mc["clients"]:
    if not x.get("src", "").startswith("https://"): err.append("mcp client %s missing https src" % x.get("id"))
    try:
        datetime.date.fromisoformat(x["verified"])
    except Exception:
        err.append("mcp client %s bad verified" % x.get("id"))
# the other data files: https sources, then dates and age for every file
def https(v, what):
    if not str(v or "").startswith("https://"): err.append(what + " missing https src")
mu = load("muse.json")
for x in mu["models"]:
    https(x.get("src"), "muse model %s" % x.get("id"))
    if x.get("api"): https(x.get("psrc"), "muse model %s price" % x.get("id"))
for x in mu["family"]: https(x.get("src"), "muse family %s" % x.get("k"))
tp = load("tts-prices.json")
for k in ("gemini", "elevenlabs"):
    https(tp[k].get("src"), "tts-prices " + k)
    if not tp[k].get("models"): err.append("tts-prices %s has no models" % k)
for x in load("platform-limits.json")["limits"]:
    if x.get("src") is None: warn.append("platform limit %s has no recorded source" % x.get("id"))
    else: https(x["src"], "platform limit %s" % x.get("id"))
    a, b = x.get("target_bytes"), x.get("max_bytes")
    if not (isinstance(a, int) and isinstance(b, int) and 0 < a <= b): err.append("platform limit %s needs 0 < target_bytes <= max_bytes" % x.get("id"))

def dates(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("updated", "verified"): yield path + k, v
            else: yield from dates(v, path + k + ".")
    elif isinstance(o, list):
        for n, v in enumerate(o):
            yield from dates(v, path + str((v.get("id") or v.get("ua") or n) if isinstance(v, dict) else n) + ".")
files = sorted(f for f in os.listdir(DATA) if f.endswith(".json"))
for f in files:
    found = list(dates(load(f)))
    if not found: err.append("%s has no updated/verified date" % f)
    old = []
    for path, v in found:
        if v is None:
            warn.append("UNVERIFIED %s %s: no date recorded" % (f, path)); continue
        try:
            age = (today - datetime.date.fromisoformat(v)).days
        except Exception:
            err.append("%s %s bad date %r" % (f, path, v)); continue
        if age > HARD_DAYS: old.append((age, path, v))
    for age, path, v in old:
        warn.append("STALE>%dd %s %s dated %s (%d days): pages now say it may be outdated" % (HARD_DAYS, f, path, v, age))

for w in warn: print("WARN", w)
for e in err: print("ERROR", e)
print("files=%d models=%d crawlers=%d errors=%d warnings=%d" % (len(files), len(m["models"]), len(c["crawlers"]), len(err), len(warn)))
sys.exit(1 if err else 0)
