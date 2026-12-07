// Diagnostic only (never fails a build): load a URL like Lighthouse mobile (412x823, 4x CPU, slow 4G), record every layout shift with its source nodes
// and before/after rectangles, and print them as annotations. Usage: node cls_probe.mjs URL [URL...]
import puppeteer from "puppeteer";
const urls = process.argv.slice(2);
const b = await puppeteer.launch({ headless: "new", args: ["--no-sandbox"] });
for (const u of urls) {
  const p = await b.newPage();
  await p.setViewport({ width: 412, height: 823, deviceScaleFactor: 1.75, isMobile: true, hasTouch: true });
  const c = await p.createCDPSession();
  await c.send("Emulation.setCPUThrottlingRate", { rate: 4 });
  await c.send("Network.emulateNetworkConditions", { offline: false, latency: 150, downloadThroughput: 1.6 * 1024 * 1024 / 8, uploadThroughput: 750 * 1024 / 8 });
  await p.evaluateOnNewDocument(() => {
    window.__ls = [];
    const d = n => !n ? "?" : n.nodeType === 1 ? n.tagName.toLowerCase() + (n.id ? "#" + n.id : "") + (n.className && n.className.baseVal === undefined ? "." + String(n.className).trim().split(/\s+/).slice(0, 2).join(".") : "") + ((n.getAttribute && n.getAttribute("data-ad")) ? "[ad]" : "") : "#text";
    new PerformanceObserver(l => l.getEntries().forEach(e => window.__ls.push({ v: +e.value.toFixed(4), t: Math.round(e.startTime), s: e.sources.map(s => d(s.node) + " y" + Math.round(s.previousRect.y) + "->" + Math.round(s.currentRect.y) + " h" + Math.round(s.previousRect.height) + "->" + Math.round(s.currentRect.height) + " w" + Math.round(s.previousRect.width) + "->" + Math.round(s.currentRect.width)) }))).observe({ type: "layout-shift", buffered: true });
  });
  await p.goto(u, { waitUntil: "load", timeout: 60000 });
  await new Promise(r => setTimeout(r, 3500));
  const ls = await p.evaluate(() => window.__ls);
  const tot = ls.reduce((a, x) => a + x.v, 0).toFixed(3);
  console.log(`::notice title=CLS probe ${new URL(u).pathname} total ${tot}::` + (ls.map(x => `${x.v} @${x.t}ms ${x.s.join(" | ")}`).join("%0A") || "no layout shifts"));
  await p.close();
}
await b.close();
