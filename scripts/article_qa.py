#!/usr/bin/env python3
"""Defect checks for articles, on top of the SEO score (stdlib). docs/CONTENT-PLAN.md "Quality gates".

  article_qa.py code                    every ```python / ```json block parses; articles with `code_test: run` are executed
  article_qa.py html site/public        built article pages: images have alt, JSON-LD parses, gzip page size <= 40 KB
  article_qa.py lang vi                 Vietnamese lint (docs/GLOSSARY-vi.md): English prose left in vi front matter is an error; glossary variants are warnings (--strict makes them errors)
  article_qa.py links [--only vi/x]     external links answer (404/410/unknown host fail; 401/403/429/timeouts are only reported)
Mobile layout overflow is covered by the ui-overlap and site-qa workflows."""
import argparse, ast, gzip, json, os, re, subprocess, sys, tempfile, textwrap, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "scripts"))
import seo_gate as G

MAX_GZ = 40 * 1024
BOT_404 = ("ftc.gov",)   # answer 404 to scripts although the page loads in a browser (checked 2026-12-04): report, do not fail
FENCE = re.compile(r"(?ms)^```([\w-]*)[ \t]*\n(.*?)^```")


def blocks(body, lang):
    return [code for l, code in FENCE.findall(body) if l.lower() == lang]


def check_code(arts, run=True):
    bad, ran = [], 0
    for a in arts:
        for i, c in enumerate(blocks(a["body"], "python"), 1):
            try:
                try:
                    ast.parse(c)
                except IndentationError:   # a fragment from inside a function: parse it dedented, but say so
                    ast.parse(textwrap.dedent(c))
                    print("note %s python block %d is an indented fragment (not copy-paste runnable alone)" % (a["key"], i))
            except SyntaxError as e:
                bad.append("%s python block %d: %s" % (a["key"], i, e.msg))
        for i, c in enumerate(blocks(a["body"], "json"), 1):
            try:
                json.loads(re.sub(r'(?m)\s+//[^"\n]*$', "", c))   # line comments are allowed in examples
            except ValueError as e:
                bad.append("%s json block %d: %s" % (a["key"], i, e))
        if run and a["meta"].get("code_test") == "run":   # blocks share one namespace, in reading order
            with tempfile.TemporaryDirectory() as t:
                p = os.path.join(t, "a.py")
                open(p, "w", encoding="utf-8").write("\n".join(blocks(a["body"], "python")))
                data = a["meta"].get("code_data")   # file the reader saves from the first ```text block
                if data:
                    with open(os.path.join(t, os.path.basename(data)), "w", encoding="utf-8") as f:
                        f.write((blocks(a["body"], "text") or [""])[0])
                r = subprocess.run([sys.executable, p], cwd=t, capture_output=True, text=True, timeout=300)
                ran += 1
                if r.returncode:
                    bad.append("%s code failed: %s" % (a["key"], (r.stderr.strip().splitlines() or ["?"])[-1]))
                else:
                    print("ran %s:\n%s" % (a["key"], r.stdout.rstrip()))
    print("code: %d articles executed" % ran)
    return bad


def check_page(name, text):
    bad = []
    for tag in re.findall(r"<img\b[^>]*>", text):
        if not re.search(r"\balt=", tag):
            bad.append("%s image without alt: %s" % (name, tag[:80]))
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
        try:
            json.loads(block)
        except ValueError as e:
            bad.append("%s invalid JSON-LD: %s" % (name, e))
    n = len(gzip.compress(text.encode("utf-8")))
    if n > MAX_GZ:
        bad.append("%s page %d KB gzip > %d KB" % (name, n // 1024, MAX_GZ // 1024))
    return bad


def parse_quiz(raw):
    """front matter `quiz: question|correct (1-based)|explanation|option|option[|option[|option]];;next...` (keep in step with site/build.py parse_quiz)."""
    return [[x.strip() for x in q.split("|")] for q in (raw or "").split(";;") if q.strip()]


def check_quiz(arts):
    bad = []
    for a in arts:
        raw = (a.get("meta") or {}).get("quiz")
        if not raw: continue
        qs = parse_quiz(raw); k = a["key"]
        if not 3 <= len(qs) <= 5: bad.append("quiz needs 3-5 questions, has %d: %s" % (len(qs), k))
        for i, f in enumerate(qs, 1):
            opts = f[3:]
            if len(f) < 5 or not f[1].isdigit(): bad.append("quiz q%d malformed (question|correct|explanation|2-4 options): %s" % (i, k)); continue
            if not 2 <= len(opts) <= 4 or any(not o for o in opts): bad.append("quiz q%d needs 2-4 non-empty options: %s" % (i, k))
            elif not 1 <= int(f[1]) <= len(opts): bad.append("quiz q%d correct answer %s out of range: %s" % (i, f[1], k))
            if len(set(o.lower() for o in opts)) != len(opts): bad.append("quiz q%d has duplicate options: %s" % (i, k))
            if len(f[0]) < 8 or len(f[2]) < 20: bad.append("quiz q%d question or explanation too short: %s" % (i, k))
        if len({f[0].lower() for f in qs}) != len(qs): bad.append("quiz has duplicate questions: %s" % k)
        if re.search(r'"@type"\s*:\s*"(Quiz|HowTo)"', a.get("body", "")): bad.append("Quiz/HowTo markup is not allowed: %s" % k)
    return bad


def check_html(arts, root):
    bad, n = [], 0
    for a in arts:
        f = os.path.join(root, a["url"].strip("/"), "index.html")
        if os.path.exists(f):
            n += 1
            bad += check_page(a["key"], open(f, encoding="utf-8").read())
    print("html: %d built articles checked" % n)
    return bad if n else ["no built article pages under " + root]


EN_WORDS = re.compile(r"\b(the|and|of|with|your|you|for|how|what|is|are|to|in|on|that|this|from|not|can|use|when)\b", re.I)
VI_FM_TEXT = ("title", "seo_title", "description", "value", "glance", "flow", "tags", "anchors")


def vi_rules(lang="vi"):
    """The JSON block at the end of docs/GLOSSARY-<lang>.md: [{discouraged: regex, preferred: str}]."""
    f = os.path.join(R, "docs", "GLOSSARY-%s.md" % lang)
    if not os.path.exists(f):
        return []
    m = re.findall(r"(?s)```json\s*(\[.*?\])\s*```", open(f, encoding="utf-8").read())
    return [(re.compile(r["discouraged"]), r["preferred"]) for r in json.loads(m[-1])] if m else []


def vi_prose(a):
    body = re.sub(r"(?s)```.*?```", "", a["body"])
    body = re.sub(r"`[^`\n]*`", "", body)
    body = re.sub(r"\]\([^)]*\)", "]", body)
    return re.sub(r"https?://\S+", "", body)


EN_WORDS_LATIN = re.compile(r"\b(the|and|of|with|your|you|how|what|are|that|this|from|not|can|when)\b", re.I)


def check_lang_vi(arts, strict=False, lang="vi"):
    """Language lint: English sentences in front-matter text fields are errors; glossary variants are warnings (errors with --strict)."""
    bad, warn, rules = [], 0, vi_rules(lang)
    for a in arts:
        if a["lang"] != lang:
            continue
        for k in VI_FM_TEXT:
            v = str(a["meta"].get(k, ""))
            if lang == "vi":
                en = v and len(EN_WORDS.findall(v)) >= 3 and not re.search(r"[À-ỹà-ỹ]", v)
            else:
                en = v and len(EN_WORDS_LATIN.findall(v)) >= 3
            if en:
                bad.append("%s: English text in front matter '%s': %s" % (a["key"], k, v[:70]))
        text = vi_prose(a)
        for rx, pref in rules:
            hits = rx.findall(text)
            if hits:
                msg = "%s: glossary '%s' x%d -> %s" % (a["key"], rx.pattern[:40], len(hits), pref)
                if strict:
                    bad.append(msg)
                else:
                    warn += 1
                    print("::warning title=%s-glossary::%s" % (lang, msg))
    print("%s-lint: %d article(s), %d glossary warning(s)" % (lang, sum(a["lang"] == lang for a in arts), warn))
    return bad


def urls_of(a):
    text = FENCE.sub("", a["body"]) + " " + a["meta"].get("sources", "")
    found = re.findall(r"https?://[^\s)\]|;\"'<>`]+", text)
    return {u.rstrip(".,:") for u in found if "aistepguide.com" not in u and "example." not in u and "localhost" not in u}


def blocks_bots(url):
    host = (urllib.parse.urlsplit(url).hostname or "")
    return any(host == d or host.endswith("." + d) for d in BOT_404)


def probe(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; link-check)", "Accept": "text/html,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=20):
            return url, "ok", ""
    except urllib.error.HTTPError as e:
        return url, "dead" if e.code in (404, 410) and not blocks_bots(url) else "unverified", str(e.code)
    except Exception as e:
        msg = str(getattr(e, "reason", e))
        gone = "Name or service not known" in msg or "nodename nor servname" in msg
        return url, "dead" if gone else "unverified", msg[:80]


def check_links(arts):
    where = {}
    for a in arts:
        for u in urls_of(a):
            where.setdefault(u, []).append(a["key"])
    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(probe, sorted(where)))
    for u, s, why in res:
        if s == "unverified":
            print("unverified %s (%s)" % (u, why))
    print("links: %d checked, %d ok" % (len(res), sum(s == "ok" for _, s, _ in res)))
    return ["dead link %s (%s) in %s" % (u, why, ", ".join(where[u][:3])) for u, s, why in res if s == "dead"]


CJK_NORM = {"ja": 0.55, "ko": 0.55}   # same text is ~0.55x the characters of English in these scripts; others compared 1:1
KNOWN = os.path.join(R, "config", "parity_known.txt")   # grandfathered code/table count differences: "<lang>/<id>", one per line


def check_parity():
    """Translations vs the en article of the same id: length ratio (< 0.75 of the language norm = warning: probably cut), and the number of
    code blocks and tables must match (error unless listed in config/parity_known.txt). Report-only for the ratio."""
    import glob
    def load(lang):
        M = {}
        for f in glob.glob(os.path.join(R, "site", "content", lang, "articles", "*.md")):
            parts = open(f, encoding="utf-8").read().split("---", 2)
            if len(parts) < 3: continue
            m = re.search(r"^id:\s*(\S+)", parts[1], re.M)
            if m and not re.search(r"^publish_at:\s*2099", parts[1], re.M):
                b = parts[2]
                M[m.group(1)] = dict(w=len(re.findall(r"\w+", b)), c=len(re.sub(r"\s", "", b)), code=len(re.findall(r"^```", b, re.M)) // 2, tab=len(re.findall(r"^\|[ :\-|]+\|\s*$", b, re.M)))
        return M
    known = set(l.strip() for l in open(KNOWN, encoding="utf-8") if l.strip() and not l.startswith("#")) if os.path.exists(KNOWN) else set()
    en, bad, short = load("en"), [], []
    for lang in sorted(os.listdir(os.path.join(R, "site", "content"))):
        if lang == "en" or not os.path.isdir(os.path.join(R, "site", "content", lang, "articles")): continue
        for i, m in load(lang).items():
            e = en.get(i)
            if not e: continue
            k = "c" if lang in CJK_NORM else "w"
            r = m[k] / max(1, e[k]) / CJK_NORM.get(lang, 1.0)
            if r < 0.75: short.append("%s/%s ratio %.2f" % (lang, i, r))
            for what in ("code", "tab"):
                if m[what] != e[what] and "%s/%s" % (lang, i) not in known:
                    bad.append("%s/%s: %s %s differs from en (%d vs %d)" % (lang, i, "code blocks" if what == "code" else "tables", "count", m[what], e[what]))
    # hreflang groups: translations of one id should go live within a week of each other (a one-sided pair is a weak signal); warning only
    pubs = {}
    for f in glob.glob(os.path.join(R, "site", "content", "*", "articles", "*.md")):
        fm = open(f, encoding="utf-8").read().split("---", 2)[1]
        i = re.search(r"^id:\s*(\S+)", fm, re.M); d = re.search(r"^publish_at:\s*(\d{4}-\d\d-\d\d)", fm, re.M) or re.search(r"^date:\s*(\d{4}-\d\d-\d\d)", fm, re.M)
        if i and d and not d.group(1).startswith("2099"): pubs.setdefault(i.group(1), []).append(d.group(1))
    import datetime as _dt
    spread = {i: (_dt.date.fromisoformat(max(v)) - _dt.date.fromisoformat(min(v))).days for i, v in pubs.items() if len(v) > 1}
    wide = sorted(((n, i) for i, n in spread.items() if n > 7), reverse=True)
    for n, i in wide[:20]: print("::warning title=hreflang-group-spread::%s goes live over %d days across languages" % (i, n))
    print("parity: %d ids have translations more than 7 days apart (warning only; proposal in docs/GROWTH-PLAN.md)" % len(wide))
    for s in short: print("::warning title=translation-shorter-than-en::" + s)
    print("parity: %d translations clearly shorter than en (warning only)" % len(short))
    return bad


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cmd", choices=["code", "html", "links", "parity", "lang"])
    p.add_argument("root", nargs="?", default=os.path.join(R, "site", "public"))
    p.add_argument("--only", default="")
    p.add_argument("--no-run", action="store_true")
    p.add_argument("--strict", action="store_true")
    o = p.parse_args()
    if o.cmd == "parity":
        bad = check_parity()
        for b in bad: print("::error title=article-qa::" + b)
        print("article-qa parity: %d problem(s)" % len(bad)); sys.exit(1 if bad else 0)
    if o.cmd == "lang":   # `article_qa.py lang vi`: the positional is the language
        arts = [a for a in G.load() if a["lang"] == o.root and o.only in a["key"]]
        bad = check_lang_vi(arts, o.strict, o.root) if os.path.exists(os.path.join(R, "docs", "GLOSSARY-%s.md" % o.root)) else ["no docs/GLOSSARY-%s.md for this language" % o.root]
        for b in bad:
            print("::error title=article-qa::" + b)
        print("article-qa lang: %d problem(s)" % len(bad))
        sys.exit(1 if bad else 0)
    drafts = [dict(a, key="draft:" + a["key"]) for a in G.load_drafts()] if o.cmd != "html" else []
    arts = [a for a in G.load() + drafts if o.only in a["key"]]
    bad = (check_code(arts, not o.no_run) + check_quiz(arts)) if o.cmd == "code" else check_html(arts, o.root) if o.cmd == "html" else check_links(arts)
    for b in bad:
        print("::error title=article-qa::" + b)
    print("article-qa %s: %d problem(s)" % (o.cmd, len(bad)))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
