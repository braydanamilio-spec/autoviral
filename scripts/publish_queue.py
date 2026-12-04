#!/usr/bin/env python3
"""Daily publishing queue with owner approval (stdlib). docs/CONTENT-PLAN.md.

An article goes live only if it is in site/content/approved-legacy.txt (scheduled before this rule) OR has front matter
`approved: <date + owner note>` (or is a video companion with `status: published`, already owner-approved by video_to_post)
AND scores >= the SEO gate. site-deploy runs `hold` before the build, so anything else is simply not built. No backfill.

  publish_queue.py apply-draft vi/<slug> --owner "..." [--send]   replace an article with its approved upgrade (site/drafts)
  publish_queue.py status                              queue and runway per language
  publish_queue.py approve vi/<slug> --owner "chat 2026-12-05: ok" [--at 2026-12-09T01:00] [--send]
  publish_queue.py hold [--apply]                      list (or, in CI only, push out) unapproved/failing articles
  publish_queue.py video-due                           append to site/due-now.txt articles whose video just turned public"""
import argparse, collections, datetime as dt, json, os, re, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "scripts"))
import seo_gate as G

HELD = "2099-01-01T00:00"
LEGACY = os.path.join(R, "site", "content", "approved-legacy.txt")


def now():
    return os.environ.get("BUILD_NOW") or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")


def path(key):
    lang, slug = key.split("/", 1)
    return os.path.join(R, "site", "content", lang, "articles", slug + ".md")


def legacy():
    return {x.strip() for x in open(LEGACY, encoding="utf-8") if x.strip() and not x.startswith("#")} if os.path.exists(LEGACY) else set()


def approved(meta):
    return bool(meta.get("approved", "").strip()) or (meta.get("status") == "published" and bool(meta.get("video")))


def when(meta):
    return meta.get("publish_at") or ((meta["publish_date"] + "T00:00") if meta.get("publish_date") else "")


def problems(arts=None, old=None):
    """{key: reason} for non-legacy articles that would be built but must not be."""
    arts = G.load() if arts is None else arts
    old = legacy() if old is None else old
    pairs = {}
    for a in arts:
        pairs.setdefault(a["id"], set()).add(a["lang"])
    bad = {}
    for a in arts:
        if a["key"] in old or when(a["meta"]) >= "2099":
            continue
        if not approved(a["meta"]):
            bad[a["key"]] = "not approved by the owner"
        else:
            s = G.score(a, pairs)["score"]
            if s < 85:
                bad[a["key"]] = "SEO gate %d < 85" % s
    return bad


def set_meta(text, key, value):
    _, head, body = text.split("---\n", 2)
    line = "%s: %s" % (key, value)
    head, n = re.subn(r"(?m)^%s:.*$" % key, lambda m: line, head)
    return "---\n" + head + ("" if n else line + "\n") + "---\n" + body


def next_slot(lang, arts, per_day):
    from_ = dt.date.fromisoformat(now()[:10])
    used = collections.Counter(when(a["meta"])[:10] for a in arts if a["lang"] == lang and when(a["meta"]))
    hour = json.load(open(os.path.join(R, "site", "calendar.json"), encoding="utf-8"))["hours_utc"].get(lang, 12)
    d = from_ + dt.timedelta(days=1)
    while used[d.isoformat()] >= per_day:
        d += dt.timedelta(days=1)
    return "%sT%02d:00" % (d.isoformat(), hour)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cmd", choices=["status", "approve", "hold", "video-due", "apply-draft"])
    p.add_argument("key", nargs="?")
    p.add_argument("--owner", default="")
    p.add_argument("--at", default="")
    p.add_argument("--per-day", type=int, default=2)
    p.add_argument("--send", action="store_true")
    p.add_argument("--apply", action="store_true")
    o = p.parse_args()
    arts = G.load()
    if o.cmd == "status":
        for lang in sorted({a["lang"] for a in arts}):
            fut = sorted(when(a["meta"]) for a in arts if a["lang"] == lang and now() < when(a["meta"]) < "2099")
            held = [a["key"] for a in arts if a["lang"] == lang and when(a["meta"]) >= "2099"]
            print("%s: queued %d (until %s), waiting for approval: %s" % (lang, len(fut), fut[-1][:10] if fut else "-", ", ".join(held) or "none"))
    elif o.cmd == "approve":
        a = next((a for a in arts if a["key"] == o.key), None)
        if not a or not o.owner.strip():
            sys.exit("need an existing <lang>/<slug> and --owner \"<the owner's approval>\"")
        pairs = {}
        for x in arts:
            pairs.setdefault(x["id"], set()).add(x["lang"])
        r = G.score(a, pairs)
        if r["score"] < 85:
            sys.exit("SEO gate %d < 85, not approvable: %s" % (r["score"], " | ".join(r["fixes"])))
        at = o.at or next_slot(a["lang"], [x for x in arts if x is not a], o.per_day)
        if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d", at) or at <= now():
            sys.exit("--at must be a future UTC time YYYY-MM-DDTHH:MM (no backdating)")
        print("%s %s at %s UTC" % ("APPROVE" if o.send else "DRY-RUN approve", o.key, at))
        if o.send:
            f = path(o.key)
            t = set_meta(open(f, encoding="utf-8").read(), "publish_at", at)
            t = set_meta(t, "approved", "%s %s" % (now()[:10], o.owner.strip().replace("\n", " ")))
            open(f, "w", encoding="utf-8").write(t)
    elif o.cmd == "apply-draft":
        d = next((a for a in G.load_drafts() if a["key"] == o.key), None)
        old = next((a for a in arts if a["key"] == o.key), None)
        if not d or not old or not o.owner.strip():
            sys.exit("need a draft site/drafts/<lang>/<slug>.md of an existing article and --owner \"<the owner's approval>\"")
        pairs = {}
        for x in arts:
            pairs.setdefault(x["id"], set()).add(x["lang"])
        r = G.score(d, pairs)
        if r["score"] < 85:
            sys.exit("SEO gate %d < 85: %s" % (r["score"], " | ".join(r["fixes"])))
        print("%s %s (publish_at stays %s)" % ("APPLY" if o.send else "DRY-RUN apply", o.key, when(old["meta"])))
        if o.send:
            t = open(d["path"], encoding="utf-8").read()
            for k in ("date", "publish_at"):
                if old["meta"].get(k):
                    t = set_meta(t, k, old["meta"][k])
            t = set_meta(t, "updated", now()[:10])
            t = set_meta(t, "approved", "%s %s" % (now()[:10], o.owner.strip().replace("\n", " ")))
            open(path(o.key), "w", encoding="utf-8").write(t)
            os.remove(d["path"])
    elif o.cmd == "hold":
        bad = problems(arts)
        for k, why in sorted(bad.items()):
            print("::warning title=held %s::%s" % (k, why))
            if o.apply:
                if not os.environ.get("CI"):
                    sys.exit("--apply rewrites files: CI only")
                f = path(k)
                open(f, "w", encoding="utf-8").write(set_meta(open(f, encoding="utf-8").read(), "publish_at", HELD))
        print("held: %d" % len(bad))
    else:
        t = dt.datetime.strptime(now(), "%Y-%m-%dT%H:%M")
        since = (t - dt.timedelta(hours=3, minutes=30)).strftime("%Y-%m-%dT%H:%M")
        base = json.load(open(os.path.join(R, "site", "config.json"), encoding="utf-8"))["base_url"].rstrip("/")
        urls = []
        for a in arts:
            f = os.path.join(R, "site", "static", "video", a["meta"].get("video") or "-", "video.json")
            if os.path.exists(f):
                u = str(json.load(open(f, encoding="utf-8")).get("upload_date", ""))[:16]
                if since < u <= now() and when(a["meta"]) <= now():
                    urls.append(base + a["url"])
        if urls:
            open(os.path.join(R, "site", "due-now.txt"), "a", encoding="utf-8").write("".join(u + "\n" for u in urls))
        print("video-due: %d" % len(urls))


if __name__ == "__main__":
    main()
