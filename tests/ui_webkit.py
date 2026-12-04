#!/usr/bin/env python3
"""Safari-engine (WebKit) checks on CI: the live "Listen" player on vi/en/ar guides (desktop + iPhone) and the
/admin "Upgrade advisor" (bundled demo dashboard, WebKit + Chromium). Screenshots + results.json -> out/ui-webkit/.
  python3 tests/ui_webkit.py [--base https://aistepguide.com] [--dash out/dash.html]"""
import argparse, json, os, sys, time
from playwright.sync_api import sync_playwright

PAGES = [("vi", "/vi/guides/ai-agent-la-gi/"), ("vi2", "/vi/guides/cach-viet-prompt-chatgpt-gemini-claude/"), ("en2", "/guides/ai-hallucinations-explained/"), ("en", "/guides/ai-agents-explained/"), ("ar", "/ar/guides/wukala-al-dhaka-al-istinai/")]
STATE = """() => { const a = window.ASG_LISTEN_AUDIO, v = document.querySelector('.ls-voice'), b = document.querySelector('[data-listen-btn]');
  return { button: !!b && !b.hidden, disabled: !!b && b.disabled, bar: !!document.querySelector('.ls-bar:not([hidden])'),
    voice: v && v.value, options: v ? [...v.options].map(o => o.textContent).slice(0, 4) : [],
    t: a ? +a.currentTime.toFixed(2) : null, paused: a ? a.paused : null, err: a && a.error ? a.error.code : null, ready: a ? a.readyState : null,
    speaking: !!(window.speechSynthesis && speechSynthesis.speaking), ss: 'speechSynthesis' in window,
    cur: (document.querySelector('.ls-cur') || {}).textContent ? document.querySelector('.ls-cur').textContent.trim().slice(0, 70) : null,
    left: (document.querySelector('.ls-left') || {}).textContent || null,
    overflow: document.documentElement.scrollWidth > innerWidth + 1 } }"""


def listen(pw, base, out, res):
    for eng, dev in (("webkit", "desktop"), ("webkit", "iphone"), ("chromium", "android")):
        br = getattr(pw, eng).launch()
        ctx = br.new_context(**(pw.devices["iPhone 13"] if dev == "iphone" else pw.devices["Pixel 7"] if dev == "android" else {"viewport": {"width": 1280, "height": 800}}))
        for lang, path in PAGES:
            p = ctx.new_page(); errs = []
            p.on("pageerror", lambda e: errs.append(str(e)[:200]))
            p.on("console", lambda m: m.type == "error" and errs.append(m.text[:200]))
            r = {"engine": eng, "device": dev, "lang": lang, "url": base + path}
            try:
                p.goto(base + path, wait_until="networkidle", timeout=45000); p.wait_for_timeout(1500)
                r["before"] = p.evaluate(STATE)
                btn = p.locator("[data-listen-btn]")
                if btn.is_visible() and btn.is_enabled():
                    t0 = time.time(); btn.click()
                    for _ in range(100):     # first-play latency: click -> audio clock moving (site voice) / speaking (Web Speech)
                        st = p.evaluate(STATE)
                        if (st["t"] or 0) > 0 or st["speaking"]: r["first_play_ms"] = round((time.time() - t0) * 1000); break
                        p.wait_for_timeout(100)
                    p.wait_for_timeout(5000); r["t1"] = p.evaluate(STATE)
                    if r["t1"]["voice"] == "ag":   # seek to 60 % (HTTP Range through the release redirect)
                        tgt = p.evaluate("() => { const a = window.ASG_LISTEN_AUDIO; const x = Math.floor(a.duration * 0.6); a.currentTime = x; return x }")
                        p.wait_for_timeout(2500); sk = p.evaluate(STATE); r["seek"] = {"target": tgt, "t": sk["t"], "paused": sk["paused"], "ok": (sk["t"] or 0) >= tgt and not sk["paused"]}
                        p.screenshot(path=os.path.join(out, "listen-%s-%s-seek.png" % (lang, dev)))
                    if r["t1"]["voice"] == "ag":   # "listen again from the start": button, R key, and play after the end
                        again = {}
                        for how in ("button", "key", "ended"):
                            if how == "ended":
                                p.evaluate("() => { const a = window.ASG_LISTEN_AUDIO; a.currentTime = a.duration - 1 }"); p.wait_for_timeout(4000); p.locator('[data-a="pp"]').click()
                            else:
                                p.evaluate("() => { window.ASG_LISTEN_AUDIO.currentTime = 60 }"); p.wait_for_timeout(1500)
                                p.keyboard.press("r") if how == "key" else p.locator('[data-a="restart"]').click()
                            p.wait_for_timeout(2500); s = p.evaluate(STATE); again[how] = bool(0 < (s["t"] or 0) < 15 and not s["paused"])
                        r["restart"] = again
                    r["pre"] = p.evaluate(STATE); p.keyboard.press("l"); p.wait_for_timeout(2500); r["t2"] = p.evaluate(STATE)
                    a, b = r["t1"], r["t2"]
                    r["playing"] = bool((a["t"] or 0) > 0.5 and not a["paused"]) if a["voice"] == "ag" else a["speaking"]
                    a = r["pre"]   # "advanced" is measured from just before L: the restart checks rewind below t1
                    r["advanced"] = (b["t"] or 0) > (a["t"] or 0) if a["voice"] == "ag" else b["cur"] != a["cur"]
                else:
                    r["note"] = "button hidden/disabled (no Web Speech voice for this language in this WebKit build)"
                shot = os.path.join(out, "listen-%s-%s.png" % (lang, dev)); p.screenshot(path=shot); r["shot"] = os.path.basename(shot)
            except Exception as e:
                r["error"] = repr(e)[:300]
            r["errors"] = errs[:5]; res.append(r); p.close()
        br.close()


def dash(pw, path, out, res):
    url = "file://" + os.path.abspath(path) + "?demo=1#quota"
    for eng in ("webkit", "chromium"):
        br = getattr(pw, eng).launch()
        for dev, vp in (("desktop", {"width": 1280, "height": 900}), ("mobile", {"width": 375, "height": 812})):
            for theme in ("dark", "light"):
                ctx = br.new_context(viewport=vp, color_scheme=theme); ctx.add_init_script("try{localStorage.setItem('theme','%s')}catch(e){}" % theme); p = ctx.new_page(); errs = []
                p.on("pageerror", lambda e: "build-stats" in str(e) or errs.append(str(e)[:200]))
                r = {"engine": eng, "device": dev, "theme": theme, "page": "admin#quota"}
                try:
                    p.goto(url, timeout=30000); p.wait_for_timeout(2500)
                    p.evaluate("() => { window.go && go('quota') }"); p.wait_for_timeout(1200)
                    r["cards"] = p.locator(".cap-svc").count()
                    r["overflow"] = p.evaluate("() => document.documentElement.scrollWidth > innerWidth + 1")
                    if r["cards"]:
                        p.locator(".cap-svc [data-cap-check]").first.click(); p.wait_for_timeout(1500)
                    shot = os.path.join(out, "advisor-%s-%s-%s.png" % (eng, dev, theme)); p.screenshot(path=shot, full_page=dev == "desktop"); r["shot"] = os.path.basename(shot)
                except Exception as e:
                    r["error"] = repr(e)[:300]
                r["errors"] = errs[:5]; res.append(r); ctx.close()
        br.close()


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--base", default="https://aistepguide.com"); ap.add_argument("--dash", default=""); ap.add_argument("--out", default="out/ui-webkit"); ap.add_argument("--pages", default="", help="override: name:/path/,name:/path/")
    a_ = ap.parse_known_args()[0]
    if a_.pages: PAGES[:] = [tuple(x.split(":", 1)) for x in a_.pages.split(",") if ":" in x]
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True); res = []
    with sync_playwright() as pw:
        listen(pw, a.base, a.out, res)
        if a.dash: dash(pw, a.dash, a.out, res)
    json.dump(res, open(os.path.join(a.out, "results.json"), "w"), indent=1, ensure_ascii=False)
    lines = ["| engine | device | page | result |", "|---|---|---|---|"]
    bad = 0
    for r in res:
        if "lang" in r:
            t1 = r.get("t1") or {}
            ok = r.get("playing") and r.get("advanced") and not t1.get("overflow") and all(r.get("restart", {}).values()) if t1 else ("note" in r and r["lang"] == "ar")
            txt = ("voice=%s t=%s playing=%s advanced=%s overflow=%s err=%s restart=%s" % (t1.get("voice"), t1.get("t"), r.get("playing"), r.get("advanced"), t1.get("overflow"), t1.get("err"), r.get("restart"))) if t1 else r.get("note", r.get("error", ""))
            pg = "listen " + r["lang"]
        else:
            ok = r.get("cards", 0) >= 7 and not r.get("overflow") and not r.get("errors")
            txt = "cards=%s overflow=%s errors=%s" % (r.get("cards"), r.get("overflow"), len(r.get("errors", []))); pg = "advisor " + r["theme"]
        if r.get("error"): ok = False; txt += " ERROR " + r["error"]
        bad += 0 if ok else 1
        lines.append("| %s | %s | %s | %s %s |" % (r["engine"], r["device"], pg, "✅" if ok else "❌", txt))
    md = "### WebKit UI checks\n" + "\n".join(lines) + "\n"
    print(md)
    rows = ["%s/%s/%s playing=%s advanced=%s seek_ok=%s first_play_ms=%s restart=%s%s%s" % (r["engine"], r["device"], r["lang"], r.get("playing"), r.get("advanced"),
            (r.get("seek") or {}).get("ok"), r.get("first_play_ms"), r.get("restart"), " ERROR" if r.get("error") else (" no-button" if r.get("note") else ""),
            "" if r.get("playing") or r.get("note") else " t1=%s errors=%s" % (r.get("t1"), r.get("errors"))) for r in res if "lang" in r]
    print("::notice title=listen results (%d failed rows)::%s" % (bad, "%0A".join(rows)))   # readable through the public check-run API
    s = os.environ.get("GITHUB_STEP_SUMMARY")
    if s: open(s, "a").write(md)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
