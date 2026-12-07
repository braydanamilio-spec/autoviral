---
id: prompts
title: Bedah Prompt: Memperbaiki Satu Prompt Lemah per Baris
description: Bedah satu prompt AI yang lemah baris demi baris, lihat apa yang hilang di tiap baris dan versi tulis ulangnya, plus templat dan rutinitas uji.
date: 2026-11-21
order: 4
resource: prompts
related: tokens, agents, free-workflow
value: Menambahkan kerangka keputusan singkat untuk memilih kebiasaan yang diterapkan, templat berpembatas untuk teks tempelan, rutinitas uji lima kasus, dan daftar mode kegagalan dengan tautan ke panduan vendor.
verified: 2026-12-02
sources: Anthropic, Prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI, Prompt engineering guide|https://developers.openai.com/api/docs/guides/prompt-engineering;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;OpenAI Help, What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
format: teardown
opening: question
---

Kenapa AI yang sama memberi satu orang jawaban tajam dan siap pakai, sementara orang lain hanya mendapat jawaban hambar? Biasanya modelnya sama, yang berbeda adalah prompt-nya. Prompt adalah teks yang Anda berikan ke model AI untuk menyampaikan apa yang Anda mau. Prompt yang bagus bukan mantra. Ia adalah **instruksi yang jelas dengan konteks yang cukup**, seperti yang akan Anda berikan kepada rekan kerja baru yang cakap tetapi belum tahu apa-apa soal situasi Anda.

Alih-alih mendaftar aturan, panduan ini mengambil **satu prompt lemah yang realistis**, membedahnya baris demi baris, lalu membangunnya ulang. Setiap perbaikan terhubung ke kebiasaan yang bisa Anda pakai lagi. Panduan ini untuk pengguna sehari-hari. Kalau Anda membangun produk atau butuh katalog teknik lanjutan (chain of thought, evaluasi, keluaran terstruktur), baca [panduan prompt engineering](@guide:prompt-engineering-guide) setelah ini.

## Pasiennya: satu prompt lemah (contoh)

Prompt di bawah adalah **contoh yang kami tulis untuk bedah ini**. Ia mewakili apa yang sering dikirim orang, bukan kutipan dari orang sungguhan atau hasil tolok ukur.

```
1  Anda adalah ahli pemasaran terbaik di dunia. Tarik napas dalam-dalam.
2  Tulis sesuatu tentang langganan kopi baru kami untuk newsletter.
3  Buat bagus, jangan terlalu panjang, kreatif tapi profesional.
4  Ini catatanku: [tiga halaman catatan yang ditempel]
5  Jangan sampai ada kesalahan.
```

Biasanya hasilnya paragraf generik yang ceria dengan detail karangan, panjang yang meleset, dan nada yang cocok untuk produk apa pun. Sekarang kita lihat sebabnya, baris demi baris.

## Bedah: apa yang dilakukan tiap baris

Nomor kebiasaan di bawah: 1 tujuan dan audiens, 2 konteks yang hilang, 3 format keluaran, 4 contoh, 5 langkah yang lebih kecil, 6 definisi "bagus", 7 iterasi seperti editor.

**Baris 1: "ahli pemasaran terbaik di dunia... tarik napas."** Kebanyakan folklor. Peran memang bisa membantu model memilih kosakata dan tingkat bahasa, tetapi pujian dan frasa ritual tidak menambah informasi. Uji perubahan pada tugas Anda sendiri, jangan percaya tips viral. Baris ini juga tidak pernah menyebut siapa pembacanya. **Perbaikan:** ganti dengan tujuan dan audiens (kebiasaan 1). Menyebut pembaca memberi tahu model apa yang dimasukkan, apa yang dilewati, dan nada apa yang dipakai.

> Lemah: "Jelaskan token."
> Lebih baik: "Jelaskan apa itu token kepada pemilik toko online yang belum pernah memakai API AI. Mereka ingin paham mengapa tagihannya naik."

**Baris 2: "Tulis sesuatu tentang langganan kopi baru kami."** "Sesuatu" menyerahkan jenis tulisan, tujuan, dan ajakan bertindak pada tebakan. Tebakan model sering berbeda dari yang Anda bayangkan. **Perbaikan:** sebut untuk apa hasilnya dan satu tugas yang diminta (kebiasaan 1 dan 3).

**Baris 3: "Buat bagus, jangan terlalu panjang, kreatif tapi profesional."** Semua kata sifat itu tidak terukur. "Tidak terlalu panjang" tanpa angka, "bagus" tanpa uji, dan "kreatif tapi profesional" menarik ke dua arah. **Perbaikan:** jelaskan format dan beri batas yang bisa diperiksa: tabel, lima poin, email 150 kata, kolom bernama (kebiasaan 3). Lebih baik lagi, tunjukkan contoh (kebiasaan 4). [Panduan prompting Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) menyebut contoh sebagai salah satu cara paling andal mengarahkan format, nada, dan struktur, dan menyarankan 3 sampai 5 contoh. [Panduan prompt engineering OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) merekomendasikan beberapa pasangan input dan output yang beragam.

```
Tulis ulang nama produk dengan gaya ini:
Input: "Kopi Super Mega Nikmat 3000"
Output: "Kopi Gayo 3000 - seduhan lembut, 200 g"
Input: "Kopi Ultra Segar X"
Output:
```

Pastikan contoh Anda cocok dengan yang Anda inginkan, karena model meniru pola contoh, termasuk pola yang tidak disengaja.

**Baris 4: catatan yang ditempel.** Naluri ini benar (kebiasaan 2: beri konteks yang tidak mungkin diketahui model), tetapi punya dua kekurangan. Tiga halaman memakan [token](@guide:tokens) (artikel bantuan OpenAI tentang [cara menghitung token](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) menjelaskannya) dan bisa mengubur instruksi, dan tidak ada yang memisahkan data dari instruksi. **Perbaikan:** masukkan hanya yang dibutuhkan orang luar yang cerdas, dan pagari teks tempelan dengan tag. Putuskan juga apakah tugasnya satu langkah atau beberapa (kebiasaan 5): untuk pekerjaan besar, minta kerangka dulu, tinjau, lalu minta tiap bagian.

**Baris 5: "Jangan sampai ada kesalahan."** Tidak bisa diperiksa, jadi tidak mengubah apa pun. Yang membantu adalah aturan yang bisa diikuti model: "Gunakan hanya fakta di catatan", "Kalau ada yang kurang, katakan, jangan menebak" (kebiasaan 6). Model bahasa bisa menghasilkan teks yang meyakinkan tetapi salah, jadi meminta model memisahkan fakta dari asumsi, lalu memeriksa sendiri klaim penting, adalah bagian dari pemakaian yang bertanggung jawab. [Panduan halusinasi](@guide:hallucination) membahasnya lebih jauh.

## Rakit ulang: sebelum dan sesudah

```diff
- Anda adalah ahli pemasaran terbaik di dunia. Tarik napas dalam-dalam.
- Tulis sesuatu tentang langganan kopi baru kami untuk newsletter.
- Buat bagus, jangan terlalu panjang, kreatif tapi profesional.
- Ini catatanku: [tiga halaman catatan yang ditempel]
- Jangan sampai ada kesalahan.
+ Peran: Anda penulis naskah iklan yang membantu sebuah roastery kopi kecil.
+ Tujuan: Umumkan layanan langganan baru ke pelanggan lama agar mereka mencoba.
+ Audiens: penyeduh rumahan yang sudah membeli biji kami; nada ramah, tanpa jargon.
+ Tugas: Tulis blurb newsletter.
+ Format: satu baris subjek, lalu 90 sampai 110 kata, ditutup satu kalimat ajakan bertindak.
+ Standar mutu: Gunakan hanya fakta di <catatan>. Kalau harga atau tanggal kirim tidak ada, tulis "tidak disebutkan".
+ <catatan>
+ [hanya paragraf yang relevan, bukan tiga halaman]
+ </catatan>
```

Hitung apa yang berubah: lima baris samar menjadi enam baris berlabel plus satu blok berpagar. Setiap label menjawab satu pertanyaan yang kalau tidak akan ditebak model. Prompt jadi sedikit lebih panjang dan memakai beberapa token lebih banyak, tetapi tebakan yang memicu revisi kedua dan ketiga hilang.

## Setelah jawaban pertama: menyunting seperti editor (kebiasaan 7)

Prompt pertama Anda adalah draf. Baca jawabannya, temukan celahnya, lalu balas dengan perbaikan yang tepat: "Lebih pendek, dan buang jargon." "Pertahankan subjeknya, tulis ulang isi untuk pemula." "Anda mengira pembacanya di Amerika. Pembacanya di Indonesia." Masukan spesifik mengalahkan "coba lagi". Kalau percakapan makin panjang dan berantakan, buka chat baru dengan ringkasan singkat dari yang sudah Anda pelajari, seperti dijelaskan di [panduan jendela konteks](@guide:context).

Kalau jawabannya masih lemah, pakai tabel ini untuk menemukan penyebabnya:

| Gejala | Penyebab mungkin | Perbaikan |
| --- | --- | --- |
| Terlalu generik | Audiens atau konteks hilang | Tambahkan untuk siapa dan skenario konkret |
| Format salah | Format tidak disebut | Tentukan struktur dan panjang |
| Terlalu panjang | Tidak ada batas panjang | Tetapkan jumlah kata atau butir |
| Fakta karangan | Model menebak | Beri teks sumber, izinkan jawaban "tidak tahu" |
| Aturan diabaikan | Aturan terkubur di prompt panjang | Pindahkan ke akhir, buat pendek dan eksplisit |
| Hasil tidak konsisten | Instruksi samar | Tambahkan contoh dan daftar periksa |

## Templat yang bisa dipakai ulang

Salin ini dan isi bagian dalam kurung. Anda tidak perlu semua baris setiap kali. Permintaan singkat dengan tujuan dan format yang jelas sudah mengalahkan kebanyakan prompt satu baris.

```
Peran: Anda [peran] yang membantu [audiens].
Tujuan: [hasil ini untuk apa].
Konteks: [fakta, materi tempelan, batasan].
Tugas: [hal spesifik yang dikerjakan].
Format: [struktur, panjang, nada].
Standar mutu: [aturan yang diikuti; katakan jika ragu].
```

Aturan tetap yang berlaku di setiap chat sebaiknya ditaruh di [system prompt](@guide:system-prompts), yang ikut dihitung dalam jendela konteks seperti pesan Anda sendiri.

## Lebih dalam: kerangka keputusan, pagar teks, dan uji lima kasus

**Kerangka keputusan: perbaikan mana dulu?**

| Masalah Anda | Coba dulu | Konsekuensi |
| --- | --- | --- |
| Keluaran generik | Audiens dan konteks (kebiasaan 1 dan 2) | Prompt lebih panjang, token lebih banyak |
| Format terus melenceng | Format, lalu contoh (kebiasaan 3 dan 4) | Model bisa menyalin detail kebetulan dari contoh Anda |
| Penalaran atau tugas bertahap salah | Langkah (kebiasaan 5) | Lebih banyak giliran, lebih mahal |
| Fakta salah | Tempel teks sumber, izinkan "tidak tahu" | Anda harus menyediakan dan memeriksa sumbernya |
| Butuh hasil sama tiap hari | Simpan templat dan uji | Perlu perawatan saat model berganti |

**Templat untuk materi tempelan.** Pagari teks yang tidak tepercaya agar model bisa membedakan data dari instruksi. Panduan OpenAI dan Anthropic sama-sama menyarankan pembatas atau tag ala XML untuk ini:

```
<instruksi>
Ringkas teks di <sumber> menjadi 5 poin untuk [audiens].
Gunakan hanya fakta di <sumber>. Kalau ada yang kurang, tulis "tidak disebutkan".
</instruksi>
<sumber>
[tempel teks di sini]
</sumber>
```

Ini membantu, tetapi tidak membuat Anda aman sepenuhnya. Kalau teks tempelan berasal dari halaman web atau email, ia bisa memuat instruksinya sendiri. Baca entri [prompt injection dari OWASP](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) sebelum memberi model alat apa pun, dan lihat [panduan agen](@guide:agents) untuk apa yang berubah ketika alat dilibatkan.

**Rutinitas uji lima kasus (15 menit).** Sebelum mengandalkan sebuah prompt, jalankan pada lima input nyata: dua yang umum, satu yang sangat pendek, satu yang berantakan, dan satu yang seharusnya ditolak atau dijawab "tidak tahu". Tulis dulu hasil yang Anda harapkan, baru bandingkan. Panduan OpenAI juga menyarankan mengunci versi model dan membuat evaluasi untuk prompt produksi.

**Mode kegagalan:**

- Bertentangan dengan diri sendiri ("singkat" sekaligus "bahas semuanya").
- Menempel aturan yang sama tiga kali dengan kata-kata berbeda.
- Contoh yang semuanya mirip, sehingga model terlalu menirunya.
- Memercayai prompt yang berhasil sekali. Variasikan inputnya.

**Privasi.** Jangan menempel kata sandi, data pelanggan pribadi, atau dokumen rahasia ke alat apa pun kecuali Anda paham dan menerima kebijakan datanya, dan periksa apakah percakapan boleh dipakai untuk melatih model. Daftar periksa keamanan lengkap ada di [panduan keamanan](@guide:safety).

**Kapan ini tidak berlaku:** Untuk pertanyaan santai sekali pakai, satu kalimat biasa sudah cukup. Untuk jalur otomatis, tambahkan keluaran terstruktur dan evaluasi. Model penalaran mungkin butuh lebih sedikit arahan langkah demi langkah, jadi cek panduan terbaru vendor. Kami tidak menguji kebiasaan ini dengan tolok ukur sendiri. Kebiasaan ini berasal dari panduan vendor dan praktik, dan contoh prompt di atas bersifat ilustrasi.

## Poin penting

- Spesifik mengalahkan pintar: tujuan, audiens, konteks, format, dan standar mutu.
- Ganti kata sifat dengan batas yang bisa diperiksa.
- Contoh mengajarkan gaya lebih cepat daripada deskripsi.
- Pecah pekerjaan besar menjadi langkah dan perbaiki lewat masukan yang tepat.
- Minta model menandai ketidakpastian, dan periksa sendiri fakta penting.
- Simpan prompt yang berhasil sebagai templat.

Unduh [templat prompt dan lembar contekan diagnosis](@res:prompts) gratis di bawah supaya kebiasaan ini selalu dekat.

## Sumber

**Terakhir diverifikasi: 2026-12-06.**

- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [OpenAI: Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [OWASP GenAI: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Pertanyaan yang sering diajukan

### Seberapa panjang sebuah prompt seharusnya?

Sepanjang yang dibutuhkan untuk memuat tujuan, konteks penting, dan format, dan tidak lebih. Prompt singkat yang presisi mengalahkan prompt panjang yang samar.

### Apakah saya perlu sopan kepada AI?

Kesopanan tidak wajib demi hasil. Instruksi yang jelas lebih penting. Pakai nada yang membuat Anda dan tim Anda konsisten dan nyaman.

### Apakah prompt bekerja sama di semua model?

Kebiasaannya berpindah dengan baik, tetapi model berbeda gaya dan kekuatan. Kalau prompt kurang memuaskan, uji perubahan kecil pada model yang Anda pakai.

### Apa beda system prompt dan user prompt?

System prompt menetapkan aturan tetap dan peran untuk seluruh percakapan, sering dipasang oleh aplikasi atau developer. User prompt adalah permintaan Anda saat itu. Keduanya dihitung dalam jendela konteks.

### Bisakah AI menulis prompt saya?

Bisa. Anda dapat meminta model mengubah gagasan kasar menjadi prompt terstruktur, atau bertanya dulu soal hal yang belum jelas. Tinjau dan uji hasilnya sebelum mengandalkannya.
