#!/usr/bin/env python3
"""Long-form release plan (no network, no upload): per video the final YouTube metadata + publish time, and the upload commands.
Reads pipeline/data/review/videos.json (run_id, blog url), render/long/<slug>.<lang>.json, voice-samples/review/<run>/ (mp4, words, thumb, srt).
Writes out/release/<slug>.<lang>.meta.json (title, description with chapters + sources + AI-voice + trademark lines, tags, publishAt).
  python3 scripts/long_release.py --order context-windows,tokens,caching,rag,agents --start 2026-12-05 --time 19:30 --tz +07:00 --every 2
Upload stays a separate, owner-approved step: scripts/yt_upload.py <slug> private <lang> --long --file ... --meta ... --publish-at ... [--send]."""
import argparse, datetime, json, os, re, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(R, "render")); sys.path.insert(0, os.path.join(R, "scripts"))
HEAD = {"vi": ("Bài viết chi tiết", "Chương", "Nguồn"), "en": ("Full write-up", "Chapters", "Sources"),
        "es": ("Artículo completo", "Capítulos", "Fuentes"), "id": ("Artikel lengkap", "Bab", "Sumber"),
        "hi": ("पूरा लेख", "अध्याय", "स्रोत"), "ja": ("詳しい記事", "チャプター", "出典")}


def mmss(t): t = int(t); return "%d:%02d:%02d" % (t // 3600, t // 60 % 60, t % 60) if t >= 3600 else "%02d:%02d" % (t // 60, t % 60)


def chapters(S, words):
    """[(t, title)] from the final words.json: words are concatenated per scene in flatten() order, chapter cards voice their title."""
    from render_long import flatten
    import langs
    items = flatten(S); n = [len(langs.split(s.get("vsay") or s.get("say") or "")) for s in items]
    if sum(n) != len(words): return []
    out, k = [(0.0, next((c["title"] for c in S["chapters"] if c.get("intro")), S["chapters"][0]["title"]))], 0
    for s, c in zip(items, n):
        if s.get("v") == "chapter" and c: out.append((max(0.0, words[k][1] - 0.3), s["title"]))
        k += c
    keep = out[:1]
    for t, title in out[1:]:                                    # YouTube: each chapter >= 10 s: a card closer than that to the previous one is not listed
        if t - keep[-1][0] >= 10: keep.append((t, title))
    return keep if len(keep) >= 3 else []                       # >= 3 chapters, first 00:00


def disc_lines(path=None):
    """DISC (AI-voice + trademark lines) from yt_upload.py WITHOUT importing it (its module body is the upload CLI)."""
    import ast
    src = open(path or os.path.join(R, "scripts", "yt_upload.py"), encoding="utf-8").read(); ns = {}
    for node in ast.parse(src).body:
        names = {t.id for t in getattr(node, "targets", []) if isinstance(t, ast.Name)}
        call = isinstance(node, ast.Expr) and isinstance(node.value, ast.Call) and getattr(node.value.func, "attr", "") == "setdefault" and getattr(node.value.func.value, "id", "") == "DISC"
        if names & {"DISC", "TM"} or call: exec(compile(ast.Module([node], []), "yt_upload.py", "exec"), ns)
    return ns["DISC"]


# AI-voice line for a video nobody reviewed (automatic gate): the usual line says "reviewed by a person", which would be false
AI_ONLY = {"vi": "Giọng đọc do AI tạo.", "en": "AI-generated narration.", "pt-BR": "Narração gerada por IA.", "de": "KI-generierte Sprecherstimme.",
           "fr": "Voix générée par IA.", "es": "Narración generada por IA.", "id": "Narasi dibuat oleh AI (suara mesin).",
           "hi": "यह आवाज़ AI (मशीन) से बनाई गई है।", "ja": "ナレーションはAI(機械)が生成しています。"}


def meta(slug, lang, item, S, words, base, publish_at, reviewed=True):
    DISC = disc_lines()   # AI-voice line + trademark disclaimer (owner rule 2026-12-03), same text as yt_upload.py
    if not reviewed:
        DISC = {k: AI_ONLY.get(k, AI_ONLY["en"]) + "\n" + v.split("\n", 1)[1] for k, v in DISC.items()}
    h = HEAD.get(lang, HEAD["en"]); first = next((s.get("say", "") for c in S["chapters"] for s in c["scenes"] if s.get("say")), "")
    hook = re.split(r"(?<=[.?!।])\s|(?<=[。？！])", first.strip())[0]
    d = [hook, ""]
    if (item.get("post") or {}).get("url"): d += ["%s: %s%s" % (h[0], base, item["post"]["url"]), ""]
    ch = chapters(S, words)
    if ch: d += [h[1] + ":"] + ["%s %s" % (mmss(t), x) for t, x in ch] + [""]
    src = [s["url"] for s in S.get("sources", []) if isinstance(s, dict) and s.get("url")][:6]
    if src: d += [h[2] + ":"] + ["- " + u for u in src] + [""]
    if S.get("disclosure"): d += [S["disclosure"]]
    d += [DISC.get(lang, DISC["en"])]
    copy = json.load(open(os.path.join(R, "brand", "channels.copy.json"), encoding="utf-8")).get(lang, {})
    tags = [t.strip() for t in copy.get("keywords", "").split(",") if t.strip() and t.strip().lower() != "shorts"]
    while len(",".join(tags)) > 480: tags.pop()
    fb = [hook, "", "▶ YouTube: (link added after upload)"] + (["📖 %s: %s%s" % (h[0], base, item["post"]["url"])] if (item.get("post") or {}).get("url") else []) + ["", DISC.get(lang, DISC["en"])]
    return {"slug": slug, "lang": lang, "title": S["title"][:100], "description": "\n".join(d)[:4900], "tags": tags[:15], "fb_caption": "\n".join(fb),
            "publish_at": publish_at, "chapters": len(ch), "run_id": item.get("run_id"), "qc_post": ((item.get("qc") or {}).get("post") or {}).get("score")}


def short_meta(slug, lang, item, S, base, publish_at, reviewed=True):
    """meta() for a v3 Short (flat `scenes`, no chapters): hook, write-up link, sources, disclosure, AI-voice + trademark lines.
    `lang` is the channel language (item lang without the .v3 suffix)."""
    DISC = disc_lines()
    if not reviewed:
        DISC = {k: AI_ONLY.get(k, AI_ONLY["en"]) + "\n" + v.split("\n", 1)[1] for k, v in DISC.items()}
    h = HEAD.get(lang, HEAD["en"]); first = next((s.get("say", "") for s in S.get("scenes", []) if s.get("say")), "")
    hook = re.split(r"(?<=[.?!।])\s|(?<=[。？！])", first.strip())[0]
    post = (item.get("post") or {}).get("url")
    d = [hook, ""] + (["%s: %s%s" % (h[0], base, post), ""] if post else [])
    src = [x["url"] for x in S.get("sources", []) if isinstance(x, dict) and x.get("url")][:4]
    if src: d += [h[2] + ":"] + ["- " + u for u in src] + [""]
    d += ["#Shorts", ""]
    if S.get("disclosure"): d += [S["disclosure"]]
    d += [DISC.get(lang, DISC["en"])]
    copy = json.load(open(os.path.join(R, "brand", "channels.copy.json"), encoding="utf-8")).get(lang, {})
    tags = [t.strip() for t in copy.get("keywords", "").split(",") if t.strip()]
    while len(",".join(tags)) > 480: tags.pop()
    fb = [hook, "", "▶ YouTube: (link added after upload)"] + (["📖 %s: %s%s" % (h[0], base, post)] if post else []) + ["", DISC.get(lang, DISC["en"])]
    return {"slug": slug, "lang": lang, "title": S["title"][:100], "description": "\n".join(d)[:4900], "tags": tags[:15], "fb_caption": "\n".join(fb),
            "publish_at": publish_at, "chapters": 0, "run_id": item.get("run_id"), "qc_post": ((item.get("qc") or {}).get("post") or {}).get("score"), "short": True}


def grabcast_text(M):
    """(description, hashtags) for grabcast_post.py, which appends the AI-voice + trademark lines itself."""
    disc = disc_lines().get(M["lang"], "")
    d = M["description"].replace(disc, "").rstrip()
    tags = [t for t in M["tags"] if " " not in t][:6]                     # hashtags: single words only (no "#trí tuệ nhân tạo")
    room = 2200 - len(disc) - len(" ".join("#" + t for t in tags)) - 8
    if len(d) > room: d = re.sub(r"\n(Nguồn|Sources):\n(- [^\n]*\n?)+", "\n", d).rstrip()   # too long: drop the sources list first
    d = d[:room]
    return d, tags


def grabcast_cmd(M, mp4, thumb, account_note="GRABCAST_ACC_YT_VI=41"):
    """Dry-run grabcast_post.py command for one long video (YouTube only). grabcast appends the AI-voice + trademark lines and the
    hashtags itself, and caps the caption at 2200 chars: our description goes in without its DISC tail, sources dropped first if long."""
    import shlex, subprocess
    d, tags = grabcast_text(M)
    try: ms = int(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout) * 1000)
    except ValueError: ms = 0
    utc = datetime.datetime.fromisoformat(M["publish_at"]).astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    a = ["python3", "scripts/grabcast_post.py", "--story", "long-" + M["slug"], "--lang", M["lang"], "--kind", "long", "--platforms", "yt", "--video", mp4,
         "--thumb", thumb, "--title", M["title"], "--description", d, "--tags", ",".join(tags), "--duration-ms", str(ms)]
    return "%s %s   # dry-run (grabcast refuses --schedule-at without --send); real run after the owner OK + approved: add --send --schedule-at %s" % (account_note, " ".join(shlex.quote(x) for x in a), utc)


def main(a=None):
    p = argparse.ArgumentParser(); p.add_argument("--order", default="context-windows,tokens,caching,rag,agents"); p.add_argument("--lang", default="vi")
    p.add_argument("--start", default="2026-12-05"); p.add_argument("--time", default="19:30"); p.add_argument("--tz", default="+07:00"); p.add_argument("--every", type=int, default=2)
    p.add_argument("--grabcast", action="store_true", help="emit grabcast_post.py dry-run commands (YouTube) instead of yt_upload ones")
    p.add_argument("--videos", default=os.path.join(R, "pipeline", "data", "review", "videos.json"))
    o = p.parse_args(a)
    V = {i["id"]: i for i in json.load(open(o.videos, encoding="utf-8"))["items"]}
    base = json.load(open(os.path.join(R, "site", "config.json"), encoding="utf-8"))["base_url"].rstrip("/")
    t0 = datetime.datetime.fromisoformat("%sT%s:00%s" % (o.start, o.time, o.tz)); os.makedirs(os.path.join(R, "out", "release"), exist_ok=True); rows = []
    for k, slug in enumerate(o.order.split(",")):
        sid = "%s.%s" % (slug, o.lang); it = V.get(sid, {}); run = it.get("run_id"); d = os.path.join(R, "voice-samples", "review", str(run))
        at = (t0 + datetime.timedelta(days=k * o.every)).isoformat()
        ready = it.get("stage") in ("final_review", "approved") and ((it.get("qc") or {}).get("post") or {}).get("pass") and os.path.exists(os.path.join(d, sid + ".mp4"))
        S = json.load(open(os.path.join(R, "render", "long", sid + ".json"), encoding="utf-8"))
        wf = os.path.join(d, sid + ".words.json"); words = json.load(open(wf)) if os.path.exists(wf) else []
        M = meta(slug, o.lang, it, S, words, base, at); mp = os.path.join(R, "out", "release", sid + ".meta.json")
        json.dump(M, open(mp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        rows.append((slug, at, "READY" if ready else "WAITING (stage %s, run %s)" % (it.get("stage"), run), M["chapters"], M["title"]))   # YouTube + Facebook share publish_at
        rel = lambda x: os.path.relpath(x, R)
        if o.grabcast:
            print(grabcast_cmd(M, rel(os.path.join(d, sid + ".mp4")), rel(os.path.join(d, sid + ".thumb.png")))); continue
        print("python3 scripts/fb_video_post.py --meta %s --video %s   # Facebook Page, same time; add --send after owner approval" % (rel(mp), rel(os.path.join(d, sid + ".mp4"))))
        print("python3 scripts/yt_upload.py %s private %s --long --file %s --meta %s --thumb %s --srt %s --publish-at %s   # add --send after owner OK"
              % (slug, o.lang, rel(os.path.join(d, sid + ".mp4")), rel(mp), rel(os.path.join(d, sid + ".thumb.png")), rel(os.path.join(d, sid + ".srt")), at))
    print("\n| # | slug | YouTube (%s) | Facebook Page | status | chapters | title |\n|---|---|---|---|---|---|---|" % o.tz)
    for k, (s, at, st, n, t) in enumerate(rows, 1): print("| %d | %s | %s | same time | %s | %d | %s |" % (k, s, at[:16].replace("T", " "), st, n, t))


if __name__ == "__main__": main()
