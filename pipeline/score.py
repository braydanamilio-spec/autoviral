#!/usr/bin/env python3
"""Score clusters -> data/stories.json (freshness, corroboration, HN, trust, topic fit -> 0-100 + 'breaking' flag).
Usage: python3 score.py [--now ISO] | python3 score.py --selftest"""
from __future__ import annotations
import math, os, sys
from datetime import timedelta
import common as C

COMMUNITY = {"community"}


def fit_score(text: str, topics: dict):
    t = " " + C.fold(text) + " "
    s, hits = 0.0, []
    for k, w in {**topics["positive"], **topics["negative"]}.items():
        if C.fold(k) in t:
            s += w; hits.append(k)
    return max(0.0, min(1.0, s / 6.0)), hits


def score_cluster(cl: dict, items_by_id: dict, trust: dict, cfg: dict, now):
    sc = cfg["scoring"]; W = sc["weights"]
    its = [items_by_id[i] for i in cl["items"] if i in items_by_id]
    if not its:
        return None
    pub = C.parse_ts(cl["first_published"]) or now
    age_h = max(0.0, (now - pub).total_seconds() / 3600)
    fresh = 0.5 ** (age_h / sc["half_life_hours"])
    fresh = round(fresh * 12) / 12            # coarse buckets => stable JSON between runs
    orgs = {}
    for it in its:
        w = 0.5 if it["category"] in COMMUNITY else 1.0
        orgs[it["org"]] = max(orgs.get(it["org"], 0), w)
    n_eff = sum(orgs.values())
    corro = min(1.0, max(0.0, (n_eff - 1) / 2.5))
    pts = max([it.get("hn", {}).get("points", 0) for it in its] + [0])
    com = max([it.get("hn", {}).get("comments", 0) for it in its] + [0])
    hn = min(1.0, math.log10(pts + 1 + com / 4) / math.log10(500)) if pts else 0.0
    tr = max(trust.get(it["source"], 0.3) for it in its)
    text = " ".join(it["title"] + " " + it.get("summary", "") for it in its)
    fit, hits = fit_score(text, cfg["topics"])
    bad = any(C.fold(b) in C.fold(text) for b in cfg["bad_topic_words"])
    raw = W["freshness"] * fresh + W["corroboration"] * corro + W["hn"] * hn + W["trust"] * tr + W["fit"] * fit
    score = raw * 100
    only_research = all(it["category"] == "research" for it in its)
    if only_research and pts < 50 and fit < 0.5:
        score *= 0.5
    if fit == 0 and not hits:
        score *= 0.8
    score = int(round(score))
    official = any(it["category"] in ("official_blog", "release_notes") and trust.get(it["source"], 0) >= sc["breaking"]["official_trust"] for it in its)
    b = sc["breaking"]
    breaking = (not bad and age_h <= b["max_age_hours"] and score >= b["min_score"] and
                ((official and fit >= 0.5) or pts >= b["hn_points"] or n_eff >= b["min_orgs"] + 0.5))
    prio = "skip" if (bad or score < sc["min_score_to_draft"]) else ("breaking" if breaking else "normal")
    return {"id": cl["id"], "title": cl["title"], "url": cl["url"], "score": score, "breaking": breaking, "priority": prio,
            "age_hours": round(age_h, 1), "orgs": sorted(orgs), "n_sources": len(cl["sources"]), "hn_points": pts,
            "components": {"freshness": round(fresh, 2), "corroboration": round(corro, 2), "hn": round(hn, 2), "trust": round(tr, 2), "fit": round(fit, 2)},
            "fit_hits": hits[:8], "first_published": cl["first_published"], "items": cl["items"], "sources": cl["sources"]}


def run(now=None, out_path=None):
    now = now or C.now()
    cfg = C.load(os.path.join(C.ROOT, "config.json"))
    trust = {s["id"]: s["trust"] for s in C.load(os.path.join(C.ROOT, "sources.json"))["sources"]}
    items = {i["id"]: i for i in C.load(os.path.join(C.DATA, "items.json"), {"items": []})["items"]}
    cls = C.load(os.path.join(C.DATA, "clusters.json"), {"clusters": []})["clusters"]
    stories = [s for s in (score_cluster(c, items, trust, cfg, now) for c in cls) if s]
    stories = [s for s in stories if s["priority"] != "skip" or s["score"] >= 35]
    stories.sort(key=lambda s: (-s["score"], s["id"]))
    stories = stories[:60]
    outp = out_path or os.path.join(C.DATA, "stories.json")
    return stories, C.save_if_changed(outp, {"stories": stories})


def selftest():
    cfg = C.load(os.path.join(C.ROOT, "config.json"))
    now = C.parse_ts("2026-12-01T14:00:00Z")
    trust = {"openai-news": 0.95, "hn-top": 0.6, "verge-ai": 0.6, "arxiv-cs-ai": 0.35, "reddit-artificial": 0.4}
    mk = lambda i, src, org, cat, t, pub, hn=None, summ="": {"id": i, "source": src, "org": org, "category": cat, "title": t, "summary": summ, "published": pub, "first_seen": pub, **({"hn": hn} if hn else {})}
    items = {x["id"]: x for x in [
        mk("a", "openai-news", "openai", "official_blog", "Introducing GPT-6 mini: new model, 1M context window, API available", "2026-12-01T12:00:00Z"),
        mk("b", "hn-top", "hackernews", "community", "GPT-6 mini", "2026-12-01T12:30:00Z", {"points": 400, "comments": 250}),
        mk("c", "verge-ai", "theverge", "media", "OpenAI launches GPT-6 mini", "2026-12-01T12:40:00Z"),
        mk("d", "arxiv-cs-ai", "arxiv", "research", "A note on spectral bounds for sparse attention", "2026-12-01T09:00:00Z"),
        mk("e", "reddit-artificial", "reddit", "community", "Bitcoin miners pivot to AI, stock price soars", "2026-12-01T13:00:00Z"),
        mk("f", "openai-news", "openai", "official_blog", "Introducing GPT-5 pro", "2026-11-20T12:00:00Z"),
    ]}
    cl = lambda i, ids, srcs: {"id": i, "title": items[ids[0]]["title"], "url": "https://x/" + i, "items": ids, "sources": srcs, "first_published": min(items[k]["published"] for k in ids)}
    res = {c["id"]: score_cluster(c, items, trust, cfg, now) for c in [
        cl("S1", ["a", "b", "c"], ["openai-news", "hn-top", "verge-ai"]), cl("S2", ["d"], ["arxiv-cs-ai"]),
        cl("S3", ["e"], ["reddit-artificial"]), cl("S4", ["f"], ["openai-news"])]}
    assert res["S1"]["breaking"] and res["S1"]["priority"] == "breaking" and res["S1"]["score"] >= 80, res["S1"]
    assert res["S2"]["priority"] == "skip", res["S2"]
    assert res["S3"]["priority"] == "skip", "crypto/stock topics are skipped"
    assert not res["S4"]["breaking"] and res["S4"]["score"] < res["S1"]["score"], res["S4"]
    again = score_cluster(cl("S1", ["a", "b", "c"], ["openai-news", "hn-top", "verge-ai"]), items, trust, cfg, now)
    assert again == res["S1"], "deterministic"
    print("score selftest OK  (S1=%d, S4=%d)" % (res["S1"]["score"], res["S4"]["score"]))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        now = C.parse_ts(sys.argv[sys.argv.index("--now") + 1]) if "--now" in sys.argv else None
        st, ch = run(now)
        print(len(st), "stories;", sum(s["breaking"] for s in st), "breaking", "(changed)" if ch else "(unchanged)")
