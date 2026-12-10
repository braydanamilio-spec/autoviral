#!/usr/bin/env python3
"""'Expert visuals' scene library for HyperFrames (1920x1080). Each template = (html, js) for one timed slot.
Templates: chart (bar), code (editor + terminal, typed lines, active-line highlight), tokens (real tokenizer chips + ids,
context-window strip that fills then pushes the oldest tokens out). Icons: Lucide (ISC, bundled in icons/).
Rules kept: every number shown must come from the scene JSON (with `src`), text >= 24 px, content 60-80% of the frame.
Timing: optional `beats` (seconds from scene start) drive each step — chart: one per bar; code: one per line + 1 for the run;
tokens: [chips, window fill, push-out]. A slow camera push/pan runs through every slot so no frame is static > 3 s.
Usage (sample): python3 expert.py SCENES.json OUTDIR   -> OUTDIR/index.html (+ assets)"""
import html, json, os, re, shutil, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
e = lambda s: html.escape(unicodedata.normalize("NFC", str(s)))
# Real logos (owner decision 2026-12-03 evening, CLAUDE.md): Simple Icons CC0 SVG on a neutral card + official colour (render/templates/logos.py).
BRAND_COLORS = {"openai": "#e6edf7", "anthropic": "#d97757", "google": "#4285f4"}
_BRAND_ALIAS = {"openai": "chatgpt", "google": "gemini"}
def brand_logo(bid, size=56):
    """Inline <span> logo card for a registry brand id (neutral card, real SVG path in its official colour); '' if unknown."""
    try:
        reg = json.load(open(os.path.join(HERE, "..", "assets", "logos", "registry.json")))["brands"]
        b = reg.get(_BRAND_ALIAS.get(bid, bid)) or reg.get(bid)
        if not b or not b.get("file"): return ""
        svg = open(os.path.join(HERE, "..", "assets", "logos", b["file"])).read()
        col = "#000000" if _BRAND_ALIAS.get(bid, bid) in ("chatgpt", "openai") else "#" + b["hex"]
        svg = re.sub(r"<title>.*?</title>", "", svg).replace("<svg ", f'<svg width="{int(size * .6)}" height="{int(size * .6)}" fill="{col}" ', 1)
        return (f'<span style="display:inline-flex;align-items:center;justify-content:center;width:{size}px;height:{size}px;border-radius:{int(size * .24)}px;'
                f'background:#f7f7f9;border:1px solid #d6d8e0;margin-right:14px;flex:none">{svg}</span>')
    except Exception:
        return ""
PAL = ["#22d3ee", "#facc15", "#4ade80", "#fb923c", "#a78bfa", "#f472b6"]
_TF = {}
def tfit(text, base=62, maxw=1100, weight="ExtraBold"):
    """Font px so one line of `text` stays <= maxw px wide. QC drops pixel rows that are > 45% ink (it reads them as box borders), so a
    wide heavy line gets cut into thin fragments that score as '<20 px text'; <= 1100 px of ExtraBold keeps every row under that."""
    from PIL import ImageFont
    k = (weight, base)
    if k not in _TF: _TF[k] = ImageFont.truetype(os.path.join(HERE, "..", "assets", "fonts", f"BeVietnamPro-{weight}.ttf"), base)
    w = _TF[k].getlength(unicodedata.normalize("NFC", str(text)))
    return max(40, min(base, int(base * maxw / max(1.0, w))))
def nlines(text, px, maxw, weight="Bold"):
    """Greedy line count of `text` at px in the bundled face within maxw px (what Chrome wraps to): lets a card hug its text."""
    from PIL import ImageFont
    k = (weight, int(px))
    if k not in _TF: _TF[k] = ImageFont.truetype(os.path.join(HERE, "..", "assets", "fonts", f"BeVietnamPro-{weight}.ttf"), int(px))
    f = _TF[k]; n, cur = 1, ""
    for w in unicodedata.normalize("NFC", str(text)).split():
        t = (cur + " " + w).strip()
        if cur and f.getlength(t) > maxw: n += 1; cur = w
        else: cur = t
    return n
def dark(c, k=.55):   # fill tone under 140 luma: big colour blocks are not 'text ink' for QC and keep white labels readable
    c = c.lstrip("#"); return "#" + "".join(f"{int(int(c[i:i + 2], 16) * k):02x}" for i in (0, 2, 4))

def icon(name, size=40, color="currentColor"):
    p = os.path.join(HERE, "icons", name + ".svg")
    if not os.path.exists(p): return ""
    s = re.sub(r"<!--.*?-->", "", open(p).read(), flags=re.S)
    s = re.sub(r'width="24"', f'width="{size}"', s); s = re.sub(r'height="24"', f'height="{size}"', s)
    return s.replace('stroke="currentColor"', f'stroke="{color}"').replace("\n", " ")

def beat(sc, k, default, cap=None):
    """Beat k (seconds from scene start) from the scene JSON `beats` list, else the template default. `cap`: reveals must land by
    ~1.5 s (QC samples a scene ~3 s in and every 7 s after), so content steps are capped; later beats are for emphasis only."""
    b = [x for x in (sc.get("beats") or []) if isinstance(x, (int, float))]   # word-anchor beats (strings) are for render_long, ignored here
    v = float(b[k]) if k < len(b) else default
    return min(cap, v) if cap is not None else v

def fmt(v, unit):
    if v >= 1_000_000: return f"{v / 1_000_000:g}M"
    if v >= 1000: return f"{v / 1000:g}K"
    return f"{v:g}"

# ---------------- chart (horizontal bars) ----------------
def chart(sc, sid, t0):
    rows = sc["bars"]; vmax = sc.get("max") or max(r["value"] for r in rows); n = len(rows)
    D = sc.get("_dur", 5.0); step = min(.15, .8 / max(1, len(rows)))
    X0, X1, Y0 = 660, 1560, 320; rh = min(130, 480 / n); gap = (520 - rh * n) / max(1, n - 1) if n > 1 else 0
    h = f'<div class="ch-title a-in" style="font-size:{tfit(sc["title"])}px">{e(sc["title"])}</div><div class="ch-panel a-in"></div>'
    if n <= 3: h += f'<style>#{sid} .ch-lab b{{font-size:50px}} #{sid} .ch-lab em.chs{{font-size:38px}} #{sid} .ch-val{{font-size:72px}}</style>'   # few bars: bigger type so the card is not 'mostly empty'
    for k in range(5):
        x = X0 + (X1 - X0) * k / 4
        h += f'<div class="ch-grid" style="left:{x:.0f}px"></div><div class="ch-tick" style="left:{x - 100:.0f}px">{e(fmt(vmax * k / 4, sc.get("unit", "")))}</div>'
    for i, r in enumerate(rows):
        y = Y0 + i * (rh + gap); col = PAL[i % len(PAL)]
        mark = brand_logo(r["brand"]) if r.get("brand") and brand_logo(r["brand"]) else ((f'<span class="ch-ico" style="border-color:{col};color:{col}">' + icon(r["icon"], 40, col) + '</span>') if r.get("icon") else f'<span class="ch-dot" style="background:{col}"></span>')
        room = (X0 - 20) - 130 - (98 if r.get("icon") or r.get("brand") else 44)   # label column ends before the bar track
        lf = tfit(r["label"], 50 if n <= 3 else 40, room)
        h += (f'<div class="ch-lab" data-t="{beat(sc, i, .3 + i * step, .3 + i * step) - .3:.2f}" style="top:{y:.0f}px;height:{rh:.0f}px">{mark}'
              f'<span><b style="font-size:{lf}px;color:{BRAND_COLORS.get(r.get("brand"), "#e6edf7")}">{e(r["label"])}</b><em class="chs">{e(r.get("sub", ""))}</em></span></div>'
              f'<div class="ch-track" style="top:{y + rh * .2:.0f}px;height:{rh * .6:.0f}px;left:{X0}px;width:{X1 - X0}px"></div>'
              f'<div class="ch-bar" data-t="{beat(sc, i, .3 + i * step, .3 + i * step):.2f}" data-w="{(X1 - X0) * r["value"] / vmax:.0f}" style="top:{y + rh * .2:.0f}px;height:{rh * .6:.0f}px;left:{X0}px;background:linear-gradient(90deg,{dark(col, .45)},{dark(col, .65)});box-shadow:inset 0 0 0 3px {col}"></div>'
              f'<div class="ch-val" data-t="{beat(sc, i, .3 + i * step, .3 + i * step):.2f}" data-v="{r["value"]}" data-x="{X0 + (X1 - X0) * r["value"] / vmax:.0f}" style="top:{y + rh * .2:.0f}px;height:{rh * .6:.0f}px;left:{X0 + 18}px;color:{col};opacity:0">0</div>')
    h += f'<div class="ch-unit">{e(sc.get("unit", ""))}</div>'
    if sc.get("src"): h += f'<div class="src">Nguồn: {e(sc["src"])}</div>'
    js = f"""(()=>{{const s='#{sid}',q=x=>[...document.querySelectorAll(s+' '+x)];
 q('.a-in').forEach((el,k)=>tl.fromTo(el,{{autoAlpha:0,y:24}},{{autoAlpha:1,y:0,duration:.5,ease:'power3.out'}},{t0}+k*.1));
 q('.ch-lab').forEach((el,k)=>tl.fromTo(el,{{autoAlpha:0,x:-60}},{{autoAlpha:1,x:0,duration:.45,ease:'power2.out'}},{t0}+.3+k*.12));
 q('.ch-bar').forEach((el,k)=>tl.fromTo(el,{{width:0}},{{width:+el.dataset.w,duration:.6,ease:'power3.out'}},{t0}+(+el.dataset.t)));
 q('.ch-val').forEach((el,k)=>{{const o={{v:0,x:{X0}}};tl.fromTo(el,{{autoAlpha:0}},{{autoAlpha:1,duration:.2}},{t0}+(+el.dataset.t));tl.to(o,{{v:+el.dataset.v,x:+el.dataset.x,duration:.6,ease:'power3.out',onUpdate:()=>{{el.textContent=(+el.dataset.v)%1?o.v.toFixed(1):fmt(o.v);el.style.left=(o.x+18)+'px'}}}},{t0}+(+el.dataset.t))}});
}})();"""
    return h, js

# ---------------- code editor + terminal ----------------
KW = r"\b(import|from|def|return|print|for|in|if|else|class|as|with|None|True|False)\b"
def hl(line):
    out = ""; pos = 0
    for m in re.finditer(r'(#.*$)|("[^"]*"|\'[^\']*\')|' + KW + r'|(\b\d+\b)|(\b[a-zA-Z_]\w*(?=\())', line):
        out += e(line[pos:m.start()]); g = m.group(0)
        cls = "c" if m.group(1) else "s" if m.group(2) else "k" if m.group(3) else "n" if m.group(4) else "f"
        out += f'<span class="{cls}">{e(g)}</span>'; pos = m.end()
    return out + e(line[pos:])

def code(sc, sid, t0):
    """Code window (left, 1180 px) + terminal pane (right) filling the content zone y 250-870. Owner/QC rules: something meaningful on
    screen within 0.5 s, every code line typed by ~1.3 s, the output pane filled by 1/3 of the scene, code type >= 32 px (QC reads the
    ink-run height of a line; lowercase-only runs are ~0.55 em, so smaller mono type scores as '<20 px text')."""
    lines = sc["code"]; n = len(lines); D = sc.get("_dur", 5.0); per = min(.12, .9 / n)
    WH, BAR = 620, 58; avail = WH - BAR - 36
    fs = max(32, min(42, int(1080 / (.6 * max(28, max(len(l) for l in lines))))))   # 1080 px of code width at .6 em per mono char
    LH = min(round(fs * 1.5), int(avail / n)); fs = min(fs, int(LH / 1.25)); pad = max(18, (avail - n * LH) // 2)
    o = str(sc.get("out", "")); ofs = 200 if len(o) <= 4 else (min(150, int(900 / len(o))) if len(o) <= 10 else 54)
    h = f'<div class="cd-title a-in" style="font-size:{tfit(sc["title"])}px">{e(sc["title"])}</div><div class="win a-in" style="--fs:{fs}px;--lh:{LH}px"><div class="bar"><i></i><i></i><i></i><span>{e(sc.get("file", "main.py"))}</span></div><div class="act" style="top:{BAR + pad}px"></div><pre style="padding:{pad}px 0">'
    for i, ln in enumerate(lines): h += f'<div class="ln" data-t="{.15 + i * per:.2f}"><u>{i + 1}</u><span class="ty" data-len="{max(1, len(ln))}">{hl(ln) or "&nbsp;"}</span></div>'
    h += '</pre></div>'
    h += f'<div class="term a-in"><div class="bar"><span>{icon("terminal", 30, "#5a6987")}&nbsp;terminal</span></div><div class="cmd">$ {e(sc.get("run", "python main.py"))}</div>'
    h += f'<div class="tbody"><div class="out" style="font-size:{ofs}px">{e(o)}</div><div class="outl">{e(sc.get("out_label", ""))}</div></div></div>'
    tend = min(.4 + n * per, max(.8, D / 3 - .6))
    js = f"""(()=>{{const s='#{sid}',q=x=>[...document.querySelectorAll(s+' '+x)];
 q('.a-in').forEach((el,k)=>tl.fromTo(el,{{autoAlpha:0,y:18}},{{autoAlpha:1,y:0,duration:.3,ease:'power3.out'}},{t0}+k*.06));
 const act=document.querySelector(s+' .act');
 q('.ty').forEach((el,i)=>{{const t={t0}+(+el.parentNode.dataset.t);tl.fromTo(el,{{clipPath:'inset(0 100% 0 0)'}},{{clipPath:'inset(0 0% 0 0)',duration:{per:.2f},ease:'none'}},t);
   tl.to(act,{{y:i*{LH},duration:.15,ease:'power2.out'}},t)}});
 tl.fromTo(s+' .cmd',{{autoAlpha:0}},{{autoAlpha:1,duration:.2}},{t0}+.2);
 tl.fromTo(s+' .out',{{autoAlpha:0,scale:.7}},{{autoAlpha:1,scale:1,duration:.4,ease:'back.out(2)'}},{t0}+{tend:.2f});
 tl.fromTo(s+' .outl',{{autoAlpha:0,y:12}},{{autoAlpha:1,y:0,duration:.3}},{t0}+{tend + .25:.2f});
}})();"""
    return h, js

# ---------------- tokens + context window ----------------
def tokens(sc, sid, t0):
    toks = sc["tokens"]  # [[text, id], ...] from a real tokenizer (see sample.json / tok.py)
    nw = sc.get("no_window"); n = len(toks); cs = 104 if n <= 5 else 88 if n <= 8 else 72 if n <= 12 else 60   # chips sized so they stay in 2-3 rows inside y 310..880
    cen = " cen" if nw else ""
    h = f'<div class="tk-title a-in{cen}" style="font-size:{tfit(sc["title"])}px">{e(sc["title"])}</div><div class="tk-src a-in{cen}">{e(sc.get("sentence", ""))}</div><div class="chips' + (f' big" style="--cs:{cs}px;--ci:{max(34, cs * 0.4):.0f}px' if nw else '') + '">'
    for i, (t, tid) in enumerate(toks):
        col = PAL[i % len(PAL)]
        h += f'<div class="chip" style="border-color:{col};background:{col}22"><b>{e(t.replace(" ", "·"))}</b><i style="color:{col}">{tid}</i></div>'
    h += f'</div><div class="tk-count a-in"><span class="tkn" data-n="{len(toks)}">0</span> token · {e(sc.get("tokenizer", ""))}</div>'
    if sc.get("no_window"): return h, f"""(()=>{{const s='#{sid}',q=x=>[...document.querySelectorAll(s+' '+x)];
 q('.a-in').forEach((el,k)=>tl.fromTo(el,{{autoAlpha:0,y:20}},{{autoAlpha:1,y:0,duration:.4}},{t0}+k*.08));
 const ch=q('.chip'),D={sc.get('_dur',5.0)};ch.forEach((el,k)=>tl.fromTo(el,{{autoAlpha:0,y:30,scale:.8}},{{autoAlpha:1,y:0,scale:1,duration:.35,ease:'back.out(2)'}},{t0}+.4+k*(Math.min(1.0,D*.6)/ch.length)));
 const tk=document.querySelector(s+' .tkn');ch.forEach((el,k)=>{{const o={{v:k}};tl.to(o,{{v:k+1,duration:.05,onUpdate:()=>{{tk.textContent=Math.round(o.v)}}}},{t0}+.4+k*(Math.min(1.0,D*.6)/ch.length))}});}})();"""
    cap = sc.get("window", 27); fill = cap + 8
    h += f'<div class="cw-lab a-in">{icon("layers", 36, "#22d3ee")}<span>{e(sc.get("window_label", "Cửa sổ ngữ cảnh"))}</span></div><div class="cw"><div class="strip">'
    for k in range(fill): h += f'<i style="background:{PAL[k % len(PAL)]}"></i>'
    h += f'</div></div><div class="cw-out">{icon("scissors", 32, "#f85050")}<span>{e(sc.get("drop_label", "phần cũ bị đẩy ra ngoài"))}</span></div>'
    js = f"""(()=>{{const s='#{sid}',q=x=>[...document.querySelectorAll(s+' '+x)];
 q('.a-in').forEach((el,k)=>tl.fromTo(el,{{autoAlpha:0,y:20}},{{autoAlpha:1,y:0,duration:.4}},{t0}+k*.08));
 const ch=q('.chip'); ch.forEach((el,k)=>tl.fromTo(el,{{autoAlpha:0,y:30,scale:.8}},{{autoAlpha:1,y:0,scale:1,duration:.3,ease:'back.out(2)'}},{t0}+.4+k*(1.0/ch.length)));
 const tk=document.querySelector(s+' .tkn');ch.forEach((el,k)=>{{const o={{v:k}};tl.to(o,{{v:k+1,duration:.05,onUpdate:()=>{{tk.textContent=Math.round(o.v)}}}},{t0}+.4+k*(1.0/ch.length))}});
 const bl=q('.strip i'); bl.forEach((el,k)=>tl.fromTo(el,{{autoAlpha:0}},{{autoAlpha:k<{cap}?.9:.9,duration:.2}},{t0}+{beat(sc,1,1.0,1.0):.2f}+k*(.5/bl.length)));
 tl.to(s+' .strip',{{x:-{fill - cap}*62,duration:.9,ease:'power2.inOut'}},{t0}+{beat(sc,2,sc.get('_dur',5.0)*.7):.2f});
 bl.slice(0,{fill - cap}).forEach(el=>tl.to(el,{{autoAlpha:.15,duration:.5}},{t0}+{beat(sc,2,sc.get('_dur',5.0)*.7)+.1:.2f}));
 tl.fromTo(s+' .cw-out',{{autoAlpha:0,x:-20}},{{autoAlpha:1,x:0,duration:.4}},{t0}+{beat(sc,2,sc.get('_dur',5.0)*.7)+.2:.2f});
}})();"""
    return h, js

T = {"chart": chart, "code": code, "tokens": tokens}

CSS = """
html,body{margin:0;background:#0a0e1a}
#stage{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:BVP,sans-serif;color:#e6edf7;
 background:radial-gradient(ellipse 60% 50% at 50% 35%,#0e283e 0%,transparent 70%),radial-gradient(ellipse 40% 45% at 85% 85%,#221438 0%,transparent 70%),#0a0e1a}
#stage:before{content:"";position:absolute;inset:0;background-image:linear-gradient(#121a2e 2px,transparent 2px),linear-gradient(90deg,#121a2e 2px,transparent 2px);background-size:60px 60px}
.slot{position:absolute;inset:0}.cam{position:absolute;inset:0;transform-origin:50% 50%}
.hud{position:absolute;left:90px;right:90px;top:26px;display:flex;justify-content:space-between;font:800 34px BVP,sans-serif}.hs{color:#facc15}.hch{color:#22d3ee;font-family:BVP,sans-serif;font-size:34px}
.hl{position:absolute;left:90px;right:90px;top:90px;height:2px;background:#1a2640}
.src{position:absolute;left:130px;top:254px;font:600 32px BVP,sans-serif;color:#9aa8c4}
.sub{position:absolute;left:0;right:0;top:930px;text-align:center}.sub span{display:inline-block;background:#060912;border:2px solid #16203a;border-radius:14px;padding:8px 26px;font:700 44px BVP,sans-serif}
/* chart */
.ch-title,.cd-title,.tk-title{position:absolute;left:110px;top:150px;font-weight:800;font-size:62px;line-height:1.15;color:#facc15}
.ch-panel{position:absolute;left:110px;right:110px;top:250px;height:610px;border:3px solid #1f2d4d;border-radius:28px;background:#0c1426cc}
.ch-grid{position:absolute;top:300px;height:520px;width:2px;background:#1a2640}
.ch-tick{position:absolute;top:822px;width:200px;text-align:center;font:700 36px PlexMono,monospace;color:#9aa8c4}
.ch-lab{position:absolute;left:130px;width:490px;white-space:nowrap;display:flex;align-items:center;gap:22px}
.ch-dot{flex:0 0 22px;height:22px;border-radius:50%}.ch-ico{flex:0 0 76px;height:76px;border:3px solid;border-radius:20px;display:flex;align-items:center;justify-content:center;background:#0a0e1a}
.ch-lab b{display:block;font-size:40px;font-weight:800;line-height:1.1}.ch-lab i{display:block;font-style:normal;font-size:32px;color:#9aa8c4;margin-top:4px}
.ch-track{position:absolute;border-radius:14px;background:#141e36}
.ch-bar{position:absolute;border-radius:14px;box-shadow:0 0 30px #22d3ee33}
.ch-val{position:absolute;display:flex;align-items:center;font:900 52px BVP,sans-serif}
.ch-unit{position:absolute;right:130px;top:262px;font:700 34px BVP,sans-serif;color:#9aa8c4}
/* code */
.win{position:absolute;left:90px;top:250px;width:1180px;height:620px;border:3px solid #1f2d4d;border-radius:24px;background:#0b1122;overflow:hidden}
.bar{height:58px;background:#111a30;display:flex;align-items:center;gap:12px;padding:0 24px;font:700 34px PlexMono,monospace;color:#9aa8c4}
.bar i{width:18px;height:18px;border-radius:50%;background:#f85050;display:block}.bar i:nth-child(2){background:#facc15}.bar i:nth-child(3){background:#4ade80}.bar span{margin-left:14px;display:flex;align-items:center}
.win pre{margin:0;padding:26px 0;font:700 var(--fs,30px)/var(--lh,60px) PlexMono,monospace;position:relative}
.ln{display:flex;white-space:pre}.ln u{text-decoration:none;width:84px;text-align:right;padding-right:28px;color:#3b4a6b;flex:0 0 auto}
.act{position:absolute;left:0;right:0;top:84px;height:var(--lh,60px);background:#22d3ee18;border-left:6px solid #22d3ee}
.k{color:#f472b6}.s{color:#4ade80}.c{color:#6b7a99}.n{color:#fb923c}.f{color:#22d3ee}
.term{position:absolute;left:1300px;right:90px;top:250px;height:620px;display:flex;flex-direction:column;border:3px solid #1f2d4d;border-radius:24px;background:#060912;overflow:hidden}
.cmd{padding:26px 30px 0;font:700 32px/1.35 PlexMono,monospace;color:#4ade80;overflow-wrap:anywhere}.tbody{flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:0 26px 30px}
.out{text-align:center;text-wrap:balance;font:900 200px/1.05 BVP,sans-serif;color:#facc15;text-shadow:0 0 60px #facc1555}
.outl{margin-top:22px;text-align:center;text-wrap:balance;font:700 40px/1.3 BVP,sans-serif;color:#e6edf7}
/* tokens */
.tk-src{position:absolute;left:110px;top:225px;font:600 36px BVP,sans-serif;color:#9aa8c4}
.chips{position:absolute;left:110px;right:110px;top:290px;display:flex;flex-wrap:wrap;gap:16px}.chips.big{top:310px;bottom:200px;justify-content:center;align-content:center;gap:26px}.chips.big .chip{padding:18px 30px;border-width:4px;border-radius:24px}.chips.big .chip b{font-size:var(--cs)}.chips.big .chip i{font-size:var(--ci)}.cen{left:0!important;right:0;text-align:center}.tk-src.cen{top:235px}
.chip{border:3px solid;border-radius:16px;padding:10px 18px;display:flex;flex-direction:column;align-items:center;min-width:60px}
.chip b{font:800 44px BVP,sans-serif;white-space:pre}.chip i{font:700 34px PlexMono,monospace;font-style:normal;margin-top:4px}
.tk-count{position:absolute;right:110px;top:160px;font:700 36px PlexMono,monospace;color:#9aa8c4}.tkn{font:900 64px BVP,sans-serif;color:#22d3ee}
.cw-lab{position:absolute;left:110px;top:590px;display:flex;align-items:center;gap:16px;font:800 38px BVP,sans-serif;color:#22d3ee}
.cw{position:absolute;left:110px;width:1690px;top:650px;height:110px;border:4px solid #22d3ee;border-radius:20px;overflow:hidden;background:#0c1426}
.strip{position:absolute;left:12px;top:15px;display:flex;gap:12px}.strip i{display:block;width:50px;height:72px;border-radius:10px;opacity:0}
.cw-out{position:absolute;left:110px;right:110px;top:782px;display:flex;align-items:center;gap:14px;font:700 32px/1.25 BVP,sans-serif;color:#f85050}
"""

def page(S, scenes, slot=5.0):
    slots, js = "", ""
    for n, sc in enumerate(scenes):
        sid = f"x{n}"; h, j = T[sc["v"]](sc, sid, n * slot)
        hud = f'<div class="hud"><div class="hs">{e(S.get("series", ""))}</div><div class="hch">{e(sc.get("chapter", ""))}</div></div><div class="hl"></div>'
        sub = f'<div class="sub"><span>{e(sc["sub"])}</span></div>' if sc.get("sub") else ""
        slots += f'<div class="slot clip" id="{sid}" data-start="{n * slot}" data-duration="{slot}" data-track-index="0">{hud}<div class="cam">{h}</div>{sub}</div>'; js += j
        js += f"tl.fromTo('#{sid} .cam',{{scale:1,x:0,y:0}},{{scale:1.045,x:{(-1) ** n * 18},y:-8,duration:{slot},ease:'sine.inOut'}},{n * slot});"
    return f"""<!doctype html><html lang="{e(S.get('lang', 'vi'))}"><head><meta charset="utf-8"><style>@font-face{{font-family:"BVP";src:url("assets/fonts/BeVietnamPro-Medium.ttf");font-weight:500}}@font-face{{font-family:"BVP";src:url("assets/fonts/BeVietnamPro-Bold.ttf");font-weight:600 700}}@font-face{{font-family:"BVP";src:url("assets/fonts/BeVietnamPro-ExtraBold.ttf");font-weight:800}}@font-face{{font-family:"BVP";src:url("assets/fonts/BeVietnamPro-Black.ttf");font-weight:900}}@font-face{{font-family:"PlexMono";src:url("assets/fonts/IBMPlexMono-Bold.ttf");font-weight:700}}{CSS}</style></head><body>
<div id="stage" data-composition-id="expert" data-start="0" data-duration="{len(scenes) * slot}" data-width="1920" data-height="1080">{slots}
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>const tl=gsap.timeline({{paused:true}});const fmt=v=>v>=1e6?(v/1e6).toFixed(v%1e6?1:0)+'M':v>=1e3?Math.round(v/1e3)+'K':Math.round(v)+'';
{js}
window.__timelines=window.__timelines||{{}};window.__timelines.expert=tl;
const m=location.hash.match(/t=([\\d.]+)/);if(m)tl.seek(+m[1]);</script></div></body></html>"""

if __name__ == "__main__":
    S = json.load(open(sys.argv[1])); out = sys.argv[2]
    os.makedirs(os.path.join(out, "assets", "fonts"), exist_ok=True)
    for _f in ("BeVietnamPro-Medium.ttf", "BeVietnamPro-Bold.ttf", "BeVietnamPro-ExtraBold.ttf", "BeVietnamPro-Black.ttf"):   # Vietnamese-complete font (OFL), bundled: no fallback glyph mixing
        shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts", _f), os.path.join(out, "assets", "fonts"))
    shutil.copy(os.path.join(HERE, "..", "assets", "fonts", "IBMPlexMono-Bold.ttf"), os.path.join(out, "assets", "fonts"))
    open(os.path.join(out, "index.html"), "w").write(page(S, S["scenes"], S.get("slot", 5.0)))
    print("expert sample ->", out)

# ---------------- token groups (several words, each split into real tokens) ----------------
def tokgroups(sc, sid, t0):
    h = f'<div class="tk-title a-in" style="font-size:{tfit(sc["title"])}px">{e(sc["title"])}</div><div class="tg">'
    for g, (word, toks) in enumerate(sc["groups"]):
        col = PAL[g % len(PAL)]
        h += f'<div class="tgr a-g"><div class="tgw" style="color:{col}">{e(word)}</div><div class="tgc">'
        h += "".join(f'<span class="chip sm" style="border-color:{col};background:{col}22"><b>{e(t.replace(" ", "·"))}</b><i style="color:{col}">{tid}</i></span>' for t, tid in toks)
        h += f'</div><div class="tgn" style="color:{col}">{len(toks)}</div></div>'
    h += f'</div><div class="src">{e(sc.get("src", ""))}</div>'
    D = sc.get("_dur", 5.0); n = len(sc["groups"])
    js = f"""(()=>{{const s='#{sid}',q=x=>[...document.querySelectorAll(s+' '+x)];
 q('.a-in').forEach(el=>tl.fromTo(el,{{autoAlpha:0,y:20}},{{autoAlpha:1,y:0,duration:.4}},{t0}));
 q('.a-g').forEach((el,k)=>{{const t={t0}+.3+k*{min(.18, 1.0 / n):.2f};tl.fromTo(el,{{autoAlpha:0,x:-50}},{{autoAlpha:1,x:0,duration:.4,ease:'power2.out'}},t);
   [...el.querySelectorAll('.chip')].forEach((c,j)=>tl.fromTo(c,{{autoAlpha:0,scale:.7}},{{autoAlpha:1,scale:1,duration:.3,ease:'back.out(2)'}},t+.15+j*.05))}});}})();"""
    return h, js

# ---------------- donut (shares of a whole) ----------------
def donut(sc, sid, t0):
    parts = sc["parts"]; tot = sc.get("total") or sum(p["value"] for p in parts); R, C = 230, 2 * 3.14159265 * 230
    h = f'<div class="ch-title a-in" style="font-size:{tfit(sc["title"])}px">{e(sc["title"])}</div><svg class="dn" viewBox="0 0 600 600"><circle cx="300" cy="300" r="{R}" fill="none" stroke="#141e36" stroke-width="90"/>'
    acc = 0
    for i, p in enumerate(parts):
        L = C * p["value"] / tot; col = p.get("color") or PAL[i % len(PAL)]
        h += f'<circle class="seg" data-l="{L:.1f}" cx="300" cy="300" r="{R}" fill="none" stroke="{col}" stroke-width="90" stroke-dasharray="0 {C:.1f}" transform="rotate({-90 + 360 * acc / tot:.2f} 300 300)"/>'
        acc += p["value"]
    h += f'</svg><div class="dn-c"><b>{e(fmt(tot, ""))}</b><span>{e(sc.get("unit", ""))}</span></div><div class="lg">'
    for i, p in enumerate(parts):
        col = p.get("color") or PAL[i % len(PAL)]
        h += f'<div class="lgi"><i style="background:{col}"></i><span>{e(p["label"])}</span><b style="color:{col}">{e(fmt(p["value"], ""))}</b></div>'
    h += "</div>" + (f'<div class="dn-cap a-in" style="top:{max(690, 300 + len(parts) * 86 + 6)}px">{e(sc["caption"])}</div>' if sc.get("caption") else "") + (f'<div class="src">Nguồn: {e(sc["src"])}</div>' if sc.get("src") else "")
    D = sc.get("_dur", 5.0); n = len(parts); step = min(.25, 1.0 / n)
    js = f"""(()=>{{const s='#{sid}',q=x=>[...document.querySelectorAll(s+' '+x)];
 q('.a-in').forEach(el=>tl.fromTo(el,{{autoAlpha:0,y:20}},{{autoAlpha:1,y:0,duration:.4}},{t0}));
 tl.fromTo(s+' .dn',{{autoAlpha:0,scale:.85,rotation:-30}},{{autoAlpha:1,scale:1,rotation:0,duration:.6,ease:'power3.out'}},{t0}+.1);
 tl.fromTo(s+' .dn-c',{{autoAlpha:0}},{{autoAlpha:1,duration:.4}},{t0}+.3);
 q('.seg').forEach((el,k)=>tl.to(el,{{attr:{{'stroke-dasharray':el.dataset.l+' {C:.1f}'}},duration:.6,ease:'power2.out'}},{t0}+{beat(sc,0,.4,.4):.2f}+k*{step:.2f}));
 q('.lgi').forEach((el,k)=>tl.fromTo(el,{{autoAlpha:0,x:30}},{{autoAlpha:1,x:0,duration:.4}},{t0}+{beat(sc,0,.4,.4):.2f}+k*{step:.2f}));
}})();"""
    return h, js

# ---------------- line (trend; axes from 0) ----------------
def line(sc, sid, t0):
    X0, X1, Y0, Y1 = 260, 1640, 310, 770; xs = [x for s in sc["series"] for x, _ in s["points"]]; xmax = sc.get("x_max") or max(xs)
    ymax = sc.get("y_max") or max(y for s in sc["series"] for _, y in s["points"])
    px = lambda x: X0 + (X1 - X0) * x / xmax; py = lambda y: Y1 - (Y1 - Y0) * y / ymax
    h = f'<div class="ch-title a-in" style="font-size:{tfit(sc["title"])}px">{e(sc["title"])}</div><svg class="ln-svg" viewBox="0 0 1920 1080">'
    for k in range(5):
        y = Y0 + (Y1 - Y0) * k / 4; h += f'<line x1="{X0}" x2="{X1}" y1="{y}" y2="{y}" stroke="#1a2640" stroke-width="2"/>'
        h += f'<text x="{X0 - 20}" y="{y + 9}" text-anchor="end" class="ax">{e(fmt(ymax * (4 - k) / 4, ""))}</text>'
    for k in range(5):
        x = X0 + (X1 - X0) * k / 4; h += f'<text x="{x}" y="{Y1 + 40}" text-anchor="middle" class="ax">{e(fmt(xmax * k / 4, ""))}</text>'
    h += f'<line x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}" stroke="#5a6987" stroke-width="3"/><line x1="{X0}" x2="{X0}" y1="{Y0}" y2="{Y1}" stroke="#5a6987" stroke-width="3"/>'
    for i, sr in enumerate(sc["series"]):
        col = sr.get("color") or PAL[i % len(PAL)]; pts = " ".join(f"{px(x):.1f},{py(y):.1f}" for x, y in sr["points"])
        lx, ly = sr["points"][-1]
        h += f'<polyline class="pl" pathLength="1000" points="{pts}" fill="none" stroke="{col}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="1000" stroke-dashoffset="1000"/>'
        if len(sc["series"]) == 1: h += f'<text class="lab" x="{min(px(lx), X1) - 10}" y="{py(ly) - 22}" text-anchor="end" fill="{col}">{e(sr["label"])}</text>'
    if len(sc["series"]) > 1:   # several series: one legend row (end labels collided when lines end close together)
        h += '</svg><div class="lgd a-in">' + "".join(f'<span><i style="background:{sr.get("color") or PAL[i % len(PAL)]}"></i>{e(sr["label"])}</span>' for i, sr in enumerate(sc["series"])) + '</div><svg style="display:none">'
    h += f'</svg><div class="ax-x">{e(sc.get("x_label", ""))}</div><div class="ax-y">{e(sc.get("y_label", ""))}</div>'
    if sc.get("src"): h += f'<div class="src">Nguồn: {e(sc["src"])}</div>'
    D = sc.get("_dur", 5.0); step = min(1.6, D * .5 / len(sc["series"]))
    js = f"""(()=>{{const s='#{sid}',q=x=>[...document.querySelectorAll(s+' '+x)];
 q('.a-in').forEach(el=>tl.fromTo(el,{{autoAlpha:0,y:20}},{{autoAlpha:1,y:0,duration:.4}},{t0}));
 q('.pl').forEach((el,k)=>tl.to(el,{{attr:{{'stroke-dashoffset':0}},duration:.7,ease:'power1.inOut'}},{t0}+.15+k*.1));
 q('.lab').forEach((el,k)=>tl.fromTo(el,{{autoAlpha:0}},{{autoAlpha:1,duration:.3}},{t0}+.5+k*.1));
}})();"""
    return h, js

# ---------------- stack (budget arithmetic: total split into parts, remainder highlighted) ----------------
def stack(sc, sid, t0):
    tot = sc["total"]; W = 1620
    h = f'<div class="ch-title a-in" style="font-size:{tfit(sc["title"])}px">{e(sc["title"])}</div><div class="st-total a-in">{e(sc.get("total_label", ""))}: <b>{e(fmt(tot, ""))}</b> {e(sc.get("unit", ""))}</div><div class="st-bar">'
    x, leg = 0, ""
    for i, p in enumerate(sc["parts"]):
        col = p.get("color") or PAL[i % len(PAL)]; w = W * p["value"] / tot
        h += f'<div class="st-p" style="left:{x:.0f}px;width:{w:.0f}px;background:{dark(col)};box-shadow:inset 0 0 0 3px {col}"><span>{e(fmt(p["value"], ""))}</span></div>'
        leg += f'<div class="st-l" style="color:{col}"><i style="background:{col}"></i>{e(p["label"])}</div>'
        x += w
    h += f'</div><div class="st-leg">{leg}</div><div class="st-eq a-eq">{e(sc.get("equation", ""))}</div>' + (f'<div class="src">Nguồn: {e(sc["src"])}</div>' if sc.get("src") else "")
    D = sc.get("_dur", 5.0); n = len(sc["parts"]); step = min(.15, .6 / n)
    js = f"""(()=>{{const s='#{sid}',q=x=>[...document.querySelectorAll(s+' '+x)];
 q('.a-in').forEach((el,k)=>tl.fromTo(el,{{autoAlpha:0,y:20}},{{autoAlpha:1,y:0,duration:.4}},{t0}+k*.15));
 q('.st-p').forEach((el,k)=>tl.fromTo(el,{{scaleX:0,transformOrigin:'left'}},{{scaleX:1,duration:.55,ease:'power3.out'}},{t0}+{beat(sc,0,.15,.15):.2f}+k*{step:.2f}));
 q('.st-l').forEach((el,k)=>tl.fromTo(el,{{autoAlpha:0,y:16}},{{autoAlpha:1,y:0,duration:.4}},{t0}+{beat(sc,0,.15,.15):.2f}+k*{step:.2f}+.1));
 tl.fromTo(s+' .a-eq',{{autoAlpha:0,scale:.9}},{{autoAlpha:1,scale:1,duration:.5,ease:'back.out(1.6)'}},{t0}+{beat(sc,0,.15,.15):.2f}+{n}*{step:.2f}+.1);
}})();"""
    return h, js

# ---------------- chat app mock (generic chat layout: sidebar, thread, composer) + "what the app sends" panel ----------------
def chat(sc, sid, t0):
    msgs = sc["messages"]
    h = f'<div class="ch-title a-in" style="font-size:{tfit(sc["title"])}px">{e(sc["title"])}</div><div class="app a-in{"" if sc.get("payload") else " solo"}"><div class="side"><div class="nb">+ {e(sc.get("new_chat", "Chat mới"))}</div>'
    h += "".join(f'<div class="hist{" on" if k == 0 else ""}">{e(t)}</div>' for k, t in enumerate(sc.get("history", [])))
    h += f'</div><div class="main"><div class="top">{e(sc.get("app_label", "Ứng dụng chat (minh hoạ)"))}</div><div class="thread">'
    for m in msgs: h += f'<div class="msg {m["who"]}"><span>{e(m["text"])}</span></div>'
    h += f'</div><div class="comp"><span>{e(sc.get("composer", "Nhắn tin…"))}</span><b>↑</b></div></div></div>'
    if sc.get("payload"):
        h += f'<div class="pay a-in"><div class="pt">{icon("file-text", 30, "#facc15")}<span>{e(sc["payload"])}</span></div><div class="pl2">'
        h += "".join(f'<div class="pi {m["who"]}">{e(m["text"][:34] + ("…" if len(m["text"]) > 34 else ""))}</div>' for m in msgs if m["who"] == "user" or m["who"] == "ai")
        h += f'</div><div class="pn"><span class="pc">0</span> {e(sc.get("payload_unit", "tin nhắn gửi lại"))}</div></div>'
    D = sc.get("_dur", 5.0); n = len(msgs); step = min(.1, .5 / n)
    js = f"""(()=>{{const s='#{sid}',q=x=>[...document.querySelectorAll(s+' '+x)];
 q('.a-in').forEach((el,k)=>tl.fromTo(el,{{autoAlpha:0,y:24}},{{autoAlpha:1,y:0,duration:.45,ease:'power3.out'}},{t0}+k*.12));
 const pi=q('.pi'),pc=document.querySelector(s+' .pc');
 q('.msg').forEach((el,k)=>{{const t={t0}+{beat(sc,0,.2,.2):.2f}+k*{step:.2f};tl.fromTo(el,{{autoAlpha:0,y:30}},{{autoAlpha:1,y:0,duration:.4,ease:'power2.out'}},t);
   if(pi[k]){{tl.fromTo(pi[k],{{autoAlpha:0,x:-40}},{{autoAlpha:1,x:0,duration:.35}},t+.25);if(pc){{const o={{v:k}};tl.to(o,{{v:k+1,duration:.3,onUpdate:()=>{{pc.textContent=Math.round(o.v)}}}},t+.25)}}}}}});
}})();"""
    return h, js

T.update({"tokgroups": tokgroups, "donut": donut, "line": line, "stack": stack, "chat": chat})
CSS += """
.tg{position:absolute;left:110px;right:110px;top:300px;display:flex;flex-direction:column;gap:9px}
.tgr{position:relative;display:flex;align-items:center;gap:30px;border:2px solid #1f2d4d;border-radius:20px;background:#0c1426cc;padding:4px 26px;height:86px;box-sizing:border-box}
.tgw{flex:0 0 420px;font:800 40px BVP,sans-serif;white-space:nowrap;overflow:hidden}.tgc{flex:1;display:flex;gap:14px;flex-wrap:nowrap;justify-content:center}.tgn{font:900 60px BVP,sans-serif;width:90px;text-align:right}
.chip.sm{padding:2px 16px;min-width:70px}.chip.sm b{font-size:36px;line-height:1.05}.chip.sm i{font-size:32px;line-height:1.05;margin-top:0}
.dn{position:absolute;left:170px;top:230px;width:600px;height:600px}.dn-c{position:absolute;left:170px;top:230px;width:600px;height:600px;display:flex;flex-direction:column;align-items:center;justify-content:center}
.dn-c b{font:900 110px BVP,sans-serif}.dn-c span{font:700 34px BVP,sans-serif;color:#9aa8c4}
.lg{position:absolute;left:880px;right:110px;top:300px;height:370px;display:flex;flex-direction:column;justify-content:center;gap:30px}.lgi{display:flex;align-items:center;gap:24px;font:700 46px BVP,sans-serif}
.lgi i{width:36px;height:36px;border-radius:10px;display:block;flex:0 0 36px}.lgi span{flex:1}.lgi b{font:900 56px BVP,sans-serif}
.dn-cap{position:absolute;left:880px;right:110px;top:690px;font:800 40px/1.3 BVP,sans-serif;color:#facc15}
.ln-svg{position:absolute;inset:0;width:1920px;height:1080px}.ax{font:700 36px PlexMono,monospace;fill:#9aa8c4}.lab{font:800 38px BVP,sans-serif}
.ch-lab em.chs{display:block;font:600 32px/1.2 BVP,sans-serif;font-style:normal;color:#b8c3d9;margin-top:4px}
.lgd{position:absolute;right:250px;top:236px;display:flex;gap:44px;font:800 36px BVP,sans-serif;color:#e6edf7}.lgd span{display:flex;align-items:center;gap:14px}.lgd i{width:44px;height:10px;border-radius:5px;display:block}
.ax-x{position:absolute;left:260px;right:280px;top:822px;text-align:center;font:700 34px BVP,sans-serif;color:#9aa8c4}.ax-y{position:absolute;left:-200px;top:520px;width:600px;text-align:center;transform:rotate(-90deg);font:700 34px BVP,sans-serif;color:#9aa8c4}
.st-leg{position:absolute;left:150px;right:150px;top:560px;text-align:center}.st-total{position:absolute;right:150px;top:160px;font:700 36px BVP,sans-serif;color:#9aa8c4}.st-total b{color:#22d3ee;font-size:52px}
.st-bar{position:absolute;left:150px;width:1620px;top:330px;height:170px;border-radius:24px;background:#141e36}
.st-p{position:absolute;top:0;height:170px;border-radius:24px;display:flex;align-items:center;justify-content:center;font:900 64px BVP,sans-serif;color:#f4f7fb}
.st-l{position:relative;display:inline-flex;align-items:center;gap:14px;margin:0 30px;font:800 40px/1.2 BVP,sans-serif}.st-l i{width:30px;height:30px;border-radius:8px;display:block}
.st-eq{position:absolute;left:0;right:0;top:680px;text-align:center;font:900 80px PlexMono,monospace;color:#facc15;text-shadow:0 0 40px #facc1544}
.app.solo{left:260px!important;width:1400px!important}.app.solo .msg span{max-width:900px}.app{position:absolute;left:110px;top:250px;width:1080px;height:610px;border:3px solid #2a3654;border-radius:22px;background:#171717;display:flex;overflow:hidden}
.side{width:260px;background:#0f0f0f;padding:20px 16px;display:flex;flex-direction:column;gap:10px}.nb{font:700 32px BVP,sans-serif;color:#e6edf7;border:2px solid #333;border-radius:12px;padding:10px 14px}
.hist{font:600 32px BVP,sans-serif;color:#9aa0a6;padding:8px 12px;border-radius:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.hist.on{background:#262626;color:#e6edf7}
.main{flex:1;display:flex;flex-direction:column}.top{height:64px;display:flex;align-items:center;padding:0 26px;font:700 32px BVP,sans-serif;color:#9aa0a6;border-bottom:1px solid #262626}
.thread{flex:1;padding:20px 40px;display:flex;flex-direction:column;justify-content:flex-end;gap:18px;overflow:hidden}
.msg{display:flex}.msg span{font:500 34px/1.35 BVP,sans-serif;max-width:640px;text-wrap:balance}.msg.user{justify-content:flex-end}.msg.user span{background:#2f2f2f;border-radius:24px;padding:12px 22px}
.msg.ai span{color:#ececec;padding:4px 0}.msg.note span{color:#facc15;font-weight:700}
.comp{margin:0 40px 26px;border:2px solid #3a3a3a;border-radius:28px;height:70px;display:flex;align-items:center;justify-content:space-between;padding:0 14px 0 28px;font:500 32px BVP,sans-serif;color:#8e8e8e;background:#212121}
.comp b{width:46px;height:46px;border-radius:50%;background:#e6edf7;color:#171717;display:flex;align-items:center;justify-content:center;font-size:28px}
.pay{position:absolute;left:1230px;right:110px;top:250px;height:610px;border:3px dashed #facc15;border-radius:22px;background:#0c1426;padding:24px}
.pt{display:flex;align-items:center;gap:12px;font:800 36px BVP,sans-serif;color:#facc15}.pl2{position:absolute;left:24px;right:24px;top:90px;bottom:110px;display:flex;flex-direction:column;justify-content:space-evenly}
.pi{font:600 34px BVP,sans-serif;border-left:6px solid #22d3ee;background:#22d3ee14;padding:8px 14px;border-radius:6px;white-space:nowrap;overflow:hidden}.pi.ai{border-color:#4ade80;background:#4ade8014}
.pn{position:absolute;left:24px;right:24px;bottom:22px;font:700 34px BVP,sans-serif;color:#9aa8c4}.pc{font:900 64px BVP,sans-serif;color:#facc15}
"""
