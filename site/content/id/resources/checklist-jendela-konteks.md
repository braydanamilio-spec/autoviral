---
id: context
title: Mengapa AI Lupa Instruksi Anda: Pemecahan Masalah Jendela Konteks
description: Mengapa chat yang panjang makin memburuk: lima gejala, penyebab dan perbaikannya, plus prompt serah terima 200 kata dan hitungan token untuk chat 20 giliran yang khas.
date: 2026-11-19
updated: 2026-12-02
verified: 2026-12-02
format: troubleshooting
tags: jendela konteks | chat panjang | lupa | ringkasan serah terima | token | dokumen panjang
value: Tabel gejala ke perbaikan untuk chat panjang dan tempelan besar, prompt serah terima siap salin, dan hitungan token yang menunjukkan mengapa sebagian besar "lupa" bukan karena jendela penuh.
image: /img/resources/context-window-checklist.svg
image_alt: Tabel yang memetakan lima gejala chat AI yang panjang, seperti aturan diabaikan atau balasan terpotong, ke kemungkinan penyebab dan perbaikannya.
---

Chat Anda bagus selama sepuluh menit. Lalu AI berhenti mengikuti format Anda, mengulang dirinya sendiri, atau mengabaikan halaman terakhir dokumen Anda. Tebakan yang umum adalah "jendelanya penuh". Sering kali tidak. Chat 20 giliran dengan satu dokumen 6.000 kata yang ditempel berukuran sekitar 17.000 token (hitungannya kami tunjukkan di bawah), jauh di bawah batas sebagian besar model saat ini. Penyebabnya biasanya kekacauan, posisi, atau penyimpangan topik, dan masing-masing punya perbaikan yang berbeda.

![Gejala chat yang panjang, penyebab, dan perbaikannya|Lima gejala dipetakan ke penyebab dan perbaikan](/img/resources/context-window-checklist.svg)

Pakai halaman ini seperti buku panduan perbaikan: temukan gejalanya, periksa penyebabnya, terapkan perbaikannya, lalu verifikasi. Untuk latar belakangnya, baca [jendela konteks dijelaskan](@guide:context).

## Pertama, apa saja yang ada di jendela

Jendela konteks adalah semua yang dibaca model untuk satu balasan. Setiap bagian di bawah ini dihitung, dan balasan yang Anda tunggu juga memakai ruang.

| Bagian | Dihitung? |
| --- | --- |
| Instruksi sistem | Ya |
| Semua pesan sebelumnya | Ya |
| Berkas yang ditempel atau dilampirkan | Ya |
| Hasil alat dan pencarian | Ya |
| Balasan yang sedang ditulis | Ya |

Ukuran jendela berbeda menurut model dan paket, dan sering berubah. [Dokumentasi jendela konteks](https://platform.claude.com/docs/en/build-with-claude/context-windows) Anthropic mencantumkan batas yang berbeda untuk model yang berbeda, jadi periksa model persis yang Anda pakai. Beberapa aplikasi juga memangkas atau meringkas pesan lama tanpa memberi tahu Anda; jika perilakunya tiba-tiba berubah, curigai hal ini juga.

## Gejala 1: "Bagian terakhir dokumen saya diabaikan"

**Kemungkinan penyebab:** Anda menempelkan jauh lebih banyak daripada yang dibutuhkan tugas, sehingga bagian yang berguna berada di tengah masukan yang panjang. Liu dkk. ([Lost in the Middle](https://arxiv.org/abs/2307.03172)) menemukan bahwa model memakai informasi kurang andal ketika berada di tengah masukan yang panjang dibandingkan di awal atau akhir.

**Perbaikan:**

- Tanyakan: apakah saya butuh seluruh dokumen, atau satu bagian? Tempel bagiannya saja.
- Buang teks pengisi: header, tanda tangan, teks berulang.
- Tulis tujuan dan format keluaran dalam satu atau dua kalimat.
- Taruh pertanyaan di dekat materinya, atau ulangi setelahnya. [Panduan prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) Anthropic menyarankan menaruh dokumen panjang lebih dulu dan pertanyaan di akhir untuk masukan panjang, dan menyebut hal ini dapat meningkatkan kualitas dalam pengujiannya. Anggap ini petunjuk yang perlu Anda verifikasi pada tugas Anda.

**Verifikasi:** Ajukan pertanyaan yang jawabannya hanya ada di bagian tengah. Jika masih meleset, pecah dokumennya dan bertanya sekali per bagian.

## Gejala 2: "Instruksi awal saya tidak diikuti lagi"

**Kemungkinan penyebab:** Instruksi dari giliran 1 bersaing dengan semua yang dikatakan sesudahnya. Aturan yang diberikan sekali, jauh di belakang, mudah hilang.

**Perbaikan:** Nyatakan ulang aturan itu dalam satu baris pendek di awal pesan Anda berikutnya. Untuk aturan yang selalu Anda butuhkan, taruh di system prompt atau instruksi proyek, bukan di chat. Lihat [system prompt dijelaskan](@guide:system-prompts).

**Verifikasi:** Setelah menyatakan ulang, minta satu keluaran uji dan periksa. Jika aturannya bekerja lagi selama beberapa giliran, penyebabnya adalah penyimpangan.

## Gejala 3: "Chat makin panjang dan kualitasnya makin buruk"

**Kemungkinan penyebab:** Topik menyimpang. Chat memuat tiga pokok bahasan, dan detail lama menarik jawaban ke arah lain.

**Perbaikan:**

- Apakah topiknya masih sama? Jika tidak, mulai chat baru.
- Sudah lewat sekitar 20 giliran? Minta ringkasan dan lanjutkan di chat baru. Angka 20 adalah patokan kami, bukan batas yang didokumentasikan.
- Pakai prompt serah terima di bawah.

**Verifikasi:** Di chat baru, ajukan satu pertanyaan yang butuh keputusan lama. Jika ringkasannya bagus, jawabannya cocok.

### Ringkasan serah terima 200 kata

```text
Summarize our conversation in under 200 words:
1. Goal
2. Decisions made
3. Constraints and preferences
4. Open questions
5. Next step
```

Tempel hasilnya sebagai pesan pertama chat baru. Bacalah sebelum menempelkan: ringkasan yang salah membawa fakta yang salah ke chat baru.

## Gejala 4: "Jawabannya berhenti di tengah"

**Kemungkinan penyebab:** Masukan dan keluaran berbagi jendela. Tempelan yang sangat besar menyisakan sedikit ruang untuk balasan yang panjang.

**Perbaikan:** Sisakan ruang untuk jawaban yang panjang: perpendek masukan, atau minta keluaran dalam bagian-bagian ("tulis bagian 1 sampai 3 dulu"). **Verifikasi:** balasan kini berakhir dengan penutup yang wajar, bukan di tengah kalimat.

## Gejala 5: "Mengulang atau bertentangan dengan dirinya sendiri"

**Kemungkinan penyebab:** Pesan-pesan sebelumnya memuat kedua versi suatu keputusan (draf satu dan draf dua), dan model tidak punya alasan untuk memilih yang terbaru.

**Perbaikan:** Sebutkan mana yang final: "Abaikan draf 1. Versi 3 adalah yang berlaku." Atau mulai chat baru dengan hanya teks finalnya.

## Contoh hitungan: seberapa besar chat 20 giliran?

Asumsi (milik kami, untuk ilustrasi): pesan Anda rata-rata 80 kata, balasan rata-rata 250 kata, Anda menempelkan satu dokumen 6.000 kata, dan 100 token sekitar 75 kata bahasa Inggris ([artikel bantuan](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) OpenAI). Tokenizer yang sebenarnya bervariasi, jadi anggap ini perkiraan.

- Kata per giliran: 80 + 250 = 330, jadi 20 giliran adalah 6.600 kata.
- Tambahkan dokumennya: 6.600 + 6.000 = 12.600 kata.
- Token: 12.600 / 0,75 = **16.800 token**.

Jika jendela model Anda 200.000 token, itu 8,4%. Tidak ada yang jatuh dari jendela. Jadi "lupa" di sini soal perhatian dan kekacauan, bukan kapasitas. Memangkas dokumen menjadi satu bagian relevan sepanjang 1.500 kata akan menurunkan total menjadi 8.100 kata, sekitar 10.800 token.

## Kesalahan umum

- Memulai jawaban dengan "jendelanya penuh" sebelum mengukur.
- Melanjutkan chat yang mencampur beberapa pekerjaan.
- Menempelkan seluruh laporan untuk pertanyaan tentang satu tabel.
- Memercayai ringkasan serah terima tanpa membacanya.
- Menganggap jendela besar yang diiklankan berarti kualitas sama di seluruh bagiannya.

## Lebih dalam

**Biaya dan kecepatan.** Setiap giliran mengirim ulang seluruh riwayat, jadi chat yang panjang makin mahal di setiap giliran dan menjawab lebih lambat. Jika bagian pembuka identik di semua permintaan, [prompt caching](@guide:caching) bisa membuat awalan yang berulang itu lebih murah.

**Alat dan hasil pencarian.** Agen memenuhi jendela dengan keluaran alat. Minta alat memberi hasil kecil, dan bersihkan atau ringkas hasil yang lama.

**Pencarian sebagai ganti menempel.** Jika Anda terus membutuhkan bagian dari korpus besar, [RAG](@guide:rag) hanya mengirim potongan yang relevan setiap kali.

**Kapan saran kami tidak berlaku:** Jika alat Anda mengelola konteks untuk Anda (ringkasan otomatis, fitur memori), sebagian langkah sudah dikerjakan. Periksa dokumentasinya. Angka 20 giliran dan batas 200 kata adalah kebiasaan yang cocok bagi kami, bukan spesifikasi.

## Pertanyaan yang sering diajukan

### Bagaimana saya tahu berapa banyak token yang saya pakai?

Gunakan penghitung token dari penyedia Anda atau kolom usage di respons API. Aplikasi chat sering tidak menampilkan apa pun, jadi perkirakan: 100 token sekitar 75 kata bahasa Inggris.

### Haruskah saya selalu memulai chat baru untuk setiap tugas?

Untuk tugas yang tidak berhubungan, ya. Untuk satu tugas yang saling terkait, pertahankan satu chat dan ringkas ketika sudah panjang.

### Apakah jendela yang lebih besar mengatasi lupa?

Ia menghilangkan batas keras, bukan masalah perhatian. Posisi dan kekacauan tetap berpengaruh, jadi jaga masukan tetap terfokus.

### Di mana sebaiknya saya menaruh pertanyaan di prompt yang panjang?

Di dekat materinya, atau diulang setelahnya. Periksa mana yang lebih baik pada tugas Anda sendiri.

### Amankah ringkasan serah terima untuk data pribadi?

Ringkasan itu menyalin apa pun yang ada di chat. Hapus semua yang tidak akan Anda tempel ke alat baru. Lihat [menggunakan AI dengan aman](@guide:safety).

## Sumber

Terakhir diverifikasi: 2026-12-02.

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

Hitungan token adalah perkiraan kami sendiri dari asumsi yang disebutkan, bukan hasil pengukuran.

## Terkait

- [Jendela konteks dijelaskan](@guide:context)
- [Apa itu token](@guide:tokens)
- [Prompt caching dijelaskan](@guide:caching)
- [RAG untuk pemula](@guide:rag)
- [Bangun RAG kecil dan ujilah](@res:rag)

## Daftar periksa untuk dicetak {#print}

### Sebelum menempel

- [ ] Apakah saya butuh seluruh dokumen, atau hanya satu bagian?
- [ ] Sudahkah saya membuang teks pengisi (header, tanda tangan, teks berulang)?
- [ ] Sudahkah saya menulis tujuan dan format keluaran dalam satu atau dua kalimat?
- [ ] Apakah pertanyaan ditaruh di dekat materinya, atau diulang setelahnya?

### Selama chat panjang

- [ ] Apakah topiknya masih sama? Jika tidak, mulai chat baru.
- [ ] Apakah model berhenti mengikuti instruksi awal? Nyatakan ulang.
- [ ] Apakah saya sudah memakai lebih dari sekitar 20 giliran? Minta ringkasan.
- [ ] Apakah saya menyisakan ruang untuk jawaban yang panjang?

### Ketika sudah panjang

- [ ] Saya memakai ringkasan serah terima 200 kata dan menempelkannya sebagai pesan pertama chat baru.
- [ ] Saya ingat apa saja yang memenuhi jendela: instruksi, pesan sebelumnya, berkas, hasil alat, dan balasan.
- [ ] Saya memeriksa dokumentasi model saya, karena ukuran jendela berbeda-beda dan sering berubah.
