#!/usr/bin/env python3
"""HyperFrames scenes for render_long (opt-in A/B via HF_FRAMES / workflow input hf=true; production PIL path untouched).
Usage: python3 hf_scenes/build.py long/<slug>.<lang>.json OUTDIR   -> OUTDIR/index.html + manifest.json
ALL scene types (title, stat, flow, points, compare, meter, quote, chapter) + the HUD are drawn here in ONE composition
(one Chrome start-up, one render); extract.py cuts it per scene. PIL still draws subtitles + progress bar on top.
Canvas 1920x1080 @24 fps; content lives in y 130..880 (PIL subtitle zone 900..1040 and HUD <110 stay clear).
Text is NFC-normalised and set in bundled Be Vietnam Pro (Vietnamese/German/French/Portuguese diacritics shape correctly in Chrome)."""
import html, json, os, shutil, sys, unicodedata
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import render_long as RL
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

def body(sc):
    v = sc["v"]; b = ""
    if v == "title":
        for k, ln in enumerate(sc["lines"]): b += f'<div class="big a-big {"w" if k == 0 else "y"}" style="top:{310 + k * 160}px;font-size:{136 if k == 0 else 120}px">{e(ln)}</div>'
        if sc.get("tag"): b += f'<div class="tag a-tag" style="top:{310 + len(sc["lines"]) * 160 + 35}px">{e(sc["tag"])}</div>'
        for top in (190, 780): b += f'<div class="rib" style="top:{top}px">' + "".join(f'<i class="a-rib" style="border-color:{COL[n % 4]};background:{COL[n % 4]}44"></i>' for n in range(20)) + "</div>"
    elif v == "chapter":
        col = COL[sc["idx"] % 4]
        tl_ = sc.get("_titles") or []   # roadmap diagram: every chapter as a node, done / now / next
        b += '<div class="rmap">' + "".join(f'<div class="rnode a-row{" now" if k == sc["idx"] else (" done" if k < sc["idx"] else "")}" style="--c:{COL[k % 4]}"><b>{k + 1}</b><span>{e(t_)}</span></div>' for k, t_ in enumerate(tl_)) + '</div>'
        b += f'<div class="chk a-tag" style="color:{col}">{e(sc.get("kicker", "CHAPTER"))} {sc["idx"] + 1} / {sc["n"]}</div>'
        b += f'<div class="cht a-big" style="font-size:{fs(sc["title"], [(22, 120), (38, 100), (60, 84), (999, 70)])}px">{e(sc["title"])}</div><div class="dots">'
        b += "".join(f'<i class="a-rib" style="background:{COL[i % 4]};opacity:{1 if i <= sc["idx"] else .18}"></i>' for i in range(sc["n"])) + "</div>"
    elif v == "quote":
        txt = sc["text"]; size = fs(txt, [(34, 112), (60, 98), (100, 84), (150, 72), (999, 60)])
        b += f'<div class="qcard a-card"><div class="qtag a-tag">{e(sc.get("tag", "KEY IDEA"))}</div><div class="qm">“</div><div class="qt a-big" style="font-size:{size}px">{e(txt)}</div></div>'
    elif v == "stat":
        val = sc["value"]; size = fs(val, [(8, 260), (14, 200), (22, 150), (34, 112), (999, 88)])
        b += title_of(sc) + f'<div class="scard a-card"><div class="live">● LIVE</div><div class="sval a-big" style="font-size:{size}px">{e(val)}</div></div>'
        b += f'<div class="slab a-tag">{e(sc["label"])}</div>'
        if sc.get("src"): b += f'<div class="ssrc a-tag">{e(sc["src"].replace("https://", "").split("/")[0])}</div>'
    elif v == "flow":
        b += title_of(sc); n = len(sc["nodes"]); gap = 120; bw = (1920 - 240 - gap * (n - 1)) / n
        for k, t in enumerate(sc["nodes"]):
            col = COL[k % 4]
            b += f'<div class="node a-node" style="left:{120 + k * (bw + gap):.0f}px;width:{bw:.0f}px;border-color:{col};background:linear-gradient(160deg,{col}33,#0c1426 70%)"><em style="background:{col}">{k + 1}</em><span style="font-size:{fs(t, [(14, 54), (30, 46), (999, 38)])}px">{e(t)}</span></div>'
            if k < n - 1: b += f'<div class="arr a-arr" style="left:{120 + k * (bw + gap) + bw + 26:.0f}px;width:{gap - 52}px"></div>'
        if sc.get("caption"): b += f'<div class="cap a-tag">{e(sc["caption"])}</div>'
    elif v == "points":
        b += title_of(sc); n = len(sc["items"]); top = 150 + (100 if sc.get("title") else 0); avail = 870 - top
        pv = sc.get("_pv", 0) if 2 <= n <= 4 else 0   # layout variant (rows / grid / columns) so consecutive list scenes never look the same
        if pv == 1:      # 2 x 2 grid (3 items: 2 + 1 centred)
            cw, chh, gx, gy = 790, (avail - 40) / 2, 40, 40
            for k, it in enumerate(sc["items"]):
                col = COL[k % 4]; r_, c_ = divmod(k, 2); x = 150 + c_ * (cw + gx) if not (n == 3 and k == 2) else (1920 - cw) / 2
                b += (f'<div class="gcell a-row" style="left:{x:.0f}px;top:{top + r_ * (chh + gy):.0f}px;width:{cw}px;height:{chh:.0f}px;border-color:{col};background:linear-gradient(160deg,{col}2e,#0c1426 65%)">'
                      f'<b style="background:{col}">{k + 1}</b><span style="font-size:{fs(it, [(26, 54), (44, 48), (999, 42)])}px">{e(it)}</span></div>')
        elif pv == 2:    # side-by-side columns, big numeral on top
            gx = 36; cw = (1620 - gx * (n - 1)) / n
            for k, it in enumerate(sc["items"]):
                col = COL[k % 4]
                b += (f'<div class="pcol a-row" style="left:{150 + k * (cw + gx):.0f}px;top:{top + 10}px;width:{cw:.0f}px;height:{avail - 30}px;border-color:{col};background:linear-gradient(180deg,{col}30,#0c1426 60%)">'
                      f'<b style="color:{col}">{k + 1}</b><span style="font-size:{fs(it, [(24, 52), (40, 46), (999, 44)])}px">{e(it)}</span></div>')
        else:
            gap = 26; rh = min(170, (avail - gap * (n - 1)) / n); size = 50 if rh > 120 else 44
            for k, it in enumerate(sc["items"]):
                col = COL[k % 4]
                b += f'<div class="row a-row" style="top:{top + k * (rh + gap):.0f}px;height:{rh:.0f}px;border-color:{col};background:linear-gradient(90deg,{col}2a,#0c1426 60%)"><b style="background:{col}">{k + 1}</b><span style="font-size:{size}px">{e(it)}</span></div>'
    elif v == "compare":
        b += title_of(sc)
        for k, side in enumerate(("left", "right")):
            sd = sc[side]; bad = k == 0 and sc.get("bad_left"); col = "#f85050" if bad else (COL[0] if k == 0 else COL[2]); mark = "✕" if bad else "✓"
            its = "".join(f'<li class="a-li"><u style="color:{col}">{mark}</u><span>{e(i)}</span></li>' for i in sd["items"])
            b += f'<div class="cmp a-card" style="left:{120 + k * 860}px;border-color:{col};background:linear-gradient(180deg,{col}22,#0c1426 45%)"><h3 style="color:{col}">{e(sd["title"])}</h3><ul>{its}</ul></div>'
        b += '<div class="vs a-card">VS</div>'
    elif v == "meter":
        col = NAMED.get(sc.get("color", "cyan"), "#22d3ee"); n = 40
        sc_ = lambda i: "#4ade80" if i < 24 else ("#facc15" if i < 34 else "#f85050")
        segs = "".join(f'<i class="a-seg" data-on="{1 if (i + 1) * 100 / n <= sc["pct"] + 1.3 else 0}" data-c="{sc_(i)}" style="border-color:{X.dark(sc_(i), .8)}"></i>' for i in range(n))
        lab = sc["label"]; lab = lab[0] + lab[1:].lower() if lab.isupper() else lab
        b += f'<div class="mlab a-t" style="color:{col}">{e(lab)}</div><div class="mpan a-card" style="border-color:{col}"><div class="segs">{segs}</div>'
        b += f'<div class="mpct" style="color:{col}" data-pct="{sc["pct"]}">0%</div></div>'
        if sc.get("caption"): b += f'<div class="cap a-tag" style="top:660px">{e(sc["caption"])}</div>'
    return b

CSS = """
html,body{margin:0;background:#0a0e1a}
#stage{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:BVP,sans-serif;color:#e6edf7;
 background:radial-gradient(ellipse 60% 50% at 50% 35%,#0e283e 0%,transparent 70%),radial-gradient(ellipse 40% 45% at 85% 85%,#221438 0%,transparent 70%),#0a0e1a}
#stage:before{content:"";position:absolute;inset:0;background-image:linear-gradient(#121a2e 2px,transparent 2px),linear-gradient(90deg,#121a2e 2px,transparent 2px);background-size:60px 60px}
.slot{position:absolute;inset:0}
.hud{position:absolute;left:90px;right:90px;top:26px;display:flex;justify-content:space-between;align-items:baseline;font:800 30px BVP,sans-serif;letter-spacing:1px}
.hs{color:#facc15;opacity:.85}.hch{color:#22d3ee;max-width:1100px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-family:BVP,sans-serif;font-weight:700;font-size:28px}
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
.rnode{flex:1;display:flex;flex-direction:column;align-items:center;gap:12px;padding:18px 12px 20px;border-radius:20px;border:3px solid #1f2d4d;background:#0b1122}.rnode>*{opacity:.55}
.rnode b{width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:900 36px BVP,sans-serif;color:#0b1122;background:#5a6987}
.rnode span{font:700 30px/1.15 BVP,sans-serif;color:#9aa8c4;text-align:center;text-wrap:balance}
.rnode.done>*{opacity:.85}.rnode.done b{background:var(--c)}
.rnode.now>*{opacity:1}.rnode.now{border-color:var(--c);box-shadow:0 0 40px color-mix(in srgb,var(--c) 35%,transparent)}.rnode.now b{background:var(--c)}.rnode.now span{color:#e6edf7}.dots i{width:60px;height:40px;border-radius:14px;display:block}
.qcard{position:absolute;left:170px;right:170px;top:230px;height:580px;border:4px solid #facc15;border-radius:34px;background:linear-gradient(160deg,#facc1522,#0c1426 55%);box-shadow:0 0 60px #facc1522}
.qtag{position:absolute;left:60px;top:40px;font:800 36px BVP,sans-serif;color:#4ade80;letter-spacing:2px}
.qm{position:absolute;left:56px;top:70px;font:900 260px/1 BVP,serif;color:#facc15;opacity:.25}
.qt{position:absolute;left:110px;right:110px;top:150px;bottom:40px;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:700;line-height:1.28}
.scard{position:absolute;left:260px;right:260px;top:230px;height:400px;border:4px solid #22d3ee;border-radius:34px;background:linear-gradient(160deg,#22d3ee22,#0c1426 60%);box-shadow:0 0 60px #22d3ee22}
.live{position:absolute;left:40px;top:30px;font:700 36px PlexMono,monospace;color:#4ade80}
.sval{position:absolute;left:30px;right:30px;top:0;bottom:0;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:900;color:#22d3ee;line-height:1.05;white-space:normal}
.slab{position:absolute;left:0;right:0;margin:0 auto;max-width:1100px;text-align:center;top:670px;font:700 46px BVP,sans-serif;color:#facc15;line-height:1.25}
.ssrc{position:absolute;left:0;right:0;top:820px;text-align:center;font:600 32px BVP,sans-serif;color:#9aa8c4}
.node{position:absolute;top:330px;height:280px;border:3px solid;border-radius:26px;box-sizing:border-box;display:flex;align-items:center;justify-content:center;text-align:center;padding:30px 24px 20px;font-weight:700;line-height:1.22}
.node em{position:absolute;left:22px;top:-24px;font:700 34px PlexMono,monospace;font-style:normal;color:#0a0e1a;border-radius:12px;padding:4px 16px}
.arr{position:absolute;top:467px;height:6px;background:#5a6987;border-radius:3px}
.arr:after{content:"";position:absolute;right:-24px;top:-13px;border-left:26px solid #5a6987;border-top:16px solid transparent;border-bottom:16px solid transparent}
.cap{position:absolute;left:0;right:0;margin:0 auto;max-width:1100px;top:680px;text-align:center;font-weight:700;font-size:46px;line-height:1.3;color:#facc15;font-family:BVP,sans-serif;letter-spacing:0}
.row{position:absolute;left:150px;right:150px;display:flex;align-items:center;gap:44px;border:3px solid;border-radius:22px;padding:0 50px;font-weight:700;line-height:1.2;box-sizing:border-box}
.row span{flex:1;text-align:center;padding-right:120px}
.gcell{position:absolute;border:3px solid;border-radius:26px;box-sizing:border-box;display:flex;align-items:center;justify-content:center;text-align:center;padding:30px 90px;font-weight:700;line-height:1.25}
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
.mlab{position:absolute;left:0;right:0;top:190px;text-align:center;font:800 76px BVP,sans-serif}
.mpan{position:absolute;left:160px;right:160px;top:360px;height:240px;border:4px solid;border-radius:32px;background:#0c1426}
.segs{position:absolute;left:40px;right:330px;top:71px;height:90px;display:flex;gap:8px}.segs i{flex:1;border-radius:6px;display:block;border:3px solid;box-sizing:border-box;background:transparent}
.mpct{position:absolute;right:30px;width:290px;top:0;bottom:0;display:flex;align-items:center;justify-content:center;font:900 120px BVP,sans-serif}
"""

JS = """
const D=%s; const tl=gsap.timeline({paused:true}); const A=Math.min(.25,%s/3);
D.forEach((d,i)=>{if(d.v==='expert')return;const t0=STARTS[i], s='#s'+i; const $=q=>[...document.querySelectorAll(s+' '+q)];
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
  if(d.v==='title'){tl.to($('.big'),{scale:1.1,duration:.3},t0+2.0);tl.to($('.big'),{scale:1,duration:.3},t0+4.0);}   // opening beat: no still > 3.5 s; every element in by ~0.6 s: QC samples at arbitrary times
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
    cap = f'<div class="cap a-tag" style="top:auto;bottom:208px;font-size:40px;text-wrap:balance">{e(sc["caption"])}</div>' if sc.get("caption") else ""
    js += f"tl.fromTo(s+' .kitw',{{scale:1}},{{scale:1.03,duration:{dur:.2f},ease:'none'}},{t0:.3f});"   # slow push-in: the page never sits still
    return title_of(sc) + f'<div class="kitw">{imgs}</div>' + cap, js + "})();"

def main():
    """build.py SCRIPT.json OUTDIR [--durs DURS.json]   DURS = {"durs": [...]} from render_long (HF_DURS_OUT); without it every slot is 2 s (preview)."""
    src, out = sys.argv[1], sys.argv[2]; S = json.load(open(src)); items = RL.flatten(S)
    durs = json.load(open(sys.argv[sys.argv.index("--durs") + 1]))["durs"] if "--durs" in sys.argv else [SLOT] * len(items)
    durs = [round(d * FPS) / FPS for d in durs]                     # whole frames, same as render_long's nfr
    starts = [sum(durs[:i]) for i in range(len(durs))]
    ov_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "visuals", os.path.basename(src))
    OV = json.load(open(ov_path)) if os.path.exists(ov_path) else {}
    import expert as X
    os.makedirs(os.path.join(out, "assets", "fonts"), exist_ok=True)
    for _f in ("BeVietnamPro-Medium.ttf", "BeVietnamPro-Bold.ttf", "BeVietnamPro-ExtraBold.ttf", "BeVietnamPro-Black.ttf"):   # Vietnamese-complete font (OFL), bundled: no fallback glyph mixing
        shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "fonts", _f), os.path.join(out, "assets", "fonts"))
    shutil.copy(os.path.join(os.path.dirname(RL.__file__), "assets", "fonts", "IBMPlexMono-Bold.ttf"), os.path.join(out, "assets", "fonts"))
    RL.R.VI_MODE = S.get("lang") != "en"   # same face rules as render_long.paint (kit panels/titles in PIL)
    slots, xjs, kinds, used = "", "", [], []; npv = 0
    for i, sc in enumerate(items):
        v = OV.get(str(i)); t0 = starts[i]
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
    page = f"""<!doctype html><html lang="{e(S['lang'])}"><head><meta charset="utf-8"><style>@font-face{{font-family:"BVP";src:url("assets/fonts/BeVietnamPro-Medium.ttf");font-weight:500}}@font-face{{font-family:"BVP";src:url("assets/fonts/BeVietnamPro-Bold.ttf");font-weight:600 700}}@font-face{{font-family:"BVP";src:url("assets/fonts/BeVietnamPro-ExtraBold.ttf");font-weight:800}}@font-face{{font-family:"BVP";src:url("assets/fonts/BeVietnamPro-Black.ttf");font-weight:900}}@font-face{{font-family:"PlexMono";src:url("assets/fonts/IBMPlexMono-Bold.ttf");font-weight:700}}{CSS}{X.CSS.split('/* chart */', 1)[1]}.cam{{position:absolute;inset:0;transform-origin:50% 47%}}.src{{position:absolute;left:130px;top:254px;font:600 30px BVP,sans-serif;color:#66748f}}</style></head><body>
<div id="stage" data-composition-id="hero" data-start="0" data-duration="{sum(durs):.4f}" data-width="1920" data-height="1080">{slots}
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>const STARTS={json.dumps(starts)},DURS={json.dumps(durs)};const fmt=v=>v>=1e6?(v/1e6).toFixed(v%1e6?1:0)+'M':v>=1e3?Math.round(v/1e3)+'K':Math.round(v)+'';
{JS % (json.dumps(kinds), ANIM)}
{xjs}
STARTS.forEach((t,i)=>{{tl.fromTo('#s'+i+' .cam',{{scale:1,x:0}},{{scale:1.012,x:(i%2?-6:6),duration:DURS[i],ease:'sine.inOut'}},t);
  // pacing: one gentle accent every ~2.6 s after the intro (pulse the next card/row/chip), so no frame is static > 3 s and beats stay ~23/min
  const C=[...document.querySelectorAll('#s'+i+' .cam :is(.row,.gcell,.pcol,.node,.cmp,.qcard,.scard,.mpan,.card,.chip,.tgr,.lgi,.st-p,.ch-bar,.ch-panel,.app,.pay,.win,.term,.callout,.big,.cht)')];
  if(!C.length)return; let lit=null;
  for(let k=0,tt=t+2.6;tt<t+DURS[i]-.6;k++,tt+=2.6){{const el=C[k%C.length];
    if(el.matches('.row,.gcell,.pcol,.node,.cmp,.qcard,.scard,.mpan,.ch-panel,.app,.pay,.win,.term,.tgr')){{let f=el.querySelector(':scope>.flash');if(!f){{f=document.createElement('i');f.className='flash';el.appendChild(f);}}
      if(lit&&lit!==f)tl.to(lit,{{opacity:0,duration:.2}},tt);
      if(lit===f){{tl.to(f,{{opacity:0,duration:.2}},tt);lit=null;}}else{{tl.to(f,{{opacity:.2,duration:.2}},tt);lit=f;}}}}
    else{{if(lit){{tl.to(lit,{{opacity:0,duration:.2}},tt);lit=null;}}tl.to(el,{{scale:1.035,duration:.25,ease:'power1.out',yoyo:true,repeat:1}},tt);}}}}
  if(lit)tl.to(lit,{{opacity:0,duration:.3}},t+DURS[i]-.5);}});
window.__timelines=window.__timelines||{{}}; window.__timelines.hero=tl;
const m=location.hash.match(/t=([\\d.]+)/);if(m)tl.seek(+m[1]);</script></div></body></html>"""
    open(os.path.join(out, "index.html"), "w").write(page)
    json.dump({"fps": FPS, "durs": durs, "expert": used}, open(os.path.join(out, "manifest.json"), "w"))
    print(f"hf_scenes: {len(items)} scenes ({len(used)} expert visuals: {used}) -> {out}/index.html ({sum(durs):.1f}s)")

if __name__ == "__main__": main()
