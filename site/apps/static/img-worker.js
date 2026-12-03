/* Image compressor worker for /apps (module worker). Encoders are jSquash (Apache-2.0, Squoosh codecs) self-hosted under
   vendor/jsquash/; decoding uses the browser's own createImageBitmap. Images never leave the device. */
const V = new URL('./vendor/jsquash/', import.meta.url).href;
/* WebAssembly SIMD test (same bytes as wasm-feature-detect) */
const SIMD = (() => { try { return WebAssembly.validate(new Uint8Array([0, 97, 115, 109, 1, 0, 0, 0, 1, 5, 1, 96, 0, 1, 123, 3, 2, 1, 0, 10, 10, 1, 8, 0, 65, 0, 253, 15, 253, 98, 11])); } catch (e) { return false; } })();
const OPT = {
  webp: { quality: 75, target_size: 0, target_PSNR: 0, method: 4, sns_strength: 50, filter_strength: 60, filter_sharpness: 0, filter_type: 1, partitions: 0, segments: 4, pass: 1, show_compressed: 0, preprocessing: 0, autofilter: 0, partition_limit: 0, alpha_compression: 1, alpha_filtering: 1, alpha_quality: 100, lossless: 0, exact: 0, image_hint: 0, emulate_jpeg_size: 0, thread_level: 0, low_memory: 0, near_lossless: 100, use_delta_palette: 0, use_sharp_yuv: 0 },
  jpeg: { quality: 75, baseline: false, arithmetic: false, progressive: true, optimize_coding: true, smoothing: 0, color_space: 3, quant_table: 3, trellis_multipass: false, trellis_opt_zero: false, trellis_opt_table: false, trellis_loops: 1, auto_subsample: true, chroma_subsample: 2, separate_chroma_quality: false, chroma_quality: 75 },
  avif: { quality: 50, qualityAlpha: -1, denoiseLevel: 0, tileColsLog2: 0, tileRowsLog2: 0, speed: 6, subsample: 1, chromaDeltaQ: false, sharpness: 0, tune: 0, enableSharpYUV: false, bitDepth: 8, lossless: false },
};
const MIME = { webp: 'image/webp', jpeg: 'image/jpeg', png: 'image/png', avif: 'image/avif' };
const mods = {};
function emsc(name) { return mods[name] || (mods[name] = import(V + name + '.js').then((m) => m.default({ noInitialRun: true }))); }
function bindgen(name) { return mods[name] || (mods[name] = import(V + name + '.js').then(async (m) => { await m.default(); return m; })); }

async function pixels(blob, o) {
  const bmp = await createImageBitmap(blob);
  let sx = 0, sy = 0, sw = bmp.width, sh = bmp.height;
  if (o.cover && o.w && o.h) {   /* centre-crop to the target aspect ratio first */
    const r = o.w / o.h;
    if (sw / sh > r) { const nw = Math.round(sh * r); sx = Math.round((sw - nw) / 2); sw = nw; } else { const nh = Math.round(sw / r); sy = Math.round((sh - nh) / 2); sh = nh; }
  }
  const c = new OffscreenCanvas(sw, sh), x = c.getContext('2d');
  if (o.fmt === 'jpeg') { x.fillStyle = '#ffffff'; x.fillRect(0, 0, sw, sh); }   /* JPEG has no transparency */
  x.drawImage(bmp, sx, sy, sw, sh, 0, 0, sw, sh);
  const ow = bmp.width, oh = bmp.height; bmp.close && bmp.close();
  return { img: x.getImageData(0, 0, sw, sh), ow, oh };
}
/* target size: cover -> exactly w x h; otherwise fit inside w x h, never upscale */
function target(w, h, o) {
  if (o.cover && o.w && o.h) return [o.w, o.h];
  let k = 1;
  if (o.w && w > o.w) k = Math.min(k, o.w / w);
  if (o.h && h > o.h) k = Math.min(k, o.h / h);
  return [Math.max(1, Math.round(w * k)), Math.max(1, Math.round(h * k))];
}
async function resize(img, W, H) {
  if (img.width === W && img.height === H) return img;
  const m = await bindgen('squoosh_resize');
  const out = m.resize(new Uint8Array(img.data.buffer), img.width, img.height, W, H, 3 /* lanczos3 */, true, true);
  return new ImageData(new Uint8ClampedArray(out.buffer, out.byteOffset, out.byteLength), W, H);
}
async function encode(img, fmt, q) {
  if (fmt === 'png') {
    const m = await bindgen('squoosh_oxipng');
    return m.optimise_raw(img.data, img.width, img.height, 2, false, true);
  }
  if (fmt === 'avif') {
    const m = await emsc('avif_enc');
    const out = m.encode(new Uint8Array(img.data.buffer), img.width, img.height, Object.assign({}, OPT.avif, { quality: q }));
    if (!out) throw new Error('avif encode failed');
    return out;
  }
  if (fmt === 'webp' && !SIMD) {   /* very old browsers without WebAssembly SIMD: the browser's own WebP encoder */
    const c = new OffscreenCanvas(img.width, img.height); c.getContext('2d').putImageData(img, 0, 0);
    return new Uint8Array(await (await c.convertToBlob({ type: 'image/webp', quality: q / 100 })).arrayBuffer());
  }
  const m = await emsc(fmt === 'webp' ? 'webp_enc_simd' : 'mozjpeg_enc');
  const out = m.encode(img.data, img.width, img.height, Object.assign({}, OPT[fmt], { quality: q }));
  if (!out) throw new Error(fmt + ' encode failed');
  return out;
}

self.onmessage = async (e) => {
  const { id, blob, fmt, q, w, h, cover, maxBytes } = e.data || {};
  try {
    const { img, ow, oh } = await pixels(blob, { fmt, cover, w, h });
    const [W, H] = target(img.width, img.height, { cover, w, h });
    const im = await resize(img, W, H);
    let qq = q || 75, bytes = await encode(im, fmt, qq);
    /* size cap (e.g. YouTube thumbnail <= 2 MB): lower the quality until it fits */
    for (let i = 0; maxBytes && bytes.byteLength > maxBytes && fmt !== 'png' && i < 8 && qq > 20; i++) {
      qq = Math.max(20, qq - 10);
      bytes = await encode(im, fmt, qq);
    }
    const out = new Blob([bytes], { type: MIME[fmt] });
    self.postMessage({ id, type: 'done', blob: out, w: W, h: H, ow, oh, q: qq });
  } catch (err) {
    self.postMessage({ id, type: 'error', msg: String((err && err.message) || err) });
  }
};
