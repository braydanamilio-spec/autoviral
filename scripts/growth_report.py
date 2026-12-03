#!/usr/bin/env python3
"""Free growth report (stdlib only): SEO scores, content gaps, keyword ideas, traffic -> pipeline/data/metrics/growth.{json,md}.
Free signals only: Google/YouTube autosuggest (pipeline/keywords.py, cached, rate limited). `--offline` skips the network.
Envelope as in docs/METRICS.md; on a signal outage the previous keyword ideas are kept and status = error."""
import argparse, json, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(REPO, "scripts"), os.path.join(REPO, "pipeline")]
import common as C
import keywords as K
import seo_gate as G

OUT = os.path.join(C.DATA, "metrics")
LANGS = ("vi", "en")
SEEDS = {"vi": ["cách dùng ai", "chatgpt cho", "claude code", "token ai", "prompt chatgpt", "n8n", "mcp là gì", "rag là gì", "ai miễn phí", "ai viết", "chi phí api ai", "ai agent"],
         "en": ["how to use ai for", "chatgpt vs", "claude code", "llm tokens", "prompt engineering", "n8n", "mcp server", "rag", "free ai tools", "ai agent", "llm api cost", "context window"]}
# a suggestion must be about our field (autosuggest drifts)
TOPIC = re.compile(r"\b(ai|a\.i|chatgpt|gpt|claude|gemini|llm|prompt|token|mcp|rag|n8n|agent|api)\b", re.I)


G_VI = re.compile("[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]")


def toks(s):
    return {w for w in C.words(s) if len(w) > 1}


def coverage(query, titles):
    """share of the query's words found in the closest article (0..1) and that article's key"""
    q = toks(query)
    best = max(((len(q & t) / max(1, len(q)), k) for k, t in titles), default=(0, None))
    return best


def keyword_ideas(arts, sig):
    ideas, errors = {}, 0
    for lang in LANGS:
        titles = [(a["key"], toks(" ".join([a["meta"].get("title", ""), a["meta"].get("anchors", ""), a["meta"].get("description", ""), a["slug"].replace("-", " ")])))
                  for a in arts if a["lang"] == lang]
        found = {}
        for seed in SEEDS[lang]:
            for yt in (False, True):
                got = sig.suggest(seed, lang, yt=yt)
                errors += not got
                for rank, s in enumerate(got[:10]):
                    s = s.strip().lower()
                    if s == seed or not TOPIC.search(s) or len(s.split()) < 2 or (lang == "en" and (G_VI.search(s) or "là gì" in s or "hướng dẫn" in s)):
                        continue
                    x = found.setdefault(s, {"query": s, "seed": seed, "hits": 0, "weight": 0})
                    x["hits"] += 1
                    x["weight"] += 10 - rank
        for x in found.values():
            cov, key = coverage(x["query"], titles)
            x["coverage"], x["closest"] = round(cov, 2), key
            x["action"] = "new_article" if cov < 0.6 else "improve_existing" if cov < 1 else "covered"
        order = [x for x in found.values() if x["action"] != "covered"]
        ideas[lang] = sorted(order, key=lambda x: (x["action"] != "new_article", -x["weight"], x["query"]))[:30]
    return ideas, errors


def build(offline=False, html=None):
    arts = G.load()
    scores = G.score_all(html)
    prev = C.load(os.path.join(OUT, "growth.json"), {})
    sig = K.Signals(online=not offline)
    ideas, errors = keyword_ideas(arts, sig)
    sig.save()
    now = C.iso(C.now())
    doc = {"schema": 1, "kind": "growth", "generated_at": now, "status": "ok", "last_ok_at": now}
    if not any(ideas.values()):
        doc.update(status="error", reason="keyword signals unavailable", last_ok_at=prev.get("last_ok_at"))
        ideas = prev.get("keywords", {l: [] for l in LANGS})
    today = now[:16]
    live = [s for s in scores if not s["publish_at"] or s["publish_at"] <= today]
    by_lang = {}
    for s in scores:
        b = by_lang.setdefault(s["lang"], {"articles": 0, "scheduled": 0, "avg_score": 0, "below_pass": 0})
        b["articles"] += 1
        b["scheduled"] += s not in live
        b["avg_score"] += s["score"]
        b["below_pass"] += s["score"] < G.PASS
    for b in by_lang.values():
        b["avg_score"] = round(b["avg_score"] / b["articles"], 1)
    have = {}
    for a in arts:
        have.setdefault(a["id"], set()).add(a["lang"])
    gaps = [{"id": i, "have": sorted(l), "missing": [x for x in LANGS if x not in l]} for i, l in sorted(have.items()) if set(LANGS) - l]

    web = C.load(os.path.join(OUT, "web.json"), {})
    w28 = web.get("windows", {}).get("28")
    traffic = {"status": web.get("status", "not_connected"), "reason": web.get("reason"), "last_ok_at": web.get("last_ok_at")}
    if w28:
        pages = {p["path"]: p for p in w28.get("pages", [])}
        traffic.update(views_28d=w28.get("views"), visits_28d=w28.get("visits"), top_pages=w28.get("pages", [])[:10])
        for s in scores:
            s["views_28d"] = pages.get(s["url"], {}).get("views", 0)
    doc.update(pass_mark=G.PASS, summary={"articles": len(scores), "avg_score": round(sum(s["score"] for s in scores) / len(scores), 1),
                                          "below_pass": sum(s["score"] < G.PASS for s in scores), "by_lang": by_lang},
               traffic=traffic, keywords=ideas, translation_gaps=gaps,
               articles=sorted(({k: s[k] for k in ("key", "url", "title", "publish_at", "score", "fixes", "views_28d") if k in s} for s in scores), key=lambda s: (s["score"], s["key"])))
    return doc


def markdown(d):
    s, t = d["summary"], d["traffic"]
    out = ["# Growth report %s" % d["generated_at"][:10], "",
           "- Articles: %d · average SEO score %s · below %d: %d" % (s["articles"], s["avg_score"], d["pass_mark"], s["below_pass"]),
           "- Traffic (28d): " + ("%s views, %s visits" % (t["views_28d"], t["visits_28d"]) if "views_28d" in t else "not connected (%s)" % t.get("reason")),
           "- Keyword signals: " + (d["status"] if d["status"] == "ok" else "%s (%s)" % (d["status"], d.get("reason"))), ""]
    for lang, ideas in d["keywords"].items():
        out += ["## Keyword ideas (%s)" % lang, "", "| Query | Action | Closest article |", "|---|---|---|"]
        out += ["| %s | %s | %s |" % (i["query"].replace("|", "/"), i["action"], i["closest"] if i["coverage"] >= 0.5 else "-") for i in ideas[:15]] + [""]
    out += ["## Lowest scoring articles", ""]
    out += ["- %d %s: %s" % (a["score"], a["key"], "; ".join(a["fixes"]) or "ok") for a in d["articles"][:10]]
    out += ["", "## Missing vi/en translations: %d" % len(d["translation_gaps"]), ""]
    out += ["- %s (missing %s)" % (g["id"], ", ".join(g["missing"])) for g in d["translation_gaps"][:20]]
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true"); ap.add_argument("--html"); ap.add_argument("--out", default=OUT)
    o = ap.parse_args()
    d = build(o.offline, o.html)
    os.makedirs(o.out, exist_ok=True)
    json.dump(d, open(os.path.join(o.out, "growth.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
    md = markdown(d)
    open(os.path.join(o.out, "growth.md"), "w", encoding="utf-8").write(md)
    print(md)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8").write(md)


if __name__ == "__main__":
    main()
