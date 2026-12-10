#!/usr/bin/env python3
"""Fail-closed gate that publishes WEB articles without owner review (owner decision 2026-12-04). docs/WEB-AUTO-PUBLISH.md.

Candidates are site/drafts/<lang>/<slug>.md (an upgrade of a live article, or a new one). Anything that fails OR cannot
be checked is not published and the reason is recorded. Video and social posts are not covered.

  web_gate.py stamp <lang/slug> --reviewer "..."     record that an independent AI review passed THIS text
  web_gate.py check [<lang/slug>]                    run every check, print the reasons
  web_gate.py run [--apply]                          publish at most one passing draft per language today
  web_gate.py takedown <lang/slug> --reason "..."    undo an automatic publish and block it from coming back"""
import argparse, datetime as dt, hashlib, html, json, os, re, subprocess, sys, tempfile, urllib.request

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "scripts"))
import article_qa as QA
import publish_queue as PQ
import seo_gate as G

CFG = os.path.join(R, "config", "web_publish.json")
LOG = os.path.join(R, "pipeline", "data", "web_gate.json")
LANGS = ("en", "vi")            # languages these checks understand; any other draft is refused
PER_WEEK = 5
MAX_OVERLAP = 0.20              # share of 5-word runs also present in another article of the same language
COPY_RUN = 12                   # this many consecutive words identical to a source = copied
VI_MARKS = re.compile(r"[ăâđêôơưĂÂĐÊÔƠƯàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]")
HUMAN_CLAIM = re.compile(r"(?i)(this (article|guide|post|page) (was|is|has been) |we had this )(reviewed|verified|checked) by (a |an )?(person|human|editor)|human[- ](reviewed|verified) (article|guide)|(bài( viết)?( này)?|hướng dẫn này) (đã )?được [^.]{0,30}(duyệt|kiểm duyệt|biên tập)")


def today():
    return dt.date.fromisoformat(PQ.now()[:10])


def digest(d):
    return hashlib.sha256("\n".join([d["meta"].get("title", ""), d["meta"].get("description", ""), d["meta"].get("sources", ""), d["body"]]).encode()).hexdigest()[:16]


def prose(body):
    """Text a reader takes as our claims: no code, no link targets, no list numbering."""
    t = QA.FENCE.sub(" ", body)
    t = re.sub(r"`[^`\n]*`", " ", t)
    t = re.sub(r"(?m)^\s*([-*]|\d+\.)\s*\[[^\]]*\]\([^)]*\)[.,;]?\s*$", " ", t)   # list of source names
    t = re.sub(r"\]\([^)]*\)", "]", t)
    t = re.sub(r"https?://\S+|@guide:[\w-]+", " ", t)
    return re.sub(r"(?m)^\s*(#+\s*)?\d+[.)]\s", " ", t)


def numbers(text, lang):
    """{value: as written} of numbers that are claims: decimals, percentages, money, multipliers, or whole numbers >= 13."""
    out = {}
    thousands, decimal = (r"\.", ",") if lang == "vi" else (",", r"\.")
    pat = r"(?<![\w.,-])([$€]?)(\d{1,3}(?:%s\d{3})+|\d+)(?:%s(\d+))?(\s?%%|x\b|×)?" % (thousands, decimal)
    for m in re.finditer(pat, text):
        cur, whole, frac, suffix = m.groups()
        v = float(re.sub(r"\D", "", whole) + ("." + frac if frac else ""))
        if cur or frac or suffix or v >= 13:
            out[round(v, 6)] = m.group(0).strip()
    return out


def words(text):
    return re.findall(r"\w+", text.lower())


def runs(w, n):
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def fetch(url):
    """Visible text of a source page; None if it cannot be opened or is not readable text. curl: retries cut-off transfers."""
    with tempfile.TemporaryDirectory() as t:
        out = os.path.join(t, "body")
        r = subprocess.run(["curl", "-sSL", "--compressed", "--retry", "3", "--retry-all-errors", "--max-time", "60", "--max-filesize", "8000000",
                            "-A", "Mozilla/5.0 (compatible; link-check)", "-H", "Accept: text/html,text/plain,*/*", "-o", out,
                            "-w", "%{http_code} %{content_type}", url], capture_output=True, text=True)
        status = r.stdout.split(None, 1)
        if r.returncode or len(status) < 2 or status[0] != "200" or not re.search(r"text|json|xml|markdown", status[1]):
            return None
        raw = open(out, encoding="utf-8", errors="replace").read()
    return html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", raw)))


def code_output(d):
    """(ok, stdout) of the article's python blocks, run like article_qa does."""
    with tempfile.TemporaryDirectory() as t:
        p = os.path.join(t, "a.py")
        open(p, "w", encoding="utf-8").write("\n".join(QA.blocks(d["body"], "python")))
        data = d["meta"].get("code_data")
        if data:
            open(os.path.join(t, os.path.basename(data)), "w", encoding="utf-8").write((QA.blocks(d["body"], "text") or [""])[0])
        env = {k: v for k, v in os.environ.items() if k in ("PATH", "HOME", "LANG", "TIKTOKEN_CACHE_DIR")}   # no tokens for article code
        try:
            r = subprocess.run([sys.executable, p], cwd=t, capture_output=True, text=True, timeout=300, env=env)
        except subprocess.TimeoutExpired:
            return False, "timeout"
        return r.returncode == 0, r.stdout if r.returncode == 0 else (r.stderr.strip().splitlines() or ["?"])[-1]


def check(d, arts, get=fetch):
    """Every reason this draft must not be published. Empty list = publishable."""
    bad = []
    lang, meta, text = d["lang"], d["meta"], prose(d["body"])
    if lang not in LANGS:
        return ["language %s has no automatic checks" % lang]
    if meta.get("ai_review", "").split()[:1] != [digest(d)]:
        bad.append("no independent AI review of this exact text (web_gate.py stamp)")
    pairs = {}
    for a in arts:
        pairs.setdefault(a["id"], set()).add(a["lang"])
    def shape(body):   # same rule as article_qa parity: code blocks and tables must match across en and a translation
        return len(re.findall(r"^```", body, re.M)) // 2, len(re.findall(r"^\|[ :\-|]+\|\s*$", body, re.M))
    for a in arts:
        if a["id"] == d.get("id", meta.get("id")) and a["lang"] != lang and "en" in (lang, a["lang"]) and shape(a["body"]) != shape(d["body"]):
            bad.append("code blocks/tables %s differ from %s %s" % (shape(d["body"]), a["lang"], shape(a["body"])))
    s = G.score(d, pairs)
    if s["score"] < 85:
        bad.append("SEO gate %d < 85" % s["score"])
    if HUMAN_CLAIM.search(meta.get("title", "") + " " + meta.get("description", "") + " " + text):
        bad.append("claims human review")
    out = ""
    if meta.get("code_test") != "run" or not QA.blocks(d["body"], "python"):
        bad.append("no runnable code (code_test: run)")
    else:
        ok, out = code_output(d)
        if not ok:
            bad.append("code failed: %s" % out[:200])
            out = ""
    sources = {}
    urls = QA.urls_of(dict(d, body=re.sub(r"`[^`\n]*`", " ", d["body"])))   # URLs inside code are commands, not sources
    if len([u for u in meta.get("sources", "").split(";;") if "|http" in u]) < 2:
        bad.append("fewer than 2 sources")
    for u in sorted(urls):
        t = get(u)
        if t is None or len(words(t)) < 30:
            bad.append("source cannot be read: %s" % u)
        else:
            sources[u] = t
    known = set()
    code = "\n".join(c for _, c in QA.FENCE.findall(d["body"]))
    for t, lg in [(t, "en") for t in sources.values()] + [(code, "en"), (out, "en"), (out, lang), (code, lang)]:
        known |= set(numbers(t, lg))
        known |= {round(float(x), 6) for x in re.findall(r"\d+(?:\.\d+)?", t.replace(",", "") if lg == "en" else t)}
    missing = [w for v, w in numbers(text + " " + meta.get("title", "") + " " + meta.get("description", ""), lang).items()
               if v not in known and not (2000 <= v <= today().year + 1 and v.is_integer())]
    if missing:
        bad.append("numbers not found in any source or code output: %s" % ", ".join(missing[:12]))
    mine = words(text)
    for u, t in sources.items():
        hit = runs(mine, COPY_RUN) & runs(words(t), COPY_RUN)
        if hit:
            bad.append("copies %s: \"%s\"" % (u, sorted(hit)[0]))
    five = runs(mine, 5)
    for a in arts:
        if a["lang"] == lang and a["key"] != d["key"] and five:
            share = len(five & runs(words(prose(a["body"])), 5)) / len(five)
            if share > MAX_OVERLAP:
                bad.append("%d%% overlap with %s" % (share * 100, a["key"]))
        if a["lang"] == lang and a["key"] != d["key"] and a["meta"].get("title") == meta.get("title"):
            bad.append("same title as " + a["key"])
    for para in re.split(r"\n\s*\n", text):
        w = words(para)
        marked = sum(bool(VI_MARKS.search(x)) for x in w)
        if lang == "vi" and len(w) >= 12 and not para.lstrip().startswith("|") and marked / len(w) < 0.15:
            bad.append("paragraph not in Vietnamese: %s" % para.strip()[:60])
        if lang == "en" and marked >= 3:
            bad.append("Vietnamese text in an English article: %s" % para.strip()[:60])
    for src in re.findall(r"!\[[^\]]*\]\(([^)\s]+)", d["body"]):
        if not src.startswith("/") or not os.path.exists(os.path.join(R, "site", "static", src.lstrip("/"))):
            bad.append("image missing or remote: %s" % src)
    return bad


def config():
    try:
        return json.load(open(CFG, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def slot_free(lang, arts, upgrade):
    """Why there is no room today ("" = there is room). Upgrades of live URLs have their own limit (they add no page); new pages share it with the queue.
    Both: weekdays, 1 a day per language, at most PER_WEEK a week."""
    d = today()
    if d.weekday() > 4:
        return "weekend"
    days = []
    for a in arts:
        if a["lang"] == lang:
            vals = [a["meta"].get("auto_published", "")] + ([] if upgrade else [PQ.when(a["meta"])])
            days += sorted({v[:10] for v in vals if v and v < "2099"})
    if d.isoformat() in days:
        return "already one today"
    if sum(PQ.week(dt.date.fromisoformat(x)) == PQ.week(d) for x in days) >= PER_WEEK:
        return "already %d this week" % PER_WEEK
    return ""


def publish(d, arts):
    """Move a passing draft into the content tree. Never marked as approved or reviewed by a person."""
    old = next((a for a in arts if a["key"] == d["key"]), None)
    t = open(d["path"], encoding="utf-8").read()
    t = re.sub(r"(?m)^approved:.*\n", "", t)
    if old:
        for k in ("date", "publish_at"):
            if old["meta"].get(k):
                t = PQ.set_meta(t, k, old["meta"][k])
        t = PQ.set_meta(t, "updated", today().isoformat())
    else:
        t = PQ.set_meta(PQ.set_meta(t, "date", today().isoformat()), "publish_at", PQ.now())
    t = PQ.set_meta(t, "auto_published", today().isoformat())
    f = PQ.path(d["key"])
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf-8").write(t)
    os.remove(d["path"])


def run(apply, get=fetch):
    c = config()
    arts, drafts = G.load(), G.load_drafts()
    report = {"date": today().isoformat(), "published": [], "refused": {}, "waiting": {}}
    if not c.get("enabled"):
        print("web gate is off (config/web_publish.json)")
        return report
    order = c.get("first", [])
    drafts.sort(key=lambda d: (order.index(d["key"]) if d["key"] in order else len(order), d["key"]))
    done = set()
    for d in drafts:
        if d["key"] in c.get("blocked", []):
            report["refused"][d["key"]] = ["blocked after takedown"]
            continue
        why = slot_free(d["lang"], arts, any(a["key"] == d["key"] for a in arts)) if d["lang"] not in done else "already one today"
        bad = check(d, arts, get)
        if bad:
            report["refused"][d["key"]] = bad
        elif why:
            report["waiting"][d["key"]] = why
        else:
            done.add(d["lang"])
            report["published"].append(d["key"])
            if apply:
                publish(d, arts)
    return report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cmd", choices=["stamp", "check", "run", "takedown"])
    p.add_argument("key", nargs="?")
    p.add_argument("--reviewer", default="")
    p.add_argument("--reason", default="")
    p.add_argument("--apply", action="store_true")
    o = p.parse_args()
    arts = G.load()
    if o.cmd == "stamp":
        d = next((d for d in G.load_drafts() if d["key"] == o.key), None)
        if not d or not o.reviewer.strip():
            sys.exit("need a draft <lang>/<slug> and --reviewer")
        t = open(d["path"], encoding="utf-8").read()
        open(d["path"], "w", encoding="utf-8").write(PQ.set_meta(t, "ai_review", "%s %s %s" % (digest(d), today().isoformat(), o.reviewer.strip())))
    elif o.cmd == "check":
        for d in G.load_drafts():
            if not o.key or d["key"] == o.key:
                bad = check(d, arts)
                print("%s %s" % ("PASS" if not bad else "FAIL", d["key"]))
                for b in bad:
                    print("   " + b)
    elif o.cmd == "run":
        rep = run(o.apply)
        for k, why in rep["refused"].items():
            print("::warning title=not published %s::%s" % (k, " | ".join(why)[:900]))
        for k in rep["published"]:
            print("::notice title=%s::%s" % ("auto-publish" if o.apply else "would publish", k))
        if o.apply:
            os.makedirs(os.path.dirname(LOG), exist_ok=True)
            json.dump(rep, open(LOG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    else:
        if not o.key or not o.reason.strip():
            sys.exit("need <lang>/<slug> and --reason")
        c = config()
        c["blocked"] = sorted(set(c.get("blocked", []) + [o.key]))
        c.setdefault("takedowns", []).append({"key": o.key, "date": today().isoformat(), "reason": o.reason.strip()})
        sha = subprocess.run(["git", "log", "-1", "--format=%H", "--fixed-strings", "--grep=auto-publish: %s" % o.key], cwd=R, capture_output=True, text=True).stdout.strip()
        f = PQ.path(o.key)
        content = os.path.relpath(f, R)
        parent = subprocess.run(["git", "show", "%s~1:%s" % (sha, content)], cwd=R, capture_output=True, text=True) if sha else None
        if parent and parent.returncode == 0:      # an upgrade: put the previous version back
            open(f, "w", encoding="utf-8").write(parent.stdout)
            print("restored the previous version of " + o.key)
        else:                                      # a new article (or unknown history): withhold it
            open(f, "r+" if os.path.exists(f) else "w", encoding="utf-8")
            t = open(f, encoding="utf-8").read()
            open(f, "w", encoding="utf-8").write(PQ.set_meta(t, "publish_at", PQ.HELD))
            print("withheld " + o.key)
        json.dump(c, open(CFG, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
