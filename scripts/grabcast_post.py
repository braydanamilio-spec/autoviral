#!/usr/bin/env python3
"""GrabCast publisher (stdlib). Posts our videos to YouTube channels / Facebook Pages through GrabCast's approved API.

Safe by default: DRY-RUN (prints the plan only). --send creates DRAFT posts. --schedule-at ISO (with --send) also
schedules, but ONLY for artifacts that are `approved` in pipeline/data/items/<story>/state.json (or --approved-id).
Never prints keys; output = ids/status only. Docs: docs/GRABCAST.md

  python3 scripts/grabcast_post.py --list                                  # accounts (id/platform/name)
  python3 scripts/grabcast_post.py --story s-123 --lang en --kind short --video out/x.en.mp4 \
        --title "..." --description "..." --tags ai,tools [--thumb img.png] [--platforms yt,fb]   # dry-run
  ... --send                                  # create drafts (nothing public)
  ... --send --schedule-at 2026-12-05T15:00:00Z   # schedule (needs approved)
"""
import argparse, datetime, hashlib, json, os, sys, time, urllib.error, urllib.parse, urllib.request

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_BASE = "https://grabcast-api-342720596878.us-central1.run.app"
DISC = {"pt-BR": "Narração gerada por IA, revisada por uma pessoa.", "en": "AI-generated narration, reviewed by a person.",
        "de": "KI-generierte Sprecherstimme, von einem Menschen geprüft.", "fr": "Voix générée par IA, relue par une personne.",
        "vi": "Giọng đọc do AI tạo, được một người duyệt.",
        "es": "Narración generada por IA, revisada por una persona.", "id": "Narasi dibuat oleh AI (suara mesin), ditinjau oleh manusia.",
        "hi": "यह आवाज़ AI (मशीन) से बनाई गई है और एक व्यक्ति ने इसकी समीक्षा की है।", "ja": "ナレーションはAI(機械)が生成し、人が確認しています。"}
TM = {"en": "Not affiliated with or endorsed by OpenAI, Anthropic, Google or other companies shown; trademarks belong to their owners.",
      "pt-BR": "Sem afiliação ou endosso de OpenAI, Anthropic, Google ou outras empresas mostradas; as marcas pertencem aos seus donos.",
      "de": "Keine Verbindung zu oder Unterstützung durch OpenAI, Anthropic, Google oder andere gezeigte Unternehmen; Marken gehören ihren Inhabern.",
      "fr": "Sans affiliation ni approbation d'OpenAI, Anthropic, Google ou des autres entreprises montrées ; les marques appartiennent à leurs propriétaires.",
      "es": "Sin afiliación ni respaldo de OpenAI, Anthropic, Google u otras empresas mostradas; las marcas pertenecen a sus dueños.",
      "id": "Tidak berafiliasi dengan atau didukung oleh OpenAI, Anthropic, Google, atau perusahaan lain yang ditampilkan; merek dagang milik pemiliknya.",
      "hi": "OpenAI, Anthropic, Google या दिखाई गई अन्य कंपनियों से कोई संबद्धता या समर्थन नहीं; ट्रेडमार्क उनके स्वामियों के हैं।",
      "ja": "OpenAI、Anthropic、Googleなど、表示されている企業との提携や推奨はありません。商標は各社に帰属します。",
      "vi": "Không liên kết và không được OpenAI, Anthropic, Google hay các công ty xuất hiện trong video bảo trợ; nhãn hiệu thuộc về chủ sở hữu."}
# Real product logos/screens (owner rule 2026-12-03): every description carries the AI-voice line AND the trademark disclaimer.
DISC = {k: v + "\n" + TM.get(k, TM["en"]) for k, v in DISC.items()}
DISC.setdefault("es", "Narración generada por IA, revisada por una persona.\n" + TM["es"])
def _caps():   # our own per-account/day guard, from config/publish_schedule.json
    try: c = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "config", "publish_schedule.json"), encoding="utf-8"))["grabcast"]
    except (OSError, ValueError, KeyError): return {"youtube": 2, "facebook_page": 3}
    return {"youtube": min(10, int(c["per_account_youtube"])), "facebook_page": int(c["per_page"])}
DAILY_CAP = _caps()
_last = [0.0]

def load_env():
    env = {}
    p = os.path.join(R, ".env")
    if os.path.exists(p):
        for ln in open(p, encoding="utf-8"):
            ln = ln.strip()
            if ln and not ln.startswith("#") and "=" in ln:
                k, v = ln.split("=", 1); env[k.strip()] = v.strip().strip('"').strip("'")
    env.update({k: v for k, v in os.environ.items() if k.startswith(("GRABCAST_", "GC_"))})
    return env

ENV = load_env()
BASE = (ENV.get("GRABCAST_API_BASE") or DEFAULT_BASE).rstrip("/")

def gc(method, path, body=None, query=None, idem=None, retries=2):
    key, ws = ENV.get("GRABCAST_API_KEY"), ENV.get("GRABCAST_WORKSPACE")
    if not key or not ws: sys.exit("GRABCAST_API_KEY / GRABCAST_WORKSPACE not set (.env or env)")
    url = f"{BASE}/api/social/{path}" + ("?" + urllib.parse.urlencode(query) if query else "")
    h = {"X-API-Key": key, "X-Workspace": ws, "Accept": "application/json"}
    if method != "GET": h["Content-Type"] = "application/json"
    if idem: h["Idempotency-Key"] = idem
    for attempt in range(retries + 1):
        wait = 1.1 - (time.time() - _last[0])          # 60 req/min
        if wait > 0: time.sleep(wait)
        _last[0] = time.time()
        req = urllib.request.Request(url, data=None if method == "GET" else json.dumps(body or {}).encode(), headers=h, method=method)
        try:
            with urllib.request.urlopen(req, timeout=60) as r: txt, st = r.read().decode("utf-8", "replace"), r.status
        except urllib.error.HTTPError as e: txt, st = e.read().decode("utf-8", "replace"), e.code
        except Exception as e: txt, st = "", 599
        if st in (429, 502, 503, 504, 599) and attempt < retries: time.sleep(5 * (attempt + 1)); continue
        break
    txt = txt.replace(key, "***")
    try: data = json.loads(txt)
    except Exception: data = {"raw": txt[:200]}
    return st, data

def err(st, d):
    e = d.get("error") if isinstance(d, dict) else None
    return f"{st} {(e.get('code') if isinstance(e, dict) else e) or ''}".strip()

def detail(d, n=3000):
    """The whole response body (errors / issues / warnings included) for a failed validate: err() alone only shows an error code."""
    try: return json.dumps(d, ensure_ascii=False)[:n]
    except Exception: return str(d)[:n]

RATE_CAP_EXIT = 75   # EX_TEMPFAIL: GrabCast's own upload cap (not a bug here; run again when the 24 h window has room)

def problem_codes(d):
    """Codes of the problems a validate response lists (list of dicts with "code", or plain strings), wherever it keeps them."""
    out = []
    for k in ("problems", "errors", "issues", "warnings"):
        for x in (d.get(k) if isinstance(d, dict) else None) or []:
            out.append(str(x.get("code") if isinstance(x, dict) else x))
    return out

def explain_rate_cap(d, pid):
    """Print the cap message and the times of posts that already count in the window (best effort), then exit with RATE_CAP_EXIT."""
    msgs = [str(x.get("message")) for k in ("problems", "errors", "issues") for x in (d.get(k) or []) if isinstance(x, dict) and x.get("code") == "rate_cap"]
    print("RATE CAP (GrabCast, not this repo): " + " | ".join(msgs))
    try:
        st, lst = gc("GET", "posts", query={"limit": 100})
        rows = (lst.get("posts") or lst.get("items") or lst.get("data") or []) if isinstance(lst, dict) else (lst if isinstance(lst, list) else [])
        times = sorted(str(r.get("scheduled_at") or r.get("published_at") or "") for r in rows if isinstance(r, dict) and r.get("status") in ("scheduled", "published", "publishing") and (r.get("scheduled_at") or r.get("published_at")))
        print("posts counting toward the cap (scheduled/published), oldest first: " + (", ".join(times[-25:]) or "none listed") + "; the window frees when fewer than 10 fall inside any 24 h before the new slot")
    except SystemExit: raise
    except Exception as e: print("could not list posts: %r" % (e,))
    print("draft %s stays (fixed Idempotency-Key): run again later, it is reused, nothing is duplicated" % pid)
    sys.exit(RATE_CAP_EXIT)

def accounts():
    st, d = gc("GET", "accounts")
    if st >= 400: sys.exit("accounts: " + err(st, d))
    a = d.get("accounts") if isinstance(d, dict) else d
    return a if isinstance(a, list) else (d.get("items") or d.get("data") or [])

def plat(a):
    p = str(a.get("platform") or a.get("provider") or "").lower()
    return "facebook_page" if p == "facebook" else p

def key_of(lang): return lang.upper().replace("-", "_")

def approved(story, lang, kind, extra):
    """An artifact is approved only when the owner approved it (the last transition to "approved" is by "owner"): the pipeline's own
    auto-approval (by "auto") never counts for a post. `extra` (--approved-id) is honoured by the private test only (the caller passes [])."""
    if f"{story}:{lang}.{kind}" in extra: return True
    try: art = json.load(open(f"{R}/pipeline/data/items/{story}/state.json")).get("artifacts", {}).get(f"{lang}.{kind}", {})
    except Exception: return False
    if art.get("state") != "approved": return False
    last = next((h for h in reversed(art.get("history") or []) if h.get("to") == "approved"), None)
    return bool(last) and last.get("by") == "owner"

def public_enabled():
    """Public posts need the same two owner switches as gc_release.py: grabcast.enabled is true AND owner_ok is set."""
    try: g = json.load(open(f"{R}/config/publish_schedule.json", encoding="utf-8"))["grabcast"]
    except Exception: return False
    return g.get("enabled") is True and bool(g.get("owner_ok"))

QF = f"{R}/out/grabcast-quota.json"
def guard_load():
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    try: q = json.load(open(QF))
    except Exception: q = {}
    if q.get("date") != today: q = {"date": today, "accounts": {}}
    return q
def guard_ok(q, acc, p): return q["accounts"].get(str(acc), 0) < DAILY_CAP.get(p, 2)
def guard_add(q, acc):
    q["accounts"][str(acc)] = q["accounts"].get(str(acc), 0) + 1
    os.makedirs(os.path.dirname(QF), exist_ok=True); json.dump(q, open(QF, "w"), indent=1)

def upload(path, kind, dur_ms, idem, mime):
    size = os.path.getsize(path)
    w, h = (1080, 1920) if kind == "short" else (1920, 1080)
    meta = {"width": w, "height": h}
    if dur_ms: meta["duration_ms"] = dur_ms
    st, d = gc("POST", "media/upload-url", {"filename": os.path.basename(path), "mime": mime, "bytes": size, **meta}, idem=idem)
    if st >= 400: sys.exit("upload-url: " + err(st, d) + " " + detail(d, 300) + " bytes=%d %s" % (size, os.path.basename(path)))
    u, mid = (d.get("upload") or {}), (d.get("media") or {}).get("id")
    if not u.get("url") or not mid: sys.exit("upload-url: unexpected response keys " + ",".join(d))
    req = urllib.request.Request(u["url"], data=open(path, "rb").read(), method=u.get("method", "PUT"), headers=u.get("headers") or {"Content-Type": mime})
    try: urllib.request.urlopen(req, timeout=900).read()
    except urllib.error.HTTPError as e: sys.exit(f"PUT media: {e.code}")
    st, d = gc("POST", f"media/{mid}/complete", meta)
    if st >= 400: sys.exit("complete: " + err(st, d))
    return str((d.get("media") or {}).get("id") or mid)

def fill_from_script(a):
    """Long video: metadata from the render script + the artifact files. No blog link (the post is not published at test time)."""
    import long_release as LR
    S = json.load(open(a.from_script, encoding="utf-8"))
    slug, a.lang = os.path.basename(a.from_script)[:-5].split(".", 1)
    stem = os.path.splitext(a.video or "")[0]
    for ext in (".words.json", ".thumb.png"):
        if not os.path.exists(stem + ext): sys.exit("missing next to the video: " + os.path.basename(stem) + ext)
    M = LR.meta(slug, a.lang, {}, S, json.load(open(stem + ".words.json", encoding="utf-8")), "", None)
    if not M["chapters"]: sys.exit("chapters do not match words.json: the artifact is from another version of the script")
    desc, tags = LR.grabcast_text(M)
    a.story, a.kind, a.platforms = a.story or "long-" + slug, "long", "yt"
    a.title, a.description, a.tags = a.title or M["title"], a.description or desc, a.tags or ",".join(tags)
    a.thumb = a.thumb or stem + ".thumb.png"

def disclosure(story, lang):
    """Caption line. A video made by the automatic pipeline (item.pipe) was not watched by a person: never say it was."""
    try: items = json.load(open(os.path.join(R, "pipeline/data/review/videos.json"), encoding="utf-8"))["items"]
    except (OSError, ValueError, KeyError): items = None
    cid = "%s.%s" % (story[5:] if story.startswith("long-") else story, lang)
    it = next((x for x in items or [] if x.get("id") == cid), None)
    if items is not None and not (it or {}).get("pipe"): return DISC[lang]
    import long_release as LR
    return LR.AI_ONLY.get(lang, LR.AI_ONLY["en"]) + "\n" + TM.get(lang, TM["en"])

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true"); ap.add_argument("--story"); ap.add_argument("--lang"); ap.add_argument("--kind", choices=["short", "long"], default="short")
    ap.add_argument("--video"); ap.add_argument("--thumb"); ap.add_argument("--title"); ap.add_argument("--from-script", help="render/long/<slug>.<lang>.json: title, description (chapters, sources), tags; thumbnail next to --video")
    ap.add_argument("--private-test", action="store_true", help="schedule ~20 min ahead with privacy_status=private (never public)"); ap.add_argument("--description", default=""); ap.add_argument("--tags", default="")
    ap.add_argument("--duration-ms", type=int, default=0); ap.add_argument("--platforms", default="yt,fb"); ap.add_argument("--timezone", default="UTC")
    ap.add_argument("--schedule-at"); ap.add_argument("--approved-id", action="append", default=[], help="story:lang.kind override")
    ap.add_argument("--send", action="store_true", help="really call GrabCast (default dry-run)")
    a = ap.parse_args()

    if a.list:
        for x in accounts(): print(x.get("id"), plat(x), x.get("display_name") or x.get("username") or "", x.get("status") or "")
        return
    if a.from_script: fill_from_script(a)
    for need in ("story", "lang", "video", "title"):
        if not getattr(a, need): ap.error(f"--{need} required")
    if a.lang not in DISC: ap.error("lang must be one of " + ",".join(DISC))
    if not os.path.exists(a.video): sys.exit("video not found")
    if a.private_test:
        if a.schedule_at: ap.error("--private-test picks its own time: drop --schedule-at")
        if a.platforms != "yt": ap.error("--private-test is YouTube only: --platforms yt")
        a.schedule_at = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=20)).strftime("%Y-%m-%dT%H:%M:%SZ")
    sched = bool(a.schedule_at)
    if sched and not a.send: ap.error("--schedule-at needs --send")
    if sched and not a.private_test and not public_enabled():
        sys.exit("REFUSED: public scheduling is OFF (config/publish_schedule.json grabcast.enabled + owner_ok): only --private-test (YouTube private) may schedule")
    if sched and not approved(a.story, a.lang, a.kind, a.approved_id if a.private_test else []):
        sys.exit(f"REFUSED: {a.story}:{a.lang}.{a.kind} is not 'approved' in the admin → no scheduling (draft only)")
    if sched:
        d0 = datetime.datetime.fromisoformat(a.schedule_at.replace("Z", "+00:00"))
        if d0.tzinfo is None: d0 = d0.replace(tzinfo=datetime.timezone.utc)
        if d0 <= datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=15): sys.exit("schedule-at must be >15 min ahead")
        a.schedule_at = d0.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    k = key_of(a.lang)
    want = {"yt": ENV.get("GRABCAST_ACC_YT_" + k), "fb": ENV.get("GRABCAST_ACC_FB_" + k)}
    accs = {str(x.get("id")): x for x in accounts()} if a.send or (ENV.get("GRABCAST_API_KEY") and ENV.get("GRABCAST_WORKSPACE")) else {}
    tags = [t.strip().lstrip("#") for t in a.tags.split(",") if t.strip()]
    if a.kind == "short" and "shorts" not in [t.lower() for t in tags]: tags.append("Shorts")
    caption = "\n\n".join(x for x in [a.description.strip(), disclosure(a.story, a.lang), " ".join("#" + t for t in tags)] if x)[:2200]
    q = guard_load(); plan = []
    for p in [x.strip() for x in a.platforms.split(",") if x.strip()]:
        aid = want.get(p)
        if not aid: plan.append((p, None, "no account mapped (set GRABCAST_ACC_%s_%s)" % (p.upper(), k))); continue
        acc = accs.get(str(aid)); pl = plat(acc) if acc else ("youtube" if p == "yt" else "facebook_page")
        if accs and not acc: plan.append((p, aid, "account not in workspace")); continue
        if not guard_ok(q, aid, pl): plan.append((p, aid, f"daily guard reached ({DAILY_CAP.get(pl, 2)})")); continue
        plan.append((p, aid, "ok"))
    mode = ("PRIVATE TEST " if a.private_test else "SCHEDULE ") + a.schedule_at if sched else "DRAFT"
    print(f"[{'SEND' if a.send else 'DRY-RUN'}] {a.story} {a.lang}.{a.kind} → {mode}; video={os.path.getsize(a.video)} bytes")
    for p, aid, why in plan: print(f"  target {p}: account={aid or '-'} {why}")
    ready = [(p, aid) for p, aid, why in plan if why == "ok"]
    print(f"  title: {a.title[:100]}\n  thumbnail: {a.thumb or '-'}; synthetic media declared; caption {len(caption)} chars")
    if not a.send: return
    if len(ready) != len(plan) or not ready: sys.exit("NOT SENT: a target is not ready (see above)")

    base_key = hashlib.sha1(f"{a.story}|{a.lang}|{a.kind}".encode()).hexdigest()[:32]
    mime = "video/mp4"
    mid = upload(a.video, a.kind, a.duration_ms, "up-" + base_key, mime)
    print("media", mid)
    targets = []
    for p, aid in ready:
        if p == "yt":
            opt = {"privacy_status": "public" if sched and not a.private_test else "private", "made_for_kids": False, "contains_synthetic_media": True, "category_id": "27"}
            if a.thumb:  # thumbnail support is unverified in the API: upload as media and pass its id; validate step reports problems
                opt["thumbnail_media_id"] = upload(a.thumb, "short", 0, "th-" + base_key, "image/png" if a.thumb.endswith(".png") else "image/jpeg")
            targets.append({"account_id": aid, "kind": "short" if a.kind == "short" else "video", "options": opt})
        else:
            targets.append({"account_id": aid, "kind": "reel" if a.kind == "short" else "video", "options": {}})
    body = {"title": a.title[:100], "caption": caption, "media_ids": [mid], "timezone": a.timezone, "targets": targets}
    st, d = gc("POST", "posts", body, idem="post-" + base_key + ("-p" if a.private_test else "-s" if sched else "-d"))
    pid = str(((d.get("post") or d) if isinstance(d, dict) else {}).get("id") or "")
    if st >= 400 or not pid: sys.exit("create post: " + err(st, d))
    print("post", pid, "status", (d.get("post") or d).get("status"))
    if sched:
        st, d = gc("POST", "validate", {"post_id": pid, "scheduled_at": a.schedule_at})
        if st == 403: print("validate skipped (not allowed for API keys)")   # field report: validate/storage → 403 api_key_not_allowed
        elif "rate_cap" in problem_codes(d): explain_rate_cap(d, pid)
        elif st >= 400 or d.get("ok") is False: sys.exit("validate failed: " + err(st, d) + " (post stays draft); response body: " + detail(d))
        st, d = gc("POST", f"posts/{pid}/schedule", {"scheduled_at": a.schedule_at, "consent": True})
        if st >= 400: sys.exit("schedule: " + err(st, d))
        print("scheduled", pid, a.schedule_at)
    for _, aid in ready: guard_add(q, aid)

if __name__ == "__main__":
    main()
