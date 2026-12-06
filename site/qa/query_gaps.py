#!/usr/bin/env python3
"""Content-gap finder from REAL search suggestions (Google autocomplete, public endpoint, no key, no volumes).
Report only. Suggestions are what people type, not how many: never read them as traffic.
For each seed (+ question modifiers) it lists suggestions that no existing article title/tags/anchors covers.
Usage: query_gaps.py <lang> [out.md]   (lang: en | vi)"""
import glob, json, os, re, sys, time, urllib.parse, urllib.request

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
lang = sys.argv[1] if len(sys.argv) > 1 else "en"
out = sys.argv[2] if len(sys.argv) > 2 else None
SEEDS = {
    "en": ["claude code", "claude api", "mcp server", "ai agent", "prompt engineering", "system prompt", "context window", "prompt caching", "rag", "fine tuning",
           "n8n", "ai automation", "chatgpt vs claude", "free ai tools", "ai image generator free", "ai video generator free", "text to speech free", "speech to text free",
           "llm tokens", "ai api cost", "vibe coding", "ai coding assistant", "ai slides", "ai writing detector", "ollama", "local llm", "ai privacy", "ai hallucination"],
    "vi": ["claude code", "claude api", "mcp server", "ai agent", "viết prompt", "system prompt", "cửa sổ ngữ cảnh", "rag", "fine tuning", "n8n", "tự động hóa bằng ai",
           "công cụ ai miễn phí", "tạo ảnh bằng ai miễn phí", "tạo video bằng ai", "chuyển văn bản thành giọng nói", "token là gì", "chi phí api ai", "ai viết code", "llm chạy local", "ai ảo giác"],
}[lang]
MODS = ["", " là gì", " cách", " miễn phí", " lỗi", " so sánh"] if lang == "vi" else ["", " how to", " vs", " free", " error", " not working", " for beginners"]
STOP = set("a an the to of for in on and or is are how what do does can i my with without free use using vs là gì cách và của cho với một các khi".split())


def toks(s):
    return {w for w in re.findall(r"\w+", s.lower()) if w not in STOP and len(w) > 1}


def covered_index():
    docs = []
    for f in glob.glob(os.path.join(R, "site", "content", lang, "articles", "*.md")):
        t = open(f, encoding="utf-8").read().split("---")[1] if open(f, encoding="utf-8").read().startswith("---") else ""
        g = lambda k: (re.search(r"^%s:\s*(.*)$" % k, t, re.M) or [0, ""])[1]
        docs.append((toks(g("title") + " " + g("tags") + " " + g("anchors") + " " + g("tagkeys")), g("title")))
    return docs


def suggest(q):
    u = "https://suggestqueries.google.com/complete/search?client=firefox&hl=%s&q=%s" % (lang, urllib.parse.quote(q))
    try:
        return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=15).read().decode("utf-8", "replace"))[1]
    except Exception:
        return []


docs = covered_index()
seen, gaps = set(), []
for s in SEEDS:
    for m in MODS:
        for q in suggest(s + m):
            if q in seen: continue
            seen.add(q)
            qt = toks(q)
            if not qt: continue
            best = max((len(qt & d[0]) / len(qt), d[1]) for d in docs)
            if best[0] < 0.6: gaps.append((s, q, round(best[0], 2), best[1]))
        time.sleep(0.25)
lines = ["# Query gaps (%s)" % lang, "", "Source: Google autocomplete suggestions for %d seeds x %d modifiers; %d distinct suggestions, %d not covered by any %s article (title/tags/anchors token overlap < 60%%)." % (len(SEEDS), len(MODS), len(seen), len(gaps), lang),
         "Suggestions show what people type, not how often. No traffic is implied.", "", "| seed | suggestion | overlap | nearest article |", "|---|---|---|---|"]
lines += ["| %s | %s | %s | %s |" % g for g in gaps]
txt = "\n".join(lines) + "\n"
print(txt if not out else "%d suggestions, %d gaps -> %s" % (len(seen), len(gaps), out))
if out: open(out, "w", encoding="utf-8").write(txt)
