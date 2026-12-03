"""Video companion block for articles made from our own videos (stdlib only).

Used by site/build.py for articles whose front matter has `video: <dir>`; the data lives in
site/static/video/<dir>/video.json (+ stills *.webp, poster/thumb) written by scripts/video_to_post.py.

Gives build_article():
  hooks  {"{{video}}": html, "{{still:N}}": html}   placeholders that md() emits as raw blocks
  ld     [VideoObject with Clip chapters]           only when a YouTube id + upload date exist
  og     "/img/og/<lang>-<slug>-video.jpg"          the video thumbnail as the OG image
  js     tiny facade script (no YouTube request until the reader clicks: Lighthouse stays >= 0.95)
  css    layout rules on the site tokens only (--r, --bd, --s1, --muted); no new colours
Embeds use the privacy-enhanced host youtube-nocookie.com (site CSP frame-src must allow it).
"""
import html, json, os, shutil

esc = html.escape
UI = {   # facade strings per site language (the 5 channel languages)
    "vi": ("Xem video", "Video sẽ hiển thị khi phát hành", "Các chương trong video", "Phát video trên trang này (YouTube, chế độ bảo mật nâng cao)"),
    "en": ("Watch the video", "The video appears here when it is published", "Chapters in the video", "Play the video on this page (YouTube, privacy-enhanced mode)"),
    "pt": ("Assistir ao vídeo", "O vídeo aparece aqui quando for publicado", "Capítulos do vídeo", "Reproduzir o vídeo nesta página (YouTube, modo de privacidade aprimorada)"),
    "de": ("Video ansehen", "Das Video erscheint hier nach der Veröffentlichung", "Kapitel im Video", "Video auf dieser Seite abspielen (YouTube, erweiterter Datenschutzmodus)"),
    "fr": ("Voir la vidéo", "La vidéo apparaîtra ici à sa publication", "Chapitres de la vidéo", "Lire la vidéo sur cette page (YouTube, mode de confidentialité renforcée)"),
}

CSS = (".vid{margin:1.6em 0}.vid-f{display:block;position:relative;border-radius:var(--r);overflow:hidden;border:1px solid var(--bd);background:var(--s1)}"
       ".vid-f img{display:block;width:100%;height:auto}.vid-p{position:absolute;inset-inline-start:50%;top:50%;transform:translate(-50%,-50%)}"
       "[dir=rtl] .vid-p{transform:translate(50%,-50%)}.vid iframe{display:block;width:100%;height:auto;aspect-ratio:16/9;border:0;border-radius:var(--r)}"
       ".vid-ch{margin:.8em 0 0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:4px 16px;font-size:.92rem}"
       ".vid-ch a{text-decoration:none}.vid-ch span{font-family:var(--mono);color:var(--muted);margin-inline-end:8px}")

JS = ("(function(){function play(a,t){var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.yt+'?autoplay=1&rel=0'+(t?'&start='+t:'');"
      "f.title=a.dataset.title;f.width=1280;f.height=720;f.allow='accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';f.allowFullscreen=true;"
      "f.setAttribute('referrerpolicy','strict-origin-when-cross-origin');a.replaceWith(f);return f}"
      "document.querySelectorAll('.vid').forEach(function(v){var a=v.querySelector('a[data-yt]');if(!a)return;var id=a.dataset.yt,ti=a.dataset.title;"
      "a.addEventListener('click',function(e){e.preventDefault();play(a,0)});"
      "v.querySelectorAll('[data-seek]').forEach(function(c){c.addEventListener('click',function(e){e.preventDefault();var cur=v.querySelector('iframe'),t=c.dataset.seek;"
      "if(cur){cur.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0&start='+t}else{play(a,t)}v.scrollIntoView({behavior:'smooth',block:'start'})})})})})();")


def ts(t):
    t = int(round(float(t)))
    return "%d:%02d:%02d" % (t // 3600, t % 3600 // 60, t % 60) if t >= 3600 else "%d:%02d" % (t // 60, t % 60)


def iso_dur(t):
    t = int(round(float(t)))
    return "PT%s%dM%dS" % ("%dH" % (t // 3600) if t >= 3600 else "", t % 3600 // 60, t % 60)


def load(root, a):
    d = os.path.join(root, "static", "video", a["video"])
    p = os.path.join(d, "video.json")
    return (json.load(open(p, encoding="utf-8")), d) if os.path.exists(p) else (None, d)


def extras(lang, a, root, out, all_files, base):
    """Everything build_article needs for one article with `video:`; None if the data folder is missing."""
    v, src = load(root, a)
    if not v:
        return None
    ui = UI.get(lang, UI["en"])
    rel = "/img/v/%s/" % a["video"]
    os.makedirs(os.path.join(out, rel.strip("/")), exist_ok=True)
    for fn in [v["poster"]] + [s["file"] for s in v.get("stills", [])]:
        shutil.copy(os.path.join(src, fn), os.path.join(out, rel.strip("/"), fn))
        all_files.add(rel + fn)
    og = None
    if v.get("og"):
        og = "/img/og/%s-%s-video.jpg" % (lang, a["slug"])
        os.makedirs(os.path.join(out, "img", "og"), exist_ok=True)
        shutil.copy(os.path.join(src, v["og"]), os.path.join(out, og.lstrip("/")))
        all_files.add(og)
    yt, title, dur = v.get("youtube_id", ""), v["title"], v["duration"]
    poster = '<img src="%s%s" width="1280" height="720" alt="%s" loading="lazy" decoding="async">' % (rel, v["poster"], esc(title))
    if yt:
        face = ('<a class="vid-f" href="https://www.youtube.com/watch?v=%s" data-yt="%s" data-title="%s" aria-label="%s">%s<span class="btn primary vid-p">&#9654; %s (%s)</span></a>'
                % (esc(yt), esc(yt), esc(title), esc(ui[3]), poster, esc(ui[0]), ts(dur)))
        chap = "".join('<li><a href="https://www.youtube.com/watch?v=%s&amp;t=%ds" data-seek="%d"><span>%s</span>%s</a></li>' % (esc(yt), int(c["t"]), int(c["t"]), ts(c["t"]), esc(c["title"]))
                       for c in v["chapters"])
    else:   # draft / not yet public: poster only, no link to a private video
        face = '<div class="vid-f">%s<span class="btn vid-p">%s</span></div>' % (poster, esc(ui[1]))
        chap = "".join("<li><span>%s</span>%s</li>" % (ts(c["t"]), esc(c["title"])) for c in v["chapters"])
    hooks = {"{{video}}": '<figure class="vid">%s<figcaption><ol class="vid-ch" aria-label="%s">%s</ol></figcaption></figure>' % (face, esc(ui[2]), chap)}
    for i, s in enumerate(v.get("stills", []), 1):
        hooks["{{still:%d}}" % i] = ('<figure class="fig"><img src="%s%s" width="%d" height="%d" alt="%s" loading="lazy" decoding="async"><figcaption>%s</figcaption></figure>'
                                    % (rel, s["file"], s["w"], s["h"], esc(s["alt"]), esc(s["caption"])))
    ld = []
    if yt and v.get("upload_date"):
        page = base + a["url"]
        ld.append({"@context": "https://schema.org", "@type": "VideoObject", "name": title, "description": a.get("description", ""),
                   "thumbnailUrl": [base + (og or rel + v["poster"])], "uploadDate": v["upload_date"], "duration": iso_dur(dur),
                   "embedUrl": "https://www.youtube.com/embed/%s" % yt, "url": "https://www.youtube.com/watch?v=%s" % yt, "inLanguage": v.get("hreflang", lang),
                   "isPartOf": {"@type": "WebPage", "@id": page},
                   "hasPart": [{"@type": "Clip", "name": c["title"], "startOffset": int(c["t"]), "endOffset": int(c["end"]),
                                "url": "https://www.youtube.com/watch?v=%s&t=%ds" % (yt, int(c["t"]))} for c in v["chapters"]]})
    return {"hooks": hooks, "ld": ld, "og": og, "js": JS if yt else "", "css": CSS}
