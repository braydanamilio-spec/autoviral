#!/usr/bin/env python3
"""Trend radar: public signals -> keyword clusters -> scored guide/video ideas (data/trends/*.json) -> briefs for the writers.
Original-content rule: only titles, links and counts are read; nothing from a source is stored as text to reuse. Ideas carry OUR angle templates.
Sources: the news crawl (items.json), the GitHub repo rows of radar.json, extra public RSS/Atom feeds + sitemaps (trend_sources.json,
robots.txt honoured, polite), Hacker News Algolia API, Google autosuggest / Trends RSS (via keywords.py, free, cached). No login, no keys.
Usage: python3 trends.py run [--offline] [--no-net-extra] | python3 trends.py pick ID[,ID] | python3 trends.py --selftest"""
from __future__ import annotations
import json, math, os, re, sys, time, urllib.parse, xml.etree.ElementTree as ET
from datetime import timedelta
import common as C

OUT = os.path.join(C.DATA, "trends")
SRC_CFG = os.path.join(C.ROOT, "trend_sources.json")
SITE_LANGS = ["en", "vi", "pt", "de", "fr", "es", "id", "hi", "ja", "ko", "it", "ru", "tr", "th", "ar"]
CORE_LANGS = ["en", "vi", "pt-BR", "de", "fr"]
HALF_LIFE_H = 36.0
KEEP_DAYS = 30
MIN_IDEAS, MAX_IDEAS = 10, 20
# niche = what AutoViral explains: AI assistants, prompts, tokens/cost, agents/MCP, dev tools, automation, local models
NICHE = [(r"\bclaude\b|\bchatgpt\b|\bgpt[- ]?\d|\bgemini\b|\bopenai\b|\banthropic\b|\bllm\b|\bdeepseek\b|\bqwen\b|\bllama\b|\bmistral\b|\bgrok\b|\bcopilot\b", 0.45),
         (r"\bprompt|\btoken|context window|\bcost\b|pricing|rate limit|free tier|\bfree\b", 0.3),
         (r"\bagent|\bmcp\b|tool use|workflow|automation|\bn8n\b|\bzapier\b|\brag\b|embedding|fine-?tun", 0.35),
         (r"\bcursor\b|\bcodex\b|claude code|\bcli\b|\bsdk\b|\bapi\b|\bide\b|developer|coding|github|\bvscode\b|vibe cod", 0.35),
         (r"\blocal\b|ollama|llama\.cpp|on-device|open[- ]source|open[- ]weight|\bgguf\b", 0.25),
         (r"tutorial|how to|guide|beginner|step[- ]by[- ]step|\btips\b|cheat ?sheet", 0.2)]
GENERIC = set("new now best top use using used make made says say will can how why what when who more most all via vs one two three first just get gets "
              "launch launches launched announces announced introducing release released releases version update updates open model models ai tool tools app apps "
              "company startup week day today year years people users user world big next latest news report reports show shows study paper research code data "
              "built build building add adds added support supports cloud api platform feature features available free paid pro plus agent agents "
              "local developers developer sdk coding workflows workflow should statement joint reports reportedly raise capital hacking".split())
ORGS = {"openai", "google", "anthropic", "nvidia", "amazon", "meta", "microsoft", "apple", "github", "deepmind", "xai", "hugging face", "cloudflare", "vercel", "aws", "azure"}
BAD_ANCHOR = {"large language", "language model", "language models", "open-weight", "open weight", "on-device", "machine learning", "deep learning", "neural network", "github repo", "coding local", "models coding"}
MAX_REPO_IDEAS = 5
SHORT_OK = {"ai", "n8n", "mcp", "rag", "llm", "gpt", "o3", "v0", "gpu", "cli", "sdk", "ide"}
ANGLES = {  # our own framing hypotheses per signal pattern: the author must verify every claim against primary sources (CONTENT-STANDARD.md)
    "release": "What actually changed in {k}, who it affects, and the 3 checks a beginner should run before switching (limits, price, data use)",
    "repo": "Run {k} in 10 minutes: what it does, the one task where it beats the usual way, when NOT to use it, and its licence",
    "debate": "The {k} argument explained: the two positions side by side, then one small test the reader can run to decide for themselves",
    "gap": "{k} - the questions the top guides skip: cost, limits and failure modes, answered with a reproducible example",
    "howto": "{k} from zero: the shortest working path, the 3 mistakes beginners make, and a checklist to confirm it works",
    "default": "{k} in plain words: the one idea behind it, a worked example with real numbers we measured, and when it is not worth it"}
HOOKS = {  # first 3 seconds; {k} = keyword. Plain, concrete, no invented numbers.
    "en": {"release": "{k} just changed. One thing in it affects your bill.", "repo": "This free tool does in 10 minutes what takes an hour.",
           "debate": "Everyone is arguing about {k}. Here is the test that settles it.", "gap": "Every {k} guide skips this part.",
           "howto": "Set up {k} in under 5 minutes. Three mistakes first.", "default": "{k} in plain words. One idea, one example."},
    "vi": {"release": "{k} vừa thay đổi. Có một điểm ảnh hưởng đến chi phí của bạn.", "repo": "Công cụ miễn phí này làm trong 10 phút việc thường mất một giờ.",
           "debate": "Ai cũng đang tranh luận về {k}. Đây là bài thử để phân xử.", "gap": "Mọi hướng dẫn {k} đều bỏ qua phần này.",
           "howto": "Cài {k} dưới 5 phút. Ba lỗi cần tránh trước.", "default": "{k} nói đơn giản: một ý, một ví dụ."}}


# ---------- text ----------
def stop_set(lang):
    g = C.load(os.path.join(C.ROOT, "glossary.json"), {})
    base = {w for w in (g.get("stopwords", {}).get("en") or [])}
    sw = set(base)
    sw |= {w for w in (g.get("stopwords", {}).get(lang) or [])}
    sw |= {"the", "a", "an", "of", "to", "in", "for", "on", "with", "and", "or", "is", "are", "be", "by", "at", "as", "it", "its", "this", "that", "from", "your", "you", "we", "our", "i", "my", "not", "no", "into", "out", "up", "than", "after", "before", "over", "about", "has", "have", "had", "should", "would", "could", "our", "their", "may", "might", "must", "will", "can", "just", "more", "most", "was", "were", "do", "does", "did", "but", "if", "so", "new"}
    return sw


def toks(text):
    return re.findall(r"[A-Za-z0-9À-ɏ][\w.+#À-ɏ-]*", text or "")


def entities(text, ents):
    f = " " + C.fold(text) + " "
    return [e for e in ents if re.search(r"(?<![a-z0-9])" + re.escape(e) + r"(?![a-z0-9])", f)]


def candidates(sig, ents, sw):
    """Anchor candidates of one signal: glossary entities, product-like tokens (GPT-5, n8n, MCP) and 1-2 word RAKE-style runs."""
    text = sig["title"]
    out = {e: 2.0 for e in entities(text, ents) if e not in ORGS}
    run = []
    runs = []
    for w in toks(text):
        lw = C.fold(w)
        if lw in sw or (len(lw) < 3 and lw not in SHORT_OK):
            if run:
                runs.append(run)
            run = []
        else:
            run.append(lw)
    if run:
        runs.append(run)
    for r in runs:
        for n in (1, 2):
            for i in range(len(r) - n + 1):
                ph = " ".join(r[i:i + n])
                if all(x in GENERIC for x in ph.split()) or ph in BAD_ANCHOR or ph in ORGS:
                    continue
                if n == 1 and (ph in GENERIC or ph.isdigit() or (ph not in SHORT_OK and ph not in ents and fit_of(ph) < 0.2)):
                    continue
                if n == 2 and fit_of(ph) < 0.2:
                    continue
                out.setdefault(ph, 1.0 if n == 2 else 0.6)
    return out


def fit_of(text):
    t = C.fold(text)
    return min(1.0, round(sum(w for rx, w in NICHE if re.search(rx, t)), 2))


# ---------- signals ----------
def sig(src, kind, title, url, ts, lang="en", points=0, comments=0, rate=0.0, cat=""):
    title = re.sub(r"\s+", " ", (title or "").strip())[:200]
    return {"id": C.sha(src + "|" + C.norm_url(url or title)), "source": src, "kind": kind, "title": title, "url": url, "published": ts,
            "lang": lang, "points": int(points or 0), "comments": int(comments or 0), "stars_day": float(rate or 0), "category": cat}


def from_items(items):
    out = []
    for i in items:
        hn = i.get("hn") or {}
        kind = {"community": "community", "research": "research"}.get(i.get("category"), "news")
        out.append(sig(i.get("source", "?"), kind, i.get("title"), i.get("url"), i.get("published") or i.get("first_seen"), i.get("lang", "en"),
                       hn.get("points", 0), hn.get("comments", 0), cat=i.get("category", "")))
    return out


def from_radar(radar):
    out = []
    for r in (radar or {}).get("items", []):
        if r.get("type") != "repo":
            continue
        name = r["title"].split("/")[-1].replace("-", " ").replace("_", " ")
        x = sig("github", "repo", name + " " + " ".join(r.get("topics", [])), r["url"], r.get("published"), "en", 0, 0, r.get("stars_day", 0), "repo")
        x["hint"] = name.lower()
        out.append(x)
    return out


def _fetch(url, fetch=None):
    if fetch:
        return fetch(url)
    for attempt in (1, 2, 3):                  # truncated reads (IncompleteRead) and 5xx are transient; 4xx is final
        try:
            return C.http_get(url, retries=2, timeout=20)[2]
        except RuntimeError:
            raise
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 * attempt)


def collect_feeds(cfg, fetch=None, now=None):
    """Extra RSS/Atom feeds + sitemaps from trend_sources.json. Returns (signals, health[]). A failing source never stops the run."""
    import crawl
    now = now or C.now()
    sigs, health = [], []
    hosts = {}
    for s in cfg.get("feeds", []):
        h = {"id": s["id"], "kind": s["kind"], "ok": False, "items": 0}
        try:
            if not fetch:
                if not crawl._robots_ok(s["url"]):
                    raise RuntimeError("robots.txt disallows or unreadable")
                host = urllib.parse.urlsplit(s["url"]).netloc
                gap = hosts.get(host, 0) + 1.5 - time.time()
                if gap > 0:
                    time.sleep(gap)
                hosts[host] = time.time()
            body = _fetch(s["url"], fetch)
            if s["kind"] == "sitemap":
                rows = parse_sitemap(body, now, s.get("days", 14))
            else:
                rows = [(r["title"], r["url"], r["published"]) for r in crawl.parse_feed(body, s)]
            mm = re.compile(s["must_match"], re.I) if s.get("must_match") else None
            n = 0
            for title, url, ts in rows:
                if mm and not mm.search(title):
                    continue
                if ts and (C.parse_ts(ts) or now) < now - timedelta(days=cfg.get("max_age_days", 10)):
                    continue
                sigs.append(sig(s["id"], s.get("role", "media"), title, url, ts, s.get("lang", "en"), cat=s.get("role", "media")))
                n += 1
                if n >= s.get("max_items", 25):
                    break
            h.update(ok=True, items=n)
        except Exception as e:
            h["error"] = str(e)[:90]
        health.append(h)
    return sigs, health


def parse_sitemap(body, now, days):
    """Sitemap -> (title-from-slug, url, lastmod) for recently modified URLs. Reads only <loc>/<lastmod> (never page text)."""
    if b"<!entity" in body[:200000].lower():
        raise ValueError("XML entity declarations rejected")
    root = ET.fromstring(body)
    rows = []
    for u in root.iter():
        if u.tag.rsplit("}", 1)[-1] != "url":
            continue
        loc = lm = ""
        for ch in u:
            k = ch.tag.rsplit("}", 1)[-1]
            if k == "loc":
                loc = (ch.text or "").strip()
            elif k == "lastmod":
                lm = (ch.text or "").strip()
        ts = C.parse_ts(lm)
        slug = urllib.parse.urlsplit(loc).path.rstrip("/").rsplit("/", 1)[-1]
        if loc.startswith("https://") and ts and ts >= now - timedelta(days=days) and len(slug) > 6:
            rows.append((re.sub(r"[-_]+", " ", slug).strip(), loc, C.iso(ts)))
    return sorted(rows, key=lambda r: r[2], reverse=True)


def collect_hn(queries, fetch=None, now=None):
    """Hacker News via the official Algolia API (public, no key): front page + niche queries from the last 3 days."""
    now = now or C.now()
    since = int((now - timedelta(days=3)).timestamp())
    urls = ["https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage=50"]
    urls += ["https://hn.algolia.com/api/v1/search?" + urllib.parse.urlencode({"query": q, "tags": "story", "numericFilters": "created_at_i>%d,points>20" % since, "hitsPerPage": 25}) for q in queries]
    sigs, ok = [], 0
    for u in urls:
        try:
            for h in json.loads(_fetch(u, fetch)).get("hits", []):
                if h.get("title") and (h.get("url") or h.get("objectID")):
                    url = h.get("url") or "https://news.ycombinator.com/item?id=%s" % h["objectID"]
                    sigs.append(sig("hn-algolia", "community", h["title"], url, h.get("created_at"), "en", h.get("points"), h.get("num_comments"), cat="community"))
            ok += 1
        except Exception:
            pass
        if not fetch:
            time.sleep(0.8)
    return sigs, {"id": "hn-algolia", "kind": "api", "ok": ok > 0, "items": len(sigs), "queries": len(urls), "ok_queries": ok}


# ---------- clustering + scoring ----------
def engagement(s):
    return max(min(1.0, math.log10(1 + s["points"]) / 2.7), min(1.0, math.log10(1 + s["comments"]) / 2.5), min(1.0, math.log10(1 + s["stars_day"]) / 3.0))


def fresh(s, now):
    ts = C.parse_ts(s["published"])
    if not ts:
        return 0.3
    return 0.5 ** (max(0.0, (now - ts).total_seconds() / 3600) / HALF_LIFE_H)


def cluster(sigs, now, ents):
    uniq = {}
    for s in sigs:
        uniq.setdefault(C.fold(s["title"])[:90], s)       # same headline syndicated = one signal
    sigs = list(uniq.values())
    sw = {}
    cand = {}
    df = {}
    for s in sigs:
        cs = candidates(s, ents, sw.setdefault(s["lang"], stop_set(s["lang"])))
        cand[s["id"]] = cs
        for p in cs:
            df.setdefault(p, set()).add(s["id"])
    n = max(1, len(sigs))
    ranked = sorted(((p, len(v)) for p, v in df.items() if len(v) >= 2 and len(v) <= max(6, 0.12 * n)),
                    key=lambda x: (-(x[1] * (1.6 if x[0] in ents else 1.0) * (1 + 0.25 * (x[0].count(" ")))), x[0]))
    byid = {s["id"]: s for s in sigs}
    used, clusters = set(), []
    for p, _ in ranked:
        mem = [i for i in df[p] if i not in used]
        if len({byid[i]["source"] for i in mem}) < 2:
            continue
        used.update(mem)
        if all(byid[i]["category"] == "research" for i in mem):      # pure academic chatter is not guide material
            continue
        clusters.append((p, [byid[i] for i in mem]))
    for s in sigs:                                          # a strong lone signal still counts (HN front page, fast-rising repo)
        if s["id"] in used or s["category"] == "research" or engagement(s) < 0.55 or fit_of(s["title"]) < 0.3:
            continue
        cs = sorted(((k, v) for k, v in cand[s["id"]].items() if v >= 2.0 or fit_of(k) >= 0.2 or k in ents), key=lambda x: (-x[1], -fit_of(x[0]), -len(x[0])))
        if s.get("hint") or cs:
            used.add(s["id"])
            clusters.append((s.get("hint") or cs[0][0], [s]))
    return clusters, cand


def our_coverage():
    """Titles/slugs of what we already publish (English articles) -> set of word-sets, to flag topics we already cover."""
    rows = []
    for d in (os.path.join(C.REPO, "site", "content", "en", "articles"),):
        if os.path.isdir(d):
            for f in os.listdir(d):
                if f.endswith(".md"):
                    rows.append(set(re.sub(r"[^a-z0-9]+", " ", f[:-3].lower()).split()))
    return rows


def covered(anchor, rows):
    w = set(re.sub(r"[^a-z0-9]+", " ", C.fold(anchor)).split()) - {"ai"}
    return bool(w) and any(w <= r for r in rows)


def web_pages(web):
    """Pages from metrics/web.json (Cloudflare Web Analytics, optional impressions/clicks if a search source is merged in).
    -> [{path, words, views, impressions, clicks}]. Empty when the metric is not connected: no data means no feedback, never a guess."""
    if not isinstance(web, dict) or web.get("status") != "ok":
        return []
    wins = web.get("windows") or {}
    rows = (wins.get("14") or wins.get("28") or wins.get("90") or {}).get("pages") or []
    out = []
    for r in rows:
        path = str(r.get("path", ""))
        slug = path.rstrip("/").rsplit("/", 1)[-1]
        if len(slug) > 3:
            out.append({"path": path, "words": set(re.sub(r"[^a-z0-9]+", " ", slug.lower()).split()), "views": int(r.get("views") or 0),
                        "impressions": int(r.get("impressions") or 0), "clicks": int(r.get("clicks") or 0)})
    return out


def feedback(anchor, pages):
    """Our own feedback for a keyword: a page already covers it -> update it instead of writing new;
    shown often (>=100 impressions) but CTR < 2 % -> retitle. CTR needs impressions, so it only appears once such data exists."""
    w = set(re.sub(r"[^a-z0-9]+", " ", C.fold(anchor)).split()) - {"ai"}
    hit = [p for p in pages if w and w <= p["words"]]
    if not hit:
        return None
    p = max(hit, key=lambda x: x["views"])
    fb = {"action": "update", "path": p["path"], "views": p["views"]}
    if p["impressions"] >= 100:
        fb["impressions"], fb["ctr"] = p["impressions"], round(p["clicks"] / p["impressions"], 4)
        if fb["ctr"] < 0.02:
            fb["action"] = "retitle"
    return fb


def score_cluster(anchor, members, now, cover, cfg):
    eng = max(engagement(s) for s in members)
    fr = max(fresh(s, now) for s in members)
    recent = sum(1 for s in members if fresh(s, now) >= 0.5 ** (24 / HALF_LIFE_H))
    srcs = {s["source"] for s in members}
    kinds = {s["kind"] for s in members}
    heat = min(1.0, 0.40 * eng + 0.25 * fr + 0.20 * min(1.0, len(srcs) / 5) + 0.15 * min(1.0, recent / 3))
    fit = fit_of(" ".join(s["title"] for s in members) + " " + anchor)
    crowd_srcs = {s["source"] for s in members if s["kind"] in ("competitor", "media", "news")}
    comp = min(1.0, len(crowd_srcs) / 6) * 0.7 + (0.3 if "competitor" in kinds else 0.0)
    ours = covered(anchor, cover)
    opp = 0.35 * heat + 0.30 * fit + 0.20 * (1 - comp) + 0.15 * min(1.0, len(kinds) / 3)
    if ours:
        opp *= 0.6
    return {"heat": round(heat, 2), "fit": round(fit, 2), "competition": round(comp, 2), "breadth": len(srcs), "recent_24h": recent,
            "covered_by_us": ours, "score": int(round(100 * opp))}


def kind_of(members):
    cats = {s["category"] for s in members}
    kinds = {s["kind"] for s in members}
    t = " ".join(s["title"] for s in members).lower()
    if "repo" in kinds:
        return "repo"
    if re.search(r"how to|guide|tutorial|beginner|step[- ]by|tips|cheat", t):
        return "howto"
    if "competitor" in kinds and len({s["source"] for s in members if s["kind"] == "competitor"}) >= 2:
        return "gap"
    if cats & {"official_blog", "release_notes"} or re.search(r"\b(launch|release|introduc|announce|v\d|update)", t):
        return "release"
    if any(s["comments"] >= 150 or s["points"] >= 250 for s in members):
        return "debate"
    return "default"


def cap(k):
    return k if (k.isupper() or any(c.isdigit() for c in k) or k in SHORT_OK) else k.title() if " " not in k else " ".join(w.upper() if w in SHORT_OK else w.capitalize() for w in k.split())


def build_idea(anchor, members, sc, now, sug, trending, fb=None):
    kd = kind_of(members)
    k = cap(anchor)
    youngest = max(members, key=lambda s: fresh(s, now))
    langs = []
    for s in sorted(members, key=lambda s: -fresh(s, now)):
        if s["lang"] != "en" and s["lang"] not in langs:
            langs.append(s["lang"])
    langs = [x for x in langs + trending + ["en", "vi"] if x][:5]
    langs = list(dict.fromkeys(langs))
    short = kd in ("release", "repo", "debate") or sc["recent_24h"] >= 2
    long_ = kd in ("howto", "gap", "default") or sc["breadth"] >= 4
    vt = "both" if short and long_ else "short" if short else "long"
    cnt = {}
    for s in members:
        for w in candidates(s, [], stop_set(s["lang"])):
            if w != anchor and anchor not in w and len(w) > 3 and " " in w and w not in BAD_ANCHOR and not (members[0].get("hint") and len(members) == 1):
                cnt[w] = cnt.get(w, 0) + 1
    sec = [w for w, n in sorted(cnt.items(), key=lambda x: (-x[1], x[0])) if n >= 2 or fit_of(w) >= 0.3]
    secondary = list(dict.fromkeys(sug + sec))[:6]
    title = {"release": "%s: what changed and what to check before you switch", "repo": "%s: a 10-minute hands-on, and when not to use it",
             "debate": "%s explained: the two sides and a test you can run", "gap": "%s: the questions other guides skip",
             "howto": "%s for beginners: the shortest working path", "default": "%s in plain words, with a worked example"}[kd] % k
    return {"id": "t-" + C.sha(anchor, 8), "title": title, "angle": ANGLES[kd].format(k=k), "pattern": kd, "keyword": anchor, "keywords_secondary": secondary,
            "priority_langs": langs, "all_langs": SITE_LANGS, "video": vt, "hook": {l: HOOKS[l][kd].format(k=k) for l in ("en", "vi")},
            "scores": sc, "score": sc["score"], "newest": youngest["published"], "sources_n": len({s["source"] for s in members}),
            "signals": [{"title": s["title"][:140], "url": s["url"], "source": s["source"], "kind": s["kind"], "published": s["published"],
                         "points": s["points"], "lang": s["lang"]} for s in sorted(members, key=lambda s: -fresh(s, now))[:6]],
            "feedback": fb, "status": "new", "note": "Hypothesis for the author: verify every claim against primary sources; signals show topic only, never copy their text."}


def demand(anchors, sigs_api, langs=("en", "vi", "pt-BR", "de", "fr")):
    """Free demand proxy: Google autosuggest completions for the keyword (en) + which country trends lists mention it."""
    sug = {}
    for a in anchors:
        q = a if fit_of(a) >= 0.3 else a + " ai"          # ambiguous words ("local", "sdk") get the AI context
        sug[a] = [x for x in sigs_api.suggest(q, "en") if isinstance(x, str) and x.lower() != a and fit_of(x) >= 0.2][:8]
    trend = {}
    for lg in langs:
        try:
            trend[lg] = [C.fold(x) for x in sigs_api.trends(lg)]
        except Exception:
            trend[lg] = []
    return sug, trend


def run(offline=False, extra=True, data=None, now=None, fetch=None, api=None):
    data = data or OUT
    now = now or C.now()
    os.makedirs(data, exist_ok=True)
    cfg = C.load(SRC_CFG, {"feeds": [], "hn_queries": []})
    ents = C.load(os.path.join(C.ROOT, "glossary.json"), {})["entities"]
    ents = sorted(ents, key=lambda e: -len(e)) if isinstance(ents, list) else sorted(ents)
    items = (C.load(os.path.join(C.DATA, "items.json"), {"items": []}) or {}).get("items", [])
    sigs = from_items(items) + from_radar(C.load(os.path.join(C.DATA, "radar.json"), {}))
    health = [{"id": "news-crawl", "kind": "internal", "ok": bool(items), "items": len(items)}, {"id": "github-repos", "kind": "internal", "ok": True, "items": len(from_radar(C.load(os.path.join(C.DATA, "radar.json"), {})))}]
    if extra and (not offline or fetch):
        f, h = collect_feeds(cfg, fetch, now)
        sigs += f
        health += h
        hs, hh = collect_hn(cfg.get("hn_queries", []), fetch, now)
        sigs += hs
        health.append(hh)
    sigs = [x for x in sigs if fit_of(x["title"]) >= 0.2]        # only signals that sit in our niche are worth clustering
    clusters, _ = cluster(sigs, now, ents)
    cover = our_coverage()
    web = C.load(os.path.join(C.DATA, "metrics", "web.json"), {})
    wpages = web_pages(web)
    scored = []
    for anchor, mem in clusters:
        sc = score_cluster(anchor, mem, now, cover, cfg)
        if sc["fit"] >= 0.25:
            scored.append((sc["score"], anchor, mem, sc))
    scored.sort(key=lambda x: (-x[0], x[1]))
    top = scored[:MAX_IDEAS * 2]
    if offline and not api:
        sug, trend = {a: [] for _, a, _, _ in top}, {}
    else:
        import keywords
        api = api or keywords.Signals(online=True)
        sug, trend = demand([a for _, a, m, _ in top if not (len(m) == 1 and m[0].get("hint"))], api)
        api.save()
    ideas = []
    for _, anchor, mem, sc in top:
        tl = [lg for lg, ts in trend.items() if any(anchor in t for t in ts)]
        sc["trending_in"] = tl
        sc["demand_suggestions"] = len(sug.get(anchor, []))
        if sc["demand_suggestions"] or tl:                  # real search demand nudges the score (max +8)
            sc["score"] = min(100, sc["score"] + min(8, sc["demand_suggestions"]) + 2 * len(tl))
        fb = feedback(anchor, wpages)
        if fb:
            sc["covered_by_us"] = True
            if fb["action"] == "retitle":                     # a quick win: the page is seen but not clicked
                sc["score"] = min(100, sc["score"] + 5)
        ideas.append(build_idea(anchor, mem, sc, now, sug.get(anchor, []), [("pt-BR" if l == "pt-BR" else l) for l in tl], fb))
    ideas.sort(key=lambda i: (-i["score"], i["id"]))
    keep, nrepo = [], 0
    for i in ideas:                          # variety: repos are a minority of the day's ideas
        if i["pattern"] == "repo":
            if nrepo >= MAX_REPO_IDEAS:
                continue
            nrepo += 1
        keep.append(i)
    ideas = keep[:MAX_IDEAS]
    ok = [h for h in health if h["ok"]]
    doc = {"schema": 1, "generated_at": C.iso(now), "signals": len(sigs), "clusters": len(clusters),
           "feedback_status": web.get("status", "missing") if isinstance(web, dict) else "missing", "sources": {"total": len(health), "ok": len(ok), "failed": [{"id": h["id"], "error": h.get("error", "no data")} for h in health if not h["ok"]], "health": health},
           "ideas": ideas, "limits": "Scores are heuristics from public titles/counts; competition and demand are proxies, not search volumes."}
    day = now.strftime("%Y-%m-%d")
    C.save_if_changed(os.path.join(data, "latest.json"), doc)
    C.save_if_changed(os.path.join(data, "ideas-%s.json" % day), {"date": day, "ideas": ideas})
    cutoff = (now - timedelta(days=KEEP_DAYS)).strftime("%Y-%m-%d")
    for f in os.listdir(data):
        m = re.match(r"ideas-(\d{4}-\d\d-\d\d)\.json$", f)
        if m and m.group(1) < cutoff:
            os.remove(os.path.join(data, f))
    return doc


# ---------- queue + briefs ----------
def brief_md(i):
    sig_lines = "\n".join("- %s (%s, %s) <%s>" % (s["title"], s["source"], s["kind"], s["url"]) for s in i["signals"])
    langs = ", ".join(i["priority_langs"])
    return """# Brief: %(title)s
id `%(id)s` · score %(score)s · pattern %(pattern)s · video: %(video)s · picked for the review queue (not published)

## For guides-writer
- **Angle (ours, verify it):** %(angle)s
%(fb)s- **Primary keyword:** `%(keyword)s` · **secondary:** %(sec)s
- **Languages first:** %(langs)s, then the rest of the 15 site languages through the translation pipeline after QA.
- **Must have (docs/CONTENT-STANDARD.md):** new verifiable value, expert layer clearly marked, sourced numbers only, our own example/measurement, no text copied from the signals below.
- **Gates:** QC >= 92 (video), content gates for articles, human/QA gate before anything is public.

## For video-scripts
- **Format:** %(video)s (short = one idea, 20-40 s; long = tutorial chapters, a visual beat every 2-3 s).
- **Hook, first 3 s (EN):** %(hook_en)s
- **Hook, first 3 s (VI):** %(hook_vi)s
- **Pacing/visuals:** real UI or terminal capture, one chart with sourced numbers, karaoke subtitles from real word timing.

## Why now (signals: topic only, links for fact-checking, never copy)
%(sigs)s

_Generated by pipeline/trends.py on the trend-radar workflow. Scores: heat %(heat)s, fit %(fit)s, competition %(comp)s (proxy)._
""" % {"title": i["title"], "id": i["id"], "score": i["score"], "pattern": i["pattern"], "video": i["video"], "angle": i["angle"], "keyword": i["keyword"],
       "fb": fb_line(i), "sec": ", ".join("`%s`" % k for k in i["keywords_secondary"]) or "-", "langs": langs, "hook_en": i["hook"]["en"], "hook_vi": i["hook"]["vi"],
       "sigs": sig_lines, "heat": i["scores"]["heat"], "fit": i["scores"]["fit"], "comp": i["scores"]["competition"]}


def fb_line(i):
    f = i.get("feedback")
    if not f:
        return ""
    if f["action"] == "retitle":
        return "- **Feedback:** `%s` is shown (%s impressions) but CTR is %.1f %% (< 2 %%): rewrite its title/description, do not write a new page.\n" % (f["path"], f["impressions"], 100 * f["ctr"])
    return "- **Feedback:** we already have `%s` (%s views, 14 days): UPDATE it instead of writing a new guide.\n" % (f["path"], f["views"])


def pick(ids, data=None, now=None):
    """Queue chosen ideas for review and write their brief files. Never publishes anything."""
    data = data or OUT
    now = now or C.now()
    pool = {}
    for f in sorted(os.listdir(data)):
        if re.match(r"ideas-.*\.json$", f):
            for i in (C.load(os.path.join(data, f), {}) or {}).get("ideas", []):
                pool[i["id"]] = i
    q = C.load(os.path.join(data, "queue.json"), {"items": []})
    have = {x["id"] for x in q["items"]}
    added, missing = [], []
    os.makedirs(os.path.join(data, "briefs"), exist_ok=True)
    for raw in ids:
        i = re.sub(r"[^a-z0-9-]", "", raw.strip().lower())
        if i in have:
            continue
        if i not in pool:
            missing.append(i)
            continue
        idea = dict(pool[i], status="queued")
        path = "pipeline/data/trends/briefs/%s.md" % i
        with open(os.path.join(data, "briefs", i + ".md"), "w", encoding="utf-8") as fh:
            fh.write(brief_md(idea))
        q["items"].append({"id": i, "title": idea["title"], "keyword": idea["keyword"], "picked_at": C.iso(now), "status": "queued", "brief": path, "idea": idea})
        added.append(i)
    C.save_if_changed(os.path.join(data, "queue.json"), q)
    return added, missing


def selftest():
    import tempfile, shutil
    d = tempfile.mkdtemp()
    now = C.parse_ts("2026-12-06T08:00:00Z")
    rss = lambda items: ("<rss><channel>" + "".join("<item><title>%s</title><link>%s</link><pubDate>Sun, 06 Dec 2026 06:00:00 GMT</pubDate></item>" % x for x in items) + "</channel></rss>").encode()
    sm = ("<urlset xmlns='http://www.sitemaps.org/schemas/sitemap/0.9'><url><loc>https://big.example/blog/claude-code-hooks-guide</loc><lastmod>2026-12-05</lastmod></url>"
          "<url><loc>https://big.example/blog/old-post-about-cats</loc><lastmod>2020-01-01</lastmod></url></urlset>").encode()
    hn = json.dumps({"hits": [{"title": "Claude Code hooks are the missing piece", "url": "https://h.example/1", "points": 300, "num_comments": 200, "created_at": "2026-12-06T05:00:00Z", "objectID": "1"}]}).encode()

    def fetch(u):
        if "hn.algolia" in u:
            return hn
        if u.endswith("sitemap.xml"):
            return sm
        if "a.example" in u:
            return rss([("Claude Code hooks: a beginner guide", "https://a.example/1"), ("Cat pictures weekly", "https://a.example/2")])
        return rss([("Anthropic ships Claude Code hooks update", "https://b.example/1")])
    cfg = {"feeds": [{"id": "a", "url": "https://a.example/rss", "kind": "rss", "role": "competitor"}, {"id": "b", "url": "https://b.example/rss", "kind": "rss", "role": "media"},
                     {"id": "sm", "url": "https://big.example/sitemap.xml", "kind": "sitemap", "role": "competitor"}, {"id": "dead", "url": "https://dead.example/rss", "kind": "rss"}]}
    real_fetch = fetch

    def fetch2(u):
        if "dead.example" in u:
            raise RuntimeError("HTTP 500")
        return real_fetch(u)
    sigs, health = collect_feeds(cfg, fetch2, now)
    assert {h["id"]: h["ok"] for h in health} == {"a": True, "b": True, "sm": True, "dead": False}, health
    assert any(s["title"] == "claude code hooks guide" for s in sigs) and not any("old post" in s["title"] for s in sigs)
    hs, hh = collect_hn(["claude"], fetch2, now)
    assert hh["ok"] and hs
    ents = ["claude code", "claude", "anthropic", "cursor"]
    allsig = sigs + hs
    cl, _ = cluster(allsig, now, ents)
    assert cl and cl[0][0] in ("claude code", "claude code hooks") or any(a == "claude code" for a, _ in cl), [a for a, _ in cl]
    anchor, mem = next((a, m) for a, m in cl if a == "claude code")
    sc = score_cluster(anchor, mem, now, [], {})
    assert 0 < sc["score"] <= 100 and sc["fit"] >= 0.3 and 0 <= sc["competition"] <= 1, sc
    sc2 = score_cluster(anchor, mem, now, [{"claude", "code"}], {})
    assert sc2["covered_by_us"] and sc2["score"] < sc["score"]
    idea = build_idea(anchor, mem, sc, now, ["claude code hooks"], [])
    assert idea["id"].startswith("t-") and idea["video"] in ("short", "long", "both") and idea["hook"]["vi"] and not re.search(r"[{}]", idea["title"] + idea["angle"] + idea["hook"]["en"] + idea["hook"]["vi"])
    assert all(s["url"].startswith("https://") for s in idea["signals"])
    assert fit_of("Cat pictures weekly") == 0 and fit_of("Claude prompt tokens") >= 0.6
    # feedback from web metrics: not connected = none; page match = update; low CTR with enough impressions = retitle
    assert web_pages({"status": "not_connected"}) == [] and feedback("claude code", []) is None
    pg = web_pages({"status": "ok", "windows": {"14": {"pages": [{"path": "/guides/claude-code-hooks/", "views": 40, "impressions": 500, "clicks": 5}, {"path": "/guides/other-thing/", "views": 9}]}}})
    f1 = feedback("claude code", pg)
    assert f1["action"] == "retitle" and f1["ctr"] == 0.01 and feedback("other thing", pg)["action"] == "update" and "ctr" not in feedback("other thing", pg)
    assert feedback("mcp", pg) is None
    pg2 = web_pages({"status": "ok", "windows": {"14": {"pages": [{"path": "/guides/claude-code-hooks/", "views": 40, "impressions": 500, "clicks": 20}]}}})
    assert feedback("claude code", pg2)["action"] == "update"
    idea_fb = build_idea(anchor, mem, sc, now, [], [], f1)
    assert "rewrite its title" in brief_md(idea_fb) and "UPDATE it" in brief_md(dict(idea_fb, feedback=feedback("claude code", pg2)))
    # pick -> queue + brief, idempotent, unknown ids reported, hostile ids sanitised
    C.save_if_changed(os.path.join(d, "ideas-2026-12-06.json"), {"ideas": [idea]})
    a, m = pick([idea["id"], "t-nope", "../../etc"], data=d, now=now)
    assert a == [idea["id"]] and set(m) == {"t-nope", "etc"}, (a, m)
    assert pick([idea["id"]], data=d, now=now)[0] == []
    q = C.load(os.path.join(d, "queue.json"))
    assert q["items"][0]["status"] == "queued" and q["items"][0]["brief"].endswith(idea["id"] + ".md")
    md = open(os.path.join(d, "briefs", idea["id"] + ".md"), encoding="utf-8").read()
    assert "For guides-writer" in md and "For video-scripts" in md and idea["keyword"] in md
    shutil.rmtree(d)
    print("trends selftest OK")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        selftest()
    elif a[:1] == ["pick"]:
        added, missing = pick([x for x in ",".join(a[1:]).split(",") if x.strip()])
        print("queued:", ",".join(added) or "-", "| unknown:", ",".join(missing) or "-")
    elif a[:1] == ["run"] or not a:
        doc = run(offline="--offline" in a, extra="--no-net-extra" not in a)
        print("sources %d/%d ok, signals %d, clusters %d, ideas %d" % (doc["sources"]["ok"], doc["sources"]["total"], doc["signals"], doc["clusters"], len(doc["ideas"])))
    else:
        print(__doc__)
        sys.exit(2)
