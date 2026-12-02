#!/usr/bin/env python3
"""Cluster items about the same story. URL normalisation + title similarity (token Jaccard + difflib) + shared rare tokens.
data/items.json -> data/clusters.json   (stable story ids: a cluster inherits the id of an earlier cluster it overlaps).
Usage: python3 dedupe.py | python3 dedupe.py --selftest"""
from __future__ import annotations
import difflib, os, re, sys
import common as C

STOP = set("a an the of to in on for and or with by from at is are be new now how what why this that its it as your you our we us can will just more about into over after first launches launch announces announce introducing introduces releases released release available rolls out ai".split())
THRESH = 0.62


def title_tokens(t: str):
    return {w for w in C.words(t) if w not in STOP and len(w) > 1}


def sim(a: dict, b: dict) -> float:
    if C.norm_url(a["url"]) == C.norm_url(b["url"]):
        return 1.0
    ta, tb = a.get("_t") or title_tokens(a["title"]), b.get("_t") or title_tokens(b["title"])
    if not ta or not tb:
        return 0.0
    inter = ta & tb
    jac = len(inter) / len(ta | tb)
    cont = len(inter) / min(len(ta), len(tb))          # containment: short title inside a long one
    seq = difflib.SequenceMatcher(None, C.fold(a["title"]), C.fold(b["title"])).ratio()
    # require at least 2 shared meaningful tokens unless titles are near-identical
    if len(inter) < 2 and seq < 0.85:
        return 0.0
    s = max(jac * 1.15, cont * 0.8, seq * 0.9)
    # release-note feeds with generic titles ("v1.2") must not merge by title
    if len(ta) < 2 or len(tb) < 2:
        s = min(s, 0.5)
    return min(s, 0.99)


def cluster(items: list, prev_map: dict | None = None, threshold=THRESH) -> list:
    prev_map = prev_map or {}
    for it in items:
        it["_t"] = title_tokens(it["title"])
    parent = list(range(len(items)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    # cheap blocking: only compare items sharing a token or with the same url
    idx = {}
    for i, it in enumerate(items):
        for w in it["_t"]:
            idx.setdefault(w, []).append(i)
    seen = set()
    for w, ids in idx.items():
        if len(ids) > 60:
            continue
        for x in range(len(ids)):
            for y in range(x + 1, len(ids)):
                p = (ids[x], ids[y])
                if p in seen:
                    continue
                seen.add(p)
                a, b = items[p[0]], items[p[1]]
                if a["source"] == b["source"] and C.norm_url(a["url"]) != C.norm_url(b["url"]) and sim(a, b) < 0.9:
                    continue   # same feed rarely lists the same story twice
                if sim(a, b) >= threshold:
                    parent[find(p[0])] = find(p[1])
    groups = {}
    for i, it in enumerate(items):
        groups.setdefault(find(i), []).append(it)
    out = []
    for g in groups.values():
        g.sort(key=lambda x: (x.get("published") or x["first_seen"], x["id"]))
        prior = sorted({prev_map[m["id"]] for m in g if m["id"] in prev_map})
        sid = prior[0] if prior else "s-" + C.sha(C.norm_url(g[0]["url"]), 10)
        # representative: most trusted primary source if available, else earliest
        prim = [m for m in g if m["category"] in ("official_blog", "release_notes", "research")]
        rep = (prim or g)[0]
        out.append({"id": sid, "title": rep["title"], "url": rep["url"], "items": [m["id"] for m in g],
                    "sources": sorted({m["source"] for m in g}), "orgs": sorted({m["org"] for m in g}),
                    "domains": sorted({C.domain(m["url"]) for m in g}), "size": len(g),
                    "first_published": g[0].get("published") or g[0]["first_seen"],
                    "last_seen": max(m["first_seen"] for m in g)})
    for it in items:
        it.pop("_t", None)
    out.sort(key=lambda c: (c["first_published"], c["id"]), reverse=True)
    return out


def run(items_path=None, out_path=None):
    items = C.load(items_path or os.path.join(C.DATA, "items.json"), {"items": []})["items"]
    outp = out_path or os.path.join(C.DATA, "clusters.json")
    prev = C.load(outp, {"clusters": []})["clusters"]
    prev_map = {iid: c["id"] for c in prev for iid in c["items"]}
    cl = cluster(items, prev_map)
    return cl, C.save_if_changed(outp, {"clusters": cl})


def selftest():
    mk = lambda i, src, org, cat, t, u: {"id": i, "source": src, "org": org, "category": cat, "title": t, "url": u, "first_seen": "2026-12-01T12:00:00Z", "published": "2026-12-01T10:00:00Z"}
    items = [
        mk("1", "openai-news", "openai", "official_blog", "Introducing GPT-6 mini with 1M context window", "https://openai.com/news/gpt-6-mini"),
        mk("2", "hn-top", "hackernews", "community", "OpenAI introduces GPT-6 mini, 1M context window", "https://openai.com/news/gpt-6-mini/?utm_source=hn"),
        mk("3", "verge-ai", "theverge", "media", "OpenAI launches GPT-6 mini with a million-token context window", "https://www.theverge.com/ai/gpt-6-mini"),
        mk("4", "claude-code", "anthropic", "release_notes", "v2.1.0", "https://github.com/anthropics/claude-code/releases/tag/v2.1.0"),
        mk("5", "ollama", "ollama", "release_notes", "v2.1.0", "https://github.com/ollama/ollama/releases/tag/v2.1.0"),
        mk("6", "hf-blog", "huggingface", "official_blog", "Fine-tuning small vision models at home", "https://huggingface.co/blog/ft-vision"),
    ]
    cl = cluster(items)
    by = {tuple(sorted(c["items"])): c for c in cl}
    assert ("1", "2", "3") in by, [c["items"] for c in cl]
    assert ("4",) in by and ("5",) in by, "generic version titles must not merge"
    assert by[("1", "2", "3")]["url"].endswith("gpt-6-mini") and by[("1", "2", "3")]["size"] == 3
    c2 = cluster(items + [mk("7", "ars-ai", "arstechnica", "media", "GPT-6 mini arrives with 1M token context", "https://arstechnica.com/x")], {"1": by[("1", "2", "3")]["id"]})
    assert any(c["id"] == by[("1", "2", "3")]["id"] and c["size"] >= 3 for c in c2), "stable id on re-cluster"
    print("dedupe selftest OK")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        cl, ch = run(); print(len(cl), "clusters", "(changed)" if ch else "(unchanged)")
