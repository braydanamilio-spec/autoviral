---
id: notebooklm-guide
title: Cara Menggunakan NotebookLM: PDF Jadi Teman Belajar
description: Tutorial NotebookLM untuk pemula: tambahkan PDF dan catatan sebagai sumber, ajukan pertanyaan bersitasi, buat panduan belajar, lalu cek jawabannya.
date: 2026-12-15
publish_at: 2026-12-15T03:00
order: 103
category: workflows
tags: NotebookLM|Riset|Alat gratis
tagkeys: notebooklm|research|free-tools
flow: Kumpulkan sumber>Unggah ke notebook>Ajukan pertanyaan bersitasi>Buat bahan belajar>Verifikasi sitasi
glance: Paling cocok=Pertanyaan tentang berkas sendiri|Fitur kunci=Sitasi di dalam jawaban|Waspada=Cek setiap sitasi
anchors: cara menggunakan NotebookLM|NotebookLM|panduan NotebookLM|notebook berbasis sumber|chat dengan PDF
sources: NotebookLM Help|https://support.google.com/notebooklm/answer/16164461;;Google: NotebookLM is now Gemini Notebook|https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/;;Google Workspace Updates: NotebookLM now Gemini Notebook|https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html
related: rag, context, hallucination, best-free-ai-tools
level: Pemula
value: Templat buku klaim dan daftar kegagalan pergeseran sitasi yang membuat jawaban berbasis sumber benar-benar bisa diverifikasi, bukan sekadar disitasi.
format: story-case
opening: definition-contrast
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

NotebookLM bukan chatbot yang tahu banyak hal. Ia pembaca yang hanya tahu apa yang Anda serahkan kepadanya. Perbedaan itu menentukan cara memakainya, seberapa jauh memercayainya, dan apa yang masih bisa salah, dan **cara menggunakan NotebookLM** ini disusun di sekitar satu kasus ilustratif yang memperlihatkan ketiganya.

Satu catatan soal nama. Google mengumumkan pada Juli 2026 bahwa NotebookLM kini bernama Gemini Notebook. Artikel lama, video, dan beberapa halaman bantuan masih menyebut NotebookLM, dan panduan ini memakai kedua nama untuk keluarga produk yang sama.

## Apa itu, dan apa yang bukan

[Halaman bantuan](https://support.google.com/notebooklm/answer/16164461) Google menjelaskan penambahan sumber seperti PDF, situs web, video YouTube, berkas audio, Google Docs, dan Google Slides ke sebuah notebook, dengan jawaban obrolan yang berpijak pada sumber tersebut dan ditampilkan dengan sitasi di dalam teks. Jadi ini notebook berbasis sumber, bukan asisten umum yang kebetulan menerima unggahan.

Pergantian nama dibahas dalam tulisan Google sendiri, [NotebookLM is now Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/), dan dalam [catatan Workspace Updates](https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html) yang menyatakan notebook bersama dan tautan yang ada tetap berfungsi. Menu, paket, dan ketersediaan berbeda menurut akun dan wilayah, jadi anggap daftar langkah apa pun, termasuk punya kami, sebagai pola, lalu ikuti apa yang tampil di layar Anda.

Mekanisme di baliknya adalah pengambilan (retrieval): cari bagian di berkas Anda, jawab dari situ. [Panduan RAG](@guide:rag) kami menjelaskan idenya, dan [panduan jendela konteks](@guide:context) menjelaskan mengapa model tidak bisa membaca teks tanpa batas sekaligus.

## Kasus ilustratif: dua belas PDF dan tinjauan pustaka

Skenario ini ilustratif, bukan laporan uji nyata. Seorang mahasiswi punya dua belas berkas untuk tinjauan pustaka: tiga artikel jurnal, satu laporan kebijakan, slide kuliah, dan beberapa handout hasil pindaian. Ia sudah membaca dua. Chatbot umum tidak bisa melihat berkas-berkas itu, dan menggulir sepuluh berkas lagi demi satu statistik yang diingatnya sangat lambat.

Ceritanya sebagai lini masa:

```text
1. Buat satu notebook khusus untuk tinjauan ini. Tambahkan dua belas berkas. Beri nama ulang ("Smith 2023 survey", bukan "scan_0034").
2. Tanya luas:  "Apa argumen utama dalam sumber-sumber ini, dan di mana mereka berbeda pendapat?"
3. Jawaban:     empat tema, masing-masing dengan sitasi.
4. Klik sitasi tema 2. Bagian itu justru memuat pandangan yang BERLAWANAN.
   -> jawaban melebih-lebihkan kesepakatan.
5. Tanya lagi:  "Tulis ulang tema 2 hanya dari sumber yang mendukungnya, dan daftarkan sumber yang berargumen sebaliknya."
6. Tanya:       "Bagaimana tiap sumber mendefinisikan <istilah kunci>? Kutip kalimatnya."
   -> dua penulis memakai istilah itu secara berbeda. Itu menjadi satu paragraf dalam tinjauan.
7. Ia menulis analisisnya sendiri dan mengutip karya asli. Alat ini memberi tahu di mana harus membaca, bukan menulis makalahnya.
```

## Apa yang ditunjukkan kasus ini

Tiga hal bisa dibawa ke pekerjaan Anda.

**Jawaban pertama adalah peta, bukan temuan.** Langkah 4 adalah inti pelajarannya: sitasi di samping sebuah kalimat tidak membuktikan kalimat itu. Perlakukan jawaban pertama sebagai daftar tempat yang harus dibaca.

**Mempersempit lebih baik daripada bertanya ulang.** Langkah 5 mengubah instruksi, bukan sekadar kata-kata. Meminta sumber yang menentang memaksa alat ini menunjukkan apa yang ditinggalkannya. Prompt pencari bukti yang baik seperti ini:

- "Daftarkan setiap klaim tentang X, beserta sumber masing-masing."
- "Bandingkan cara Sumber A dan Sumber B mendefinisikan Y. Kutip kata-katanya persis."
- "Apa kata dokumen ini tentang Z? Kalau tidak membahasnya, katakan."

Yang terakhir paling penting. Alat berbasis sumber menurunkan risiko fakta karangan, tetapi tidak menghilangkannya. Untuk permintaan yang lebih tajam, lihat [panduan prompt engineering](@guide:prompt-engineering-guide) kami.

**Bahan hasil buatan adalah draf.** Halaman bantuan menyebut jenis keluaran seperti panduan belajar, ringkasan brief, Audio Overview, dan peta pikiran, sementara halaman terkait membahas kartu hafalan dan kuis. Ketersediaan berubah, jadi lihat opsi di notebook Anda sendiri.

| Keluaran | Cek sebelum percaya |
| --- | --- |
| Panduan belajar | Poin yang hilang atau terdistorsi |
| Kartu hafalan dan kuis | Soal yang salah atau ambigu |
| Ringkasan audio | Ringkasan lisan bisa meratakan nuansa |
| Brief atau laporan | Sitasi dan tanggal |
| Peta pikiran | Apakah hubungan antar gagasan itu nyata |

## Di mana kasus ini bisa meleset

Kalau salah satu hal ini berlaku pada si mahasiswi, alur kerja yang sama akan gagal diam-diam.

- Sumber yang hilang, usang, atau salah menghasilkan jawaban yang hilang, usang, atau salah. Alat ini tidak bisa tahu ada edisi lebih baru.
- Handout pindaian dengan kolom, tabel, atau catatan kaki bisa terekstrak dengan buruk. Cek acak satu tabel terhadap PDF-nya.
- Dokumen rahasia atau pribadi perlu dicek kebijakannya dulu. Baca ketentuan Google dan aturan organisasi Anda, serta lihat panduan [menggunakan AI dengan aman](@guide:safety).
- Tugas kuliah punya aturan sendiri. Ikuti kebijakan sekolah Anda; panduan [alat AI untuk pelajar](@guide:ai-tools-for-students) membahasnya.

Untuk alternatif dan pendamping gratis, lihat [alat AI gratis terbaik](@guide:best-free-ai-tools). Kalau kena batas jumlah sumber atau ukuran berkas, cek halaman bantuan Google terkini, karena batas dan fitur paket bisa berubah.

## Lebih dalam: buku klaim dan pergeseran sitasi

Jangan pernah menyalin keluaran alat langsung ke karya Anda. Catat setiap klaim yang benar-benar Anda pakai.

```text
| Klaim (kata-kataku) | Berkas sumber | Halaman / bagian | Diverifikasi dengan membuka bagiannya? | Catatan |
| ------------------- | ------------- | ---------------- | -------------------------------------- | ------- |
| <klaim>             | <berkas>      | <hlm. 12>        | ya / tidak                             |         |
```

Prompt untuk mengisinya:

```text
Daftarkan lima klaim terpenting tentang <topik>. Untuk tiap klaim berikan: klaim dalam satu kalimat,
nama sumber, dan kalimat pendukung yang persis. Jika sebuah klaim tidak punya dukungan langsung, tulis "tidak ada dukungan langsung".
```

Kegagalan yang harus diawasi adalah **pergeseran sitasi** (citation drift): bagian yang disitasi berada dekat dengan klaim tetapi tidak mendukungnya. Baca kalimatnya, bukan hanya nomor halamannya. Pengambilan juga punya titik buta: kalau bagian yang tepat tidak pernah terambil, jawaban bisa melewatkannya tanpa memberitahu Anda, jadi minta notebook mendaftar apa yang tidak ia temukan.

Alat mana yang cocok untuk situasi apa:

| Situasi | Pilihan terbaik | Kompromi |
| --- | --- | --- |
| Banyak berkas, butuh jawaban bersitasi | Notebook berbasis sumber | Cek batas sumber paket saat ini |
| Satu dokumen pendek | Tempel ke asisten mana pun | Cepat, tetapi tanpa antarmuka sitasi |
| Fakta di luar berkas Anda | Asisten umum plus cek web | Risiko rincian karangan lebih besar |
| Materi rahasia | Tidak keduanya, sampai kebijakan dicek | Anonimkan atau lewati |

**Kapan ini tidak berlaku:** Jika sumber Anda sangat kecil, atau Anda butuh jawaban yang tidak ada di dalamnya, notebook hanya menambah kerumitan. Buku klaim juga berlebihan untuk bacaan santai; pakai saat Anda akan mengutip, menyitasi, atau mengambil keputusan dari hasilnya.

Sebelum bersandar pada jawaban apa pun, jalankan [daftar periksa halusinasi](@res:hallucination), yang memberi Anda rutinitas sederhana untuk menangkap pernyataan yakin tetapi salah.

## Poin penting

- NotebookLM, kini bernama Gemini Notebook, menjawab dari sumber yang Anda tambahkan dan menampilkan sitasi di dalam teks.
- Satu topik per notebook memberi jawaban lebih jelas daripada tumpukan berkas campuran.
- Minta bukti dan tanyakan apa yang hilang, lalu buka sitasinya sendiri.
- Panduan belajar, kuis, dan ringkasan audio adalah draf untuk dicek, bukan fakta jadi.
- Batas, fitur, dan nama berubah, jadi jadikan halaman bantuan Google terkini sebagai acuan.

## Pertanyaan yang sering diajukan

### NotebookLM dipakai untuk apa?

Dipakai untuk mengajukan pertanyaan, merangkum, dan menata dokumen Anda sendiri, seperti PDF, halaman web, dan catatan. Jawaban berasal dari sumber Anda dan menyertakan sitasi. Pelajar, peneliti, dan profesional memakainya untuk memahami kumpulan bacaan besar dengan lebih cepat.

### Apakah NotebookLM sama dengan Gemini Notebook?

Google mengumumkan pada Juli 2026 bahwa NotebookLM kini bernama Gemini Notebook. Notebook dan tautan yang ada disebut tetap berfungsi, dan beberapa halaman bantuan serta tutorial masih memakai nama lama. Cek halaman Google terkini untuk rincian akun Anda.

### Apakah NotebookLM gratis?

Ketersediaan dan batas bergantung pada jenis akun Google dan berubah seiring waktu, jadi kami tidak mengutip angka di sini. Cek halaman bantuan Google terkini dan rincian paket akun Anda untuk melihat apa saja yang termasuk.

### Bisakah NotebookLM keliru?

Bisa. Berpijak pada sumber mengurangi jawaban karangan, tetapi tidak menghilangkan salah baca, konteks yang hilang, atau kesalahan dari teks yang terekstrak buruk. Buka sitasi dan bandingkan dengan dokumen asli.

### Bolehkah saya mengunggah dokumen pribadi atau rahasia?

Hanya jika Anda berhak membagikannya serta sudah membaca ketentuan privasi produk dan kebijakan organisasi Anda. Kalau ragu, jangan unggah. Gunakan materi publik atau yang sudah dianonimkan selagi belajar memakai alat ini.
