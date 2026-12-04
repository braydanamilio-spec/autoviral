#!/usr/bin/env python3
"""Content radar -> data/radar.json: scored AI news/research (from the crawler's stories) + GitHub repos with many / fast-growing stars.
Only title, link and our own one-line fact note are stored: never feed summaries or repo descriptions.
Usage: python3 radar.py [--force] | python3 radar.py --selftest      GitHub: official REST search API (GITHUB_TOKEN optional, read only)."""
from __future__ import annotations
import json, math, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import timedelta
import common as C

REPO_EVERY_H = 6
MAX_STORIES, MAX_REPOS = 60, 40
SKIP_NAME = re.compile(r"(?i)porn|nsfw|casino|crack|keygen|jailbreak|cheat|airdrop|trading[-_ ]?bot")
TOPICS = {"agents": r"agent|mcp|tool use", "models": r"\bmodel|llm|gpt|claude|gemini|llama|mistral|deepseek|qwen|gemma",
          "coding": r"code|coding|copilot|cursor|codex|developer|sdk|cli", "rag": r"\brag\b|retrieval|embedding|vector",
          "media": r"image|video|voice|speech|audio|diffusion|tts", "research": r"arxiv|paper|benchmark|eval",
          "local": r"local|on.device|ollama|llama\.cpp|inference", "learn": r"tutorial|guide|how to|course|cookbook|prompt"}


def topics_of(text):
    t = C.fold(text)
    return [k for k, rx in TOPICS.items() if re.search(rx, t)][:4]


def channel_ids():
    d = C.load(os.path.join(C.REPO, "config", "channels.json"), {"channels": []})
    return [c["id"] for c in d["channels"]]


def channels_for(fit, langs, chans):
    """Global AI topics with some topic fit suit every channel; a local-language source only suits that channel."""
    local = [c for c in chans if c in langs and c != "en"]
    if local and "en" not in langs:
        return local
    return list(chans) if fit >= 0.3 else []


def total(parts, n_channels, n_all):
    reach = n_channels / n_all if n_all else 0
    return int(round(100 * (0.25 * parts["fresh"] + 0.30 * parts["heat"] + 0.20 * parts["trust"] + 0.15 * parts["fit"] + 0.10 * reach)))


def story_rows(stories, items_by_id, sources_cat, chans):
    out = []
    for s in stories:
        if s["priority"] == "skip":
            continue
        its = [items_by_id[i] for i in s["items"] if i in items_by_id]
        if not its:
            continue
        cats = {i.get("category") for i in its}
        kind = "research" if cats <= {"research"} else "community" if cats <= {"community"} else "news"
        comp = s["components"]
        parts = {"fresh": comp["freshness"], "heat": round(max(comp["hn"], comp["corroboration"]), 2), "trust": comp["trust"], "fit": comp["fit"]}
        chs = channels_for(comp["fit"], {i.get("lang", "en") for i in its}, chans)
        urls = []
        for u in [s["url"]] + [i["url"] for i in its]:
            if u.startswith("https://") and u not in urls:
                urls.append(u)
        out.append({"id": s["id"], "type": kind, "title": s["title"][:200], "url": s["url"], "orgs": s["orgs"][:5],
                    "published": s["first_published"], "topics": topics_of(s["title"] + " " + " ".join(s.get("fit_hits", []))),
                    "parts": parts, "score": total(parts, len(chs), len(chans)), "channels": chs, "sources": urls[:6],
                    "hn_points": s.get("hn_points", 0), "draftable": len({C.norm_url(i["url"]) for i in its}) >= 2})
    return sorted(out, key=lambda r: (-r["score"], r["id"]))[:MAX_STORIES]


def repo_row(g, prev, chans, now):
    name = g.get("full_name", "")
    desc = g.get("description") or ""          # used for topic tags only, never stored
    if not re.match(r"^[\w.-]+/[\w.-]+$", name) or g.get("fork") or g.get("archived") or SKIP_NAME.search(name + " " + desc):
        return None
    stars = int(g.get("stargazers_count", 0))
    created, pushed = C.parse_ts(g.get("created_at")) or now, C.parse_ts(g.get("pushed_at")) or now
    age = max(1.0, (now - created).total_seconds() / 86400)
    rate, basis = stars / age, "average"
    old = (prev or {}).get("snap")
    if old:
        days = (now - (C.parse_ts(old[0]) or now)).total_seconds() / 86400
        if days >= 0.9:
            rate, basis = max(0.0, (stars - old[1]) / days), "measured"
        elif prev.get("rate_basis") == "measured":
            rate, basis = prev["stars_day"], "measured"
    snap = old if old and (now - (C.parse_ts(old[0]) or now)) < timedelta(days=3) else [C.iso(now), stars]
    idle = (now - pushed).total_seconds() / 86400
    tags = topics_of(name + " " + desc + " " + " ".join(g.get("topics") or []))
    parts = {"fresh": round(0.5 ** (idle / 14), 2), "heat": round(min(1.0, math.log10(1 + rate) / 3), 2),
             "trust": round(min(1.0, math.log10(1 + stars) / 5), 2), "fit": round(min(1.0, 0.25 * len(tags) + (0.25 if g.get("license") else 0)), 2)}
    chs = channels_for(parts["fit"], {"en"}, chans)
    url = "https://github.com/" + name
    return {"id": "g-" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:60], "type": "repo", "title": name, "url": url,
            "orgs": [name.split("/")[0]], "published": g.get("created_at"), "topics": tags, "parts": parts, "score": total(parts, len(chs), len(chans)),
            "channels": chs, "sources": [url, url + "#readme"], "stars": stars, "stars_day": round(rate, 1), "rate_basis": basis, "snap": snap,
            "language": g.get("language"), "license": ((g.get("license") or {}).get("spdx_id")), "draftable": True}


def queries(now):
    d = lambda n: (now - timedelta(days=n)).strftime("%Y-%m-%d")
    return ["topic:llm stars:>5000 pushed:>%s" % d(30), "topic:ai-agents stars:>2000 pushed:>%s" % d(30),
            "topic:mcp stars:>1000 pushed:>%s" % d(30), "topic:llm created:>%s stars:>200" % d(60),
            "topic:ai-agents created:>%s stars:>200" % d(60), "topic:generative-ai created:>%s stars:>200" % d(90)]


def gh_search(q):
    url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode({"q": q, "sort": "stars", "order": "desc", "per_page": 20})
    h = {"User-Agent": C.UA, "Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        h["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    for attempt in (1, 2, 3):                # large answers are sometimes cut off mid-read
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=25) as r:
                return json.load(r).get("items", [])
        except urllib.error.HTTPError:
            raise
        except Exception:
            if attempt == 3:
                raise
            time.sleep(3 * attempt)


def fetch_repos(old_rows, chans, now, search=gh_search, gap=2.5):
    prev = {r["title"]: r for r in old_rows}
    rows, errors = {}, []
    for i, q in enumerate(queries(now)):
        if i:
            time.sleep(gap)
        try:
            for g in search(q):
                r = repo_row(g, prev.get(g.get("full_name")), chans, now)
                if r:
                    rows[r["title"]] = r
        except Exception as e:                      # rate limit / network: keep what we had
            errors.append(str(e)[:100])
    return sorted(rows.values(), key=lambda r: (-r["score"], r["title"]))[:MAX_REPOS], errors


def run(force=False, data=None, search=gh_search, now=None, gap=2.5):
    data, now = data or C.DATA, now or C.now()
    path = os.path.join(data, "radar.json")
    old = C.load(path, {}) or {}
    chans = channel_ids()
    items = {i["id"]: i for i in C.load(os.path.join(data, "items.json"), {"items": []})["items"]}
    stories = C.load(os.path.join(data, "stories.json"), {"stories": []})["stories"]
    old_repos = [r for r in old.get("items", []) if r["type"] == "repo"]
    last = C.parse_ts(old.get("repos_at"))
    repos, repos_at, errors = old_repos, old.get("repos_at"), old.get("errors", [])
    if force or not last or now - last >= timedelta(hours=REPO_EVERY_H):
        got, errors = fetch_repos(old_repos, chans, now, search, gap)
        if got:
            repos, repos_at = got, C.iso(now)
    out = {"schema": 1, "channels": chans, "draft_langs": C.LANGS, "repos_at": repos_at, "errors": errors,
           "items": story_rows(stories, items, None, chans) + repos}
    C.save_if_changed(path, out)
    return out


def story_for(sid, data=None):
    """(story, items) for a repo row so the normal drafter + gates can handle it; None if unknown."""
    data = data or C.DATA
    r = next((x for x in (C.load(os.path.join(data, "radar.json"), {}) or {}).get("items", []) if x["id"] == sid and x["type"] == "repo"), None)
    if not r:
        return None
    story = {"id": sid, "title": r["title"], "url": r["url"], "score": r["score"], "priority": "normal", "breaking": False}
    note = "GitHub repository %s: %s stars, language %s, license %s." % (r["title"], r["stars"], r.get("language") or "unknown", r.get("license") or "not stated")
    its = [{"id": "%s-%d" % (sid, n), "source": "github", "org": r["orgs"][0], "category": "release_notes", "lang": "en", "title": r["title"], "url": u,
            "summary": note, "published": r["published"], "first_seen": r["published"]} for n, u in enumerate(r["sources"])]
    return story, its


def selftest():
    import tempfile, shutil
    d = tempfile.mkdtemp()
    now = C.parse_ts("2026-12-04T12:00:00Z")
    C.save_if_changed(os.path.join(d, "items.json"), {"items": [{"id": "a", "url": "https://x.example/a", "category": "official_blog", "lang": "en", "summary": "SECRET FEED TEXT"}]})
    C.save_if_changed(os.path.join(d, "stories.json"), {"stories": [{"id": "s-1", "title": "New agent model", "url": "https://x.example/a", "items": ["a"], "priority": "normal",
        "orgs": ["x"], "first_published": "2026-12-04T10:00:00Z", "fit_hits": ["agent"], "components": {"freshness": 1, "hn": 0, "corroboration": 0, "trust": 0.9, "fit": 0.6}}]})
    g = {"full_name": "acme/agent-kit", "description": "PRIVATE DESCRIPTION llm agent", "stargazers_count": 3000, "created_at": "2026-11-04T12:00:00Z",
         "pushed_at": "2026-12-04T00:00:00Z", "language": "Python", "license": {"spdx_id": "MIT"}}
    bad = dict(g, full_name="x/llm-crack")
    out = run(data=d, search=lambda q: [g, bad], now=now, gap=0)
    rows = {r["id"]: r for r in out["items"]}
    assert set(rows) == {"s-1", "g-acme-agent-kit"}, rows
    raw = open(os.path.join(d, "radar.json")).read()
    assert "SECRET FEED" not in raw and "PRIVATE DESCRIPTION" not in raw
    rp = rows["g-acme-agent-kit"]
    assert rp["stars_day"] == 100.0 and rp["rate_basis"] == "average" and 0 < rp["score"] <= 100 and rp["channels"]
    assert rows["s-1"]["draftable"] is False                       # one source => the content standard blocks drafting
    later = run(data=d, search=lambda q: [dict(g, stargazers_count=3500)], now=now + timedelta(days=2), gap=0)
    rp = [r for r in later["items"] if r["type"] == "repo"][0]
    assert rp["rate_basis"] == "measured" and rp["stars_day"] == 250.0, rp
    def boom(q): raise OSError("rate limited")
    kept = run(force=True, data=d, search=boom, now=now + timedelta(days=3), gap=0)
    assert [r for r in kept["items"] if r["type"] == "repo"] and kept["errors"]
    st, its = story_for("g-acme-agent-kit", d)
    assert st["url"].startswith("https://github.com/") and len({i["url"] for i in its}) == 2 and story_for("nope", d) is None
    assert channels_for(0.9, {"vi"}, ["en", "vi"]) == ["vi"] and channels_for(0.1, {"en"}, ["en"]) == []
    shutil.rmtree(d)
    print("radar selftest OK")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        o = run(force="--force" in sys.argv)
        print("radar: %d rows (%d repos), errors=%d" % (len(o["items"]), sum(r["type"] == "repo" for r in o["items"]), len(o["errors"])))
