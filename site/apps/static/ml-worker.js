/* In-browser ML worker for /apps (module worker). Runs transformers.js pipelines off the main thread.
   Models come from huggingface.co once and stay in the browser's Cache API; inputs never leave the device. */
/* vendor base: same-origin ./vendor/ or the media host, passed by apps.js as ?vb= */
const VB = new URL(new URL(import.meta.url).searchParams.get('vb') || './vendor/', import.meta.url).href;
const early = []; self.onmessage = (e) => early.push(e);   /* keep messages that arrive while the library loads */
const { pipeline, env, RawImage } = await import(VB + 'transformers.min.js');

env.allowLocalModels = false;
env.useBrowserCache = true;
/* ONNX Runtime Web 1.31.0-dev.20260914-8d85527a0 (MIT), the exact build transformers 4.3.2 pins, plain CPU variant.
   The small JS glue is self-hosted (script-src stays 'self'); only the 14 MB .wasm comes from jsDelivr at a pinned URL,
   is checked against its SHA-256 before WebAssembly sees it, and is kept in this browser's Cache API. */
const ORT_WASM = 'https://cdn.jsdelivr.net/npm/onnxruntime-web@1.31.0-dev.20260914-8d85527a0/dist/ort-wasm-simd-threaded.wasm';
const ORT_SHA = '06ba057753da3847e4c24f02d91ab133455b0817c69a44993a9a53a2146df9e3';
env.useWasmCache = false;
env.backends.onnx.wasm.wasmPaths = { mjs: VB + 'ort-wasm-simd-threaded.mjs' };
const hex = (b) => Array.from(new Uint8Array(b), (x) => x.toString(16).padStart(2, '0')).join('');
let runtime = null;
function wasm(id) {
  if (!runtime) runtime = (async () => {
    const c = self.caches ? await caches.open('ml-runtime').catch(() => null) : null;
    let r = c && await c.match(ORT_WASM);
    let buf;
    if (r) buf = await r.arrayBuffer();
    else {
      r = await fetch(ORT_WASM);
      if (!r.ok) throw new Error('runtime HTTP ' + r.status);
      const total = +r.headers.get('content-length') || 14264838, parts = [];
      let n = 0;
      const rd = r.body.getReader();
      for (;;) {
        const x = await rd.read();
        if (x.done) break;
        parts.push(x.value); n += x.value.length;
        self.postMessage({ id, type: 'progress', p: { status: 'progress', file: 'ort-wasm-simd-threaded.wasm', loaded: n, total } });
      }
      const u = new Uint8Array(n); let o = 0;
      for (const p of parts) { u.set(p, o); o += p.length; }
      buf = u.buffer;
    }
    if (hex(await crypto.subtle.digest('SHA-256', buf)) !== ORT_SHA) { if (c) c.delete(ORT_WASM); throw new Error('runtime integrity check failed'); }
    if (c && !(await c.match(ORT_WASM))) c.put(ORT_WASM, new Response(buf.slice(0), { headers: { 'content-type': 'application/wasm' } })).catch(() => {});
    env.backends.onnx.wasm.wasmBinary = buf;
  })().catch((e) => { runtime = null; throw e; });
  return runtime;
}

const pipes = {};

function load(id, task, model, opts) {
  const key = task + '|' + model + '|' + JSON.stringify(opts || {});
  if (!pipes[key]) {
    pipes[key] = pipeline(task, model, Object.assign({}, opts, {
      progress_callback: (p) => self.postMessage({ id, type: 'progress', p: { status: p.status, file: p.file, loaded: p.loaded, total: p.total } }),
    })).catch((e) => { delete pipes[key]; throw e; });
  }
  return pipes[key];
}

const handle = async (e) => {
  const { id, task, model, opts, input, args } = e.data || {};
  try {
    await wasm(id);
    const pipe = await load(id, task, model, opts);
    self.postMessage({ id, type: 'ready' });
    if (input == null) { self.postMessage({ id, type: 'done', out: null }); return; }
    let out;
    if (task === 'background-removal') {
      const img = await RawImage.fromBlob(input);
      const res = await pipe(img);
      const r = Array.isArray(res) ? res[0] : res;
      out = { blob: await r.toBlob('image/png'), w: r.width, h: r.height };
    } else {
      out = await pipe(input, args || {});
    }
    self.postMessage({ id, type: 'done', out });
  } catch (err) {
    self.postMessage({ id, type: 'error', msg: String((err && err.message) || err) });
  }
};
self.onmessage = handle;
early.splice(0).forEach(handle);
