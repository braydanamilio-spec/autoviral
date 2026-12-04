#!/usr/bin/env python3
"""Dependency-free YouTube uploader (resumable). Usage: python3 yt_upload.py <slug> [private|unlisted] [lang ...] [--publish-at ISO8601]
  --publish-at 2026-12-10T18:00:00-03:00  -> uploads private + status.publishAt (UTC); naive time = this Mac's local tz
  --status <lang|channel-id> <videoId>...   -> print status of existing videos (videos.list, read-only, 1 unit)
  --reschedule <lang|channel-id> <videoId> (--publish-at ISO | --clear)  -> videos.update status (stays private; --clear removes schedule)
  --long                  -> long-form upload (no #Shorts, file out/<slug>.<lang>.long.mp4 if it exists else out/<slug>.<lang>.mp4)
  --thumb PATH            -> after upload: thumbnails.set (50 units). PATH may contain {lang}
  --srt PATH              -> after upload: captions.insert (400 units, optional). PATH may contain {lang}
  --set-thumb <lang> <videoId> <img> | --set-srt <lang> <videoId> <srt>   -> same for an existing video
  --send                  -> REQUIRED to really upload/schedule/update; without it everything is a dry-run (prints the plan, spends 0 quota)
  --quota                 -> print today's per-project quota units
Credentials: env vars first (GitHub Actions secrets), else .env. Per channel: YT_CLIENT_ID_<KEY>/YT_CLIENT_SECRET_<KEY>/YT_REFRESH_TOKEN_<KEY>
(KEY = PT_BR, EN, DE, FR, VI); falls back to shared YT_CLIENT_ID/YT_CLIENT_SECRET. Refresh tokens belong to the client that issued them.
Quota guard per project (client): <=6 uploads/day and <=10000 units/day, persisted in out/yt-quota.json (resets at Pacific midnight).
Reads config/channels.json, brand/channels.copy.json, render/<slug>.<lang>.json, out/<slug>.<lang>.mp4. Secrets never printed."""
import json, os, sys, time, datetime, urllib.parse, urllib.request, urllib.error
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
env = {}
if os.path.exists(f"{R}/.env"):
    env = dict(l.rstrip("\n").split("=", 1) for l in open(f"{R}/.env") if "=" in l and not l.startswith("#"))
for _k, _v in os.environ.items():  # env vars (Actions secrets) win over .env
    if _k.startswith("YT_") and _v: env[_k] = _v
def _pop(flag, n=1):
    if flag not in sys.argv: return None
    i = sys.argv.index(flag); v = sys.argv[i + 1:i + 1 + n]; del sys.argv[i:i + 1 + n]; return v
def to_utc(s):
    """ISO8601 (with or without tz; naive = local) -> 'YYYY-MM-DDTHH:MM:SS.000Z'. Must be in the future."""
    d = datetime.datetime.fromisoformat(s.strip().replace("Z", "+00:00"))
    if d.tzinfo is None: d = d.astimezone()
    d = d.astimezone(datetime.timezone.utc)
    if d <= datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=15): sys.exit("publish-at must be >15 min in the future")
    return d.strftime("%Y-%m-%dT%H:%M:%S.000Z")
_pa = _pop("--publish-at"); publish_at = to_utc(_pa[0]) if _pa else None
_send = _pop("--send", 0) is not None
_thumb = _pop("--thumb"); _srt = _pop("--srt"); _long = _pop("--long", 0) is not None
_sth = _pop("--set-thumb", 3); _ssr = _pop("--set-srt", 3); _qs = _pop("--quota", 0) is not None
_st = _pop("--status", 0); _rs = _pop("--reschedule", 2); _clear = _pop("--clear", 0) is not None
_meta = _pop("--meta"); _file = _pop("--file")   # long-form release: metadata JSON from scripts/long_release.py + the final mp4 path
slug = sys.argv[1] if len(sys.argv) > 1 else "tokens"
privacy = sys.argv[2] if len(sys.argv) > 2 else "private"
only = sys.argv[3:]
if privacy not in ("private", "unlisted"): sys.exit("privacy must be private|unlisted (public is never set from the API; publish via --publish-at after human approval, or in Studio)")
if publish_at: privacy = "private"  # YouTube requires private + publishAt; it flips to public by itself
cfg = json.load(open(f"{R}/config/channels.json")); copy = json.load(open(f"{R}/brand/channels.copy.json"))
QF = f"{R}/out/yt-quota.json"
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

def post(url, data=None, headers=None, method="POST"):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    return urllib.request.urlopen(req, timeout=300)

COST = {"upload": 1600, "thumb": 50, "srt": 400, "update": 50, "list": 1}
MAX_UPLOADS, MAX_UNITS = 6, 10000
def key_of(ch): return ch["id"].upper().replace("-", "_")
def creds(key):
    """(client_id, client_secret, refresh_token, project_label). Per-lang client, fallback shared."""
    if env.get("YT_CLIENT_ID_" + key) and env.get("YT_CLIENT_SECRET_" + key):
        return env["YT_CLIENT_ID_" + key], env["YT_CLIENT_SECRET_" + key], env.get("YT_REFRESH_TOKEN_" + key), key
    return env.get("YT_CLIENT_ID"), env.get("YT_CLIENT_SECRET"), env.get("YT_REFRESH_TOKEN_" + key), "SHARED"

def access_token(key):
    cid, sec, rt, _ = creds(key)
    if not (cid and sec and rt): sys.exit(f"missing YT credentials for {key} (client id/secret/refresh token)")
    b = urllib.parse.urlencode({"client_id": cid, "client_secret": sec, "refresh_token": rt, "grant_type": "refresh_token"}).encode()
    try: return json.load(post("https://oauth2.googleapis.com/token", b))["access_token"]
    except urllib.error.HTTPError as e:
        body = e.read()[:200].decode("utf8", "ignore")
        if "invalid_grant" in body: sys.exit(f"{key}: refresh token expired/revoked (Testing-mode apps expire in 7 days) -> run: zsh scripts/yt_tokens.sh {key}")
        if "disabled_client" in body: sys.exit(f"{key}: OAuth client disabled (Google Cloud project suspended?) -> see docs/YT-QUOTA.md 'Incident 2026-12-02'")
        sys.exit(f"{key}: token refresh failed {e.code} {body}")

def _day(): return time.strftime("%Y-%m-%d", time.gmtime(time.time() - 8 * 3600))  # ~Pacific
def quota():
    """{'date':..,'projects':{label:{'units':n,'uploads':n,'log':[..]}}}; migrates the old flat {'uploads':[..]} format."""
    try:
        q = json.load(open(QF))
        if q.get("date") == _day():
            if "projects" not in q:
                p = {}
                for u in q.get("uploads", []):
                    d = p.setdefault("SHARED", {"units": 0, "uploads": 0, "log": []}); d["units"] += 1600; d["uploads"] += 1; d["log"].append(u)
                q = {"date": q["date"], "projects": p}
            return q
    except Exception: pass
    return {"date": _day(), "projects": {}}
def charge(q, key, kind, note=""):
    p = q["projects"].setdefault(creds(key)[3], {"units": 0, "uploads": 0, "log": []})
    p["units"] += COST[kind]; p["uploads"] += kind == "upload"; p["log"].append({"at": time.strftime("%FT%TZ", time.gmtime()), "kind": kind, "note": note})
    os.makedirs(os.path.dirname(QF), exist_ok=True); json.dump(q, open(QF, "w"), indent=2)
def can_spend(q, key, kind):
    p = q["projects"].get(creds(key)[3], {"units": 0, "uploads": 0})
    if kind == "upload" and p["uploads"] >= MAX_UPLOADS: return False
    return p["units"] + COST[kind] <= MAX_UNITS

def token_for(who):
    ch = next(c for c in cfg["channels"] if who in (c["lang"], c["id"]))
    return access_token(key_of(ch))

def api(url, at, body=None, method="GET"):
    h = {"Authorization": f"Bearer {at}"}
    if body is not None: h["Content-Type"] = "application/json"
    return json.load(post(url, json.dumps(body).encode() if body is not None else None, h, method))


def lang_key(who):
    ch = next(c for c in cfg["channels"] if who in (c["lang"], c["id"])); return key_of(ch)
def set_thumb(key, at, vid, path):
    ctype = "image/png" if path.lower().endswith(".png") else "image/jpeg"
    post(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}", open(path, "rb").read(),
         {"Authorization": f"Bearer {at}", "Content-Type": ctype})
    print(vid, "thumbnail set (50 units)")
def set_srt(key, at, vid, path, lang):
    bd = "autoviralsrt"; meta = json.dumps({"snippet": {"videoId": vid, "language": lang.split("-")[0], "name": lang, "isDraft": False}})
    body = (f"--{bd}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n--{bd}\r\nContent-Type: application/octet-stream\r\n\r\n").encode() + open(path, "rb").read() + f"\r\n--{bd}--".encode()
    post("https://www.googleapis.com/upload/youtube/v3/captions?uploadType=multipart&part=snippet", body,
         {"Authorization": f"Bearer {at}", "Content-Type": f"multipart/related; boundary={bd}"})
    print(vid, "captions inserted (400 units)")
def guarded(key, kind, fn, note=""):
    q = quota()
    if not can_spend(q, key, kind): print(f"quota guard: project {creds(key)[3]} cannot afford {kind} today"); return False
    fn(); charge(q, key, kind, note); return True


CHUNK = 8 * 1024 * 1024  # multiple of 256 KiB
def resumable_put(loc, path, size, tries=6):
    """Chunked resumable upload: 308 = continue, retry 5xx/429/network with backoff, resume by asking the server for the received range."""
    pos = 0; fails = 0
    with open(path, "rb") as f:
        while True:
            f.seek(pos); data = f.read(CHUNK); end = pos + len(data) - 1
            try:
                req = urllib.request.Request(loc, data=data, method="PUT", headers={"Content-Length": str(len(data)), "Content-Range": f"bytes {pos}-{end}/{size}", "Content-Type": "video/mp4"})
                try: r = urllib.request.urlopen(req, timeout=120); return json.load(r)
                except urllib.error.HTTPError as e:
                    if e.code != 308: raise
                    rng = e.headers.get("Range"); pos = int(rng.split("-")[1]) + 1 if rng else 0; fails = 0
            except urllib.error.HTTPError as e:
                if e.code not in (429, 500, 502, 503, 504) or fails >= tries: raise
                fails += 1; time.sleep(min(60, 2 ** fails)); pos = _probe(loc, size, pos)
            except (urllib.error.URLError, OSError, TimeoutError):
                if fails >= tries: raise
                fails += 1; time.sleep(min(60, 2 ** fails)); pos = _probe(loc, size, pos)
def _probe(loc, size, pos):
    """Ask where the server is (PUT empty, Content-Range */size). 308 -> received range; 200/201 would mean finished (re-sent chunk then fails harmlessly)."""
    try:
        urllib.request.urlopen(urllib.request.Request(loc, data=b"", method="PUT", headers={"Content-Length": "0", "Content-Range": f"bytes */{size}"}), timeout=60)
    except urllib.error.HTTPError as e:
        if e.code == 308:
            rng = e.headers.get("Range"); return int(rng.split("-")[1]) + 1 if rng else 0
    except Exception: pass
    return pos

def get_status(at, vid):
    r = api("https://www.googleapis.com/youtube/v3/videos?part=status,snippet,contentDetails,processingDetails&id=" + vid, at)
    return r["items"][0] if r.get("items") else None

def reschedule(who, vid, iso=None, clear=False):
    """videos.update part=status. Keeps privacyStatus=private; sets/clears publishAt. Preserves disclosure flags."""
    at = token_for(who); v = get_status(at, vid)
    if not v: sys.exit("video not found / not owned by this channel token")
    st = v["status"]
    new = {"privacyStatus": "private", "selfDeclaredMadeForKids": st.get("selfDeclaredMadeForKids", False),
           "containsSyntheticMedia": True, "embeddable": st.get("embeddable", True), "license": st.get("license", "youtube"),
           "publicStatsViewable": st.get("publicStatsViewable", True)}
    if not clear: new["publishAt"] = to_utc(iso)
    q = quota(); k = lang_key(who)
    if not can_spend(q, k, "update"): sys.exit("quota guard: no units left for update")
    api("https://www.googleapis.com/youtube/v3/videos?part=status", at, {"id": vid, "status": new}, "PUT"); charge(q, k, "update", vid)
    print(vid, "publishAt ->", new.get("publishAt", "(cleared, private)"))

if _qs:
    q = quota(); print("date", q["date"], "(Pacific)")
    for ch in cfg["channels"]:
        p = q["projects"].get(creds(key_of(ch))[3]); print(ch["id"], creds(key_of(ch))[3], (p["units"], "units", p["uploads"], "uploads") if p else "0 units")
    sys.exit()
if _sth or _ssr:
    w, vid, f = (_sth or _ssr); k = lang_key(w)
    if not _send: sys.exit(f"DRY-RUN: would set {'thumbnail' if _sth else 'captions'} on {vid} (add --send)")
    at = access_token(k)
    if _sth: guarded(k, "thumb", lambda: set_thumb(k, at, vid, f), vid)
    else: guarded(k, "srt", lambda: set_srt(k, at, vid, f, w), vid)
    sys.exit()
if _st is not None:
    at = token_for(sys.argv[1])
    for vid in sys.argv[2:]:
        v = get_status(at, vid)
        print(vid, json.dumps(v and {"status": v["status"], "title": v["snippet"]["title"], "processing": v.get("processingDetails", {}).get("processingStatus")}, ensure_ascii=False))
    sys.exit()
if _rs:
    if not (publish_at or _clear): sys.exit("need --publish-at or --clear")
    if not _send: sys.exit("DRY-RUN: would reschedule " + " ".join(_rs) + (" -> " + publish_at if publish_at else " (clear)") + " (add --send)")
    reschedule(_rs[0], _rs[1], _pa[0] if _pa else None, _clear); sys.exit()

for ch in cfg["channels"]:
    lang = ch["lang"]
    if only and lang not in only and ch["id"] not in only: continue
    key = key_of(ch)
    mp4 = f"{R}/out/{slug}.{lang}.mp4"
    if _long and os.path.exists(f"{R}/out/{slug}.{lang}.long.mp4"): mp4 = f"{R}/out/{slug}.{lang}.long.mp4"
    js = f"{R}/render/{slug}.{lang}.json"
    if _file: mp4 = _file[0] if os.path.isabs(_file[0]) else f"{R}/{_file[0]}"
    if _meta: js = _meta[0] if os.path.isabs(_meta[0]) else f"{R}/{_meta[0]}"
    if not os.path.exists(mp4) or not os.path.exists(js) or (_send and not creds(key)[2]):
        print(ch["id"], "skipped (no %s)" % ("video" if not os.path.exists(mp4) else "script/meta" if not os.path.exists(js) else "YT_REFRESH_TOKEN_" + key)); continue
    if not creds(key)[2]: print(ch["id"], "NOTE: no YT_REFRESH_TOKEN_%s in .env/secrets: --send would skip this channel" % key)
    q = quota()
    if not can_spend(q, key, "upload"): print(ch["id"], f"quota guard: project {creds(key)[3]} at limit today, skipped"); continue
    ep = json.load(open(js)); c = copy.get(ch["id"], {})
    sfx = "" if _long else " #Shorts"
    title = ep["title"].replace("#Shorts", "").strip()[:100 - len(sfx)] + sfx
    desc = f"{ep['title']}\n\n{DISC.get(lang, DISC['en'])}\n\n{c.get('bio', '')}" + ("" if _long else "\n\n#Shorts")
    tags = [t.strip() for t in c.get("keywords", "").split(",") if t.strip()][:15]
    if _meta: desc, tags = ep["description"], ep["tags"][:15]   # chapters, sources, AI-voice + trademark lines already in the meta
    meta = {"snippet": {"title": title, "description": desc, "tags": tags, "categoryId": "28", "defaultLanguage": lang.split("-")[0], "defaultAudioLanguage": lang.split("-")[0]},
            "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}
    if publish_at: meta["status"]["publishAt"] = publish_at
    if not _send:
        print(ch["id"], "DRY-RUN (add --send):", privacy, os.path.basename(mp4), "|", title, ("| publishAt " + publish_at) if publish_at else "", "| ~1600 units on", creds(key)[3]); continue
    try:
        at = access_token(key); size = os.path.getsize(mp4)
        init = post("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status&notifySubscribers=false",
                    json.dumps(meta).encode(), {"Authorization": f"Bearer {at}", "Content-Type": "application/json; charset=UTF-8",
                    "X-Upload-Content-Length": str(size), "X-Upload-Content-Type": "video/mp4"})
        loc = init.headers["Location"]
        res = resumable_put(loc, mp4, size)
        charge(q, key, "upload", res["id"])
        print(ch["id"], "uploaded", privacy, ("scheduled " + publish_at) if publish_at else "", "https://youtu.be/" + res["id"])
        if _thumb:
            tp = _thumb[0].format(lang=lang)
            if os.path.exists(tp): guarded(key, "thumb", lambda: set_thumb(key, at, res["id"], tp), res["id"])
            else: print(ch["id"], "thumb file missing:", tp)
        if _srt:
            sp = _srt[0].format(lang=lang)
            if os.path.exists(sp): guarded(key, "srt", lambda: set_srt(key, at, res["id"], sp, lang), res["id"])
            else: print(ch["id"], "srt file missing:", sp)
    except urllib.error.HTTPError as e:
        print(ch["id"], "FAILED", e.code, e.read()[:300].decode("utf8", "ignore"))
    except Exception as e:
        print(ch["id"], "FAILED", type(e).__name__, str(e)[:200])
