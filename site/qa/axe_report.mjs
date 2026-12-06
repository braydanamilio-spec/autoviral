// Report-only accessibility pass (axe-core, WCAG 2 A/AA) over key live pages. Never fails the run.
import { chromium } from 'playwright';
import fs from 'node:fs';
import { createRequire } from 'node:module';
const src = fs.readFileSync(createRequire(import.meta.url).resolve('axe-core/axe.min.js'), 'utf8');
const BASE = (process.argv[2] || 'https://aistepguide.com').replace(/\/$/, '');
const paths = ['', '/vi', '/ar'].flatMap((p) => ['/', '/guides/', '/apps/', '/apps/qr-code/', '/tools/', '/search/'].map((x) => p + x));
const browser = await chromium.launch();
const rules = new Map(); const errors = []; let checked = 0;
for (const [w, theme] of [[375, 'dark'], [768, 'light'], [1280, 'light']]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: 900 }, reducedMotion: 'reduce' });
  await ctx.addInitScript((t) => { try { localStorage.setItem('theme', t); localStorage.setItem('lang', 'en'); } catch (e) {} }, theme);
  const page = await ctx.newPage();
  for (const p of paths) {
    try {
      const r = await page.goto(BASE + p, { waitUntil: 'load', timeout: 45000 });
      if (!r || !r.ok()) throw new Error('HTTP ' + (r && r.status()));
      await page.evaluate(src);   // evaluated by the driver, so the page CSP stays as shipped
      const v = await page.evaluate(async () => (await window.axe.run(document, { runOnly: ['wcag2a', 'wcag2aa'] })).violations
        .map((x) => ({ id: x.id, impact: x.impact, help: x.help, n: x.nodes.length, t: x.nodes[0].target.join(' ') })));
      checked++;
      for (const x of v) {
        const g = rules.get(x.id) || { ...x, n: 0, pages: [] };
        g.n += x.n; g.pages.push(`${p} ${w}/${theme}`); rules.set(x.id, g);
      }
    } catch (e) { errors.push(`${p} ${w}: ${e.message.slice(0, 120)}`); }
  }
  await ctx.close();
}
await browser.close();
const list = [...rules.values()].sort((a, b) => b.n - a.n);
const lines = list.map((g) => `${g.id} (${g.impact}): ${g.n} nodes on ${g.pages.length} views | ${g.pages[0]} | ${g.t.slice(0, 90)}`);
const head = `axe-core: ${checked} views checked, ${list.length} rules violated, ${errors.length} load errors`;
const md = `## ${head} (report only)\n\n` + [...lines, ...errors.map((e) => 'error: ' + e)].map((l) => '- `' + l.replace(/`/g, "'") + '`').join('\n') + '\n';
console.log(md);
if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, md);
if (process.env.OUT) { fs.mkdirSync(process.env.OUT, { recursive: true }); fs.writeFileSync(process.env.OUT + '/axe.json', JSON.stringify({ list, errors }, null, 1)); }
if (process.env.GITHUB_ACTIONS) console.log(`::notice title=${head}::` + lines.slice(0, 20).join('%0A').replace(/\n/g, '%0A'));
