// /apps UI sweep (CI only): screenshots at 375 and 1280, light and dark, on the LIVE site, each scored.
// Score 100 minus: horizontal page overflow (-40), JS errors (-20 each), tap targets under 40px on phones (-2 each, max -20),
// images without alt (-5 each). Fails the job if any page scores below 90. Output: ui-sweep/*.png + ui-sweep/report.md
import { chromium } from 'playwright';
import fs from 'node:fs';
const BASE = process.env.BASE || 'https://aistepguide.com';
const PAGES = ['/vi/apps/', '/apps/', '/ar/apps/', '/vi/apps/ai-token-counter/', '/vi/apps/ai-model-price-compare/', '/ar/apps/prompt-builder/'];
const VIEWS = [{ n: 'm', w: 375, h: 812, mobile: true }, { n: 'd', w: 1280, h: 800, mobile: false }];
fs.mkdirSync('ui-sweep', { recursive: true });
const browser = await chromium.launch();
const rows = []; let worst = 100;
for (const v of VIEWS) for (const theme of ['dark', 'light']) {
  const ctx = await browser.newContext({ viewport: { width: v.w, height: v.h }, isMobile: v.mobile, hasTouch: v.mobile, colorScheme: theme });
  await ctx.addInitScript(t => { try { localStorage.setItem('theme', t); } catch (e) {} }, theme);
  for (const path of PAGES) {
    const page = await ctx.newPage(); const errs = [];
    page.on('pageerror', e => errs.push(String(e.message || e)));
    await page.goto(BASE + path, { waitUntil: 'networkidle', timeout: 60000 });
    await page.waitForTimeout(800);
    const m = await page.evaluate(mobile => {
      const over = document.documentElement.scrollWidth > innerWidth + 1;
      const small = mobile ? [...document.querySelectorAll('main a, main button, main input, main select, main summary')].filter(e => {
        const r = e.getBoundingClientRect(); if (!r.width || !r.height || getComputedStyle(e).visibility === 'hidden') return false;
        if (e.closest('p, li > p, .crumbs, .related, details > p') && e.tagName === 'A') return false;   // inline text links are exempt (WCAG 2.5.8)
        return r.height < 40 && r.width < 40 || r.height < 24; }).length : 0;
      const noalt = [...document.images].filter(i => !i.hasAttribute('alt')).length;
      return { over, small, noalt };
    }, v.mobile);
    const score = Math.max(0, 100 - (m.over ? 40 : 0) - 20 * errs.length - Math.min(20, 2 * m.small) - 5 * m.noalt);
    worst = Math.min(worst, score);
    const shot = `ui-sweep/${path.replace(/\//g, '_').replace(/^_|_$/g, '') || 'root'}-${v.n}-${theme}.png`;
    await page.screenshot({ path: shot, fullPage: false });
    rows.push(`| ${path} | ${v.w} | ${theme} | ${score} | ${m.over ? 'yes' : 'no'} | ${errs.length} | ${m.small} | ${m.noalt} |`);
    if (errs.length) console.log(path, v.n, theme, 'errors:', errs.slice(0, 3).join(' | '));
    await page.close();
  }
  await ctx.close();
}
await browser.close();
const md = ['# /apps UI sweep', '', `Worst score: **${worst}** (fail below 90)`, '', '| page | width | theme | score | overflow | JS errors | small taps | img no alt |', '|---|---|---|---|---|---|---|---|', ...rows].join('\n');
fs.writeFileSync('ui-sweep/report.md', md); console.log(md);
if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, md + '\n');
process.exit(worst < 90 ? 1 : 0);
