"""Server-rendered /apps/ dashboard and /apps/c/<cat>/ category pages, driven by registry.json.
All cards are in the HTML (crawlable); hub/hub.js adds search, sort, filters, view toggle, pins and recents."""
import html, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
esc = lambda s: html.escape(str(s), quote=True)
REG = json.load(open(os.path.join(HERE, "registry.json"), encoding="utf-8"))
ICONS = json.load(open(os.path.join(HERE, "static", "icons.json"), encoding="utf-8"))
REG_BY = {t["id"]: t for t in REG["tools"]}
CATS = [c["id"] for c in REG["categories"]]
CAT_ICON = {c["id"]: c["icon"] for c in REG["categories"]}


def allowed(tool_id, lang):
    """registry "langs": ["en","vi"] limits a tool to those languages (new tools can ship EN/VI before the 13 bundles have their strings).
    Tools without a registry entry are not built at all."""
    t = next((x for x in REG["tools"] if x["id"] == tool_id), None)
    return t is not None and (not t.get("langs") or lang in t["langs"])


def page_tools():
    """ids of tools built by build_apps.py (entries without an external href)."""
    return [t["id"] for t in REG["tools"] if not t.get("href")]


def ico(name, cls="ic"):
    return '<svg class="%s" aria-hidden="true" focusable="false"><use href="#i-%s"/></svg>' % (cls, name)


def sprite(names):
    sy = "".join('<symbol id="i-%s" viewBox="0 0 24 24">%s</symbol>' % (n, ICONS[n]) for n in sorted(set(names)) if n in ICONS)
    return ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round">%s</svg>' % sy)


def entries(lang, P, ui, names, verified):
    """list of dicts for cards: names[id] = (name, one-line desc, search keywords)."""
    out = []
    for t in REG["tools"]:
        if t["id"] not in names: continue
        n, d, kw = names[t["id"]]
        href = (P + t["href"]) if t.get("href") else "%s/apps/%s/" % (P, t["id"])
        out.append(dict(t, name=n, desc=d, kw=kw, url=href, ver=verified.get(t["id"], "")))
    return out


def card(e, ui):
    st = e.get("status")
    badges = ('<span class="b b-%s">%s</span>' % (st, esc(ui["d_" + st]))) if st else ""
    if e.get("ai"): badges += '<button type="button" class="b b-ai" data-ai="%s" data-tip="%s" hidden>%s</button>' % (" ".join(e["ai"]), esc(ui["k_intro"]), esc(ui["k_ai"]))
    meta = '<span class="t">%s</span>' % esc(ui["d_est"].replace("{n}", str(e["est"])))
    if e["ver"]: meta += '<span class="t ver">%s</span>' % esc(ui["verified_badge"].replace("{d}", e["ver"]))
    q = " ".join([e["name"], e["desc"], e["kw"], " ".join(e.get("tags", [])), ui["d_cat_" + e["cat"]]])
    return ('<li class="tc" data-id="%s" data-cat="%s" data-n="%s" data-q="%s" data-rank="%d" data-added="%s" data-off="%d" data-sig="%d" data-st="%s">'
            '<span class="tic">%s</span><div class="tb"><h3><a href="%s">%s</a></h3><p>%s</p><p class="snip" hidden></p><div class="tf"><p class="tm">%s%s</p>%s</div></div>'
            '<button class="pin" type="button" aria-pressed="false" aria-label="%s: %s">%s</button></li>'
            % (e["id"], e["cat"], esc(e["name"]), esc(q), e["rank"], e["added"], 1 if e.get("offline") else 0, 0 if e.get("signup") else 1, st or "",
               ico(e["icon"]), e["url"], esc(e["name"]), esc(e["desc"]), badges, meta,
               "" if e.get("href") and not e["href"].startswith("/apps/") else '<button class="btn sm qo" type="button" data-qo>%s%s</button>' % (ico("panel-right"), esc(ui["d_quick"])),
               esc(ui["d_pin"]), esc(e["name"]), ico("star")))


def _ticks(lang):
    """the home page's three short promises (site/home_i18n.json "kicker"), so both pages say the same thing"""
    import json, os
    h = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "home_i18n.json"), encoding="utf-8"))
    return h.get(lang, h["en"])["kicker"].split("·")


def render(lang, P, ui, all_entries, cat=None):
    """returns (body_html, item_list_entries)."""
    counts = {c: sum(1 for e in all_entries if e["cat"] == c) for c in CATS}
    shown = [e for e in all_entries if cat is None or e["cat"] == cat]
    shown.sort(key=lambda e: e["rank"])
    side = ['<a href="%s/apps/" data-c="all"%s>%s<span>%s</span><b class="n">%d</b></a>' % (P, "" if cat else ' aria-current="page"', ico("layout-grid"), esc(ui["d_all"]), len(all_entries)),
            '<button type="button" data-v="pinned">%s<span>%s</span><b class="n" id="npin">0</b></button>' % (ico("star"), esc(ui["hub_fav"])),
            '<button type="button" data-v="recent">%s<span>%s</span><b class="n" id="nrec">0</b></button>' % (ico("clock"), esc(ui["d_recent"]))]
    side.append('<h2 class="sh">%s</h2>' % esc(ui["d_cats"]))
    for c in CATS:
        if counts[c]:
            side.append('<a href="%s/apps/c/%s/" data-c="%s" data-cat="%s"%s>%s<span>%s</span><b class="n">%d</b></a>'
                        % (P, c, c, c, ' aria-current="page"' if c == cat else "", ico(CAT_ICON[c]), esc(ui["d_cat_" + c]), counts[c]))
    title = ui["d_cat_" + cat] if cat else ui["idx_h1"]
    sub = ui["d_cat_desc"].replace("{c}", ui["d_cat_" + cat]) if cat else ui["idx_sub"]
    crumbs = ('<a href="%s/">%s</a> / <a href="%s/apps/">%s</a> / %s' % (P or "", esc(ui["home"]), P, esc(ui["nav_apps"]), esc(title)) if cat
              else '<a href="%s/">%s</a> / %s' % (P or "", esc(ui["home"]), esc(ui["nav_apps"])))
    sorts = "".join('<option value="%s">%s</option>' % (k, esc(ui["d_sort_" + k])) for k in ("pop", "new", "az"))
    filt = "".join('<button class="chip" type="button" data-f="%s" aria-pressed="false">%s</button>' % (k, esc(ui[v])) for k, v in (("off", "d_offline"), ("sig", "d_nosignup"), ("new", "d_new")))
    body = ('<nav class="crumbs" aria-label="Breadcrumb">%s</nav>'
            '<div class="dash" data-cat="%s">'
            '<aside class="dside"><nav aria-label="%s">%s</nav><p class="small priv">%s</p></aside>'
            '<div class="dmain"><h1>%s</h1><p class="sub">%s</p>%s'
            '<div class="dbar" role="search"><div class="dq">%s<label class="sr" for="hq">%s</label><input id="hq" type="search" placeholder="%s" autocomplete="off" enterkeyhint="search" aria-controls="grid"></div>'
            '<div class="dctl"><div class="chips" role="group" aria-label="%s">%s</div>'
            '<label class="sel">%s <select id="dsort">%s</select></label><button class="btn sm kbtn" type="button" data-pal aria-keyshortcuts="Control+K Meta+K"><kbd>Ctrl K</kbd><span class="sr"> – %s</span></button><button class="btn sm" type="button" data-keys aria-label="%s">%s%s</button>'
            '<div class="seg" role="group" aria-label="%s"><button type="button" data-view="grid" aria-pressed="true" title="%s">%s<span class="sr">%s</span></button><button type="button" data-view="list" aria-pressed="false" title="%s">%s<span class="sr">%s</span></button></div></div></div>'
            '<p class="small" id="hcount" aria-live="polite"></p>'
            '<section id="dpin" class="drow" hidden><h2 class="h2s">%s</h2><ul class="dgrid" id="pgrid"></ul></section>'
            '<section id="drec" class="drow" hidden><h2 class="h2s">%s</h2><ul class="dgrid" id="rgrid"></ul></section>'
            '<ul class="dgrid" id="grid" data-view="grid">%s</ul>'
            '<div id="hempty" class="empty" hidden><p></p><button class="btn" type="button" id="dclear">%s</button></div>'
            '<p class="note">%s</p></div></div>%s'
            '<dialog class="drw" id="drw" aria-labelledby="drwT"><div class="drh"><h2 id="drwT"></h2><a class="btn" id="drwFull" href="#">%s</a><button class="btn icon" type="button" data-close aria-label="%s">%s</button></div>'
            '<div class="drb"><p class="drl" id="drwL" role="status">%s</p><div class="drerr" id="drwE" hidden><p>%s</p><a class="btn primary" id="drwE2" href="#">%s</a></div>'
            '<iframe id="drwF" title="" sandbox="allow-scripts allow-same-origin allow-forms allow-downloads" allow="clipboard-write"></iframe></div></dialog>'
            % (crumbs, cat or "all", esc(ui["d_cats"]), "".join(side), esc(ui["d_privacy"]),
               esc(title), esc(sub),
               "" if cat else '<ul class="ticks">%s</ul>' % "".join("<li>%s</li>" % esc(x.strip()) for x in _ticks(lang)),
               ico("search", "ic qi"), esc(ui["hub_search"]), esc(ui["hub_search"]),
               esc(ui["d_filters"]), filt, esc(ui["d_sort"]), sorts, esc(ui["kb_palette"]), esc(ui["k_title"]), ico("plug"), esc(ui["k_btn"]),
               esc(ui["d_view"]), esc(ui["d_grid"]), ico("layout-grid"), esc(ui["d_grid"]), esc(ui["d_list"]), ico("list"), esc(ui["d_list"]),
               esc(ui["d_pinned"]), esc(ui["d_recent"]),
               "".join(card(e, ui) for e in shown), esc(ui["d_clear"]), esc(ui["privacy_local"]),
               sprite([e["icon"] for e in all_entries] + [CAT_ICON[c] for c in CATS] + ["pin", "clock", "layout-grid", "list", "search", "panel-right", "x", "plug", "star"]),
               esc(ui["d_full"]), esc(ui["d_close"]), ico("x"), esc(ui["d_loading"]), esc(ui["d_embed_err"]), esc(ui["d_full"])))
    return body, shown
