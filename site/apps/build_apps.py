#!/usr/bin/env python3
"""Generate the free client-side tools (/apps/...) as static pages. stdlib only.

Usage:  python3 site/apps/build_apps.py [--out DIR] [--base https://aistepguide.com]
Default out = site/apps/dist (preview). For production the website build should call
build(out_dir=<public>, base=...) so files land in <public>/apps/ and <public>/vi/apps/.
Hooks: build(..., header_fn=lang->html, footer_fn=lang->html) lets build.py inject the real site header/footer.
"""
from datetime import datetime, timezone
import hashlib, json, os, re, shutil, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compare as _cmp
import dashboard as _dash
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
ALL_LANGS = ["en", "vi", "pt", "de", "fr", "es", "it", "ru", "ja", "ko", "hi", "id", "th", "tr", "ar"]
PREFIX = {l: ("" if l == "en" else "/" + l) for l in ALL_LANGS}
RTL = {"ar"}
HL = {"pt": "pt-BR"}   # BCP 47 codes the site uses in <html lang> and hreflang
CONTACT = {"en": "/contact/", "vi": "/vi/lien-he/", "pt": "/pt/contato/", "de": "/de/kontakt/", "fr": "/fr/contact/", "es": "/es/contacto/", "it": "/it/contatti/",
           "ru": "/ru/kontakty/", "ja": "/ja/otoiawase/", "ko": "/ko/contact/", "hi": "/hi/contact/", "id": "/id/kontak/", "th": "/th/contact-us/", "tr": "/tr/iletisim/", "ar": "/ar/ittisal/"}
# EN + VI live in meta.json / i18n/*.json; every other language ships as one bundle lang/<l>.json (see i18n_tool.py).
# A language is built only when its bundle passes i18n_tool.check (no half-translated pages).
def _ltr_sizes(o):
    """RTL pages: keep "1280 × 720" in that order (bidi isolate; works inside <option> and titles too)."""
    if isinstance(o, str):
        return re.sub(r"\d+\s*×\s*\d+", lambda m: "\u2066" + m.group() + "\u2069", o)
    if isinstance(o, dict):
        return {k: _ltr_sizes(v) for k, v in o.items()}
    return [_ltr_sizes(v) for v in o] if isinstance(o, list) else o

def _bundles():
    out = {}
    d = os.path.join(HERE, "lang")
    for l in ALL_LANGS[2:]:
        p = os.path.join(d, l + ".json")
        if os.path.exists(p):
            try:
                import i18n_tool
                errs = i18n_tool.check(l)
                if errs:
                    print("WARN lang %s skipped: %d i18n problems (first: %s)" % (l, len(errs), errs[0]))
                    continue
                out[l] = json.load(open(p, encoding="utf-8"))
                if l in RTL:
                    out[l] = _ltr_sizes(out[l])
            except Exception as e:
                print("WARN lang %s skipped: %s" % (l, e))
    return out
BUNDLES = _bundles()
LANGS = ["en", "vi"] + [l for l in ALL_LANGS[2:] if l in BUNDLES]
TOOLS = _dash.page_tools()
esc = lambda s: html.escape(str(s), quote=True)


def jload(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


# Same clock as site/build.py (UTC; BUILD_NOW / BUILD_DATE override) so links match what it publishes.
NOW = os.environ.get("BUILD_NOW") or os.environ.get("BUILD_DATE") or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M")


def articles(lang):
    """id -> (slug, title) read from site/content/<lang>/articles/*.md front matter."""
    out = {}
    d = os.path.join(SITE, "content", lang, "articles")
    if os.path.isdir(d):
        for fn in os.listdir(d):
            t = open(os.path.join(d, fn), encoding="utf-8").read(2000)
            i = re.search(r"^id:\s*(.+)$", t, re.M); ti = re.search(r"^title:\s*(.+)$", t, re.M)
            pa = re.search(r"^publish_at:\s*(\S+)", t, re.M); pd = re.search(r"^publish_date:\s*(\S+)", t, re.M)
            when = pa.group(1) if pa else (pd.group(1) + "T00:00" if pd else "")
            if when and when > NOW:   # scheduled guide: site/build.py does not build it yet, so do not link it
                continue
            if i and ti:
                out[i.group(1).strip()] = (fn[:-3], ti.group(1).strip().strip('"\''))
    return out


_VER = {}
def _ver(f):
    """content hash for cache busting: the CDN keeps /apps/assets/* for a day, so a new file needs a new URL"""
    if f not in _VER:
        import hashlib
        _VER[f] = hashlib.sha256(open(os.path.join(HERE, "static", f), "rb").read()).hexdigest()[:10]
    return _VER[f]


# third-party runtime for the in-browser ML tools: fetched from the npm registry at build time, sha256-pinned, never committed
VENDOR = {"https://registry.npmjs.org/@huggingface/transformers/-/transformers-4.3.2.tgz": {"package/dist/transformers.min.js": "8b5a3171f8876bab2b1820a7d65eb87628e3d30bb5ea85b9dd398e76eb34decb"},
          "https://registry.npmjs.org/onnxruntime-web/-/onnxruntime-web-1.31.0-dev.20260914-8d85527a0.tgz": {"package/dist/ort-wasm-simd-threaded.mjs": "c57ca56328877353a575e51bbca6f18450027d6c9bf2307a2cb2c41363b4de9f"},
          "https://registry.npmjs.org/tesseract.js-core/-/tesseract.js-core-7.0.0.tgz": {"package/tesseract-core-simd-lstm.wasm.js": "c58b46a4c796c0b8afccf77591d5b875b6896b45d402bbce8caa6f5362447b38"},
          "https://registry.npmjs.org/tesseract.js/-/tesseract.js-7.0.0.tgz": {"package/dist/tesseract.min.js": "000c27d9cd0def655f77b36c72a389c0ab13793aa31cb4d7aab56d09c0afbc7e", "package/dist/worker.min.js": "576b7df7e3393e137e51849357c9adb53fe7ac1bb69bfa06cf3d61520f182c6d"},
          "https://registry.npmjs.org/@cantoo/pdf-lib/-/pdf-lib-2.11.1.tgz": {"package/dist/pdf-lib.min.js": "2294a0bb8742d8948ae2d49a60cb6a3600c0b5deae6de198e57fb368d1b79ba9"},
          "https://registry.npmjs.org/pdfjs-dist/-/pdfjs-dist-6.5.438.tgz": {"package/build/pdf.min.mjs": ["3a88402882cfa3e7e72c2c9b5149f52f0f88baf1c5b62aa11a41abdbc2072440", "pdfjs/pdf.min.mjs"], "package/build/pdf.worker.min.mjs": ["1e64c8240e54735ec5913b37acd5134747799cb8c6bb3777c70adbc01232d2aa", "pdfjs/pdf.worker.min.mjs"]},
          "https://registry.npmjs.org/signature_pad/-/signature_pad-5.1.8.tgz": {"package/dist/signature_pad.umd.min.js": "67aa4d227733d0a241bd277d49b06ad3d28239c9b8f7c87b2817e439a567de74"},
          "https://registry.npmjs.org/qr-code-styling/-/qr-code-styling-1.9.2.tgz": {"package/lib/qr-code-styling.js": "429de523c7563fc0647e618f5a8ea567d5a16412a13ef5d6a082b4502f5a54f9"},
          "https://registry.npmjs.org/barcode-detector/-/barcode-detector-3.2.5.tgz": {"package/dist/iife/index.js": ["4223eff275078683f6a78b5a9c7114b70b1187660801997264e594b8bdce9caf", "barcode-detector.js"]},
          "https://registry.npmjs.org/zxing-wasm/-/zxing-wasm-3.1.8.tgz": {"package/dist/reader/zxing_reader.wasm": ["8451d7fe72f3d8e9ced56c7b6805e8bab88a0c218bfcd25c47c0a999e8188f3d", "zxing/zxing_reader.wasm"]},
          "https://registry.npmjs.org/@jsquash/webp/-/webp-1.5.0.tgz": {"package/codec/enc/webp_enc_simd.js": ["3038e60ebba6252baba08c691e31d1efe5036a185435daa7b4afaef3cc9273f9", "jsquash/webp_enc_simd.js"], "package/codec/enc/webp_enc_simd.wasm": ["39c279269ec1163b987b6d69749458e3d5b03b9585f58b6ca5455b76b504a305", "jsquash/webp_enc_simd.wasm"]},
          "https://registry.npmjs.org/@jsquash/jpeg/-/jpeg-1.6.0.tgz": {"package/codec/enc/mozjpeg_enc.js": ["93d3b28a4c9d3278acbbe0e23ff244ec3a6bfb13e51647b87eea311a8d747694", "jsquash/mozjpeg_enc.js"], "package/codec/enc/mozjpeg_enc.wasm": ["24d4177f1c4963e2058b107189249651c61fdef125570e79b1dfb63c8bb49326", "jsquash/mozjpeg_enc.wasm"]},
          "https://registry.npmjs.org/@jsquash/oxipng/-/oxipng-2.3.0.tgz": {"package/codec/pkg/squoosh_oxipng.js": ["ac29a688c0311c09a809e33d06c9702e84c9242169f81a04589d69a8ad6a782b", "jsquash/squoosh_oxipng.js"], "package/codec/pkg/squoosh_oxipng_bg.wasm": ["5ea3e53c0b4fc1b4e8d1511d35b89329d9376bec75a9c4d3c054774487e5f9a3", "jsquash/squoosh_oxipng_bg.wasm"]},
          "https://registry.npmjs.org/@jsquash/resize/-/resize-2.1.1.tgz": {"package/lib/resize/pkg/squoosh_resize.js": ["e974c442bb6a7f2b57a7c86a879f55a008ffd6fccea5f9ed9fee14900ae56225", "jsquash/squoosh_resize.js"], "package/lib/resize/pkg/squoosh_resize_bg.wasm": ["5b1f702d502c4d0a70b99f78691bd554d566ba95859e4c57af5435955a1d74a5", "jsquash/squoosh_resize_bg.wasm"]}}  # the 14 MB ONNX .wasm is fetched by ml-worker.js from jsDelivr (pinned, SHA-256 checked), keeping the site under its 80 MB budget


# Vendor files can be served from our own media host (Cloudflare Pages, deployed by media-deploy.yml) to keep public/ under its
# 80 MB budget. "" = same-origin /apps/assets/vendor/. Turn on only after media-deploy has published the files AND the /apps CSP
# (site/firebase.json) allows the host in script-src + connect-src. LOCAL_VENDOR must stay same-origin (new Worker() needs it).
VENDOR_HOST = os.environ.get("APPS_VENDOR_HOST", "https://media.aistepguide.com")   # "" = same-origin. After changing VENDOR pins, run media-deploy BEFORE site-deploy (new <hash> path)
LOCAL_VENDOR = ("worker.min.js", "tesseract.min.js", "pdfjs/pdf.worker.min.mjs")


def vendor_ver():
    return hashlib.sha256(json.dumps(VENDOR, sort_keys=True).encode()).hexdigest()[:10]


def vendor_base():
    return (VENDOR_HOST + "/apps/vendor/" + vendor_ver() + "/") if VENDOR_HOST else "/apps/assets/vendor/"


def stage_vendor(dest):
    """copy the pinned vendor files to <dest>/apps/vendor/<ver>/ (media-deploy.yml, apps-smoke); returns that folder"""
    vendor()
    d = os.path.join(dest, "apps", "vendor", vendor_ver())
    shutil.copytree(os.path.join(HERE, "static", "vendor"), d, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".gitignore", "README.md", "LICENSE-*"))
    return d


def vendor():
    import hashlib, io, tarfile, urllib.request
    vd = os.path.join(HERE, "static", "vendor")
    for url, files in VENDOR.items():
        # value: sha256, or [sha256, "sub/dir/name"] to keep a package's files together (wasm is located next to its .js)
        sha = {m: (v[0] if isinstance(v, list) else v) for m, v in files.items()}
        want = {m: os.path.join(vd, v[1] if isinstance(v, list) else os.path.basename(m)) for m, v in files.items()}
        if all(os.path.exists(p) and hashlib.sha256(open(p, "rb").read()).hexdigest() == sha[m] for m, p in want.items()):
            continue
        try:
            data = b""
            for _ in range(3):   # retry: some proxies cut long downloads
                try:
                    data = urllib.request.urlopen(url, timeout=180).read(); break
                except Exception:
                    import subprocess
                    r = subprocess.run(["curl", "-sfL", "--retry", "2", url], capture_output=True)
                    if r.returncode == 0 and r.stdout:
                        data = r.stdout; break
            with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tf:
                for m, p in want.items():
                    b = tf.extractfile(m).read()
                    if hashlib.sha256(b).hexdigest() != sha[m]:
                        raise ValueError("sha256 mismatch for " + m)
                    os.makedirs(os.path.dirname(p), exist_ok=True)
                    open(p, "wb").write(b)
        except Exception as e:   # offline local builds still work; only the in-browser ML tools need these files
            print("WARN vendor fetch failed (%s): %s" % (url.rsplit("/", 1)[-1], e))


def L(lang, d):
    """pick language from a dict with en fallback"""
    return d.get(lang) or d["en"]


def default_header(lang, ui):
    p = PREFIX[lang]
    sw = "".join('<a href="%s" hreflang="%s"%s>%s</a>' % ((PREFIX[l] + "/apps/" if l != "en" else "/apps/"), HL.get(l, l), ' aria-current="true"' if l == lang else "", l.upper()) for l in LANGS)
    return ('<header class="site"><div class="wrap"><a class="brand" href="%s/">AI <b>Step</b> Guide</a><nav class="main" aria-label="Main">'
            '<a href="%s/guides/">%s</a><a href="%s/apps/" aria-current="page">%s</a><a href="%s/tools/">%s</a>%s</nav></div></header>'
            % (p or "/", p, esc(ui["nav_guides"]), p, esc(ui["nav_apps"]), p, esc(ui["nav_estimator"]), sw))


def default_footer(lang, ui):
    return '<footer class="site"><div class="wrap"><p>%s</p><p>&copy; AI Step Guide</p></div></footer>' % esc(ui["privacy_local"])


def css_tag(ap):
    if ap is None:   # preview mode: inline everything (used for file:// screenshots)
        return "<style>%s</style>" % open(os.path.join(HERE, "static", "apps.css"), encoding="utf-8").read()
    return '<link rel="stylesheet" href="%sapps.css?v=%s">' % (ap, _ver("apps.css"))


def bundle_css(a_out, head_extra):
    """One render-blocking request on /apps: append the site stylesheet to the emitted apps.css (same cascade order) and drop its <link>."""
    m = re.search(r'<link rel="stylesheet" href="/assets/(site-[0-9a-f]+\.css)">', head_extra)
    src = os.path.join(a_out, "..", "..", "assets", m.group(1)) if m else ""
    if not (m and os.path.exists(src)):
        return head_extra
    css = open(os.path.join(HERE, "static", "apps.css"), encoding="utf-8").read() + "\n" + open(src, encoding="utf-8").read()
    open(os.path.join(a_out, "apps.css"), "w", encoding="utf-8").write(css)
    import hashlib
    _VER["apps.css"] = hashlib.sha256(css.encode()).hexdigest()[:10]
    return head_extra.replace(m.group(0), "")


def js_tag(ap):
    if ap is None:
        return "<script>%s</script>" % open(os.path.join(HERE, "static", "apps.js"), encoding="utf-8").read()
    return '<script src="%sapps.js?v=%s" data-mlv="%s" data-imv="%s" data-rv="%s" data-vb="%s"></script>' % (ap, _ver("apps.js"), _ver("ml-worker.js"), _ver("img-worker.js"), _ver("re-worker.js"), vendor_base())


IDX = {}   # lang -> command-palette JSON (filled by build())


def clamp(s, n):
    """shorten to n chars on a word boundary (no-space scripts: hard cut), ending with an ellipsis."""
    s = str(s)
    if len(s) <= n: return s
    cut = s[:n - 1]; sp = cut.rfind(" ")
    if sp > n * 0.6: cut = cut[:sp]
    return cut.rstrip(" ,.;:–-") + "…"


def page(lang, base, title, desc, canonical, alts, ld, body, ui, header_fn, footer_fn, script="", noindex=False, ap="/apps/assets/", head_extra="", og=None):
    og = og or "/img/og-default.png"
    title, desc = clamp(title, 60), clamp(desc, 155)   # seo_audit limits; also guards long model names in compare pages
    hl = "".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (HL.get(l, l), base, u) for l, u in alts.items())
    if "en" in alts:
        hl += '<link rel="alternate" hreflang="x-default" href="%s%s">' % (base, alts["en"])
    ldj = "".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in ld)
    return ('<!doctype html><html lang="%s"%s><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s%s">%s%s'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:type" content="website"><meta property="og:url" content="%s%s"><meta property="og:image" content="%s%s"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="%s%s">'
            '<script>if(/[?&]embed=1(&|$)/.test(location.search)&&window.top!==window)document.documentElement.classList.add(\'embed\')</script><meta name="theme-color" content="#0a0e1a"><meta name="color-scheme" content="dark light"><script>(function(){var t=\'dark\';try{if(localStorage.getItem(\'theme\')===\'light\')t=\'light\'}catch(e){}var d=document.documentElement;d.setAttribute(\'data-theme\',t);d.style.colorScheme=t;d.style.background=t===\'light\'?\'#f6f8fc\':\'#0a0e1a\';var m=document.querySelector(\'meta[name=theme-color]\');if(m)m.setAttribute(\'content\',t===\'light\'?\'#f6f8fc\':\'#0a0e1a\')})();</script><link rel="icon" href="/favicon.svg" type="image/svg+xml">%s%s%s</head><body>'
            '<a class="skip" href="#main">%s</a>%s<main id="main" class="wrap">%s</main>%s%s%s%s</body></html>'
            % (HL.get(lang, lang), ' dir="rtl"' if lang in RTL else "", esc(title), esc(desc), base, canonical, hl, '<meta name="robots" content="noindex">' if noindex else "",
               esc(title), esc(desc), base, canonical, base, og, base, og, css_tag(ap), '<link rel="manifest" href="%s/apps/manifest.webmanifest">' % PREFIX[lang], ldj + head_extra, esc(ui["skip"]), header_fn(lang, ui), body, footer_fn(lang, ui), ('<script id="apps-idx" type="application/json">%s</script>' % IDX[lang]) if lang in IDX else "",
               ('<a class="fbk" href="%s"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><path d="M4 22v-7"/></svg><span>%s</span></a>' % (CONTACT.get(lang, "/contact/"), esc(ui.get("fb_btn", "")))) if ui.get("fb_btn") else "",
               script))


def build(out_dir=None, base="https://aistepguide.com", header_fn=None, footer_fn=None, ap="/apps/assets/", head_extra=""):
    out_dir = out_dir or os.path.join(HERE, "dist")
    header_fn = header_fn or default_header; footer_fn = footer_fn or default_footer
    common = {l: (BUNDLES[l]["common"] if l in BUNDLES else jload(os.path.join(HERE, "i18n", l + ".json"))) for l in LANGS}
    for l in BUNDLES:
        _cmp.S[l] = BUNDLES[l]["compare"]
    for l in ALL_LANGS:   # clean every language, so tools removed or language-gated leave no stale pages
        shutil.rmtree(os.path.join(out_dir, PREFIX[l].lstrip("/"), "apps"), ignore_errors=True)
    a_out = os.path.join(out_dir, "apps", "assets"); os.makedirs(a_out, exist_ok=True)
    for f in ("apps.css", "apps.js", "ml-worker.js", "img-worker.js", "re-worker.js"):
        shutil.copy(os.path.join(HERE, "static", f), a_out)
    _VER.pop("apps.css", None)
    head_extra = bundle_css(a_out, head_extra)
    vendor()
    if VENDOR_HOST:   # only the files that must be same-origin; the rest is on the media host
        os.makedirs(os.path.join(a_out, "vendor"), exist_ok=True)
        for f in LOCAL_VENDOR:
            if os.path.exists(os.path.join(HERE, "static", "vendor", f)):
                os.makedirs(os.path.dirname(os.path.join(a_out, "vendor", f)), exist_ok=True)
                shutil.copy(os.path.join(HERE, "static", "vendor", f), os.path.join(a_out, "vendor", f))
    else:
        shutil.copytree(os.path.join(HERE, "static", "vendor"), os.path.join(a_out, "vendor"), dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns(".gitignore", "README.md"))
    if os.path.isdir(os.path.join(HERE, "static", "og")):
        shutil.copytree(os.path.join(HERE, "static", "og"), os.path.join(a_out, "og"))
    def og_for(key, lang):
        for name in ("%s-%s" % (key, lang), key):   # per-language card, else a language-neutral one; never another language
            if os.path.exists(os.path.join(HERE, "static", "og", name + ".png")):
                return "/apps/assets/og/%s.png" % name
        return None
    art = {l: articles(l) for l in LANGS}
    metas = {t: jload(os.path.join(HERE, "tools", t, "meta.json")) for t in TOOLS if os.path.exists(os.path.join(HERE, "tools", t, "meta.json"))}
    for l, bd in BUNDLES.items():
        for t, m in metas.items():
            if _dash.allowed(t, l):
                m["lang"][l] = bd["tools"][t]["lang"]; m["ui"][l] = bd["tools"][t]["ui"]
    built = []
    for lang in LANGS:
        ui0 = common[lang]
        # dashboard (/apps/) + category pages (/apps/c/<cat>/), all driven by registry.json
        P = PREFIX[lang]
        mj0 = jload(os.path.join(HERE, "data", "models.json"))
        names, ver = {}, {}
        for t, m in metas.items():
            if not _dash.allowed(t, lang): continue
            c = L(lang, m["lang"]); names[t] = (c["name"], c["card"], (c.get("kw", "") + " " + (L("en", m["lang"])["name"] if lang != "en" else "")).strip())
            if "models" in m.get("data", []) and not m.get("no_ver"): ver[t] = mj0["updated"]
        names["compare"] = (ui0["cmp_card_name"], ui0["cmp_card"], ui0.get("cmp_kw", "")); ver["compare"] = mj0["updated"]
        try:  # video maker lives in site/tools (owned by another session): card only, strings read from site/strings*.json
            sv = jload(os.path.join(SITE, "strings.json")).get(lang) or {}
            if not sv.get("vm_title") and os.path.exists(os.path.join(SITE, "strings.%s.json" % lang)):
                sv = jload(os.path.join(SITE, "strings.%s.json" % lang)); sv = sv.get(lang, sv)
            if sv.get("vm_title"):
                names["video-maker"] = (sv["vm_title"], sv.get("vm_card_desc", ""), "video shorts")
        except Exception:
            pass
        ents = _dash.entries(lang, P, ui0, names, ver)
        # command-palette index for every /apps/ page of this language (names, URLs, categories, languages)
        IDX[lang] = json.dumps({"t": [[e["name"], e["url"], ui0["d_cat_" + e["cat"]], e["icon"], e["id"], (e["desc"] + " " + e["kw"]).strip()] for e in sorted(ents, key=lambda e: e["rank"])],
                                "c": [[ui0["d_cat_" + c], "%s/apps/c/%s/" % (P, c)] for c in _dash.CATS if any(e["cat"] == c for e in ents)],
                                "l": [[common[l].get("lang_name", l), PREFIX[l] + "/apps/"] for l in LANGS]}, ensure_ascii=False).replace("</", "<\\/")
        hub_script = ('<script id="i18n" type="application/json">%s</script>%s<script>%s</script>'
                      % (json.dumps(ui0, ensure_ascii=False).replace("</", "<\\/"), js_tag(ap), open(os.path.join(HERE, "hub", "hub.js"), encoding="utf-8").read()))
        # installable "Free AI tools" app per language: scope /<l>/apps/; the site's root /sw.js (versioned cache, never /admin/) controls these pages
        top = sorted(ents, key=lambda e: e["rank"])[:4]
        mf = {"id": P + "/apps/", "name": ui0["idx_h1"], "short_name": ui0["nav_apps"], "description": ui0["idx_sub"], "lang": lang, "dir": "rtl" if lang in RTL else "ltr",
              "start_url": P + "/apps/", "scope": P + "/apps/", "display": "standalone", "background_color": "#0a0e1a", "theme_color": "#0a0e1a", "categories": ["productivity", "utilities", "developer"],
              "icons": [{"src": "/android-chrome-192x192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"}, {"src": "/android-chrome-512x512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
                        {"src": "/maskable-512x512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
              "shortcuts": [{"name": e["name"], "url": e["url"], "icons": [{"src": "/android-chrome-192x192.png", "sizes": "192x192"}]} for e in top if e["url"].startswith(P + "/apps/")]}
        md = os.path.join(out_dir, P.lstrip("/"), "apps"); os.makedirs(md, exist_ok=True)
        open(os.path.join(md, "manifest.webmanifest"), "w", encoding="utf-8").write(json.dumps(mf, ensure_ascii=False, separators=(",", ":")))
        for cat in [None] + [c for c in _dash.CATS if any(e["cat"] == c for e in ents)]:
            body, shown = _dash.render(lang, P, ui0, ents, cat)
            rel = "/apps/" + ("c/%s/" % cat if cat else "")
            url = P + rel
            alts = {l: PREFIX[l] + rel for l in LANGS}
            items = [{"@type": "ListItem", "position": i + 1, "url": base + e["url"], "name": e["name"]} for i, e in enumerate(shown)]
            name = ui0["d_cat_" + cat] if cat else ui0["idx_h1"]
            desc = ui0["d_cat_desc"].replace("{c}", ui0["d_cat_" + cat]) if cat else ui0["idx_sub"]
            ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": name, "description": desc, "url": base + url,
                   "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}}]
            title = ui0["d_cat_title"].replace("{c}", ui0["d_cat_" + cat]) if cat else ui0["idx_title"]
            d = os.path.join(out_dir, P.lstrip("/"), "apps", *(["c", cat] if cat else [])); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(lang, base, title, desc, url, alts, ld, body, ui0, header_fn, footer_fn, hub_script, ap=ap, head_extra=head_extra, og=og_for("hub", lang)))
            built.append(url)
        for t, m in metas.items():
            if not _dash.allowed(t, lang): continue
            c = L(lang, m["lang"]); ui = dict(ui0); ui.update(L(lang, m["ui"]))
            tdir = os.path.join(HERE, "tools", t)
            raw = open(os.path.join(tdir, "body.html"), encoding="utf-8").read()
            vals = dict(ui); vals.update({"h1": c["h1"], "sources_url": "#", "cmp_href": PREFIX[lang] + "/apps/compare/"})
            tool_html = re.sub(r"\{\{(\w+)\}\}", lambda mo: esc(vals.get(mo.group(1), "{{%s}}" % mo.group(1))), raw)
            left = re.findall(r"\{\{(\w+)\}\}", tool_html)
            if left:
                print("WARN %s/%s missing keys: %s" % (lang, t, sorted(set(left))))
            nxs = [o for o in (_dash.REG_BY.get(t, {}).get("next") or []) if o in metas and _dash.allowed(o, lang)]
            nxbar = ('<nav class="nx" aria-label="%s"><span class="small">%s</span>%s</nav>' % (esc(ui["d_next"]), esc(ui["d_next"]),
                     "".join('<a class="chip" data-nx="%s" href="%s/apps/%s/">%s <span aria-hidden="true">%s</span></a>' % (o, PREFIX[lang], o, esc(L(lang, metas[o]["lang"])["name"]), "←" if lang in RTL else "→") for o in nxs))) if nxs else ""
            how = "".join("<li>%s</li>" % esc(x) for x in c["how"])
            faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in c["faq"])
            rel = ""
            for rid in m["related"]:
                if rid in art[lang]:
                    sl, ti = art[lang][rid]; rel += '<li><a href="%s/guides/%s/">%s</a></li>' % (PREFIX[lang], sl, esc(ti))
            sib = "".join('<li><a href="%s/apps/%s/">%s</a></li>' % (PREFIX[lang], o, esc(L(lang, metas[o]["lang"])["name"])) for o in m.get("see_also", []) if o in metas and _dash.allowed(o, lang))
            body = ('<div class="xhead" data-listen><nav class="crumbs" aria-label="Breadcrumb"><a href="%s/">%s</a> / <a href="%s/apps/">%s</a> / %s</nav><h1>%s</h1><p class="sub">%s</p><p class="xmeta"><span class="badge free">%s</span> <span class="badge">%s</span> <button type="button" class="badge kbbtn" data-kb aria-keyshortcuts="Shift+Slash"><kbd>?</kbd> %s</button> <button type="button" class="badge favb" data-fav="%s" aria-pressed="false"><span aria-hidden="true">★</span> %s</button></p>'
                    '</div><noscript><p class="note">%s</p></noscript>%s<div class="xtra" data-listen><h2>%s</h2><p>%s</p><ol>%s</ol><h2>%s</h2><p>%s</p><h2>%s</h2>%s<h2>%s</h2><ul class="related">%s</ul>%s<p class="note">%s</p></div>'
                    % (PREFIX[lang] or "/", esc(ui["home"]), PREFIX[lang], esc(ui["nav_apps"]), esc(c["name"]), esc(c["h1"]), esc(c["card"]), esc(ui["free_badge"]), esc(ui["local_badge"]), esc(ui["kb_btn"]), t, esc(ui["hub_fav"]), esc(ui["noscript"]),
                       tool_html + nxbar, esc(ui["how_h"]), esc(c["intro"]), how, esc(ui["method_h"]), esc(c["method"]), esc(ui["faq_h"]), faq, esc(ui["related_h"]), rel,
                       ('<h2>%s</h2><ul class="related">%s</ul>' % (esc(ui["more_tools"]), sib)) if sib else "", esc(ui["privacy_local"])))
            url = PREFIX[lang] + "/apps/%s/" % t
            alts = {l: PREFIX[l] + "/apps/%s/" % t for l in LANGS if _dash.allowed(t, l)}
            ld = [{"@context": "https://schema.org", "@type": "SoftwareApplication", "name": c["name"], "description": c["desc"], "url": base + url, "applicationCategory": "DeveloperApplication",
                   "operatingSystem": "Any (web browser)", "inLanguage": lang, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "isAccessibleForFree": True},
                  {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]},
                  {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                      {"@type": "ListItem", "position": 1, "name": ui["home"], "item": base + PREFIX[lang] + "/"},
                      {"@type": "ListItem", "position": 2, "name": ui["nav_apps"], "item": base + PREFIX[lang] + "/apps/"},
                      {"@type": "ListItem", "position": 3, "name": c["name"], "item": base + url}]}]
            js = tool_js = open(os.path.join(tdir, "tool.js"), encoding="utf-8").read()
            ui_json = json.dumps(ui, ensure_ascii=False).replace("</", "<\\/")
            inl = "".join('<script id="data-%s" type="application/json">%s</script>' % (k, open(os.path.join(HERE, "data", k + ".json"), encoding="utf-8").read().replace("</", "<\\/")) for k in m.get("data", []))
            if ap is not None and len(tool_js) > 24000:   # big tool script: one cached file for all languages (keeps every page under the 150 KB audit cap)
                fn = "tool-%s.js" % t
                open(os.path.join(a_out, fn), "w", encoding="utf-8").write(tool_js)
                tj = '<script src="%s%s?v=%s"></script>' % (ap, fn, hashlib.sha1(tool_js.encode("utf-8")).hexdigest()[:10])
            else:
                tj = "<script>%s</script>" % tool_js
            script = ('<script id="i18n" type="application/json">%s</script>%s%s%s' % (ui_json, inl, js_tag(ap), tj))
            d = os.path.join(out_dir, PREFIX[lang].lstrip("/"), "apps", t); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(lang, base, c["title"], c["desc"], url, alts, ld, body, ui, header_fn, footer_fn, script, ap=ap, head_extra=head_extra, og=og_for("tool-" + t, lang)))
            built.append(url)
    mj = jload(os.path.join(HERE, "data", "models.json"))
    built += _cmp.build(mj, LANGS, PREFIX, base, out_dir, page, header_fn, footer_fn, ap, head_extra, lambda l: common[l], og_for,
                        lambda ui: '<script id="i18n" type="application/json">%s</script>%s' % (json.dumps({k: v for k, v in ui.items() if k.startswith("fr_")}, ensure_ascii=False).replace("</", "<\\/"), js_tag(ap)))
    # sitemap fragment for the website session (urls + hreflang)
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    bset = set(built)
    for u in built:
        slug = next((u[len(PREFIX[l]):] for l in LANGS if PREFIX[l] and u.startswith(PREFIX[l] + "/")), u)
        sm.append("<url><loc>%s%s</loc>%s</url>" % (base, u, "".join('<xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>' % (HL.get(l, l), base, PREFIX[l] + slug) for l in LANGS if PREFIX[l] + slug in bset)))
    sm.append("</urlset>")
    open(os.path.join(out_dir, "apps", "sitemap-apps.xml"), "w", encoding="utf-8").write("\n".join(sm))
    return built


if __name__ == "__main__":
    out = None; base = os.environ.get("SITE_BASE_URL", "https://aistepguide.com")
    a = sys.argv[1:]
    if "--out" in a: out = a[a.index("--out") + 1]
    if "--base" in a: base = a[a.index("--base") + 1]
    ap = None if "--inline" in a else "/apps/assets/"
    b = build(out, base, ap=ap)
    print("built %d pages" % len(b))
