# Indonesian glossary and style rules (aistepguide.com)

Built 2026-12-08 from the real Indonesian text, not from a wish list.

**Corpus:** `site/content/id/articles/*.md` (85), `pages/*.md` (12), `resources/*.md` (10). Body prose is what `scripts/article_qa.py lang id` lints: front matter, fenced code, inline code, URLs and link targets stripped, link *text* kept (English source titles in link text add a few English hits). Front matter is only checked for English sentences (6 `value:` fields are still English). Counts are raw regex matches ("hits, files") on that prose, front matter excluded; rerun before relying on an exact number. Indonesian UI strings live in `site/strings.id.json` (there is no `site/apps/i18n/id.json`).

How to use: write the **Preferred** form. A **Discouraged** variant is a QA warning. Product UI labels, plan names (Free, Plus, Pro), API parameter names and source titles stay as the vendor writes them. Indonesian keeps English technical loanwords in plain Latin script, **no italics** (0 italic terms; the only `*...*` is the label pattern in the glossary article) and **no plural -s** (token, prompt, agen, never tokens, prompts, agents). Verbs built on a loanword take a hyphen: **di-commit**, **meng-encode**, **di-cache** (35 correct uses; 4 unhyphenated "dicommit" are fixed by the same rule).

---

## 1. Terms

| # | Concept | Preferred | Discouraged / forbidden (count) | Count of preferred | Example |
|---|---|---|---|---|---|
| 1 | agent | **agen**, **agen AI** on first mention and in titles | agent / AI agent as normal prose (32 in 13 files, 6 "AI agent"; plural agents 3), agentik (1) | agen 102 in 24 files, agen AI 18 in 12 | Agen AI memilih langkah berikutnya sendiri. |
| 2 | token | **token** (no plural -s); **token input** / **token output** for billed tokens | tokens (4 in 3 files); token masukan / token keluaran (9 in 5 files) | token ~237 in 43 files; token input 14, token output 7 | Satu kata panjang bisa terdiri dari beberapa token. |
| 3 | prompt | **prompt** (Latin, no -s) | prompts (4 in 2 files), promp / promt (0) | prompt 381 in 75 files | Prompt yang baik menyebut peran, tugas, dan format. |
| 4 | system prompt | **system prompt** (Latin) | prompt sistem, pesan sistem (0), instruksi sistem (2), System prompt only at sentence start (3) | system prompt 19 in 12 files | Taruh aturan tetap di system prompt. |
| 5 | context window | **jendela konteks** | context window (7 in 6 files), jendela kontekstual (0) | 40 in 28 files | Jendela konteks adalah batas, bukan target. |
| 6 | hallucination | **halusinasi**, **halusinasi AI**; verb **berhalusinasi** | hallucination (1 in the glossary article, as headword gloss) | halusinasi 63 in 42 files | Halusinasi terdengar meyakinkan. |
| 7 | LLM | **LLM**; first mention **model bahasa besar (LLM)** | LLMs (0), large language model alone (5 in 3, ok once as gloss) | LLM 41 in 14, model bahasa besar 5 | LLM memprediksi token berikutnya. |
| 8 | AI | **AI**; "AI" in names (AI Step Guide); **AI generatif** | kecerdasan buatan spelled out (5 in 4, fine once as gloss); kecerdasan artifisial (0) | AI 1.291 in 105 files; AI generatif 9 in 5 | Memakai AI dengan aman. |
| 9 | RAG | **RAG**; first mention **retrieval-augmented generation (RAG)** | RAGs (0), generasi dengan pengambilan (0) | RAG 57 in 14, retrieval-augmented generation 6 | RAG mencari bagian dokumen sebelum menjawab. |
| 10 | fine-tuning | **fine-tuning** (hyphen) | fine tuning, finetuning, fine-tune (0); penyetelan only as gloss (3 in 2 files) | 8 in 4 files | Coba prompt dulu sebelum fine-tuning. |
| 11 | embedding | **embedding** (no -s); verb **meng-embed** | embeddings (1), pembenaman (0) | embedding 38 in 6 | Setiap potongan diubah menjadi embedding. |
| 12 | vector database | **basis data vektor** | database vektor (1), vector database / store (1) | basis data vektor 3 | Untuk prototipe Anda tidak butuh basis data vektor. |
| 13 | chunk | **chunk** in RAG contexts; **potongan** for plain pieces | chunks (0); both are used in RAG text (chunk 15 in 2 files, potongan 53 in 17 files, mostly the plain sense) | chunk 15, potongan 53 | Taruh chunk terbaik di depan. |
| 14 | workflow | **alur kerja** | workflow as normal noun (15 in 7 files), alur-kerja, alur otomasi (0) | alur kerja 49 in 29 files | Webhook memulai alur kerja di n8n. |
| 15 | caching | **prompt caching** (feature), **cache** (noun), **caching** (general) | Prompt Caching, prompt-caching, caching prompt, penyimpanan sementara prompt (0) | prompt caching 15 in 10; cache 48 in 9; caching 54 in 14 | Dengan prompt caching, input berulang jadi lebih murah. |
| 16 | prompt injection | **prompt injection** (Latin) | injeksi prompt, suntikan prompt (0) | 28 in 23 files | Perlakukan teks luar sebagai data, bukan perintah. |
| 17 | prompt engineering | **prompt engineering**; verb phrase **menulis prompt** | rekayasa prompt, teknik prompt (0) | prompt engineering 31 in 24; menulis prompt 35 in 34 | Dasar-dasar prompt engineering. |
| 18 | checklist | **daftar periksa** in prose; **Checklist** as the name of the resource type (7 of 10 resource titles, UI strings) | cek list, check list, daftar cek, daftar centang (0) | daftar periksa 44 in 32; checklist 28 in 24 | Daftar periksa itu muat di satu halaman. |
| 19 | cheat sheet | **lembar contekan** (resource titles "Lembar Contekan ...") | cheat sheet / cheat-sheet in body (3 files) and in UI strings (hero_sub, res_sub; align them) | lembar contekan 12 in 10 | Lembar contekan token AI. |
| 20 | API key | **API key**; later mentions **key** or **kunci** | kunci API (8 in 5 files), kunci api, key API (0) | API key 27 in 12; bare key 86 in 16 | Satu API key per penggunaan, jangan masuk repositori. |
| 21 | tool | **alat**, **alat AI** | tools / tool in prose (123 in 36 files; "tools AI" 33 in 25); keep Latin only in "tool use" / product names | alat 495 in 88; alat AI 45 in 32 | Setiap pemanggilan alat mengirim ulang riwayat. |
| 22 | tool use / function calling | **pemanggilan alat** (model side), **function calling** (feature) | panggilan alat, tool use, tool calling (5 in 3 and 2 in 2); pemanggilan fungsi (0) | pemanggilan alat 5 in 3; function calling 4 in 3 | Function calling memungkinkan model meminta alat. |
| 23 | rate limit | **rate limit** (API); **batas pemakaian** (consumer plans) | batas laju (1), batas tarif, batas kecepatan, batas permintaan (0) | rate limit 5 in 4; batas pemakaian 6 in 6 | Hormati Retry-After setelah kena rate limit. |
| 24 | retry / backoff | **retry** and **backoff** (Latin) | percobaan ulang 9 in 4 files, coba ulang 3 in 2 (tolerated, near even with retry 14 in 4) | retry 14, backoff 5 | Retry dengan backoff eksponensial. |
| 25 | request | **permintaan**; **request** tolerated in API prose | none flagged | permintaan 120 in 47; request 14 in 6 | Ulangi permintaan dengan jeda yang makin panjang. |
| 26 | input / output | **masukan** / **keluaran** in general prose; **input** / **output** in billing tables and "token input/output" | none flagged (both sets ~equal: input 70, masukan 57, output 45, keluaran 89) | keluaran 89 in 47 | Keluaran alat adalah input yang tak tepercaya. |
| 27 | free plan | **paket gratis**, **paket berbayar** | tingkat gratis (4 in 2), free tier, plan gratis, paket Free (0) | paket gratis 36 in 14; berbayar 43 | Pahami harga sebenarnya di balik paket gratis. |
| 28 | free (adj.) | **gratis** | cuma-cuma (0) | 243 in 65 | Alat AI gratis untuk mengedit video. |
| 29 | cost / price | **biaya** (cost), **harga** (price) | cost (0) | biaya 57 in 34; harga 98 in 36 | Biaya bertambah di setiap langkah. |
| 30 | file / folder | **berkas** and **file** both live; **folder** | no flag: file 264 in 37, berkas 216 in 40 (stay consistent inside one article) | folder 48 in 18 | Simpan berkas asli Anda. |
| 31 | link | **tautan** | link (0 in prose) | tautan 77 in 31 | Salin tautan. |
| 32 | upload / download | **unggah** / **unduh** | upload, download (0) | unggah 23 in 14; unduh 11 in 7 | Mengunggah berkas mengirimnya ke pihak ketiga. |
| 33 | email | **email** | e-mail, surel, surat elektronik (0) | email 82 + Email 8, in 32 files | Menulis email dengan AI. |
| 34 | app | **aplikasi** | app (0) | aplikasi 168 in 44 | Periksa siapa penerbit aplikasinya. |
| 35 | phone / computer | **ponsel**, **komputer**, **laptop** | smartphone, handphone, HP (0) | ponsel 28, komputer 37, laptop 10 | Berjalan di komputer Anda, tanpa internet. |
| 36 | browser | **browser** | peramban (23 in 5 files; legal pages use browser) | browser 63 in 15 | Alat ini berjalan di browser. |
| 37 | script | **skrip** | script (12 in 2 files) | skrip 70 in 35 | Skrip ini hanya memakai pustaka standar. |
| 38 | template | **templat** | template (16 in 5 files) | templat 28 in 13 | Templat yang bisa dipakai ulang. |
| 39 | settings | **pengaturan** | setelan (16 in 5), settings (1) | pengaturan 105 in 46 | Buka pengaturan akun. |
| 40 | screenshot | **tangkapan layar** | screenshot (0) | 12 in 11 | Jangan menempel key di tangkapan layar. |
| 41 | backup | **cadangan**, **salinan cadangan** | backup (2 in 1 file) | cadangan 6 in 5 | Buat salinan cadangan sebelum menghapus. |
| 42 | offline / online | **offline**, **online** (Latin) | luring (0), daring (3 in legal pages, tolerated there) | offline 16 in 10; online 8 in 7 | Jalankan model secara offline dengan Ollama. |
| 43 | self-hosting | **self-hosted** / **self-hosting** (Latin) | swa-host, hosting mandiri (0) | 11 in 2 | n8n self-hosted atau di cloud. |
| 44 | open source | **sumber terbuka** and **open source** both tolerated | open-source with hyphen (0) | sumber terbuka 4, open source 3 | Model sumber terbuka tidak berarti bebas dipakai untuk apa pun. |
| 45 | error | **kesalahan** (general), **error** or **galat** in technical lines (all tolerated, stay consistent in one article) | none flagged | kesalahan 72 in 41; galat 30 in 14; error 28 in 14 | Baca kode status dan pesan error. |
| 46 | privacy / password | **privasi**; **kata sandi**; **data pribadi** | privacy (0), password (2 in 2 files), katasandi (0); informasi pribadi (8 in 5, tolerated) | privasi 72 in 43; kata sandi 51 in 27; data pribadi 56 in 24 | Membayar tidak menyelesaikan masalah privasi. |
| 47 | crawler / bot | **crawler**, **bot AI** | perayap, laba-laba web (0) | crawler 1, bot 29 in 8 | Blokir bot AI lewat robots.txt. |
| 48 | spreadsheet | **spreadsheet** | lembar bagan, lembar kerja (1) | spreadsheet 16 in 10 | Pakai spreadsheet: satu baris per pertanyaan. |
| 49 | level (front matter) | **Pemula**, **Menengah** | Beginner, Intermediate (0) | Pemula 56, Menengah 17 | level: Pemula |
| 50 | page and site names | **AI Step Guide**; **Kebijakan Privasi**, **Syarat Penggunaan**, **Pengungkapan Afiliasi** | AI Step by Step (2 in 2), AIStepGuide (0) | AI Step Guide 12 in 11 | Lihat Kebijakan Privasi. |

## 2. Calques and stiff phrasing found

The Indonesian is mostly clean: no "yang mana" as a relative chain beyond 9 (all question uses, fine), no non-standard spellings (resiko, ijin, analisa, silahkan: all 0), no space errors in "di mana" (0 "dimana"), no slang (banget, nggak, dong: 0), no em or en dashes (0), no curly quotes (0). The problems are register drift between two translation batches, English leftovers inside Indonesian sentences, and label drift.

| Found (count) | Where | Better |
|---|---|---|
| Two registers: **Anda** 1.722 in 66 files (articles 1.469 in 57) vs **kamu/Kamu** 370 in 36 files (30 articles, 3 pages, 3 resources) and 382 possessive -mu forms (bahasamu, datamu, catatanmu, milikmu 15, akunmu 11); 11 casual "aku" in 7 files ("Bolehkah aku mengunggah") | roadmap-belajar-ai (32 kamu), claude-code-untuk-pemula (24), apa-itu-mcp (19), virtual-environment (20), kontak, kemitraan | One register: **Anda** + "milik Anda", "data Anda"; reader questions in FAQs use **saya** (212) |
| Untranslated nouns in the middle of Indonesian sentences: **tools** 91 + **tool** 32 (36 files; "tools AI" 33, "siapkan tools cadangan", "Satu tools melihat berkas"), **agent** 32 (13 files; "loop agent", "run agent", "agent yang memakai alat"), **key** alone 86 (16 files), **run** 27 (8), **request** 14 (6) | alur-kerja-tools-ai-gratis, error-429, biaya-agen-ai, apa-itu-api | **alat**, **agen**, **API key** first then "key", **run** and **request** only in API/cost articles; alat stays the default |
| English plural -s on loanwords: tokens 4, prompts 4, agents 3, embeddings 1 | 6 articles | token, prompt, agen, embedding (no -s) |
| Core terms left in English next to their Indonesian form: context window 7 in 6 files vs jendela konteks 40; hallucination 1 vs halusinasi 63; workflow 15 in 7 vs alur kerja 49; kunci API 8 vs API key 27 | 15 articles | the dominant form per terms 5, 6, 14, 20 |
| Capital-letter emphasis: **TIDAK** 37 in 36 files (only inside "Kapan ini TIDAK berlaku") | 36 articles | lowercase **tidak** |
| Bold step labels drift: **Yang terjadi:** 24 / **Yang terjadi.** 8; **Mengapa:** 19 / **Mengapa.** 8; **Perbaikan:** 18 / **Perbaikan.** 8 / **Solusi:** 10 / **Solusi.** 5 / **Perbaiki.** 9; **Faktanya:** 12 / **Yang benar.** 6; **Bukti:** 12 / **Bukti.** 6; **Cara memastikan:** 5 / **.** 5 / **Pastikan.** 9 | about 15 articles | Colon inside the bold: **Yang terjadi:**, **Mengapa:**, **Perbaikan:**, **Faktanya:**, **Bukti:**, **Cara memastikan:** |
| "When this does not apply" has 38 bold labels and 14 headings in 5+ wordings: **Kapan ini TIDAK berlaku.** 16, **Kapan saran ini TIDAK berlaku.** 12, **Kapan saran ini tidak berlaku.** 3, with colon 4; headings "Kapan saran ini tidak berlaku / tidak cocok", "Kapan ini TIDAK berlaku" | 38 articles | One label: **Kapan ini tidak berlaku:** |
| Closing headings: **Poin penting** 41 vs **Poin-poin penting** 6, **Poin utama** 6, **Ingat** 4; FAQ: **Pertanyaan yang sering diajukan** 73 vs **Tanya Jawab (FAQ)** 6 vs **FAQ** 6 (the UI string says "Tanya jawab") | 28 articles | Poin penting, Pertanyaan yang sering diajukan |
| Sources: `**Sumber (diperiksa 2026-12-02)**` bold line 8 and as heading 4, while the UI strings say "Sumber dan bacaan lanjutan" and "Terakhir diverifikasi" | 12 articles | `## Sumber`, then **`Terakhir diverifikasi: AAAA-MM-DD.`** |
| Q&A labels **T:** / **J:** 46 uses (T = Tanya, J = Jawab; reads as an unexplained abbreviation) | apakah-chatgpt-aman, rag-ai-untuk-pemula, panduan-gemini-ai-untuk-pemula | a ### question heading and a plain answer paragraph |
| Percent: "5,7%" 19 in 7 files vs "3,4 persen" 7 in 5 files | 10 articles | 5,7% attached |
| Currency: "$1,29" 10 (one article, biaya-agen-ai) vs "3,00 dolar AS" 6 vs "USD" 2 | 3 articles | 2 dolar AS in prose, USD in table headers |
| Long dates: "5 Desember 2026" 9 in 7 files next to ISO 43 in 31 | 4 articles for 2026 dates | 2026-12-05 for a verification date; historic dates keep long form |
| Thousands: 5 digits solid "57000", "96000 Hz" (2 in 2 files) vs 70 dotted | ocr-gratis, cara-menormalkan-volume | 57.000, 96.000 Hz |
| Dot decimals: 0.05, 0.031, 0.625, 23.976 (7 in 4 files) vs 74 comma decimals | evaluasi-llm, cara-menghilangkan-noise, subtitle | 0,05 ; 0,625 ; 23,976 |
| Front matter `value:` left in English (6 of 85: "A two-pass extract-then-verify prompt...") | ai-catat-rapat-notulen, halusinasi-ai-adalah, pengaturan-privasi-ai-checklist | Indonesian sentence |

## 3. Conventions

- **Register:** **Anda** for the reader everywhere (articles, resources, kontak, kemitraan, tentang-kami; legal pages already Anda). Reader questions in FAQs and checklists use **saya** ("Apakah saya harus bisa coding?", 212 uses). The site speaks as **kami** (472); "kita" only in generic statements (16). Imperatives are plain: Pastikan, Gunakan, Periksa. No kamu, kau, kalian, aku, engkau (0 once fixed). UI strings are the exception today: `site/strings.id.json` uses **kamu** 5 times (Tonton dalam bahasamu, Coba sendiri, teksmu, Pesanmu...) against one Anda (consent_text); align it to Anda.
- **Loanwords:** English technical terms stay in **Latin script, upright, no italics, no plural -s**. Indonesianized forms are used where the corpus clearly prefers them: jendela konteks, halusinasi, alur kerja, agen, alat, daftar periksa, lembar contekan, basis data vektor, pemanggilan alat, paket gratis. Latin forms stay where the corpus clearly prefers them: token, prompt, system prompt, prompt caching, prompt injection, prompt engineering, fine-tuning, embedding, chunk, RAG, LLM, MCP, API, API key, rate limit, retry, backoff, webhook, browser, offline, online, crawler, self-hosted.
- **Affixes on loanwords:** hyphen between prefix and a foreign word: **di-cache, meng-embed, meng-encode, di-commit, men-decode, ter-parse**. Reduplication is written with a hyphen and only for native words (satu per satu); never "token-token" or "agen-agen" (0): Indonesian uses the singular after a number or quantifier.
- **Standard spelling (KBBI):** analisis, aktivitas, risiko, izin, nasihat, silakan, kualitas, konkret, objek, mengubah, praktik, teknik, sekadar (non-standard forms: 0). Keep **di** apart from place words (di mana, di sini, di atas) and attached to verbs (dicatat, dibuka).
- **Quotation marks and punctuation:** straight **" "** for quoted words, UI labels and sample phrases (519 uses, 0 curly). No em or en dash (0); use colon, comma or a new sentence. Ranges are written with **sampai** ("130 sampai 140", 34 uses; hyphen ranges only in code and dates). Three plain dots (...) never the character; Indonesian has no space before : ; ? !. A comma follows "Misalnya" at the start of a sentence.
- **Latin and Indonesian text:** one plain space between an Indonesian word and a Latin term, no hyphen unless an affix is attached ("alat AI", "paket Free", "meng-embed"). Capitalize product names, not common terms (system prompt, token, prompt caching stay lowercase mid-sentence).
- **Thousands separator:** **dot** from 4 digits: **1.300 token**, **57.000**, **595.000**, **1.048.576 byte** (70 uses in 17 files); the only solid 4-digit numbers are years, port or resolution values (1080 x 1920) and RFC numbers. Never comma-grouped (1,000.5 appears once, as a quoted bad example).
- **Decimal separator:** **comma**: **0,75 / 1,0427 / 5,7%** (74 uses). Dots stay in version numbers (Sonnet 5.5, Python 3.9, JSON-RPC 2.0), section numbers (12.6) and literal code values.
- **Percent:** **5,7%** attached (19 uses); never "5,7 %" or "5,7 persen" after digits ("persen" only without a number).
- **Money:** prose **2 dolar AS** (or "Rp 15.000" for rupiah: Rp, space, amount with dot thousands, no period after Rp); table headers and per-million prices use **USD** ("USD per sejuta token"); never "$2" or "US$ 2" alone. 1 juta = "sejuta" in prose ("per sejuta token" 3), "juta" with a number ("1,5 juta token").
- **Dates:** ISO **AAAA-MM-DD** (43 uses in 31 files), in prose too: "dicek 2026-12-05". A historic or legal date keeps the long Indonesian form ("26 Januari 2023", "25 November 2024").
- **Units:** space between number and unit: **60 detik, 10 menit, 10 MB, 3,5 GB, -14 LUFS, 96.000 Hz** (116 spaced, 0 solid).
- **Labels:** sources section is `## Sumber` followed by **`Terakhir diverifikasi: AAAA-MM-DD.`** (matches UI string "Terakhir diverifikasi"). Bold step labels end with a **colon inside the bold**: **Hasil yang diharapkan:**, **Yang terjadi:**, **Mengapa:**, **Perbaikan:**, **Faktanya:**, **Bukti:**, **Cara memastikan:**, **Kapan ini tidak berlaku:**.
- **Section headings (sentence case):** **Pertanyaan yang sering diajukan** (73), **Poin penting** (41), **Lebih dalam** (35), **Kapan ini tidak berlaku** (when a heading). Titles use Title Case and a parenthesis for print resources: "Checklist RAG untuk Pemula (untuk dicetak)".
- **English inside Indonesian prose:** only the loanwords above, product and plan names (Free, Plus, Pro), source titles in link text, quoted UI labels, and sample prompts. All front matter fields must be Indonesian; `level:` is **Pemula** or **Menengah**.

## 4. Machine-readable rules for QA

Python `re` syntax, case-sensitive. Inline flags are scoped, `(?m:...)`. Run them on prose only: fenced code, inline code, URLs and link targets stripped. Hits at the time of writing (raw hits, files): register 766 (kamu 370, -mu 382, aku 11) in 41; context window 9 in 7; workflow 15 in 7; kunci API 8 in 5; dates 5 in 4; decimals 7 in 4; prompt sistem 2 in 2; hallucination 2 in 2; batas laju 2 in 2; tingkat gratis 4 in 2; AI Step by Step 2 in 2; dollar signs 10 in 1. Rules with 0 hits today guard against drift: Prompt Caching variants, cek list, screenshot, download/upload, e-mail, smartphone, unhyphenated di-commit forms, Rp., injeksi prompt, pemanggilan fungsi, rekayasa prompt, perayap, solid units, app, curly quotes, dashes, non-standard spellings, dimana/disini, LLMs/RAGs, abbreviations, reduplication. Not linted because they would add 100+ warnings across the same articles (fix them with a batch pass, then add rules): tools/agent leftovers (36 + 13 files), TIDAK caps and "Kapan ..." labels (36 + 38), step-label dot variants, closing headings, Sumber (diperiksa ...) lines, T:/J: labels, "persen", "setelan", "peramban", "template", "script", "cheat sheet", plural -s.

```json
[
  {"discouraged": "\\b[Kk]amu\\b|\\b(?!bertemu\\b)\\w{3,}mu\\b|\\b[Aa]ku\\b|\\b[Kk]alian\\b|\\b[Kk]au\\b|\\b[Ee]ngkau\\b", "preferred": "Anda (satu register: Anda, bukan kamu / -mu / aku)"},
  {"discouraged": "\\bprompt sistem\\b|\\bpesan sistem\\b|\\binstruksi sistem\\b|\\bSystem Prompts?\\b", "preferred": "system prompt"},
  {"discouraged": "\\bcontext windows?\\b|\\bjendela-konteks\\b|\\bjendela kontekstual\\b", "preferred": "jendela konteks"},
  {"discouraged": "\\bhallucinations?\\b|\\bhalusinasi AI-?nya\\b", "preferred": "halusinasi"},
  {"discouraged": "\\bworkflows?\\b|\\balur-kerja\\b|\\balur otomasi\\b", "preferred": "alur kerja"},
  {"discouraged": "\\bPrompt Caching\\b|\\bprompt-caching\\b|\\bpenyimpanan sementara prompt\\b|\\bcaching prompt\\b", "preferred": "prompt caching"},
  {"discouraged": "\\bkunci API\\b|\\bkunci api\\b|\\bkey API\\b", "preferred": "API key"},
  {"discouraged": "\\bbatas laju\\b|\\bbatas tarif\\b|\\bbatas kecepatan\\b|\\bbatas permintaan\\b|\\blaju permintaan\\b", "preferred": "rate limit (API); batas pemakaian (paket konsumen)"},
  {"discouraged": "\\btingkat gratis\\b|\\bfree tier\\b|\\bpaket Free\\b|\\bplan gratis\\b|\\blapisan gratis\\b", "preferred": "paket gratis"},
  {"discouraged": "\\bcek ?list\\b|\\bcheck list\\b|\\bdaftar cek\\b|\\bdaftar centang\\b|\\bdaftar tilik\\b", "preferred": "daftar periksa (jenis sumber: Checklist)"},
  {"discouraged": "\\bAI Step by Step\\b|\\bAI Step-by-Step\\b|\\bAIStepGuide\\b", "preferred": "AI Step Guide"},
  {"discouraged": "\\bscreenshots?\\b|\\bscreen shots?\\b|\\bcapture layar\\b", "preferred": "tangkapan layar"},
  {"discouraged": "\\bdownload\\w*|\\bupload\\w*", "preferred": "unduh / unggah"},
  {"discouraged": "\\b[Ee]-mail\\b|\\bsurel\\b|\\bsurat elektronik\\b", "preferred": "email"},
  {"discouraged": "\\bsmartphones?\\b|\\bhandphone\\b|\\bHP\\b|\\bgawai\\b", "preferred": "ponsel"},
  {"discouraged": "\\b(?:di|meng|men|mem|ter)(?:commit|push|encode|decode|cache|parse|parsing|review|stage|deploy|debug|embed|ignore|escape|assert)\\b", "preferred": "tanda hubung sebelum kata asing: di-commit, meng-encode, di-cache"},
  {"discouraged": "\\b\\d{1,2} (?:Januari|Februari|Maret|April|Mei|Juni|Juli|Agustus|September|Oktober|November|Desember) 202[5-9]\\b", "preferred": "AAAA-MM-DD (mis. 2026-12-05)"},
  {"discouraged": "\\$ ?\\d|\\bUS\\$ ?\\d|\\bAS\\$", "preferred": "N dolar AS di prosa, USD di tabel (mis. 2 dolar AS)"},
  {"discouraged": "\\bRp\\.|\\bRp\\d|\\bIDR ?\\d|\\d ?rupiah\\b", "preferred": "Rp 15.000 (Rp, spasi, titik ribuan)"},
  {"discouraged": "(?<![\\w.])0\\.\\d+(?![\\w.])|\\b23\\.976\\b|\\b\\d{1,3}(?:,\\d{3})+\\.\\d+\\b", "preferred": "koma desimal (0,05 ; 23,976)"},
  {"discouraged": "\\binjeksi prompt\\b|\\bsuntikan prompt\\b|\\bprompt injeksi\\b|\\bprompt-injection\\b", "preferred": "prompt injection"},
  {"discouraged": "\\bpemanggilan fungsi\\b|\\bpanggilan fungsi\\b|\\bfungsi pemanggilan\\b", "preferred": "function calling (fitur); pemanggilan alat (sisi model)"},
  {"discouraged": "\\brekayasa prompt\\b|\\bteknik prompt\\b|\\bpromptologi\\b", "preferred": "prompt engineering"},
  {"discouraged": "\\bperayap\\b|\\blaba-laba web\\b|\\bpenjelajah web\\b", "preferred": "crawler"},
  {"discouraged": "\\b\\d+(?:KB|MB|GB|TB|ms|detik|menit|jam|Hz|kHz|dB)\\b", "preferred": "spasi antara angka dan satuan (10 MB, 60 detik, -14 LUFS)"},
  {"discouraged": "\\bapps?\\b|\\baplikasi-aplikasi\\b", "preferred": "aplikasi"},
  {"discouraged": "[“”‘’]", "preferred": "tanda kutip lurus \" \" (huruf melengkung hanya di dalam kode)"},
  {"discouraged": "[—–]|…", "preferred": "titik dua, koma, atau kalimat baru; \"sampai\" untuk rentang; tiga titik biasa (...)"},
  {"discouraged": "\\b(?:analisa|aktifitas|resiko|hakekat|ijin|nasehat|apotik|sistim|silahkan|trampil|jadual|kwalitas|konkrit|obyek|merubah|dirubah|praktek|kuatir|tehnik|sekedar)\\b", "preferred": "ejaan baku KBBI: analisis, aktivitas, risiko, izin, nasihat, silakan, kualitas, konkret, objek, mengubah, praktik, teknik, sekadar"},
  {"discouraged": "\\b(?:dimana|disini|disitu|diatas|dibawah|dimasa|diantara|disamping|kemana|kesini)\\b", "preferred": "di mana, di sini, di atas, di bawah, di antara (di dan ke dipisah dari kata tempat)"},
  {"discouraged": "\\b(?:LLMs|RAGs|MCPs|APIs)\\b|\\bLLM-LLM\\b", "preferred": "tanpa -s: LLM, RAG, MCP, API"},
  {"discouraged": "\\b(?:yg|dgn|utk|tdk|krn|sbg|dll|dsb|tsb)\\b", "preferred": "tanpa singkatan tidak baku; tulis kata penuh"},
  {"discouraged": "\\bkecerdasan artifisial\\b|\\bAI generatif-?nya\\b|\\bgenerative AI\\b", "preferred": "AI / AI generatif"},
  {"discouraged": "\\bpromp\\b|\\bpromt\\b|\\btoken-?token\\b|\\bagen-agen\\b|\\bagen2\\b", "preferred": "prompt, token, agen (tanpa reduplikasi atau salah eja)"}
]
```
