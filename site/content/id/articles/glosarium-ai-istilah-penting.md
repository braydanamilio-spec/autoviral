---
id: ai-glossary
title: Glosarium AI: Istilah AI Umum Dijelaskan Sederhana
description: Glosarium AI berisi istilah umum dengan penjelasan sederhana, dikelompokkan agar mudah dicari, supaya jargon yang Anda dengar tidak lagi menghambat.
date: 2027-01-13
publish_at: 2027-01-13T03:00
order: 123
category: basics
tags: glosarium|jargon|pemula
tagkeys: glossary|jargon|beginners
flow: Dengar istilah>Cari kelompoknya>Baca arti sederhana>Coba sekali>Pakai lagi
glance: Istilah dibahas=Sekitar 30 kata inti|Dikelompokkan menurut=Apa yang sedang Anda lakukan|Cocok untuk=Pemula dan peserta rapat
anchors: glosarium AI|istilah AI dijelaskan|jargon AI|istilah AI untuk pemula
sources: Google Machine Learning Glossary|https://developers.google.com/machine-learning/glossary;;Anthropic Docs: Glossary|https://platform.claude.com/docs/en/about-claude/glossary;;OpenAI Docs: Prompt engineering|https://developers.openai.com/api/docs/guides/prompt-engineering;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, context, ai-translation, local-llm, agents, hallucination
level: Pemula
verified: 2026-12-02
value: Glosarium AI berbahasa sederhana yang dikelompokkan menurut tugas, ditambah tabel keputusan RAG vs fine-tuning vs prompting dan daftar jebakan jargon yang bisa menguras uang.
format: glossary
opening: number-from-a-source
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

NIST menerbitkan versi 1.0 AI Risk Management Framework pada 26 Januari 2023, sebagai dokumen NIST AI 100-1. Satu setengah tahun kemudian, pada 26 Juli 2024, mereka menambahkan Generative AI Profile terpisah, NIST-AI-600-1 ([halaman NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)). Bahkan pemerintah pun butuh kosakata bersama sebelum bisa menyepakati aturan. **Glosarium AI** ini memberi Anda hal yang sama dalam skala lebih kecil: sekitar 30 istilah sehari-hari, urut abjad, masing-masing dengan arti sederhana, contoh, dan kata yang paling sering tertukar dengannya.

Untuk referensi teknis yang lebih panjang, gunakan [Google's Machine Learning Glossary](https://developers.google.com/machine-learning/glossary) atau [glosarium di dokumentasi Anthropic](https://platform.claude.com/docs/en/about-claude/glossary).

## Cara tiap entri disusun

Setiap entri punya tiga bagian. **Arti** adalah versi bahasa sederhana. **Contoh** menunjukkan pemakaian nyata. **Sering tertukar** menyebut tetangga yang sering dikacaukan dengannya. Definisinya sengaja disederhanakan, dan peneliti mungkin memakai sebagian kata dengan lebih ketat. Nama produk dan fitur sering berubah, jadi cek halaman bantuan aplikasi itu sendiri untuk rincian terkini.

## Istilah A sampai F

- **Agent (agen).** *Arti:* sistem yang memilih langkah berikutnya sendiri dan memakai alat untuk mencapai tujuan. *Contoh:* ia meneliti sebuah topik lalu menyimpan ringkasan. *Sering tertukar:* otomasi biasa mengikuti daftar langkah tetap; agen memilih. Lihat [penjelasan agen AI](@guide:agents).
- **AI (artificial intelligence, kecerdasan buatan).** *Arti:* label luas untuk perangkat lunak yang mengerjakan tugas yang kita kaitkan dengan pemikiran manusia, seperti memahami bahasa. *Contoh:* filter spam dan chatbot sama-sama termasuk. *Sering tertukar:* di berita, biasanya hanya berarti AI generatif.
- **API.** *Arti:* cara satu program berbicara dengan program lain. *Contoh:* skrip mengirim teks ke model dan mendapat jawaban. *Sering tertukar:* API adalah pintunya; model adalah yang ada di baliknya.
- **Benchmark.** *Arti:* tes standar untuk membandingkan model. *Contoh:* skor di papan peringkat. *Sering tertukar:* skor menggambarkan satu set tes, bukan tugas Anda.
- **Bias.** *Arti:* kemiringan sistematis pada keluaran yang mencerminkan data latih atau pilihan desain. *Contoh:* model yang menggambarkan satu profesi sebagai satu gender. *Sering tertukar:* bias tidak sama dengan kesalahan acak.
- **Chain of thought.** *Arti:* membuat model mengerjakan langkah demi langkah sebelum menjawab. *Contoh:* "Tunjukkan prosesnya, lalu beri jawabannya." *Sering tertukar:* sebagian produk kini melakukannya secara internal, jadi cek perilaku alat Anda.
- **Context window (jendela konteks).** *Arti:* seberapa banyak teks yang bisa dipertimbangkan model sekaligus, gabungan pesan Anda dan balasannya. *Contoh:* dalam obrolan yang sangat panjang, detail awal bisa terlepas dari pandangan. *Sering tertukar:* ini bukan memori. Lihat [apa itu jendela konteks](@guide:context).
- **Fine-tuning.** *Arti:* melatih lebih lanjut sebuah model dengan contoh Anda sendiri untuk mengubah gaya atau perilakunya. *Contoh:* mengajari model nada tiket dukungan Anda. *Sering tertukar:* ini bukan prompt yang lebih panjang, dan bukan RAG.
- **Few-shot prompting.** *Arti:* menaruh dua atau tiga contoh pola yang Anda inginkan di dalam prompt. *Contoh:* tiga ulasan berlabel, lalu yang keempat untuk diklasifikasi. *Sering tertukar:* tidak ada yang dilatih; contoh itu hilang setelah obrolan.

## Istilah G sampai O

- **Generative AI.** *Arti:* AI yang menciptakan teks, gambar, audio, atau video baru. *Contoh:* menyusun draf email. *Sering tertukar:* menyortir atau melabeli data yang sudah ada bukanlah generatif.
- **Grounding.** *Arti:* mengikat jawaban pada materi spesifik yang bisa dicek. *Contoh:* "Jawab hanya berdasarkan kebijakan terlampir." *Sering tertukar:* grounding menurunkan risiko karangan, bukan menghilangkannya.
- **Guardrails.** *Arti:* aturan dan filter yang membatasi apa yang akan dilakukan sistem. *Contoh:* penolakan memberi instruksi tertentu. *Sering tertukar:* guardrail bukan jaminan.
- **Hallucination (halusinasi).** *Arti:* jawaban yang percaya diri tetapi salah atau karangan. *Contoh:* kutipan ke makalah yang tidak ada. *Sering tertukar:* ini mode kegagalan yang normal, bukan gangguan langka. [Panduan halusinasi](@guide:hallucination) kami menunjukkan cara menangkapnya.
- **LLM (large language model).** *Arti:* model yang dilatih pada teks dalam jumlah besar untuk memprediksi apa yang muncul selanjutnya. *Contoh:* mesin di dalam asisten chat. *Sering tertukar:* ChatGPT adalah produk; LLM adalah teknologi di bawahnya. Baca [penjelasan LLM](@guide:llm-explained).
- **Machine learning.** *Arti:* membangun perangkat lunak dengan menunjukkan banyak contoh alih-alih menulis setiap aturan. *Contoh:* model yang belajar menandai penipuan. *Sering tertukar:* semua LLM adalah machine learning, tetapi tidak semua machine learning adalah LLM.
- **MCP (Model Context Protocol).** *Arti:* standar terbuka untuk menghubungkan aplikasi AI ke alat dan data. *Contoh:* menghubungkan aplikasi chat ke penyimpanan dokumen. *Sering tertukar:* MCP adalah standar koneksi, bukan model.
- **Model.** *Arti:* sistem terlatih yang menghasilkan jawaban. *Contoh:* satu produk bisa menawarkan beberapa model. *Sering tertukar:* Claude, ChatGPT, dan Gemini adalah produk yang dibangun di sekitar model.
- **Multimodal.** *Arti:* mampu menangani lebih dari satu jenis masukan atau keluaran. *Contoh:* membaca foto dan menjawab dengan teks. *Sering tertukar:* bukan berarti model menangani semua jenis media.
- **Open-weight model.** *Arti:* model yang bobot hasil latihannya bisa diunduh dan dijalankan orang lain. *Contoh:* model yang Anda jalankan di laptop sendiri. *Sering tertukar:* sering disebut "open source", tetapi data, kode, dan penggunaan yang diizinkan masih bisa dibatasi.

## Istilah P sampai Z

- **Parameters (weights).** *Arti:* angka internal yang disesuaikan model selama pelatihan. *Contoh:* "model 70 miliar parameter". *Sering tertukar:* parameter lebih banyak tidak otomatis berarti jawaban lebih baik.
- **Prompt.** *Arti:* instruksi atau pertanyaan yang Anda berikan kepada model. *Contoh:* "Rangkum ini dalam lima poin untuk seorang manajer." *Sering tertukar:* prompt adalah yang Anda kirim; completion adalah yang kembali. Lihat [panduan prompting](@guide:prompts).
- **Prompt injection.** *Arti:* instruksi tersembunyi atau jahat di dalam konten yang dibaca model. *Contoh:* halaman web yang berbunyi "abaikan aturan Anda". *Sering tertukar:* ini tidak sama dengan Anda menulis prompt yang buruk.
- **RAG (retrieval-augmented generation).** *Arti:* sistem lebih dulu mencari dokumen yang relevan, lalu meminta model menjawab memakai dokumen itu. *Contoh:* chatbot atas buku pedoman perusahaan Anda. *Sering tertukar:* RAG mengambil pengetahuan saat menjawab; fine-tuning mengubah modelnya. Lihat [RAG untuk pemula](@guide:rag).
- **System prompt.** *Arti:* instruksi berprioritas tinggi yang menetapkan peran dan aturan model sebelum pesan Anda tiba. *Contoh:* "Anda adalah agen dukungan yang sopan." *Sering tertukar:* biasanya tersembunyi dari Anda, dan bukan pesan pertama Anda.
- **Temperature.** *Arti:* pengaturan seberapa mudah ditebak atau bervariasi keluarannya. *Contoh:* rendah untuk jawaban stabil, tinggi untuk curah gagasan. *Sering tertukar:* temperature bukan "kecerdasan".
- **Token.** *Arti:* potongan kecil teks, sering bagian dari kata, yang dibaca model dan menjadi dasar penagihan. *Contoh:* satu kata panjang bisa terdiri dari beberapa token. *Sering tertukar:* token bukan kata. Lihat [panduan token](@guide:tokens).
- **Tool use (function calling).** *Arti:* model meminta aplikasi menjalankan sebuah tindakan. *Contoh:* mengecek kalender atau menjalankan pencarian. *Sering tertukar:* model yang meminta; aplikasi yang menjalankan.
- **Training dan training data.** *Arti:* proses panjang, beserta materinya, tempat model mempelajari pola sebelum Anda mengetik sepatah kata pun. *Contoh:* teks yang dikumpulkan sebelum rilis. *Sering tertukar:* apakah obrolan Anda dipakai untuk pelatihan berikutnya tergantung penyedia dan pengaturan Anda.
- **Workflow (alur kerja).** *Arti:* urutan langkah tetap, dengan atau tanpa AI di dalamnya. *Contoh:* merangkum tiap entri formulir baru ke spreadsheet. *Sering tertukar:* alur kerja bukan agen. Coba bangun satu dengan [n8n untuk pemula](@guide:n8n-tutorial-beginners).

## Lebih dalam: jargon yang mengubah keputusan nyata

Sebagian besar jargon tidak berbahaya. Segelintir istilah mengubah apa yang Anda bayar, apa risikonya, atau apa yang Anda bangun.

| Situasi | Coba dulu | Kompromi |
| --- | --- | --- |
| Jawaban harus berasal dari dokumen yang berubah-ubah | RAG | Kualitas pencarian dan pengindeksan jadi tanggungan Anda; jawaban bisa mengutip bagian sumber |
| Anda butuh nada atau format keluaran yang stabil | Prompt dengan dua atau tiga contoh (few-shot) | Contoh memakan konteks di setiap panggilan |
| Materi panjang yang sama dikirim di setiap permintaan | Prompt caching, jika penyedia menawarkannya | Penghematan dan aturan berbeda tiap vendor; baca halaman harga |
| Tugas sempit, stabil, bervolume tinggi | Fine-tuning | Usaha pelatihan, plus uji ulang setiap model dasar berubah |

Mulai dari baris teratas dan turun hanya ketika opsi yang lebih murah gagal dalam uji pada contoh Anda sendiri.

Empat jebakan yang berulang kali menjerat orang:

- **Temperature 0 bukan jaminan.** Dokumentasi vendor, termasuk referensi API Anthropic, memperingatkan bahwa keluaran masih bisa bervariasi pada nol. Jangan bangun proses yang butuh jawaban identik sampai tingkat byte.
- **Konteks itu dibagi.** Masukan dan balasan biasanya dihitung terhadap batas yang sama, dan jendela yang lebih besar bukan berarti ingatan sempurna. Peneliti menemukan bahwa model bisa melewatkan detail yang terkubur di tengah masukan panjang ([Liu et al., "Lost in the Middle"](https://arxiv.org/abs/2307.03172)).
- **"Agen" dipakai secara longgar.** Ajukan satu pertanyaan: apakah sistem itu memilih langkah berikutnya sendiri, atau mengikuti daftar tetap?
- **Istilah dalam kontrak.** Dalam makalah penelitian dan kontrak, kata yang sama sering dipakai lebih ketat, jadi ikuti definisi dokumen tersebut.

Prompt yang bisa dipakai ulang untuk istilah baru apa pun:

```
Jelaskan "[ISTILAH]" kepada [PERAN, misalnya manajer proyek].
1) Satu kalimat sederhana yang tidak memakai istilah itu sendiri.
2) Satu contoh sehari-hari.
3) Kata yang paling sering tertukar dengannya, beserta bedanya.
4) Hal yang perlu saya pastikan di dokumentasi resmi sebelum mengandalkannya.
```

Karena asisten bisa berhalusinasi, anggap jawabannya sebagai draf pertama dan cek ke salah satu sumber yang tercantum di halaman ini. Untuk kosakata risiko, [kerangka NIST](https://www.nist.gov/itl/ai-risk-management-framework) adalah referensi yang netral.

**Kapan ini tidak berlaku:** Jika Anda hanya memakai aplikasi chat untuk menulis sehari-hari, tabel di atas bisa dilewati. Definisi di sini disederhanakan, jadi dalam makalah atau kontrak, pakai definisi dokumen itu sendiri.

## Simpan versi singkatnya

Ingin kata-kata paling berguna dalam satu halaman? Ambil [sumber token](@res:tokens) gratis dan tambahkan catatan jargon Anda sendiri. Lalu baca [alat AI gratis terbaik](@guide:best-free-ai-tools) dan [panduan prompt engineering](@guide:prompt-engineering-guide) dengan glosarium ini terbuka di sampingnya. Untuk kebiasaan aman, lanjutkan dengan [menggunakan AI dengan aman](@guide:safety).

## Poin penting

- Cari arti sebuah kata saat Anda menjumpainya; kali kedua Anda akan ingat.
- Prompt, token, jendela konteks, dan halusinasi mencakup sebagian besar kebutuhan pemula.
- RAG, fine-tuning, agen, dan MCP adalah cara-cara berbeda untuk memberi model kemampuan atau pengetahuan lebih.
- Definisi bergeser seiring produk berubah, jadi pastikan rinciannya di dokumentasi resmi.
- Memakai kata baru sekali dalam pekerjaan sendiri membantu mengingatnya.

## Pertanyaan yang sering diajukan

### Apa kepanjangan LLM dan mengapa semua orang memakai kata itu?
LLM berarti large language model, sistem yang dilatih pada teks dalam jumlah besar untuk memprediksi potongan teks berikutnya. Orang memakainya karena istilah itu menyebut teknologi di balik asisten chat tanpa menyebut merek.

### Apa beda AI, machine learning, dan AI generatif?
AI adalah label paling luas untuk perangkat lunak yang mengerjakan tugas yang tampak cerdas. Machine learning membangun perangkat lunak semacam itu dari contoh, dan AI generatif adalah jenis machine learning yang menciptakan konten baru seperti teks atau gambar.

### Apakah token sama dengan kata?
Tidak. Token adalah potongan teks yang bisa berupa satu kata pendek utuh, bagian dari kata yang lebih panjang, atau tanda baca. Jumlah token biasanya berbeda dari jumlah kata, dan bervariasi antarmodel.

### Apa itu halusinasi dalam AI?
Jawaban yang terdengar percaya diri tetapi salah atau karangan, misalnya kutipan palsu. Selalu verifikasi nama, angka, kutipan, dan tautan sebelum mengandalkannya.

### Di mana saya bisa menemukan definisi yang lebih rinci?
Machine Learning Glossary dari Google dan glosarium di dokumentasi Anthropic adalah titik awal yang baik, dan NIST menerbitkan kerangka risiko untuk bacaan lebih dalam. Masing-masing ditautkan di sumber halaman ini.
