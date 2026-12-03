/* Site-wide QA gate on the LIVE site: a sample of pages in every language, Chromium/WebKit, 375 and 1280 px.
   Fails on layout (sideways scroll, off-screen, tap targets, clipped text), i18n (wrong-language text, raw keys,
   lang/dir, canonical/hreflang), design (shared shell, site font, off-token colours, dark + light) and web-app
   (manifest, service worker, offline page, installability, console errors).
   Usage: node site/qa/site_qa.mjs [base]      Env: BROWSERS=chromium,webkit  LANGS=en,vi,...  OUT=qa-out  CONC=4
   Writes OUT/results.json, OUT/summary.md (also appended to $GITHUB_STEP_SUMMARY) and screenshots. Needs `playwright`. */
import { chromium, webkit } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const BASE = (process.argv[2] || 'https://aistepguide.com').replace(/\/$/, '');
const OUT = path.resolve(process.env.OUT || 'qa-out');
const ALL = ['en', 'vi', 'pt', 'de', 'fr', 'es', 'it', 'ru', 'ja', 'ko', 'hi', 'id', 'th', 'tr', 'ar'];
const LANGS = (process.env.LANGS || ALL.join(',')).split(',');
const BROWSERS = (process.env.BROWSERS || 'chromium').split(',');
const FULL = process.env.FULL === '1';   /* MVP by default: 375 px, dark, overflow + raw keys + lang/dir + console. FULL=1: everything */
const WIDTHS = (process.env.WIDTHS || (FULL ? '375,1280' : '375')).split(',').map(Number);
const MVP_KINDS = new Set(['overflow', 'i18n-key', 'lang', 'dir', 'console', 'load', 'status', 'qa', 'lang-404', 'dir-404']);
const CONC = +process.env.CONC || 4;
const HL = { pt: 'pt-BR' }, RTL = new Set(['ar']);
const TOOLS = ['ai-token-counter', 'prompt-builder', 'qr-code', 'pdf-toolkit', 'subtitle-studio'];
const SHOTS = new Set(['vi', 'en', 'ar', 'ja', 'de']);
const WARN = new Set((process.env.WARN || 'hreflang-none').split(','));   // reported, not failing
const CHECKS = fs.readFileSync(path.join(HERE, 'checks.js'), 'utf8');
const ALLOW = JSON.parse(fs.readFileSync(path.join(HERE, 'allow.json'), 'utf8'));
const UA_NOTE = ' site-qa';
let failShots = 0;
fs.mkdirSync(path.join(OUT, 'shots'), { recursive: true });

const pre = (l) => (l === 'en' ? '' : '/' + l);
async function sitemap() {
  const r = await fetch(BASE + '/sitemap.xml', { headers: { 'user-agent': 'Mozilla/5.0' + UA_NOTE } });
  return [...(await r.text()).matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].replace('https://aistepguide.com', BASE));
}
function pages(l, locs) {
  const p = pre(l), re = new RegExp('^' + BASE.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + p + '/guides/[^/]+/$');
  const guides = locs.filter((u) => re.test(u)).slice(0, 3);
  return [
    { kind: 'home', url: BASE + p + '/' },
    ...guides.map((u) => ({ kind: 'guide', url: u })),
    { kind: 'apps', url: BASE + p + '/apps/' },
    ...TOOLS.map((t) => ({ kind: 'tool', url: BASE + p + '/apps/' + t + '/' })),
    { kind: 'account', url: BASE + p + '/account/', optional: true },
    { kind: '404', url: BASE + p + '/qa-missing-page-' + Date.now().toString(36) + '/', status: 404 },
  ];
}
const ignoreConsole = (t) => ALLOW.console.some((r) => new RegExp(r, 'i').test(t));

/* one page load + checks */
async function check(ctx, pg, l, w, theme, opts) {
  const page = await ctx.newPage(), errs = [], issues = [];
  page.on('console', (m) => { if (m.type() === 'error' && !ignoreConsole(m.text())) errs.push(m.text()); });
  page.on('pageerror', (e) => { if (!ignoreConsole(String(e))) errs.push(String(e)); });
  let res;
  try {
    res = await page.goto(pg.url, { waitUntil: 'load', timeout: 45000 });
  } catch (e) { issues.push({ k: 'load', m: String(e.message).split('\n')[0] }); await page.close(); return { issues, skipped: false }; }
  const st = res ? res.status() : 0;
  if (pg.optional && st >= 400) { await page.close(); return { issues: [], skipped: true }; }
  if ((pg.status || 200) !== st && !(st >= 200 && st < 300 && !pg.status)) issues.push({ k: 'status', m: 'HTTP ' + st + ' expected ' + (pg.status || 200) });
  /* the root 404 swaps itself for /<lang>/404.html after load: wait for that (a swap that never happens still fails below) */
  if (pg.kind === '404') await page.waitForFunction((x) => document.documentElement.lang === x, HL[l] || l, { timeout: 10000 }).catch(() => {});
  await page.waitForTimeout(400);
  await page.evaluate(CHECKS);   /* evaluate is not subject to the page's CSP, unlike an injected <script> */
  const found = await page.evaluate((o) => window.__siteQa(o), {
    lang: l, expectLang: HL[l] || l, expectDir: RTL.has(l) ? 'rtl' : 'ltr', url: page.url().split('#')[0], indexable: pg.kind !== '404' && pg.kind !== 'account',
    layout: true, tokens: FULL && opts.tokens, font: opts.font, allow: ALLOW.text, extraColors: ALLOW.colors, checkShell: true,
  }).catch((e) => [{ k: 'qa', m: 'checks crashed: ' + e.message }]);
  for (const x of found) { if (pg.kind === '404' && (x.k === 'lang' || x.k === 'dir')) x.k += '-404'; if (FULL || MVP_KINDS.has(x.k)) issues.push(x); }
  if (pg.kind === '404') errs.splice(0, errs.length, ...errs.filter((m) => !/status of 404/.test(m)));   /* the 404 page's own response */
  if (errs.length) issues.push(...[...new Set(errs)].slice(0, 3).map((m) => ({ k: 'console', m: m.slice(0, 200) })));
  if (opts.shot) await page.screenshot({ path: opts.shot, type: 'jpeg', quality: 70, fullPage: false }).catch(() => {});
  if (issues.some((x) => !WARN.has(x.k)) && failShots++ < 60) {
    const f = path.join(OUT, 'shots', `fail-${opts.bn}-${l}-${w}-${theme}-${pg.kind}-${Math.random().toString(36).slice(2, 6)}.jpg`);
    await page.screenshot({ path: f, type: 'jpeg', quality: 60, fullPage: true }).catch(() => {});
  }
  await page.close();
  return { issues, skipped: false };
}

async function siteFont(browser, l) {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  const page = await ctx.newPage();
  await page.goto(BASE + pre(l) + '/', { waitUntil: 'load' }).catch(() => {});
  const f = await page.evaluate(() => getComputedStyle(document.body).fontFamily.split(',')[0].replace(/["']/g, '').trim()).catch(() => '');
  await ctx.close();
  return f;
}

/* web app: manifest, service worker, offline page, installability (Chromium) */
async function webapp(browser, bn) {
  const out = [];
  const ctx = await browser.newContext({ viewport: { width: 375, height: 812 } });
  const page = await ctx.newPage(), errs = [];
  page.on('console', (m) => { if (m.type() === 'error' && !ignoreConsole(m.text())) errs.push(m.text()); });
  await page.goto(BASE + '/', { waitUntil: 'load' });
  const man = await page.evaluate(async () => {
    const l = document.querySelector('link[rel=manifest]'); if (!l) return { err: 'no <link rel=manifest>' };
    try { const r = await fetch(l.href); const j = await r.json(); return { j, href: l.href }; } catch (e) { return { err: 'manifest: ' + e.message }; }
  });
  if (man.err) out.push({ k: 'pwa', m: man.err });
  else {
    const j = man.j;
    for (const f of ['name', 'short_name', 'start_url', 'display', 'icons']) if (!j[f]) out.push({ k: 'pwa', m: 'manifest has no ' + f });
    if (!['standalone', 'fullscreen', 'minimal-ui'].includes(j.display)) out.push({ k: 'pwa', m: 'manifest display ' + j.display });
    const sizes = (j.icons || []).map((i) => i.sizes);
    for (const s of ['192x192', '512x512']) if (!sizes.includes(s)) out.push({ k: 'pwa', m: 'no ' + s + ' icon' });
    for (const i of j.icons || []) {
      const r = await page.request.get(new URL(i.src, man.href).href).catch(() => null);
      if (!r || !r.ok()) out.push({ k: 'pwa', m: 'icon ' + i.src + ' HTTP ' + (r && r.status()) });
    }
  }
  const sw = await page.evaluate(async () => {
    if (!('serviceWorker' in navigator)) return 'unsupported';
    const reg = await Promise.race([navigator.serviceWorker.ready, new Promise((r) => setTimeout(() => r(null), 15000))]);
    return reg && reg.active ? reg.active.scriptURL : 'not active';
  });
  if (!/sw\.js/.test(sw) && sw !== 'unsupported') out.push({ k: 'pwa', m: 'service worker ' + sw });
  if (bn === 'chromium') {
    const cdp = await ctx.newCDPSession(page);
    const inst = await cdp.send('Page.getInstallabilityErrors').catch(() => ({ installabilityErrors: [] }));
    for (const e of inst.installabilityErrors || []) out.push({ k: 'pwa', m: 'not installable: ' + e.errorId });
    await page.reload({ waitUntil: 'load' });
    await ctx.setOffline(true);
    const off = await ctx.newPage();
    await off.goto(BASE + '/qa-offline-probe-' + Date.now().toString(36) + '/', { waitUntil: 'load', timeout: 20000 }).catch(() => {});
    const t = await off.title().catch(() => '');
    if (!/offline/i.test(t)) out.push({ k: 'pwa', m: 'offline navigation did not show the offline page (title "' + t + '")' });
    await ctx.setOffline(false);
  }
  if (errs.length) out.push(...errs.slice(0, 3).map((m) => ({ k: 'console', m: m.slice(0, 200) })));
  await ctx.close();
  return out;
}

async function pool(items, n, fn) { const q = items.slice(); await Promise.all(Array.from({ length: n }, async () => { while (q.length) await fn(q.shift()); })); }

/* before/after evidence: key screens at 375 and 1280, dark and light (OUT/shots/ui-*.jpg) */
async function uiShots(browser, locs) {
  const guide = pages('en', locs).find((p) => p.kind === 'guide');
  const screens = [['home', BASE + '/'], ['article', guide && guide.url], ['apps', BASE + '/apps/'], ['tool', BASE + '/apps/qr-code/'], ['admin', BASE + '/admin/']];
  for (const w of [375, 1280]) for (const theme of ['dark', 'light']) {
    const ctx = await browser.newContext({ viewport: { width: w, height: w === 375 ? 812 : 900 }, isMobile: w === 375, hasTouch: w === 375 });
    await ctx.addInitScript((t) => { try { localStorage.setItem('theme', t); } catch (e) {} }, theme);
    const page = await ctx.newPage();
    for (const [name, url] of screens) {
      if (!url) continue;
      await page.goto(url, { waitUntil: 'load', timeout: 45000 }).catch(() => {});
      await page.waitForTimeout(600);
      await page.screenshot({ path: path.join(OUT, 'shots', `ui-${name}-${w}-${theme}.jpg`), type: 'jpeg', quality: 70 }).catch(() => {});
    }
    await ctx.close();
  }
}

const locs = await sitemap();
const results = [];   // {bn, lang, width, theme, kind, url, issues}
const t0 = Date.now();
for (const bn of BROWSERS) {
  const browser = await ({ chromium, webkit })[bn].launch();
  const fonts = {};
  for (const l of LANGS) fonts[l] = await siteFont(browser, l);
  const jobs = [];
  for (const l of LANGS) for (const w of WIDTHS) jobs.push({ l, w });
  await pool(jobs, CONC, async ({ l, w }) => {
    for (const theme of FULL && w === 1280 && bn === 'chromium' ? ['dark', 'light'] : ['dark']) {
      const ctx = await browser.newContext({ viewport: { width: w, height: w === 375 ? 812 : 900 }, isMobile: w === 375 && bn === 'chromium', hasTouch: w === 375, userAgent: undefined });
      await ctx.addInitScript((t) => { try { localStorage.setItem('theme', t); } catch (e) {} }, theme);
      for (const pg of pages(l, locs)) {
        if (theme === 'light' && !['home', 'apps', 'guide'].includes(pg.kind) && !(pg.kind === 'tool' && pg.url.endsWith('/qr-code/'))) continue;
        const shot = bn === 'chromium' && w === 375 && theme === 'dark' && pg.kind === 'home' && SHOTS.has(l) ? path.join(OUT, 'shots', `site-qa-${l}-375.jpg`) : null;
        const r = await check(ctx, pg, l, w, theme, { tokens: w === 1280, font: fonts[l], shot, bn });
        if (!r.skipped) results.push({ bn, lang: l, width: w, theme, kind: pg.kind, url: pg.url.replace(BASE, ''), issues: r.issues });
      }
      await ctx.close();
    }
  });
  if (FULL && bn === 'chromium') await uiShots(browser, locs);
  if (FULL) results.push({ bn, lang: '*', width: 375, theme: 'dark', kind: 'webapp', url: '/', issues: await webapp(browser, bn) });
  await browser.close();
}

/* report */
const COLS = { layout: ['overflow', 'offscreen', 'tap', 'clip'], i18n: ['i18n-en', 'i18n-vi', 'i18n-key', 'i18n-script'], meta: ['lang', 'dir', 'canonical', 'hreflang', 'status'], design: ['shell', 'font', 'token'], app: ['console', 'pwa', 'load', 'qa'] };
const colOf = (k) => Object.keys(COLS).find((c) => COLS[c].includes(k)) || 'meta';
const fails = results.flatMap((r) => r.issues.filter((x) => !WARN.has(x.k)).map((x) => ({ ...r, ...x, col: colOf(x.k) })));
const warns = results.flatMap((r) => r.issues.filter((x) => WARN.has(x.k)).map((x) => ({ ...r, ...x })));
let md = `## Site QA — ${BASE} — ${BROWSERS.join('+')} — ${results.length} page checks in ${Math.round((Date.now() - t0) / 1000)} s\n\n`;
md += '| lang | pages | ' + Object.keys(COLS).join(' | ') + ' | result |\n|---|---|' + Object.keys(COLS).map(() => '---').join('|') + '|---|\n';
for (const l of [...LANGS, '*']) {
  const rs = results.filter((r) => r.lang === l); if (!rs.length) continue;
  const f = fails.filter((x) => x.lang === l);
  md += `| ${l === '*' ? 'web app' : l} | ${rs.length} | ` + Object.keys(COLS).map((c) => { const n = f.filter((x) => x.col === c).length; return n ? '❌ ' + n : '✅'; }).join(' | ') + ` | ${f.length ? 'FAIL' : 'ok'} |\n`;
}
const groups = new Map();
for (const x of fails) { const key = x.k + ' :: ' + x.m.replace(/\d+(\.\d+)?px/g, 'Npx'); if (!groups.has(key)) groups.set(key, []); groups.get(key).push(`${x.bn}/${x.width}/${x.theme} ${x.url}`); }
if (groups.size) {
  md += `\n### Failures (${fails.length}, ${groups.size} distinct)\n`;
  for (const [k, where] of [...groups].sort((a, b) => b[1].length - a[1].length).slice(0, 80)) md += `- **${k.slice(0, 220)}** — ${where.length}× e.g. ${[...new Set(where)].slice(0, 3).join(', ')}\n`;
}
if (warns.length) md += `\n### Warnings (${warns.length})\n` + [...new Set(warns.map((x) => `- ${x.k}: ${x.url} ${x.m}`))].slice(0, 30).join('\n') + '\n';
fs.writeFileSync(path.join(OUT, 'results.json'), JSON.stringify(results, null, 1));
fs.writeFileSync(path.join(OUT, 'summary.md'), md);
if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, md);
console.log(md);
if (process.env.GITHUB_ACTIONS && groups.size) {   // public annotations: readable via the API without a token (artifact needs auth)
  const lines = [...groups].sort((a, b) => b[1].length - a[1].length).map(([k, where]) => `${where.length}x ${k.slice(0, 160)} | ${[...new Set(where)].slice(0, 2).join(', ')}`);
  for (let i = 0; i < 9 && i * 12 < lines.length; i++) console.log(`::error title=site-qa ${i + 1} (${fails.length} fails, ${groups.size} distinct)::` + lines.slice(i * 12, i * 12 + 12).join('\n').replace(/%/g, '%25').replace(/\r?\n/g, '%0A'));
}
process.exit(fails.length ? 1 : 0);
