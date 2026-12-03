Self-hosted, unmodified third-party files (fetched by build_apps.py from registry.npmjs.org at build time, sha256-pinned; not committed) for the in-browser ML tools (served at /apps/assets/vendor/):
- transformers.min.js: @huggingface/transformers 4.3.2 (Apache-2.0, LICENSE-transformers.txt), from registry.npmjs.org
- ort-wasm-simd-threaded.jsep.{mjs,wasm}: onnxruntime-web 1.31.0-dev.20260914-8d85527a0 (MIT), the exact build transformers 4.3.2 pins
Models are fetched by the browser from huggingface.co at first use and cached there (Cache API); nothing is uploaded.
