#!/usr/bin/env python3
"""HyperFrames hero scenes for render_long (opt-in A/B; production path untouched).
Usage: python3 hf_scenes/build.py long/<slug>.<lang>.json OUTDIR     -> OUTDIR/index.html + manifest.json
Only scene types title / flow / points are built (the "hero" set). All hero scenes of one script go into ONE
composition (one Chrome start-up, one render); extract.py then cuts it into per-scene frames for render_long.py.
Same palette as render.py neon theme; layout mirrors render_long.py (1920x1080, 24 fps, ANIM = 1.6 s animation + 0.4 s settle)."""
import html, json, os, shutil, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import render_long as RL

HERO = ("title", "flow", "points")
ANIM, SLOT, FPS = RL.ANIM, 2.0, RL.FPS
COL = ["#22d3ee", "#facc15", "#4ade80", "#fb923c"]
e = html.escape

def _title(sc):
    t = f'<div class="t">{e(sc["title"])}</div>' if sc.get("title") else ""
    return t

def scene_html(i, sc):
    v = sc["v"]; b = ""
    if v == "title":
        for k, ln in enumerate(sc["lines"]): b += f'<div class="big {"w" if k == 0 else "y"}" style="top:{290 + k * 150}px;font-size:{120 if k == 0 else 104}px">{e(ln)}</div>'
        if sc.get("tag"): b += f'<div class="tag" style="top:{290 + len(sc["lines"]) * 150 + 40}px">{e(sc["tag"])}</div>'
        b += '<div class="rib">' + "".join(f'<i style="border-color:{COL[n % 4]};background:{COL[n % 4]}33"></i>' for n in range(20)) + "</div>"
    elif v == "flow":
        b += _title(sc); n = len(sc["nodes"]); gap = 120; bw = (1920 - 180 - gap * (n - 1)) / n
        for k, t in enumerate(sc["nodes"]):
            b += f'<div class="node" style="left:{90 + k * (bw + gap):.0f}px;width:{bw:.0f}px;border-color:{COL[k % 4]};background:{COL[k % 4]}22"><span>{e(t)}</span></div>'
            if k < n - 1: b += f'<div class="arr" style="left:{90 + k * (bw + gap) + bw + 22:.0f}px"></div>'
        if sc.get("caption"): b += f'<div class="cap">{e(sc["caption"])}</div>'
    elif v == "points":
        b += _title(sc)
        for k, it in enumerate(sc["items"]): b += f'<div class="row" style="border-color:{COL[k % 4]};background:{COL[k % 4]}22"><b style="border-color:{COL[k % 4]};color:{COL[k % 4]}">{k + 1}</b><span>{e(it)}</span></div>'
    return f'<div class="slot clip" id="s{i}" data-start="{i * SLOT}" data-duration="{SLOT}" data-track-index="0">{b}</div>'

CSS = """
html,body{margin:0;background:#0a0e1a}
#stage{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:Inter,"Helvetica Neue",Arial,sans-serif;color:#e6edf7;
 background:radial-gradient(ellipse 60% 50% at 50% 35%,#0e283e 0%,transparent 70%),radial-gradient(ellipse 40% 45% at 85% 85%,#221438 0%,transparent 70%),#0a0e1a}
#stage:before{content:"";position:absolute;inset:0;background-image:linear-gradient(#121a2e 2px,transparent 2px),linear-gradient(90deg,#121a2e 2px,transparent 2px);background-size:60px 60px}
.slot{position:absolute;inset:0}
.big{position:absolute;left:0;right:0;text-align:center;font-weight:900;line-height:1.05;padding:0 130px}.w{color:#e6edf7}.y{color:#facc15}
.tag{position:absolute;left:0;right:0;text-align:center;font:700 40px PlexMono,monospace;color:#22d3ee;letter-spacing:3px}
.rib{position:absolute;left:110px;top:770px;display:flex;gap:16px}.rib i{width:70px;height:30px;border:2px solid;border-radius:8px;display:block}
.t{position:absolute;left:0;right:0;top:140px;text-align:center;font-weight:900;font-size:60px;color:#facc15}
.node{position:absolute;top:300px;height:240px;border:3px solid;border-radius:22px;box-sizing:border-box;display:flex;align-items:center;justify-content:center;text-align:center;padding:20px;font-weight:800;font-size:44px;line-height:1.15}
.arr{position:absolute;top:412px;width:56px;height:5px;background:#5a6987;border-radius:3px}
.arr:after{content:"";position:absolute;right:-26px;top:-14px;border-left:26px solid #5a6987;border-top:16px solid transparent;border-bottom:16px solid transparent}
.cap{position:absolute;left:150px;right:150px;top:640px;text-align:center;font-weight:800;font-size:44px;line-height:1.3;color:#facc15}
.row{position:absolute;left:150px;right:150px;display:flex;align-items:center;gap:40px;border:3px solid;border-radius:18px;padding:20px 40px;font-weight:700;font-size:44px;line-height:1.25;box-sizing:border-box}
.row b{flex:0 0 52px;height:52px;border:3px solid;border-radius:50%;display:flex;align-items:center;justify-content:center;font:700 32px PlexMono,monospace}
"""

JS = """
const D=%s, COL=%s; const tl=gsap.timeline({paused:true});
D.forEach((d,i)=>{const t0=i*%s, s='#s'+i, A=%s/3;
  const $=q=>document.querySelectorAll(s+' '+q);
  if(d.v==='title'){ $('.big').forEach((el,k)=>tl.fromTo(el,{y:70,autoAlpha:0,scale:.94},{y:0,autoAlpha:1,scale:1,duration:A,ease:'back.out(1.5)'},t0+k*.22));
    $('.tag').forEach(el=>tl.fromTo(el,{autoAlpha:0,y:20},{autoAlpha:1,y:0,duration:A},t0+.7));
    $('.rib i').forEach((el,k)=>tl.fromTo(el,{autoAlpha:0,scaleY:.2},{autoAlpha:1,scaleY:1,duration:.35,ease:'power2.out'},t0+.8+k*.025)); }
  else if(d.v==='flow'){ $('.t').forEach(el=>tl.fromTo(el,{autoAlpha:0,y:-30},{autoAlpha:1,y:0,duration:A},t0));
    $('.node').forEach((el,k)=>tl.fromTo(el,{autoAlpha:0,y:50,scale:.9},{autoAlpha:1,y:0,scale:1,duration:A,ease:'back.out(1.4)'},t0+.15+k*.28));
    $('.arr').forEach((el,k)=>tl.fromTo(el,{autoAlpha:0,scaleX:0,transformOrigin:'left'},{autoAlpha:1,scaleX:1,duration:.3,ease:'power2.out'},t0+.4+k*.28));
    $('.cap').forEach(el=>tl.fromTo(el,{autoAlpha:0,y:20},{autoAlpha:1,y:0,duration:A},t0+1.0)); }
  else if(d.v==='points'){ $('.t').forEach(el=>tl.fromTo(el,{autoAlpha:0,y:-30},{autoAlpha:1,y:0,duration:A},t0));
    $('.row').forEach((el,k)=>tl.fromTo(el,{autoAlpha:0,x:-120},{autoAlpha:1,x:0,duration:A,ease:'power3.out'},t0+.15+k*.35)); }
});
window.__timelines=window.__timelines||{}; window.__timelines.hero=tl;
"""

def main():
    src, out = sys.argv[1], sys.argv[2]; S = json.load(open(src)); items = RL.flatten(S)
    sel = [(i, sc) for i, sc in enumerate(items) if sc["v"] in HERO]
    os.makedirs(os.path.join(out, "assets", "fonts"), exist_ok=True)
    shutil.copy(os.path.join(os.path.dirname(RL.__file__), "assets", "fonts", "IBMPlexMono-Bold.ttf"), os.path.join(out, "assets", "fonts"))
    # row/node vertical placement mirrors render_long (points: y=270, h = 40 + 54*lines; one line @1400px assumed, 2 lines when long)
    body = ""; y_rows = []
    for n, (i, sc) in enumerate(sel):
        h = scene_html(n, sc)
        if sc["v"] == "points":
            y = 270; parts = h.split('<div class="row"')
            h = parts[0]
            for it, part in zip(sc["items"], parts[1:]):
                lines = 1 if len(it) < 62 else 2; hh = 40 + 54 * lines
                h += f'<div class="row" style="top:{y}px;min-height:{hh}px"' + part; y += hh + 24
        body += h
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>@font-face{{font-family:"PlexMono";src:url("assets/fonts/IBMPlexMono-Bold.ttf");font-weight:700}}{CSS}</style></head><body>
<div id="stage" data-composition-id="hero" data-start="0" data-duration="{len(sel) * SLOT}" data-width="1920" data-height="1080">{body}
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>{JS % (json.dumps([{"v": sc["v"]} for _, sc in sel]), json.dumps(COL), SLOT, ANIM)}</script></div></body></html>"""
    open(os.path.join(out, "index.html"), "w").write(page)
    json.dump({"slot": SLOT, "fps": FPS, "anim": ANIM, "scenes": [i for i, _ in sel]}, open(os.path.join(out, "manifest.json"), "w"))
    print(f"hf_scenes: {len(sel)} hero scenes of {len(items)} -> {out}/index.html ({len(sel) * SLOT:.0f}s composition)")

if __name__ == "__main__": main()
