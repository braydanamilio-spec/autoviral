Self-hosted, unmodified third-party file (fetched by build_apps.py from registry.npmjs.org at build time, sha256-pinned; not committed) for the in-browser ML tools (served at /apps/assets/vendor/):
- transformers.min.js: @huggingface/transformers 4.3.2 (Apache-2.0, LICENSE-transformers.txt), from registry.npmjs.org
- tesseract.min.js, worker.min.js: tesseract.js 7.0.0 (Apache-2.0), from registry.npmjs.org. Its wasm core (tesseract.js-core 7.0.0) and language data (@tesseract.js-data/<lang> 1.0.0, 4.0.0_best_int, SHA-256 checked in the tool) load from cdn.jsdelivr.net at pinned versions.
The ONNX Runtime wasm (onnxruntime-web 1.31.0-dev.20260914-8d85527a0, MIT, the exact build transformers 4.3.2 pins) loads from cdn.jsdelivr.net, pinned in ml-worker.js, to keep the site under its 80 MB budget.
Models are fetched by the browser from huggingface.co at first use and cached there (Cache API); nothing is uploaded.
