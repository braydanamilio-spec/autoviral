/* Smoke tests for the in-browser file tools, in Chromium + WebKit at 375 and 1280 px.
   The built site is served from disk through request interception on https://apps.test (no port, no server), so it runs
   the same on CI and on a laptop. Each test checks the REAL output, not just that the page loads.
   Usage: node site/apps/ci/smoke.mjs <built public dir> [tool ...]      (needs `playwright` installed)
   Env: BROWSERS=chromium,webkit  WIDTHS=375,1280 */
import { chromium, webkit } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const FX = path.join(HERE, '..', 'tests', 'fixtures');
const ROOT = path.resolve(process.argv[2] || path.join(HERE, '..', 'dist'));
const ONLY = process.argv.slice(3);
const ORIGIN = 'https://apps.test';
const TYPES = { html: 'text/html; charset=utf-8', js: 'text/javascript', mjs: 'text/javascript', css: 'text/css', json: 'application/json', wasm: 'application/wasm', svg: 'image/svg+xml', png: 'image/png', webmanifest: 'application/manifest+json', txt: 'text/plain' };
const fx = (f) => path.join(FX, f);

const MEDIA = process.env.MEDIA_ROOT && path.resolve(process.env.MEDIA_ROOT);   // staged media host (build_apps.stage_vendor)
async function serve(ctx) {
  if (MEDIA) await ctx.route('https://media.aistepguide.com/**', (route) => {
    const p = decodeURIComponent(new URL(route.request().url()).pathname), f = path.join(MEDIA, p);
    if (!f.startsWith(MEDIA) || !fs.existsSync(f)) return route.fulfill({ status: 404, body: 'not found' });
    route.fulfill({ status: 200, body: fs.readFileSync(f), headers: { 'content-type': TYPES[path.extname(f).slice(1)] || 'application/octet-stream', 'access-control-allow-origin': '*' } });
  });
  await ctx.route(ORIGIN + '/**', (route) => {
    let p = decodeURIComponent(new URL(route.request().url()).pathname);
    if (p.endsWith('/')) p += 'index.html';
    const f = path.join(ROOT, p);
    if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) return route.fulfill({ status: 404, body: 'not found' });
    route.fulfill({ status: 200, body: fs.readFileSync(f), headers: { 'content-type': TYPES[path.extname(f).slice(1)] || 'application/octet-stream', 'cache-control': 'no-store' } });
  });
}

/* each test: (page, lang prefix) -> string detail; throw on failure */
const TESTS = {
  'subtitle-studio': async (page) => {
    // a Windows file (BOM + CRLF) of the fixture; splitting off so the round trip must give back the same cues
    const want = fs.readFileSync(fx('sample.srt'), 'utf8').trim();
    await page.selectOption('#mx', '0');
    await page.setInputFiles('#file', { name: 'windows.srt', mimeType: 'application/x-subrip', buffer: Buffer.from('\ufeff' + want.replace(/\n/g, '\r\n') + '\r\n') });
    await page.selectOption('#fmt', 'vtt');
    await page.waitForFunction(() => document.querySelector('#out').value.startsWith('WEBVTT'));
    const vtt = await page.inputValue('#out');
    await page.fill('#inp', vtt);
    await page.selectOption('#fmt', 'srt');
    const srt = await page.inputValue('#out');
    const ws = (s) => s.replace(/\r\n/g, '\n').trim();   // whitespace only
    if (ws(srt) !== ws(want)) throw new Error('srt -> vtt -> srt differs:\n' + srt);
    await page.selectOption('#mx', '42');
    await page.selectOption('#fmt', 'ass');
    await page.check('#kar');
    const ass = await page.inputValue('#out');
    if (!/\{\\kf\d+\}/.test(ass)) throw new Error('no karaoke tags');
    const long = ass.split('\n').filter((l) => l.startsWith('Dialogue')).length;
    if (long < 4) throw new Error('long cue was not split (' + long + ' dialogue lines)');
    return 'round trip ok, ' + long + ' ASS lines with karaoke';
  },
  'image-compressor': async (page) => {
    const inSize = fs.statSync(fx('photo.png')).size;
    await page.selectOption('#fmt', 'webp');
    await page.setInputFiles('#file', fx('photo.png'));
    await page.click('#go');
    await page.waitForSelector('#list [data-d]', { timeout: 60000 });
    const out = await page.evaluate(async () => {
      const im = document.querySelector('#bb'); const b = await (await fetch(im.src)).blob();
      return { size: b.size, type: b.type, w: im.naturalWidth || im.width };
    });
    if (out.type !== 'image/webp') throw new Error('type ' + out.type);
    if (!(out.size > 0 && out.size < inSize)) throw new Error('webp ' + out.size + ' B not smaller than ' + inSize);
    // YouTube preset: exactly 1280x720 JPEG under 2 MB
    await page.selectOption('#pre', 'yt');
    await page.click('#go');
    await page.waitForFunction(() => /1280×720/.test(document.querySelector('#list').textContent), null, { timeout: 60000 });
    const yt = await page.evaluate(async () => { const b = await (await fetch(document.querySelector('#bb').src)).blob(); return { size: b.size, type: b.type }; });
    if (yt.type !== 'image/jpeg' || yt.size > 2e6) throw new Error('yt ' + JSON.stringify(yt));
    return 'webp ' + inSize + ' -> ' + out.size + ' B; YouTube 1280x720 jpeg ' + yt.size + ' B';
  },
  'pdf-toolkit': async (page) => {
    await page.setInputFiles('#file', [fx('sample.pdf'), fx('sample.pdf')]);
    await page.waitForFunction(() => document.querySelectorAll('#grid li').length === 6, null, { timeout: 30000 });
    await page.click('#grid [data-x="5"]');            // delete the last page
    await page.click('#grid [data-r="0"]');            // rotate page 1
    await page.click('#grid [data-m="1"][data-k="0"]'); // move it after page 2
    const count = async (dl) => {
      const b64 = fs.readFileSync(await dl.path()).toString('base64');
      return page.evaluate(async (b) => { const u = Uint8Array.from(atob(b), (c) => c.charCodeAt(0)); const d = await PDFLib.PDFDocument.load(u); return { n: d.getPageCount(), rot: d.getPages().map((p) => p.getRotation().angle) }; }, b64);
    };
    let [dl] = await Promise.all([page.waitForEvent('download'), page.click('#save')]);
    const merged = await count(dl);
    if (merged.n !== 5) throw new Error('merged page count ' + merged.n);
    if (merged.rot[1] !== 90 || merged.rot[0] !== 0) throw new Error('rotation/order ' + JSON.stringify(merged.rot));
    await page.check('#grid [data-s="0"]'); await page.check('#grid [data-s="2"]');
    [dl] = await Promise.all([page.waitForEvent('download'), page.click('#split')]);
    const split = await count(dl);
    if (split.n !== 2) throw new Error('split page count ' + split.n);
    [dl] = await Promise.all([page.waitForEvent('download'), page.click('#img')]);
    const png = fs.readFileSync(await dl.path());
    if (png.slice(1, 4).toString() !== 'PNG' || png.length < 2000) throw new Error('page image not a PNG');
    return 'merge 6->5 pages, rotate+reorder ok, split 2 pages, page PNG ' + png.length + ' B';
  },
  'qr-code': async (page) => {
    const want = 'https://aistepguide.com/smoke-test?q=xin chào thế giới مرحبا';
    await page.fill('#txt', want);
    await page.waitForTimeout(500);
    await page.waitForSelector('#qr canvas');
    const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#png')]);
    const png = fs.readFileSync(await dl.path());
    if (png.slice(1, 4).toString() !== 'PNG') throw new Error('download is not a PNG');
    await page.click('#chk');
    await page.waitForFunction(() => /✓|!/.test(document.querySelector('#gm').textContent), null, { timeout: 30000 });
    const chk = await page.textContent('#gm');
    if (!chk.startsWith('✓')) throw new Error('self-test failed: ' + chk);
    await page.click('#ts');
    const scan = async (file) => {
      const n = await page.locator('#res li').count();
      await page.setInputFiles('#img', file);
      await page.waitForFunction((k) => document.querySelectorAll('#res li').length > k, n, { timeout: 30000 });
      return page.textContent('#res li:first-child code');
    };
    const got = await scan({ name: 'made.png', mimeType: 'image/png', buffer: png });
    if (got !== want) throw new Error('decoded ' + JSON.stringify(got));
    const fixture = await scan(fx('qr.png'));
    if (fixture !== 'https://aistepguide.com/vi/apps/qr-code/') throw new Error('fixture decoded ' + JSON.stringify(fixture));
    return 'generated PNG ' + png.length + ' B decodes to the same text; fixture QR ok';
  },
};
const PAGES = { en: '', vi: '/vi', ar: '/ar' };

const browsers = (process.env.BROWSERS || 'chromium,webkit').split(',');
const widths = (process.env.WIDTHS || '375,1280').split(',').map(Number);
const tools = Object.keys(TESTS).filter((t) => !ONLY.length || ONLY.includes(t));
let fail = 0;
for (const bn of browsers) {
  const browser = await ({ chromium, webkit })[bn].launch();
  for (const w of widths) {
    for (const t of tools) {
      const lang = w === 375 ? 'ar' : bn === 'webkit' ? 'vi' : 'en';   // cover RTL on mobile, vi + en on desktop
      const ctx = await browser.newContext({ viewport: { width: w, height: w === 375 ? 812 : 900 }, serviceWorkers: 'block' });
      await serve(ctx);
      const page = await ctx.newPage(), errs = [];
      page.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
      page.on('pageerror', (e) => errs.push(String(e)));
      const t0 = Date.now();
      let res;
      try {
        await page.goto(ORIGIN + PAGES[lang] + '/apps/' + t + '/', { waitUntil: 'load' });
        const over = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
        if (over > 1) throw new Error('horizontal overflow ' + over + 'px');
        res = await TESTS[t](page);
        const bad = errs.filter((e) => !/Parameter not found/.test(e));
        if (bad.length) throw new Error('console errors: ' + bad.slice(0, 3).join(' | '));
        console.log('ok   %s %s %d %s  %s (%d ms)', bn, lang, w, t, res, Date.now() - t0);
      } catch (e) {
        fail++;
        console.log('FAIL %s %s %d %s  %s', bn, lang, w, t, String(e.message || e).split('\n').slice(0, 4).join(' / '));
        fs.mkdirSync(path.join(HERE, 'smoke'), { recursive: true });
        await page.screenshot({ path: path.join(HERE, 'smoke', `${t}-${bn}-${w}.png`), fullPage: true }).catch(() => {});
      }
      await ctx.close();
    }
  }
  await browser.close();
}
console.log(fail ? `FAIL ${fail} smoke test(s)` : 'ok all smoke tests');
process.exit(fail ? 1 : 0);
