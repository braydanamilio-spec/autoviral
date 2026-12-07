/* "My library": reading progress, saved guides, favorite tools, prompts. Static, local-only, no network.
   Storage contract = docs/MINE-STORAGE.md (same localStorage key and item shape as site/account/account.js, so turning account sync on needs no migration).
   window.MINE_S (strings + "_p" language prefix) is prepended per language by build.py. */
(function () {
"use strict";
var S = window.MINE_S || {}, K = "av_acct_v1", D = document, SEC = ["saved", "fav", "progress", "presets", "prompts"];
var CAP = {saved: 500, fav: 100, progress: 200, presets: 100, prompts: 100};
function f(s, o) { return String(s || "").replace(/\{(\w+)\}/g, function (_, k) { return o && o[k] != null ? o[k] : ""; }); }
function q(s, r) { return (r || D).querySelector(s); }
function qa(s, r) { return [].slice.call((r || D).querySelectorAll(s)); }
function h(tag, a, kids) {
  var e = D.createElement(tag), k;
  for (k in a || {}) { if (k === "text") e.textContent = a[k]; else if (k.slice(0, 2) === "on") e.addEventListener(k.slice(2), a[k]); else e.setAttribute(k, a[k]); }
  (kids || []).forEach(function (c) { if (c) e.appendChild(c); });
  return e;
}
/* ---- store: read fresh every time, write the same shape account.js writes ---- */
function blank() { return {v: 1, d: {saved: {}, fav: {}, progress: {}, presets: {}, prompts: {}}, prefs: {t: 0}, meta: {w: {day: "", n: 0}, e: {day: "", n: 0}}}; }
function raw() {
  try {
    var r = JSON.parse(localStorage.getItem(K) || "null");
    if (r && r.v === 1) {
      r.d = r.d || {}; SEC.forEach(function (s) { r.d[s] = r.d[s] || {}; });
      r.prefs = r.prefs || {t: 0}; r.meta = r.meta || blank().meta; return r;
    }
  } catch (e) {}
  return blank();
}
function put(r) {
  try { localStorage.setItem(K, JSON.stringify(r)); } catch (e) { return false; }
  var A = window.AV && window.AV.store; if (A && A.refresh) A.refresh();   /* account.js keeps its own copy in memory */
  D.dispatchEvent(new CustomEvent("mine:change")); return true;
}
function live(sec, r) { var m = (r || raw()).d[sec], o = {}, k; for (k in m) if (!m[k].d) o[k] = m[k]; return o; }
function get(sec, id) { var x = raw().d[sec][id]; return x && !x.d ? x.v : undefined; }
function set(sec, id, v) {
  if (!id || String(id).length > 120) return false;
  var r = raw(), m = r.d[sec];
  if (!m[id] || m[id].d) { if (Object.keys(live(sec, r)).length >= CAP[sec]) { note(S.lim); return false; } }
  m[id] = {t: Date.now(), v: v}; return put(r);
}
function del(sec, id) { var r = raw(); if (r.d[sec][id] && !r.d[sec][id].d) { r.d[sec][id] = {t: Date.now(), d: 1}; put(r); } }
function note(t) { var n = q("[data-mine-note]"); if (n && t) n.textContent = t; }
/* pixel rewards: pixelfx effects (MIT, see NOTICE.md), loaded only when one fires; off for reduced-motion / data-saver / the /mine/ switch */
function fxOn() {
  try { if (localStorage.getItem("mine:fx") === "off") return false; } catch (e) {}
  var c = navigator.connection;
  return !!S._fx && !(window.matchMedia && matchMedia("(prefers-reduced-motion:reduce)").matches) && !(c && c.saveData);
}
function reward(kind) { if (fxOn()) import(S._fx + "/run.js").then(function (m) { return m.play(kind); }).catch(function () {}); }
function streak() {
  var day = new Date().toISOString().slice(0, 10), s = get("presets", "streak") || {d: "", n: 0};
  if (s.d === day) return false;
  var y = new Date(Date.now() - 864e5).toISOString().slice(0, 10);
  s = {d: day, n: s.d === y ? s.n + 1 : 1}; set("presets", "streak", s);
  return [3, 7, 14, 30, 60, 100].indexOf(s.n) > -1;
}
var isDone = function (id) { return get("progress", "g:" + id) === "1"; };
function setDone(id, on) {
  if (!on) return del("progress", "g:" + id);
  var was = isDone(id); set("progress", "g:" + id, "1");
  if (!was) reward(streak() ? "confetti" : "gem");
}
/* ---- article page: read / save buttons, last-read, auto-read at the end ---- */
function article() {
  var sh = q(".share[data-mine-art]"); if (!sh) return;
  var id = sh.getAttribute("data-mine-art"), u = sh.getAttribute("data-mine-u"), ti = sh.getAttribute("data-mine-ti");
  var br = q("[data-mine-read]", sh), bs = q("[data-mine-save]", sh);
  function paint() {
    var d = isDone(id), s = get("saved", id) !== undefined;
    br.textContent = d ? S.rd : S.r; br.setAttribute("aria-pressed", d); br.classList.toggle("on", d);
    bs.textContent = s ? S.svd : S.sv; bs.setAttribute("aria-pressed", s); bs.classList.toggle("on", s);
  }
  br.hidden = bs.hidden = false;
  br.onclick = function () { setDone(id, !isDone(id)); paint(); };
  bs.onclick = function () { if (get("saved", id) !== undefined) del("saved", id); else if (set("saved", id, {ti: ti.slice(0, 120), u: u.slice(0, 200)})) reward("heart"); paint(); };
  paint();
  var last = get("presets", "last");
  if (!last || last.id !== id) set("presets", "last", {id: id, ti: ti.slice(0, 120), u: u.slice(0, 200)});
  var post = q("article.post"), end = post && post.lastElementChild, seen = false, wait = false;
  function auto() { if (seen && wait && !isDone(id)) { setDone(id, true); paint(); } }
  setTimeout(function () { wait = true; auto(); }, 12000);
  if (end && "IntersectionObserver" in window) new IntersectionObserver(function (e) { if (e[0].isIntersecting) { seen = true; auto(); } }).observe(end);
}
function sameLang(u) { var m = /^\/(vi|pt|de|fr|es|it|ru|ja|ko|hi|id|th|tr|ar)\//.exec(u || ""); return (m ? "/" + m[1] : "") === (S._p || ""); }
/* ---- home: path progress, "continue", favorite tools ---- */
function home() {
  var steps = qa("[data-mine-step]"); if (!steps.length) return;
  var byPanel = [];
  steps.forEach(function (li) {
    var id = li.getAttribute("data-mine-step"), d = isDone(id), pn = q(".pn", li), a = q("a", li), pan = li.closest(".ppan");
    li.classList.toggle("done", d);
    if (pn) { if (!pn.hasAttribute("data-n")) pn.setAttribute("data-n", pn.textContent); pn.textContent = d ? "✓" : pn.getAttribute("data-n"); }
    var vh = q(".vh", li); if (d && !vh && a) a.appendChild(h("span", {"class": "vh", text: " — " + S.dn})); if (!d && vh) vh.parentNode.removeChild(vh);
    if (pan) { var o = byPanel.filter(function (x) { return x.pan === pan; })[0]; if (!o) byPanel.push(o = {pan: pan, li: []}); o.li.push(li); }
  });
  byPanel.forEach(function (o) {
    var n = o.li.length, d = o.li.filter(function (li) { return li.classList.contains("done"); }).length, p = q("[data-mine-prog]", o.pan);
    if (!p) return;
    p.hidden = !d; if (!d) return;
    var wid = "won:" + (o.pan.id || ""); if (d === n && get("presets", wid) === undefined && set("presets", wid, 1)) reward("confetti");
    p.replaceChildren(h("span", {text: d === n ? S.all : f(S.pg, {d: d, n: n})}),
      h("span", {"class": "mbar", role: "progressbar", "aria-valuemin": 0, "aria-valuemax": n, "aria-valuenow": d, "aria-label": f(S.pg, {d: d, n: n})}, [h("i", {style: "width:" + Math.round(d * 100 / n) + "%"})]));
  });
  var box = q("[data-mine-cont]"); if (!box) return;
  var last = get("presets", "last"), target = null, a;
  if (last && last.id && !isDone(last.id) && sameLang(last.u)) target = {ti: last.ti, u: last.u};   /* storage is shared by every language: never offer another language's article here */
  if (!target) {
    var started = byPanel.filter(function (o) { return o.li.some(function (li) { return li.classList.contains("done"); }); });
    (started.length ? byPanel : []).some(function (o) {
      var li = o.li.filter(function (x) { return !x.classList.contains("done"); })[0];
      if (li) { a = q("a", li); target = {ti: a.textContent, u: a.getAttribute("href")}; return true; }
    });
  }
  if (!target) { box.hidden = true; return; }
  box.replaceChildren(h("h2", {"class": "h4t", text: S.ct}), h("p", {"class": "mc"}, [h("a", {"class": "btn primary", href: target.u, text: S.go + " →"}), h("span", {"class": "mt", text: target.ti}), h("a", {"class": "tl", href: S._p + "/mine/", text: S.mi})]));
  box.hidden = false;
}
function tools() {
  qa(".tkgrid li").forEach(function (li) {
    var a = q("a[href*='/apps/']", li); if (!a) return;
    var id = "tool:" + a.getAttribute("href").replace(/\/+$/, "").split("/").pop(), on = get("fav", id) === 1;
    var b = h("button", {type: "button", "class": "favb", "aria-pressed": on});
    function paint() { var o = get("fav", id) === 1; b.setAttribute("aria-pressed", o); b.setAttribute("aria-label", (o ? S.fvd : S.fv) + ": " + a.textContent); b.textContent = o ? "★" : "☆"; }
    b.addEventListener("click", function () { if (get("fav", id) === 1) del("fav", id); else set("fav", id, 1); paint(); });
    paint(); li.appendChild(b);
  });
}
/* ---- /mine/ page ---- */
function exportFile() {
  var r = raw(), out = {app: "aistepguide", v: 1, exported: new Date().toISOString(), data: {}, prefs: r.prefs};
  SEC.forEach(function (s) { out.data[s] = r.d[s]; });
  var a = h("a", {href: URL.createObjectURL(new Blob([JSON.stringify(out, null, 1)], {type: "application/json"})), download: "my-library-" + new Date().toISOString().slice(0, 10) + ".json"});
  D.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
}
function importFile(file, done) {
  if (!file || file.size > 1500000) return done(-1);
  var rd = new FileReader();
  rd.onload = function () {
    try {
      var o = JSON.parse(rd.result), src = o && o.data, r = raw(), n = 0;
      if (!src || typeof src !== "object") return done(-1);
      SEC.forEach(function (s) {
        var m = src[s]; if (!m || typeof m !== "object") return;
        Object.keys(m).forEach(function (id) {
          var it = m[id], cur = r.d[s][id];
          if (id.length > 120 || !it || typeof it.t !== "number" || (!it.d && it.v === undefined) || JSON.stringify(it).length > 9000) return;
          if (cur && (cur.t || 0) >= it.t) return;
          if (!cur && !it.d && Object.keys(live(s, r)).length >= CAP[s]) return;
          r.d[s][id] = it.d ? {t: it.t, d: 1} : {t: it.t, v: it.v}; n++;
        });
      });
      done(put(r) ? n : -1);
    } catch (e) { done(-1); }
  };
  rd.readAsText(file);
}
function sect(title, kids) { return h("section", {"class": "msec"}, [h("h2", {"class": "h4t", text: title})].concat(kids)); }
function empty() { return h("p", {"class": "sub", text: S.em}); }
function page() {
  var root = q("#mine-page"); if (!root) return;
  var idx = null;
  function render() {
    var r = raw(), saved = live("saved", r), fav = live("fav", r), pr = live("prompts", r), kids = [];
    root.replaceChildren();
    root.appendChild(h("h1", {text: S.mi})); root.appendChild(h("p", {"class": "sub", text: S.sub})); root.appendChild(h("p", {"class": "sub", role: "status", "data-mine-note": "", "aria-live": "polite"}));
    var sk = Object.keys(saved).sort(function (a, b) { return saved[b].t - saved[a].t; });
    root.appendChild(sect(S.hg, sk.length ? [h("ul", {"class": "mlist"}, sk.map(function (id) {
      var v = saved[id].v || {};
      return h("li", {}, [h("a", {href: String(v.u || "#"), text: v.ti || id}), h("button", {type: "button", "class": "btn sm", text: S.dl, onclick: function () { del("saved", id); render(); }})]);
    }))] : [empty()]));
    var fk = Object.keys(fav).filter(function (k) { return k.indexOf("tool:") === 0; });
    root.appendChild(sect(S.ht, fk.length ? [h("ul", {"class": "mlist"}, fk.map(function (id) {
      var slug = id.slice(5), e = idx && idx.filter(function (x) { return x.u.replace(/\/+$/, "").split("/").pop() === slug && x.u.indexOf("/apps/") > -1; })[0];
      return h("li", {}, [h("a", {href: e ? e.u : S._p + "/apps/" + slug + "/", text: e ? e.t : slug}), h("button", {type: "button", "class": "btn sm", text: S.dl, onclick: function () { del("fav", id); render(); }})]);
    }))] : [empty()]));
    var ti = h("input", {type: "text", id: "mp-t", maxlength: 120, placeholder: S.pt}), bd = h("textarea", {id: "mp-b", rows: 4, maxlength: 4000, placeholder: S.pb, "aria-label": S.pb});
    var pk = Object.keys(pr).sort(function (a, b) { return pr[b].t - pr[a].t; });
    root.appendChild(sect(S.hp, [
      h("form", {"class": "mform", onsubmit: function (e) {
        e.preventDefault(); if (!bd.value.trim()) return;
        if (set("prompts", "p" + Date.now().toString(36) + Math.random().toString(36).slice(2, 6), {ti: ti.value.trim().slice(0, 120), b: bd.value.slice(0, 4000)})) render();
      }}, [h("label", {"class": "vh", "for": "mp-t", text: S.pt}), ti, bd, h("button", {type: "submit", "class": "btn primary", text: S.pa})]),
      pk.length ? h("ul", {"class": "mlist mp"}, pk.map(function (id) {
        var v = pr[id].v || {}, cb = h("button", {type: "button", "class": "btn sm", text: S.cp});
        cb.onclick = function () { (navigator.clipboard ? navigator.clipboard.writeText(v.b || "") : Promise.reject()).then(function () { cb.textContent = S.cd; setTimeout(function () { cb.textContent = S.cp; }, 1500); }).catch(function () {}); };
        return h("li", {}, [h("div", {}, [h("b", {text: v.ti || ""}), h("p", {text: v.b || ""})]), h("div", {"class": "mact"}, [cb, h("button", {type: "button", "class": "btn sm", text: S.dl, onclick: function () { del("prompts", id); render(); }})])]);
      })) : empty()
    ]));
    var fi = h("input", {type: "file", accept: "application/json,.json", hidden: "", id: "mp-f"});
    fi.addEventListener("change", function () { importFile(fi.files[0], function (n) { render(); note(n < 0 ? S.bad : f(S.ok, {n: n})); }); });
    var fxb = h("input", {type: "checkbox", id: "mp-fx"});
    try { fxb.checked = localStorage.getItem("mine:fx") !== "off"; } catch (e) { fxb.checked = true; }
    fxb.addEventListener("change", function () { try { if (fxb.checked) localStorage.removeItem("mine:fx"); else localStorage.setItem("mine:fx", "off"); } catch (e) {} });
    if (S._fx) root.appendChild(h("p", {"class": "mfx"}, [fxb, h("label", {"for": "mp-fx", text: " " + S.fx})]));
    root.appendChild(h("div", {"class": "mtools"}, [
      h("button", {type: "button", "class": "btn", text: S.ex, onclick: exportFile}),
      h("button", {type: "button", "class": "btn", text: S.im, onclick: function () { fi.click(); }}), fi,
      h("button", {type: "button", "class": "btn", text: S.cl, onclick: function () { if (confirm(S.cq)) { put(blank()); render(); } }})]));
  }
  render();
  fetch(S._p + "/search-index.json").then(function (x) { return x.json(); }).then(function (d) { idx = d; render(); }).catch(function () {});
}
function init() { article(); home(); tools(); page(); }
if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", init); else init();
})();
