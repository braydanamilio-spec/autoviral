#!/usr/bin/env python3
"""Attach an uploaded YouTube video to an EXISTING article (stdlib; videos made by video_to_post.py do not need this).

  python3 scripts/attach_video.py <lang>/<article-slug> --yt <id> --public-at 2026-12-10T21:00 --duration 612 --poster thumb.webp [--title T] [--send]

--public-at is the video's public time in UTC: the site shows nothing before it (a rebuild after that time shows the player).
--poster is a 16:9 local image (self-hosted thumbnail; use .webp or .jpg, <= 200 KB). Dry-run unless --send."""
import argparse, json, os, re, shutil, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def attach(root, article, yt, public_at, duration, poster, title="", send=False):
    lang, _, slug = article.partition("/")
    md = os.path.join(root, "site", "content", lang, "articles", slug + ".md")
    if not (re.fullmatch(r"[a-z]{2}", lang) and re.fullmatch(r"[a-z0-9-]+", slug) and os.path.isfile(md)):
        sys.exit("article not found: " + article)
    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", yt):
        sys.exit("--yt must be the 11-character video id")
    if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d", public_at):
        sys.exit("--public-at must be YYYY-MM-DDTHH:MM (UTC)")
    ext = os.path.splitext(poster)[1].lower()
    if ext not in (".webp", ".jpg", ".jpeg") or not os.path.isfile(poster) or os.path.getsize(poster) > 200 * 1024:
        sys.exit("--poster must be an existing .webp/.jpg of at most 200 KB")
    text = open(md, encoding="utf-8").read()
    _, head, body = text.split("---\n", 2)
    if re.search(r"^video:", head, re.M):
        sys.exit("article already has a video: edit site/static/video/<dir>/video.json instead")
    title = title or re.search(r"^title: (.*)$", head, re.M).group(1).strip()
    name = "%s-%s" % (lang, slug)
    if "{{video}}" not in body:   # after the intro: before the first H2
        i = body.find("\n## ")
        body = body[:i] + "\n{{video}}\n" + body[i:] if i >= 0 else body.rstrip("\n") + "\n\n{{video}}\n"
    data = {"id": name, "title": title, "duration": float(duration), "chapters": [], "stills": [], "poster": "poster" + ext, "og": "",
            "youtube_id": yt, "upload_date": public_at, "hreflang": lang}
    print("%s %s: youtube %s, public %s UTC" % ("ATTACH" if send else "DRY-RUN", article, yt, public_at))
    if send:
        d = os.path.join(root, "site", "static", "video", name)
        os.makedirs(d, exist_ok=True)
        shutil.copy(poster, os.path.join(d, data["poster"]))
        json.dump(data, open(os.path.join(d, "video.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        open(md, "w", encoding="utf-8").write("---\n" + head + "video: %s\n" % name + "---\n" + body)
        print("files:", os.path.relpath(md, root), os.path.relpath(d, root))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("article")
    for f in ("--yt", "--public-at", "--duration", "--poster"):
        p.add_argument(f, required=True)
    p.add_argument("--title", default="")
    p.add_argument("--send", action="store_true")
    a = p.parse_args()
    attach(R, a.article, a.yt, a.public_at, a.duration, a.poster, a.title, a.send)
