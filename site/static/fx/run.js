// Tiny pixel-reward player (site code, MIT-free of pixelfx internals): one canvas overlay, one effect, removed when done.
import { createFrame, clearFrame, createFx, composite } from "./core/index.js";
const SITE = {
  confetti: ["#6fb6cc", "#d9bd6a", "#79c295", "#b3a4d6", "#ea8d99", "#8fb4c8", "#92cadb"],
  gem: ["#0c2530", "#14414f", "#1f6479", "#2e8aa6", "#6fb6cc", "#92cadb", "#c9e6ef", "#ffffff"],
  heart: ["#2a0f18", "#4d1a2b", "#7a2a43", "#b04561", "#ea8d99", "#f4b8c0", "#fbdfe2", "#ffffff"],
};
const FX = {confetti: ["./ui/confetti.js", "confetti"], gem: ["./pickups/gem-spin.js", "gem"], heart: ["./pickups/heart-pickup.js", "heart"]};
export async function play(kind) {
  const [path, pal] = FX[kind] || FX.confetti, mod = await import(path), [w, h] = mod.meta.size, [ox, oy] = mod.meta.origin || [w / 2, h / 2];
  const cv = document.createElement("canvas"), ctx = cv.getContext("2d");
  cv.width = w; cv.height = h; cv.setAttribute("aria-hidden", "true");
  cv.style.cssText = "position:fixed;z-index:60;pointer-events:none;bottom:12px;inset-inline-end:8px;width:min(" + w * 2 + "px,60vw);aspect-ratio:" + w + "/" + h + ";image-rendering:pixelated";
  if (kind === "confetti") cv.style.cssText += ";inset-inline-end:auto;left:50%;transform:translateX(-50%);width:min(" + w * 2 + "px,96vw)";
  document.body.appendChild(cv);
  const frame = createFrame(w, h), img = new ImageData(w, h), fx = createFx(mod, {x: ox, y: oy, palette: SITE[pal], seed: Date.now() & 255});
  const limit = mod.meta.loop ? 1.8 : mod.meta.duration; let last = performance.now(), stopped = false, t = 0;
  await new Promise(function (res) {
    (function tick(now) {
      const dt = Math.min(0.05, (now - last) / 1000); last = now; t += dt;
      fx.update(dt); if (t > limit && !stopped) { fx.stop(); stopped = true; }
      clearFrame(frame); fx.draw(frame); composite(frame, img.data, null); ctx.putImageData(img, 0, 0);
      if (fx.done()) res(); else requestAnimationFrame(tick);
    })(last);
  });
  cv.remove();
}
