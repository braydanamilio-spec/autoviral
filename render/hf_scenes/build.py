#!/usr/bin/env python3
"""HyperFrames scenes for render_long (opt-in A/B via HF_FRAMES / workflow input hf=true; production PIL path untouched).
Usage: python3 hf_scenes/build.py long/<slug>.<lang>.json OUTDIR   -> OUTDIR/index.html + manifest.json
ALL scene types (title, stat, flow, points, compare, meter, quote, chapter) + the HUD are drawn here in ONE composition
(one Chrome start-up, one render); extract.py cuts it per scene. PIL still draws subtitles + progress bar on top.
Canvas 1920x1080 @24 fps; content lives in y 130..880 (PIL subtitle zone 900..1040 and HUD <110 stay clear).
Text is NFC-normalised and set in bundled Be Vietnam Pro (Vietnamese/German/French/Portuguese diacritics shape correctly in Chrome)."""
import html, json, os, re, shutil, sys, unicodedata
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import render_long as RL
import langs
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import expert as X

ANIM, SLOT, FPS = RL.ANIM, 2.0, RL.FPS
COL = ["#22d3ee", "#facc15", "#4ade80", "#fb923c"]
NAMED = {"cyan": "#22d3ee", "yellow": "#facc15", "green": "#4ade80", "red": "#f85050", "orange": "#fb923c"}
e = lambda s: html.escape(unicodedata.normalize("NFC", str(s)))

def fs(text, steps):
    n = len(text)
    for lim, px in steps:
        if n <= lim: return px
    return steps[-1][1]

def hud(S, sc):
    ch = f'<div class="hch">{e(sc["cn"] + 1)}/{e(sc["nch"])}&nbsp; {e(S["chapters"][sc["ch"]]["title"])}</div>' if sc.get("cn") is not None else ""
    return f'<div class="hud"><div class="hs">{e(S["series"])} · {e(S["ep"])}</div>{ch}</div><div class="hl"></div>'

def title_of(sc): return f'<div class="t a-t" style="font-size:{X.tfit(sc["title"])}px">{e(sc["title"])}</div>' if sc.get("title") else ""

def fit1(text, base, maxw, weight="Black"):
    """Font px so `text` stays on ONE line within maxw (measured with the bundled face Chrome uses, so Linux == Mac)."""
    return X.tfit(text, base, maxw, weight)

def stat_lines(val, maxw):
    """Big value -> [(text, px)]: never a browser wrap. Equations break before their last operator, 'number unit' puts the unit under the number."""
    val = str(val).strip()
    if len(val) <= 22 and fit1(val, 230, maxw) >= 150 and not re.match(r"^[\d.,]+\s+[^\W\d_]", val): return [(val, fit1(val, 230, maxw))]
    m = re.match(r"^(.*\S)\s+([=≈→]\s*.+)$", val)
    if m: return [(x, fit1(x, 170, maxw)) for x in m.groups()]
    m = re.match(r"^([\d.,]+[KM%]?)\s+([^\W\d_].*)$", val)
    if m: return [(m.group(1), fit1(m.group(1), 250, maxw)), (m.group(2), fit1(m.group(2), 96, maxw))]
    return [(val, fit1(val, 200, maxw))]

def at(t): return f' data-at="{t:.2f}"'

def opening(sc):
    """Title scene = two acts. Act 1: the concrete question moving (counter + page grid when the script gives `hook` numbers, else the
    thumbnail's question typed in big). Act 2: the title. Never a static title card for the first seconds."""
    D = sc.get("_dur", 6.0); sw = max(2.8, min(5.5, D * .5)); h = sc.get("hook"); th = sc.get("_thumb") or {}; a = ""
    if h:
        a += (f'<div class="hk-n"><b class="count" data-from="0" data-to="{h["from"]}" data-t="0" data-d="1.1" data-from2="{h["to"]}" data-t2="{sw * .55:.2f}">0</b></div>'
              f'<div class="hk-l"><span class="hk-a" data-out="{sw * .55:.2f}">{e(h["from_label"])}</span><span class="hk-b"{at(sw * .55)}>{e(h["to_label"])}</span></div><div class="hk-g">')
        pick = {7, 22, 41, 58, 63}
        a += "".join(f'<i class="pg{" pick" if k in pick else ""}" data-k="{k}"></i>' for k in range(72)) + f'</div><div class="scan" data-t="{sw * .4:.2f}"></div>'
    else:
        l1, l2 = th.get("line1") or sc["lines"][0], th.get("line2") or ""
        if sc.get("tag"): a += f'<div class="tag" style="top:140px">{e(sc["tag"])}</div>'
        a += f'<div class="op-1" style="font-size:{fit1(l1, 170, 1100)}px"{at(0)}>{e(l1)}</div>'
        if l2: a += f'<div class="op-2" style="font-size:{fit1(l2, 170, 1100)}px"{at(.55)}>{e(l2)}</div>'
        a += '<div class="op-bar">' + "".join(f'<i{at(.9 + k * .09)} style="background:{COL[k % 4]}88"></i>' for k in range(16)) + "</div>"
    b = '<div class="act2">'
    for k, ln in enumerate(sc["lines"]): b += f'<div class="big w2 {"w" if k == 0 else "y"}"{at(sw + .1 + k * .35)} style="top:{310 + k * 160}px;font-size:{fit1(ln, 124, 1100)}px">{e(ln)}</div>'
    if sc.get("tag"): b += f'<div class="tag"{at(sw + .9)} style="top:{310 + len(sc["lines"]) * 160 + 35}px">{e(sc["tag"])}</div>'
    for top in (190, 780): b += f'<div class="rib" style="top:{top}px">' + "".join(f'<i{at(sw + .2 + n * .05)} style="border-color:{COL[n % 4]};background:{COL[n % 4]}44"></i>' for n in range(20)) + "</div>"
    return f'<div class="act1" data-out="{sw:.2f}">{a}</div>{b}</div>'

def node_icon(k, col): return X.icon(("file-text", "layers", "database", "sparkles", "zap")[k % 5], 72, col)

def flow(sc):
    """Process diagram that builds step by step. Variants: 0 pipeline with a travelling packet, 1 staircase, 2 vertical timeline."""
    n = len(sc["nodes"]); step = min(.55, 2.0 / n); var = sc.get("_var", 0) % 3; b = title_of(sc); cap = sc.get("caption")
    if var == 0:
        gap = 90; bw = (1920 - 240 - gap * (n - 1)) / n; ny = 300 if cap else 360   # no caption: the row moves down to the zone centre (else top-heavy)
        for k, t in enumerate(sc["nodes"]):
            col = COL[k % 4]; x = 120 + k * (bw + gap)
            b += (f'<div class="node lit"{at(.1 + k * step)} data-seq="{k}" style="left:{x:.0f}px;top:{ny}px;width:{bw:.0f}px;border-color:{col};background:linear-gradient(160deg,{col}33,#0c1426 70%)">'
                  f'<em style="background:{col}">{k + 1}</em>{node_icon(k, col)}<span style="font-size:{fs(t, [(14, 52), (30, 44), (999, 38)])}px">{e(t)}</span></div>')
            if k < n - 1: b += f'<div class="arr"{at(.35 + k * step)} style="left:{x + bw + 18:.0f}px;top:{ny + 157}px;width:{gap - 40}px"></div>'
        b += f'<div class="track"{at(.2)} style="top:{ny + 368}px"></div><div class="packet" style="top:{ny + 353}px" data-x0="{120 + bw / 2:.0f}" data-x1="{1800 - bw / 2:.0f}"></div>'
        if cap: b += f'<div class="cap" style="top:730px"{at(.2 + n * step)}>{e(cap)}</div>'
    elif var == 1:
        gap = 24; bw = (1920 - 240 - gap * (n - 1)) / n; base = 750 if cap else 850; h0 = 340; dh = min(110, (base - 270 - h0) / max(1, n - 1))
        for k, t in enumerate(sc["nodes"]):
            col = COL[k % 4]; hh = h0 + k * dh
            b += (f'<div class="stair lit"{at(.1 + k * step)} data-seq="{k}" style="left:{120 + k * (bw + gap):.0f}px;top:{base - hh:.0f}px;width:{bw:.0f}px;height:{hh:.0f}px;border-color:{col};background:linear-gradient(180deg,{col}40,#0c1426 85%)">'
                  f'<b style="color:{col}">{k + 1}</b>{node_icon(k, col)}<span style="font-size:{fs(t, [(14, 56), (30, 50), (999, 44)] if n < 5 else [(14, 44), (30, 40), (999, 36)])}px">{e(t)}</span></div>')
        if cap: b += f'<div class="cap" style="top:780px"{at(.2 + n * step)}>{e(cap)}</div>'
    else:
        top = 260; avail = (760 if cap else 870) - top; rh = avail / n
        b += f'<div class="vline" data-d="{n * step:.2f}" style="top:{top + rh / 2:.0f}px;height:{avail - rh:.0f}px"></div>'
        for k, t in enumerate(sc["nodes"]):
            col = COL[k % 4]; y = top + k * rh; x = 330 + (k % 2) * 70
            b += (f'<div class="dotn"{at(.1 + k * step)} style="top:{y + rh / 2 - 36:.0f}px;background:{col}">{k + 1}</div>'
                  f'<div class="vstep lit"{at(.15 + k * step)} data-seq="{k}" style="left:{x}px;top:{y + 8:.0f}px;height:{rh - 16:.0f}px;border-color:{col};background:linear-gradient(90deg,{col}33,#0c1426 70%)"><span style="font-size:{fit1(t, 50, 1080, "Bold")}px">{e(t)}</span></div>')
        if cap: b += f'<div class="cap" style="top:790px"{at(.2 + n * step)}>{e(cap)}</div>'
    return b

def viz(v):
    """Optional diagram beside a stat: {"kind":"bars","items":[{label,value,text}]} or {"kind":"cells","count":N,"label":..}."""
    if v["kind"] == "bars":
        mx = max(i["value"] for i in v["items"]); h = ""
        for k, it in enumerate(v["items"]):
            col = COL[(0, 2, 1)[k % 3]]
            h += (f'<div class="vb"{at(.4 + k * .7)}><span>{e(it["label"])}</span><div class="vb-r"><i class="grow" data-t="{.55 + k * .7:.2f}" style="width:{max(6, 540 * it["value"] / mx):.0f}px;background:{X.dark(col, .65)};box-shadow:inset 0 0 0 3px {col}"></i>'
                  f'<b style="color:{col}">{e(it["text"])}</b></div></div>')
        return h
    n = v["count"]; cols = 10 if n <= 60 else 16; rows = -(-n // cols) if n <= 60 else 8; shown = min(n, cols * rows)
    sz = min(52, (640 - 8 * cols) // cols)
    h = f'<div class="cells" style="grid-template-columns:repeat({cols},{sz}px)">' + "".join(
        f'<i{at(.35 + k * 1.8 / shown)} style="height:{sz}px;background:{X.dark(COL[(k * 7 // 3) % 4], .75)}"></i>' for k in range(shown)) + "</div>"
    return h + (f'<div class="cells-l"{at(1.2)}>{e(v["label"])}</div>' if v.get("label") else "")

def stat(sc):
    """Big number that never wraps. With `viz`: number left + diagram right; else alternates a card and an open 'banner' layout."""
    b = title_of(sc); v = sc.get("viz"); var = sc.get("_var", 0) % 2; src = sc["src"].replace("https://", "").split("/")[0] if sc.get("src") else ""
    top = 250 if sc.get("title") else 170
    if v:
        lines = stat_lines(sc["value"], 780)
        b += f'<div class="scard split a-card" style="top:{top}px;height:{650 - top}px">' + "".join(f'<div class="sv"{at(.15 + k * .5)} style="font-size:{px}px">{e(t)}</div>' for k, (t, px) in enumerate(lines)) + "</div>"
        b += f'<div class="vpan a-card" style="top:{top}px;height:{650 - top}px">{viz(v)}</div>'
    else:
        lines = stat_lines(sc["value"], 900)
        cls = "scard" if var == 0 else "scard alt"
        ch = 650 - top if len(lines) > 1 else int(lines[0][1] * 1.15) + 100   # one line: the card hugs it (never a near-empty card)
        top += (650 - top - ch) // 2
        b += f'<div class="{cls} a-card" style="top:{top}px;height:{ch}px">' + "".join(f'<div class="sv"{at(.15 + k * .5)} style="font-size:{px}px">{e(t)}</div>' for k, (t, px) in enumerate(lines))
        if var: b += f'<i class="sweep" data-t="{.4:.2f}"></i>'
        b += "</div>"
    b += f'<div class="slab"{at(1.2)}>{e(sc["label"])}</div>'
    if src: b += f'<div class="ssrc a-tag">{e(src)}</div>'
    return b

def quote(sc):
    """Key idea. Variants: 0 card, 1 left bar + icon; words build one by one; optional `chips` (supporting actions) fill the lower half."""
    txt = sc["text"]; var = sc.get("_var", 0) % 2; chips = sc.get("chips") or []; words = langs.split(txt); per = min(.1, .8 / max(1, len(words)))
    size = fs(txt, [(34, 120), (60, 104), (100, 88), (150, 74), (999, 62)])
    if chips: size = min(size, 84)
    spans = langs.join([f'<span class="qw"{at(.2 + k * per)}>{e(w)}</span>' for k, w in enumerate(words)])
    # the card hugs its text (a fixed 600 px card around a one-line quote was 'mostly empty' in QC, e.g. rag.vi run 48234814298 t=11.8)
    text_h = X.nlines(txt, size, 1360 if var == 0 else 1170) * size * 1.28
    height = 360 if chips else int(min(600, max(330, (150 + 70 if var == 0 else 100 + 60) + text_h)))
    qtop = 180 if chips else int(505 - height / 2)
    tag = f'<div class="qtag a-tag">{e(sc.get("tag", "KEY IDEA"))}</div>'
    if var == 0:
        b = f'<div class="qcard a-card" style="top:{qtop}px;height:{height}px">{tag}<div class="qm">“</div><div class="qt" style="font-size:{size}px"><p>{spans}</p></div></div>'
    else:
        b = (f'<div class="qside a-card" style="top:{qtop}px;height:{height}px"><div class="qtag">{e(sc.get("tag", "KEY IDEA"))}</div><div class="qt" style="font-size:{size}px"><p>{spans}</p></div></div>'
             f'<div class="qico a-big" style="top:{qtop + height // 2 - 130}px">{X.icon("brain-circuit" if sc.get("_var", 0) % 4 == 1 else "sparkles", 170, "#facc15")}</div>')
    if chips:
        w = (1580 - 30 * (len(chips) - 1)) / len(chips)
        b += "".join(f'<div class="qchip lit"{at(.5 + k * .2)} data-seq="{k}" style="left:{170 + k * (w + 30):.0f}px;width:{w:.0f}px;border-color:{COL[(k + 2) % 4]}"><b style="color:{COL[(k + 2) % 4]}">{k + 1}</b><span>{e(c)}</span></div>' for k, c in enumerate(chips))
    return b

def compare(sc):
    """Two sides, items arriving one at a time (left, then right). Variants: 0 columns, 1 two horizontal lanes (<= 3 items a side)."""
    b = title_of(sc); var = sc.get("_var", 0) % 2 if max(len(sc[s_]["items"]) for s_ in ("left", "right")) <= 3 else 0
    t = .15
    if var == 0:   # columns hug their items (two short bullets in a fixed 600 px column read as an empty card in QC), centred on the VS badge (y 550)
        need = max(36 + 64 + 24 + sum(X.nlines(i, 54, 640) * 54 * 1.28 + 30 for i in sc[s_]["items"]) + 30 for s_ in ("left", "right"))
        ch = int(min(600, max(380, need + 40))); ctop = int(550 - ch / 2)
    for k, side in enumerate(("left", "right")):
        sd = sc[side]; bad = k == 0 and sc.get("bad_left"); col = "#f85050" if bad else (COL[0] if k == 0 else COL[2]); mark = "✕" if bad else "✓"
        times = [t + .1 + j * .12 for j in range(len(sd["items"]))]
        if var == 0:
            its = "".join(f'<li{at(tm)}><u style="color:{col}">{mark}</u><span>{e(i)}</span></li>' for i, tm in zip(sd["items"], times))
            b += f'<div class="cmp"{at(t)} style="left:{120 + k * 860}px;top:{ctop}px;height:{ch}px;border-color:{col};background:linear-gradient(180deg,{col}22,#0c1426 45%)"><h3 style="color:{col}">{e(sd["title"])}</h3><ul>{its}</ul></div>'
        else:
            y = 215 + k * 335; n = len(sd["items"]); w = (1680 - 28 * (n - 1)) / n
            b += f'<div class="lane-h"{at(t)} style="top:{y}px;color:{col}">{mark}&nbsp; {e(sd["title"])}</div>'
            b += "".join(f'<div class="tile lit"{at(tm)} data-seq="{k * 3 + j}" style="left:{120 + j * (w + 28):.0f}px;top:{y + 68}px;width:{w:.0f}px;border-color:{col};background:linear-gradient(160deg,{col}2e,#0c1426 70%)"><b style="color:{col}">{mark}</b><span style="font-size:{fs(i, [(30, 56), (44, 48), (999, 40)])}px">{e(i)}</span></div>' for j, (i, tm) in enumerate(zip(sd["items"], times)))
        t = times[-1]
    if var == 0: b += '<div class="vs a-card">VS</div>'
    return b

def body(sc):
    v = sc["v"]; b = ""
    if v == "title":
        b += opening(sc)
    elif v == "chapter":
        col = COL[sc["idx"] % 4]
        tl_ = sc.get("_titles") or []   # roadmap diagram: every chapter as a node, done / now / next
        b += '<div class="rmap">' + "".join(f'<div class="rnode a-row{" now" if k == sc["idx"] else (" done" if k < sc["idx"] else "")}" style="--c:{COL[k % 4]}"><b>{k + 1}</b><span>{e(t_)}</span></div>' for k, t_ in enumerate(tl_)) + '</div>'
        b += f'<div class="chk a-tag" style="color:{col}">{e(sc.get("kicker", "CHAPTER"))} {sc["idx"] + 1} / {sc["n"]}</div>'
        b += f'<div class="cht a-big" style="font-size:{fs(sc["title"], [(22, 120), (38, 100), (60, 84), (999, 70)])}px">{e(sc["title"])}</div><div class="dots">'
        b += "".join(f'<i class="a-rib" style="background:{COL[i % 4]};opacity:{1 if i <= sc["idx"] else .18}"></i>' for i in range(sc["n"])) + "</div>"
    elif v == "quote": b += quote(sc)
    elif v == "stat": b += stat(sc)
    elif v == "flow": b += flow(sc)
    elif v == "points":
        b += title_of(sc); n = len(sc["items"]); top = 150 + (100 if sc.get("title") else 0); avail = 870 - top
        pv = sc.get("_pv", 0) if 2 <= n <= 4 else 0   # layout variant (rows / grid / columns) so consecutive list scenes never look the same
        if pv == 1:      # 2 x 2 grid (3 items: 2 + 1 centred)
            cw, chh, gx, gy = 790, (avail - 70) / 2, 40, 40
            for k, it in enumerate(sc["items"]):
                col = COL[k % 4]; r_, c_ = divmod(k, 2); x = 150 + c_ * (cw + gx) if not (n == 3 and k == 2) else (1920 - cw) / 2
                b += (f'<div class="gcell"{at(.1 + k * .5)} style="left:{x:.0f}px;top:{top + r_ * (chh + gy):.0f}px;width:{cw}px;height:{chh:.0f}px;border-color:{col};background:linear-gradient(160deg,{col}2e,#0c1426 65%)">'
                      f'<b style="background:{col}">{k + 1}</b><span style="font-size:{fs(it, [(26, 54), (44, 48), (999, 42)])}px">{e(it)}</span></div>')
        elif pv == 2:    # side-by-side columns, big numeral on top
            gx = 36; cw = (1620 - gx * (n - 1)) / n
            for k, it in enumerate(sc["items"]):
                col = COL[k % 4]
                b += (f'<div class="pcol"{at(.1 + k * .5)} style="left:{150 + k * (cw + gx):.0f}px;top:{top + 10}px;width:{cw:.0f}px;height:{avail - 30}px;border-color:{col};background:linear-gradient(180deg,{col}30,#0c1426 60%)">'
                      f'<b style="color:{col}">{k + 1}</b><span style="font-size:{fs(it, [(24, 52), (40, 46), (999, 44)])}px">{e(it)}</span></div>')
        else:
            gap = 26; rh = min(170, (avail - gap * (n - 1)) / n); size = 50 if rh > 120 else 44
            for k, it in enumerate(sc["items"]):
                col = COL[k % 4]
                sw = round(sc.get("_dur", 0) * .5, 2) if n >= 5 and sc.get("_dur", 0) >= 10 else 0   # long list: second layout half way, never the same picture twice
                out_ = f' data-out="{sw}"' if sw else ""
                b += f'<div class="row"{at(.1 + k * min(.5, 2.0 / n))}{out_} style="top:{top + k * (rh + gap):.0f}px;height:{rh:.0f}px;border-color:{col};background:linear-gradient(90deg,{col}2a,#0c1426 60%)"><b style="background:{col}">{k + 1}</b><span style="font-size:{size}px">{e(it)}</span></div>'
                if sw:   # same items as a 3 + 2 grid
                    cw, chh = 530, (avail - 70) / 2; r_, c_ = divmod(k, 3); m_ = 3 if r_ == 0 else n - 3
                    x = (1920 - m_ * cw - (m_ - 1) * 30) / 2 + c_ * (cw + 30)
                    b += (f'<div class="gcell"{at(sw + .1 + c_ * .05)} style="left:{x:.0f}px;top:{top + r_ * (chh + 40):.0f}px;width:{cw}px;height:{chh:.0f}px;border-color:{col};background:linear-gradient(160deg,{col}2e,#0c1426 65%);padding:96px 28px 20px">'
                          f'<b style="background:{col}">{k + 1}</b><span style="font-size:46px">{e(it)}</span></div>')
    elif v == "compare": b += compare(sc)
    elif v == "meter":
        col = NAMED.get(sc.get("color", "cyan"), "#22d3ee"); n = 40
        sc_ = lambda i: "#4ade80" if i < 24 else ("#facc15" if i < 34 else "#f85050")
        segs = "".join(f'<i class="a-seg" data-on="{1 if (i + 1) * 100 / n <= sc["pct"] + 1.3 else 0}" data-c="{sc_(i)}" style="border-color:{X.dark(sc_(i), .8)}"></i>' for i in range(n))
        lab = sc["label"]; lab = lab[0] + lab[1:].lower() if lab.isupper() else lab
        b += f'<div class="mlab a-t" style="color:{col}">{e(lab)}</div><div class="mpan a-card" style="border-color:{col}"><div class="segs">{segs}</div>'
        b += f'<div class="mpct" style="color:{col}" data-pct="{sc["pct"]}">0%</div></div>'
        if sc.get("caption"): b += f'<div class="cap a-tag" style="top:740px">{e(sc["caption"])}</div>'
    return b

CSS = """
html,body{margin:0;background:#0a0e1a}
#stage{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:BVP,sans-serif;color:#e6edf7;
 background:radial-gradient(ellipse 60% 50% at 50% 35%,#0e283e 0%,transparent 70%),radial-gradient(ellipse 40% 45% at 85% 85%,#221438 0%,transparent 70%),#0a0e1a}
#stage:before{content:"";position:absolute;inset:0;background-image:linear-gradient(#121a2e 2px,transparent 2px),linear-gradient(90deg,#121a2e 2px,transparent 2px);background-size:60px 60px}
.slot{position:absolute;inset:0}
.hud{position:absolute;left:90px;right:90px;top:26px;display:flex;justify-content:space-between;align-items:baseline;font:800 34px BVP,sans-serif;letter-spacing:1px}
.hs{color:#facc15;opacity:.85}.hch{color:#22d3ee;max-width:1100px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-family:BVP,sans-serif;font-weight:700;font-size:34px}
.hl{position:absolute;left:90px;right:90px;top:90px;height:2px;background:#1a2640}
.big{position:absolute;left:0;right:0;text-align:center;font-weight:900;line-height:1.05;padding:0 130px}.w{color:#e6edf7}.y{color:#facc15}
.tag{position:absolute;left:0;right:0;text-align:center;font:800 46px BVP,sans-serif;color:#22d3ee;letter-spacing:2px}
.rib{position:absolute;left:0;right:0;display:flex;justify-content:center;gap:16px}.rib i{width:70px;height:30px;border:2px solid;border-radius:8px;display:block}
.t{position:absolute;left:0;right:0;top:150px;text-align:center;font-weight:800;font-size:62px;line-height:1.15;color:#facc15}
.chn{position:absolute;left:0;right:0;top:130px;text-align:center;font-weight:900;font-size:300px;line-height:1;opacity:.16}
.chk{position:absolute;left:0;right:0;top:420px;text-align:center;font:800 46px BVP,sans-serif;letter-spacing:4px}
.cht{text-wrap:balance;position:absolute;left:0;right:0;top:480px;text-align:center;font-weight:900;line-height:1.1;padding:0 160px;color:#e6edf7;text-shadow:0 0 40px #22d3ee44}
.dots{position:absolute;left:0;right:0;top:726px;display:flex;justify-content:center;gap:18px}
.rmap{position:absolute;left:100px;right:100px;top:128px;display:flex;gap:18px;align-items:stretch}
.rnode{flex:1;display:flex;flex-direction:column;align-items:center;gap:12px;padding:18px 12px 20px;border-radius:20px;border:3px solid #1f2d4d;background:#0b1122}.rnode>*{opacity:.8}
.rnode b{width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:900 36px BVP,sans-serif;color:#0b1122;background:#5a6987}
.rnode span{font:700 34px/1.15 BVP,sans-serif;color:#aab6d0;text-align:center;text-wrap:balance}
.rnode.done>*{opacity:.85}.rnode.done b{background:var(--c)}
.rnode.now>*{opacity:1}.rnode.now{border-color:var(--c);box-shadow:0 0 40px color-mix(in srgb,var(--c) 35%,transparent)}.rnode.now b{background:var(--c)}.rnode.now span{color:#e6edf7}.dots i{width:60px;height:40px;border-radius:14px;display:block}
.qcard{position:absolute;left:170px;right:170px;top:230px;height:580px;border:4px solid #facc15;border-radius:34px;background:linear-gradient(160deg,#facc1522,#0c1426 55%);box-shadow:0 0 60px #facc1522}
.qtag{position:absolute;left:60px;top:40px;font:800 36px BVP,sans-serif;color:#4ade80;letter-spacing:2px}
.qm{position:absolute;left:56px;top:70px;font:900 260px/1 BVP,serif;color:#facc15;opacity:.25}
.qt{position:absolute;left:110px;right:110px;top:150px;bottom:40px;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:700;line-height:1.28}
.scard{position:absolute;left:260px;right:260px;top:230px;height:400px;border:4px solid #22d3ee;border-radius:34px;background:linear-gradient(160deg,#22d3ee22,#0c1426 60%);box-shadow:0 0 60px #22d3ee22}
.live{position:absolute;left:40px;top:30px;font:700 36px PlexMono,monospace;color:#4ade80}
.sval{position:absolute;left:30px;right:30px;top:0;bottom:0;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:900;color:#22d3ee;line-height:1.05;white-space:normal}
.slab{text-wrap:balance;position:absolute;left:0;right:0;margin:0 auto;max-width:1100px;text-align:center;top:670px;font:700 46px BVP,sans-serif;color:#facc15;line-height:1.25}
.ssrc{position:absolute;left:0;right:0;top:815px;text-align:center;font:600 42px BVP,sans-serif;color:#c3cee3}
.node{position:absolute;top:300px;height:320px;border:3px solid;border-radius:26px;box-sizing:border-box;display:flex;align-items:center;justify-content:center;text-align:center;padding:30px 24px 20px;font-weight:700;line-height:1.22}
.node em{position:absolute;left:22px;top:-24px;font:700 34px PlexMono,monospace;font-style:normal;color:#0a0e1a;border-radius:12px;padding:4px 16px}
.arr{position:absolute;top:457px;height:6px;background:#5a6987;border-radius:3px}
.arr:after{content:"";position:absolute;right:-24px;top:-13px;border-left:26px solid #5a6987;border-top:16px solid transparent;border-bottom:16px solid transparent}
.cap{position:absolute;left:0;right:0;margin:0 auto;max-width:1100px;top:680px;text-align:center;font-weight:700;font-size:46px;line-height:1.3;color:#facc15;font-family:BVP,sans-serif;letter-spacing:0}
.row{position:absolute;left:150px;right:150px;display:flex;align-items:center;gap:44px;border:3px solid;border-radius:22px;padding:0 50px;font-weight:700;line-height:1.2;box-sizing:border-box}
.row span{flex:1;text-align:center;padding-right:120px}
.gcell{position:absolute;border:3px solid;border-radius:12px;box-sizing:border-box;display:flex;align-items:center;justify-content:center;text-align:center;padding:30px 90px;font-weight:700;line-height:1.25}
.gcell b{position:absolute;left:22px;top:22px;width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:900 36px BVP,sans-serif;color:#0a0e1a}
.pcol{position:absolute;border:3px solid;border-radius:26px;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;text-align:center;padding:30px 28px;font-weight:700;line-height:1.25}
.pcol b{font:900 150px/1 BVP,sans-serif}
.flash{position:absolute;inset:0;border-radius:inherit;background:#fff;opacity:0;pointer-events:none;display:block}
.callout{position:absolute;font:900 150px/1 BVP,sans-serif;color:#facc15;text-shadow:0 0 50px #facc1566;white-space:nowrap;z-index:6}
.kitw{position:absolute;left:0;top:110px;width:1920px;height:780px}.kitw img{position:absolute;inset:0;width:1920px;height:780px;opacity:0;visibility:hidden}
.row b{flex:0 0 76px;height:76px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:900 40px BVP,sans-serif;color:#0a0e1a}
.cmp{position:absolute;top:240px;width:820px;height:600px;border:4px solid;border-radius:30px;box-sizing:border-box;padding:36px 50px 30px;display:flex;flex-direction:column}
.cmp h3{margin:0;font-size:58px;font-weight:900;text-align:center;line-height:1.1}
.cmp ul{list-style:none;margin:0;padding:0;flex:1;display:flex;flex-direction:column;justify-content:space-evenly}.cmp li{display:flex;gap:24px;align-items:center;font-size:54px;font-weight:600;line-height:1.28;margin:0}
.cmp u{text-decoration:none;font-weight:900;flex:0 0 56px}
.vs{position:absolute;left:900px;top:490px;width:120px;height:120px;border-radius:50%;background:#0a0e1a;border:4px solid #5a6987;display:flex;align-items:center;justify-content:center;font:900 44px BVP,sans-serif;color:#e6edf7;z-index:5}
.mlab{position:absolute;left:0;right:0;top:220px;text-align:center;font:800 76px BVP,sans-serif}
.mpan{position:absolute;left:160px;right:160px;top:390px;height:280px;border:4px solid;border-radius:32px;background:#0c1426}
.segs{position:absolute;left:40px;right:330px;top:91px;height:90px;display:flex;gap:8px}.segs i{flex:1;border-radius:6px;display:block;border:3px solid;box-sizing:border-box;background:transparent}
.mpct{position:absolute;right:30px;width:290px;top:0;bottom:0;display:flex;align-items:center;justify-content:center;font:900 120px BVP,sans-serif}
.act1,.act2{position:absolute;inset:0}
.hk-n{position:absolute;left:0;right:0;top:130px;text-align:center;font:900 250px/1.05 BVP,sans-serif;color:#facc15;font-variant-numeric:tabular-nums}
.hk-l{position:absolute;left:0;right:0;top:400px;height:90px;font:800 66px/1.2 BVP,sans-serif;color:#e6edf7;letter-spacing:3px}.hk-l span{position:absolute;left:0;right:0;text-align:center}.hk-b{color:#4ade80!important}
.hk-g{position:absolute;left:240px;width:1440px;top:520px;display:grid;grid-template-columns:repeat(18,62px);gap:19px 19px}
.pg{display:block;height:68px;border-radius:8px;border:3px solid #3a4a70;background:#141e36;box-sizing:border-box}
.scan{position:absolute;left:230px;top:505px;width:8px;height:360px;border-radius:4px;background:#22d3ee;box-shadow:0 0 40px #22d3ee;opacity:0}
.op-1,.op-2{position:absolute;left:0;right:0;text-align:center;font-weight:900;line-height:1.1;white-space:nowrap}.op-1{top:230px;color:#e6edf7}.op-2{top:480px;color:#facc15}
.op-bar{position:absolute;left:0;right:0;top:760px;display:flex;justify-content:center;gap:18px}.op-bar i{display:block;width:76px;height:60px;border-radius:12px}
.node svg{display:block}.node{flex-direction:column;gap:26px}
.track{position:absolute;left:120px;right:120px;top:668px;height:6px;border-radius:3px;background:#1f2d4d}
.packet{position:absolute;left:0;top:653px;width:36px;height:36px;margin-left:-18px;border-radius:50%;background:#facc15;box-shadow:0 0 36px #facc15;opacity:0}
.stair{position:absolute;border:3px solid;border-radius:22px;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;text-align:center;padding:16px;font-weight:700;line-height:1.22}.stair b{font:900 84px/1 BVP,sans-serif}
.vline{position:absolute;left:226px;width:8px;border-radius:4px;background:#5a6987;transform-origin:top}
.dotn{position:absolute;left:194px;width:72px;height:72px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:900 38px BVP,sans-serif;color:#0a0e1a}
.vstep{position:absolute;width:1200px;border:3px solid;border-radius:20px;box-sizing:border-box;display:flex;align-items:center;justify-content:center;padding:0 48px;font-weight:700;white-space:nowrap}
.scard{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}.scard.alt{border-color:#facc15;background:linear-gradient(200deg,#facc1518,#0c1426 60%)}
.scard.split{left:120px;right:auto;width:880px}.sv{font-weight:900;color:#22d3ee;line-height:1.1;white-space:nowrap}.sv+.sv{color:#e6edf7}
.sweep{position:absolute;left:30%;right:30%;bottom:20px;height:10px;border-radius:5px;background:#22d3ee;transform-origin:left}
.vpan{position:absolute;left:1040px;right:120px;border:3px solid #2a3654;border-radius:30px;background:#0c1426;box-sizing:border-box;padding:24px 40px;display:flex;flex-direction:column;justify-content:center;gap:30px}
.vb span{display:block;font:700 38px/1.25 BVP,sans-serif;color:#e6edf7;margin-bottom:10px}.vb-r{display:flex;align-items:center;gap:20px}.vb-r i{display:block;height:58px;border-radius:12px;transform-origin:left}.vb-r b{font:900 52px BVP,sans-serif;white-space:nowrap}
.cells{display:grid;gap:8px;justify-content:center}.cells i{display:block;border-radius:6px}.cells-l{text-align:center;font:700 36px/1.25 BVP,sans-serif;color:#e6edf7}
.qt p{margin:0;text-wrap:balance}.qw{display:inline-block}
.qside{position:absolute;left:150px;width:1300px;border-left:16px solid #facc15;background:linear-gradient(90deg,#facc151c,transparent 80%)}.qside .qt{left:70px;right:40px;text-align:center;top:100px;bottom:20px}
.qico{position:absolute;right:170px;width:260px;height:260px;border-radius:50%;border:5px solid #facc15;background:#0c1426;display:flex;align-items:center;justify-content:center}
.qchip{position:absolute;top:600px;height:250px;border:3px solid;border-radius:12px;background:#0c1426;box-sizing:border-box;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:14px 24px;text-align:center;font:700 40px/1.25 BVP,sans-serif}.qchip b{font:900 64px/1 BVP,sans-serif}
.lane-h{position:absolute;left:120px;font:900 50px/1.2 BVP,sans-serif}
.tile{position:absolute;height:252px;flex-direction:column;gap:14px;border:3px solid;border-radius:12px;box-sizing:border-box;display:flex;align-items:center;justify-content:center;text-align:center;padding:16px 24px;font:700 56px/1.2 BVP,sans-serif}.tile b{font:900 84px/1 BVP,sans-serif}
"""

JS = """
const D=%s; const tl=gsap.timeline({paused:true}); const A=Math.min(.25,%s/3);
D.forEach((d,i)=>{if(d.v==='expert')return;const t0=STARTS[i], s='#s'+i;  const $=q=>[...document.querySelectorAll(s+' '+q)];
  tl.fromTo(s+' .hud',{autoAlpha:0},{autoAlpha:1,duration:.3},t0);
  $('.a-t').forEach(el=>tl.fromTo(el,{autoAlpha:0,y:-30},{autoAlpha:d.v==='chapter'?.16:1,y:0,duration:A},t0));
  $('.a-card').forEach((el,k)=>tl.fromTo(el,{autoAlpha:0,y:40,scale:.96},{autoAlpha:1,y:0,scale:1,duration:A,ease:'power3.out'},t0+k*.06));
  $('.a-big').forEach((el,k)=>tl.fromTo(el,{autoAlpha:0,y:60,scale:.95},{autoAlpha:1,y:0,scale:1,duration:A,ease:'back.out(1.4)'},t0+.05+k*.06));
  $('.a-node').forEach((el,k)=>tl.fromTo(el,{autoAlpha:0,y:50,scale:.9},{autoAlpha:1,y:0,scale:1,duration:.22,ease:'back.out(1.4)'},t0+.03+k*.04));
  $('.a-arr').forEach((el,k)=>tl.fromTo(el,{autoAlpha:0,scaleX:0,transformOrigin:'left'},{autoAlpha:1,scaleX:1,duration:.18},t0+.08+k*.04));
  $('.a-row').forEach((el,k)=>tl.fromTo(el,{autoAlpha:0,x:-120},{autoAlpha:1,x:0,duration:.25,ease:'power3.out'},t0+.03+k*.05));
  $('.a-li').forEach((el,k)=>tl.fromTo(el,{autoAlpha:0,x:-40},{autoAlpha:1,x:0,duration:.25},t0+.1+k*.05));
  $('.a-rib').forEach((el,k)=>tl.fromTo(el,{autoAlpha:0,scaleY:.2},{autoAlpha:d.v==='chapter'?1:1,scaleY:1,duration:.35,ease:'power2.out'},t0+.4+k*.02));
  $('.a-tag').forEach(el=>tl.fromTo(el,{autoAlpha:0,y:20},{autoAlpha:1,y:0,duration:A},t0+.1));   // every element in by ~0.35 s (QC can sample a scene 0.1 s after it starts);
  // timed builds: [data-at] enters at that second of the scene, [data-out] leaves
  // list items due in the first seconds are already on the card, dimmed (text stays readable ink), and light up on their cue: a scene never opens as an empty card
  $('[data-at]').forEach(el=>{const g=+el.dataset.at<=3&&el.matches('.row,.gcell,.pcol,.node,.stair,.vstep,.dotn,.tile,.qchip,.cmp li');
    tl.fromTo(el,g?{autoAlpha:.7,y:14,scale:.97}:{autoAlpha:0,y:34,scale:.92},{autoAlpha:1,y:0,scale:1,duration:.3,ease:'back.out(1.5)'},t0+ +el.dataset.at)});
  $('[data-out]').forEach(el=>tl.to(el,{autoAlpha:0,duration:.25},t0+ +el.dataset.out));
  $('.count').forEach(el=>{const o={v:+el.dataset.from},up=()=>{el.textContent=Math.round(o.v).toLocaleString(document.documentElement.lang)};
    tl.to(o,{v:+el.dataset.to,duration:+el.dataset.d,ease:'power2.out',onUpdate:up},t0);tl.to(o,{v:+el.dataset.from2,duration:.7,ease:'power3.inOut',onUpdate:up},t0+ +el.dataset.t2)});
  $('.pg').forEach(el=>{const k=+el.dataset.k;tl.fromTo(el,{autoAlpha:0},{autoAlpha:1,duration:.12},t0+(k%%18)*.05+Math.floor(k/18)*.06)});
  $('.scan').forEach(el=>{const t=t0+ +el.dataset.t;tl.set(el,{opacity:1},t);tl.fromTo(el,{x:0},{x:1450,duration:1.0,ease:'none'},t);tl.set(el,{opacity:0},t+1.0);
    $('.pg').forEach(p=>{const x=(+p.dataset.k%%18)/18;tl.to(p,p.classList.contains('pick')?{backgroundColor:'#facc15',borderColor:'#facc15',scale:1.2,duration:.2}:{opacity:.35,duration:.2},t+x)})});
  $('.grow').forEach(el=>tl.fromTo(el,{scaleX:0},{scaleX:1,duration:.6,ease:'power3.out'},t0+ +el.dataset.t));
  $('.sweep').forEach(el=>tl.fromTo(el,{scaleX:0},{scaleX:1,duration:1.6,ease:'power2.inOut'},t0+ +el.dataset.t));
  $('.vline').forEach(el=>tl.fromTo(el,{scaleY:0},{scaleY:1,duration:+el.dataset.d,ease:'none'},t0+.2));
  $('.packet').forEach(el=>{tl.set(el,{opacity:1},t0+2.4);for(let tt=2.4;tt<DURS[i]-1.2;tt+=2.4)tl.fromTo(el,{x:+el.dataset.x0},{x:+el.dataset.x1,duration:2.2,ease:'power1.inOut',immediateRender:false},t0+tt)});
  // after the build, walk the diagram: the step being explained lifts, the others step back (moves pixels, keeps text readable)
  const L=$('.lit');if(L.length>1)for(let k=0,tt=3.2;tt<DURS[i]-.8;k++,tt+=2.4){const cur=k%%L.length;L.forEach((el,j)=>tl.to(el,{opacity:j===cur?1:.72,y:j===cur?-8:0,duration:.35},t0+tt))}
  const segs=$('.a-seg'); segs.forEach((el,k)=>{if(el.dataset.on==='1')tl.fromTo(el,{backgroundColor:'rgba(0,0,0,0)',borderColor:el.style.borderColor},{backgroundColor:el.dataset.c,borderColor:el.dataset.c,duration:.15},t0+.2+k*(1.0/segs.length))});
  $('.mpct').forEach(el=>{const o={v:0};tl.to(o,{v:+el.dataset.pct,duration:1.0,ease:'power2.out',onUpdate:()=>{el.textContent=Math.round(o.v)+'%%'}},t0+.2)});
});
"""

def unpremul(c, a):
    """colour channel drawn on black / alpha (Pillow >= 10.3 lambda_eval; ImageMath.eval was removed in Pillow 12)."""
    from PIL import ImageMath
    f = lambda A: A["convert"](A["min"](A["float"](A["c"]) * 255.0 / A["max"](A["float"](A["a"]), 1.0), 255.0), "L")
    if hasattr(ImageMath, "lambda_eval"): return ImageMath.lambda_eval(f, c=c, a=a)
    return ImageMath.eval("convert(min(float(c) * 255.0 / max(float(a), 1.0), 255.0), 'L')", c=c, a=a)

KIT = {"terminal": (.55, .12), "claudecode": (.55, .12), "shot": (.35, .5), "logos": (1.0, .3)}   # first progress step (never an empty panel on screen), crossfade s
def kit(sc, i, t0, dur, out):
    """Real-UI scene (templates/uikit.py) on the HTML timeline: the PIL panel is rendered at N progress steps (typing, tool calls,
    Ken-Burns + highlight), background keyed out so the HF grid shows through, then stepped/cross-faded by GSAP. Title + caption are HTML."""
    from PIL import Image, ImageChops
    p0, xf = KIT[sc["v"]]; span = max(1.4, dur - 1.2); os.makedirs(os.path.join(out, "assets", "kit"), exist_ok=True)
    TYPE = sc["v"] in ("terminal", "claudecode"); W_ = min(span, 2.4) if TYPE else span
    n = 4 if TYPE else max(2, min(10, round(span / 2.0)))   # one visible step ~every 2 s = a QC beat (a shot steps through its Ken-Burns zoom), never a still page
    if sc["v"] == "shot" and not sc.get("caption") and sc.get("label"): sc = dict(sc, caption=sc["label"])   # text under the page: QC ignores the white page itself
    def draw(col, p):
        c = RL.Cv(Image.new("RGB", (RL.W, RL.H), col)); RL.P[sc["v"]](c, dict(sc, _html_text=True), p)
        return c.im.crop((0, 110, RL.W, 890))
    imgs = ""; js = f"(()=>{{const s='#s{i}';tl.fromTo(s+' .kitw',{{autoAlpha:0}},{{autoAlpha:1,duration:.2}},{t0:.3f});"   # short fade: a half-transparent panel reads as empty/thin text
    for k in range(n + 1):
        p = p0 + (1 - p0) * k / n; b, w = draw((0, 0, 0), p), draw((255, 255, 255), p)      # two-background matte: exact alpha for shadows/AA edges
        d = ImageChops.subtract(w, b).split(); al = ImageChops.invert(ImageChops.lighter(ImageChops.lighter(d[0], d[1]), d[2]))
        ch = [unpremul(x, al) for x in b.split()]
        fn = f"assets/kit/s{i}_{k:02d}.png"; Image.merge("RGBA", ch + [al]).save(os.path.join(out, fn), optimize=True)
        imgs += f'<img src="{fn}" alt="">'; tk = t0 + (0 if k == 0 else W_ * k / n)
        js += f"tl.to(s+' .kitw img:nth-child({k + 1})',{{autoAlpha:1,duration:{xf if k else .01}}},{tk:.3f});"
        if k: js += f"tl.to(s+' .kitw img:nth-child({k})',{{autoAlpha:0,duration:{xf}}},{tk + xf:.3f});"
    cap = f'<div class="cap a-tag" style="{"top:818px;max-width:1700px" if sc["v"] == "shot" else "top:auto;bottom:208px"};font-size:40px;text-wrap:balance">{e(sc["caption"])}</div>' if sc.get("caption") else ""
    js += f"tl.fromTo(s+' .kitw',{{scale:1}},{{scale:1.03,duration:{dur:.2f},ease:'none'}},{t0:.3f});"   # slow push-in: the page never sits still
    return title_of(sc) + f'<div class="kitw">{imgs}</div>' + cap, js + "})();"

def _merge(base, patch):
    """Deep merge of a per-language label patch into the shared visual data: dicts by key, lists element by element."""
    if isinstance(base, dict) and isinstance(patch, dict):
        out = dict(base)
        for k, v in patch.items(): out[k] = _merge(base[k], v) if k in base else v
        return out
    if isinstance(base, list) and isinstance(patch, list):
        return [(_merge(base[i], patch[i]) if i < len(patch) and patch[i] is not None else base[i]) for i in range(len(base))] + patch[len(base):]
    return patch

def load_overlay(src, S, items):
    """Expert-visual overlay keyed by flatten index. Preferred: visuals/<slug>.json = shared data keyed by stable scene `id` (numbers, bars, code), with
    "base_lang" (language of the labels in it) and "i18n": {lang: {id: patch}} translating only labels. A language that is neither base_lang nor in i18n
    gets no overlay (plain cards) rather than foreign labels. Fallback: legacy visuals/<slug>.<lang>.json keyed by index with an 'expect' type guard."""
    here = os.path.dirname(os.path.abspath(__file__)); name = os.path.basename(src)[:-5]; slug = name.rsplit(".", 1)[0]; lang = S.get("lang") or name.rsplit(".", 1)[-1]
    shared = os.path.join(here, "visuals", slug + ".json")
    if os.path.exists(shared):
        D = json.load(open(shared, encoding="utf-8")); ids = {it["id"]: i for i, it in enumerate(items) if it.get("id")}
        patches = D.get("i18n", {}).get(lang, {}); ok = lang == D.get("base_lang") or lang in D.get("i18n", {}); out = {}
        for sid, v in D.items():
            if sid.startswith("_") or sid in ("i18n", "base_lang") or sid not in ids or not ok: continue
            out[str(ids[sid])] = _merge(v, patches[sid]) if sid in patches else v
        if out: return out
    legacy = os.path.join(here, "visuals", name + ".json")
    return json.load(open(legacy, encoding="utf-8")) if os.path.exists(legacy) else {}

def main():
    """build.py SCRIPT.json OUTDIR [--durs DURS.json]   DURS = {"durs": [...]} from render_long (HF_DURS_OUT); without it every slot is 2 s (preview)."""
    src, out = sys.argv[1], sys.argv[2]; S = json.load(open(src)); items = RL.flatten(S)
    durs = json.load(open(sys.argv[sys.argv.index("--durs") + 1]))["durs"] if "--durs" in sys.argv else [SLOT] * len(items)
    durs = [round(d * FPS) / FPS for d in durs]                     # whole frames, same as render_long's nfr
    starts = [sum(durs[:i]) for i in range(len(durs))]
    OV = load_overlay(src, S, items)
    import expert as X
    os.makedirs(os.path.join(out, "assets", "fonts"), exist_ok=True)
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor", "gsap.min.js"), os.path.join(out, "assets", "gsap.min.js"))   # GSAP 3.12.5 vendored (no CDN at render time), licence note in vendor/GSAP-LICENSE.md
    for _f in ("BeVietnamPro-Medium.ttf", "BeVietnamPro-Bold.ttf", "BeVietnamPro-ExtraBold.ttf", "BeVietnamPro-Black.ttf"):   # Vietnamese-complete font (OFL), bundled: no fallback glyph mixing
        shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts", _f), os.path.join(out, "assets", "fonts"))
    shutil.copy(os.path.join(os.path.dirname(RL.__file__), "assets", "fonts", "IBMPlexMono-Bold.ttf"), os.path.join(out, "assets", "fonts"))
    RL.R.VI_MODE = S.get("lang") != "en"   # same face rules as render_long.paint (kit panels/titles in PIL)
    slots, xjs, kinds, used = "", "", [], []; npv = 0; nvar = {}
    for i, sc in enumerate(items):
        v = OV.get(str(i)); t0 = starts[i]
        if sc["v"] in ("flow", "stat", "quote", "compare") and not v:   # rotate layouts per type: neighbouring scenes never share one
            sc = dict(sc, _var=nvar.get(sc["v"], 0)); nvar[sc["v"]] = sc["_var"] + 1
        sc = dict(sc, _dur=durs[i], **({"_thumb": S.get("thumb")} if sc["v"] == "title" else {}))
        if sc["v"] == "points" and not v: sc = dict(sc, _pv=npv % 3); npv += 1
        if v and v.get("expect") not in (None, sc["v"]): print(f"WARN overlay {i}: expected {v['expect']}, script has {sc['v']} -> ignored"); v = None
        if v:
            h, j = X.T[v["v"]](dict(v, _dur=durs[i]), f"s{i}", t0); xjs += j; kinds.append({"v": "expert"}); used.append(i)
            if v.get("callout"):   # big 'wow' number (>= 150 px) popping in mid-scene
                cx, cy = v.get("callout_pos", [320, 300])
                h += f'<div class="callout" style="left:{cx}px;top:{cy}px">{e(v["callout"])}</div>'
                xjs += f"tl.fromTo('#s{i} .callout',{{autoAlpha:0,scale:.6}},{{autoAlpha:1,scale:1,duration:.5,ease:'back.out(1.8)'}},{t0 + durs[i] * .55:.2f});"
        elif sc["v"] in KIT:
            h, j = kit(sc, i, t0, durs[i], out); xjs += j; kinds.append({"v": sc["v"]})
        else:
            h = body(dict(sc, _titles=[c_["title"] for c_ in S["chapters"] if not c_.get("intro")]) if sc["v"] == "chapter" else sc); kinds.append({"v": sc["v"]})
        slots += f'<div class="slot clip" id="s{i}" data-start="{t0:.4f}" data-duration="{durs[i]:.4f}" data-track-index="0">{hud(S, sc)}<div class="cam">{h}</div></div>'
    page = f"""<!doctype html><html lang="{e(S['lang'])}"><head><meta charset="utf-8"><style>@font-face{{font-family:"BVP";src:url("assets/fonts/BeVietnamPro-Medium.ttf");font-weight:500}}@font-face{{font-family:"BVP";src:url("assets/fonts/BeVietnamPro-Bold.ttf");font-weight:600 700}}@font-face{{font-family:"BVP";src:url("assets/fonts/BeVietnamPro-ExtraBold.ttf");font-weight:800}}@font-face{{font-family:"BVP";src:url("assets/fonts/BeVietnamPro-Black.ttf");font-weight:900}}@font-face{{font-family:"PlexMono";src:url("assets/fonts/IBMPlexMono-Bold.ttf");font-weight:700}}{CSS}{X.CSS.split('/* chart */', 1)[1]}.cam{{position:absolute;inset:0;transform-origin:50% 47%}}.src{{position:absolute;left:130px;top:254px;font:600 34px BVP,sans-serif;color:#9aa8c4}}</style></head><body>
<div id="stage" data-composition-id="hero" data-start="0" data-duration="{sum(durs):.4f}" data-width="1920" data-height="1080">{slots}
<script src="assets/gsap.min.js"></script>
<script>const STARTS={json.dumps(starts)},DURS={json.dumps(durs)};const fmt=v=>v>=1e6?(v/1e6).toFixed(v%1e6?1:0)+'M':v>=1e3?Math.round(v/1e3)+'K':Math.round(v)+'';
{JS % (json.dumps(kinds), ANIM)}
{xjs}
STARTS.forEach((t,i)=>{{tl.fromTo('#s'+i+' .cam',{{scale:1,x:0}},{{scale:1.012,x:(i%2?-6:6),duration:DURS[i],ease:'sine.inOut'}},t);
  // pacing: one gentle accent every ~2.6 s after the intro (pulse the next card/row/chip), so no frame is static > 3 s and beats stay ~23/min
  const C=[...document.querySelectorAll('#s'+i+' .cam :is(.row,.gcell,.pcol,.node,.cmp,.qcard,.scard,.mpan,.card,.chip,.tgr,.lgi,.st-p,.ch-bar,.ch-panel,.app,.pay,.win,.term,.callout,.big.w2,.cht,.vpan,.qside,.qico,.slab)')];
  if(!C.length||document.querySelector('#s'+i+' .cam .lit'))return; let lit=null;
  for(let k=0,tt=t+2.6;tt<t+DURS[i]-.6;k++,tt+=2.6){{const el=C[k%C.length];
    if(el.matches('.row,.gcell,.pcol,.node,.cmp,.qcard,.scard,.mpan,.ch-panel,.app,.pay,.win,.term,.tgr,.vpan,.qside')){{let f=el.querySelector(':scope>.flash');if(!f){{f=document.createElement('i');f.className='flash';el.appendChild(f);}}
      if(lit&&lit!==f)tl.to(lit,{{opacity:0,duration:.7,ease:'sine.inOut'}},tt);
      if(lit===f){{tl.to(f,{{opacity:0,duration:.7,ease:'sine.inOut'}},tt);lit=null;}}else{{tl.to(f,{{opacity:.13,duration:.7,ease:'sine.inOut'}},tt);lit=f;}}}}
    else{{if(lit){{tl.to(lit,{{opacity:0,duration:.2}},tt);lit=null;}}tl.to(el,{{scale:1.035,duration:.25,ease:'power1.out',yoyo:true,repeat:1}},tt);}}}}
  if(lit)tl.to(lit,{{opacity:0,duration:.3}},t+DURS[i]-.5);}});
window.__timelines=window.__timelines||{{}}; window.__timelines.hero=tl;
const m=location.hash.match(/t=([\\d.]+)/);if(m)tl.seek(+m[1]);</script></div></body></html>"""
    open(os.path.join(out, "index.html"), "w").write(page)
    json.dump({"fps": FPS, "durs": durs, "expert": used}, open(os.path.join(out, "manifest.json"), "w"))
    print(f"hf_scenes: {len(items)} scenes ({len(used)} expert visuals: {used}) -> {out}/index.html ({sum(durs):.1f}s)")

if __name__ == "__main__": main()
