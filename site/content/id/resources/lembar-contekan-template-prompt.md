---
id: prompts
title: Templat Prompt dan Bedah Prompt: Dari Prompt Lemah ke Kuat
description: Bedah satu prompt lemah, bangun ulang dengan templat enam baris dan tujuh kebiasaan, lalu pelajari cara mendiagnosis jawaban AI yang lemah dengan tabel gejala dan perbaikan.
date: 2026-11-21
updated: 2026-12-02
verified: 2026-12-02
format: teardown
tags: prompt | templat prompt | prompt engineering | penulisan AI | pemecahan masalah
value: Bedah prompt sebelum dan sesudah yang nyata, menunjukkan perubahan mana yang memperbaiki gejala mana, plus templat enam baris yang bisa dipakai ulang.
image: /img/resources/prompt-template-cheat-sheet.svg
image_alt: Perbandingan berdampingan antara prompt lemah satu baris dan prompt yang diperbaiki, dengan empat perubahan yang paling penting.
---

Kebanyakan jawaban AI yang lemah berasal dari prompt yang tipis, bukan dari model yang lemah. "Write a post about our new app" hanya tujuh kata, dan model harus menebak audiens, panjang, nada, dan fitur-fiturnya. Halaman ini membedah satu prompt itu, membangunnya ulang dalam empat langkah, dan menunjukkan apa yang diperbaiki tiap langkah.

![Prompt satu baris, dibangun ulang dalam empat langkah|Sebelum dan sesudah. Prompt di sisi kanan memberi fakta, audiens, format, dan jalan keluar untuk informasi yang hilang.](/img/resources/prompt-template-cheat-sheet.svg)

## Bedah prompt

### Sebelum

```
Write a post about our new app.
```

Yang harus ditebak model: siapa pembacanya, apa fungsi aplikasinya, berapa panjang postingannya, nada apa yang dipakai, klaim mana yang boleh. Model yang harus menebak sering menghasilkan postingan panjang dan generik dengan fitur yang tidak pernah Anda buat. Itu masalah prompt, dan Anda bisa memperbaikinya tanpa mengganti alat.

### Sesudah

```
Role: You are a social media editor for a small software company.
Goal: Announce version 2 of our invoicing app to existing users.
Context: Our readers own small shops and are not technical.
Facts (use only these):
- New: invoices can be sent by email in one click.
- New: monthly sales report as a PDF.
- Fixed: the app crashed when the tax rate had decimals.
Task: Write one social media post.
Format: Maximum 90 words, three bullet points, friendly tone,
one call to action at the end.
Quality bar: Use only the facts above. If something you need is
missing, write UNKNOWN instead of guessing.
```

Ini contoh buatan kami sendiri, ditulis untuk halaman ini. Prompt tersebut berisi sekitar 100 kata, jadi memakai beberapa ratus token lebih banyak daripada versi satu baris. Lihat [panduan token](@res:tokens) kami untuk cara menghitungnya.

### Apa yang berubah dan mengapa

| Perubahan | Terlihat di | Mengapa membantu |
| --- | --- | --- |
| Fakta disediakan | blok "Facts" | Model tidak mungkin tahu produk Anda. Tanpa fakta, ia mengarang. |
| Audiens disebut | "small shops, not technical" | Pilihan kata, panjang, dan kedalaman mengikuti pembacanya. |
| Format dan batas | "90 words, three bullets" | Anda mendapat sesuatu yang bisa diperiksa dalam hitungan detik. |
| Jalan keluar untuk fakta yang hilang | "write UNKNOWN" | Model punya pilihan aman selain mengarang. |

Baris peran adalah perubahan terkecil dalam daftar ini. Ia membantu nada sedikit. Fakta dan jalan keluar itulah yang bekerja keras.

## Templat, satu baris demi satu baris

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

- **Role.** Apa itu: deskripsi singkat tentang siapa yang harus diperankan model. Mengapa: ia menentukan kosakata dan tingkat bahasa. Cara memverifikasi: baca dua kalimat pertama jawabannya; apakah terdengar seperti orang itu?
- **Goal.** Apa itu: tujuan dari hasilnya. Mengapa: "untuk mengumumkan" dan "untuk membujuk" menghasilkan draf yang berbeda. Cara memverifikasi: bisakah Anda menyebutkan dalam satu kalimat untuk apa keluarannya?
- **Context.** Apa itu: fakta dan materi yang tidak mungkin diketahui model. Mengapa: ia mengganti tebakan dengan data Anda. Cara memverifikasi: tandai setiap klaim dalam jawaban dan temukan di konteks Anda.
- **Task.** Apa itu: satu hal yang harus dikerjakan. Mengapa: tugas campuran memberi hasil campuran. Cara memverifikasi: apakah jawabannya mengerjakan tepat satu pekerjaan?
- **Format.** Apa itu: struktur, panjang, nada. Mengapa: ia membuat keluaran bisa diperiksa dan dipakai ulang. Cara memverifikasi: hitung kata dan poin.
- **Quality bar.** Apa itu: aturan, plus izin untuk berkata "tidak tahu". Mengapa: ia mengurangi fakta karangan. Cara memverifikasi: uji dengan satu fakta yang sengaja dihapus dan periksa bahwa jawabannya berkata UNKNOWN.

## Tujuh kebiasaan

1. **Sebutkan tujuan dan audiens.** Tanpa keduanya, model menulis untuk siapa saja.
2. **Tambahkan konteks yang tidak mungkin diketahui model.** Nama, angka, kebijakan, sumber yang ditempel.
3. **Jelaskan format dan panjang keluaran yang tepat.** "Tabel dengan tiga kolom", "150 kata".
4. **Sertakan satu atau dua contoh saat gaya penting.** Satu kalimat contoh mengajarkan nada lebih cepat daripada kata sifat.
5. **Pecah tugas besar menjadi langkah.** Kerangka dulu, lalu draf, lalu suntingan. Periksa tiap langkah sebelum lanjut.
6. **Tentukan seperti apa hasil yang baik.** Sertakan "katakan jika tidak yakin".
7. **Iterasi dengan umpan balik yang spesifik.** "Perpendek poin kedua dan buang kata 'revolusioner'" lebih baik daripada "coba lagi". [Panduan prompt engineering](@guide:prompt-engineering-guide) kami membahasnya lebih jauh.

## Diagnosis jawaban yang lemah

| Gejala | Perbaikan |
| --- | --- |
| Terlalu generik | Tambahkan audiens dan skenario konkret |
| Format salah | Tentukan struktur dan panjang |
| Terlalu panjang | Tetapkan jumlah kata atau jumlah butir |
| Fakta karangan | Sediakan teks sumber; izinkan "tidak tahu" |
| Mengabaikan aturan | Taruh di akhir, singkat dan eksplisit |
| Tidak konsisten | Tambahkan contoh dan daftar periksa |

## Kesalahan umum

- Menempelkan dokumen panjang lalu menanyakan hal yang kabur tentangnya.
- Memberi lima tujuan dalam satu prompt.
- Mendeskripsikan gaya hanya dengan kata sifat ("profesional tapi seru") tanpa contoh.
- Menanyakan fakta yang tidak mungkin diketahui model, lalu memercayai jawabannya.
- Mengulang prompt yang sama berkali-kali alih-alih mengubahnya.
- Menganggap satu jawaban yang kebetulan bagus sebagai bukti. Jalankan prompt beberapa kali sebelum Anda mengandalkannya.

## Lebih dalam

**Urutan berpengaruh.** Menaruh teks sumber yang panjang lebih dulu dan pertanyaan setelahnya sering bekerja lebih baik daripada sebaliknya. [Tinjauan prompt engineering](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) dari Anthropic adalah rujukan utama untuk pola seperti instruksi yang jelas, contoh, dan tag terstruktur.

**Instruksi yang dipakai berulang sebaiknya masuk ke system prompt.** Jika Anda menempelkan peran dan aturan yang sama setiap kali, pindahkan ke system prompt. Lihat penjelasan tentang system prompt. Teks yang stabil juga bisa di-cache; lihat [prompt caching](@guide:caching).

**Uji prompt seperti kode.** Simpan lima masukan nyata dan keluaran yang Anda harapkan. Jalankan ulang setelah tiap suntingan prompt. Perubahan yang memperbaiki satu kasus bisa merusak kasus lain, dan Anda hanya melihatnya dengan set uji yang tetap.

**Kapan saran ini tidak berlaku:** Pertanyaan faktual singkat tidak butuh templat. Untuk "apa arti error ini?" yang cepat, satu kalimat biasa sudah cukup. Spesifikasi yang berlebihan juga bisa membuat keluaran kaku, jadi buang baris yang tidak membantu.

## Pertanyaan yang sering diajukan

### Apakah saya butuh baris peran setiap kali?

Tidak. Ia sering membantu nada, tetapi fakta, format, dan jalan keluar untuk informasi yang hilang biasanya lebih penting.

### Seberapa panjang sebuah prompt seharusnya?

Cukup panjang untuk memuat fakta dan batasan, dan tidak lebih. Contoh di atas sekitar 100 kata.

### Mengapa model masih menambahkan fakta yang tidak saya berikan?

Secara bawaan, model mengisi celah. Katakan "use only the facts above" dan izinkan UNKNOWN. Lalu verifikasi sendiri klaim yang penting. [Panduan halusinasi](@guide:hallucination) kami menjelaskan mengapa ini terjadi.

### Bisakah saya memakai templat yang sama di alat AI mana pun?

Bisa, karena ini teks biasa. Alat yang berbeda memperlakukan masukan dan instruksi yang panjang sedikit berbeda, jadi uji dengan contoh nyata.

### Amankah menempelkan data perusahaan ke prompt?

Tidak selalu. Periksa bagaimana alat Anda memakai percakapan Anda sebelum menempelkan apa pun yang bersifat pribadi. [Panduan keamanan](@guide:safety) kami membahas dasar-dasarnya.

## Sumber

Terakhir diverifikasi: 2026-12-02.

- [Anthropic: prompt engineering overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Anthropic: be clear and direct](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/be-clear-and-direct)
- [Anthropic: use examples (multishot prompting)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/multishot-prompting)
- [OpenAI: prompt engineering guide](https://platform.openai.com/docs/guides/prompt-engineering)

## Terkait

- [Menulis prompt yang lebih baik](@guide:prompts)
- [Panduan prompt engineering](@guide:prompt-engineering-guide)
- Penjelasan tentang system prompt
- [Mitos dan cara menghitung token](@res:tokens)
- [Halusinasi AI dijelaskan](@guide:hallucination)

## Daftar periksa untuk dicetak {#print}

### Templat isian

```
Role: You are [role] helping [audience].
Goal: [what the result is for].
Context: [facts, pasted material, constraints].
Task: [the specific thing to do].
Format: [structure, length, tone].
Quality bar: [rules to follow; say if unsure].
```

### Tujuh kebiasaan

- [ ] Saya menyebutkan tujuan dan audiens.
- [ ] Saya menambahkan konteks yang tidak mungkin diketahui model.
- [ ] Saya menjelaskan format dan panjang keluaran yang tepat.
- [ ] Saya menyertakan satu atau dua contoh saat gaya penting.
- [ ] Saya memecah tugas besar menjadi langkah.
- [ ] Saya menentukan seperti apa hasil yang baik, termasuk "katakan jika tidak yakin".
- [ ] Saya akan iterasi dengan umpan balik yang spesifik, bukan sekadar "coba lagi".

### Diagnosis jawaban yang lemah

- [ ] Terlalu generik: saya menambahkan audiens dan skenario konkret.
- [ ] Format salah: saya menentukan struktur dan panjang.
- [ ] Terlalu panjang: saya menetapkan jumlah kata atau jumlah butir.
- [ ] Fakta karangan: saya menyediakan teks sumber dan mengizinkan "tidak tahu".
- [ ] Mengabaikan aturan: saya menaruhnya di akhir, singkat dan eksplisit.
- [ ] Tidak konsisten: saya menambahkan contoh dan daftar periksa.

### Sebelum Anda kirim

- [ ] Tanpa kata sandi, data pelanggan yang bersifat pribadi, atau berkas rahasia.
- [ ] Saya tahu bagaimana alat ini memakai percakapan saya.
- [ ] Saya akan memverifikasi sendiri fakta yang penting.
