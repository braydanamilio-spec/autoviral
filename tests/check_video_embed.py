#!/usr/bin/env python3
"""Selftest: video embed (site/video_block.py) and scripts/attach_video.py. No network, no site build."""
import json, os, sys, tempfile
import xml.dom.minidom

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(R, "site"), os.path.join(R, "scripts")]
import video_block as VB
import attach_video as AV

os.environ["BUILD_NOW"] = "2026-12-04T12:00"
with tempfile.TemporaryDirectory() as t:
    art = os.path.join(t, "site", "content", "vi", "articles")
    os.makedirs(art)
    open(os.path.join(art, "x.md"), "w", encoding="utf-8").write("---\ntitle: Tiêu đề <A&B>\n---\nMở bài.\n\n## Một\nNội dung.\n")
    poster = os.path.join(t, "p.webp")
    open(poster, "wb").write(b"RIFF")
    AV.attach(t, "vi/x", "abcdefghijk", "2026-12-04T11:00", 75, poster, send=True)
    md = open(os.path.join(art, "x.md"), encoding="utf-8").read()
    assert "video: vi-x\n" in md and md.index("{{video}}") < md.index("## Một")
    site, out = os.path.join(t, "site"), os.path.join(t, "public")
    a = {"video": "vi-x", "slug": "x", "url": "/vi/guides/x/", "description": "Mô tả"}
    jp = os.path.join(site, "static", "video", "vi-x", "video.json")
    base = json.load(open(jp, encoding="utf-8"))

    def run(**kw):
        json.dump(dict(base, **kw), open(jp, "w", encoding="utf-8"))
        VB.SITEMAP.clear()
        return VB.extras("vi", a, site, out, set(), "https://example.test")

    for hidden in ({"youtube_id": ""}, {"upload_date": ""}, {"upload_date": "2026-12-05T00:00"}, {"youtube_id": "bad"}):
        r = run(**hidden)
        assert r["hooks"]["{{video}}"] == "" and not r["ld"] and not r["js"] and not VB.SITEMAP, hidden
        assert VB.write_sitemap(lambda *x: 1 / 0, "") is False

    r = run()
    h = r["hooks"]["{{video}}"]
    assert "<iframe" not in h and "ytimg" not in h and 'src="/img/v/vi-x/poster.webp"' in h   # nothing from YouTube before the click
    assert "youtube-nocookie.com" in r["js"] and "Xem video" in h
    assert r["ld"][0]["@type"] == "VideoObject" and r["ld"][0]["uploadDate"] == "2026-12-04T11:00:00Z"
    got = {}
    assert VB.write_sitemap(lambda n, c: got.update({n: c}), "")
    doc = xml.dom.minidom.parseString(got["sitemap-video.xml"])
    assert doc.getElementsByTagName("video:title")[0].firstChild.data == "Tiêu đề <A&B>"

langs = ["en", "vi", "pt", "de", "fr", "es", "id", "hi", "ja", "ko", "ru", "tr", "it", "ar", "th"]
assert all(l in VB.UI for l in langs)
print("video embed OK")
