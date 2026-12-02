#!/usr/bin/env python3
"""Keyword/tag engine. Free signals only: Google/YouTube autosuggest, Google Trends RSS, Hacker News title.
Offline-safe: without network it still returns entity-based keywords. All HTTP is cached (24h) and rate limited (>=1.2 s/host).
Usage: python3 keywords.py <story_id> | python3 keywords.py --selftest"""
from __future__ import annotations
import json, os, re, sys, time, urllib.parse, xml.etree.ElementTree as ET
import common as C

G = C.load(os.path.join(C.ROOT, "glossary.json"))
SIG_CACHE = os.path.join(C.CACHE, "signals.json")
MIN_GAP = 1.2
_last = [0.0]


class Signals:
    """Cached, rate-limited access to free keyword signals. `fetch(url)->bytes` injectable (tests)."""
    def __init__(self, fetch=None, cache_path=SIG_CACHE, ttl=86400, online=True):
        self.fetch, self.path, self.ttl, self.online = fetch, cache_path, ttl, online
        self.cache = C.load(cache_path, {})
        self.dirty = False

    def _get(self, url):
        e = self.cache.get(url)
        if e and time.time() - e["ts"] < self.ttl:
            return e["body"]
        if not self.online:
            return None
        gap = _last[0] + MIN_GAP - time.time()
        if gap > 0 and not self.fetch:
            time.sleep(gap)
        _last[0] = time.time()
        try:
            body = (self.fetch(url) if self.fetch else C.http_get(url, retries=2, timeout=10)[2]).decode("utf-8", "replace")
        except Exception:
            body = None
        if body is not None:
            self.cache[url] = {"ts": time.time(), "body": body[:60000]}
            self.dirty = True
        return body

    def suggest(self, q, lang, yt=False):
        u = "https://suggestqueries.google.com/complete/search?client=firefox&%shl=%s&q=%s" % ("ds=yt&" if yt else "", G["google_hl"][lang], urllib.parse.quote(q))
        b = self._get(u)
        try:
            return [s for s in json.loads(b)[1] if isinstance(s, str)] if b else []
        except (ValueError, IndexError, TypeError):
            return []

    def trends(self, lang):
        b = self._get("https://trends.google.com/trending/rss?geo=" + G["trends_geo"][lang])
        if not b:
            return []
        try:
            return [(el.findtext("title") or "").strip() for el in ET.fromstring(b).iter("item")][:50]
        except ET.ParseError:
            return []

    def save(self):
        if self.dirty:
            os.makedirs(os.path.dirname(self.path), exist_ok=True)
            json.dump(self.cache, open(self.path, "w"))


def extract_entities(text: str, limit=4):
    t = " " + C.fold(text) + " "
    found = []
    for e in sorted(G["entities"], key=len, reverse=True):
        if re.search(r"(?<![a-z0-9])%s(?![a-z0-9])" % re.escape(C.fold(e)), t) and not any(e in f for f in found):
            found.append(e)
    # versioned names: "GPT-6 mini", "Claude 4.5", "Llama 4"
    out = []
    for m in re.finditer(r"\b(GPT|Claude|Gemini|Gemma|Llama|Qwen|Grok|Mistral|DeepSeek|Sonnet|Opus|Haiku|Veo|Sora)[ -]?v?(\d+(?:\.\d+)?)( ?(?:mini|pro|nano|flash|turbo|ultra|large|small))?\b", text):
        out.append(re.sub(r"\s+", " ", m.group(0)).strip())
    for e in found:
        pretty = {"openai": "OpenAI", "chatgpt": "ChatGPT", "gpt": "GPT", "mcp": "MCP", "rag": "RAG", "github": "GitHub", "xai": "xAI", "nvidia": "NVIDIA", "deepmind": "DeepMind", "llama.cpp": "llama.cpp", "elevenlabs": "ElevenLabs"}.get(e, e.title() if " " in e else e.capitalize())
        if not any(C.fold(pretty) in C.fold(o) for o in out):
            out.append(pretty)
    uniq = []
    for o in out:
        if o not in uniq:
            uniq.append(o)
    return uniq[:limit]


def story_text(story, items):
    return " ".join(i["title"] + ". " + i.get("summary", "") for i in items) if items else story["title"]


def build_keywords(story: dict, items: list, lang: str, sig: Signals | None = None):
    """-> {'entities','primary','secondary','sources':{...}}"""
    text = story_text(story, items)
    ents = extract_entities(text)
    if not ents:  # fall back to the title's capitalised words
        ents = [w for w in re.findall(r"\b[A-Z][A-Za-z0-9.+-]{2,}\b", story["title"])][:2]
    prim_e = ents[0] if ents else story["title"][:40]
    suff = G["suffixes"][lang]
    cand = [(prim_e + " " + s) for s in suff[:3]]
    prim = prim_e if len(ents) < 2 else (prim_e + " " + ents[1]) if len(prim_e) + len(ents[1]) < 28 else prim_e
    sec, src = [], {"autosuggest": 0, "yt": 0, "trend": 0}
    toks = {w for w in C.words(prim_e) if len(w) > 1 and not w.isdigit()}
    if sig:
        for q in [prim_e] + cand[:2]:
            for s in sig.suggest(q, lang)[:6]:
                if toks & set(C.words(s)) and s.lower() != prim_e.lower() and s not in sec:
                    sec.append(s); src["autosuggest"] += 1
        for s in sig.suggest(prim_e, lang, yt=True)[:6]:
            if toks & set(C.words(s)) and s not in sec:
                sec.append(s); src["yt"] += 1
        tl = [C.fold(x) for x in sig.trends(lang)]
        src["trend"] = sum(1 for x in tl if toks & set(C.words(x)))   # only a boost signal, never a source of tags
    for c in cand + ents[1:]:
        if c not in sec and c != prim:
            sec.append(c)
    return {"entities": ents, "primary": prim, "secondary": sec[:10], "signals": src}


def story_vocab(story, items, lang):
    toks = set(C.words(story_text(story, items))) | {C.fold(w) for g in G["generic_tags"][lang] for w in [g]}
    return toks


def validate_tags(tags, vocab_tokens, lang, max_chars=450, max_each=30):
    """Keep only tags grounded in the story (share a content token) or from the generic allowlist; drop clickbait. -> (ok, rejected)"""
    generic = {C.fold(g) for g in G["generic_tags"][lang]}
    stop = set(G["stopwords"][lang])
    bad = [C.fold(b) for b in G["clickbait"][lang] + G["clickbait"]["en"]]
    ok, rej, total = [], [], 0
    for t in tags:
        t = re.sub(r"\s+", " ", str(t).strip().strip("#"))
        f = C.fold(t)
        if not t or len(t) > max_each or f in {C.fold(x) for x in ok}:
            rej.append((t, "empty/long/dup")); continue
        if any(b in f for b in bad):
            rej.append((t, "clickbait")); continue
        content = {w for w in C.words(t) if w not in stop and len(w) > 1}
        if f not in generic and not (content & vocab_tokens):
            rej.append((t, "not in story")); continue
        if total + len(t) + 1 > max_chars:
            rej.append((t, "budget")); continue
        ok.append(t); total += len(t) + 1
    return ok, rej


def hashtag(s: str) -> str:
    parts = re.findall(r"[^\W_]+", s, re.U)
    return "#" + "".join(p[:1].upper() + p[1:] for p in parts) if parts else ""


def build_meta(story, items, lang, sig=None):
    """Deterministic metadata skeleton (a drafter may override title/description text; validate_meta checks the result)."""
    kw = build_keywords(story, items, lang, sig)
    E = kw["primary"]
    vocab = story_vocab(story, items, lang)
    tags, rej = validate_tags([E] + kw["entities"][1:] + kw["secondary"] + G["generic_tags"][lang][:6], vocab, lang)
    base = [hashtag(kw["entities"][0]) if kw["entities"] else "", hashtag(G["generic_tags"][lang][0]), hashtag(G["generic_tags"][lang][2] if len(G["generic_tags"][lang]) > 2 else "")]
    yt_h = [h for h in dict.fromkeys(base) if h][:3]
    fb_h = list(dict.fromkeys(yt_h + [hashtag(t) for t in tags[1:6] if " " not in t]))[:5]
    title = G["title_templates"][lang].format(E=E)
    return {"keywords": kw, "tags": tags, "rejected_tags": rej,
            "seo": {"title": title[:60].rstrip(), "meta": ""},
            "youtube": {"title": title[:95], "hashtags": yt_h, "tags": tags},
            "facebook": {"hashtags": fb_h}, "shorts_hashtags": yt_h[:2] + ["#Shorts"]}


def validate_meta(m: dict, lang: str, vocab) -> list:
    """Return list of problems for a drafted metadata block {seo_title, meta_description, yt_title, yt_description, yt_tags, hashtags}."""
    p = []
    if not 20 <= len(m.get("seo_title", "")) <= 62: p.append("seo_title length %d (want 20-62)" % len(m.get("seo_title", "")))
    if not 90 <= len(m.get("meta_description", "")) <= 160: p.append("meta_description length %d (want 90-160)" % len(m.get("meta_description", "")))
    yt = m.get("yt_title", "")
    if not 20 <= len(yt) <= 100: p.append("yt_title length %d (want 20-100)" % len(yt))
    for fld in ("seo_title", "yt_title", "meta_description"):
        for b in G["clickbait"][lang] + G["clickbait"]["en"]:
            if C.fold(b) in C.fold(m.get(fld, "")): p.append("clickbait in %s: %r" % (fld, b))
    if len(m.get("yt_description", "")) > 4900: p.append("yt_description too long")
    ok, rej = validate_tags(m.get("yt_tags", []), vocab, lang)
    p += ["tag rejected %r (%s)" % r for r in rej]
    h = m.get("hashtags", [])
    if not 1 <= len(h) <= 3 or any(not re.match(r"^#[^\W_]+$", x, re.U) for x in h): p.append("hashtags must be 1-3 like #Word")
    return p


def selftest():
    items = [{"title": "OpenAI introduces GPT-6 mini with 1M context window", "summary": "A new model for developers via the API."}]
    story = {"title": items[0]["title"]}
    fake = {}
    def fetch(url):
        if "ds=yt" in url: return json.dumps(["gpt-6", ["gpt-6 mini review", "cooking pasta"]]).encode()
        if "suggestqueries" in url: return json.dumps(["x", ["gpt-6 mini api", "gpt-6 mini free", "weather today"]]).encode()
        if "trends" in url: return b"<rss><channel><item><title>GPT-6</title></item><item><title>football score</title></item></channel></rss>"
        raise OSError
    import tempfile
    sig = Signals(fetch=fetch, cache_path=os.path.join(tempfile.mkdtemp(), "s.json"))
    ents = extract_entities(story_text(story, items))
    assert "GPT-6 mini" in ents and "OpenAI" in ents, ents
    for lang in C.LANGS:
        m = build_meta(story, items, lang, sig)
        assert m["tags"] and all(len(t) <= 30 for t in m["tags"]), (lang, m["tags"])
        assert "weather today" not in m["tags"] and "cooking pasta" not in m["tags"], "unrelated suggestions must be filtered"
        assert len(m["youtube"]["hashtags"]) <= 3 and "#Shorts" in m["shorts_hashtags"]
    assert build_meta(story, items, "en", sig)["keywords"]["signals"]["trend"] == 1
    off = build_meta(story, items, "vi", Signals(online=False, cache_path=os.path.join(tempfile.mkdtemp(), "x.json")))
    assert off["keywords"]["primary"] and off["tags"], "works offline"
    vocab = story_vocab(story, items, "en")
    ok, rej = validate_tags(["GPT-6 mini", "Kardashian drama", "SHOCKING gpt-6 secret", "tutorial", "open source"], vocab, "en")
    assert ok == ["GPT-6 mini", "tutorial", "open source"] and len(rej) == 2, (ok, rej)
    good = {"seo_title": "GPT-6 mini: what is new and how to try it", "meta_description": "OpenAI released GPT-6 mini with a 1M token context window. Here is what changed, who it is for and how to test it today.",
            "yt_title": "GPT-6 mini explained: what's new + how to try it", "yt_tags": ["GPT-6 mini", "OpenAI"], "hashtags": ["#GPT6mini", "#AI"]}
    assert validate_meta(good, "en", vocab) == [], validate_meta(good, "en", vocab)
    assert validate_meta({**good, "yt_title": "SHOCKING: AI changes everything!!!"}, "en", vocab)
    print("keywords selftest OK")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        sid = sys.argv[1]
        stories = C.load(os.path.join(C.DATA, "stories.json"), {"stories": []})["stories"]
        st = next(s for s in stories if s["id"] == sid)
        items = {i["id"]: i for i in C.load(os.path.join(C.DATA, "items.json"))["items"]}
        sig = Signals()
        print(json.dumps(build_meta(st, [items[i] for i in st["items"] if i in items], "en", sig), ensure_ascii=False, indent=1)); sig.save()
