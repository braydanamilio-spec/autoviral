---
id: tokens
title: Token AI Dijelaskan: Mitos, Fakta, dan Cara Menghitungnya
description: Apa itu token AI, cara memperkirakannya (sekitar 4 karakter atau 0,75 kata), dan enam mitos yang membuat obrolan jadi lebih mahal, dengan contoh hitungan.
date: 2026-11-18
updated: 2026-12-02
verified: 2026-12-02
format: myth-fact
tags: token | jendela konteks | biaya | prompt caching | menghitung
value: Enam mitos token yang umum, masing-masing dengan hitungan yang bisa Anda ulangi, plus daftar periksa sepuluh poin untuk berhemat.
image: /img/resources/tokens-cheat-sheet.svg
image_alt: Diagram batang token input yang naik dari 3.050 menjadi 3.750 selama tiga giliran dalam satu obrolan, dengan patokan token untuk bahasa Inggris.
---

Seorang teman menempelkan laporan tiga halaman ke obrolan dan mengajukan tiga pertanyaan pendek. Ia mengira hanya memakai beberapa ratus token. Di banyak pengaturan obrolan, ia mengirim sekitar 10.200 token input, karena setiap giliran membawa laporan itu lagi. Angka di bawah adalah contoh dengan asumsi yang dinyatakan, bukan pengukuran atas produk tertentu.

![Token input bertambah di setiap giliran obrolan|Contoh: laporan 3.000 token plus tiga pertanyaan pendek. Ilustrasi, bukan pengukuran.](/img/resources/tokens-cheat-sheet.svg)

Halaman ini membahas enam mitos tentang token. Masing-masing punya fakta, hitungan yang bisa Anda ulangi, dan cara mengeceknya sendiri. Daftar periksa untuk dicetak ada di bagian akhir.

## Pertama, apa itu token

Token adalah potongan teks yang dibaca atau ditulis model. Bisa berupa satu kata utuh, bagian dari kata, tanda baca, atau sepotong kode. Program yang disebut tokenizer memotong teks Anda menjadi potongan-potongan ini sebelum model melihatnya. Lihat [panduan LLM dalam bahasa sederhana](@guide:llm-explained) kami untuk memahami posisinya.

Untuk teks bahasa Inggris biasa, patokan kasar sudah cukup baik untuk perencanaan:

| Butir | Perkiraan token |
| --- | --- |
| 1 token | sekitar 4 karakter atau 0,75 kata |
| 100 kata | 130 sampai 140 |
| 1 halaman (500 kata) | 650 sampai 700 |
| 1.000 kata | 1.300 sampai 1.400 |

Ini perkiraan. Hitungan persisnya bergantung pada model, karena setiap keluarga model punya tokenizer sendiri.

## Mitos 1: "Token itu sama dengan kata"

**Faktanya:** Token sering kali lebih kecil atau lebih besar daripada kata. Kata pendek yang umum biasanya satu token. Kata panjang atau langka terpecah menjadi beberapa potongan. Angka, emoji, dan kode sering terpecah banyak.

**Hitung:** Ambil 1.000 kata bahasa Inggris. Dengan 0,75 kata per token, bagi: 1.000 / 0,75 = sekitar 1.333 token. Itu cocok dengan tabel.

**Cara memastikan:** Tempel teks Anda sendiri ke penghitung token milik penyedia Anda. Anthropic mendokumentasikan [penghitungan token](https://docs.anthropic.com/en/docs/build-with-claude/token-counting), dan OpenAI menyediakan [halaman tokenizer](https://platform.openai.com/tokenizer) untuk modelnya.

## Mitos 2: "Hanya yang saya ketik yang dihitung"

**Faktanya:** Kedua sisi dihitung: token input (yang Anda kirim) dan token output (yang ditulis model). Penyedia biasanya menetapkan harga keduanya secara terpisah. Periksa halaman harga terkini penyedia Anda untuk tarif sebenarnya.

**Hitung:** Anda mengirim brief 500 kata (sekitar 675 token) dan menerima jawaban 800 kata (sekitar 1.075 token). Giliran itu memakai sekitar 1.750 token secara total, dan lebih dari separuhnya adalah balasan.

**Cara memastikan:** Sebagian besar API mengembalikan field usage berisi hitungan input dan output untuk setiap panggilan. Di aplikasi obrolan, cari indikator penggunaan atau konteks jika ada.

## Mitos 3: "Setiap pesan baru mulai dari nol"

**Faktanya:** Model tidak punya ingatan di antara panggilan. Untuk melanjutkan percakapan, aplikasi mengirim ulang pesan sebelumnya. Jadi setiap giliran cenderung lebih besar daripada yang sebelumnya.

**Contoh hitungan (asumsi kami):** Laporan 3.000 token. Setiap pertanyaan 50 token. Setiap jawaban 300 token. Aplikasi mengirim ulang semuanya di setiap giliran dan tidak memperpendek riwayat.

| Giliran | Yang dikirim | Token input | Output |
| --- | --- | --- | --- |
| 1 | laporan + pertanyaan | 3.050 | 300 |
| 2 | giliran 1 (input + jawaban) + pertanyaan baru | 3.400 | 300 |
| 3 | giliran 2 (input + jawaban) + pertanyaan baru | 3.750 | 300 |
| Total | | 10.200 | 900 |

Jika Anda memulai obrolan baru dengan hanya satu bagian yang dibutuhkan (misalnya 500 token), tiga giliran akan jauh lebih murah. Sebagian aplikasi memangkas atau memampatkan pesan lama, jadi total sebenarnya bisa berbeda.

**Cara memastikan:** Panggil API dua kali dan bandingkan hitungan input yang dilaporkan, atau perhatikan meter konteks jika aplikasi Anda punya.

## Mitos 4: "Jendela konteks yang lebih besar berarti saya harus mengisinya penuh"

**Faktanya:** Jendela konteks adalah jumlah maksimum yang bisa ditangani model dalam satu percakapan, input dan output digabung. Itu batas, bukan target. Jendela yang lebih penuh lebih mahal dan lebih lambat, dan bagian yang relevan bisa tenggelam di antara yang lain. [Dokumentasi jendela konteks](https://platform.claude.com/docs/en/build-with-claude/context-windows) Anthropic menjelaskan apa yang mengisi jendela. [Panduan jendela konteks](@guide:context) kami membahas sisi praktisnya.

**Hitung:** Misalkan jendela Anda 200.000 token. Buku 600 halaman dengan sekitar 650 token per halaman kira-kira 390.000 token. Tidak muat. Satu bab 10 halaman (sekitar 6.500 token) muat dengan mudah dan biasanya memberi jawaban yang lebih tajam.

**Cara memastikan:** Ajukan pertanyaan yang jawabannya ada di tengah tempelan panjang dan lihat apakah model menemukannya. Lalu ulangi dengan hanya bagian yang relevan.

## Mitos 5: "Bahasa lain dan kode biayanya sama"

**Faktanya:** Aturan 4 karakter berlaku untuk prosa bahasa Inggris. Banyak bahasa lain, kode sumber, JSON, dan tabel biasanya butuh lebih banyak token untuk makna yang sama. Besar selisihnya bergantung pada tokenizer, jadi kami tidak memberi pengali tetap.

**Hitung:** Jangan menebak. Ambil paragraf yang sama dalam dua bahasa dan jalankan keduanya lewat penghitung. Bandingkan totalnya.

**Cara memastikan:** Selalu hitung data nyata Anda ketika pekerjaannya besar atau berulang.

## Mitos 6: "Penalaran dan alat itu gratis"

**Faktanya:** Sebagian model menghabiskan token untuk penalaran internal sebelum jawaban yang terlihat. Pemanggilan alat dan hasilnya juga masuk ke konteks. Periksa dokumentasi penyedia Anda untuk melihat bagaimana semua itu ditagih dan dihitung untuk model yang Anda pakai.

**Hitung:** Agen yang memanggil alat pencarian lima kali, masing-masing hasilnya sekitar 800 token, menambah sekitar 4.000 token sebelum ia menulis apa pun. Lihat [panduan agen AI](@guide:agents) kami untuk memahami bagaimana perulangan itu membesar.

**Cara memastikan:** Baca field usage setelah proses yang memakai alat, bukan hanya teks yang terlihat.

## Kesalahan umum

- Memperkirakan dari balasan yang terlihat saja dan melupakan riwayat yang dikirim ulang.
- Menempelkan dokumen penuh padahal hanya satu bagian yang dibutuhkan.
- Membiarkan satu obrolan terbuka berhari-hari untuk topik yang tidak berkaitan.
- Memercayai aturan 4 karakter untuk kode, tabel, atau teks non-Inggris.
- Memangkas token terlalu keras sampai prompt kehilangan konteks yang dibutuhkan model. Lebih sedikit token tidak selalu lebih baik; token yang lebih sedikit dan lebih baik, itu yang benar.

## Lebih dalam

**Tokenizer berbeda-beda.** Teks yang sama menghasilkan hitungan berbeda pada model yang berbeda, jadi anggaran yang dibuat dengan satu tokenizer bisa meleset di tokenizer lain. Hitung dengan tokenizer model yang akan Anda panggil.

**Caching mengubah harga input berulang.** Jika Anda mengirim instruksi panjang atau dokumen yang sama di setiap panggilan, [prompt caching](@guide:caching) bisa menurunkan biaya bagian yang berulang. Dukungan, ukuran minimum, dan batas waktu berbeda di tiap penyedia, jadi baca dokumentasi terkini. Lihat [dokumentasi prompt caching Anthropic](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching).

**Retrieval alih-alih menempel.** Jika sumbernya besar, [retrieval (RAG)](@guide:rag) hanya mengirim bagian yang penting untuk setiap pertanyaan.

**Pilihan model.** Model yang lebih kecil sering cukup untuk tugas sederhana. [Panduan memilih model](@guide:choosing-an-ai-model) kami punya metode keputusan.

**Kapan saran ini tidak berlaku:** Jika Anda memakai paket obrolan tarif tetap dan tidak pernah memanggil API, Anda mungkin tidak membayar per token. Batas konteks dan kecepatan tetap berlaku.

## Pertanyaan yang sering diajukan

### Berapa token dalam 1.000 kata?

Untuk prosa bahasa Inggris, sekitar 1.300 sampai 1.400. Anggap sebagai perkiraan dan hitung dengan alat penyedia Anda saat hasilnya penting.

### Apakah saya membayar token yang tidak saya lihat?

Mungkin. Riwayat yang dikirim ulang, instruksi sistem, hasil alat, dan penalaran semuanya bisa dihitung. Periksa field usage yang dikembalikan penyedia Anda.

### Apakah prompt yang lebih pendek selalu memberi jawaban yang lebih baik?

Tidak. Buang teks yang berulang dan tidak relevan, tetapi pertahankan fakta yang tidak mungkin diketahui model. [Panduan kebiasaan prompt](@guide:prompts) kami menunjukkan apa yang perlu dipertahankan.

### Mengapa obrolan panjang saya makin buruk dari waktu ke waktu?

Konteks terisi materi lama, dan fakta kunci bisa hilang. Ringkas utasnya, lalu mulai obrolan baru dengan ringkasan itu.

### Apakah token sama di setiap model?

Tidak. Setiap keluarga model punya tokenizer dan aturan penghitungan sendiri.

## Sumber

Terakhir diverifikasi: 2026-12-02.

- [Anthropic: token counting](https://docs.anthropic.com/en/docs/build-with-claude/token-counting)
- [Anthropic: context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)
- [OpenAI: tokenizer tool](https://platform.openai.com/tokenizer)

## Terkait

- [Apa itu token? Artikel lengkapnya](@guide:tokens)
- [Jendela konteks dijelaskan](@guide:context)
- [Prompt caching dijelaskan](@guide:caching)
- [Bedah prompt: dari buruk ke baik](@res:prompts)
- [RAG untuk pemula](@guide:rag)

## Daftar periksa untuk dicetak {#print}

### Apa itu token

- [ ] Token adalah potongan teks: kata, bagian dari kata, tanda baca, atau sepotong kode.
- [ ] Token input (yang saya kirim) dan token output (yang ditulis model) sama-sama dihitung.
- [ ] Jendela konteks = jumlah token maksimum dalam satu percakapan, input dan output digabung.

### Patokan (teks bahasa Inggris)

- [ ] 1 token kira-kira 4 karakter atau 0,75 kata.
- [ ] 100 kata adalah 130 sampai 140 token; 1 halaman (500 kata) adalah 650 sampai 700; 1.000 kata adalah 1.300 sampai 1.400.
- [ ] Bahasa lain, kode, dan data dengan format rumit biasanya butuh lebih banyak; saya memakai penghitung token penyedia saya untuk angka yang tepat.

### Berhemat

- [ ] Saya memulai obrolan baru saat topiknya berganti.
- [ ] Saya meminta format dan panjang keluaran yang spesifik.
- [ ] Saya hanya menempelkan bagian dokumen yang relevan.
- [ ] Saya membuang tanda tangan, header berulang, dan teks pengisi.
- [ ] Saya mengganti penjelasan panjang dengan daftar poin singkat.
- [ ] Saya memakai ulang instruksi stabil dengan prompt caching jika penyedia saya mendukungnya.
- [ ] Saya memakai model yang lebih kecil untuk tugas sederhana.
- [ ] Saya memeriksa hitungan token sebenarnya untuk pekerjaan yang penting atau mahal.
- [ ] Saya tahu bahwa penalaran dan hasil alat bisa menambah token.
- [ ] Saya meminta model merangkum utas yang panjang sebelum melanjutkan.

### Ingat

- [ ] Token yang lebih sedikit dan lebih baik: prompt yang terfokus biasanya lebih murah dan memberi jawaban yang lebih baik.
