#!/usr/bin/env python3
"""Screenshots + layout check of the admin "Pipeline A-Z" page (desktop 1400 and mobile 390, vi and en) with realistic data.
Needs: pip install playwright && python -m playwright install chromium. Writes shots to $OUT (default out/admin-shots).
Fails on: console errors, horizontal page overflow on mobile, missing red alerts when the data has a stuck/failed video, the title missing."""
import datetime, re, functools, http.server, json, os, shutil, sys, tempfile, threading
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get("OUT") or os.path.join(ROOT, "out", "admin-shots")
L = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone.utc)
iso = lambda h: (now - datetime.timedelta(hours=h)).strftime("%Y-%m-%dT%H:%M:%SZ")
day = lambda k: (now + datetime.timedelta(days=k)).strftime("%Y-%m-%d")
vids = L("pipeline/data/review/videos.json")["items"]
vids[0]["pipe"] = {"state": "draft_running", "step": "draft", "run": 47607951270, "since": iso(9), "reason": "", "alert": False}   # stuck
vids[1]["pipe"] = {"state": "qc_failed", "step": "voice", "run": 47596018357, "since": iso(3), "scores": {"post": 84.2}, "reason": "POST 84.2 < 92", "alert": True}
flow = {"built_at": iso(1), "start": day(0), "span_days": 90, "langs": {}}
for i, l in enumerate(["vi", "en", "de", "fr", "es", "pt", "ja", "ko", "hi", "id", "it", "ru", "th", "tr", "ar"]):
    d = {day(k): 1 for k in range(63) if (l in ("vi", "en") and k % 7 in (0, 1, 3, 4, 5)) or (l not in ("vi", "en") and k % 21 == i % 21)}
    flow["langs"][l] = {"published": 100 + i, "days": d, "later": 0}
data = {"videos": vids, "vp": L("config/video_pipeline.json"), "plan": L("pipeline/data/schedule/plan.json"), "ap": L("config/auto_publish.json"), "wp": L("config/web_publish.json"), "flow": flow, "st": {"updated": iso(1), "limits_today": {"longs": 3}, "kinds": {"long": {"in_scope": 9, "running": 1, "passed_qc": 2, "stored": 1, "store_pending": 1, "qc_failed": 1, "blocked": 0, "scheduled": 0, "voiced_today": 1}, "short": {}}},
        "bs": {"public_bytes": 182400000, "budget_mb": 200, "files": 8200, "html_pages": 1518},
        "issues": [{"number": 412, "title": "security: secret scan failed on main", "html_url": "https://github.com/x/y/issues/412", "updated_at": iso(2)}]}
tmp = tempfile.mkdtemp(); dash = os.path.join(tmp, "dashboard"); shutil.copytree(os.path.join(ROOT, "dashboard"), dash)
today = {"sys": L("pipeline/data/metrics/system.json"), "gr": L("pipeline/data/metrics/growth.json"), "web": L("pipeline/data/metrics/web.json"), "content": L("pipeline/data/metrics/content.json"),
         "seo": {"status": "completed", "conclusion": "success", "updated_at": iso(2)}, "probes": [{"path": "/", "http": 200, "ms": 84}, {"path": "/vi/", "http": 200, "ms": 77}, {"path": "/sitemap.xml", "http": 200, "ms": 90}, {"path": "/robots.txt", "http": 200, "ms": 60}]}
open(os.path.join(dash, "config.js"), "w").write("window.__DEV=true;window.__DEV_FLOW=%s;window.__DEV_TODAY=%s;" % (json.dumps(data), json.dumps(today)))
A11Y = """(function(){var o=[],nm=function(e){return (e.getAttribute('aria-label')||e.getAttribute('title')||e.textContent||'').trim()};
 document.querySelectorAll('#view button,#view a[href],#view input,#view select').forEach(function(e){if(e.type==='hidden')return;if(!nm(e)&&!(e.labels&&e.labels.length)&&!e.getAttribute('aria-labelledby'))o.push('no name: '+e.outerHTML.slice(0,80))});
 document.querySelectorAll('#view img:not([alt])').forEach(function(e){o.push('img without alt')});
 document.querySelectorAll('#view table').forEach(function(tb){if(!tb.querySelector('th'))o.push('table without th')});
 var ids={};document.querySelectorAll('[id]').forEach(function(e){if(ids[e.id])o.push('duplicate id '+e.id);ids[e.id]=1});
 if(window.innerWidth<500)document.querySelectorAll('#view .fl-tap,#view .seg button,#view .fl-q').forEach(function(e){var r=e.getBoundingClientRect();if(r.height&&r.height<40)o.push('tap target '+Math.round(r.height)+'px: '+nm(e).slice(0,20))});
 return o.slice(0,6)})()"""
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=dash)
H.log_message = lambda *a, **k: None
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
base = "http://127.0.0.1:%d/index.html?demo=1" % srv.server_address[1]
os.makedirs(OUT, exist_ok=True); bad = []
def run():
  with sync_playwright() as pw:
      br = pw.chromium.launch()
      for lang in ("vi", "en"):
          for name, (w, h) in (("desktop", (1400, 900)), ("mobile", (390, 844))):
            for pgn, sel in (("flow", ".fl-t"), ("today", ".td-m"), ("growth", ".fl-kpis")):
              ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=1); pg = ctx.new_page(); errs = []; tag = "%s %s %s" % (pgn, lang, name)
              pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" and "favicon" not in m.text and "Failed to load resource" not in m.text else None)
              pg.add_init_script("localStorage.setItem('av2lang','%s')" % lang)
              pg.goto(base + "#" + pgn)
              # the app code is loaded only after a real sign-in; the test loads it directly in demo mode (config.js sets __DEV, no Firebase)
              pg.evaluate("new Promise(function(ok,no){var s=document.createElement('script');s.src='js/app/main.js';s.onload=ok;s.onerror=no;document.body.appendChild(s)})"); pg.evaluate("document.getElementById('gate').style.display='none';document.body.classList.add('authed')")
              try: pg.wait_for_selector(sel, timeout=15000)
              except Exception: bad.append("%s: page did not render; errors=%s body=%s" % (tag, errs[:3], pg.inner_text("body")[:300])); pg.screenshot(path=os.path.join(OUT, "fail-%s-%s-%s.png" % (pgn, name, lang))); ctx.close(); continue
              pg.wait_for_timeout(300)
              if pg.evaluate("window.LANG") != lang: pg.evaluate("window.setLang&&window.setLang('%s')" % lang); pg.wait_for_timeout(300)
              txt = pg.inner_text("#view")
              if re.search(r"\b(fl|td|gr)_[a-z0-9_]+", txt): bad.append("%s: untranslated key" % tag)
              if pgn != "growth" and not pg.query_selector(".alert.bad"): bad.append("%s: no red alert for stuck/failed video" % tag)
              ov = pg.evaluate("document.documentElement.scrollWidth-window.innerWidth")
              if ov > 1: bad.append("%s: page overflows horizontally by %dpx" % (tag, ov))
              for a in pg.evaluate(A11Y): bad.append("%s: a11y %s" % (tag, a))
              if errs: bad.append("%s: console errors %s" % (tag, errs[:3]))
              pg.screenshot(path=os.path.join(OUT, "%s-%s-%s.png" % (pgn, name, lang)), full_page=True); ctx.close()
      br.close()
try: run()
except Exception as e: bad.append("exception: %r" % (e,))
srv.shutdown(); shutil.rmtree(tmp, ignore_errors=True)
if bad:
    for b in bad: print("::error title=admin-shots::" + b.replace("\n", " ")[:900])   # annotations are readable without a log download
    sys.exit(1)
print("admin shots OK ->", OUT)
