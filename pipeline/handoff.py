#!/usr/bin/env python3
"""Hand-off of APPROVED artifacts to the existing renderers/site (does not edit build.py/render*.py):
  article -> site/content/<lang>/articles/<slug>.md   (only for languages that have a site/content/<lang> folder; others -> pipeline/data/export/)
  short   -> render/news-<story>.<lang>.json          (render.py / render.yml slug = news-<story>)
  long    -> render/long/news-<story>.<lang>.json     (render_long.py / render-long.yml slug = news-<story>)
Prints the render commands. Usage: handoff.py [--dry] | handoff.py --selftest"""
from __future__ import annotations
import json, os, re, sys, tempfile
import common as C
import keywords as K
import state as ST

G = K.G


def front_matter(story_id, a, lang, today):
    d = lambda s: re.sub(r"\s+", " ", s).replace("\n", " ").strip()
    return "---\nid: %s\ntitle: %s\ndescription: %s\ndate: %s\norder: 500\nrelated: \n---\n\n" % ("n-" + story_id[2:], d(a["title"]), d(a["description"]), today)


def build_short(story, b, lang, cfg):
    s = b["short"]
    return {"lang": lang, "voice": "Samantha", "tts": "edge", "series": cfg["series"][lang] + " · " + cfg["channels"][lang].upper()[:22], "ep": "NEWS",
            "title": s["title"], "steps": s["steps"], "scenes": s["scenes"], "news": {"story": story, "ai_disclosure": True}}


def build_long(story, b, lang, cfg):
    L = b["long"]
    return {"lang": lang, "tts": "edge", "voice": None, "series": cfg["series"][lang], "ep": "NEWS", "title": L["title"], "thumb": L["thumb"], "chapters": L["chapters"]}


def run(dry=False, repo=C.REPO, data=C.DATA, today=None, only=None):
    cfg = C.load(os.path.join(C.ROOT, "config.json"))
    today = today or C.now().strftime("%Y-%m-%d")
    idx = ST.rebuild_index(data)[0]
    written, cmds = [], {"short": {}, "long": {}}
    for r in idx["artifacts"]:
        if r["state"] != "approved" or (only is not None and (r["story_id"], r["key"]) not in only):
            continue
        sid, lang, kind = r["story_id"], r["lang"], r["kind"]
        b = C.load(os.path.join(data, "items", sid, "draft.%s.json" % lang))
        if not b or b.get("fixture"):
            continue                                   # never hand off fixture/test drafts
        story = ST.load_story(sid, data)["story_id"]
        if kind == "article":
            a = b["article"]
            sdir = os.path.join(repo, "site", "content", lang, "articles")
            out = os.path.join(sdir if os.path.isdir(os.path.join(repo, "site", "content", lang)) else os.path.join(data, "export", lang), a["slug"] + ".md")
            body = front_matter(sid, a, lang, today) + a["body_md"].strip() + "\n"
        elif kind == "short":
            out, body = os.path.join(repo, "render", "news-%s.%s.json" % (sid, lang)), json.dumps(build_short(sid, b, lang, cfg), ensure_ascii=False, indent=1)
            cmds["short"].setdefault(sid, []).append(lang)
        else:
            out, body = os.path.join(repo, "render", "long", "news-%s.%s.json" % (sid, lang)), json.dumps(build_long(sid, b, lang, cfg), ensure_ascii=False, indent=1)
            cmds["long"].setdefault(sid, []).append(lang)
        written.append(out)
        if not dry:
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w", encoding="utf-8").write(body)
    lines = []
    for sid, ls in cmds["short"].items(): lines.append("gh workflow run render.yml -f slug=news-%s -f langs=\"%s\"" % (sid, " ".join(ls)))
    for sid, ls in cmds["long"].items(): lines.append("gh workflow run render-long.yml -f slug=news-%s -f langs=\"%s\"" % (sid, " ".join(ls)))
    return written, lines


def selftest():
    d = tempfile.mkdtemp(); repo = os.path.join(d, "repo"); data = os.path.join(d, "data")
    os.makedirs(os.path.join(repo, "site", "content", "en"))
    import draft
    GT = draft.GT; GT.LIMITS.update(article_words=60, short_chars=100, long_words=60)
    story, items = dict(draft.FIXTURE_STORY, id="s-hand0001"), draft.FIXTURE_ITEMS
    class Real(draft.FixtureProvider): name = "real"
    cfg = C.load(os.path.join(C.ROOT, "config.json"))
    draft.draft_story(story, items, Real(), ["en", "de"], base=data, cfg=cfg, sig=K.Signals(online=False, cache_path=os.path.join(d, "s.json")), log=lambda *a: None)
    assert handoff_none(repo, data)
    ST.bulk("s-hand0001", "*", "approved", "owner", base=data)
    w, cmds = run(repo=repo, data=data, today="2026-12-02")
    assert any(p.endswith(".md") and "site/content/en/articles" in p for p in w) and any("export/de" in p for p in w), w
    sj = json.load(open(os.path.join(repo, "render", "news-s-hand0001.en.json")))
    assert sj["scenes"][0]["v"] == "hook" and sj["tts"] == "edge" and len(sj["steps"]) == 4
    lj = json.load(open(os.path.join(repo, "render", "long", "news-s-hand0001.de.json")))
    assert lj["chapters"][0]["intro"] and cmds and "render-long.yml" in " ".join(cmds)
    md = open([p for p in w if p.endswith(".md") and "/en/" in p][0]).read()
    assert md.startswith("---\nid: n-hand0001\n") and "## What is new" in md
    print("handoff selftest OK")


def handoff_none(repo, data):
    return run(dry=True, repo=repo, data=data)[0] == []


if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest()
    else:
        w, cmds = run("--dry" in sys.argv)
        print("\n".join(w) or "nothing approved"); print("\n".join(cmds))
