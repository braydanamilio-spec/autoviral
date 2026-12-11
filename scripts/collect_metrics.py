#!/usr/bin/env python3
"""Collect aggregated, non-sensitive metrics -> pipeline/data/metrics/*.json (stdlib only).

Usage: python3 scripts/collect_metrics.py {web|facebook|youtube|system|content|quota|all|daily} [--out DIR] [--fixtures]
  web      hourly  Cloudflare Web Analytics (GraphQL)   -> web.json
  daily    facebook + youtube + system + content + quota
Secrets come from env (GitHub secrets) or a local .env; they are NEVER written to output.
Every file: {schema, kind, generated_at, status: ok|not_connected|error, reason?, ...data}. On error the previous
data is kept and only status/reason/generated_at change, so the admin never shows a blank page because of one failed run.
Output has no IPs, no user ids, no post text beyond a 70-char public title (see docs/METRICS.md).
"""
import argparse, datetime as dt, json, os, re, socket, ssl, sys, time
import urllib.error, urllib.parse, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "pipeline", "data", "metrics")
REPO = os.environ.get("GITHUB_REPOSITORY") or "braydanamilio-spec/autoviral"
SITE = os.environ.get("SITE_BASE_URL", "https://aistepguide.com").rstrip("/")
HOST = urllib.parse.urlparse(SITE).hostname
LANGS = ["en", "vi", "pt-BR", "de", "fr", "es", "id", "hi", "ja"]
FB_V = os.environ.get("FB_GRAPH_VERSION", "v21.0")
UA = "autoviral-metrics/1 (+https://aistepguide.com)"


def now(): return dt.datetime.now(dt.timezone.utc)
def iso(t=None): return (t or now()).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_env():
    e = {}
    p = os.path.join(ROOT, ".env")
    if os.path.exists(p):
        for ln in open(p, encoding="utf-8"):
            ln = ln.strip()
            if ln and not ln.startswith("#") and "=" in ln:
                k, v = ln.split("=", 1); e[k.strip()] = v.strip().strip('"').strip("'")
    return e
FILE_ENV = load_env()
def env(k, d=""): return os.environ.get(k) or FILE_ENV.get(k) or d


def http(url, method="GET", body=None, headers=None, timeout=25):
    h = {"User-Agent": UA, "Accept": "application/json"}; h.update(headers or {})
    data = json.dumps(body).encode() if body is not None else None
    if data: h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read(); hd = dict(r.headers)
            return r.status, (json.loads(raw) if raw[:1] in b"{[" else raw.decode("utf-8", "replace")), hd
    except urllib.error.HTTPError as e:
        raw = e.read()
        try: j = json.loads(raw)
        except Exception: j = raw[:200].decode("utf-8", "replace")
        return e.code, j, dict(e.headers)
    except Exception as e:
        return 0, str(e)[:160], {}


def write(name, data, out, keep=False):
    """keep=True: skip the write when only generated_at would change (daily files)."""
    os.makedirs(out, exist_ok=True)
    p = os.path.join(out, name)
    old = None
    if os.path.exists(p):
        try: old = json.load(open(p))
        except Exception: pass
    if data.get("status") != "ok" and old and old.get("status") == "ok":
        # keep last good data, flag staleness
        merged = dict(old); merged.update({"status": data["status"], "reason": data.get("reason", ""), "generated_at": data["generated_at"], "last_ok_at": old.get("last_ok_at") or old.get("generated_at")})
        data = merged
    elif data.get("status") == "ok":
        data["last_ok_at"] = data["generated_at"]
    if keep and old:
        a = {k: v for k, v in old.items() if k not in ("generated_at", "last_ok_at")}
        b = {k: v for k, v in data.items() if k not in ("generated_at", "last_ok_at")}
        if a == b: print(f"{name}: unchanged"); return
    json.dump(data, open(p, "w"), indent=1, sort_keys=True, ensure_ascii=False); open(p, "a").write("\n")
    print(f"{name}: {data['status']} {data.get('reason','')}")


def base(kind, status="ok", reason=""):
    d = {"schema": 1, "kind": kind, "generated_at": iso(), "status": status}
    if reason: d["reason"] = reason
    return d


# ---------------------------------------------------------------- web (Cloudflare Web Analytics)
CF_GQL = "https://api.cloudflare.com/client/v4/graphql"

def cf_headers(): return {"Authorization": "Bearer " + env("CF_ANALYTICS_TOKEN")}

def gql(query, variables):
    st, j, _ = http(CF_GQL, "POST", {"query": query, "variables": variables}, cf_headers(), 40)
    if st != 200 or not isinstance(j, dict): return None, f"http {st}"
    if j.get("errors"): return None, "; ".join(str(e.get("message"))[:120] for e in j["errors"][:2])
    return j["data"]["viewer"]["accounts"][0], None

def cf_site_tag():
    if env("CF_WA_SITE_TAG"): return env("CF_WA_SITE_TAG")
    tag_default = "18fe93ee3f6d4320998a4bafe2cab9b9"  # public id of the aistepguide.com site (CF dashboard URL); used when discovery is not permitted
    st, j, _ = http(f"https://api.cloudflare.com/client/v4/accounts/{env('CF_ACCOUNT_ID')}/rum/site_info/list?per_page=50", headers=cf_headers())
    if st == 200 and isinstance(j, dict):
        for s in j.get("result") or []:
            if HOST in (s.get("host") or "") or HOST in json.dumps(s.get("ruleset", {})):
                return s.get("site_tag")
    return tag_default

GROUPS = """query($acc:String!,$tag:String!,$from:Time!,$to:Time!){viewer{accounts(filter:{accountTag:$acc}){
 %s(filter:{siteTag:$tag,datetime_geq:$from,datetime_leq:$to%s},limit:%d,orderBy:[%s]){count sum{visits} dimensions{%s}}}}}"""

def rum(dim, group_fields, days, limit=1000, order="count_DESC"):
    t = now(); fr = (t - dt.timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    v = {"acc": env("CF_ACCOUNT_ID"), "tag": TAG[0], "from": fr, "to": iso(t)}
    # leave our own headless test browsers out; if the API rejects the filter, fall back to unfiltered (the admin then labels them)
    for extra in ([NOBOT, ""] if BOTFILTER[0] else [""]):
        a, e = gql(GROUPS % ("rumPageloadEventsAdaptiveGroups", extra, limit, order, group_fields), v)
        if not e: return a, e
        if extra: BOTFILTER[0] = False
    return a, e
TAG = [None]
NOBOT = ',userAgentBrowser_neq:"ChromeHeadless"'
BOTFILTER = [True]

def ms(v): return None if v is None else round(v / 1000)  # Cloudflare RUM time quantiles are in microseconds

def rows(acc, key="rumPageloadEventsAdaptiveGroups"): return (acc or {}).get(key) or []

def web(out, days_max=90):
    d = base("web")
    d["source"] = "Cloudflare Web Analytics (cookieless)"
    if not (env("CF_ANALYTICS_TOKEN") and env("CF_ACCOUNT_ID")):
        d.update(status="not_connected", reason="missing CF_ANALYTICS_TOKEN / CF_ACCOUNT_ID (see docs/METRICS.md#web)"); return write("web.json", d, out)
    TAG[0] = cf_site_tag()
    if not TAG[0]:
        d.update(status="not_connected", reason="no Web Analytics site for " + HOST + " (enable it in Cloudflare > Analytics > Web Analytics, or set CF_WA_SITE_TAG)"); return write("web.json", d, out)
    errs = []
    def q(fields, days, **kw):
        a, e = rum(None, fields, days, **kw)
        if e: errs.append(e)
        return rows(a)
    # daily series (90d) + hourly (48h)
    day = {}
    for r in q("date", days_max, limit=200, order="date_ASC"):
        day[r["dimensions"]["date"]] = {"d": r["dimensions"]["date"], "views": r["count"], "visits": r["sum"]["visits"]}
    d["daily"] = [day[k] for k in sorted(day)]
    hours = []
    for r in q("datetimeHour", 2, limit=100, order="datetimeHour_ASC"):
        hours.append({"t": r["dimensions"]["datetimeHour"], "views": r["count"], "visits": r["sum"]["visits"]})
    d["hourly_48h"] = hours
    d["windows"] = {}
    for w in (14, 28, 90):
        tot = {"views": 0, "visits": 0}
        cut = (now() - dt.timedelta(days=w)).strftime("%Y-%m-%d")
        for x in d["daily"]:
            if x["d"] >= cut: tot["views"] += x["views"]; tot["visits"] += x["visits"]
        top = {}
        for key, fields, name in (("pages", "requestPath", "path"), ("countries", "countryName", "name"), ("devices", "deviceType", "name"),
                                  ("browsers", "userAgentBrowser", "name"), ("os", "userAgentOS", "name"), ("referrers", "refererHost", "name")):
            lst = [{name: (r["dimensions"].get(fields) or "(direct/unknown)"), "views": r["count"], "visits": r["sum"]["visits"]} for r in q(fields, w, limit=25)]
            top[key] = lst
        tot.update(top); d["windows"][str(w)] = tot
    # Core Web Vitals (p75), best effort
    cwv_q = """query($acc:String!,$tag:String!,$from:Time!,$to:Time!){viewer{accounts(filter:{accountTag:$acc}){
      rumWebVitalsEventsAdaptiveGroups(filter:{siteTag:$tag,datetime_geq:$from,datetime_leq:$to},limit:1){count quantiles{
      largestContentfulPaintP75 interactionToNextPaintP75 cumulativeLayoutShiftP75 firstContentfulPaintP75 timeToFirstByteP75}}}}}"""
    a, e = gql(cwv_q, {"acc": env("CF_ACCOUNT_ID"), "tag": TAG[0], "from": (now() - dt.timedelta(days=28)).strftime("%Y-%m-%dT%H:%M:%SZ"), "to": iso()})
    rr = rows(a, "rumWebVitalsEventsAdaptiveGroups")
    if rr:
        qn = rr[0]["quantiles"]
        d["web_vitals_p75_28d"] = {"lcp_ms": ms(qn.get("largestContentfulPaintP75")), "inp_ms": ms(qn.get("interactionToNextPaintP75")), "cls": qn.get("cumulativeLayoutShiftP75"),
                                   "fcp_ms": ms(qn.get("firstContentfulPaintP75")), "ttfb_ms": ms(qn.get("timeToFirstByteP75")), "samples": rr[0]["count"]}
    elif e: d["web_vitals_error"] = e[:160]
    if errs and not d["daily"]:
        d.update(status="error", reason="GraphQL: " + errs[0][:160])
    elif errs: d["partial_errors"] = sorted(set(e[:100] for e in errs))[:3]
    if d["status"] == "ok" and not d["daily"]:
        d["note"] = "connected, no pageviews yet (beacon must be live on the site; data appears within ~minutes)"
    write("web.json", d, out)


# ---------------------------------------------------------------- facebook
def fb_get(path, token, params=None):
    p = dict(params or {}); p["access_token"] = token
    st, j, hd = http(f"https://graph.facebook.com/{FB_V}/{path}?" + urllib.parse.urlencode(p))
    return st, j, hd

FB_INSIGHTS = ["page_follows", "page_daily_follows_unique", "page_media_view", "page_post_engagements", "page_video_views", "page_views_total", "page_impressions_unique"]

def facebook(out):
    d = base("facebook"); d["pages"] = {}
    ok = 0
    for lang in LANGS:
        key = lang.upper().replace("-", "_")
        pid, tok = env("FB_PAGE_ID_" + key), env("FB_PAGE_TOKEN_" + key)
        pg = {"lang": lang, "connected": False}
        if not (pid and tok):
            pg["reason"] = "no FB_PAGE_ID/FB_PAGE_TOKEN"; d["pages"][lang] = pg; continue
        st, j, hd = fb_get(pid, tok, {"fields": "name,fan_count,followers_count"})
        if st != 200:
            pg["reason"] = "graph " + str((j.get("error") or {}).get("message", j) if isinstance(j, dict) else j)[:120]
            d["pages"][lang] = pg; continue
        ok += 1; pg.update(connected=True, name=j.get("name"), fans=j.get("fan_count"), followers=j.get("followers_count"))
        try: pg["app_usage"] = json.loads(hd.get("x-app-usage") or hd.get("X-App-Usage") or "{}")
        except Exception: pass
        ins, bad = {}, []
        for m in FB_INSIGHTS:
            s2, j2, _ = fb_get(pid + "/insights", tok, {"metric": m, "period": "day"})
            if s2 == 200 and j2.get("data"):
                vals = (j2["data"][0].get("values") or [])[-28:]
                ins[m] = [{"d": (v["end_time"] or "")[:10], "v": v["value"] if isinstance(v["value"], (int, float)) else None} for v in vals]
            else: bad.append(m)
        pg["insights_daily"] = ins; pg["unsupported_metrics"] = bad
        s3, j3, _ = fb_get(pid + "/posts", tok, {"fields": "id,created_time,message,permalink_url,shares,reactions.summary(true).limit(0),comments.summary(true).limit(0)", "limit": 10})
        posts = []
        if s3 == 200:
            for p in j3.get("data", []):
                posts.append({"id": p["id"], "at": p.get("created_time"), "title": (p.get("message") or "")[:70], "url": p.get("permalink_url"),
                              "reactions": ((p.get("reactions") or {}).get("summary") or {}).get("total_count", 0),
                              "comments": ((p.get("comments") or {}).get("summary") or {}).get("total_count", 0), "shares": (p.get("shares") or {}).get("count", 0)})
        else: pg["posts_error"] = str((j3.get("error") or {}).get("message", ""))[:100] if isinstance(j3, dict) else ""
        pg["recent_posts"] = posts
        d["pages"][lang] = pg
    if not ok: d.update(status="not_connected", reason="no Page token valid (set FB_PAGE_ID_*/FB_PAGE_TOKEN_* secrets via scripts/set-secrets.sh)")
    d["totals"] = {"fans": sum(p.get("fans") or 0 for p in d["pages"].values()), "followers": sum(p.get("followers") or 0 for p in d["pages"].values()), "pages_connected": ok}
    write("facebook.json", d, out)


# ---------------------------------------------------------------- youtube
def youtube(out):
    d = base("youtube"); d["channels"] = {}
    d["mode"] = "grabcast"
    key, ws, b = env("GRABCAST_API_KEY"), env("GRABCAST_WORKSPACE"), env("GRABCAST_API_BASE")
    d["channel_stats"] = {"status": "not_connected", "reason": "YouTube API projects are suspended (appeal pending); subscriber/view counts need either the Data API or GrabCast analytics. Enable the public-API-key path with YT_PUBLIC_API=1 + YT_API_KEY + YT_CHANNEL_ID_<LANG>."}
    if key and b:
        h = {"X-API-Key": key}; h.update({"X-Workspace": ws} if ws else {})
        st, j, _ = http(b.rstrip("/") + "/api/social/accounts", headers=h)
        if st == 200:
            accs = j.get("accounts", j.get("data", j)) if isinstance(j, (dict, list)) else []
            yt = [a for a in (accs if isinstance(accs, list) else []) if str(a.get("platform")).lower() == "youtube"]
            mine = {env("GRABCAST_ACC_YT_" + l.upper().replace("-", "_")) for l in LANGS} - {""}
            for l in LANGS:
                aid = env("GRABCAST_ACC_YT_" + l.upper().replace("-", "_"))
                a = next((x for x in yt if str(x.get("id")) == aid), None)
                d["channels"][l] = {"lang": l, "connected": bool(a), "grabcast_status": (a or {}).get("status")}
            d["grabcast"] = {"reachable": True, "autoviral_accounts": sum(1 for v in d["channels"].values() if v["connected"])}
            # posts by status (aggregated counts only), best effort
            s2, j2, _ = http(b.rstrip("/") + "/api/social/posts?limit=100", headers=h)
            if s2 == 200:
                lst = j2.get("posts", j2.get("data", [])) if isinstance(j2, (dict, list)) else []
                cnt = {}
                for p in (lst if isinstance(lst, list) else []):
                    if any(str(t.get("account_id")) in mine for t in (p.get("targets") or [])):
                        cnt[p.get("status", "?")] = cnt.get(p.get("status", "?"), 0) + 1
                d["grabcast"]["posts_by_status"] = cnt
        else:
            d["grabcast"] = {"reachable": False, "http": st}
    else:
        d["status"] = "not_connected"; d["reason"] = "GRABCAST_* secrets missing"
    if env("YT_PUBLIC_API") == "1" and env("YT_API_KEY"):
        ids = {l: env("YT_CHANNEL_ID_" + l.upper().replace("-", "_")) for l in LANGS}
        st, j, _ = http("https://www.googleapis.com/youtube/v3/channels?" + urllib.parse.urlencode(
            {"part": "statistics", "id": ",".join(v for v in ids.values() if v), "key": env("YT_API_KEY")}))
        if st == 200:
            by = {i["id"]: i["statistics"] for i in j.get("items", [])}
            for l, cid in ids.items():
                s = by.get(cid)
                if s: d["channels"].setdefault(l, {"lang": l})["stats"] = {"subs": int(s.get("subscriberCount", 0)), "views": int(s.get("viewCount", 0)), "videos": int(s.get("videoCount", 0))}
            d["channel_stats"] = {"status": "ok", "source": "YouTube Data API (public key)"}
        else: d["channel_stats"]["reason"] += f" (key call failed: http {st})"
    write("youtube.json", d, out, keep=True)


# ---------------------------------------------------------------- system / content / quota
def gh(path, params=None):
    h = {"Accept": "application/vnd.github+json"}
    t = env("GITHUB_TOKEN") or env("GH_TOKEN")
    if t: h["Authorization"] = "Bearer " + t
    return http("https://api.github.com/" + path + ("?" + urllib.parse.urlencode(params) if params else ""), headers=h)

def pdt(s): return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)

def probe(path):
    t0 = time.time(); st, _, hd = http(SITE + path, timeout=15)
    return {"path": path, "http": st, "ms": int((time.time() - t0) * 1000), "ok": 200 <= st < 400}

def ssl_expiry():
    try:
        c = ssl.create_default_context()
        with socket.create_connection((HOST, 443), timeout=10) as s, c.wrap_socket(s, server_hostname=HOST) as t:
            cert = t.getpeercert()
        exp = dt.datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=dt.timezone.utc)
        return {"expires": iso(exp), "days_left": (exp - now()).days, "issuer": dict(x[0] for x in cert["issuer"]).get("organizationName")}
    except Exception as e: return {"error": str(e)[:100]}

def system(out):
    d = base("system")
    st, j, _ = gh(f"repos/{REPO}/actions/runs", {"per_page": 100})
    if st == 200:
        runs = j.get("workflow_runs", []); cut24 = now() - dt.timedelta(hours=24); cut7 = now() - dt.timedelta(days=7)
        by = {}
        for r in runs:
            if r.get("status") != "completed": continue
            w = by.setdefault(r["name"], {"name": r["name"], "runs": 0, "failed": 0, "dur": [], "last": None})
            t = pdt(r["created_at"])
            if t < cut7: continue
            w["runs"] += 1; w["failed"] += r["conclusion"] == "failure"
            try: w["dur"].append((pdt(r["updated_at"]) - pdt(r["run_started_at"])).total_seconds())
            except Exception: pass
            if not w["last"]: w["last"] = {"at": r["created_at"], "conclusion": r["conclusion"], "url": r["html_url"]}
        d["workflows_7d"] = sorted([{"name": w["name"], "runs": w["runs"], "failed": w["failed"], "avg_s": int(sum(w["dur"]) / len(w["dur"])) if w["dur"] else None, "last": w["last"]}
                                    for w in by.values() if w["runs"]], key=lambda x: (-x["failed"], x["name"]))
        # the last 100 runs can cover only a few hours: the 24 h counts come from filtered totals
        def total(**q):
            s2, j2, _ = gh(f"repos/{REPO}/actions/runs", dict(q, per_page=1, created=">" + iso(cut24)))
            return j2.get("total_count") if s2 == 200 else None
        failed, allruns = total(status="failure", branch="main"), total()
        if failed is None or allruns is None: d["ci_error"] = "github: 24h totals unavailable"
        else: d["ci"] = {"failed_24h": failed, "runs_24h": allruns, "in_progress": sum(1 for r in runs if r.get("status") != "completed")}
    else: d["ci_error"] = f"github http {st}"
    st, j, _ = gh(f"repos/{REPO}")
    if st == 200: d["repo"] = {"size_kb": j.get("size"), "stars": j.get("stargazers_count"), "open_issues": j.get("open_issues_count"), "default_branch": j.get("default_branch"), "pushed_at": j.get("pushed_at")}
    since = iso(now() - dt.timedelta(days=14)); per = {}
    for pg in (1, 2, 3):
        st, j, _ = gh(f"repos/{REPO}/commits", {"since": since, "per_page": 100, "page": pg})
        if st != 200 or not j: break
        for c in j: k = c["commit"]["author"]["date"][:10]; per[k] = per.get(k, 0) + 1
        if len(j) < 100: break
    d["commits_per_day_14d"] = [{"d": k, "n": per[k]} for k in sorted(per)]
    d["uptime"] = {"checked_at": iso(), "probes": [probe(p) for p in ("/", "/vi/", "/sitemap.xml", "/admin/")], "ssl": ssl_expiry()}
    d["status_overall"] = "ok" if all(p["ok"] for p in d["uptime"]["probes"]) and (d.get("ci", {}).get("failed_24h", 0) == 0) else "attention"
    write("system.json", d, out, keep=True)

def content(out):
    d = base("content")
    p = os.path.join(ROOT, "pipeline", "data", "index.json")
    try:
        idx = json.load(open(p)); states = {}
        for s in idx.get("stories", []): states[s.get("state", "?")] = states.get(s.get("state", "?"), 0) + 1
        d["stories"] = {"total": len(idx.get("stories", [])), "by_state": states, "breaking": sum(1 for s in idx.get("stories", []) if s.get("breaking"))}
    except Exception as e: d["stories_error"] = str(e)[:80]
    for _try in range(3):
        st, j, _ = http(SITE + "/sitemap.xml", timeout=40)
        if st == 200: break
        time.sleep(3)
    if st == 200 and isinstance(j, str):
        urls = re.findall(r"<loc>([^<]+)</loc>", j)
        if len(urls) < 3 or "<sitemapindex" in j:  # index of sitemaps: follow (max 20)
            subs = re.findall(r"<loc>([^<]+\.xml)</loc>", j)[:20]; urls = [] if subs else urls
            for sx in subs:
                s2, j2, _ = http(sx, timeout=40)
                if s2 == 200 and isinstance(j2, str): urls += re.findall(r"<loc>([^<]+)</loc>", j2)
        langs = {}
        for u in urls:
            m = re.match(re.escape(SITE) + r"/([a-z]{2}(?:-[A-Za-z]{2})?)/", u); k = m.group(1) if m else "en"
            langs[k] = langs.get(k, 0) + 1
        d["site"] = {"pages_total": len(urls), "pages_by_lang": langs, "articles": sum(1 for u in urls if re.search(r"/(guides|blog|news)/[^/]+/?$", u) and not re.search(r"/(guides|blog|news)/(page/\d+/?)?$", u)),
                     "sections": {k: sum(1 for u in urls if re.search(r"/" + k + r"/", u)) for k in ("guides", "resources", "tags", "topics", "tools")}}
    else:
        try: d["site"] = json.load(open(os.path.join(OUT, "content.json"))).get("site")  # keep last good value
        except Exception: pass
        d["site_error"] = f"sitemap http {st}"
    st, _, hd = http(SITE + "/", timeout=15)
    d["deploy"] = {"last_modified": hd.get("Last-Modified") or hd.get("last-modified"), "etag_present": bool(hd.get("ETag") or hd.get("etag"))}
    write("content.json", d, out, keep=True)

def quota(out):
    d = base("quota")
    try: b = json.load(open(os.path.join(ROOT, "pipeline", "data", "budget.json"))); d["gemini"] = {"date": b.get("date"), "llm_calls_today": b.get("llm_calls"), "limit_note": "free tier, see docs/FREE-TIER.md"}
    except Exception: pass
    k = env("ELEVENLABS_API_KEY")
    if k:
        st, j, _ = http("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": k})
        if st == 200 and isinstance(j, dict):
            d["elevenlabs"] = {"used": j.get("character_count"), "limit": j.get("character_limit"), "reset_unix": j.get("next_character_count_reset_unix"), "tier": j.get("tier")}
        else: d["elevenlabs"] = {"status": "unreadable", "reason": f"http {st} (key may lack user_read)"}
    fbp = (json.load(open(os.path.join(OUT, "facebook.json"))) if os.path.exists(os.path.join(OUT, "facebook.json")) else {}).get("pages", {})
    d["facebook_app_usage"] = {l: p.get("app_usage") for l, p in fbp.items() if p.get("app_usage")}
    d["grabcast"] = {"limits": "60 req/min, 3000 req/day per key; YouTube 10 uploads/24h/account", "counter": "not exposed by API"}
    d["youtube_api"] = {"status": "suspended", "note": "appeal pending (docs/YT-QUOTA.md)"}
    write("quota.json", d, out, keep=True)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("what", choices=["web", "facebook", "youtube", "system", "content", "quota", "daily", "all"])
    ap.add_argument("--out", default=OUT); a = ap.parse_args()
    steps = {"web": [web], "facebook": [facebook], "youtube": [youtube], "system": [system], "content": [content], "quota": [quota],
             "daily": [facebook, youtube, system, content, quota], "all": [web, facebook, youtube, system, content, quota]}[a.what]
    for f in steps:
        try: f(a.out)
        except Exception as e:  # never crash the workflow on one collector
            print(f"{f.__name__}: EXCEPTION {type(e).__name__}: {str(e)[:150]}", file=sys.stderr)
            write(f"{f.__name__}.json", base(f.__name__, "error", f"{type(e).__name__}: {str(e)[:120]}"), a.out)

if __name__ == "__main__": main()
