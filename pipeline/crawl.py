#!/usr/bin/env python3
"""Polite crawler: conditional GET, retries, robots.txt, per-host delay, per-source poll interval.
Writes data/items.json (rolling 7-day store, deterministic) and data/source_health.json (only changes on status transitions).
Usage: python3 crawl.py [--only id,id] [--force] [--max-sources N] [--dry]   |   python3 crawl.py --selftest
"""
from __future__ import annotations
import json, os, re, sys, time, urllib.robotparser, xml.etree.ElementTree as ET
from datetime import timedelta
import common as C

ITEMS = os.path.join(C.DATA, "items.json")
HEALTH = os.path.join(C.DATA, "source_health.json")
HTTP_CACHE = os.path.join(C.CACHE, "http_cache.json")   # etag/last-modified/last_fetch (NOT committed; actions/cache)
ROBOTS_CACHE = os.path.join(C.CACHE, "robots.json")
KEEP_DAYS = 7
HOST_DELAY = float(os.environ.get("NEWS_HOST_DELAY", "2.0"))
MAX_FAILS = 8
_last_hit = {}


def _ln(tag):
    return tag.rsplit("}", 1)[-1].lower()


def parse_feed(body: bytes, src: dict) -> list:
    """RSS 0.9x/1.0/2.0 + Atom -> list of item dicts (title,url,summary,published)."""
    head = body[:4000].lower()
    if b"<!entity" in head or b"<!entity" in body[:200000].lower():
        raise ValueError("XML entity declarations rejected")
    root = ET.fromstring(body)
    out = []
    for el in root.iter():
        n = _ln(el.tag)
        if n not in ("item", "entry"):
            continue
        f = {}
        for ch in el:
            k = _ln(ch.tag)
            if k == "link":
                href = ch.get("href")
                if href:
                    if ch.get("rel", "alternate") == "alternate" or "link" not in f:
                        f["link"] = href
                elif (ch.text or "").strip():
                    f.setdefault("link", ch.text.strip())
            elif k in ("title", "description", "summary", "content", "encoded", "pubdate", "published", "updated", "date", "guid", "id"):
                f.setdefault(k, (ch.text or "").strip())
        url = f.get("link") or (f.get("guid") if (f.get("guid") or "").startswith("http") else "")
        title = C.strip_html(f.get("title", ""))
        if not url or not title:
            continue
        summ = C.strip_html(f.get("summary") or f.get("description") or f.get("content") or f.get("encoded") or "")[:400]
        ts = C.parse_ts(f.get("published") or f.get("pubdate") or f.get("updated") or f.get("date"))
        out.append({"title": title[:200], "url": url, "summary": summ, "published": C.iso(ts) if ts else None})
    return out


def _robots_ok(url, fetch_text=None):
    host = C.urllib.parse.urlsplit(url).netloc
    cache = C.load(ROBOTS_CACHE, {})
    ent = cache.get(host)
    if not ent or time.time() - ent["ts"] > 86400:
        txt, allow_all = "", False
        try:
            st, _, b = C.http_get("https://%s/robots.txt" % host, retries=2, timeout=10)
            txt = b.decode("utf-8", "replace")
        except RuntimeError as e:
            allow_all = "HTTP 404" in str(e)   # no robots.txt = allowed
            if not allow_all:
                return False   # cannot read robots (5xx/network) -> be conservative this run
        ent = {"ts": time.time(), "txt": txt}
        cache[host] = ent
        os.makedirs(C.CACHE, exist_ok=True)
        json.dump(cache, open(ROBOTS_CACHE, "w"))
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(ent["txt"].splitlines())
    return rp.can_fetch(C.UA, url)


def _polite(url):
    host = C.urllib.parse.urlsplit(url).netloc
    wait = _last_hit.get(host, 0) + HOST_DELAY - time.time()
    if wait > 0:
        time.sleep(wait)
    _last_hit[host] = time.time()


def fetch_hn(src, fetch=None):
    """Hacker News via official Firebase API (top N stories -> items with url+points)."""
    get = fetch or (lambda u: C.http_get(u, retries=2)[2])
    ids = json.loads(get(src["url"]))[: src.get("max_items", 40)]
    out = []
    for i in ids:
        if not fetch:
            _polite("https://hacker-news.firebaseio.com/")
            time.sleep(0.2)
        try:
            it = json.loads(get("https://hacker-news.firebaseio.com/v0/item/%d.json" % i))
        except Exception:
            continue
        if not it or it.get("type") != "story" or it.get("dead") or it.get("deleted"):
            continue
        url = it.get("url") or "https://news.ycombinator.com/item?id=%d" % i
        ts = C.iso(C.datetime.fromtimestamp(it.get("time", 0), C.timezone.utc)) if it.get("time") else None
        out.append({"title": it.get("title", "")[:200], "url": url, "summary": "", "published": ts,
                    "hn": {"id": i, "points": int(it.get("score", 0)), "comments": int(it.get("descendants", 0))}})
    return out


def _filter(items, src):
    rx = re.compile(src["must_match"], re.I) if src.get("must_match") else None
    keep = []
    for it in items[: src.get("max_items", 15) * (3 if rx else 1)]:
        if rx and not rx.search(it["title"] + " " + it["summary"]):
            continue
        keep.append(it)
    return keep[: src.get("max_items", 15)]


def crawl_source(src, cache, fetch=None):
    """Returns (items, status). `fetch(url, etag, lm) -> (status, headers, body)` is injectable for tests."""
    if src["kind"] == "hn":
        return _filter(fetch_hn(src, fetch and (lambda u: fetch(u, None, None)[2])), src), "ok"
    ent = cache.get(src["id"], {})
    if fetch:
        st, h, body = fetch(src["url"], ent.get("etag"), ent.get("lm"))
    else:
        if not _robots_ok(src["url"]):
            return [], "robots_disallow"
        _polite(src["url"])
        st, h, body = C.http_get(src["url"], etag=ent.get("etag"), last_mod=ent.get("lm"))
    if st == 304:
        ent["last_fetch"] = time.time()
        cache[src["id"]] = ent
        return [], "not_modified"
    items = _filter(parse_feed(body, src), src)          # parse FIRST: a failed parse must not store the ETag (else 304 hides it forever)
    ent["last_fetch"] = time.time()
    ent["etag"], ent["lm"] = h.get("etag"), h.get("last-modified")
    cache[src["id"]] = ent
    return items, "ok"


def merge(store: dict, src, items, now):
    """Add new items to store (id -> item). Existing items keep first_seen; HN points bucketed (anti-churn)."""
    added = 0
    for it in items:
        uid = C.sha(C.norm_url(it["url"]) + "|" + src["id"])
        rec = store.get(uid)
        if "hn" in it:
            it["hn"]["points"] = (it["hn"]["points"] // 25) * 25 if it["hn"]["points"] >= 50 else (it["hn"]["points"] // 10) * 10
            it["hn"]["comments"] = (it["hn"]["comments"] // 25) * 25
        if rec:
            if "hn" in it:
                rec["hn"] = it["hn"]
            continue
        store[uid] = {"id": uid, "source": src["id"], "org": src["org"], "category": src["category"], "lang": src["lang"],
                      "title": it["title"], "url": it["url"], "summary": it["summary"], "published": it["published"],
                      "first_seen": C.iso(now), **({"hn": it["hn"]} if "hn" in it else {})}
        added += 1
    return added


def prune(store, now):
    cut = now - timedelta(days=KEEP_DAYS)
    for k in list(store):
        d = C.parse_ts(store[k].get("published")) or C.parse_ts(store[k]["first_seen"])
        if d < cut:
            del store[k]


def run(only=None, force=False, max_sources=None, fetch=None, items_path=ITEMS, health_path=HEALTH, cache_path=HTTP_CACHE, now=None):
    now = now or C.now()
    srcs = C.load(os.path.join(C.ROOT, "sources.json"))["sources"]
    health = C.load(health_path, {})
    cache = C.load(cache_path, {})
    store = {x["id"]: x for x in (C.load(items_path, {}).get("items", []))}
    log, done = [], 0
    t_start = time.time()
    budget_s = float(os.environ.get("NEWS_CRAWL_BUDGET", "480"))   # whole-run deadline (job timeout is 12 min)
    srcs = sorted(srcs, key=lambda x: cache.get(x["id"], {}).get("last_fetch", 0))   # starved sources first
    for src in srcs:
        sid = src["id"]
        h = health.get(sid, {"status": "ok"})
        if only and sid not in only:
            continue
        if not src.get("enabled", True) or h.get("disabled"):
            continue
        last = cache.get(sid, {}).get("last_fetch", 0)
        if not force and not fetch and time.time() - last < src.get("poll_minutes", 60) * 60 - 120:
            continue
        if max_sources and done >= max_sources:
            break
        if not fetch and time.time() - t_start > budget_s:
            log.append("deadline reached (%ds): remaining sources next run" % budget_s)
            break
        done += 1
        ent = cache.setdefault(sid, {})
        try:
            items, st = crawl_source(src, cache, fetch)
            n = merge(store, src, items, now)
            log.append("%-20s %-14s +%d" % (sid, st, n))
            err = None if st in ("ok", "not_modified") else st
        except Exception as e:  # one broken source must never stop the run
            err = "error"
            log.append("%-20s ERROR %s" % (sid, str(e)[:80]))
        cache.setdefault(sid, {})   # crawl_source may have replaced it
        ent = cache[sid]
        ent["fails"] = (ent.get("fails", 0) + 1) if err else 0       # persisted in the Actions cache between runs
        # committed health only records durable states (>=3 consecutive failures, or disabled at MAX_FAILS) => no commit churn
        rec = {"status": err, "disabled": True} if (err and ent["fails"] >= MAX_FAILS) else ({"status": err} if (err and ent["fails"] >= 3) else {"status": "ok"})
        if rec != {k: v for k, v in h.items() if k in ("status", "disabled")}:
            health[sid] = rec
    prune(store, now)
    os.makedirs(os.path.dirname(cache_path), exist_ok=True)
    json.dump(cache, open(cache_path, "w"))
    out = sorted(store.values(), key=lambda x: (x.get("published") or x["first_seen"], x["id"]), reverse=True)
    ch1 = C.save_if_changed(items_path, {"items": out})
    ch2 = C.save_if_changed(health_path, health)
    return log, ch1 or ch2


def fetch_article_text(url, max_chars=20000):
    """Full text of a source page for the plagiarism gate only (never published). Robots + polite delay; cached."""
    p = os.path.join(C.CACHE, "fulltext", C.sha(url) + ".txt")
    if os.path.exists(p):
        return open(p, encoding="utf-8").read()
    if not _robots_ok(url):
        return ""
    _polite(url)
    try:
        _, _, b = C.http_get(url, retries=2, headers={"Accept": "text/html"})
    except RuntimeError:
        return ""
    t = C.strip_html(b.decode("utf-8", "replace"))[:max_chars]
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(t)
    return t


def selftest():
    fx = os.path.join(C.ROOT, "tests", "fixtures")
    rss = open(os.path.join(fx, "feed.rss"), "rb").read()
    atom = open(os.path.join(fx, "feed.atom"), "rb").read()
    a = parse_feed(rss, {}); b = parse_feed(atom, {})
    assert len(a) == 3 and a[0]["url"].startswith("https://example.com/") and a[0]["published"] == "2026-12-01T10:00:00Z", a
    assert len(b) == 2 and b[0]["url"] == "https://example.org/rel/v1.2" and b[0]["published"].startswith("2026-12-01"), b
    try:
        parse_feed(b'<?xml version="1.0"?><!DOCTYPE x [<!ENTITY a "b">]><rss/>', {}); raise SystemExit("entity not rejected")
    except ValueError:
        pass
    # end-to-end with injected fetcher into temp paths
    import tempfile
    d = tempfile.mkdtemp()
    t0 = C.parse_ts("2026-12-02T00:00:00Z")   # fixtures are dated 2026-11-20..12-01: pin the clock so the 7-day prune cannot age them out
    calls = []
    def fetch(url, etag, lm):
        calls.append((url, etag))
        if url.endswith("topstories.json"): return 200, {}, b"[1,2]"
        if "item/1.json" in url: return 200, {}, json.dumps({"id": 1, "type": "story", "title": "Claude gets new thing", "url": "https://example.com/a?utm_source=x", "score": 180, "descendants": 77, "time": 1796119200}).encode()
        if "item/2.json" in url: return 200, {}, json.dumps({"id": 2, "type": "story", "title": "Cooking tips", "url": "https://x.org/c", "score": 5, "time": 1796119200}).encode()
        if url.endswith("rss"): return (304, {}, b"") if etag else (200, {"etag": "W/1"}, rss)
        return 200, {}, atom
    import types
    srcs = [{"id": "t-rss", "org": "t", "category": "official_blog", "lang": "en", "kind": "rss", "url": "https://t/rss", "max_items": 10},
            {"id": "t-atom", "org": "t2", "category": "release_notes", "lang": "en", "kind": "atom", "url": "https://t/atom", "max_items": 10, "must_match": "v1\\.2"},
            {"id": "t-hn", "org": "hn", "category": "community", "lang": "en", "kind": "hn", "url": "https://hn/v0/topstories.json", "must_match": "claude|gpt"}]
    orig = C.load
    real = os.path.join(C.ROOT, "sources.json")
    C.load = lambda p, default=None: {"sources": srcs} if p == real else orig(p, default)
    try:
        ip, hp, cp = os.path.join(d, "i.json"), os.path.join(d, "h.json"), os.path.join(d, "c.json")
        log, ch = run(fetch=fetch, items_path=ip, health_path=hp, cache_path=cp, now=t0)
        items = json.load(open(ip))["items"]
        assert ch and len(items) == 3 + 1 + 1, (len(items), log)
        hn = [i for i in items if i["source"] == "t-hn"]
        assert len(hn) == 1 and hn[0]["hn"]["points"] == 175, hn
        log2, ch2 = run(fetch=fetch, items_path=ip, health_path=hp, cache_path=cp, now=t0)
        assert not ch2, "second identical run must not change files: %s" % log2
        assert any(e == "W/1" for _, e in calls), "conditional GET sends ETag"
        # failures persist + auto-disable; failed parse does not store ETag
        bad_src = [{"id": "dead", "org": "d", "category": "official_blog", "lang": "en", "kind": "rss", "url": "https://t/dead", "max_items": 5}]
        C.load = lambda p, default=None: {"sources": bad_src} if p == real else orig(p, default)
        junk = lambda url, etag, lm: (200, {"etag": "BAD"}, b"<rss><channel><item>")
        for _ in range(MAX_FAILS):
            run(fetch=junk, force=True, items_path=ip, health_path=hp, cache_path=cp, now=t0)
        assert json.load(open(hp)).get("dead", {}).get("disabled") is True, json.load(open(hp))
        assert json.load(open(cp))["dead"].get("etag") != "BAD", "ETag stored after failed parse"
    finally:
        C.load = orig
    print("crawl selftest OK")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        selftest(); sys.exit(0)
    only = set(a[a.index("--only") + 1].split(",")) if "--only" in a else None
    ms = int(a[a.index("--max-sources") + 1]) if "--max-sources" in a else None
    log, changed = run(only, "--force" in a, ms)
    print("\n".join(log)); print("changed" if changed else "no changes")
