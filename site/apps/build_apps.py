#!/usr/bin/env python3
"""Generate the free client-side tools (/apps/...) as static pages. stdlib only.

Usage:  python3 site/apps/build_apps.py [--out DIR] [--base https://aistepguide.com]
Default out = site/apps/dist (preview). For production the website build should call
build(out_dir=<public>, base=...) so files land in <public>/apps/ and <public>/vi/apps/.
Hooks: build(..., header_fn=lang->html, footer_fn=lang->html) lets build.py inject the real site header/footer.
"""
from datetime import datetime, timezone
import json, os, re, shutil, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compare as _cmp
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
ALL_LANGS = ["en", "vi", "pt", "de", "fr", "es", "it", "ru", "ja", "ko", "hi", "id", "th", "tr", "ar"]
PREFIX = {l: ("" if l == "en" else "/" + l) for l in ALL_LANGS}
RTL = {"ar"}
# EN + VI live in meta.json / i18n/*.json; every other language ships as one bundle lang/<l>.json (see i18n_tool.py).
# A language is built only when its bundle passes i18n_tool.check (no half-translated pages).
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
            except Exception as e:
                print("WARN lang %s skipped: %s" % (l, e))
    return out
BUNDLES = _bundles()
LANGS = ["en", "vi"] + [l for l in ALL_LANGS[2:] if l in BUNDLES]
TOOLS = ["ai-token-counter", "context-window-checker", "prompt-caching-calculator", "ai-model-price-compare",
         "prompt-builder", "claude-md-generator", "llms-txt-robots-generator", "prompt-injection-checklist",
         "agent-cost-estimator", "mcp-config-generator", "tokenizer-visualizer"]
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


def L(lang, d):
    """pick language from a dict with en fallback"""
    return d.get(lang) or d["en"]


def default_header(lang, ui):
    p = PREFIX[lang]
    sw = "".join('<a href="%s" hreflang="%s"%s>%s</a>' % ((PREFIX[l] + "/apps/" if l != "en" else "/apps/"), l, ' aria-current="true"' if l == lang else "", l.upper()) for l in LANGS)
    return ('<header class="site"><div class="wrap"><a class="brand" href="%s/">AI <b>Step</b> Guide</a><nav class="main" aria-label="Main">'
            '<a href="%s/guides/">%s</a><a href="%s/apps/" aria-current="page">%s</a><a href="%s/tools/">%s</a>%s</nav></div></header>'
            % (p or "/", p, esc(ui["nav_guides"]), p, esc(ui["nav_apps"]), p, esc(ui["nav_estimator"]), sw))


def default_footer(lang, ui):
    return '<footer class="site"><div class="wrap"><p>%s</p><p>&copy; AI Step Guide</p></div></footer>' % esc(ui["privacy_local"])


def css_tag(ap):
    if ap is None:   # preview mode: inline everything (used for file:// screenshots)
        return "<style>%s</style>" % open(os.path.join(HERE, "static", "apps.css"), encoding="utf-8").read()
    return '<link rel="stylesheet" href="%sapps.css">' % ap


def js_tag(ap):
    if ap is None:
        return "<script>%s</script>" % open(os.path.join(HERE, "static", "apps.js"), encoding="utf-8").read()
    return '<script src="%sapps.js"></script>' % ap


def page(lang, base, title, desc, canonical, alts, ld, body, ui, header_fn, footer_fn, script="", noindex=False, ap="/apps/assets/", head_extra="", og=None):
    og = og or "/img/og-default.png"
    hl = "".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (l, base, u) for l, u in alts.items())
    if "en" in alts:
        hl += '<link rel="alternate" hreflang="x-default" href="%s%s">' % (base, alts["en"])
    ldj = "".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in ld)
    return ('<!doctype html><html lang="%s"%s><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s%s">%s%s'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:type" content="website"><meta property="og:url" content="%s%s"><meta property="og:image" content="%s%s"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="%s%s">'
            '<meta name="theme-color" content="#0a0e1a"><meta name="color-scheme" content="dark light"><script>(function(){var t=\'dark\';try{if(localStorage.getItem(\'theme\')===\'light\')t=\'light\'}catch(e){}var d=document.documentElement;d.setAttribute(\'data-theme\',t);d.style.colorScheme=t;d.style.background=t===\'light\'?\'#f6f8fc\':\'#0a0e1a\';var m=document.querySelector(\'meta[name=theme-color]\');if(m)m.setAttribute(\'content\',t===\'light\'?\'#f6f8fc\':\'#0a0e1a\')})();</script><link rel="icon" href="/favicon.svg" type="image/svg+xml">%s%s%s</head><body>'
            '<a class="skip" href="#main">%s</a>%s<main id="main" class="wrap">%s</main>%s%s</body></html>'
            % (lang, ' dir="rtl"' if lang in RTL else "", esc(title), esc(desc), base, canonical, hl, '<meta name="robots" content="noindex">' if noindex else "",
               esc(title), esc(desc), base, canonical, base, og, base, og, css_tag(ap), "", ldj + head_extra, esc(ui["skip"]), header_fn(lang, ui), body, footer_fn(lang, ui), script))


def build(out_dir=None, base="https://aistepguide.com", header_fn=None, footer_fn=None, ap="/apps/assets/", head_extra=""):
    out_dir = out_dir or os.path.join(HERE, "dist")
    header_fn = header_fn or default_header; footer_fn = footer_fn or default_footer
    common = {l: (BUNDLES[l]["common"] if l in BUNDLES else jload(os.path.join(HERE, "i18n", l + ".json"))) for l in LANGS}
    for l in BUNDLES:
        _cmp.S[l] = BUNDLES[l]["compare"]
    shutil.rmtree(os.path.join(out_dir, "apps"), ignore_errors=True)
    a_out = os.path.join(out_dir, "apps", "assets"); os.makedirs(a_out, exist_ok=True)
    for f in ("apps.css", "apps.js"):
        shutil.copy(os.path.join(HERE, "static", f), a_out)
    if os.path.isdir(os.path.join(HERE, "static", "og")):
        shutil.copytree(os.path.join(HERE, "static", "og"), os.path.join(a_out, "og"))
    def og_for(key, lang):
        for name in ("%s-%s" % (key, lang), "%s-en" % key):
            if os.path.exists(os.path.join(HERE, "static", "og", name + ".png")):
                return "/apps/assets/og/%s.png" % name
        return None
    art = {l: articles(l) for l in LANGS}
    metas = {t: jload(os.path.join(HERE, "tools", t, "meta.json")) for t in TOOLS if os.path.exists(os.path.join(HERE, "tools", t, "meta.json"))}
    for l, bd in BUNDLES.items():
        for t, m in metas.items():
            m["lang"][l] = bd["tools"][t]["lang"]; m["ui"][l] = bd["tools"][t]["ui"]
    built = []
    for lang in LANGS:
        ui0 = common[lang]
        # index = dashboard (cards rendered at build time for SEO; hub.js adds search, filters, favorites)
        P = PREFIX[lang]
        cards = ""
        mj0 = jload(os.path.join(HERE, "data", "models.json"))
        def card(id_, cat_, name, desc, href, kw, ver):
            return ('<li data-id="%s" data-cat="%s" data-n="%s" data-q="%s"><a href="%s"><span class="cat">%s</span><b>%s</b><span class="d">%s</span><span class="meta">%s</span></a>'
                    '<button class="star" type="button" aria-pressed="false" aria-label="%s: %s">☆</button></li>'
                    % (id_, cat_, esc(name), esc(" ".join([name, desc, kw])), href, esc(ui0["cat_" + cat_]), esc(name), esc(desc), esc(ui0["verified_badge"].replace("{d}", ver)) if ver else esc(ui0["local_badge"]), esc(ui0["star"]), esc(name)))
        for t, m in metas.items():
            c = L(lang, m["lang"])
            cards += card(t, m.get("cat", "workflow"), c["name"], c["card"], "%s/apps/%s/" % (P, t), c.get("kw", ""), mj0["updated"] if "models" in m.get("data", []) else "")
        cards += card("compare", "cost", ui0["cmp_card_name"], ui0["cmp_card"], P + "/apps/compare/", ui0.get("cmp_kw", ""), mj0["updated"])
        try:  # video maker lives in site/tools (owned by another session): card only, strings read from site/strings.json
            sv = jload(os.path.join(SITE, "strings.json")).get(lang, {})
            if sv.get("vm_title"):
                cards += card("video-maker", "workflow", sv["vm_title"], sv.get("vm_card_desc", ""), P + "/tools/video-maker/", "video shorts explainer maker vertical tạo video", "")
        except Exception:
            pass
        cats = [("all", ui0["hub_all"]), ("fav", "★ " + ui0["hub_fav"])] + [(k, ui0["cat_" + k]) for k in ("cost", "context", "prompt", "safety", "workflow")]
        chips = "".join('<button class="chip" type="button" data-cat-btn="%s" aria-pressed="%s">%s</button>' % (k, "true" if k == "all" else "false", esc(v)) for k, v in cats)
        body = ('<nav class="crumbs" aria-label="Breadcrumb"><a href="%s/">%s</a> / %s</nav><h1>%s</h1><p class="sub">%s</p>'
                '<div class="hubbar"><label class="sr" for="hq">%s</label><input id="hq" type="search" placeholder="%s" autocomplete="off" enterkeyhint="search"><div class="chips" role="group" aria-label="%s">%s</div><p class="small" id="hcount" aria-live="polite"></p></div>'
                '<section id="hrecent" hidden><h2 class="h2s">%s</h2><ul class="related" id="hrl"></ul></section>'
                '<ul class="tools-grid" id="grid">%s</ul><p id="hempty" class="note" hidden></p>'
                '<p><a href="%s/apps/compare/">%s</a></p><p class="note">%s</p>'
                % (P or "/", esc(ui0["home"]), esc(ui0["nav_apps"]), esc(ui0["idx_h1"]), esc(ui0["idx_sub"]), esc(ui0["hub_search"]), esc(ui0["hub_search"]), esc(ui0["hub_all"]), chips, esc(ui0["hub_recent"]), cards, P, esc(ui0["cmp_more"]), esc(ui0["privacy_local"])))
        hub_script = ('<script id="i18n" type="application/json">%s</script>%s<script>%s</script>'
                      % (json.dumps(ui0, ensure_ascii=False).replace("</", "<\\/"), js_tag(ap), open(os.path.join(HERE, "hub", "hub.js"), encoding="utf-8").read()))
        alts = {l: PREFIX[l] + "/apps/" for l in LANGS}
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": ui0["idx_h1"], "description": ui0["idx_sub"], "url": base + PREFIX[lang] + "/apps/"}]
        d = os.path.join(out_dir, PREFIX[lang].lstrip("/"), "apps"); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(lang, base, ui0["idx_title"], ui0["idx_sub"], PREFIX[lang] + "/apps/", alts, ld, body, ui0, header_fn, footer_fn, hub_script, ap=ap, head_extra=head_extra, og=og_for("hub", lang)))
        built.append(PREFIX[lang] + "/apps/")
        for t, m in metas.items():
            c = L(lang, m["lang"]); ui = dict(ui0); ui.update(L(lang, m["ui"]))
            tdir = os.path.join(HERE, "tools", t)
            raw = open(os.path.join(tdir, "body.html"), encoding="utf-8").read()
            vals = dict(ui); vals.update({"h1": c["h1"], "sources_url": "#", "cmp_href": PREFIX[lang] + "/apps/compare/"})
            tool_html = re.sub(r"\{\{(\w+)\}\}", lambda mo: esc(vals.get(mo.group(1), "{{%s}}" % mo.group(1))), raw)
            left = re.findall(r"\{\{(\w+)\}\}", tool_html)
            if left:
                print("WARN %s/%s missing keys: %s" % (lang, t, sorted(set(left))))
            how = "".join("<li>%s</li>" % esc(x) for x in c["how"])
            faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in c["faq"])
            rel = ""
            for rid in m["related"]:
                if rid in art[lang]:
                    sl, ti = art[lang][rid]; rel += '<li><a href="%s/guides/%s/">%s</a></li>' % (PREFIX[lang], sl, esc(ti))
            sib = "".join('<li><a href="%s/apps/%s/">%s</a></li>' % (PREFIX[lang], o, esc(L(lang, metas[o]["lang"])["name"])) for o in m.get("see_also", []) if o in metas)
            body = ('<nav class="crumbs" aria-label="Breadcrumb"><a href="%s/">%s</a> / <a href="%s/apps/">%s</a> / %s</nav><h1>%s</h1><p class="sub">%s</p><p><span class="badge free">%s</span> <span class="badge">%s</span> <button type="button" class="badge kbbtn" data-kb aria-keyshortcuts="Shift+Slash"><kbd>?</kbd> %s</button></p>'
                    '<noscript><p class="note">%s</p></noscript>%s<h2>%s</h2><ol>%s</ol><h2>%s</h2><p>%s</p><h2>%s</h2>%s<h2>%s</h2><ul class="related">%s</ul>%s<p class="note">%s</p>'
                    % (PREFIX[lang] or "/", esc(ui["home"]), PREFIX[lang], esc(ui["nav_apps"]), esc(c["name"]), esc(c["h1"]), esc(c["intro"]), esc(ui["free_badge"]), esc(ui["local_badge"]), esc(ui["kb_btn"]), esc(ui["noscript"]),
                       tool_html, esc(ui["how_h"]), how, esc(ui["method_h"]), esc(c["method"]), esc(ui["faq_h"]), faq, esc(ui["related_h"]), rel,
                       ('<h2>%s</h2><ul class="related">%s</ul>' % (esc(ui["more_tools"]), sib)) if sib else "", esc(ui["privacy_local"])))
            url = PREFIX[lang] + "/apps/%s/" % t
            alts = {l: PREFIX[l] + "/apps/%s/" % t for l in LANGS}
            ld = [{"@context": "https://schema.org", "@type": "SoftwareApplication", "name": c["name"], "description": c["desc"], "url": base + url, "applicationCategory": "DeveloperApplication",
                   "operatingSystem": "Any (web browser)", "inLanguage": lang, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "isAccessibleForFree": True},
                  {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]},
                  {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                      {"@type": "ListItem", "position": 1, "name": ui["home"], "item": base + (PREFIX[lang] or "/")},
                      {"@type": "ListItem", "position": 2, "name": ui["nav_apps"], "item": base + PREFIX[lang] + "/apps/"},
                      {"@type": "ListItem", "position": 3, "name": c["name"], "item": base + url}]}]
            js = tool_js = open(os.path.join(tdir, "tool.js"), encoding="utf-8").read()
            ui_json = json.dumps(ui, ensure_ascii=False).replace("</", "<\\/")
            inl = "".join('<script id="data-%s" type="application/json">%s</script>' % (k, open(os.path.join(HERE, "data", k + ".json"), encoding="utf-8").read().replace("</", "<\\/")) for k in m.get("data", []))
            script = ('<script id="i18n" type="application/json">%s</script>%s%s<script>%s</script>' % (ui_json, inl, js_tag(ap), tool_js))
            d = os.path.join(out_dir, PREFIX[lang].lstrip("/"), "apps", t); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(lang, base, c["title"], c["desc"], url, alts, ld, body, ui, header_fn, footer_fn, script, ap=ap, head_extra=head_extra, og=og_for("tool-" + t, lang)))
            built.append(url)
    mj = jload(os.path.join(HERE, "data", "models.json"))
    built += _cmp.build(mj, LANGS, PREFIX, base, out_dir, page, header_fn, footer_fn, ap, head_extra, lambda l: common[l], og_for)
    # sitemap fragment for the website session (urls + hreflang)
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u in built:
        slug = next((u[len(PREFIX[l]):] for l in LANGS if PREFIX[l] and u.startswith(PREFIX[l] + "/")), u)
        sm.append("<url><loc>%s%s</loc>%s</url>" % (base, u, "".join('<xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>' % (l, base, PREFIX[l] + slug) for l in LANGS)))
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
