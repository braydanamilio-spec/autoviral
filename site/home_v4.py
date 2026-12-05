"""Homepage v4 (2026-12): headline + CTA hero, "see it first" carousel, 3 steps, weekly AI headlines (content radar), "only here" differentiators, learning paths,
new/updated list, free tools row, topic hubs, trust band, offline/app card.
Strings: site/home_i18n.json (15 languages, en fallback). CSS: the /* home v4 */ block in static/style.css.
Called from build.py build_home(): body(lang, globals()) -> (html, js)."""
import json, os, re
from datetime import datetime, timedelta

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


RADAR = os.path.join(HERE, "..", "pipeline", "data", "radar.json")   # written by the news crawler (pipeline/radar.py)
HOT_DAYS, HOT_MAX = 7, 8
HOT_LINK = {"agents": "agents", "coding": "claude-code", "rag": "rag", "research": "hallucination", "learn": "prompts", "models": "tokens", "local": "context"}
CHAN = {"pt": "pt-BR"}


def when(s):
    try:
        return datetime.strptime(s[:16], "%Y-%m-%dT%H:%M")
    except (TypeError, ValueError):
        return None


def radar(lang, now):
    """(items, updated) of this week's headlines for the language; ([], None) when there is no fresh data (section hidden)."""
    try:
        d = json.load(open(RADAR, encoding="utf-8"))
        chan, known = CHAN.get(lang, lang), d.get("channels", [])
        chan = chan if chan in known else "en"
        now = when(now)
        rows = [x for x in d["items"] if x.get("type") != "repo" and chan in x.get("channels", []) and str(x.get("url", "")).startswith("https://")
                and x.get("title") and (when(x.get("published")) or datetime.min) >= now - timedelta(days=HOT_DAYS)]
        stamps = [t for t in [when(d.get("repos_at"))] + [when(x.get("published")) for x in rows] if t]
        if not rows or not stamps or max(stamps) < now - timedelta(days=3):
            return [], None
        return sorted(rows, key=lambda x: (-x.get("score", 0), x.get("id", "")))[:HOT_MAX], max(stamps)
    except (OSError, ValueError, KeyError, TypeError):
        return [], None


def hot_section(lang, g, arts, turl):
    esc, s = g["esc"], g["STR"][lang]
    rows, upd = radar(lang, g["NOW"])
    if not rows:
        return "", ""
    lis, topics = [], []
    for x in rows:
        tp = [k for k in x.get("topics", []) if re.fullmatch(r"[a-z]+", k)]
        topics += [k for k in tp if k not in topics]
        host = re.sub(r"^www\.", "", x["url"].split("/")[2])
        art_id = next((HOT_LINK[k] for k in tp if HOT_LINK.get(k) in arts), None)
        ours = ('<a class="hmore" href="%s">%s: %s →</a>' % (arts[art_id]["url"], esc(t(lang, "hot_more")), esc(arts[art_id]["title"]))) if art_id \
            else '<a class="hmore" href="%s">%s →</a>' % (turl, esc(t(lang, "g_tools")))
        lis.append('<li data-t="%s"><a class="hsrc" href="%s" rel="noopener nofollow" target="_blank" lang="en" dir="ltr">%s</a><span class="hhost">%s</span>%s</li>'
                   % (" ".join(tp), esc(x["url"]), esc(x["title"]), esc(host), ours))
    chips = ""
    if len(topics) > 1:
        chips = '<div class="hfil" role="group" aria-label="%s">%s</div>' % (esc(t(lang, "hot_title")), "".join(
            '<button type="button" data-t="%s" aria-pressed="%s">%s</button>' % (k, "true" if not k else "false", esc(s["tab_all"]) if not k else k.upper() if k == "rag" else k)
            for k in [""] + topics[:6]))
    stamp = upd.strftime("%Y-%m-%dT%H:%M")
    html = ('<section class="block rv alt4 hot"><div class="shead"><h2 class="h4t">%s</h2></div><p class="sub">%s</p><p class="hupd"><time datetime="%sZ">%s</time></p>%s<ul class="hlist">%s</ul></section>'
            % (esc(t(lang, "hot_title")), esc(t(lang, "hot_sub")), stamp,
               esc(t(lang, "hot_upd").replace("{t}", "%s %s" % (g["long_date"](stamp[:10], lang), stamp[11:]))), chips, "".join(lis)))
    js = ("(function(){var b=[].slice.call(document.querySelectorAll('.hfil button'));b.forEach(function(x){x.addEventListener('click',function(){var f=x.getAttribute('data-t');"
          "b.forEach(function(y){y.setAttribute('aria-pressed',y===x)});document.querySelectorAll('.hlist li').forEach(function(l){l.hidden=!!f&&l.getAttribute('data-t').split(' ').indexOf(f)<0})})})})();")
    return html, js


SHOTS = os.path.join(HERE, "static", "shots")   # real tool screenshots (tests/tool_shots.py, CI), per language; copied to /img/shots/


def shot(lang, tool, alt, eager=False):
    if not os.path.exists(os.path.join(SHOTS, lang, tool + ".webp")):
        return ""
    return '<img class="shot" src="/img/shots/%s/%s.webp" width="720" height="450" alt="%s" %s decoding="async">' % (lang, tool, alt, 'fetchpriority="low"' if eager else 'loading="lazy"')


def cat_names(lang, g):
    BA = g.get("_BA")
    if BA and lang in BA.BUNDLES:
        return BA.BUNDLES[lang]["common"]
    with open(os.path.join(HERE, "apps", "i18n", lang + ".json"), encoding="utf-8") as f:
        return json.load(f)


def showcase(lang, g, tools):
    """product frame + chip row + pausable marquee of tool names; and the filterable tool grid."""
    if not tools:
        return "", "", ""
    esc, P, s = g["esc"], g["PREFIX"][lang], g["STR"][lang]
    meta = {x["id"]: x for x in REG["tools"]}
    url = lambda i: "%s/apps/%s/" % (P, i)
    ico = lambda c: g["icon_svg"](TOOL_ICON.get(c, "tokens"), 20)
    lead = next((x for x in sorted(tools, key=lambda x: x[0] != "prompt-builder") if shot(lang, x[0], "")), None)   # its sample is localised
    frame = ('<figure class="frame"><a href="%s"><span class="fbar" aria-hidden="true"><i></i><i></i><i></i></span>%s</a><figcaption>%s</figcaption></figure>'
             % (url(lead[0]), shot(lang, lead[0], esc(lead[1]), True), esc(lead[1]))) if lead else ""
    chips = '<nav class="tchips" aria-label="%s">%s</nav>' % (esc(t(lang, "g_tools")), "".join(
        '<a data-cat="%s" href="%s">%s%s</a>' % (c, url(i), ico(c), esc(n)) for i, n, c, _ in tools[:8]))
    items = "".join("<li>%s</li>" % esc(n) for _, n, _, _ in tools[8:] or tools)
    mq = ('<div class="mq"><div class="mqv"><ul>%s</ul><ul aria-hidden="true">%s</ul></div><button type="button" class="mqb" aria-pressed="false" aria-label="%s" title="%s">%s</button></div>'
          % (items, items, esc(t(lang, "mq_pause")), esc(t(lang, "mq_pause")), SVG % (16, 16, '<path d="M9 5v14M15 5v14"/>')))
    ui = cat_names(lang, g)
    cats = []
    for x in tools:
        if x[2] not in cats:
            cats.append(x[2])
    tabs = "".join('<button type="button" data-c="%s" aria-pressed="%s">%s <b>%d</b></button>'
                   % (c, "false" if c else "true", esc(ui["d_cat_" + c] if c else s["tab_all"]), sum(1 for x in tools if not c or x[2] == c)) for c in [""] + cats)
    cards = []
    for n, (i, nm, c, cd) in enumerate(tools):
        img = shot(lang, i, "")
        new = '<span class="tnew">%s</span>' % esc(t(lang, "pill_new")) if meta[i].get("status") == "new" else ""
        cards.append('<li data-c="%s" data-cat="%s" class="%s">%s%s<span class="tgi">%s</span><a href="%s">%s</a><p>%s</p></li>'
                     % (c, c, "ws" if img else "", img, new, ico(c), url(i), esc(nm), esc(cd)))
    title = esc(t(lang, "tk_title")).replace(esc(t(lang, "tk_hl")), "<em>%s</em>" % esc(t(lang, "tk_hl")), 1)
    grid = ('<section class="block rv tk"><p class="eyebrow">%s</p><div class="shead"><h2 class="h4t">%s</h2><a href="%s">%s →</a></div>'
            '<div class="tktabs" role="group" aria-label="%s">%s</div>'
            '<div class="tkq">%s<label class="vh" for="tkq">%s</label><input id="tkq" type="search" placeholder="%s" autocomplete="off"></div>'
            '<ul class="tkgrid">%s</ul><p class="tkno" role="status" hidden>%s</p></section>'
            % (esc(t(lang, "tools_title")), title, g["tools_url"](lang), esc(s["nav_tools"]), esc(t(lang, "tools_title")), tabs,
               ic("search"), esc(t(lang, "tk_filter")), esc(t(lang, "tk_filter")), "".join(cards), esc(t(lang, "tk_none"))))
    return frame + chips + mq, grid, SHOW_JS


SHOW_JS = ("(function(){var m=document.querySelector('.mqb');if(m)m.addEventListener('click',function(){var p=m.getAttribute('aria-pressed')!=='true';m.setAttribute('aria-pressed',p);m.parentNode.classList.toggle('stop',p)});"
           "var q=document.getElementById('tkq');if(!q)return;var b=[].slice.call(document.querySelectorAll('.tktabs button')),l=[].slice.call(document.querySelectorAll('.tkgrid li')),n=document.querySelector('.tkno'),c='';"
           "function f(){var v=q.value.trim().toLowerCase(),k=0;l.forEach(function(x){var on=(!c||x.getAttribute('data-c')===c)&&(!v||x.textContent.toLowerCase().indexOf(v)>-1);x.hidden=!on;if(on)k++});n.hidden=k>0}"
           "q.addEventListener('input',f);b.forEach(function(x){x.addEventListener('click',function(){c=x.getAttribute('data-c');b.forEach(function(y){y.setAttribute('aria-pressed',y===x)});f()})})})();"
           "(function(){var e=[].slice.call(document.querySelectorAll('.only b'));if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion:reduce)').matches)return;"
           "var o=new IntersectionObserver(function(es){es.forEach(function(x){if(!x.isIntersecting)return;var el=x.target;o.unobserve(el);var s=el.textContent,m=s.match(/\\d+/);if(!m||m[0]==='60')return;var to=+m[0],t0=null;"
           "requestAnimationFrame(function step(ts){t0=t0||ts;var p=Math.min(1,(ts-t0)/900);el.textContent=s.replace(m[0],Math.round(to*p));if(p<1)requestAnimationFrame(step)})})},{threshold:.6});e.forEach(function(x){o.observe(x)})})();")


def faq(lang, g):
    esc = g["esc"]
    return ('<section class="block rv faq4"><h2 class="h4t">%s</h2>%s</section>'
            % (esc(t(lang, "faq_title")), "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(t(lang, "q%d" % n)), esc(t(lang, "a%d" % n))) for n in (1, 2, 3, 4))))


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
    newest_a = max(arts.values(), key=lambda a: (a.get("date", ""), a.get("updated", ""))) if arts else None
    pill = ('<a class="npill" href="%s"><b>%s</b><span>%s</span><i aria-hidden="true">→</i></a>'
            % (newest_a["url"], esc(t(lang, "pill_new")), esc(newest_a["title"]))) if newest_a else ""
    h1, hl = t(lang, "h1"), t(lang, "h1_hl")
    h1_html = esc(h1).replace(esc(hl), "<mark>%s</mark>" % esc(hl), 1)
    start = next((arts[i]["url"] for i in PATHS[0][1] if i in arts), P + "/guides/")
    ticks = "".join("<li>%s%s</li>" % (ic("check", 16), esc(x.strip())) for x in t(lang, "kicker").split("·"))
    hero = ('<section class="h4">%s<h1>%s</h1><p class="sub4">%s</p>'
            '<div class="hcta"><a class="btn primary" href="%s">%s</a><a class="btn" href="%s">%s</a></div><ul class="ticks">%s</ul>'
            '<form class="hsearch" role="search" action="%s/search/" method="get">%s<label class="vh" for="q">%s</label>'
            '<input id="q" name="q" type="search" placeholder="%s" autocomplete="off" enterkeyhint="search"><kbd aria-hidden="true">/</kbd>'
            '<button class="btn" type="submit">%s</button></form>'
            '<p class="glab">%s</p><nav class="goals" aria-label="%s">%s</nav></section>'
            % (pill, h1_html, esc(t(lang, "sub")), start, esc(t(lang, "cta_start")), turl, esc(t(lang, "g_tools")), ticks,
               P, ic("search"), esc(t(lang, "search_ph")), esc(t(lang, "search_ph")), esc(t(lang, "search_btn")),
               esc(t(lang, "goal_label")), esc(t(lang, "goal_label")), chips))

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
    new = ('<section class="block rv alt4"><div class="shead"><h2 class="h4t">%s</h2><a href="%s/guides/">%s →</a></div><ul class="nlist">%s</ul></section>'
           % (esc(t(lang, "new_title")), P, esc(s["all_guides"]),
              "".join('<li data-cat="%s" style="--c:%s"><i></i><a href="%s">%s</a><span class="nm">%s<time datetime="%s">%s</time></span></li>'
                      % (a["_m"]["category"], g["CAT_COLOR"].get(a["_m"]["category"], "#22d3ee"), a["url"], esc(a["title"]),
                         ('<span class="la">%s%s</span>' % (ic("listen", 14), esc(t(lang, "listen")))) if has_audio(lang, a) else "",
                         a.get("updated", a["date"]), g["long_date"](a.get("updated", a["date"]), lang)) for a in rows)))

    # 5. see it first: real guides (video ones first, only when public) and real tools, one action per card
    picks = sorted(g["sorted_articles"](lang), key=lambda a: not a.get("video"))[:4]
    cards = []
    for a in picks:
        cards.append('<div class="sc4">%s<span class="btn sm" aria-hidden="true">%s</span></div>'
                     % (g["card_article"](a, lang), esc(t(lang, "see_guide"))))
    mixed = cards
    see = ('<section class="block rv alt4"><div class="shead"><h2 class="h4t">%s</h2><a href="%s">%s →</a></div><p class="sub">%s</p><div class="see4" tabindex="0" role="group" aria-label="%s">%s</div></section>'
           % (esc(t(lang, "see_title")), P + "/guides/", esc(s["all_guides"]), esc(t(lang, "see_sub")), esc(t(lang, "see_title")), "".join(mixed))) if mixed else ""
    how = ('<section class="block rv"><h2 class="h4t">%s</h2><ol class="how4">%s</ol></section>'
           % (esc(t(lang, "how_title")), "".join('<li><span aria-hidden="true">%d</span><b>%s</b><p>%s</p></li>' % (n, esc(t(lang, "how%d" % n)), esc(t(lang, "how%dd" % n))) for n in (1, 2, 3))))
    hot, hot_js = hot_section(lang, g, arts, turl)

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
          "ib.addEventListener('click',function(){var h=document.querySelector('header .install');if(h)h.click();ib.hidden=true})}})();") + hot_js
    show, grid, show_js = showcase(lang, g, tools)
    return hero + show + only + grid + see + how + path + hot + new + hubs + trust + faq(lang, g) + app, js + show_js
