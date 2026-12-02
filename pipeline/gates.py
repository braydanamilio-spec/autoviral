#!/usr/bin/env python3
"""Quality gates. run_gates(bundle, story, items, lang, fulltexts) -> {"ok": bool, "checks": {name: {"ok","level","msgs"}}}
Checks: schema (article/short/long), similarity (no copied text), fact_check (claims+URLs+numbers grounded), banned, language_qa, compliance.
Usage: python3 gates.py --selftest"""
from __future__ import annotations
import json, os, re, sys
import common as C
import keywords as K

G = K.G
LIMITS = {"article_words": 700, "short_chars": 350, "long_words": 550}   # tests may lower these
SHORT_T = {"hook": ["lines", "say"], "stamp": ["word", "sub", "say"], "big": ["value", "label", "sub", "say"], "question": ["text", "sub", "say"],
           "checklist": ["title", "items", "show", "sub", "say"], "recap": ["title", "items", "sub", "say"], "next": ["title", "hint", "sub", "say"]}
SHORT_LIM = {"word": 12, "sub": 44, "value": 9, "label": 40, "text": 28, "title": 22, "hint": 34}
LONG_T = {"title": ["lines", "tag", "say"], "stat": ["value", "label", "say"], "flow": ["nodes", "caption", "say"], "points": ["items", "say"],
          "compare": ["left", "right", "say"], "meter": ["label", "pct", "color", "caption", "say"], "quote": ["text", "tag", "say"]}
BANNED = {
 "en": ["guaranteed returns", "buy the stock", "invest in", "financial advice", "miracle", "leaked", "exclusive leak", "secret method", "make money fast", "cure", "diagnos"],
 "vi": ["lợi nhuận đảm bảo", "mua cổ phiếu", "đầu tư vào", "lời khuyên tài chính", "thần kỳ", "bị rò rỉ", "kiếm tiền nhanh", "chữa khỏi"],
 "pt-BR": ["retorno garantido", "compre as ações", "invista em", "aconselhamento financeiro", "milagre", "vazou", "ganhar dinheiro rápido", "cura "],
 "de": ["garantierte rendite", "aktie kaufen", "investiere in", "finanzberatung", "wunder", "geleakt", "schnell geld verdienen", "heilt "],
 "fr": ["rendement garanti", "achetez l'action", "investissez dans", "conseil financier", "miracle", "fuite exclusive", "gagner de l'argent vite", "guérit"]}
SLUR_HINT = re.compile(r"(?i)\b(nazi|kill yourself|racist joke)\b")


def _res(ok, msgs, level="error"):
    return {"ok": bool(ok), "level": level, "msgs": msgs[:12]}


def all_text(b):
    t = [b["article"]["title"], b["article"]["description"], b["article"]["body_md"], b["meta"].get("yt_description", "")]
    t += [s.get("say", "") for s in b["short"]["scenes"]] + [s.get("say", "") for ch in b["long"]["chapters"] for s in ch["scenes"]]
    return "\n".join(t)


def narration(b):
    return [s.get("say", "") for s in b["short"]["scenes"]] + [s.get("say", "") for ch in b["long"]["chapters"] for s in ch["scenes"]]


# ---------------------------------------------------------------- schema
def check_schema(b, lang):
    m = []
    for k in ("claims", "article", "short", "long", "meta"):
        if k not in b: m.append("missing " + k)
    if m: return _res(False, m)
    a = b["article"]
    for k in ("title", "description", "slug", "body_md"):
        if not a.get(k): m.append("article.%s empty" % k)
    if not re.match(r"^[a-z0-9-]{8,80}$", a.get("slug", "")): m.append("article.slug must be ascii kebab-case 8-80 chars")
    if len(a.get("description", "")) > 165: m.append("article.description > 165 chars (build.py warns)")
    wc = len(re.findall(r"\w+", a.get("body_md", ""), re.U))
    if wc < LIMITS["article_words"]: m.append("article body %d words (<%d)" % (wc, LIMITS["article_words"]))
    sec = G["sections"][lang]
    heads = re.findall(r"(?m)^##\s+(.+?)\s*$", a.get("body_md", ""))
    for key in ("new", "why", "deeper", "try", "week", "unknown", "faq", "sources"):
        if sec[key] not in heads: m.append("missing H2 %r" % sec[key])
    s = b["short"]; sc = s.get("scenes", [])
    if not 6 <= len(sc) <= 11: m.append("short: %d scenes (want 6-11)" % len(sc))
    if sc and sc[0].get("v") != "hook": m.append("short: first scene must be hook")
    if sc and sc[-1].get("v") != "next": m.append("short: last scene must be next")
    if len(s.get("steps", [])) != 4: m.append("short: steps must have 4 labels")
    chars = 0
    for i, x in enumerate(sc):
        t = x.get("v")
        if t not in SHORT_T: m.append("short[%d]: unknown template %r" % (i, t)); continue
        for f in SHORT_T[t]:
            if f not in x or x[f] in ("", None, []): m.append("short[%d] %s: missing %s" % (i, t, f))
        for f, lim in SHORT_LIM.items():
            if isinstance(x.get(f), str) and len(x[f]) > lim: m.append("short[%d].%s too long (%d>%d)" % (i, f, len(x[f]), lim))
        if t == "hook" and (len(x.get("lines", [])) != 2 or any(len(l) > 26 for l in x.get("lines", []))): m.append("short[%d] hook needs 2 lines <=26 chars" % i)
        if t in ("checklist", "recap") and not (2 <= len(x.get("items", [])) <= 4 and all(len(l) <= 30 for l in x.get("items", []))): m.append("short[%d] items 2-4, <=30 chars" % i)
        if not 0 <= x.get("step", -1) <= 3: m.append("short[%d].step must be 0-3" % i)
        chars += len(x.get("say", ""))
    if chars > 1100: m.append("short narration %d chars (>1100: too long for ~60 s)" % chars)
    if chars < LIMITS["short_chars"]: m.append("short narration %d chars (<%d)" % (chars, LIMITS["short_chars"]))
    L = b["long"]; chs = L.get("chapters", [])
    if not 4 <= len(chs) <= 7: m.append("long: %d chapters (want 4-7)" % len(chs))
    if chs and not chs[0].get("intro"): m.append("long: first chapter must have intro:true")
    nw = 0
    for ci, ch in enumerate(chs):
        for si, x in enumerate(ch.get("scenes", [])):
            t = x.get("v")
            if t not in LONG_T: m.append("long[%d][%d]: unknown template %r" % (ci, si, t)); continue
            for f in LONG_T[t]:
                if f not in x or x[f] in ("", None, []): m.append("long[%d][%d] %s: missing %s" % (ci, si, t, f))
            if t == "flow" and not 2 <= len(x.get("nodes", [])) <= 5: m.append("long[%d][%d] flow nodes 2-5" % (ci, si))
            if t == "points" and len(x.get("items", [])) > 5: m.append("long[%d][%d] points <=5 items" % (ci, si))
            if len(x.get("say", "")) > 450: m.append("long[%d][%d] say > 450 chars" % (ci, si))
            nw += len(re.findall(r"\w+", x.get("say", ""), re.U))
    if not LIMITS["long_words"] <= nw <= 1200: m.append("long narration %d words (want %d-1200 => ~4-8 min)" % (nw, LIMITS["long_words"]))
    if "thumb" not in L or not all(k in L["thumb"] for k in ("line1", "line2", "badge", "tag")): m.append("long.thumb needs line1,line2,badge,tag")
    return _res(not m, m)


# ---------------------------------------------------------------- similarity
def _ngrams(ws, n):
    return [" ".join(ws[i:i + n]) for i in range(len(ws) - n + 1)]


def check_similarity(texts, source_texts, n=6, max_run=9, max_overlap=0.04):
    """texts: our drafted prose; source_texts: source titles/summaries/full text. Fails on a verbatim run >= max_run words."""
    src = set()
    for s in source_texts:
        src.update(_ngrams(C.words(s), n))
    worst, msgs, hit, tot = 0, [], 0, 0
    for t in texts:
        ws = C.words(t)
        g = _ngrams(ws, n)
        tot += len(g)
        run = best = 0
        for x in g:
            if x in src:
                hit += 1; run += 1; best = max(best, run + n - 1)
            else:
                run = 0
        if best > worst: worst = best
        if best >= max_run: msgs.append("verbatim run of %d words copied from a source: %r..." % (best, " ".join(ws[:8])))
    ov = hit / tot if tot else 0
    if ov > max_overlap: msgs.append("%.1f%% of %d-grams match sources (max %.0f%%)" % (ov * 100, n, max_overlap * 100))
    return _res(not msgs, msgs or ["max verbatim run %d words, overlap %.1f%%" % (worst, ov * 100)])


# ---------------------------------------------------------------- facts
NUM = re.compile(r"\d[\d.,]*\d|\d")


def _nums(t):
    out = set()
    for m in NUM.findall(t):
        d = re.sub(r"[.,]", "", m)
        if len(d) >= 3 or ("." in m or "," in m): out.add(d.lstrip("0") or "0")
        elif int(d) > 12: out.add(d)
    return out


def check_facts(b, story_urls, grounding_texts, by_url=None):
    m = []
    claims = b.get("claims", [])
    if len(claims) < 3: m.append("need >= 3 claims, got %d" % len(claims))
    ids = set()
    allowed = {C.norm_url(u) for u in story_urls}
    for c in claims:
        if not c.get("id") or not c.get("text"): m.append("claim without id/text"); continue
        ids.add(c["id"])
        if C.norm_url(c.get("source_url", "")) not in allowed: m.append("claim %s: source_url not among story sources" % c["id"])
    body = b["article"]["body_md"]
    cited = set(re.findall(r"\[(c\d+)\]", body))
    if cited - ids: m.append("article cites unknown claim ids %s" % sorted(cited - ids))
    if len(cited & ids) < min(3, len(ids)): m.append("article must cite at least 3 distinct claims as [c1]")
    urls = re.findall(r"https?://[^\s)>\]]+", body)
    if not any(C.norm_url(u) in allowed for u in urls): m.append("article Sources section has no story source URL")
    bad = [u for u in urls if C.norm_url(u) not in allowed]
    if bad: m.append("article links to URLs that are not story sources: %s" % bad[:3])
    # grounding = SOURCES ONLY (LLM-written claim text must not ground itself); every claim's numbers must appear in its own source
    have = _nums(" ".join(grounding_texts))
    for c in claims:
        src_txt = (by_url or {}).get(C.norm_url(c.get("source_url", "")))
        pool = _nums(src_txt) if src_txt is not None else have
        bad_n = sorted(n for n in _nums(c.get("text", "")) if n not in pool)
        if bad_n: m.append("claim %s: numbers %s not in its source" % (c.get("id"), bad_n))
    ung = sorted(n for n in _nums(re.sub(r"https?://\S+", "", all_text(b))) if n not in have)
    if ung: m.append("numbers not found in claims/sources (possible invention): %s" % ung[:8])
    return _res(not m, m)


# ---------------------------------------------------------------- banned
def check_banned(b, lang):
    t = C.fold(all_text(b))
    m = ["banned phrase: %r" % w for w in BANNED[lang] + BANNED["en"] if C.fold(w) in t]
    m += ["clickbait phrase: %r" % w for w in G["clickbait"][lang] + G["clickbait"]["en"] if C.fold(w) in t and w != "!!!"]
    if "!!!" in all_text(b): m.append("'!!!' not allowed")
    if SLUR_HINT.search(all_text(b)): m.append("offensive term")
    if re.search(r"(?i)\b(official partner|sponsored by|in partnership with)\b", all_text(b)): m.append("implies partnership/sponsorship")
    return _res(not m, m)


# ---------------------------------------------------------------- language
def _ratio(ws, lang):
    st = {C.fold(x) for x in G["stopwords"][lang]}
    return sum(1 for w in ws if w in st) / max(1, len(ws))


def check_language(b, lang):
    m = []
    prose = b["article"]["body_md"] + " " + " ".join(narration(b))
    ws = C.words(re.sub(r"https?://\S+", "", prose))
    scores = {l: _ratio(ws, l) for l in C.LANGS}
    best = max(scores, key=scores.get)
    if scores[lang] < 0.05 or (best != lang and scores[best] > scores[lang] * 1.5): m.append("text does not look like %s (stopword ratios %s)" % (lang, {k: round(v, 3) for k, v in scores.items()}))
    if lang == "vi":
        dia = sum(1 for ch in prose if ord(ch) > 127 and ch.isalpha()) / max(1, sum(ch.isalpha() for ch in prose))
        if dia < 0.12: m.append("Vietnamese text lacks diacritics (%.2f)" % dia)
    for pat in (r"\{\{", r"\bTODO\b", r"\blorem ipsum\b", r"\[(source|fonte|nguồn|quelle)\]", r"\[fixture\]", r"as an ai language model"):
        if re.search(pat, all_text(b), re.I): m.append("placeholder/leftover matches %s" % pat)
    if re.search(r"(.)\1{5,}", all_text(b)): m.append("repeated characters")
    for s in narration(b):
        if s and not re.search(r"[.!?…。]$", s.strip()): m.append("narration line without final punctuation: %r" % s[-30:]); break
    return _res(not m, m)


# ---------------------------------------------------------------- style (warn only: friendly storytelling voice)
JARGON = {"api", "sdk", "token", "tokens", "inference", "latency", "multimodal", "fine-tuning", "finetuning", "benchmark", "benchmarks", "transformer", "quantization", "parameters", "embedding", "embeddings", "throughput", "orchestration", "paradigm", "architecture", "framework", "llm", "gpu", "mcp", "rag"}


def check_style(b, lang):
    m = []
    for label, txt in (("narration", " ".join(narration(b))), ("article", re.sub(r"(?m)^(#|[-|]).*$|https?://\S+|\[c\d+\]", " ", b["article"]["body_md"]))):
        sents = [x for x in re.split(r"(?<=[.!?…])\s+", txt) if x.strip()]
        lens = [len(re.findall(r"\w+", x, re.U)) for x in sents] or [0]
        avg = sum(lens) / len(lens)
        if avg > (18 if label == "narration" else 22): m.append("%s: average sentence %.0f words (aim <= 15-18, friendly short sentences)" % (label, avg))
        if max(lens) > 32: m.append("%s: a sentence has %d words (split it)" % (label, max(lens)))
        w = C.words(txt)
        j = sum(1 for x in w if x in JARGON)
        if w and j / len(w) * 100 > 2.5: m.append("%s: %d jargon words per 100 (explain with an example or drop)" % (label, round(j / len(w) * 100)))
    nums = {x for x in NUM.findall(" ".join(narration(b))) if len(x) > 1 or int(x) > 10}
    if len(nums) > 3: m.append("narration has %d different numbers (aim: ONE memorable number)" % len(nums))
    return _res(not m, m, "warn")


# ---------------------------------------------------------------- standard (mechanical, hard: fail => state 'blocked' + reasons in the admin queue)
FILLER = ["in today's fast-paced", "in the ever-evolving", "ever-changing landscape", "game-changer", "game changer", "unlock the power", "delve into", "dive into the world",
          "revolutionize", "in conclusion,", "it's important to note that", "it is important to note that", "navigating the", "tapestry", "look no further", "take it to the next level",
          "cutting-edge", "seamlessly", "in the realm of", "harness the power", "unleash",
          "mundo em constante evolução", "no mundo acelerado de hoje", "trong thế giới công nghệ phát triển không ngừng", "in der heutigen schnelllebigen", "dans un monde en constante évolution"]   # keep in sync with tests/check_content.py FILLER
OFFICIAL = ("official_blog", "release_notes", "research", "dev_tools")


FORMATS = ["case_study", "comparison", "teardown", "troubleshooting", "myth_vs_fact", "benchmark", "qa", "mini_project", "decision_tree", "mistakes", "glossary", "explainer"]
HIST_N, FORMAT_COOLDOWN, SKELETON_MAX = 10, 3, 2     # compare with last 10 same-language drafts; format not reused within 3; 3+ equal skeletons fail


def _first_sentence(body, lang):
    """First prose sentence before the first H2 (the intro)."""
    intro = re.split(r"(?m)^##\s", body, 1)[0]
    intro = re.sub(r"\[c\d+\]|[#*>`_]", "", intro).strip()
    return re.split(r"(?<=[.!?])\s", intro, 1)[0].strip()


def _opener_type(s):
    s = s.strip()
    if s.endswith("?"): return "question"
    if re.search(r"\d", s[:60]): return "number"
    if s[:1] in "\"'«“": return "quote"
    return "statement"


def skeleton(body, lang):
    """Shape of an article independent of its words: artifact kinds, ### count under 'deeper', opener type."""
    deeper = _section(body, G["sections"][lang]["deeper"])
    kinds = tuple(k for k, hit in (("code", "```" in body), ("table", bool(EVIDENCE["table"](body))), ("checklist", "- [ ]" in body), ("numbered", bool(re.search(r"(?m)^\d+[.)]\s", body)))) if hit)
    return (kinds, min(len(re.findall(r"(?m)^###\s", deeper)), 3), _opener_type(_first_sentence(body, lang)))


def entry_of(b, lang, sid=None):
    """What the variety gate remembers about a draft."""
    body = b["article"]["body_md"]
    return {"sid": sid, "format": (b.get("value") or {}).get("format", ""), "title": b["article"]["title"], "first": _first_sentence(body, lang),
            "skeleton": list(skeleton(body, lang)[0]) + [skeleton(body, lang)[1], skeleton(body, lang)[2]],
            "h3": [C.fold(h) for h in re.findall(r"(?m)^###\s+(.+?)\s*$", _section(body, G["sections"][lang]["deeper"]))]}


def recent_history(lang, exclude_sid=None, base=None, n=HIST_N):
    """Last n non-fixture drafts in this language, newest first (scans items/*/draft.<lang>.json ordered by story.created)."""
    root = os.path.join(base or C.DATA, "items")
    rows = []
    for sid in os.listdir(root) if os.path.isdir(root) else []:
        p = os.path.join(root, sid, "draft.%s.json" % lang)
        if sid == exclude_sid or not os.path.exists(p): continue
        d = C.load(p); st = C.load(os.path.join(root, sid, "state.json")) or {}
        if not d or d.get("fixture") or not d.get("article", {}).get("body_md"): continue
        rows.append((st.get("created", ""), sid, d))
    rows.sort(reverse=True)
    out = []
    for _c, sid, d in rows[:n]:
        try: out.append(entry_of(d, lang, sid))
        except (KeyError, TypeError): pass
    return out


def suggest_format(recent, seed=""):
    """Deterministic rotation: first format not used in the last FORMAT_COOLDOWN+3 drafts, offset by a hash of the story id."""
    used = [r.get("format") for r in recent[:FORMAT_COOLDOWN + 3]]
    free = [f for f in FORMATS if f not in used] or FORMATS
    return free[sum(map(ord, seed)) % len(free)]


def check_variety(b, lang, recent):
    m = []
    fmt = (b.get("value") or {}).get("format", "")
    if fmt not in FORMATS: m.append("variety: value.format %r must be one of %s" % (fmt, "/".join(FORMATS)))
    if not recent: return m
    e = entry_of(b, lang)
    if fmt in [r.get("format") for r in recent[:FORMAT_COOLDOWN]]: m.append("variety: format %r was used in the last %d drafts - pick another (e.g. %s)" % (fmt, FORMAT_COOLDOWN, suggest_format(recent)))
    same = [r for r in recent if r.get("skeleton") == e["skeleton"]]
    if len(same) >= SKELETON_MAX: m.append("variety: same section skeleton (artifacts/### count/opener) as %d of the last %d drafts" % (len(same), len(recent)))
    ft = set(C.words(e["first"])[:8])
    for r in recent:
        rt = set(C.words(r.get("first", ""))[:8])
        if ft and rt and (len(ft & rt) / len(ft | rt) >= 0.6 or C.fold(e["first"])[:25] == C.fold(r.get("first", ""))[:25]):
            m.append("variety: first sentence repeats the opening of draft %s" % r.get("sid")); break
    k = lambda t: " ".join(C.words(t)[:2])
    if e["title"] and sum(1 for r in recent if k(r.get("title", "")) == k(e["title"])) >= SKELETON_MAX: m.append("variety: title starts like %d earlier titles ('%s ...')" % (SKELETON_MAX, k(e["title"])))
    if e["h3"] and any(set(e["h3"]) == set(r.get("h3", [])) for r in recent): m.append("variety: identical ### sub-section titles as an earlier draft")
    if "- [ ]" in b["article"]["body_md"] and fmt not in ("mini_project", "decision_tree") and sum(1 for r in recent[:4] if "checklist" in r.get("skeleton", [])) >= 1:
        m.append("variety: checklist used again within 5 pieces - use steps, table or code instead (checklists only when the topic is a checklist)")
    return m


def check_standard(b, lang, items, have_nums, recent=None):
    m, body, sec = [], b["article"]["body_md"], G["sections"][lang]
    by = {C.norm_url(i["url"]): i for i in items}
    cl = b.get("claims", [])
    urls = {C.norm_url(c.get("source_url", "")) for c in cl}
    off = [u for u in urls if by.get(u, {}).get("category") in OFFICIAL]
    if len(urls) < 2: m.append("sources: claims cite %d distinct URL(s), need >= 2" % len(urls))
    if not off: m.append("sources: no official source (blog/release notes/docs/paper) among the cited URLs")
    if any(not re.match(r"^\d{4}-\d{2}-\d{2}$", str(c.get("verified", ""))) for c in cl): m.append("sources: every claim needs a 'verified' date YYYY-MM-DD")
    deeper = _section(body, sec["deeper"])
    if not (re.search(r"\d", deeper) or "pitfalls" in (b.get("value") or {}).get("elements", [])): m.append("go-deeper: needs >= 1 concrete number, limit or pitfall")
    if len(re.findall(r"(?m)^###\s", deeper)) < 2: m.append("go-deeper: needs >= 2 '###' sub-sections (what changed technically / who it affects)")
    v = b.get("value") or {}
    artifact = "```" in body or "- [ ]" in body or EVIDENCE["table"](body)
    if not artifact and len(v.get("artifact_none_reason", "")) < 30: m.append("artifact: add code/config/template/table/checklist or value.artifact_none_reason (>= 30 chars)")
    lim = v.get("limits", "").strip()
    if len(lim) < 20 or lim not in body: m.append("limits: value.limits (when NOT to apply / limits) must be >= 20 chars and appear verbatim in the article")
    low = C.fold(" ".join([body, b["article"]["title"], b["article"]["description"]] + narration(b)))
    hit = [f for f in FILLER if C.fold(f) in low]
    if hit: m.append("AI-filler phrases: %s" % ", ".join(hit[:4]))
    sc = b["short"].get("scenes", [])
    word = sec["sources"].upper()
    if len(sc) < 2 or not (sc[-2].get("v") == "stamp" and sc[-2].get("word", "").upper().startswith(word[:10]) and sc[-2].get("sub")): m.append("short: second-to-last scene must be a closing SOURCES stamp (word=%r, sub=source names)" % word[:12])
    for ch in b["long"].get("chapters", []):
        for s in ch.get("scenes", []):
            if s.get("v") == "meter" and str(s.get("pct")) not in have_nums and int(re.sub(r"\D", "", str(s.get("pct", 0))) or 0) not in (0, 100): m.append("long: meter pct %s is not in the sources (no invented percentages)" % s.get("pct"))
    for s in sc:
        if s.get("v") == "big":
            for n in _nums(str(s.get("value", ""))):
                if n not in have_nums: m.append("short: 'big' value %r not in sources" % s.get("value"))
    m += check_variety(b, lang, recent)
    return _res(not m, m)


# ---------------------------------------------------------------- value (CONTENT-STANDARD rubric 0-2 x 7, publish >= 11/14, no zero on verifiable/original)
CRITERIA = ["new_value", "depth", "clarity", "verifiable", "original", "actionable", "honest"]
EVIDENCE = {"table": lambda t: bool(re.search(r"(?m)^\|.+\|\s*\n\|[\s:|-]+\|", t)), "code": lambda t: "```" in t, "checklist": lambda t: "- [ ]" in t}
ELEMENTS = {"analysis", "framework", "pitfalls", "calculation", "table", "checklist", "code", "template"}


def _section(body, title):
    m = re.search(r"(?ms)^##\s+%s\s*$(.*?)(?=^##\s|\Z)" % re.escape(title), body)
    return m.group(1) if m else ""


def _wc(t):
    return len(re.findall(r"\w+", t, re.U))


def check_value(b, lang, story_urls, checks, critic=None, min_total=11):
    """Heuristic rubric (+ optional second-LLM critic: per criterion the LOWER score wins). Never blocks; failing => needs_review with reasons, no auto-approve."""
    body, sec, why = b["article"]["body_md"], G["sections"][lang], []
    v = b.get("value") or {}
    decl = {e for e in v.get("elements", []) if e in ELEMENTS}
    real = {e for e in decl if e not in EVIDENCE or EVIDENCE[e](body)}
    for e in decl - real: why.append("new_value: declared %r but not present in the article" % e)
    if len(v.get("notes", "")) < 80 and real - set(EVIDENCE): real -= {"analysis", "framework", "pitfalls", "calculation", "template"}; why.append("new_value: value.notes (own reasoning) missing/too short")
    s = {}
    s["new_value"] = 2 if len(real) >= 2 else len(real)
    if s["new_value"] < 2: why.append("new_value: only %d verified new-value element(s), need >= 2" % len(real))
    dw = _wc(_section(body, sec["deeper"]))
    s["depth"] = 2 if dw >= 120 else (1 if dw >= 40 else 0)
    if s["depth"] < 2: why.append("depth: 'Go deeper' section has %d words (need >= 120)" % dw)
    st = checks.get("style", {})
    s["clarity"] = 2 if st.get("ok", True) else 1
    if s["clarity"] < 2: why.append("clarity: " + "; ".join(st.get("msgs", []))[:160])
    claims = b.get("claims", [])
    dated = all(c.get("source_url") and re.match(r"^\d{4}-\d{2}-\d{2}$", str(c.get("verified", ""))) for c in claims)
    s["verifiable"] = 0 if not checks.get("fact_check", {}).get("ok", False) else (2 if dated else 1)
    if s["verifiable"] < 2: why.append("verifiable: " + ("fact_check failed" if s["verifiable"] == 0 else "claims lack a 'verified' date"))
    nsrc = len({C.norm_url(c.get("source_url", "")) for c in claims})
    s["original"] = 0 if not checks.get("similarity", {}).get("ok", False) else (2 if nsrc >= 3 else 1)
    if s["original"] < 2: why.append("original: " + ("too close to a source" if s["original"] == 0 else "synthesises only %d distinct source URL(s) (aim >= 3)" % nsrc))
    wk = _section(body, sec["week"])
    s["actionable"] = 2 if (_wc(wk) >= 25 and (re.search(r"(?m)^\s*(- \[ \]|\d+\.)", wk) or "```" in wk)) else (1 if _wc(wk) >= 25 else 0)
    if s["actionable"] < 2: why.append("actionable: 'this week' section needs concrete steps/checklist")
    un = _wc(_section(body, sec["unknown"]))
    s["honest"] = 2 if (un >= 25 and G["article_note"][lang] in body) else (1 if un >= 10 or G["article_note"][lang] in body else 0)
    if s["honest"] < 2: why.append("honest: 'unknown/limits' section too thin (%d words)" % un)
    if critic:
        for k in CRITERIA:
            if isinstance(critic.get("scores", {}).get(k), int): s[k] = min(s[k], max(0, min(2, critic["scores"][k])))
        why += [str(r)[:200] for r in critic.get("reasons", [])[:6]]
    total = sum(s.values())
    ok = total >= min_total and s["verifiable"] > 0 and s["original"] > 0
    return {"ok": ok, "level": "warn", "msgs": (why if not ok else why[:3]) or ["value %d/14" % total], "score": total, "scores": s, "critic": bool(critic)}


# ---------------------------------------------------------------- compliance
def check_compliance(b, lang, story_urls, vocab_extra=()):
    m = []
    meta = b["meta"]
    if G["disclosure"][lang] not in meta.get("yt_description", ""): m.append("yt_description must contain the AI disclosure for %s" % lang)
    if meta.get("containsSyntheticMedia") is not True: m.append("meta.containsSyntheticMedia must be true")
    if G["article_note"][lang] not in b["article"]["body_md"]: m.append("article must end with the AI-assistance note")
    if not any(u in meta.get("yt_description", "") for u in story_urls): m.append("yt_description must list at least one source URL")
    if meta.get("human_review_required") is not True: m.append("meta.human_review_required must be true")
    if b.get("fixture"): m.append("fixture/test draft: never publishable")
    if meta.get("yt_tags") and len(",".join(meta["yt_tags"])) > 480: m.append("yt_tags exceed 480 chars")
    pm = K.validate_meta(meta, lang, set(C.words(all_text(b))) | set(vocab_extra) | {C.fold(x) for g in G["generic_tags"][lang] for x in g.split()})
    m += pm
    return _res(not m, m)


def run_gates(b, story, items, lang, fulltexts=None, critic=None, min_total=11, recent=None):
    urls = sorted({i["url"] for i in items} | {story["url"]})
    ground = [story["title"]] + [i["title"] + " " + i.get("summary", "") for i in items] + list(fulltexts or [])
    prose = [b["article"]["title"], b["article"]["body_md"]] + narration(b)
    src_texts = ground
    checks = {}
    s = check_schema(b, lang); checks["schema"] = s
    if s["ok"] or "article" in b:
        try:
            checks["similarity"] = check_similarity([re.sub(r"https?://\S+", "", p) for p in prose], src_texts)
            by_url = {}
            for i in items: by_url[C.norm_url(i["url"])] = by_url.get(C.norm_url(i["url"]), "") + " " + i["title"] + " " + i.get("summary", "")
            for u in list(by_url): by_url[u] += " " + " ".join(fulltexts or [])
            checks["fact_check"] = check_facts(b, urls, ground, by_url)
            checks["banned"] = check_banned(b, lang)
            checks["language"] = check_language(b, lang)
            checks["style"] = check_style(b, lang)
            checks["standard"] = check_standard(b, lang, items, _nums(" ".join(ground) + " " + str(story.get("title", ""))), recent)
            checks["compliance"] = check_compliance(b, lang, urls, K.story_vocab(story, items, lang))
        except (KeyError, TypeError) as e:
            checks["schema"] = _res(False, ["structure error: %r" % e])
    if "fact_check" in checks:
        checks["value"] = check_value(b, lang, urls, checks, critic, min_total)
    ok = all(c["ok"] or c["level"] == "warn" for c in checks.values())
    return {"ok": ok, "value_ok": checks.get("value", {}).get("ok", False), "value_score": checks.get("value", {}).get("score"), "checks": checks}


def selftest():
    import draft
    LIMITS.update(article_words=60, short_chars=100, long_words=60)   # canned fixtures are tiny
    story, items = draft.FIXTURE_STORY, draft.FIXTURE_ITEMS
    fs = draft.FixtureProvider().factsheet(story, items)
    for lang in C.LANGS:
        b = draft.fixture_bundle(story, items, fs, lang)
        r = run_gates(b, story, items, lang)
        # fixture bundles must fail ONLY on the 'fixture' compliance rule (everything else structurally valid)
        msgs = [x for c in r["checks"].values() for x in c["msgs"] if not c["ok"] and c["level"] == "error"]
        assert msgs == ["fixture/test draft: never publishable"], (lang, msgs)
    b = draft.fixture_bundle(story, items, fs, "en"); b["fixture"] = False
    hn = _nums(" ".join(i["title"] + " " + i.get("summary", "") for i in items))
    assert check_standard(b, "en", items, hn)["ok"], check_standard(b, "en", items, hn)
    for label, mut, needle in [
        ("one source", lambda x: [c.update(source_url=items[0]["url"]) for c in x["claims"]], "distinct URL"),
        ("filler", lambda x: x["article"].update(body_md=x["article"]["body_md"] + "\nLet us delve into the game-changer."), "filler"),
        ("no sources scene", lambda x: x["short"]["scenes"].pop(-2), "SOURCES"),
        ("no limits", lambda x: x["value"].update(limits=""), "limits"),
        ("no artifact", lambda x: x["article"].update(body_md=x["article"]["body_md"].replace("- [ ]", "-")), "artifact"),
        ("no date", lambda x: x["claims"][0].pop("verified"), "verified")]:
        bad = json.loads(json.dumps(b)); mut(bad)
        r = check_standard(bad, "en", items, hn); assert not r["ok"] and any(needle in x for x in r["msgs"]), (label, r)
    nf = json.loads(json.dumps(b)); nf["value"].pop("format")
    assert any("value.format" in x for x in check_standard(nf, "en", items, hn)["msgs"]), "format is mandatory"
    h = entry_of(b, "en", "s-old"); h["sid"] = "s-old"
    r1 = check_variety(b, "en", [h]); assert any("format" in x for x in r1) and any("first sentence" in x for x in r1), r1
    o2 = dict(h, sid="s-old2")
    assert any("skeleton" in x for x in check_variety(b, "en", [h, o2])), "3+ same skeleton"
    fresh = json.loads(json.dumps(b)); fresh["value"]["format"] = "benchmark"; fresh["article"]["title"] = "Numbers first: what it costs"
    fresh["article"]["body_md"] = fresh["article"]["body_md"].replace(h["first"], "What would you do with 1 million tokens?", 1)
    other = dict(h, format="myth_vs_fact", skeleton=[[], 0, "statement"], first="Everyone says the new tool is magic.", h3=["x"], title="Why it broke")
    assert check_variety(fresh, "en", [other]) == [], check_variety(fresh, "en", [other])
    assert suggest_format([dict(format=f) for f in FORMATS[:5]], "s1") in FORMATS[5:]
    inv = json.loads(json.dumps(b)); inv["long"]["chapters"][1]["scenes"].append({"v": "meter", "label": "x", "pct": 73, "color": "cyan", "caption": "c", "say": "Ok."})
    assert not check_standard(inv, "en", items, hn)["ok"], "invented meter percentage"
    stiff = json.loads(json.dumps(b)); stiff["short"]["scenes"][0]["say"] = "The architecture leverages multimodal inference throughput across 12 benchmarks, 34 tokens, 56 parameters and 78 embeddings in order to orchestrate a comprehensive paradigm shift across the entire framework ecosystem for all enterprise stakeholders worldwide."
    thin = check_value(b, "en", [], {"fact_check": {"ok": True}, "similarity": {"ok": True}, "style": {"ok": True}})
    assert not thin["ok"] and any("new_value" in m for m in thin["msgs"]) and any("depth" in m for m in thin["msgs"]), thin
    rich = json.loads(json.dumps(b)); sec = G["sections"]["en"]
    extra = " ".join(["Under the hood the trade-off is simple: a bigger window costs more per request and slows replies."] * 12)
    rich["article"]["body_md"] = rich["article"]["body_md"].replace("## " + sec["deeper"] + "\n\n", "## " + sec["deeper"] + "\n\n" + extra + "\n\n| Option | Cost | When |\n|---|---|---|\n| A | low | small files |\n| B | high | big files |\n\n")
    rich["article"]["body_md"] = rich["article"]["body_md"].replace("## " + sec["week"] + "\n\n", "## " + sec["week"] + "\n\n- [ ] Pick one small document of your own and test it.\n- [ ] Compare the answer with the document itself.\n- [ ] Write down what you would not trust it with yet, then decide.\n\n")
    rich["article"]["body_md"] = rich["article"]["body_md"].replace("## " + sec["unknown"] + "\n\n", "## " + sec["unknown"] + "\n\nThe sources do not say how it behaves on very long files or what it costs at scale, so treat both as open questions for now and check the official pricing page.\n\n")
    rich["value"] = {"elements": ["analysis", "table", "checklist"], "notes": "Own reasoning: bigger window trades cost and speed for convenience, so choose by file size; assumptions stated in the table above.", "tested": "untested template"}
    rv = check_value(rich, "en", [], {"fact_check": {"ok": True}, "similarity": {"ok": True}, "style": {"ok": True}}); assert rv["ok"] and rv["score"] >= 11, rv
    bad_critic = {"scores": {"new_value": 0}, "reasons": ["new_value: restates the press release"]}
    cr = check_value(rich, "en", [], {"fact_check": {"ok": True}, "similarity": {"ok": True}, "style": {"ok": True}}, bad_critic)
    assert cr["scores"]["new_value"] == 0 and cr["score"] < rv["score"] and any("press release" in m for m in cr["msgs"]) or cr["ok"], cr
    nov = check_value(rich, "en", [], {"fact_check": {"ok": False}, "similarity": {"ok": True}, "style": {"ok": True}}); assert not nov["ok"], "zero on verifiable blocks"
    sr = check_style(stiff, "en"); assert not sr["ok"] and sr["level"] == "warn" and len(sr["msgs"]) >= 3, sr
    assert check_style(b, "en")["ok"], check_style(b, "en")
    assert run_gates(stiff, story, items, "en")["checks"]["style"]["level"] == "warn"
    assert run_gates(b, story, items, "en")["ok"], run_gates(b, story, items, "en")
    # copied text
    src = "OpenAI today announced a new language model called Gemini Nano Plus that can run entirely on your phone without internet access at all"
    copied = {**b, "article": {**b["article"], "body_md": b["article"]["body_md"] + "\n\nOpenAI today announced a new language model called Gemini Nano Plus that can run entirely on your phone."}}
    assert not check_similarity([copied["article"]["body_md"]], [src])["ok"]
    assert check_similarity(["A model that runs on a phone is handy for travel."], [src])["ok"]
    inv = json.loads(json.dumps(b)); inv["short"]["scenes"][1]["say"] += " It scored 97.4 percent on every test."
    assert not check_facts(inv, [story["url"]] + [i["url"] for i in items], [story["title"]])["ok"], "invented number"
    selfg = json.loads(json.dumps(b)); selfg["claims"][0]["text"] += " and it scored 8347 points"; selfg["short"]["scenes"][1]["say"] += " It scored 8347 points."
    rg = run_gates(selfg, story, items, "en")["checks"]["fact_check"]
    assert not rg["ok"] and any("not in its source" in x for x in rg["msgs"]) and any("not found" in x for x in rg["msgs"]), rg   # invented figure cannot ground itself via a claim
    bad = json.loads(json.dumps(b)); bad["article"]["body_md"] += " This will make you rich: buy the stock now."
    assert not check_banned(bad, "en")["ok"]
    wrong = draft.fixture_bundle(story, items, fs, "de"); wrong["fixture"] = False
    assert not check_language(wrong, "fr")["ok"], "German text must fail French check"
    print("gates selftest OK")


if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest()
