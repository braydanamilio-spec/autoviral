#!/usr/bin/env python3
"""SEO article gate (stdlib only): score every article 0-100 and print a fix list. See docs/GROWTH.md.
    python3 scripts/seo_gate.py                      # gate: exit 1 if any article scores below PASS (85)
    python3 scripts/seo_gate.py --html site/public   # also verify built hreflang + JSON-LD
    python3 scripts/seo_gate.py --only vi/token-la-gi
"""
import argparse, glob, json, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(REPO, "site", "content")
PASS = 85
WEIGHTS = {"title": 10, "description": 10, "headings": 12, "links": 15, "sources": 15, "hreflang": 8, "schema": 12, "readability": 10, "value": 8}
NO_SPACES = {"ja", "th"}
DENSE = {"ja", "ko", "zh"}   # fewer characters carry the same meaning
DEEPER = r"go deeper|under the hood|for experts|đi sâu|chuyên sâu|aprofund|vertief|aller plus loin|más a fondo|lebih dalam|approfond|深掘り|더 깊이|глубже|derin"


def front(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m:
        return {}, raw
    meta = {}
    for ln in m.group(1).split("\n"):
        if ":" in ln:
            k, v = ln.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2).strip()


DRAFTS = os.path.join(REPO, "site", "drafts")   # upgrades waiting for the owner: <lang>/<slug>.md, never built


def load_drafts():
    out = []
    for p in sorted(glob.glob(os.path.join(DRAFTS, "*", "*.md"))):
        meta, body = front(p)
        lang, slug = p.split(os.sep)[-2], os.path.basename(p)[:-3]
        out.append({"lang": lang, "slug": slug, "key": "%s/%s" % (lang, slug), "id": meta.get("id", slug), "meta": meta, "body": body,
                    "tax": {}, "path": p, "url": "/drafts/%s/%s/" % (lang, slug)})
    return out


def load():
    tax = json.load(open(os.path.join(REPO, "site", "taxonomy.json"), encoding="utf-8")).get("articles", {})
    arts = []
    for p in sorted(glob.glob(os.path.join(CONTENT, "*", "articles", "*.md"))):
        meta, body = front(p)
        lang = p.split(os.sep)[-3]
        slug = os.path.basename(p)[:-3]
        arts.append({"lang": lang, "slug": slug, "key": "%s/%s" % (lang, slug), "id": meta.get("id", slug), "meta": meta, "body": body,
                     "tax": tax.get(meta.get("id"), {}),
                     "url": "%s/guides/%s/" % ("" if lang == "en" else "/" + lang, slug)})
    return arts


def prose_blocks(body):
    body = re.sub(r"^```.*?^```", " ", body, flags=re.S | re.M)
    out = []
    for blk in re.split(r"\n\s*\n", body):
        if re.match(r"\s*(#|\||[-*] |\d+\. |\{\{|>)", blk):
            continue
        blk = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", blk).replace("**", "")
        if blk.strip():
            out.append(blk.strip())
    return out


def score(a, pairs, html_root=None):
    m, body, lang = a["meta"], a["body"], a["lang"]
    parts, fixes = {}, []

    def part(name, checks):
        """checks = [(ok, fix message)]"""
        parts[name] = round(WEIGHTS[name] * sum(1 for ok, _ in checks if ok) / len(checks), 1)
        fixes.extend("%s: %s" % (name, msg) for ok, msg in checks if not ok)

    title = m.get("seo_title") or m.get("title", "")
    lo = 12 if lang in DENSE else 25
    part("title", [(lo <= len(title) <= 60, "%d chars, want %d-60 (set seo_title)" % (len(title), lo))])
    desc = m.get("description", "")
    lo = 40 if lang in DENSE else 90
    part("description", [(lo <= len(desc) <= 155, "%d chars, want %d-155" % (len(desc), lo))])

    clean = re.sub(r"^```.*?^```", " ", body, flags=re.S | re.M)
    heads = [(len(h), t) for h, t in re.findall(r"^(#{1,6}) (.+)$", clean, re.M)]
    jumps = any(b > a_ + 1 for a_, b in zip([2] + [h for h, _ in heads], [h for h, _ in heads]))
    part("headings", [(not any(h == 1 for h, _ in heads), "remove '# ' H1 from the body (the title is the H1)"),
                      (sum(1 for h, _ in heads if h == 2) >= 3, "need >=3 '## ' sections"),
                      (not jumps, "heading levels skip (## -> ####)")])

    internal = set(re.findall(r"\]\((@(?:guide|res|page):[a-z0-9-]+|/[^)\s]*)\)", body))
    related = [r for r in m.get("related", "").split(",") if r.strip()]
    part("links", [(len(internal) >= 3, "only %d internal links in body, want >=3 ([text](@guide:id))" % len(internal)),
                   (len(internal) >= 5, "add internal links up to 5"),
                   (len(related) >= 3, "front matter `related:` needs >=3 ids")])

    urls = set(re.findall(r"\]\((https?://[^)\s]+)\)", body))
    urls |= {x.rsplit("|", 1)[1].strip() for x in m.get("sources", "").split(";;") if "|http" in x}
    urls |= {r["url"] for r in a["tax"].get("refs", [])}
    verified = m.get("verified") or m.get("updated") or a["tax"].get("verified")
    part("sources", [(len(urls) >= 1, "no external source link"),
                     (len(urls) >= 3, "%d distinct sources, want >=3 primary sources" % len(urls)),
                     (bool(verified), "add `verified: YYYY-MM-DD`")])

    others = pairs.get(a["id"], set()) - {lang}
    h2 = [mm for mm in re.finditer(r"^## .+$", body, re.M)]
    faq = max([len(re.findall(r"^### ", body[x.end():(h2[i + 1].start() if i + 1 < len(h2) else len(body))], re.M)) for i, x in enumerate(h2)] or [0])
    hl = [(bool(others), "no translation shares id '%s' (hreflang needs a pair)" % a["id"])]
    sd = [(faq >= 3, "need an FAQ '## ' section with >=3 '### ' questions (FAQPage)"),
          (bool(m.get("date")), "add `date:`"),
          (bool(m.get("id")), "add `id:`")]
    if html_root:
        f = os.path.join(html_root, a["url"].strip("/"), "index.html")
        if os.path.exists(f):   # scheduled drafts are not built: source checks only
            h = open(f, encoding="utf-8").read()
            if others:
                hl.append(('rel="alternate" hreflang=' in h, "built page lacks hreflang alternates"))
            types = set(re.findall(r'"@type":\s*"(\w+)"', h))
            sd.append(({"Article", "BreadcrumbList", "FAQPage"} <= types, "built JSON-LD lacks Article/BreadcrumbList/FAQPage"))
    part("hreflang", hl)
    part("schema", sd)

    blocks = prose_blocks(body)
    long_par = [b for b in blocks if len(b) > (350 if lang in DENSE | {"th"} else 900)]
    checks = [(len(long_par) <= 2, "%d very long paragraphs; split them" % len(long_par))]
    if lang not in NO_SPACES | DENSE:
        sents = [s for b in blocks for s in re.split(r"(?<=[.!?…؟।])\s+", b) if s.split()]
        n = [len(s.split()) for s in sents] or [0]
        avg = sum(n) / len(n)
        # Vietnamese writes one syllable per "word", so its limit is higher
        limit = 30 if lang == "vi" else 24
        checks.append((avg <= limit, "average sentence %.0f words, want <=%d" % (avg, limit)))
        very = sum(1 for x in n if x > limit * 1.6)
        checks.append((very <= max(2, len(n) * 0.12), "%d of %d sentences are very long" % (very, len(n))))
    part("readability", checks)

    part("value", [(bool(m.get("value")) or lang not in ("en", "vi"), "add `value:` stating what is new here"),
                   ("```" in body or bool(re.search(r"^\|[\s:|-]+\|$", body, re.M)), "add a table or a copyable code/template block"),
                   (bool(re.search(r"^#{2,3} .*(%s)" % DEEPER, body, re.I | re.M)), "add a 'Go deeper' / 'Đi sâu hơn' section")])

    return {"key": a["key"], "lang": lang, "id": a["id"], "url": a["url"], "title": m.get("title", a["slug"]),
            "publish_at": m.get("publish_at", ""), "score": int(round(sum(parts.values()))), "parts": parts, "fixes": fixes}


def score_all(html_root=None):
    arts = load()
    pairs = {}
    for a in arts:
        pairs.setdefault(a["id"], set()).add(a["lang"])
    return [score(a, pairs, html_root) for a in arts]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html"); ap.add_argument("--only"); ap.add_argument("--json")
    ap.add_argument("--drafts", action="store_true", help="score site/drafts instead of the published tree")
    o = ap.parse_args()
    if o.drafts:
        pairs = {}
        for a in load():
            pairs.setdefault(a["id"], set()).add(a["lang"])
        res = []
        for d in load_drafts():
            r = score(d, pairs)
            res.append(dict(r, key=d["key"]))
    else:
        res = score_all(o.html)
    if o.only:
        res = [r for r in res if o.only in r["key"]]
    bad = [r for r in res if r["score"] < PASS]
    avg = sum(r["score"] for r in res) / max(1, len(res))
    lines = ["seo-gate: %d articles, average %.1f, pass mark %d, FAIL: %d" % (len(res), avg, PASS, len(bad))]
    for r in sorted(res, key=lambda r: r["score"])[: (len(res) if o.only else 25)]:
        lines.append("  %3d %s%s" % (r["score"], r["key"], "  FAIL" if r in bad else ""))
        lines.extend("        - " + f for f in r["fixes"])
    out = "\n".join(lines)
    print(out)
    if o.json:
        json.dump(res, open(o.json, "w"), ensure_ascii=False, indent=1)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a").write("```\n" + out + "\n```\n")
    for r in bad[:10]:
        print("::error title=seo-gate %s::score %d; %s" % (r["key"], r["score"], " | ".join(r["fixes"])))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
