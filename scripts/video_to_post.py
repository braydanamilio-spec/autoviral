#!/usr/bin/env python3
"""Video -> SEO blog post for aistepguide.com (stdlib; Pillow + ffmpeg only for the stills).

One post per video (one language per channel: pt-BR, en, de, fr, vi). Drafts live in
pipeline/data/posts/<slug>.<lang>/ and are NOT part of the site until the owner approved the video.

  build    --script render/long/<slug>.<lang>.json --words <words.json> --mp4 <mp4> --thumb <thumb.png>
           [--qc <post.json|qc.txt>] [--run <runId>] [--brief <brief.json>] [--example] [--no-net]
           -> pipeline/data/posts/<id>/{article.md, video.json, post.json, media/*.webp|jpg}; state draft_post;
              adds `post` to the video's item in pipeline/data/review/videos.json (same review queue as the video).
              Refuses unless QC POST >= 92 and pass; --example builds a demo draft anyway (marked, never publishable).
  approve  <id> [--owner-approved "<where/when the owner approved>"]   draft_post -> post_approved
           (needs the video item stage `approved` in videos.json, or the explicit owner note)
  publish  <id> --yt <videoId> [--fb <id>] [--publish-at ISO] [--send]
           post_approved -> published: copies article + media into site/content + site/static/video with
           publish_at (= the video's public time), adds the YouTube id to the embed. Dry-run unless --send.
  preview  <id> [--out DIR]   builds the site in a temp `git archive HEAD` copy with this draft, runs seo_audit
  status   [<id>]

Links: every URL from the script (sources[], scene src), the brief and URLs spoken/shown in the video must return
HTTP 200 (after redirects) on a host in config/video_post.json allow_domains; others are dropped, never invented.
"""
import argparse, datetime, difflib, glob, html, json, os, re, shutil, subprocess, sys, tempfile, urllib.error, urllib.parse, urllib.request

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS = os.path.join(R, "pipeline", "data", "posts")
QUEUE = os.path.join(R, "pipeline", "data", "review", "videos.json")
CFG = json.load(open(os.path.join(R, "config", "video_post.json"), encoding="utf-8"))
SITE_LANG = {"pt-BR": "pt", "en": "en", "de": "de", "fr": "fr", "vi": "vi"}
HREFLANG = {"pt": "pt-BR", "en": "en", "de": "de", "fr": "fr", "vi": "vi"}
BASE = json.load(open(os.path.join(R, "site", "config.json"), encoding="utf-8"))["base_url"].rstrip("/")
QC_MIN = 92.0
NOW = lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
TODAY = lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")

# ------------------------------------------------------------------ localized text (site languages of the 5 channels)
L = {
 "vi": {"part": "Phần {n}: {t}", "in_video": "Trong video: {a}–{b}", "take": "Điểm chính", "deeper": "Đi sâu hơn", "numbers": "Các con số trong video và nguồn",
        "cols": ("Con số", "Ý nghĩa", "Nguồn"), "verify_h": "Cách chúng tôi kiểm chứng", "faq": "Câu hỏi thường gặp", "read": "Đọc thêm trên AI Step Guide",
        "src": "nguồn", "level": "Người mới bắt đầu", "still_alt": "Khung hình trong video: {x}", "still_cap": "{c} (phút {t} trong video)",
        "intro2": "Trang này đi kèm video. Ngoài nội dung video, bạn có mốc thời gian từng chương, bảng số liệu kèm nguồn gốc, phần đi sâu cho người làm kỹ thuật và câu hỏi thường gặp.",
        "verify": "Mọi đường link trên trang được kiểm tra tự động ngày {d}: chỉ giữ link trả về HTTP 200 trên tên miền chính thức (tài liệu gốc, kho GitHub, bài báo khoa học). Con số nào không có nguồn kiểm chứng thì không đưa vào bảng.",
        "glance": "Video={dur}, {n} chương|Nguồn={k} tài liệu gốc|Kiểm chứng={d}", "faq_cmp": "{a} và {b} khác nhau thế nào?", "faq_stat": "{x}: con số này đến từ đâu?",
        "cta_re": r"đăng ký|nhấn chuông", "desc": "{t}. Tóm tắt từng chương, số liệu kèm nguồn và mẹo áp dụng ngay."},
 "en": {"part": "Part {n}: {t}", "in_video": "In the video: {a}–{b}", "take": "Key takeaways", "deeper": "Go deeper", "numbers": "The numbers in the video and their sources",
        "cols": ("Number", "What it means", "Source"), "verify_h": "How we verified this", "faq": "Frequently asked questions", "read": "Further reading on AI Step Guide",
        "src": "source", "level": "Beginner", "still_alt": "Frame from the video: {x}", "still_cap": "{c} ({t} in the video)",
        "intro2": "This page goes with the video. On top of the video you get chapter timestamps, a table of the numbers with their sources, a deeper section for technical readers and an FAQ.",
        "verify": "Every link on this page was checked automatically on {d}: we keep only links that return HTTP 200 on an official domain (primary docs, GitHub repositories, papers). Numbers without a verifiable source are left out of the table.",
        "glance": "Video={dur}, {n} chapters|Sources={k} primary documents|Verified={d}", "faq_cmp": "What is the difference between {a} and {b}?", "faq_stat": "{x}: where does this number come from?",
        "cta_re": r"subscribe", "desc": "{t}. Chapter-by-chapter summary, sourced numbers and tips you can apply today."},
 "pt": {"part": "Parte {n}: {t}", "in_video": "No vídeo: {a}–{b}", "take": "Pontos-chave", "deeper": "Para ir mais fundo", "numbers": "Os números do vídeo e suas fontes",
        "cols": ("Número", "O que significa", "Fonte"), "verify_h": "Como verificamos", "faq": "Perguntas frequentes", "read": "Leia também no AI Step Guide",
        "src": "fonte", "level": "Iniciante", "still_alt": "Quadro do vídeo: {x}", "still_cap": "{c} ({t} no vídeo)",
        "intro2": "Esta página acompanha o vídeo. Além do vídeo, você tem os tempos de cada capítulo, uma tabela com os números e suas fontes, uma seção mais técnica e perguntas frequentes.",
        "verify": "Todos os links desta página foram verificados automaticamente em {d}: mantemos só links que respondem HTTP 200 em domínios oficiais (documentação, repositórios GitHub, artigos científicos). Números sem fonte verificável ficam fora da tabela.",
        "glance": "Vídeo={dur}, {n} capítulos|Fontes={k} documentos primários|Verificado={d}", "faq_cmp": "Qual a diferença entre {a} e {b}?", "faq_stat": "{x}: de onde vem esse número?",
        "cta_re": r"inscreva|inscrever", "desc": "{t}. Resumo por capítulo, números com fonte e dicas para aplicar hoje."},
 "de": {"part": "Teil {n}: {t}", "in_video": "Im Video: {a}–{b}", "take": "Das Wichtigste", "deeper": "Für Fortgeschrittene", "numbers": "Die Zahlen im Video und ihre Quellen",
        "cols": ("Zahl", "Bedeutung", "Quelle"), "verify_h": "So haben wir geprüft", "faq": "Häufige Fragen", "read": "Weiterlesen auf AI Step Guide",
        "src": "Quelle", "level": "Einsteiger", "still_alt": "Standbild aus dem Video: {x}", "still_cap": "{c} ({t} im Video)",
        "intro2": "Diese Seite gehört zum Video. Zusätzlich zum Video bekommen Sie Zeitmarken pro Kapitel, eine Tabelle der Zahlen mit Quellen, einen vertiefenden Teil für Technikinteressierte und häufige Fragen.",
        "verify": "Alle Links auf dieser Seite wurden am {d} automatisch geprüft: Wir behalten nur Links, die auf einer offiziellen Domain HTTP 200 liefern (Primärdokumentation, GitHub-Repositorys, Fachartikel). Zahlen ohne prüfbare Quelle stehen nicht in der Tabelle.",
        "glance": "Video={dur}, {n} Kapitel|Quellen={k} Primärquellen|Geprüft={d}", "faq_cmp": "Was ist der Unterschied zwischen {a} und {b}?", "faq_stat": "{x}: Woher stammt diese Zahl?",
        "cta_re": r"abonnier", "desc": "{t}. Zusammenfassung pro Kapitel, belegte Zahlen und Tipps zum direkten Umsetzen."},
 "fr": {"part": "Partie {n} : {t}", "in_video": "Dans la vidéo : {a}–{b}", "take": "À retenir", "deeper": "Pour aller plus loin", "numbers": "Les chiffres de la vidéo et leurs sources",
        "cols": ("Chiffre", "Ce qu'il signifie", "Source"), "verify_h": "Comment nous avons vérifié", "faq": "Questions fréquentes", "read": "À lire aussi sur AI Step Guide",
        "src": "source", "level": "Débutant", "still_alt": "Image de la vidéo : {x}", "still_cap": "{c} ({t} dans la vidéo)",
        "intro2": "Cette page accompagne la vidéo. En plus de la vidéo, vous trouverez les repères de chaque chapitre, un tableau des chiffres avec leurs sources, une partie plus technique et une FAQ.",
        "verify": "Tous les liens de cette page ont été vérifiés automatiquement le {d} : nous ne gardons que les liens qui renvoient HTTP 200 sur un domaine officiel (documentation, dépôts GitHub, articles scientifiques). Les chiffres sans source vérifiable sont exclus du tableau.",
        "glance": "Vidéo={dur}, {n} chapitres|Sources={k} documents primaires|Vérifié le={d}", "faq_cmp": "Quelle différence entre {a} et {b} ?", "faq_stat": "{x} : d'où vient ce chiffre ?",
        "cta_re": r"abonne", "desc": "{t}. Résumé par chapitre, chiffres sourcés et conseils à appliquer tout de suite."},
}


def ts(t):
    t = int(round(float(t)))
    return "%d:%02d" % (t // 60, t % 60)


def slugify(s):
    s = s.replace("đ", "d").replace("Đ", "D")
    import unicodedata
    s = "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def words_count(t):   # same estimate as site/build.py words() for Latin scripts
    return len(re.findall(r"\w+", t, re.U))


def jload(p, default=None):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return default


def jsave(p, d):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + ".tmp"
    json.dump(d, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, p)


# ------------------------------------------------------------------ timing: scenes/chapters from the word timestamps
def scene_list(script):
    out = []
    for ci, ch in enumerate(script["chapters"]):
        for sc in ch["scenes"]:
            out.append((ci, sc))
    return out


def norm(w):
    return re.sub(r"[^\w]+", "", w.lower())


def align(script, words, duration):
    """Start/end per scene from words.json ([[word, start, end], ...]) via sequence alignment (robust to small mismatches)."""
    scenes = scene_list(script)
    toks = []
    for si, (_, sc) in enumerate(scenes):
        for w in sc.get("say", "").split():
            toks.append((si, norm(w)))
    wn = [norm(w[0]) for w in words]
    sm = difflib.SequenceMatcher(None, [t for _, t in toks], wn, autojunk=False)
    tmap = {}
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            tmap[a + k] = b + k
    start, end = {}, {}
    for ti, (si, _) in enumerate(toks):
        if ti in tmap:
            wi = tmap[ti]
            start.setdefault(si, words[wi][1])
            end[si] = words[wi][2]
    matched = len(tmap) / max(1, len(toks))
    times = []
    for si in range(len(scenes)):
        s = start.get(si)
        if s is None:   # interpolate from neighbours
            prev = max([end[k] for k in end if k < si] or [0.0])
            s = prev
        times.append([s, end.get(si, s)])
    return scenes, times, matched


def chapters(script, scenes, times, duration):
    out, prev_end = [], 0.0
    first = {}
    for si, (ci, _) in enumerate(scenes):
        first.setdefault(ci, si)
    for ci, ch in enumerate(script["chapters"]):
        si = first[ci]
        t = 0.0 if ci == 0 else min(times[si][0], times[si - 1][1] + 0.3)
        out.append({"t": round(t, 1), "title": ch["title"].strip()})
    for k, c in enumerate(out):
        c["end"] = out[k + 1]["t"] if k + 1 < len(out) else round(duration, 1)
    return out


# ------------------------------------------------------------------ links (allowlist + HTTP 200, never invented)
def allowed(host):
    host = (host or "").lower().split(":")[0]
    return any(host == d or host.endswith("." + d) for d in CFG["allow_domains"])


def check_url(u, no_net=False):
    r = {"url": u, "ok": False, "status": None, "final": None, "title": "", "verified": TODAY()}
    p = urllib.parse.urlparse(u)
    if p.scheme != "https" or not allowed(p.hostname):
        r["why"] = "not https / host not in allowlist"
        return r
    if no_net:
        r["why"] = "network check skipped (--no-net)"
        return r
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; AIStepGuide-LinkCheck/1.0; +%s)" % BASE, "Accept": "text/html,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=20) as f:
            r["status"], r["final"] = f.status, f.geturl()
            body = f.read(200000).decode("utf-8", "replace")
            m = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
            if m:
                r["title"] = re.sub(r"\s+", " ", html.unescape(m.group(1))).strip()[:120]
    except urllib.error.HTTPError as e:
        r["status"], r["why"] = e.code, "HTTP %d" % e.code
        return r
    except Exception as e:
        r["why"] = "network: %s" % type(e).__name__
        return r
    fh = urllib.parse.urlparse(r["final"]).hostname
    r["ok"] = r["status"] == 200 and allowed(fh)
    if not r["ok"]:
        r["why"] = "final host %s not allowed" % fh
    return r


URL_RE = re.compile(r"https://[A-Za-z0-9.-]+\.[a-z]{2,}(?:/[^\s)\]\"'<>,;]*)?")
GH_RE = re.compile(r"\bgithub\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")


def collect_urls(script, brief):
    urls = []
    for s in script.get("sources", []):
        urls.append(s["url"])
    for _, sc in scene_list(script):
        if sc.get("src"):
            urls.append(sc["src"])
        txt = json.dumps(sc, ensure_ascii=False)
        urls += URL_RE.findall(txt)
        urls += ["https://" + m.rstrip(".") for m in GH_RE.findall(txt)]
    for x in (brief or {}).get("links", []):
        urls.append(x["url"])
    urls += URL_RE.findall((brief or {}).get("expert_md", ""))
    seen, out = set(), []
    for u in urls:
        u = u.rstrip(".")
        if u not in seen:
            seen.add(u); out.append(u)
    return out


# ------------------------------------------------------------------ media (ffmpeg grab -> Pillow webp; runs in GitHub Actions)
def grab(mp4, t, png):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.2f" % t, "-i", mp4, "-frames:v", "1", png], check=True)


def to_webp(src, dst, w=1280):
    from PIL import Image
    im = Image.open(src).convert("RGB")
    if im.width != w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(dst, "WEBP", quality=78, method=6)
    return im.width, im.height


def to_jpg(src, dst):
    from PIL import Image
    im = Image.open(src).convert("RGB").resize((1280, 720), Image.LANCZOS)
    im.save(dst, "JPEG", quality=85, optimize=True, progressive=True)


def pick_stills(scenes, times, nmax=6):
    pri = {"compare": 0, "flow": 1, "stat": 2, "points": 3, "meter": 4}
    best = {}
    for si, (ci, sc) in enumerate(scenes):
        if ci == 0 or sc.get("v") not in pri:
            continue
        k = (pri[sc["v"]], -(times[si][1] - times[si][0]))
        if ci not in best or k < best[ci][0]:
            best[ci] = (k, si)
    chosen = sorted(si for _, si in best.values())
    return chosen[:nmax]


def scene_label(sc):
    v = sc.get("v")
    if v == "compare":
        return "%s: %s / %s" % (sc.get("title", ""), sc["left"]["title"], sc["right"]["title"])
    if v == "flow":
        return "%s: %s" % (sc.get("title", ""), " → ".join(sc.get("nodes", [])))
    if v in ("stat",):
        return "%s, %s" % (sc.get("value", ""), sc.get("label", ""))
    if v == "points":
        return "%s: %s" % (sc.get("title", ""), "; ".join(sc.get("items", [])))
    if v == "meter":
        return "%s: %s" % (sc.get("label", ""), sc.get("caption", ""))
    return sc.get("text") or sc.get("title") or ""


def flat_index(script):
    """scene index (scene_list order) -> render_long.flatten() index (chapter cards count as items)."""
    m, k, si = {}, 0, 0
    for ch in script["chapters"]:
        if not ch.get("intro"):
            k += 1
        for _ in ch["scenes"]:
            m[k] = si; k += 1; si += 1
    return m


def load_overlay(path, scenes, script):
    """HyperFrames expert overlay (render/hf_scenes/visuals/<slug>.<lang>.json, keyed by flattened scene index):
    when the video was rendered with hf=true these visuals replace the script scene on screen."""
    d = jload(path) if path and os.path.exists(path) else None
    if not d:
        return {}
    out, fm = {}, flat_index(script)
    for k, v in d.items():
        si = fm.get(int(k)) if k.isdigit() else None
        if si is not None and v.get("expect") in (None, scenes[si][1].get("v")):
            out[si] = v
    return out


def overlay_label(ov):
    t = ov.get("title", "")
    if ov.get("bars"):
        return "%s%s %s" % (t, "" if t.endswith("?") else ":", "; ".join("%s %s" % (b["label"], "{:,}".format(b["value"]).replace(",", ".")) for b in ov["bars"][:6]))
    if ov.get("parts"):
        return "%s: %s" % (t, "; ".join(str(p.get("label", "")) for p in ov["parts"][:6]))
    return t


def overlay_numbers(ov):
    """Only our own measurements (tiktoken) become table rows; vendor numbers need a verified link."""
    src = str(ov.get("src", ""))
    if not ov.get("bars") or "tiktoken" not in src:
        return None
    vals = " / ".join("%s %s" % (b["label"], b["value"]) for b in ov["bars"])
    return (vals, ov.get("title", ""), src)


ACRONYMS = {"AI", "API", "GPU", "CPU", "RAG", "LLM", "KV", "MCP", "SQL", "PDF", "URL", "JSON", "GPT", "UI", "VS", "K", "M"}


def cap_case(s):
    """On-screen titles are ALL CAPS: lowercase all-caps words (keep acronyms and words with digits), keep mixed-case words, capitalise the start."""
    out = []
    for w in s.split():
        core = w.strip(":,.·()")
        if core.isupper() and core not in ACRONYMS and not any(c.isdigit() for c in core):
            w = w.lower()
        elif core.upper() == "VS":
            w = w.lower()
        out.append(w)
    t = " ".join(out)
    return t[:1].upper() + t[1:]


# ------------------------------------------------------------------ article
def link_ok(links, u):
    for x in links:
        if x["url"] == u and x["ok"]:
            return x["final"] or u
    return None


def site_titles(lang):
    out = {}
    for f in glob.glob(os.path.join(R, "site", "content", lang, "articles", "*.md")):
        head = open(f, encoding="utf-8").read().split("\n---\n", 1)[0]
        m, t, p = re.search(r"^id:\s*(.+)$", head, re.M), re.search(r"^title:\s*(.+)$", head, re.M), re.search(r"^(?:publish_at|date):\s*(\S+)$", head, re.M)
        if m and t:
            out[m.group(1).strip()] = (t.group(1).strip(), (p.group(1) if p else "")[:10])
    return out


def compose(script, brief, links, scenes, times, chaps, stills, lang, pub_date, overlay=None):
    overlay = overlay or {}
    T = L[lang]
    brief = brief or {}
    cta = re.compile(T["cta_re"], re.I)
    out, notes = [], []
    first_say = scenes[0][1].get("say", "")
    out.append(brief.get("intro") or first_say)
    out.append(T["intro2"])
    out.append("{{video}}")
    still_at = {si: k + 1 for k, si in enumerate(stills)}
    nums = []
    n = 0
    for ci, ch in enumerate(script["chapters"]):
        idx = [si for si, (c, _) in enumerate(scenes) if c == ci]
        if ci == 0:   # intro chapter: its say lines become the opening paragraph (minus the first, already used)
            for si in idx[1:]:
                out.append(scenes[si][1].get("say", ""))
            continue
        n += 1
        out.append("## " + T["part"].format(n=n, t=ch["title"].strip()))
        out.append("*%s*" % T["in_video"].format(a=ts(chaps[ci]["t"]), b=ts(chaps[ci]["end"])))
        for si in idx:
            sc = scenes[si][1]
            say = " ".join(s for s in re.split(r"(?<=[.!?])\s+", sc.get("say", "")) if not cta.search(s)).strip()
            if say:
                out.append(say)
            v = sc.get("v")
            src = link_ok(links, sc["src"]) if sc.get("src") else None
            if v == "compare":
                a, b = sc["left"], sc["right"]
                rows = max(len(a["items"]), len(b["items"]))
                t = ["| %s | %s |" % (a["title"], b["title"]), "| --- | --- |"]
                for k in range(rows):
                    t.append("| %s | %s |" % ((a["items"] + [""] * rows)[k], (b["items"] + [""] * rows)[k]))
                out.append("\n".join(t))
            elif v == "points" and sc.get("items"):
                out.append("\n".join("- " + x for x in sc["items"]))
            elif v == "flow" and sc.get("nodes"):
                out.append("\n".join("%d. %s" % (k + 1, x) for k, x in enumerate(sc["nodes"])) + ("\n\n*%s*" % sc["caption"] if sc.get("caption") else ""))
            elif v == "stat" and sc.get("value"):
                out.append("> **%s**: %s%s" % (sc["value"], sc.get("label", ""), (" ([%s](%s))" % (T["src"], src)) if src else ""))
                if src and re.search(r"\d", sc["value"]):
                    nums.append((sc["value"], sc.get("label", ""), src))
            elif v == "quote" and sc.get("text"):
                out.append("> " + sc["text"])
            on = overlay_numbers(overlay[si]) if si in overlay else None
            if on:
                nums.append(on)
            if si in still_at:
                out.append("{{still:%d}}" % still_at[si])
    # expert layer (brief = written by the scriptwriter/editor, in the channel language; facts must carry verified links)
    out.append("## %s%s" % (T["deeper"], (": " + brief["expert_title"]) if brief.get("expert_title") else ""))
    if brief.get("expert_md"):
        md = brief["expert_md"]
        for u in URL_RE.findall(md):   # unverified links in the brief are unlinked (text kept), never published as links
            if not link_ok(links, u.rstrip(".")):
                md = re.sub(r"\[([^\]]+)\]\(%s\)" % re.escape(u), r"\1", md)
                notes.append("brief link dropped (not verified): " + u)
        out.append(md)
    else:
        notes.append("no expert_md in brief: the expert layer is only the numbers table (editor should add one)")
    if nums:
        out.append("### " + T["numbers"])
        c = T["cols"]
        out.append("\n".join(["| %s | %s | %s |" % c, "| --- | --- | --- |"] +
                             ["| %s | %s | %s |" % (v.replace("|", "/"), l.replace("|", "/"), ("[%s](%s)" % (urllib.parse.urlparse(u).hostname, u)) if u.startswith("https://") else u.replace("|", "/"))
                               for v, l, u in nums]))
    out.append("### " + T["verify_h"])
    out.append(T["verify"].format(d=TODAY()) + ((" " + script["disclosure"]) if script.get("disclosure") else ""))
    rel = [r for r in brief.get("related", []) if r in site_titles(lang)]
    titles = site_titles(lang)
    live = [r for r in rel if titles[r][1] and titles[r][1] <= pub_date]
    if live:
        out.append("### " + T["read"])
        out.append("\n".join("- [%s](@guide:%s)" % (titles[r][0], r) for r in live))
    # takeaways (last bullet section by site convention; build.py also shows it as the box on top)
    take = brief.get("takeaways") or []
    if not take:
        for ci, ch in enumerate(script["chapters"][1:], 1):
            for si, (c, sc) in enumerate(scenes):
                if c == ci and (sc.get("text") or sc.get("caption")):
                    take.append(sc.get("text") or sc.get("caption")); break
        notes.append("takeaways derived from on-screen text (editor may rewrite)")
    out.append("## " + T["take"])
    out.append("\n".join("- " + x for x in take[:6]))
    faq = brief.get("faq") or []
    if len(faq) < 3:
        for si, (ci, sc) in enumerate(scenes):
            if sc.get("v") == "compare" and len(faq) < 5:
                faq.append({"q": T["faq_cmp"].format(a=sc["left"]["title"], b=sc["right"]["title"]), "a": sc.get("say", "")})
        notes.append("FAQ partly auto-generated from compare scenes (editor should check)")
    out.append("## " + T["faq"])
    for x in faq:
        out.append("### " + x["q"].strip())
        out.append(x["a"].strip())
    return "\n\n".join(p for p in out if p and p.strip()), notes


def fm_escape(s):
    return re.sub(r"\s+", " ", str(s)).strip()


def front_matter(meta):
    keys = ["id", "title", "seo_title", "description", "date", "publish_at", "order", "category", "tags", "tagkeys", "flow", "glance", "anchors", "sources",
            "related", "level", "verified", "value", "format", "opening", "video", "status"]
    return "---\n" + "\n".join("%s: %s" % (k, fm_escape(meta[k])) for k in keys if meta.get(k) not in (None, "")) + "\n---\n\n"


def trim(s, n):
    s = fm_escape(s)
    if len(s) <= n:
        return s
    return s[:n - 1].rsplit(" ", 1)[0].rstrip(" ,;:.-–") + "…"


# ------------------------------------------------------------------ review queue (same item as the video; admin reads it)
def queue_set_post(vid_id, post, base_item=None):
    q = jload(QUEUE) or {"schema": 1, "updated": NOW(), "items": []}
    it = next((x for x in q["items"] if x.get("id") == vid_id), None)
    if not it:
        it = dict(base_item or {"id": vid_id})
        q["items"].append(it)
    it["post"] = post
    it["updated"] = q["updated"] = NOW()
    jsave(QUEUE, q)
    return it


def qc_of(path):
    if not path or not os.path.exists(path):
        return None
    if path.endswith(".json"):
        d = jload(path) or {}
        return {"score": d.get("score"), "pass": d.get("status") == "pass", "critical": len(d.get("critical", [])), "incomplete": d.get("incomplete", False)}
    m = re.search(r"POST\s+([\d.]+)/100.*?->\s*(\w+)", open(path, encoding="utf-8").read())
    return {"score": float(m.group(1)), "pass": m.group(2).upper() == "PASS", "critical": None} if m else None


def mkpost(pdir):
    return jload(os.path.join(pdir, "post.json"))


def log(p, state, note=""):
    p.setdefault("history", []).append({"at": NOW(), "state": state, "note": note})
    p["state"], p["updated"] = state, NOW()


# ------------------------------------------------------------------ commands
def cmd_build(a):
    script = jload(a.script)
    if not script:
        sys.exit("cannot read script " + a.script)
    clang = script["lang"]
    lang = SITE_LANG.get(clang)
    if not lang:
        sys.exit("unsupported channel language " + clang)
    slug = os.path.basename(a.script).split(".")[0]
    vid_id = "%s.%s" % (slug, clang)
    if a.run and str(a.run).isdigit():
        a.run = int(a.run)
    qc = qc_of(a.qc)
    qc_ok = bool(qc and qc["pass"] and (qc["score"] or 0) >= QC_MIN)
    if not qc_ok and not a.example:
        sys.exit("QC POST gate not passed (%s): no post is built before the final render scores >= %g with no critical (use --example only for a demo draft)" % (qc, QC_MIN))
    brief = jload(a.brief) if a.brief else jload(os.path.join(POSTS, vid_id, "brief.json"))
    words = jload(a.words)
    duration = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.mp4], capture_output=True, text=True).stdout.strip() or words[-1][2])
    scenes, times, matched = align(script, words, duration)
    if matched < 0.8:
        sys.exit("word timestamps match only %.0f%% of the script: wrong words.json?" % (matched * 100))
    chaps = chapters(script, scenes, times, duration)
    vis = a.visuals if a.visuals not in (None, "auto") else os.path.join(R, "render", "hf_scenes", "visuals", "%s.%s.json" % (slug, clang))
    overlay = {} if a.visuals == "none" else load_overlay(vis, scenes, script)
    pdir = os.path.join(POSTS, vid_id)
    media = os.path.join(pdir, "media")
    os.makedirs(media, exist_ok=True)
    # links
    links = [check_url(u, a.no_net) for u in collect_urls(script, brief)]
    good = [x for x in links if x["ok"]]
    # stills + poster + og
    picks = pick_stills(scenes, times)
    if len(picks) < 3:
        sys.exit("fewer than 3 usable scenes for stills")
    stills = []
    tmp = tempfile.mkdtemp()
    for k, si in enumerate(picks, 1):
        t0, t1 = times[si]
        t = t0 + 0.75 * max(0.5, t1 - t0)
        png = os.path.join(tmp, "s%d.png" % k)
        grab(a.mp4, t, png)
        w, h = to_webp(png, os.path.join(media, "still-%d.webp" % k))
        sc = scenes[si][1]
        ch = script["chapters"][scenes[si][0]]["title"].strip()
        stills.append({"file": "still-%d.webp" % k, "w": w, "h": h, "t": round(t, 1),
                       "alt": trim(L[lang]["still_alt"].format(x=cap_case(overlay_label(overlay[si]) if si in overlay else scene_label(sc))), 150), "caption": L[lang]["still_cap"].format(c=ch, t=ts(t))})
    to_webp(a.thumb, os.path.join(media, "poster.webp"))
    to_jpg(a.thumb, os.path.join(media, "thumb.jpg"))
    shutil.rmtree(tmp, ignore_errors=True)
    brief = brief or {}
    url_slug = brief.get("url_slug") or "-".join(slugify(script["title"]).split("-")[:8])
    pub = TODAY()
    body, notes = compose(script, brief, good, scenes, times, chaps, picks, lang, pub, overlay)
    src_titles = {s["url"]: s.get("title") for s in brief.get("links", [])}
    srcs = []
    for x in good:
        title = src_titles.get(x["url"]) or x["title"] or urllib.parse.urlparse(x["final"]).hostname
        srcs.append("%s|%s" % (title.replace("|", "/").replace(";;", ";"), x["final"]))
    nch = len(chaps)
    meta = {
        "id": "video-" + slug, "title": brief.get("title") or script["title"], "seo_title": brief.get("seo_title"),
        "description": trim(brief.get("description") or L[lang]["desc"].format(t=script["title"]), 155),
        "date": pub, "order": 900, "category": brief.get("category", "basics"),
        "tags": "|".join(brief.get("tags", [])), "tagkeys": "|".join(brief.get("tagkeys", [])),
        "flow": ">".join(c["title"] for c in chaps[1:6]),
        "glance": brief.get("glance") or L[lang]["glance"].format(dur=ts(duration), n=nch, k=len(srcs), d=pub),
        "anchors": "|".join(brief.get("anchors", [])), "sources": ";;".join(srcs), "related": ", ".join(brief.get("related", [])),
        "level": brief.get("level", L[lang]["level"]), "verified": pub,
        "value": brief.get("value", "Companion to our own video: chapter timestamps, every number with a verified primary source, an expert layer and an FAQ."),
        "format": brief.get("format", "video-walkthrough"), "opening": brief.get("opening", "question"), "video": url_slug, "status": "draft_post",
    }
    open(os.path.join(pdir, "article.md"), "w", encoding="utf-8").write(front_matter(meta) + body + "\n")
    vjson = {"id": vid_id, "title": script["title"], "duration": round(duration, 2), "chapters": chaps, "stills": stills, "poster": "poster.webp", "og": "thumb.jpg",
             "youtube_id": "", "upload_date": "", "hreflang": HREFLANG[lang]}
    jsave(os.path.join(pdir, "video.json"), vjson)
    wc = words_count(body)
    if wc < 1200:
        notes.append("article words %d < 1200 (seo_audit minimum): editor should extend the expert layer" % wc)
    post = mkpost(pdir) or {"id": vid_id, "slug": slug, "lang": clang, "site_lang": lang, "created": NOW(), "social": {}}
    post.update({"url_slug": url_slug, "article_id": meta["id"], "post_url": "/%s/guides/%s/" % (lang, url_slug) if lang != "en" else "/guides/%s/" % url_slug,
                 "run_id": a.run, "qc": {"post": qc}, "qc_ok": qc_ok, "example": bool(a.example and not qc_ok), "words": wc, "notes": notes,
                 "links": links, "stills": len(stills), "align_match": round(matched, 3), "overlay_scenes": len(overlay)})
    log(post, "draft_post", "built from run %s%s" % (a.run, " (EXAMPLE: QC gate not passed, not publishable)" if post["example"] else ""))
    jsave(os.path.join(pdir, "post.json"), post)
    queue_set_post(vid_id, {"state": "draft_post", "path": os.path.relpath(pdir, R), "url": post["post_url"], "words": wc, "links_ok": len(good),
                            "links_dropped": len(links) - len(good), "example": post["example"], "updated": NOW()},
                   {"id": vid_id, "slug": slug, "lang": clang, "title": script["title"], "stage": "final_review" if qc_ok else "qc_failed", "run_id": a.run,
                    "qc": {"post": qc}})
    print("DRAFT %s -> %s  words=%d links ok=%d dropped=%d stills=%d align=%.0f%%%s" % (vid_id, os.path.relpath(pdir, R), wc, len(good), len(links) - len(good),
          len(stills), matched * 100, "  [EXAMPLE, not publishable]" if post["example"] else ""))
    for x in links:
        if not x["ok"]:
            print("  dropped link:", x["url"], "-", x.get("why"))
    for n_ in notes:
        print("  note:", n_)


def find(pid):
    pdir = os.path.join(POSTS, pid)
    p = mkpost(pdir)
    if not p:
        sys.exit("no post " + pid)
    return pdir, p


def cmd_approve(a):
    pdir, p = find(a.id)
    if p.get("example"):
        sys.exit("example draft (QC gate not passed): cannot be approved")
    q = jload(QUEUE) or {"items": []}
    it = next((x for x in q["items"] if x.get("id") == a.id), {})
    if it.get("stage") != "approved" and not a.owner_approved:
        sys.exit("video %s is not approved (queue stage=%s). Approve the video in /admin first, then run with --owner-approved \"<note>\"" % (a.id, it.get("stage")))
    log(p, "post_approved", a.owner_approved or "queue stage approved")
    jsave(os.path.join(pdir, "post.json"), p)
    queue_set_post(a.id, dict(it.get("post", {}), state="post_approved", updated=NOW()))
    print("APPROVED", a.id)


def build_supports_video():
    return "video_block" in open(os.path.join(R, "site", "build.py"), encoding="utf-8").read()


def cmd_publish(a):
    pdir, p = find(a.id)
    if p.get("state") not in ("post_approved", "published"):
        sys.exit("state %s: publish needs post_approved (video approved by the owner)" % p.get("state"))
    if not p.get("qc_ok"):
        sys.exit("QC gate not passed: not publishable")
    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", a.yt or ""):
        sys.exit("--yt <11-char YouTube video id> required (the embed and the backlink need it)")
    if not build_supports_video():
        sys.exit("site/build.py has no video_block hook yet (request sent to the website session): cannot publish")
    lang = p["site_lang"]
    pa = a.publish_at or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M")
    art = open(os.path.join(pdir, "article.md"), encoding="utf-8").read()
    art = re.sub(r"^status: .*$", "status: published", art, count=1, flags=re.M)
    art = re.sub(r"^date: .*$", "date: %s\npublish_at: %s" % (pa[:10], pa[:16]), art, count=1, flags=re.M)
    v = jload(os.path.join(pdir, "video.json"))
    v["youtube_id"], v["upload_date"] = a.yt, a.upload_date or pa[:10]
    dst_md = os.path.join(R, "site", "content", lang, "articles", p["url_slug"] + ".md")
    dst_dir = os.path.join(R, "site", "static", "video", p["url_slug"])
    print("%s %s -> %s (publish_at %s, youtube %s)" % ("PUBLISH" if a.send else "DRY-RUN publish", a.id, os.path.relpath(dst_md, R), pa, a.yt))
    if not a.send:
        return
    os.makedirs(dst_dir, exist_ok=True)
    open(dst_md, "w", encoding="utf-8").write(art)
    for f in glob.glob(os.path.join(pdir, "media", "*")):
        shutil.copy(f, dst_dir)
    jsave(os.path.join(dst_dir, "video.json"), v)
    jsave(os.path.join(pdir, "video.json"), v)
    p["video"] = {"youtube_id": a.yt, "facebook_id": a.fb or p.get("video", {}).get("facebook_id", ""), "publish_at": pa}
    log(p, "published", "site content written; goes live with site-deploy at publish_at")
    jsave(os.path.join(pdir, "post.json"), p)
    queue_set_post(a.id, dict(state="published", path=os.path.relpath(pdir, R), url=p["post_url"], publish_at=pa, updated=NOW()))
    print("files:", os.path.relpath(dst_md, R), os.path.relpath(dst_dir, R), os.path.relpath(pdir, R), os.path.relpath(QUEUE, R))


BUILD_PATCH = [   # the small hook requested from the website session; applied only inside preview copies
    ("def build_article(lang, a):\n", "def build_article(lang, a):\n    vx = _VB.extras(lang, a, ROOT, OUT, ALL_FILES, BASE) if (_VB and a.get(\"video\")) else None\n"),
    ("    body_html, heads = md(\"\\n\".join(lines), figs)\n", "    if vx: figs.update(vx[\"hooks\"])\n    body_html, heads = md(\"\\n\".join(lines), figs)\n"),
    ("    img = og_image(lang, a[\"slug\"], a[\"title\"], cat[lang], color)\n", "    img = og_image(lang, a[\"slug\"], a[\"title\"], cat[lang], color)\n    if vx and vx[\"og\"]: img = vx[\"og\"]\n"),
    ("    ld = [art_ld, crumbs_ld(crumbs)]\n", "    ld = [art_ld, crumbs_ld(crumbs)] + (vx[\"ld\"] if vx else [])\n"),
    ("scripts=\"<script>%s</script>\" % ART_JS)", "scripts=\"<script>%s</script>\" % (ART_JS + (vx[\"js\"] if vx else \"\")), extra_css=(vx[\"css\"] if vx else \"\"))"),
]
BUILD_IMPORT = "\ntry:\n    sys.path.insert(0, ROOT); import video_block as _VB\nexcept Exception:\n    _VB = None\n"


def patch_build(src):
    if "video_block" in src:
        return src
    for old, new in BUILD_PATCH:
        if old not in src:
            raise SystemExit("build.py changed: patch anchor not found: " + old[:50])
        src = src.replace(old, new, 1)
    return src.replace("\nREGIONS = ", BUILD_IMPORT + "REGIONS = ", 1)


def cmd_preview(a):
    pdir, p = find(a.id)
    work = a.out or tempfile.mkdtemp(prefix="vpost-")
    src = os.path.join(work, "src")
    os.makedirs(src, exist_ok=True)
    subprocess.run("git -C '%s' archive HEAD site config brand assets render/assets dashboard | tar -x -C '%s'" % (R, src), shell=True, check=True)
    for f in ("site/video_block.py",):   # this session's files may not be committed yet
        shutil.copy(os.path.join(R, f), os.path.join(src, f))
    b = os.path.join(src, "site", "build.py")
    patched = patch_build(open(b, encoding="utf-8").read())
    open(b, "w", encoding="utf-8").write(patched)
    lang = p["site_lang"]
    art = open(os.path.join(pdir, "article.md"), encoding="utf-8").read()
    open(os.path.join(src, "site", "content", lang, "articles", p["url_slug"] + ".md"), "w", encoding="utf-8").write(art)
    vd = os.path.join(src, "site", "static", "video", p["url_slug"])
    os.makedirs(vd, exist_ok=True)
    for f in glob.glob(os.path.join(pdir, "media", "*")):
        shutil.copy(f, vd)
    v = jload(os.path.join(pdir, "video.json"))
    if a.yt:   # preview with a (placeholder or real) id to see the embed + VideoObject
        v["youtube_id"], v["upload_date"] = a.yt, TODAY()
    jsave(os.path.join(vd, "video.json"), v)
    out = os.path.join(work, "public")
    env = dict(os.environ, SITE_OUT=out)
    r = subprocess.run([sys.executable, os.path.join(src, "site", "build.py")], env=env, capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-2000:], r.stderr[-3000:]); sys.exit("build failed")
    r2 = subprocess.run([sys.executable, os.path.join(src, "site", "seo_audit.py")], env=env, capture_output=True, text=True)
    page = p["post_url"].strip("/")
    lines = r2.stdout.splitlines()
    mine = [l for l in lines if p["url_slug"] in l]
    print(next((l for l in lines if l.startswith("SEO AUDIT")), "SEO AUDIT ?"), "| site-wide FAIL lines:", sum(1 for l in lines if l.startswith("FAIL")))
    print("FAIL lines for this post: %d" % len([l for l in mine if l.startswith("FAIL")]))
    for l in mine:
        print("  ", l[:220])
    print("PAGE", os.path.join(out, page, "index.html"))


def cmd_status(a):
    ids = [a.id] if a.id else sorted(os.listdir(POSTS)) if os.path.isdir(POSTS) else []
    for i in ids:
        p = mkpost(os.path.join(POSTS, i))
        if p:
            print("%-28s %-14s qc=%s words=%s url=%s%s" % (i, p.get("state"), (p.get("qc", {}).get("post") or {}).get("score"), p.get("words"), p.get("post_url"),
                                                        "  EXAMPLE" if p.get("example") else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    b = sp.add_parser("build")
    for k in ("script", "words", "mp4", "thumb"):
        b.add_argument("--" + k, required=True)
    b.add_argument("--qc"); b.add_argument("--run"); b.add_argument("--brief")
    b.add_argument("--visuals", default="auto", help="HF overlay json | auto (render/hf_scenes/visuals/<slug>.<lang>.json if it exists) | none (hf=false render)")
    b.add_argument("--example", action="store_true"); b.add_argument("--no-net", action="store_true")
    c = sp.add_parser("approve"); c.add_argument("id"); c.add_argument("--owner-approved")
    d = sp.add_parser("publish"); d.add_argument("id"); d.add_argument("--yt"); d.add_argument("--fb"); d.add_argument("--publish-at"); d.add_argument("--upload-date")
    d.add_argument("--send", action="store_true"); d.add_argument("--dry-run", action="store_true")
    e = sp.add_parser("preview"); e.add_argument("id"); e.add_argument("--out"); e.add_argument("--yt")
    f = sp.add_parser("status"); f.add_argument("id", nargs="?")
    a = ap.parse_args()
    if getattr(a, "dry_run", False):
        a.send = False
    {"build": cmd_build, "approve": cmd_approve, "publish": cmd_publish, "preview": cmd_preview, "status": cmd_status}[a.cmd](a)


if __name__ == "__main__":
    main()
