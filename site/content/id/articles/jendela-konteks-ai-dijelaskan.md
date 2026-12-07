---
id: context
title: Jendela Konteks AI: Kenapa Chat Panjang Mulai Lupa
description: Atasi masalah jendela konteks AI: instruksi terlupa, jawaban makin melantur, galat terlalu panjang, dan fakta terabaikan, lengkap dengan penyebab dan solusi.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
value: Rumus anggaran konteks, templat prompt untuk dokumen panjang, uji posisi mandiri, dan daftar mode kegagalan, semuanya bersumber dari sumber primer.
verified: 2026-12-02
format: troubleshooting
opening: mistake
---

Kesalahan paling umum di chat AI yang panjang adalah menyalahkan modelnya. "Dia lupa yang tadi saya katakan" terasa seperti kecerobohan, jadi orang mengulang perintah dengan huruf kapital dan tanda seru. Padahal dalam kebanyakan kasus model tidak melupakan apa pun. Teksnya memang tidak ada di mejanya, atau terkubur begitu dalam sehingga nyaris tidak dihitung. Meja itu adalah **jendela konteks**: jumlah teks maksimum, diukur dalam [token](@guide:tokens), yang bisa dipertimbangkan model sekaligus. Model tidak mengingat Anda di antara dua giliran. Setiap balasan ditulis dari teks yang dikirim ulang sebagai input, dan jendela adalah batas ukuran untuk input itu ditambah balasan yang akan ditulis.

Halaman ini disusun menurut gejala. Cari gejala Anda, baca penyebab yang mungkin menurut urutan kemungkinan, jalankan pengecekan cepat, lalu terapkan solusinya.

## Indeks gejala

| Yang Anda lihat | Penyebab paling mungkin | Lompat ke |
| --- | --- | --- |
| Instruksi pertama saya terlupa | Pesan lama terbuang atau terkubur | Gejala 1 |
| Jawaban makin kabur seiring chat memanjang | Perhatian model terpecah di jendela yang penuh sesak | Gejala 2 |
| Muncul "terlalu panjang" atau galat 400 | Input ditambah balasan melebihi jendela | Gejala 3 |
| Fakta yang saya tempel tidak dipakai | Fakta berada di tengah input yang sangat panjang | Gejala 4 |
| Chat lambat dan mahal | Semuanya dikirim ulang di setiap giliran | Gejala 5 |

## Gejala 1: "Dia lupa instruksi di awal chat"

**Penyebab yang mungkin, berurutan**

1. Aplikasi diam-diam membuang pesan tertua ketika jendela penuh. Produk punya tiga cara menangani jendela yang penuh: menolak, membuang pesan lama, atau meringkas bagian lama lalu menyimpan ringkasannya.
2. Instruksinya masih ada, tetapi tertimbun banyak pesan sesudahnya.
3. Fitur "memori" menyisipkan teks lain yang bersaing dengan instruksi Anda. Memori menyimpan fakta pilihan lalu memasukkannya lagi ke chat berikutnya, jadi setiap kali ia memakai jendela lagi.

**Cara memastikan.** Tanyakan: "Kutip instruksi pertama saya kata demi kata." Kalau ia tidak bisa, teksnya sudah hilang (penyebab 1). Kalau ia bisa mengutipnya tetapi tetap mengabaikannya, curigai penyebab 2.

**Solusi.** Tulis ulang aturan kuncinya di pesan yang baru, jaga aturan tetap pendek, dan taruh aturan tetap di system prompt kalau produknya menyediakan (lihat [system prompt](@guide:system-prompts)). Untuk proyek panjang, buka chat baru dengan ringkasan: "Ringkas keputusan, pertanyaan terbuka, dan batasan kita dalam kurang dari 200 kata." Ini kompresi konteks manual yang berjalan di aplikasi apa pun.

## Gejala 2: "Jawaban makin buruk ketika chat makin panjang"

**Penyebab yang mungkin, berurutan**

1. Kekacauan. Teks lama yang setengah relevan bersaing dengan pertanyaan Anda saat ini untuk mendapat perhatian. Dokumentasi Anthropic menyebut gejala ini "context rot": makin banyak token, akurasi dan daya ingat menurun.
2. Instruksi awal dan akhir saling bertentangan.
3. Keluaran alat atau hasil pencarian yang besar ditempel ke chat dan tidak pernah dibuang.

**Cara memastikan.** Tempel pertanyaan terbaru Anda ke chat yang benar-benar baru, hanya dengan fakta yang dibutuhkan. Kalau jawabannya jelas lebih baik, kekacauan itulah biangnya.

**Solusi.** Tugas baru, chat baru. Bawa saja ringkasan singkat. Jangan memenuhi jendela hanya karena bisa: jendela besar memang memungkinkan Anda memasukkan lebih banyak, tetapi tiap giliran bisa jadi lebih lambat dan lebih mahal.

## Gejala 3: "Pesan terlalu panjang" atau galat API 400

**Penyebab yang mungkin, berurutan**

1. Input saja sudah melebihi jendela.
2. Input muat, tetapi input ditambah ruang yang dicadangkan untuk balasan tidak muat.
3. Input tersembunyi yang tidak Anda hitung: system prompt, definisi alat, dokumen hasil pencarian, gambar, token thinking.

**Cara memastikan.** Hitung dengan alat dari penyedia, jangan menebak. Sebagai gambaran kasar, [artikel bantuan token OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) menyebut 100 token setara sekitar 75 kata bahasa Inggris, jadi 100.000 token kira-kira 75.000 kata. Ukuran jendela berbeda menurut model dan paket: [dokumentasi jendela konteks Anthropic](https://platform.claude.com/docs/en/build-with-claude/context-windows) menyebut hingga 1 juta token di sebagian model dan 200.000 di model lain. Cek model yang Anda pakai.

**Solusi.** Kirim irisan yang relevan, bukan seluruh file: tempel bab 3 kalau hanya bab 3 yang penting, atau bagikan satu fungsi beserta dependensi langsungnya, bukan seluruh repositori. Untuk kumpulan dokumen yang besar, [RAG](@guide:rag) menemukan bagian yang relevan untuk Anda. Kecilkan panjang balasan yang diminta kalau balasanlah yang membuat total melewati batas.

## Gejala 4: "Fakta yang saya tempel diabaikan"

**Penyebab yang mungkin, berurutan**

1. Posisi. Liu dan kawan-kawan dalam ["Lost in the Middle"](https://arxiv.org/abs/2307.03172) menemukan bahwa model memakai informasi kurang andal ketika informasi itu berada di tengah input yang panjang dibanding di awal atau di akhir.
2. Pertanyaan letaknya jauh dari materi yang dirujuknya.
3. Faktanya ambigu atau dirumuskan berbeda dari pertanyaan.

**Cara memastikan.** Jalankan uji posisi di bagian "Lebih dalam" di bawah. Butuh sekitar 10 menit dan memberi Anda bukti untuk model Anda sendiri.

**Solusi.** Taruh materi panjang di depan dan pertanyaan di akhir, ulangi pertanyaan di bagian penutup, dan minta model mengutip bagian yang ia andalkan. Templatnya ada di bawah.

## Gejala 5: "Chat lambat dan mahal"

**Penyebab yang mungkin, berurutan**

1. Seluruh percakapan dikirim ulang di setiap giliran, sehingga biaya dan jeda naik seiring panjang chat.
2. Keluaran alat yang besar dikirim ulang di setiap putaran agen (lihat [panduan agen](@guide:agents)).
3. Awalan panjang yang tidak berubah dihitung ulang setiap kali.

**Cara memastikan.** Lihat angka pemakaian yang dikembalikan API atau ditampilkan aplikasi Anda. Token input yang naik di tiap giliran membenarkan penyebab 1.

**Solusi.** Ringkas riwayat, pangkas hasil alat, dan pakai ulang teks yang stabil lewat [prompt caching](@guide:caching) bila penyedia mendukung. Caching mengubah apa yang Anda bayar, bukan apakah teks itu dihitung dalam jendela.

## Lebih dalam: rumus anggaran, templat, dan uji posisi

**Rumus anggaran.** Input yang bisa dipakai = jendela - ruang balasan - system prompt - definisi alat. Semua yang ada di permintaan dihitung, termasuk hasil alat, gambar, dan di banyak model token thinking. Contoh dengan angka asumsi: jendela 200.000, 8.000 dicadangkan untuk balasan, 2.000 system prompt, 3.000 alat, menyisakan sekitar 187.000 untuk dokumen dan riwayat.

**Perilaku saat melewati batas (API Anthropic, menurut dokumentasinya).** Jika input saja melebihi jendela, API mengembalikan galat 400. Pada model yang lebih baru, input ditambah output maksimum bisa melebihi jendela, dan pembuatan teks berhenti dengan stop reason khusus. Penyedia lain berbeda, jadi uji sendiri.

**Templat untuk dokumen panjang.** Taruh materi di depan, pertanyaan di akhir:

```
<documents>
  <document><source>[nama file]</source><document_content>[teks]</document_content></document>
</documents>
<instructions>[aturan, format keluaran, "kutip bagian yang kamu andalkan"]</instructions>
<question>[pertanyaanmu, diulang di sini di bagian akhir]</question>
```

[Panduan prompting Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) menyarankan urutan ini untuk input 20.000 token ke atas, dan melaporkan bahwa pertanyaan di akhir bisa meningkatkan kualitas dalam pengujian mereka. Anggap itu petunjuk yang perlu Anda uji pada tugas Anda sendiri.

**Uji posisi (10 menit).** Pilih dokumen panjang dan satu fakta yang sudah Anda ketahui. Ajukan pertanyaan yang sama dengan fakta di dekat awal, tengah, dan akhir. Jalankan masing-masing tiga kali dan catat berapa kali ia benar.

| Posisi fakta | Percobaan 1 | Percobaan 2 | Percobaan 3 |
| --- | --- | --- | --- |
| Awal | | | |
| Tengah | | | |
| Akhir | | | |

Ini bukti milik Anda untuk model Anda. Artikel ini tidak menerbitkan tolok ukur.

**Mode kegagalan:**

- Pemotongan diam-diam di aplikasi chat, sehingga aturan menghilang.
- Mengirim ulang keluaran alat yang sangat besar di setiap giliran agen.
- Fitur memori yang menambah teks tersembunyi.

**Kapan ini tidak berlaku:** Untuk chat singkat dan file kecil, semua ini tidak penting. Kalau penyedia menawarkan peringkasan giliran lama di sisi server, pahami dulu cara kerjanya sebelum membuat sendiri. Untuk sesi coding, cara berkas proyek dan sesi memakai jendela dibahas di [panduan Claude Code](@guide:claude-code).

## Poin penting

- Jendela konteks adalah jumlah token maksimum yang bisa ditangani model sekaligus, input dan output bersama-sama.
- Instruksi, riwayat, file, hasil alat, dan balasan berbagi ruang yang sama.
- Chat panjang bisa menurun kualitasnya sebelum menyentuh batas, jadi jaga tetap fokus.
- Ringkasan, chat baru, kutipan yang tepat sasaran, dan caching adalah solusi utamanya.
- Ukuran jendela sering berubah. Cek dokumentasi untuk model yang Anda pakai.


Lembar [daftar periksa jendela konteks](@res:context) gratis di bawah memberi Anda rutinitas singkat yang bisa dijalankan sebelum menempelkan dokumen besar atau melanjutkan chat panjang. Untuk struktur prompt, lihat juga [kebiasaan menulis prompt](@guide:prompts).

## Sumber

**Terakhir diverifikasi: 2026-12-06.**

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (long context)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu et al., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Pertanyaan yang sering diajukan

### Apakah jendela konteks sama dengan memori model?

Kurang lebih, ia adalah memori kerja jangka pendek model untuk respons yang sedang dibuat. Ia bukan penyimpanan jangka panjang. Fitur memori di sebagian aplikasi adalah lapisan terpisah yang memasukkan kembali fakta tersimpan ke dalam jendela.

### Apakah jendela konteks yang lebih besar selalu menghasilkan jawaban lebih baik?

Tidak. Jendela besar memungkinkan Anda memasukkan lebih banyak materi, tetapi input yang sangat panjang bisa lebih lambat, lebih mahal, dan kadang kurang andal memakai detail di bagian tengah. Konteks yang fokus biasanya menang.

### Mengapa AI melupakan instruksi pertama saya?

Entah percakapan melebihi jendela sehingga pesan tertua dibuang, atau instruksinya tertimbun di antara banyak pesan berikutnya. Tulis ulang aturan kunci dan jaga chat tetap pendek.

### Bagaimana cara tahu seberapa banyak jendela yang sudah terpakai?

Sebagian aplikasi dan API menampilkan pemakaiannya. Kalau tidak, perkirakan dengan patokan sekitar empat karakter per token, atau pakai penghitung token milik penyedia.

### Bisakah saya memperbesar jendela konteks?

Tidak sendiri. Ukurannya adalah sifat model dan kadang paket langganan Anda. Yang bisa Anda lakukan adalah memakainya lebih efisien atau memilih model dengan jendela lebih besar.
