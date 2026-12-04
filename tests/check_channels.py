#!/usr/bin/env python3
"""site/config.json channel links must match brand/manifest.json (offline). --live also checks the YouTube pages answer with the right name."""
import html, http.client, json, os, re, sys, urllib.request

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(R, "site", "config.json"), encoding="utf-8"))
man = json.load(open(os.path.join(R, "brand", "manifest.json"), encoding="utf-8"))["channels"]
yt, fb = cfg["youtube_channels"], cfg["facebook_pages"]
assert set(yt) == set(man), "youtube_channels languages differ from brand/manifest.json: %s" % (set(yt) ^ set(man))
for cid, ch in man.items():
    assert yt[cid] == ch["handle"], "%s: config %s != manifest %s" % (cid, yt[cid], ch["handle"])
    assert re.fullmatch(r"https://www\.facebook\.com/profile\.php\?id=\d+", fb.get(cid, "")), "%s: missing Facebook Page" % cid
assert len(set(yt.values())) == len(yt) and len(set(fb.values())) == len(fb), "two languages share a channel or Page"
if "--live" in sys.argv:
    for cid, h in yt.items():
        req = urllib.request.Request("https://www.youtube.com/" + h, headers={"User-Agent": "Mozilla/5.0", "Cookie": "SOCS=CAI"})
        m = None
        for _ in range(5):   # YouTube sometimes cuts the stream before the title
            try:
                with urllib.request.urlopen(req, timeout=30) as r:
                    try:
                        body = r.read()
                    except http.client.IncompleteRead as e:
                        body = e.partial
            except OSError:
                continue
            m = re.search(r'<meta property="og:title" content="([^"]*)"', body.decode("utf-8", "replace"))
            if m:
                break
        assert m and html.unescape(m.group(1)) == man[cid]["name"], "%s: %s shows %r" % (cid, h, m and m.group(1))
        print("ok", cid, h)
print("channels OK (%d)" % len(man))
