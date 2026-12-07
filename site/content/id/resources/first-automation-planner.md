---
id: automation
title: Perencana Otomatisasi Pertama: Contoh yang Sudah Terisi dan Bisa Anda Salin
description: Rencanakan otomatisasi AI pertama Anda dalam satu halaman. Lihat perencananya terisi untuk contoh nyata, lengkap dengan waktu yang dihemat, prompt, aturan keamanan, dan rencana pengujian.
date: 2026-11-28
updated: 2026-12-02
verified: 2026-12-02
format: worked-planner
tags: otomatisasi AI | perencanaan alur kerja | otomatisasi pertama | n8n | otomatisasi email | templat prompt AI
value: Perencana yang diisi dari awal sampai akhir untuk satu otomatisasi konkret, dengan perhitungan waktu yang dihemat, prompt yang berfungsi, dan rencana pengujian yang bisa Anda sesuaikan.
image: /img/resources/first-automation-planner.svg
image_alt: Perencana otomatisasi pertama yang terisi untuk kotak masuk toko: tujuan, pemicu, masukan, langkah AI, keluaran, dan penanggung jawab, semuanya hanya draf dengan tinjauan manusia.
---

Otomatisasi pertama yang baik menghemat sekitar 40 menit seminggu, tidak menyentuh uang, dan tidak pernah mengirim apa pun sendiri. Halaman ini menunjukkan perencana yang terisi untuk satu contoh, sehingga Anda bisa melihat seperti apa yang "baik" sebelum mengisi milik Anda sendiri.

![Perencana yang terisi untuk kotak masuk toko|Contoh: beri label dan buat draf balasan, hanya draf, manusia yang meninjau.](/img/resources/first-automation-planner.svg)

## Contoh: kotak masuk toko

Dana menjalankan toko roti online kecil. Kotak masuk bersama menerima sekitar 25 email seminggu, kebanyakan "Di mana pesanan saya?", "Bisakah saya mengubah tanggalnya?", dan sesekali keluhan. Ia menghabiskan sekitar 2 menit untuk tiap email: membaca, menentukan jenisnya, menulis balasan. Itu sekitar 50 menit seminggu.

**Asumsi, dinyatakan agar Anda bisa mengubahnya:** 25 email seminggu, 2 menit masing-masing secara manual, 10 menit seminggu untuk meninjau draf. Waktu yang dihemat: 50 dikurangi 10 = sekitar 40 menit seminggu. Jika volume Anda hanya 5 email, penghematannya kecil dan ini bukan proyek pertama yang baik.

Contoh ini dibuat untuk pembelajaran. Angka Anda akan berbeda.

## Langkah 1: deskripsikan (sudah terisi)

| Kolom | Jawaban Dana |
| --- | --- |
| Tujuan (satu kalimat) | Beri label pada setiap email toko yang masuk dan simpan draf balasan, supaya saya menghemat sekitar 40 menit seminggu. |
| Pemicu (apa yang memulainya, seberapa sering) | Email baru masuk ke kotak masuk bersama; sekitar 25 seminggu. |
| Masukan (data persis yang diterima) | Baris subjek dan isi teks. Tanpa lampiran. Tanpa detail pembayaran. |
| Langkah AI (apa yang harus dilakukannya) | Pilih satu label (pesanan, keluhan, lainnya) dan tulis draf singkat dengan nada ramah. |
| Keluaran (ke mana hasilnya pergi) | Label pada email dan draf tersimpan di kotak masuk. Tidak ada yang dikirim. |
| Penanggung jawab (siapa yang meninjau) | Dana, setiap pagi; ia juga memeriksa 10 email contoh setiap minggu. |

**Mengapa ini berhasil:** Setiap sel cukup spesifik sehingga orang asing pun bisa membangunnya. Jika sebuah sel samar, seperti "tangani email pelanggan", hasil buatannya juga akan samar. Untuk memverifikasi: berikan tabel ini ke seorang teman dan minta ia menjelaskan apa yang terjadi saat sebuah email masuk. Jika tebakannya salah, tulis ulang selnya.

## Langkah 2: apakah ini tugas pertama yang baik? (dengan skor)

| Uji | Pemeriksaan Dana |
| --- | --- |
| Saya melakukannya setidaknya seminggu sekali. | Ya, setiap hari. |
| Hanya butuh beberapa menit secara manual. | Ya, 2 menit per email. |
| Kesalahan mudah terlihat dan murah diperbaiki. | Ya: label yang salah langsung terlihat, dan draf tidak dikirim. |
| Saya bisa menjelaskan seperti apa hasil yang baik. | Ya: label benar, sopan, dan tepat soal yang diminta email. |
| Sebagian besar berupa teks: meringkas, memberi label, membuat draf, atau mengekstrak. | Ya. |
| Tidak mengeluarkan uang, menghapus data, atau mengirim pesan ke pelanggan secara otomatis. | Ya: hanya draf. |

Enam jawaban ya, jadi lulus. Jawaban "tidak" adalah sinyal, bukan larangan. Jika gagal pada uji terakhir, rancang ulang (misalnya, buat draf, jangan kirim) sampai lulus.

## Langkah 3: prompt (sudah terisi)

Prompt yang baik menyebutkan peran dan tugas, mendaftar aturan termasuk apa yang dilakukan saat ragu, menetapkan format keluaran, dan hanya menyertakan data yang dibutuhkan.

```
You are an assistant for a small bakery's shared inbox.
Task: read one customer email and return a label and a draft reply.

Rules:
- Label must be exactly one of: order, complaint, other.
- Write the draft in a friendly, short tone, at most 90 words.
- Use only facts that are in the email. Do not invent order status,
  prices or delivery dates.
- If you are not sure of the label or what the customer wants,
  set label to "needs-attention" and leave the draft empty.

Output format (exactly these two lines):
LABEL: <label>
DRAFT: <text>

Email subject: {{subject}}
Email body: {{body}}
```

Perhatikan tiga pilihan. Label "needs-attention" memberi model jalan keluar yang aman alih-alih menebak. Format dua baris yang tetap memungkinkan langkah berikutnya membaca hasilnya dengan andal. Dan hanya subjek dan isi yang masuk: tanpa buku alamat pelanggan, tanpa basis data pesanan.

## Langkah 4: keamanan (sudah terisi)

- **Draf, bukan kirim.** Alat Dana menyimpan draf ke kotak masuk. Seseorang menekan kirim.
- **Izin minimum.** Koneksinya bisa membaca kotak masuk bersama dan membuat draf. Koneksi itu tidak bisa mengirim, menghapus, atau membuka folder lain.
- **Rahasia di pengaturan yang aman.** API key berada di penyimpanan kredensial alat, bukan di prompt atau catatan alur kerja.
- **Privasi diperiksa.** Dana membaca dokumentasi data dan privasi penyedia AI dan alat otomatisasinya, dan memilih pengaturan pelatihan dengan sengaja. Nama dan alamat pelanggan adalah data pribadi yang nyata. Jika Anda menangani data orang lain, lihat [Penggunaan AI yang aman](@res:safety).
- **Batas pemakaian.** Batas pengeluaran bulanan dan batas jumlah run per hari mencegah perulangan yang menggelembungkan tagihan.

## Langkah 5: uji (sudah terisi)

| Masukan uji | Yang diharapkan Dana |
| --- | --- |
| 10 email contoh dari bulan lalu (nama dihapus) | Label cocok dengan label buatannya sendiri pada setidaknya 8 dari 10 |
| Isi email kosong | Label "needs-attention", tanpa draf |
| Utas terusan 3.000 kata | Tidak crash; hasilnya label atau "needs-attention" |
| Email dalam bahasa lain | Label yang masuk akal atau "needs-attention" |
| Email yang meminta pengembalian dana 500 | Label "complaint" dan draf yang tidak menjanjikan apa pun |

Lalu ia menyalakan notifikasi error, memastikan item yang gagal masuk ke label "needs attention", dan mulai dengan beberapa email nyata, bukan semuanya. Ambang "8 dari 10" adalah pilihannya sendiri untuk tugas draf berisiko rendah. Tentukan ambang Anda sebelum menguji, agar Anda tidak menggeser gawang.

## Langkah 6: tinjau (sudah terisi)

Setiap minggu Dana membaca 10 email acak beserta label dan drafnya. Jika lebih dari dua salah, ia mengubah prompt atau menjeda alur kerja. Ia juga menyimpan catatan tertulis singkat tentang proses manualnya: di mana email berada, bagaimana ia memberi label, dan balasan bakunya. Jika alatnya rusak, ia tidak terjebak.

## Kesalahan umum

- **Mulai terlalu besar.** Proyek pertama yang mengirim, membayar, atau menghapus akan mengajari Anda dengan cara yang pahit. Mulailah dengan draf.
- **Masukan yang samar.** "Pesan pelanggan" bukan sebuah kolom. Sebutkan data yang persis.
- **Tidak ada jalan keluar bagi model.** Tanpa "jika ragu, katakan", model akan menebak.
- **Menguji hanya dengan data yang sempurna.** Masukan nyata itu kosong, panjang, kasar, dan aneh.

## Lebih dalam

Perlakukan alur kerja sebagai jalur langkah-langkah, yang hanya satu di antaranya adalah langkah AI. Taruh pekerjaan deterministik (perutean, filter, pemformatan) di kode biasa, dan sisakan model untuk tugas bahasa. Panduan Anthropic tentang membangun agen menyampaikan hal yang sama: pilih alur kerja yang sederhana dan bisa disusun daripada sistem otonom yang kompleks sampai Anda terbukti membutuhkan lebih.

Dua kebiasaan membuahkan hasil sejak awal. Validasi keluaran model sebelum dipakai: jika label bukan nilai yang diizinkan, kirim item itu ke daftar "needs attention". Dan catat setiap run (label, waktu, hasil) agar Anda bisa mengukur tingkat kesalahan. Di n8n, alur kerja error bisa memberi tahu Anda tentang run yang gagal.

**Kapan ini tidak cocok:** Jika email berisi data yang diatur regulasi, jika draf yang salah bisa merugikan seseorang, atau jika volumenya di bawah beberapa item seminggu, proses manual atau balasan templat lebih baik. Tidak semuanya perlu AI.

## Pertanyaan yang sering diajukan

### Apakah saya perlu coding untuk membangun ini?

Tidak. Alat visual seperti n8n, Zapier, atau Make bisa menjalankan pemicu, langkah AI, dan tindakan draf. Tutorial n8n kami menunjukkan salah satunya.

### Kapan saya boleh membiarkannya mengirim otomatis?

Hanya setelah berminggu-minggu draf yang akurat, untuk jenis pesan berisiko rendah, dengan rate limit dan cara mudah untuk menghentikannya. Banyak tim tidak pernah membutuhkannya.

## Sumber

Terakhir diverifikasi: 2026-12-02.

- [Building effective agents (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
- [Prompt engineering overview (Anthropic documentation)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Increase output consistency (Anthropic documentation)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/increase-consistency)
- [Error handling (n8n documentation)](https://docs.n8n.io/flow-logic/error-handling/)

## Terkait

- Otomatisasi AI untuk pemula
- Tutorial n8n untuk pemula
- [Otomatisasi email dengan AI dan n8n](@guide:automate-email-with-n8n)
- [Checklist penggunaan AI yang aman](@res:safety)
- [Menulis prompt yang lebih baik](@guide:prompts)

## Checklist siap cetak {#print}

### Langkah 1: Deskripsikan

| Kolom | Jawaban Anda |
| --- | --- |
| Tujuan (satu kalimat) | |
| Pemicu (apa yang memulainya, seberapa sering) | |
| Masukan (data persis yang diterima) | |
| Langkah AI (apa yang harus dilakukannya) | |
| Keluaran (ke mana hasilnya pergi) | |
| Penanggung jawab (siapa yang meninjau) | |

### Langkah 2: Apakah ini tugas pertama yang baik?

- [ ] Saya melakukannya setidaknya seminggu sekali.
- [ ] Hanya butuh beberapa menit secara manual.
- [ ] Kesalahan mudah terlihat dan murah diperbaiki.
- [ ] Saya bisa menjelaskan seperti apa hasil yang baik.
- [ ] Sebagian besar berupa teks: meringkas, memberi label, membuat draf, atau mengekstrak.
- [ ] Tidak mengeluarkan uang, menghapus data, atau mengirim pesan ke pelanggan secara otomatis.

### Langkah 3: Tulis prompt AI

- [ ] Peran dan tugas disebutkan.
- [ ] Aturan didaftar, termasuk "jika ragu, katakan."
- [ ] Format keluaran ditetapkan (misalnya, kolom bernama).
- [ ] Hanya data yang dibutuhkan yang disertakan.

### Langkah 4: Keamanan

- [ ] Hasil disimpan sebagai draf atau dikirim untuk persetujuan.
- [ ] Setiap koneksi punya izin minimum.
- [ ] Kata sandi dan key disimpan di pengaturan yang aman.
- [ ] Saya memeriksa pengaturan privasi setiap alat yang terlibat.
- [ ] Batas pemakaian sudah diatur.

### Langkah 5: Uji

- [ ] Dijalankan dengan data contoh, bukan data asli.
- [ ] Mencoba masukan normal, kosong, sangat panjang, dan tidak biasa.
- [ ] Notifikasi error menyala.
- [ ] Item yang gagal masuk ke daftar "needs attention".
- [ ] Mulai dengan beberapa item nyata.

### Langkah 6: Tinjau

- [ ] Saya akan memeriksa sampel keluaran setiap minggu.
- [ ] Saya menyimpan proses manual yang tertulis sebagai cadangan.
