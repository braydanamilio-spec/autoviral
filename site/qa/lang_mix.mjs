/* Language-mixing gate: every sitemap page of the BUILT site, after its JS ran, in Chromium.
   Fails on Vietnamese outside /vi/, English sentences on non-English pages, app/account strings identical to the English
   page, and drafts leaking from one language to another. In-page rules: lang_mix.js.
   Usage: node lang_mix.mjs [base]   (base serves site/public)   Env: CONC=6
     PAGES=/fr/apps/qr-code/,/de/   only these paths (plus their English pages for the same-as-en rule; no one-action states)
     LANG_ONLY=fr                   only this language (plus English)          TRACE=1  Playwright trace (out/lang-mix/trace.zip)
   On failure: out/lang-mix/failure.json (page, rule, text, selector, page box, repro command) + a marked screenshot per failing page. */
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const BASE = (process.argv[2] || 'http://127.0.0.1:8080').replace(/\/$/, '');
const CONC = +process.env.CONC || 6;
const LANGS = ['vi', 'pt', 'de', 'fr', 'es', 'it', 'ru', 'ja', 'ko', 'hi', 'id', 'th', 'tr', 'ar'];
const RULES = fs.readFileSync(path.join(HERE, 'lang_mix.js'), 'utf8');
/* shell commands are the same in every language */
const SAME_OK = [/^npm /, /^python -m /];

const langOf = (p) => (LANGS.includes(p.split('/')[1]) ? p.split('/')[1] : 'en');
const ONLY = (process.env.PAGES || '').split(',').map((x) => x.trim()).filter(Boolean).map((x) => '/' + x.replace(/^\/+/, ''));
const ONE = process.env.LANG_ONLY || '';
let paths;
if (ONLY.length) {
  paths = new Set(ONLY);
  for (const p of ONLY) { const l = langOf(p); if (l !== 'en') paths.add(p.slice(l.length + 1) || '/'); }   /* English page: the same-as-en baseline */
} else {
  const sm = await (await fetch(BASE + '/sitemap.xml')).text();
  paths = new Set([...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => new URL(m[1]).pathname));
  for (const p of ['', ...LANGS.map((l) => '/' + l)]) for (const k of ['/account/', '/search/', '/offline/', '/404.html']) paths.add(p + k);
  if (ONE) paths = new Set([...paths].filter((p) => [ONE, 'en'].includes(langOf(p))));
}
const OUT = path.join(process.cwd(), 'out', 'lang-mix');
const isApp = (p) => /^(\/[a-z]{2})?\/(apps|account|search)\//.test(p);

const bad = [], english = new Map();
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1200, height: 800 }, serviceWorkers: 'block' });
/* only the built site: third-party requests are not needed to render our own strings */
await ctx.route((u) => !u.href.startsWith(BASE), (r) => r.abort());
if (process.env.TRACE) await ctx.tracing.start({ screenshots: true, snapshots: true });

async function inspect(page, p, state) {
  await page.evaluate(RULES);
  const found = await page.evaluate(() => window.__langMix());
  for (const f of found) bad.push({ p, state, ...f });
  if (!isApp(p)) return;
  const segs = await page.evaluate(() => window.__langSegs());
  const l = langOf(p);
  if (l === 'en') { english.set(p, new Set(segs)); return; }
  const en = english.get(p.slice(l.length + 1));
  for (const s of segs) if (en && en.has(s) && !SAME_OK.some((r) => r.test(s))) bad.push({ p, state, why: 'same-as-en', k: 'text', s: s.slice(0, 120) });
}
async function open(page, p) {
  const r = await page.goto(BASE + p, { waitUntil: 'load', timeout: 45000 });
  await page.waitForTimeout(isApp(p) ? 700 : 100);
  return r;
}
async function run(list) {
  const q = list.slice();
  await Promise.all(Array.from({ length: CONC }, async () => {
    const page = await ctx.newPage();
    while (q.length) {
      const p = q.shift();
      try {
        const r = await open(page, p);
        /* /account/ is only built when accounts are switched on; any other page that does not load is a failure, not a skip */
        if (r && r.status() >= 400) { if (!/\/account\/$/.test(p)) bad.push({ p, state: 'default', why: 'error', k: 'load', s: 'HTTP ' + r.status() }); continue; }
        await inspect(page, p, 'default');
      } catch (e) { bad.push({ p, state: 'default', why: 'error', k: 'load', s: String(e.message).split('\n')[0] }); }
    }
    await page.close();
  }));
}
const all = [...paths];
await run(all.filter((p) => langOf(p) === 'en'));   /* first: the English strings to compare with */
await run(all.filter((p) => langOf(p) !== 'en'));

/* states a reader reaches with one action, and storage shared between languages (same origin) */
const page = await ctx.newPage();
if (!ONLY.length && !ONE) {
const studio = '/apps/script-to-video-studio/';
const injection = '/apps/prompt-injection-checklist/';
for (const l of ['en', ...LANGS]) {
  const P = l === 'en' ? '' : '/' + l;
  for (const sel of ['[data-s="weak"]', '[data-s="good"]']) {
    await open(page, P + injection);
    await page.click(sel);
    await inspect(page, P + injection, sel);
  }
}
for (const [from, to] of [['/vi', ''], ['/vi', '/de'], ['/ja', ''], ['', '/vi']]) {
  const mark = 'draft-' + (from || '/en').slice(1);
  await page.goto(BASE + '/about/'); await page.evaluate(() => localStorage.clear());
  await open(page, from + studio);
  await page.fill('#script', mark); await page.dispatchEvent('#script', 'input');
  await page.waitForTimeout(700);
  await open(page, to + studio);
  const v = await page.inputValue('#script');
  if (v.includes(mark)) bad.push({ p: to + studio, state: 'draft from ' + (from || 'en'), why: 'leak', k: 'value', s: v });
  await inspect(page, to + studio, 'after ' + (from || 'en'));
}
}
/* failure bundle: what to open and how to reproduce one page locally, without another CI run */
if (bad.length) {
  fs.mkdirSync(OUT, { recursive: true });
  const repro = (p) => `python3 site/build.py && (python3 -m http.server 8080 --bind 127.0.0.1 -d site/public &) && PAGES=${p} TRACE=1 node site/qa/lang_mix.mjs http://127.0.0.1:8080`;
  const pages = [...new Set(bad.map((b) => b.p))];
  const shots = {};
  for (const p of pages.slice(0, 12)) {
    try {
      await open(page, p);
      const boxes = bad.filter((b) => b.p === p && b.box).map((b) => b.box);
      await page.evaluate((bx) => { for (const [x, y, w, h] of bx) { const d = document.createElement('div'); d.style.cssText = `position:absolute;left:${x - 3}px;top:${y - 3}px;width:${w + 6}px;height:${h + 6}px;outline:3px solid #f0f;z-index:2147483647;pointer-events:none`; document.body.appendChild(d); } }, boxes);
      const f = p.replace(/[^a-z0-9]+/gi, '_').replace(/^_|_$/g, '') + '.jpg';
      await page.screenshot({ path: path.join(OUT, f || 'root.jpg'), fullPage: true, type: 'jpeg', quality: 55 }); shots[p] = f;
    } catch (e) { shots[p] = 'screenshot failed: ' + String(e.message).split('\n')[0]; }
  }
  fs.writeFileSync(path.join(OUT, 'failure.json'), JSON.stringify({ base: BASE, problems: bad.map((b) => ({ ...b, shot: shots[b.p] || null, repro: repro(b.p) })),
    note: 'box = [x, y, width, height] in page CSS px at 1200x800; magenta outline in the screenshot; opt out for intentional foreign text: translate="no", data-lang-ok or lang="xx"' }, null, 1));
  console.log('repro: ' + repro(pages[0]));
}
if (process.env.TRACE) { fs.mkdirSync(OUT, { recursive: true }); await ctx.tracing.stop({ path: path.join(OUT, 'trace.zip') }); }
await browser.close();

const head = `lang-mix: ${all.length} pages, ${bad.length} problems`;
const rows = bad.slice(0, 200).map((b) => `| ${b.why} | ${b.p} | ${b.state} ${b.k} | ${b.s.replace(/[|\n]+/g, ' ')} |`);
console.log(head); console.log(rows.join('\n'));
console.log(`::notice title=lang-mix::${head}`);
if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, `${head}\n\n| why | page | where | text |\n|---|---|---|---|\n${rows.join('\n')}\n`);
for (const b of bad.slice(0, 9)) console.log(`::error title=lang-mix ${b.why}::${b.p} ${b.s.replace(/[\r\n]+/g, ' ')}`);
process.exit(bad.length ? 1 : 0);
