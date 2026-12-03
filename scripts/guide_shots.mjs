// Guide images (CI only): capture the official UI/doc images an article lists in front matter `shots:`,
// annotate them (site accent highlight + arrow), encode AVIF + WebP at 400/800/1200 (never upscaled),
// and build the 16:9 framed thumbnail (= og:image) from the `thumb:` shot.
// Usage: node scripts/guide_shots.mjs site/content/vi/articles/<slug>.md [--live url1,url2 --out dir]
// Front matter:
//   shots: <url>|<css selector>|<nth>|<mark x,y,w,h as 0..1 fractions or empty>|<alt text>|<source name>;;...
//   thumb: 1   (1-based shot index used for the card thumbnail + og:image)
// Output: site/static/guides/<lang>-<slug>/{shot-N-W.avif,shot-N-W.webp,thumb-W.*,og.jpg,meta.json}
import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';
import sharp from 'sharp';

const ACC = '#22d3ee';                       // site --acc (dark theme)
const BG = '#0a0e1a', BD = '#243049';        // site --bg / --bd
const CAT = { basics: '#22d3ee', prompting: '#c084fc', 'agents-tools': '#fb923c', workflows: '#60a5fa' };  // build.py CAT_COLOR
const WIDTHS = [400, 800, 1200];
const THUMB_MAX = 60 * 1024;

const args = process.argv.slice(2);
if (args[0] === '--live') {               // before/after page shots of the live site at 375 + 1280
  const urls = args[1].split(','), out = args[3] || 'live-shots';
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  for (const [w, h, tag] of [[375, 812, '375'], [1280, 900, '1280']]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: w < 500 ? 2 : 1, colorScheme: 'dark', isMobile: w < 500 });
    for (const u of urls) {
      const p = await ctx.newPage();
      await p.goto(u, { waitUntil: 'networkidle', timeout: 60000 });
      await p.evaluate(async () => { document.documentElement.style.scrollBehavior = 'auto'; for (let y = 0; y < document.body.scrollHeight; y += 600) { scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); } scrollTo(0, 0); });
      await p.waitForFunction(() => scrollY === 0);
      await p.evaluate(() => Promise.all([...document.images].map(i => { i.loading = 'eager'; return i.decode().catch(() => {}); })));
      await p.waitForFunction(() => [...document.images].every(i => i.complete), null, { timeout: 20000 }).catch(() => {});
      await p.evaluate(() => document.querySelectorAll('body *').forEach(e => { if (getComputedStyle(e).position === 'fixed') e.style.visibility = 'hidden'; }));   // bottom nav etc. would float mid-page in a full-page shot
      await p.waitForTimeout(600);
      const name = u.replace(/^https?:\/\/[^/]+/, '').replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '') || 'home';
      await p.screenshot({ path: `${out}/${name}-${tag}.jpg`, type: 'jpeg', quality: 72, fullPage: true, clip: { x: 0, y: 0, width: w, height: Math.min(await p.evaluate(() => document.documentElement.scrollHeight), w < 500 ? 2400 : 1800) } });
      await p.close();
    }
    await ctx.close();
  }
  await b.close();
  process.exit(0);
}

const file = args[0];
const raw = fs.readFileSync(file, 'utf8');
const fm = Object.fromEntries(raw.split('\n---')[0].split('\n').filter(l => l.includes(':')).map(l => [l.slice(0, l.indexOf(':')).trim(), l.slice(l.indexOf(':') + 1).trim()]));
const lang = file.split(path.sep).slice(-3)[0];
const slug = path.basename(file, '.md');
const outDir = path.join('site', 'static', 'guides', `${lang}-${slug}`);
fs.mkdirSync(outDir, { recursive: true });
const shots = (fm.shots || '').split(';;').filter(Boolean).map(s => {
  const [url, sel, nth, mark, alt, src] = s.split('|').map(x => (x || '').trim());
  return { url, sel, nth: +nth || 0, mark: mark ? mark.split(',').map(Number) : null, alt, src };
});
if (!shots.length) throw new Error('no shots: in front matter of ' + file);
const color = CAT[fm.category] || ACC;
const today = new Date().toISOString().slice(0, 10);

function annotate(w, h, m) {                  // highlight box + arrow from the nearest free side
  if (!m) return null;
  const [x, y, bw, bh] = [m[0] * w, m[1] * h, m[2] * w, m[3] * h];
  const s = Math.max(2, Math.round(w / 300));
  const cy = y + bh / 2;
  const sp = { l: x, r: w - x - bw, t: y, b: h - y - bh };        // free space around the box
  const fromRight = sp.r >= sp.l;
  const tx = fromRight ? x + bw + 6 * s : x - 6 * s;
  const dx = Math.min(42 * s, (fromRight ? sp.r : sp.l) - 12 * s);
  const vert = Math.max(sp.t, sp.b) >= 34 * s;                     // room for a diagonal arrow, else horizontal
  const fromBelow = sp.b >= sp.t;
  const ty = vert ? (fromBelow ? y + bh - 4 * s : y + 4 * s) : cy;
  const sx = tx + (fromRight ? dx : -dx), sy = vert ? ty + (fromBelow ? 26 : -26) * s : cy;
  const ang = Math.atan2(ty - sy, tx - sx), L = 9 * s;
  const head = [[tx, ty], [tx - L * Math.cos(ang - 0.5), ty - L * Math.sin(ang - 0.5)], [tx - L * Math.cos(ang + 0.5), ty - L * Math.sin(ang + 0.5)]];
  return Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}">
<rect x="${x}" y="${y}" width="${bw}" height="${bh}" rx="${4 * s}" fill="${ACC}" fill-opacity=".10" stroke="${ACC}" stroke-width="${1.5 * s}"/>
${vert ? `<line x1="${sx}" y1="${sy}" x2="${tx}" y2="${ty}" stroke="${ACC}" stroke-width="${1.5 * s}" stroke-linecap="round"/><polygon points="${head.map(p => p.join(',')).join(' ')}" fill="${ACC}"/>` : ''}</svg>`);
}

async function encode(buf, base, widths) {
  const meta = await sharp(buf).metadata();
  const ws = widths.filter(w => w <= meta.width);
  if (!ws.length) ws.push(meta.width);
  for (const w of ws) {
    const r = sharp(buf).resize({ width: w });
    await r.clone().avif({ quality: 52, effort: 6 }).toFile(`${base}-${w}.avif`);
    await r.clone().webp({ quality: 74 }).toFile(`${base}-${w}.webp`);
  }
  return { widths: ws, w: meta.width, h: meta.height };
}

const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 3, colorScheme: 'dark', locale: 'en-US' });
const out = { lang, slug, captured: today, shots: [], thumb: null };
const rawShots = [];
for (const [i, s] of shots.entries()) {
  const p = await ctx.newPage();
  await p.goto(s.url, { waitUntil: 'load', timeout: 60000 });
  await p.waitForTimeout(2500);
  for (const t of ['Decline all', 'Reject all', 'Accept only essential']) {   // most private choice on consent banners
    const b = p.getByRole('button', { name: t });
    if (await b.count()) { await b.first().click().catch(() => {}); break; }
  }
  const loc = p.locator(s.sel).nth(s.nth);
  await loc.scrollIntoViewIfNeeded();
  await p.waitForFunction(e => !e.tagName.match(/IMG/) || (e.complete && e.naturalWidth > 0), await loc.elementHandle(), { timeout: 20000 });
  await p.evaluate(() => document.querySelectorAll('body *').forEach(e => { const c = getComputedStyle(e).position; if (c === 'fixed' || c === 'sticky') e.style.visibility = 'hidden'; }));
  await p.waitForTimeout(400);
  let png = await loc.screenshot({ type: 'png' });
  const m = await sharp(png).metadata();
  const ov = annotate(m.width, m.height, s.mark);
  if (ov) png = await sharp(png).composite([{ input: ov }]).png().toBuffer();
  rawShots.push(png);
  const enc = await encode(png, path.join(outDir, `shot-${i + 1}`), WIDTHS);
  out.shots.push({ n: i + 1, ...enc, alt: s.alt, src: s.src, url: s.url, mark: !!s.mark });
  await p.close();
}
await browser.close();

// thumbnail: 16:9 crop of the chosen shot (centred on its mark), subtle frame tinted by the category colour
const ti = Math.max(1, +fm.thumb || 1) - 1;
const sh = shots[ti], src = rawShots[ti], sm = await sharp(src).metadata();
let cw = sm.width, ch = Math.round(cw * 9 / 16);
if (ch > sm.height) { ch = sm.height; cw = Math.round(ch * 16 / 9); }
const fx = sh.mark ? sh.mark[0] + sh.mark[2] / 2 : 0.5, fy = sh.mark ? sh.mark[1] + sh.mark[3] / 2 : 0.5;
const left = Math.min(Math.max(0, Math.round(fx * sm.width - cw / 2)), sm.width - cw);
const top = Math.min(Math.max(0, Math.round(fy * sm.height - ch / 2)), sm.height - ch);
const W = 1200, H = 675, P = 22, R = 14;
const wide = !sh.mark && Math.abs(Math.log((sm.width / sm.height) / (16 / 9))) > 0.25;   // wide/tall diagram without a mark: show it whole, never crop
const inner = await (wide ? sharp(src).resize(W - 2 * P - 48, H - 2 * P - 48, { fit: 'contain', background: BG }).extend({ top: 24, bottom: 24, left: 24, right: 24, background: BG })
  : sharp(src).extract({ left, top, width: cw, height: ch }).resize(W - 2 * P, H - 2 * P, { fit: 'cover' }))
  .composite([{ input: Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${W - 2 * P}" height="${H - 2 * P}"><rect width="100%" height="100%" rx="${R}" fill="#fff"/></svg>`), blend: 'dest-in' }]).png().toBuffer();
const frame = Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}"><defs><radialGradient id="g" cx="12%" cy="0%" r="90%"><stop offset="0" stop-color="${color}" stop-opacity=".45"/><stop offset="1" stop-color="${color}" stop-opacity="0"/></radialGradient></defs>
<rect width="${W}" height="${H}" fill="${BG}"/><rect width="${W}" height="${H}" fill="url(#g)"/>
<rect x="${P - 1}" y="${P - 1}" width="${W - 2 * P + 2}" height="${H - 2 * P + 2}" rx="${R + 1}" fill="none" stroke="${BD}" stroke-width="2"/></svg>`);
const thumb = await sharp(frame).composite([{ input: inner, left: P, top: P }]).png().toBuffer();
for (const w of [400, 800]) {
  const h = Math.round(w * 9 / 16);
  let q = 70;
  for (;;) {
    const wb = await sharp(thumb).resize(w, h).webp({ quality: q }).toBuffer();
    if (wb.length <= THUMB_MAX || q <= 40) { fs.writeFileSync(path.join(outDir, `thumb-${w}.webp`), wb); break; }
    q -= 6;
  }
  await sharp(thumb).resize(w, h).avif({ quality: 50, effort: 6 }).toFile(path.join(outDir, `thumb-${w}.avif`));
}
await sharp(thumb).resize(1200, 630, { fit: 'cover' }).jpeg({ quality: 80, mozjpeg: true }).toFile(path.join(outDir, 'og.jpg'));
out.thumb = { n: ti + 1, widths: [400, 800], w: 800, h: 450 };
for (const f of fs.readdirSync(outDir)) if (f.startsWith('thumb-800.webp') && fs.statSync(path.join(outDir, f)).size > THUMB_MAX) throw new Error('thumb > 60 KB');
fs.writeFileSync(path.join(outDir, 'meta.json'), JSON.stringify(out, null, 1) + '\n');
const tot = fs.readdirSync(outDir).reduce((a, f) => a + fs.statSync(path.join(outDir, f)).size, 0);
console.log(`${outDir}: ${fs.readdirSync(outDir).length} files, ${(tot / 1024).toFixed(0)} KB`);
