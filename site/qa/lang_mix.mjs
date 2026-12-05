/* Language-mixing gate: every sitemap page of the BUILT site, after its JS ran, in Chromium.
   Fails on Vietnamese outside /vi/, English sentences on non-English pages, app/account strings identical to the English
   page, and drafts leaking from one language to another. In-page rules: lang_mix.js.
   Usage: node lang_mix.mjs [base]   (base serves site/public)   Env: CONC=6 */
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

const sm = await (await fetch(BASE + '/sitemap.xml')).text();
const paths = new Set([...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => new URL(m[1]).pathname));
for (const p of ['', ...LANGS.map((l) => '/' + l)]) for (const k of ['/account/', '/search/', '/offline/', '/404.html']) paths.add(p + k);
const langOf = (p) => (LANGS.includes(p.split('/')[1]) ? p.split('/')[1] : 'en');
const isApp = (p) => /^(\/[a-z]{2})?\/(apps|account|search)\//.test(p);

const bad = [], english = new Map();
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1200, height: 800 }, serviceWorkers: 'block' });
/* only the built site: third-party requests are not needed to render our own strings */
await ctx.route((u) => !u.href.startsWith(BASE), (r) => r.abort());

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
await browser.close();

const head = `lang-mix: ${all.length} pages, ${bad.length} problems`;
const rows = bad.slice(0, 200).map((b) => `| ${b.why} | ${b.p} | ${b.state} ${b.k} | ${b.s.replace(/[|\n]+/g, ' ')} |`);
console.log(head); console.log(rows.join('\n'));
console.log(`::notice title=lang-mix::${head}`);
if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, `${head}\n\n| why | page | where | text |\n|---|---|---|---|\n${rows.join('\n')}\n`);
for (const b of bad.slice(0, 9)) console.log(`::error title=lang-mix ${b.why}::${b.p} ${b.s.replace(/[\r\n]+/g, ' ')}`);
process.exit(bad.length ? 1 : 0);
