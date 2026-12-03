#!/usr/bin/env python3
"""Link a published video to its blog post (stdlib). Public posting: runs only for a post whose video the owner approved.

  python3 scripts/social_link.py comment  <id> [--yt VIDEO_ID] [--fb FB_VIDEO_OR_POST_ID] [--only youtube|facebook] [--send | --dry-run]
  python3 scripts/social_link.py describe <id> [...same...]      # add the post link to the video description (YouTube videos.update / Facebook video description)
  python3 scripts/social_link.py log      <id>                   # print the action log

<id> = <slug>.<lang> of pipeline/data/posts/<id>/post.json (made by scripts/video_to_post.py).
Comment = one short value hook + the post URL with utm_source=youtube|facebook&utm_medium=comment&utm_campaign=<slug>.
Description line uses utm_medium=description.

Safety:
- DRY-RUN by default (and always with --dry-run): prints the exact text, endpoint and quota cost, spends nothing.
- Real calls need --send AND config/video_post.json social.real_runs_enabled=true (stays false until the owner says OK in chat for the
  first real run) AND post state `published` (approved video) AND, live checks: the post URL answers 200 and the YouTube video is public.
- Idempotent: an existing comment/description link recorded in post.json is never posted twice.
- YouTube quota: commentThreads.insert 50 units, videos.update 50, videos.list 1. Uses the shared guard file out/yt-quota.json of
  scripts/yt_upload.py and refuses when the project would drop below one upload's budget (1600 units) for the day.
- Pinning a comment has no API: the owner pins it in YouTube Studio (checklist item written to post.json owner_todo).
- Every attempt (dry or real) is appended to pipeline/data/posts/<id>/social.jsonl (ids/status only; never tokens).
"""
import argparse, datetime, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS = os.path.join(R, "pipeline", "data", "posts")
CFG = json.load(open(os.path.join(R, "config", "video_post.json"), encoding="utf-8"))
SOC = CFG["social"]
BASE = json.load(open(os.path.join(R, "site", "config.json"), encoding="utf-8"))["base_url"].rstrip("/")
QF = os.path.join(R, "out", "yt-quota.json")
G = "https://graph.facebook.com/v21.0"
YT = "https://www.googleapis.com/youtube/v3"
HOOK = {"vi": "Bài viết kèm mốc thời gian, số liệu có nguồn và phần đi sâu:", "en": "Companion article with timestamps, sourced numbers and a deeper dive:",
        "pt": "Artigo com os tempos de cada capítulo, números com fonte e um aprofundamento:", "de": "Begleitartikel mit Zeitmarken, belegten Zahlen und Vertiefung:",
        "fr": "Article compagnon avec repères, chiffres sourcés et partie approfondie :"}
DESC = {"vi": "📖 Bài viết chi tiết", "en": "📖 Full article", "pt": "📖 Artigo completo", "de": "📖 Ausführlicher Artikel", "fr": "📖 Article complet"}


def load_env():
    env = {}
    p = os.path.join(R, ".env")
    if os.path.exists(p):
        for ln in open(p, encoding="utf-8"):
            if "=" in ln and not ln.lstrip().startswith("#"):
                k, v = ln.strip().split("=", 1); env[k.strip()] = v.strip().strip('"').strip("'")
    env.update({k: v for k, v in os.environ.items() if (k.startswith("YT_") or k.startswith("FB_")) and v})
    return env


ENV = load_env()
SECRETS = lambda: [v for k, v in ENV.items() if ("TOKEN" in k or "SECRET" in k) and len(v) > 8]


def scrub(s):
    s = str(s)
    for v in SECRETS():
        s = s.replace(v, "***")
    return s


def http(method, url, body=None, headers=None, form=False):
    h = dict(headers or {})
    data = None
    if body is not None:
        if form:
            data = urllib.parse.urlencode(body).encode(); h["Content-Type"] = "application/x-www-form-urlencoded"
        else:
            data = json.dumps(body).encode(); h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            txt, st = r.read().decode("utf-8", "replace"), r.status
    except urllib.error.HTTPError as e:
        txt, st = e.read().decode("utf-8", "replace"), e.code
    except Exception as e:
        return 599, {"error": type(e).__name__}
    try:
        return st, json.loads(txt)
    except Exception:
        return st, {"raw": scrub(txt[:200])}


# ------------------------------------------------------------------ post + log
def post_of(pid):
    """<slug>.<lang>, or a YouTube video id / Facebook id already recorded by video_to_post.py publish."""
    if not os.path.isdir(os.path.join(POSTS, pid)) and os.path.isdir(POSTS):
        for d in sorted(os.listdir(POSTS)):
            try:
                v = json.load(open(os.path.join(POSTS, d, "post.json"), encoding="utf-8")).get("video", {})
            except Exception:
                continue
            if pid in (v.get("youtube_id"), v.get("facebook_id")):
                pid = d; break
    p = os.path.join(POSTS, pid, "post.json")
    if not os.path.exists(p):
        sys.exit("no post %s (run video_to_post.py build first)" % pid)
    return json.load(open(p, encoding="utf-8"))


def save_post(pid, p):
    f = os.path.join(POSTS, pid, "post.json")
    json.dump(p, open(f + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(f + ".tmp", f)


def log(pid, rec):
    rec = dict(rec, at=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    with open(os.path.join(POSTS, pid, "social.jsonl"), "a", encoding="utf-8") as f:
        f.write(scrub(json.dumps(rec, ensure_ascii=False)) + "\n")
    print("  log:", scrub(json.dumps(rec, ensure_ascii=False))[:220])


def link(p, source, medium):
    q = urllib.parse.urlencode({"utm_source": source, "utm_medium": medium, "utm_campaign": p["slug"]})
    return "%s%s?%s" % (BASE, p["post_url"], q)


def comment_text(p, source):
    brief = {}
    try:
        brief = json.load(open(os.path.join(POSTS, p["id"], "brief.json"), encoding="utf-8"))
    except Exception:
        pass
    hook = (brief.get("comment_hook") or HOOK[p["site_lang"]]).strip()
    return "%s %s" % (hook, link(p, source, CFG.get("utm_medium", "comment")))


# ------------------------------------------------------------------ YouTube (quota shared with yt_upload.py)
def yt_key(lang):
    return lang.upper().replace("-", "_")


def yt_project(key):
    return key if ENV.get("YT_CLIENT_ID_" + key) and ENV.get("YT_CLIENT_SECRET_" + key) else "SHARED"


def yt_token(key):
    cid = ENV.get("YT_CLIENT_ID_" + key) or ENV.get("YT_CLIENT_ID")
    sec = ENV.get("YT_CLIENT_SECRET_" + key) or ENV.get("YT_CLIENT_SECRET")
    rt = ENV.get("YT_REFRESH_TOKEN_" + key)
    if not (cid and sec and rt):
        sys.exit("missing YouTube credentials for %s (status only, nothing printed)" % key)
    st, d = http("POST", "https://oauth2.googleapis.com/token", {"client_id": cid, "client_secret": sec, "refresh_token": rt, "grant_type": "refresh_token"}, form=True)
    if st != 200:
        sys.exit("%s: token refresh failed %s %s" % (key, st, scrub(d.get("error", ""))))
    return d["access_token"]


def _day():
    return time.strftime("%Y-%m-%d", time.gmtime(time.time() - 8 * 3600))


def quota_load():
    try:
        q = json.load(open(QF))
        if q.get("date") == _day() and "projects" in q:
            return q
    except Exception:
        pass
    return {"date": _day(), "projects": {}}


def quota_ok(key, units):
    p = quota_load()["projects"].get(yt_project(key), {"units": 0})
    return p["units"] + units <= SOC["yt_daily_units"] - SOC["yt_keep_for_upload"], p["units"]


def quota_charge(key, units, kind, note):
    q = quota_load()
    p = q["projects"].setdefault(yt_project(key), {"units": 0, "uploads": 0, "log": []})
    p["units"] += units
    p["log"].append({"at": time.strftime("%FT%TZ", time.gmtime()), "kind": kind, "note": note})
    os.makedirs(os.path.dirname(QF), exist_ok=True)
    json.dump(q, open(QF, "w"), indent=2)


# ------------------------------------------------------------------ gates
def gate(p, a, platform):
    """-> (real: bool, reasons why not real)."""
    why = []
    if a.dry_run or not a.send:
        why.append("dry-run (no --send)")
    if not SOC.get("real_runs_enabled"):
        why.append("config social.real_runs_enabled=false (first real run needs the owner's OK in chat)")
    if p.get("state") != "published":
        why.append("post state %s (needs published = video approved by the owner)" % p.get("state"))
    if p.get("example") or not p.get("qc_ok"):
        why.append("QC gate not passed / example draft")
    return (not why), why


def live_checks(p, vid, key, real):
    """Post URL must answer 200; the YouTube video must be public (videos.list 1 unit, only on real runs)."""
    url = BASE + p["post_url"]
    st, _ = http("GET", url)
    ok = st == 200
    print("  post %s -> HTTP %s" % (url, st))
    if not real:
        return ok, None
    at = yt_token(key)
    st, d = http("GET", "%s/videos?%s" % (YT, urllib.parse.urlencode({"part": "status,snippet", "id": vid})), headers={"Authorization": "Bearer " + at})
    quota_charge(key, SOC["yt_list_units"], "list", "social_link status " + vid)
    items = d.get("items", []) if st == 200 else []
    pub = bool(items) and items[0]["status"].get("privacyStatus") == "public"
    print("  youtube %s privacy=%s" % (vid, items[0]["status"].get("privacyStatus") if items else "not found"))
    return ok and pub, (at, items[0] if items else None)


# ------------------------------------------------------------------ actions
def yt_comment(p, a, real):
    vid = a.yt or p.get("video", {}).get("youtube_id")
    if not vid:
        print("youtube: no video id (publish with --yt first)"); return
    soc = p.setdefault("social", {}).setdefault("youtube", {})
    text = comment_text(p, "youtube")
    print("YOUTUBE comment on %s (%d units):\n  %s" % (vid, SOC["yt_comment_units"], text))
    if soc.get("comment_id"):
        print("  already commented: %s (skip)" % soc["comment_id"]); return
    key = yt_key(p["lang"])
    fits, used = quota_ok(key, SOC["yt_comment_units"] + SOC["yt_list_units"])
    print("  quota project %s used today %d; fits with upload reserve: %s" % (yt_project(key), used, fits))
    if not real or not fits:
        log(p["id"], {"platform": "youtube", "action": "comment", "video": vid, "dry_run": True, "text": text, "fits_quota": fits}); return
    ok, ctx = live_checks(p, vid, key, True)
    if not ok:
        log(p["id"], {"platform": "youtube", "action": "comment", "video": vid, "dry_run": False, "skipped": "not live yet"}); return
    at = ctx[0]
    st, d = http("POST", "%s/commentThreads?part=snippet" % YT, {"snippet": {"videoId": vid, "topLevelComment": {"snippet": {"textOriginal": text}}}},
                 headers={"Authorization": "Bearer " + at})
    quota_charge(key, SOC["yt_comment_units"], "comment", "social_link " + p["id"])
    if st == 200:
        soc.update(comment_id=d.get("id"), commented_at=d.get("snippet", {}).get("topLevelComment", {}).get("snippet", {}).get("publishedAt"))
        p.setdefault("owner_todo", []).append("Pin the comment %s under https://youtu.be/%s in YouTube Studio (no API for pinning)" % (d.get("id"), vid))
        save_post(p["id"], p)
    log(p["id"], {"platform": "youtube", "action": "comment", "video": vid, "dry_run": False, "http": st, "comment_id": d.get("id"), "error": scrub(d.get("error", ""))[:160] if st != 200 else ""})


def yt_describe(p, a, real):
    vid = a.yt or p.get("video", {}).get("youtube_id")
    if not vid:
        print("youtube: no video id"); return
    soc = p.setdefault("social", {}).setdefault("youtube", {})
    line = "%s: %s" % (DESC[p["site_lang"]], link(p, "youtube", "description"))
    print("YOUTUBE description of %s (+%d units list, %d units update), add line:\n  %s" % (vid, SOC["yt_list_units"], SOC["yt_update_units"], line))
    if soc.get("description_linked"):
        print("  already linked (skip)"); return
    key = yt_key(p["lang"])
    fits, used = quota_ok(key, SOC["yt_update_units"] + SOC["yt_list_units"])
    if not real or not fits:
        log(p["id"], {"platform": "youtube", "action": "describe", "video": vid, "dry_run": True, "line": line, "fits_quota": fits}); return
    ok, ctx = live_checks(p, vid, key, True)
    item = ctx[1] if ctx else None
    if not item:
        log(p["id"], {"platform": "youtube", "action": "describe", "video": vid, "dry_run": False, "skipped": "video not found"}); return
    sn = item["snippet"]
    if p["post_url"] in sn.get("description", ""):
        soc["description_linked"] = True; save_post(p["id"], p); print("  link already in description"); return
    keep = {k: sn[k] for k in ("title", "categoryId", "tags", "defaultLanguage", "defaultAudioLanguage") if k in sn}
    keep["description"] = sn.get("description", "").rstrip() + "\n\n" + line
    st, d = http("PUT", "%s/videos?part=snippet" % YT, {"id": vid, "snippet": keep}, headers={"Authorization": "Bearer " + ctx[0]})
    quota_charge(key, SOC["yt_update_units"], "update", "social_link describe " + p["id"])
    if st == 200:
        soc["description_linked"] = True; save_post(p["id"], p)
    log(p["id"], {"platform": "youtube", "action": "describe", "video": vid, "dry_run": False, "http": st, "error": scrub(d.get("error", ""))[:160] if st != 200 else ""})


def fb_ids(p, a):
    k = p["lang"].upper().replace("-", "_")
    return a.fb or p.get("video", {}).get("facebook_id"), ENV.get("FB_PAGE_TOKEN_" + k)


def fb_comment(p, a, real):
    obj, tok = fb_ids(p, a)
    soc = p.setdefault("social", {}).setdefault("facebook", {})
    text = comment_text(p, "facebook")
    print("FACEBOOK comment on %s:\n  %s" % (obj or "<no reel/post id yet>", text))
    if soc.get("comment_id"):
        print("  already commented: %s (skip)" % soc["comment_id"]); return
    if not real or not obj or not tok:
        log(p["id"], {"platform": "facebook", "action": "comment", "object": obj, "dry_run": True, "text": text, "token": bool(tok)}); return
    st, _ = http("GET", BASE + p["post_url"])
    if st != 200:
        log(p["id"], {"platform": "facebook", "action": "comment", "object": obj, "dry_run": False, "skipped": "post not live (HTTP %s)" % st}); return
    st, d = http("POST", "%s/%s/comments" % (G, obj), {"message": text, "access_token": tok}, form=True)
    if st == 200 and d.get("id"):
        soc.update(comment_id=d["id"]); save_post(p["id"], p)
    log(p["id"], {"platform": "facebook", "action": "comment", "object": obj, "dry_run": False, "http": st, "comment_id": d.get("id"),
                  "error": scrub((d.get("error") or {}).get("message", ""))[:160] if st != 200 else ""})


def fb_describe(p, a, real):
    obj, tok = fb_ids(p, a)
    soc = p.setdefault("social", {}).setdefault("facebook", {})
    line = "%s: %s" % (DESC[p["site_lang"]], link(p, "facebook", "description"))
    print("FACEBOOK description of %s, add line:\n  %s" % (obj or "<no video id yet>", line))
    if soc.get("description_linked"):
        print("  already linked (skip)"); return
    if not real or not obj or not tok:
        log(p["id"], {"platform": "facebook", "action": "describe", "object": obj, "dry_run": True, "line": line, "token": bool(tok)}); return
    st, d = http("GET", "%s/%s?%s" % (G, obj, urllib.parse.urlencode({"fields": "description", "access_token": tok})))
    cur = d.get("description", "") if st == 200 else ""
    if p["post_url"] in cur:
        soc["description_linked"] = True; save_post(p["id"], p); return
    st, d = http("POST", "%s/%s" % (G, obj), {"description": (cur.rstrip() + "\n\n" + line).strip(), "access_token": tok}, form=True)
    if st == 200:
        soc["description_linked"] = True; save_post(p["id"], p)
    log(p["id"], {"platform": "facebook", "action": "describe", "object": obj, "dry_run": False, "http": st,
                  "error": scrub((d.get("error") or {}).get("message", ""))[:160] if st != 200 else ""})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["comment", "describe", "log"])
    ap.add_argument("id")
    ap.add_argument("--yt"); ap.add_argument("--fb"); ap.add_argument("--only", choices=["youtube", "facebook"])
    ap.add_argument("--send", action="store_true"); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.cmd == "log":
        f = os.path.join(POSTS, a.id, "social.jsonl")
        print(open(f, encoding="utf-8").read() if os.path.exists(f) else "(no log)"); return
    p = post_of(a.id)
    a.id = p["id"]
    real, why = gate(p, a, a.cmd)
    print("%s %s: %s" % (a.cmd.upper(), a.id, "REAL RUN" if real else "DRY-RUN (" + "; ".join(why) + ")"))
    fns = {"comment": (yt_comment, fb_comment), "describe": (yt_describe, fb_describe)}[a.cmd]
    if a.only != "facebook":
        fns[0](p, a, real)
    if a.only != "youtube":
        fns[1](p, a, real)
    if a.cmd == "comment" and p.get("social", {}).get("youtube", {}).get("comment_id"):
        print("OWNER TODO: pin the YouTube comment in Studio (no API).")


if __name__ == "__main__":
    main()
