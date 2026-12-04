"""Video companion block for articles made from our own videos (stdlib only).

Used by site/build.py for articles whose front matter has `video: <dir>`; the data lives in
site/static/video/<dir>/video.json (+ stills *.webp, poster/thumb) written by scripts/video_to_post.py.

Nothing video-related is shown until the video is public: needs youtube_id (11 chars) AND upload_date (= public time, UTC) <= build time.
Public videos are also listed in /sitemap-video.xml (write_sitemap).

Gives build_article():
  hooks  {"{{video}}": html, "{{still:N}}": html}   placeholders that md() emits as raw blocks
  ld     [VideoObject with Clip chapters]           only when a YouTube id + upload date exist
  og     "/img/og/<lang>-<slug>-video.jpg"          the video thumbnail as the OG image
  js     tiny facade script (no YouTube request until the reader clicks: Lighthouse stays >= 0.95)
  css    layout rules on the site tokens only (--r, --bd, --s1, --muted); no new colours
Embeds use the privacy-enhanced host youtube-nocookie.com (site CSP frame-src must allow it).
"""
import html, json, os, re, shutil
from datetime import datetime, timezone

esc = html.escape
UI = {   # facade strings per site language: watch, (unused), chapters, play (privacy note)
    "vi": ("Xem video", "", "Các chương trong video", "Phát video trên trang này (YouTube, chế độ bảo mật nâng cao)"),
    "en": ("Watch the video", "", "Chapters in the video", "Play the video on this page (YouTube, privacy-enhanced mode)"),
    "pt": ("Assistir ao vídeo", "", "Capítulos do vídeo", "Reproduzir o vídeo nesta página (YouTube, modo de privacidade aprimorada)"),
    "de": ("Video ansehen", "", "Kapitel im Video", "Video auf dieser Seite abspielen (YouTube, erweiterter Datenschutzmodus)"),
    "fr": ("Voir la vidéo", "", "Chapitres de la vidéo", "Lire la vidéo sur cette page (YouTube, mode de confidentialité renforcée)"),
    "es": ("Ver el vídeo", "", "Capítulos del vídeo", "Reproducir el vídeo en esta página (YouTube, modo de privacidad mejorada)"),
    "id": ("Tonton video", "", "Bab dalam video", "Putar video di halaman ini (YouTube, mode privasi yang disempurnakan)"),
    "hi": ("वीडियो देखें", "", "वीडियो के अध्याय", "इसी पेज पर वीडियो चलाएँ (YouTube, बेहतर निजता मोड)"),
    "ja": ("動画を見る", "", "動画のチャプター", "このページで動画を再生（YouTube、プライバシー強化モード）"),
    "ko": ("동영상 보기", "", "동영상 챕터", "이 페이지에서 동영상 재생(YouTube, 개인정보 보호 강화 모드)"),
    "ru": ("Смотреть видео", "", "Разделы видео", "Воспроизвести видео на этой странице (YouTube, режим повышенной конфиденциальности)"),
    "tr": ("Videoyu izle", "", "Videodaki bölümler", "Videoyu bu sayfada oynat (YouTube, gelişmiş gizlilik modu)"),
    "it": ("Guarda il video", "", "Capitoli del video", "Riproduci il video in questa pagina (YouTube, modalità di privacy avanzata)"),
    "ar": ("شاهد الفيديو", "", "فصول الفيديو", "تشغيل الفيديو في هذه الصفحة (YouTube، وضع الخصوصية المحسّن)"),
    "th": ("ดูวิดีโอ", "", "บทในวิดีโอ", "เล่นวิดีโอในหน้านี้ (YouTube โหมดความเป็นส่วนตัวขั้นสูง)"),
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


SITEMAP = {}   # page url -> entry; filled by extras() for public videos only


def is_public(v, now=None):
    now = now or os.environ.get("BUILD_NOW") or os.environ.get("BUILD_DATE") or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M")
    when = str(v.get("upload_date") or "")
    return bool(re.fullmatch(r"[A-Za-z0-9_-]{11}", v.get("youtube_id") or "") and when and when[:16] <= now[:16])


def write_sitemap(write, base):
    """/sitemap-video.xml (only when at least one video is public); returns True if written."""
    if not SITEMAP:
        return False
    x = lambda t: html.escape(str(t), quote=True)
    rows = "".join("<url><loc>%s</loc><video:video><video:thumbnail_loc>%s</video:thumbnail_loc><video:title>%s</video:title><video:description>%s</video:description>"
                   "<video:player_loc>https://www.youtube.com/embed/%s</video:player_loc><video:duration>%d</video:duration><video:publication_date>%s</video:publication_date></video:video></url>"
                   % (x(page), x(e["thumb"]), x(e["title"]), x(e["desc"]), x(e["yt"]), e["dur"], x(e["date"])) for page, e in sorted(SITEMAP.items()))
    write("sitemap-video.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">%s</urlset>' % rows)
    return True


def w3c(d):
    """YYYY-MM-DD stays; a UTC date-time gets seconds + Z."""
    return d[:16] + ":00Z" if len(d) >= 16 else d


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
    live = is_public(v)
    og = None
    if live and v.get("og"):
        og = "/img/og/%s-%s-video.jpg" % (lang, a["slug"])
        os.makedirs(os.path.join(out, "img", "og"), exist_ok=True)
        shutil.copy(os.path.join(src, v["og"]), os.path.join(out, og.lstrip("/")))
        all_files.add(og)
    yt, title, dur = v.get("youtube_id", ""), v["title"], v["duration"]
    chapters = v.get("chapters", [])
    hooks = {"{{video}}": ""}   # not public yet / no id: show nothing
    if live:
        poster = '<img src="%s%s" width="1280" height="720" alt="%s" loading="lazy" decoding="async">' % (rel, v["poster"], esc(title))
        face = ('<a class="vid-f" href="https://www.youtube.com/watch?v=%s" data-yt="%s" data-title="%s" aria-label="%s: %s">%s<span class="btn primary vid-p">&#9654; %s (%s)</span></a>'
                % (esc(yt), esc(yt), esc(title), esc(ui[3]), esc(title), poster, esc(ui[0]), ts(dur)))
        chap = "".join('<li><a href="https://www.youtube.com/watch?v=%s&amp;t=%ds" data-seek="%d"><span>%s</span>%s</a></li>' % (esc(yt), int(c["t"]), int(c["t"]), ts(c["t"]), esc(c["title"]))
                       for c in chapters)
        caption = '<figcaption><ol class="vid-ch" aria-label="%s">%s</ol></figcaption>' % (esc(ui[2]), chap) if chap else ""
        hooks["{{video}}"] = '<figure class="vid">%s%s</figure>' % (face, caption)
    for i, s in enumerate(v.get("stills", []), 1):
        hooks["{{still:%d}}" % i] = ('<figure class="fig"><img src="%s%s" width="%d" height="%d" alt="%s" loading="lazy" decoding="async"><figcaption>%s</figcaption></figure>'
                                    % (rel, s["file"], s["w"], s["h"], esc(s["alt"]), esc(s["caption"])))
    ld = []
    if live:
        page = base + a["url"]
        thumb = base + (og or rel + v["poster"])
        desc = a.get("description", "") or title
        node = {"@context": "https://schema.org", "@type": "VideoObject", "name": title, "description": desc,
                "thumbnailUrl": [thumb], "uploadDate": w3c(v["upload_date"]), "duration": iso_dur(dur),
                "embedUrl": "https://www.youtube.com/embed/%s" % yt, "url": "https://www.youtube.com/watch?v=%s" % yt, "inLanguage": v.get("hreflang", lang),
                "isPartOf": {"@type": "WebPage", "@id": page}}
        if chapters:
            node["hasPart"] = [{"@type": "Clip", "name": c["title"], "startOffset": int(c["t"]), "endOffset": int(c["end"]),
                                "url": "https://www.youtube.com/watch?v=%s&t=%ds" % (yt, int(c["t"]))} for c in chapters]
        ld.append(node)
        SITEMAP[page] = {"thumb": thumb, "title": title, "desc": desc[:2048], "yt": yt, "dur": int(round(float(dur))), "date": w3c(v["upload_date"])}
    return {"hooks": hooks, "ld": ld, "og": og, "js": JS if live else "", "css": CSS if live else ""}
