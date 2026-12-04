"""Homepage v4 (2026-12): search-first hero + goal chips, "only here" differentiators, learning paths,
new/updated list, free tools row, topic hubs, trust band, offline/app card.
Strings: site/home_i18n.json (15 languages, en fallback). CSS: the /* home v4 */ block in static/style.css.
Called from build.py build_home(): body(lang, globals()) -> (html, js)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
H = json.load(open(os.path.join(HERE, "home_i18n.json"), encoding="utf-8"))
REG = json.load(open(os.path.join(HERE, "apps", "registry.json"), encoding="utf-8"))
GOALS = (("basics", "c:basics", "g_basics"), ("prompting", "c:prompting", "g_prompting"), ("workflows", "c:workflows", "g_workflows"),
         ("agents-tools", "c:agents-tools", "g_agents"), ("tools", "tools", "g_tools"), ("safety", "a:safety", "g_safety"))
PATHS = (("b", ("tokens", "context", "prompts", "hallucination")), ("i", ("agents", "mcp", "claude-code", "automation")))
SVG = '<svg viewBox="0 0 24 24" width="%d" height="%d" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
IC = {"listen": '<path d="M3 14v-2a9 9 0 0 1 18 0v2"/><rect x="3" y="14" width="4" height="7" rx="1.5"/><rect x="17" y="14" width="4" height="7" rx="1.5"/>',
      "tools": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
      "sheet": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h5"/>',
      "video": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M10 9.5v5l4.5-2.5z"/>',
      "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
      "check": '<path d="M20 6L9 17l-5-5"/>',
      "offline": '<path d="M12 3v12M7 10l5 5 5-5"/><path d="M4 19h16"/>'}


TOOL_ICON = {"tokens": "tokens", "models": "compare", "prompt": "prompts", "agents": "agents", "dev": "settings", "safety": "safety", "video": "video-maker", "create": "video-maker"}


def ic(k, n=20):
    return SVG % (n, n, IC[k])


def t(lang, k):
    return H.get(lang, {}).get(k) or H["en"][k]


def tools_for(lang, g):
    """[(id, name, cat)] of /apps/ tools built for this language, by registry rank."""
    BA = g.get("_BA")
    if not BA or lang not in g["APPS_LANGS"]:
        return []
    out = []
    for x in sorted(REG["tools"], key=lambda x: x.get("rank", 99)):
        p = os.path.join(HERE, "apps", "tools", x["id"], "meta.json")
        if not os.path.exists(p) or not BA._dash.allowed(x["id"], lang):
            continue
        try:
            ln = dict(json.load(open(p, encoding="utf-8"))["lang"])
            if lang in BA.BUNDLES and x["id"] in BA.BUNDLES[lang].get("tools", {}):
                ln[lang] = BA.BUNDLES[lang]["tools"][x["id"]]["lang"]
            c = BA.L(lang, ln); out.append((x["id"], c["name"], x.get("cat", "tokens"), c.get("card", "")))
        except Exception:
            continue
    return out


def has_audio(lang, a):
    return os.path.exists(os.path.join(HERE, "listen_audio", lang, a["slug"] + ".json"))


def body(lang, g):
    s, esc, P, D = g["STR"][lang], g["esc"], g["PREFIX"][lang], g["DATA"][lang]
    arts, ress = D["article"], D["resource"]
    tools = tools_for(lang, g)
    turl = g["tools_url"](lang)
    cats = g["CATS"]
    cat_url = lambda c: "%s/topics/%s/" % (P, c)

    # 1. hero: promise + search + goal chips
    def goal_href(dest):
        k, _, v = dest.partition(":")
        if k == "c":
            return cat_url(v)
        if k == "a" and v in arts:
            return arts[v]["url"]
        return turl
    ccount = {}
    for a in arts.values():
        ccount[a["_m"]["category"]] = ccount.get(a["_m"]["category"], 0) + 1
    def goal_n(c, d):
        return ccount.get(c, 0) if d.startswith("c:") else (len(tools) if d == "tools" else 0)
    chips = "".join('<a class="goal" data-cat="%s" href="%s"><i></i>%s%s</a>' % (c, goal_href(d), esc(t(lang, k)), ('<b class="gn">%d</b>' % goal_n(c, d)) if goal_n(c, d) else "")
                    for c, d, k in GOALS if not (d.startswith("a:") and d[2:] not in arts))
    hero = ('<section class="h4"><span class="kicker">%s</span><h1>%s</h1><p class="sub4">%s</p>'
            '<form class="hsearch" role="search" action="%s/search/" method="get">%s<label class="vh" for="q">%s</label>'
            '<input id="q" name="q" type="search" placeholder="%s" autocomplete="off" enterkeyhint="search"><kbd aria-hidden="true">/</kbd>'
            '<button class="btn primary" type="submit">%s</button></form>'
            '<p class="glab">%s</p><nav class="goals" aria-label="%s">%s</nav></section>'
            % (esc(t(lang, "kicker")), esc(t(lang, "h1")), esc(t(lang, "sub")), P, ic("search"), esc(t(lang, "search_ph")),
               esc(t(lang, "search_ph")), esc(t(lang, "search_btn")), esc(t(lang, "goal_label")), esc(t(lang, "goal_label")), chips))

    # 2. only here: 4 differentiators with live counts
    listen_target = next((arts[i]["url"] for i in ("tokens", "prompts") if i in arts and has_audio(lang, arts[i])), None) \
        or next((a["url"] for a in arts.values() if has_audio(lang, a)), P + "/guides/")
    own = g["own_ch"](lang)[0]
    vids = [a["url"] for a in g["sorted_articles"](lang) if a.get("video")]   # never link another language's channel (seo_audit rule)
    video_href = g["yt_url"](own) if own and own.get("handle") else (vids[0] if vids else None)
    tiles = [("listen", listen_target, t(lang, "o_listen_n").replace("{n}", str(len(g["FULL"]))), t(lang, "o_listen"), "", "#22d3ee"),
             ("tools", turl, t(lang, "o_tools_n").replace("{n}", str(len(tools) or len(REG["tools"]))), t(lang, "o_tools"), "", "#4ade80"),
             ("sheet", P + "/resources/", t(lang, "o_sheets_n").replace("{n}", str(len(ress))), t(lang, "o_sheets"), "", "#facc15"),
             ("video", video_href, t(lang, "o_video_n"), t(lang, "o_video"), ' rel="noopener" target="_blank"' if (video_href or "").startswith("http") else "", "#c084fc")]
    tiles = [x for x in tiles if x[1]]
    only = ('<section class="block rv"><h2 class="h4t">%s</h2><div class="only n%d">%s</div></section>'
            % (esc(t(lang, "only_title")), len(tiles), "".join('<a class="ot" href="%s"%s style="--c:%s"><span class="oi">%s</span><b>%s</b><span>%s</span></a>'
                                                   % (u, ex, c, ic(k, 22), esc(n), esc(d)) for k, u, n, d, ex, c in tiles)))

    # 3. learning paths (tabs; without JS both lists show)
    mins = lambda a: max(1, round(a["words"] / 200))
    lis = []
    tabs = []
    for n, (lv, ids) in enumerate(PATHS):
        ids = [i for i in ids if i in arts]
        if not ids:
            continue
        steps = "".join('<li style="--c:%s"><span class="pn">%02d</span><a href="%s">%s</a><span class="pm">%d %s%s</span></li>'
                        % (g["CAT_COLOR"].get(arts[i]["_m"]["category"], "#22d3ee"), k + 1, arts[i]["url"], esc(arts[i]["title"]), mins(arts[i]), esc(s["read_short"]),
                           (' · <span class="la">%s%s</span>' % (ic("listen", 13), esc(t(lang, "listen")))) if has_audio(lang, arts[i]) else "")
                        for k, i in enumerate(ids))
        tabs.append('<button type="button" role="tab" aria-selected="%s" aria-controls="pp-%s" id="pt-%s">%s</button>' % ("true" if not tabs else "false", lv, lv, esc(t(lang, "path_" + lv))))
        lis.append('<div class="ppan" id="pp-%s" role="tabpanel" aria-labelledby="pt-%s"><ol class="path">%s</ol></div>' % (lv, lv, steps))
    path = ('<section class="block rv"><div class="shead"><h2 class="h4t">%s</h2></div><p class="sub">%s</p><div class="ptabs" role="tablist">%s</div>%s</section>'
            % (esc(t(lang, "path_title")), esc(t(lang, "path_sub")), "".join(tabs), "".join(lis))) if lis else ""

    # 4. new & updated (compact rows, no images)
    rows = sorted(arts.values(), key=lambda a: (a.get("updated", a["date"]), a["date"]), reverse=True)[:6]
    new = ('<section class="block rv"><div class="shead"><h2 class="h4t">%s</h2><a href="%s/guides/">%s →</a></div><ul class="nlist">%s</ul></section>'
           % (esc(t(lang, "new_title")), P, esc(s["all_guides"]),
              "".join('<li data-cat="%s" style="--c:%s"><i></i><a href="%s">%s</a><span class="nm">%s<time datetime="%s">%s</time></span></li>'
                      % (a["_m"]["category"], g["CAT_COLOR"].get(a["_m"]["category"], "#22d3ee"), a["url"], esc(a["title"]),
                         ('<span class="la">%s%s</span>' % (ic("listen", 14), esc(t(lang, "listen")))) if has_audio(lang, a) else "",
                         a.get("updated", a["date"]), g["long_date"](a.get("updated", a["date"]), lang)) for a in rows)))

    # 5. free tools row
    tl = ""
    if tools:
        tl = ('<section class="block rv"><div class="shead"><h2 class="h4t">%s</h2><a href="%s">%s →</a></div><div class="trow">%s</div></section>'
              % (esc(t(lang, "tools_title")), turl, esc(s["nav_tools"]),
                 "".join('<a class="tcard" data-cat="%s" href="%s/apps/%s/">%s<b>%s</b><p>%s</p></a>' % (c, P, i, g["icon_svg"](TOOL_ICON.get(c, "tokens"), 22), esc(nm), esc(cd)) for i, nm, c, cd in tools[:8])))

    # 6. topic hubs
    cnt = {}
    for a in arts.values():
        cnt[a["_m"]["category"]] = cnt.get(a["_m"]["category"], 0) + 1
    hubs = ('<section class="block rv"><h2 class="h4t">%s</h2><div class="hubs">%s</div></section>'
            % (esc(t(lang, "hubs_title")), "".join('<a class="hub" data-cat="%s" style="--c:%s" href="%s">%s<b>%s</b><span>%d %s</span></a>'
                                                   % (c, g["CAT_COLOR"].get(c, "#22d3ee"), cat_url(c), g["icon_svg"](g["CAT_ICON"][c], 22), esc(cats[c].get(lang) or cats[c]["en"]), cnt[c], esc(s["stat_guides"]))
                                                   for c in cats if cnt.get(c))))

    # 7. trust band
    newest = max([a.get("updated", a["date"]) for a in arts.values()] or [g["TODAY"]])
    trust = ('<section class="block rv trust4"><h2 class="h4t">%s</h2><ul>%s</ul><p class="tm">%s %s · <a href="%s#%s">%s</a> · <a href="%s">%s</a></p></section>'
             % (esc(t(lang, "trust_title")), "".join("<li>%s<span>%s</span></li>" % (ic("check", 18), esc(t(lang, k))) for k in ("t1", "t2", "t3")),
                esc(s["updated_label"]), g["short_date"](newest, lang), g["page_url"](lang, "about"), s["how_anchor"], esc(t(lang, "trust_link")),
                g["page_url"](lang, "ai"), esc((D["page"].get("ai") or g["DATA"]["en"]["page"]["ai"])["title"])))

    # 8. offline / app + channel
    yt = ('<a class="btn" href="%s" rel="noopener" target="_blank">%s</a>' % (g["yt_url"](own), esc(s["cta_youtube"]))) if own and own.get("handle") else ""
    app = ('<section class="block rv"><div class="app4">%s<div><h2 class="h4t">%s</h2><p>%s</p></div><div class="btns"><button class="btn primary inst4" type="button" hidden>%s</button>%s</div></div></section>'
           % (ic("offline", 28), esc(t(lang, "app_title")), esc(t(lang, "app_text")), esc(t(lang, "app_btn")), yt))

    js = ("(function(){var b=[].slice.call(document.querySelectorAll('.ptabs [role=tab]'));if(b.length>1){var sel=function(x){b.forEach(function(y){var on=y===x;y.setAttribute('aria-selected',on);"
          "document.getElementById(y.getAttribute('aria-controls')).hidden=!on})};b.forEach(function(x){x.addEventListener('click',function(){sel(x)})});sel(b[0])}"
          "var ib=document.querySelector('.inst4');if(ib){addEventListener('beforeinstallprompt',function(){ib.hidden=false});"
          "ib.addEventListener('click',function(){var h=document.querySelector('header .install');if(h)h.click();ib.hidden=true})}})();")
    return hero + only + path + new + tl + hubs + trust + app, js
