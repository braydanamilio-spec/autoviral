/* In-browser ML worker for /apps (module worker). Runs transformers.js pipelines off the main thread.
   Models come from huggingface.co once and stay in the browser's Cache API; inputs never leave the device. */
import { pipeline, env, RawImage } from './vendor/transformers.min.js';

env.allowLocalModels = false;
env.useBrowserCache = true;
/* ONNX Runtime wasm (~14 MB, MIT): the exact build transformers 4.3.2 pins, from jsDelivr, so the site stays small.
   The plain (non-asyncify) variant: CPU/wasm path, works in every browser with WebAssembly. */
const ORT = 'https://cdn.jsdelivr.net/npm/onnxruntime-web@1.31.0-dev.20260914-8d85527a0/dist/';
env.backends.onnx.wasm.wasmPaths = { mjs: ORT + 'ort-wasm-simd-threaded.mjs', wasm: ORT + 'ort-wasm-simd-threaded.wasm' };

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

self.onmessage = async (e) => {
  const { id, task, model, opts, input, args } = e.data || {};
  try {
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
