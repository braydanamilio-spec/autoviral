Self-hosted, unmodified third-party files (fetched by build_apps.py from registry.npmjs.org at build time, sha256-pinned; not committed) for the in-browser ML tools (served at /apps/assets/vendor/):
- transformers.min.js: @huggingface/transformers 4.3.2 (Apache-2.0, LICENSE-transformers.txt)
- ort-wasm-simd-threaded.mjs: onnxruntime-web 1.31.0-dev.20260914-8d85527a0 (MIT), the JS glue of the build transformers 4.3.2 pins. Its 14 MB .wasm is fetched by ml-worker.js from cdn.jsdelivr.net at the same pinned version and checked against its SHA-256 before use.
- tesseract.min.js, worker.min.js: tesseract.js 7.0.0 (Apache-2.0, LICENSE-tesseract.txt)
- tesseract-core-simd-lstm.wasm.js: tesseract.js-core 7.0.0 (Apache-2.0), the only core variant used (WebAssembly SIMD, LSTM engine)
Language data for OCR (@tesseract.js-data/<lang> 1.0.0, 4.0.0_best_int) and the models for the other tools load in the browser at first use (jsDelivr / huggingface.co), are SHA-256 checked where we pin them, and are cached there. Nothing is uploaded.
