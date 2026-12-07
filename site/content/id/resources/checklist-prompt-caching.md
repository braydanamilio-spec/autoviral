---
id: caching
title: Eksperimen Prompt Caching: Hitungan Biaya dan Uji yang Bisa Anda Jalankan
description: Apakah prompt caching sepadan? Hitungan biaya untuk prompt 8.000 token: 10 permintaan menghabiskan 19.200 unit, bukan 82.000, tetapi permintaan yang berjarak jauh justru 24% lebih mahal.
date: 2026-11-20
updated: 2026-12-02
verified: 2026-12-02
format: experiment
tags: prompt caching | biaya | eksperimen | titik impas | API LLM | prefiks
value: Perhitungan biaya dengan asumsi yang dinyatakan dan harga simbolis, titik impas, kasus ketika caching merugi, dan uji tiga percobaan untuk memverifikasi cache hit sendiri.
image: /img/resources/prompt-caching-checklist.svg
image_alt: Perbandingan batang biaya relatif untuk 10 permintaan: 82.000 unit tanpa caching, 19.200 dengan caching dalam lima menit, 102.000 ketika permintaan berjarak terlalu jauh.
---

Caching bukan uang gratis. Dengan pengali yang didokumentasikan Anthropic, sepuluh permintaan yang berbagi prefiks 8.000 token menghabiskan sekitar **19.200 unit, bukan 82.000**, jika semuanya tiba dalam masa berlaku cache. Sepuluh permintaan yang sama, dengan jarak lebih dari lima menit, menghabiskan **102.000**, yaitu 24 persen lebih mahal daripada tanpa caching sama sekali. Halaman ini menunjukkan hitungannya, lalu eksperimen tiga percobaan untuk memastikannya pada prompt Anda sendiri.

![Biaya relatif sepuluh permintaan dengan dan tanpa caching|82.000 tanpa caching, 19.200 dengan caching dalam jendela waktu, 102.000 ketika permintaan berjarak terlalu jauh](/img/resources/prompt-caching-checklist.svg)

## Pertanyaan dan hipotesis

**Pertanyaan.** Untuk prompt dengan prefiks stabil yang panjang, pada pola permintaan seperti apa caching menurunkan tagihan, dan kapan menaikkannya?

**Hipotesis.** Caching menang ketika setidaknya dua permintaan memakai ulang prefiks yang sama sebelum cache kedaluwarsa, dan kalah ketika setiap permintaan membayar tambahan biaya tulis dan tidak pernah mendapat hit.

Kami tidak memanggil API untuk menguji ini. Angka di bawah adalah aritmetika dari pengali yang didokumentasikan. Bagian ketiga memberi Anda langkah untuk mengukurnya sendiri.

## Asumsi (semua dinyatakan, semua bisa diubah)

Dari [dokumentasi prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) Anthropic, sebagaimana kami baca pada 2026-12-02:

- Menulis cache default 5 menit berbiaya **1,25 kali** harga input dasar. Opsi 1 jam berbiaya **2 kali**.
- Membaca dari cache berbiaya **0,1 kali** harga input dasar untuk sebagian besar model. Sebagian model mencantumkan pengali baca yang lebih rendah (0,05 atau 0,025), jadi periksa model Anda.
- Masa berlaku default adalah 5 menit, diperbarui tanpa biaya tambahan setiap kali konten yang di-cache dipakai.
- Prompt di bawah panjang minimum tidak di-cache dan tidak ada error yang dikembalikan. Minimumnya bergantung pada model (halaman itu mencantumkan 512, 1.024, 2.048, dan 4.096 token untuk model yang berbeda).

Skenario kami (ilustrasi, bukan tolok ukur):

- Prefiks stabil: T = 8.000 token (instruksi, teks referensi, contoh).
- Bagian baru per permintaan: 200 token (pertanyaan pengguna).
- Token output diabaikan, karena caching tidak mengubahnya.
- Kami mengukur biaya dalam **unit token** pada harga input dasar. Kalikan dengan harga per token Anda untuk mendapat uang. Harga sengaja dibiarkan simbolis: ambil dari halaman harga terkini penyedia Anda.

## Eksperimen 1: tanpa caching vs caching dalam jendela waktu

Sepuluh permintaan, semuanya dalam 5 menit.

| Kasus | Perhitungan | Unit token |
| --- | --- | --- |
| Tanpa caching | 10 x (8.000 + 200) | 82.000 |
| Caching, baca 0,1 | tulis 8.000 x 1,25 + 200, lalu 9 x (8.000 x 0,1 + 200) | 10.200 + 9.000 = 19.200 |
| Caching, baca 0,05 | 10.200 + 9 x (400 + 200) | 15.600 |

Penghematan: 19.200 / 82.000 = 23,4 persen dari biaya awal, jadi **76,6 persen lebih murah**. Dengan tarif baca 0,05, 81 persen lebih murah.

**Titik impas.** Biaya prefiks dengan caching setelah N permintaan adalah `T x (1.25 + 0.1 x (N - 1))`; tanpa caching, `T x N`. Selesaikan `1.25 + 0.1 (N - 1) < N`: N > 1,22. Jadi **permintaan kedua sudah balik modal**, jika terjadi hit.

## Eksperimen 2: ketika caching kalah

Jika permintaan tiba dengan jarak lebih dari 5 menit, setiap permintaan menemukan cache yang sudah kedaluwarsa dan membayar biaya tulis lagi.

| Kasus | Perhitungan | Unit token |
| --- | --- | --- |
| Tanpa caching | 10 x 8.200 | 82.000 |
| Caching, setiap permintaan meleset | 10 x (8.000 x 1,25 + 200) | 102.000 |
| Cache 1 jam, jeda di bawah 1 jam | 8.000 x 2 + 200, lalu 9 x (800 + 200) | 16.200 + 9.000 = 25.200 |

Lalu lintas yang berjarak dengan cache default: **24,4 persen lebih mahal** daripada tanpa caching. Opsi 1 jam berbiaya tulis lebih besar tetapi menang jika jeda berada antara 5 dan 60 menit. Hitung jeda sebenarnya dari log sebelum memilih.

**Total sehari.** Lima gelombang berisi sepuluh permintaan per hari: tanpa caching 5 x 82.000 = 410.000 unit; dengan caching 5 x 19.200 = 96.000 unit. Itu persentase 76,6 yang sama, diskalakan dengan harga Anda.

## Eksperimen 3: jalankan sendiri dalam tiga panggilan

Sketsa ini memakai Messages API Anthropic. Kami belum menjalankan kode persis ini di sini; periksa nama field terhadap dokumentasi. Pakai prefiks yang lebih panjang daripada minimum model Anda.

```python
import anthropic
client = anthropic.Anthropic()
LONG_TEXT = open("reference.txt").read()   # your stable prefix

def ask(question, prefix=LONG_TEXT):
    r = client.messages.create(
        model="YOUR-MODEL", max_tokens=100,
        system=[{"type": "text", "text": prefix,
                 "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": question}],
    )
    u = r.usage
    print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)

ask("Question one?")   # expect: write > 0, read = 0
ask("Question two?")   # expect: write = 0, read > 0
```

Tiga angka itu adalah tulis cache, baca cache, dan token input normal. Menurut dokumentasi, total input adalah jumlah ketiganya. Jika tulis dan baca sama-sama 0, prompt tidak di-cache.

Bentuk tabel hasil yang diharapkan (isi dengan angka Anda sendiri):

| Percobaan | Tulis | Baca | Input normal |
| --- | --- | --- | --- |
| 1: panggilan pertama | sekitar T | 0 | sekitar 200 |
| 2: panggilan kedua, prefiks sama | 0 | sekitar T | sekitar 200 |
| 3: panggilan kedua, satu stempel waktu ditambahkan di atas | sekitar T | 0 | sekitar 200 |

Percobaan 3 menunjukkan bug klasik: perubahan apa pun pada prefiks membuat semua yang ada setelah perbedaan pertama dihitung ulang.

## Aturan struktur dan alasan masing-masing

Caching memakai ulang **prefiks** sebuah prompt, jadi urutan penting.

```text
[ stable ]   system instructions
[ stable ]   reference documents
[ stable ]   examples
[ changing ] current question   <- only this part is new
```

- **Konten stabil di depan.** Alasan: cache mencocokkan dari awal. Cara memastikan: jumlah baca Anda sama dengan ukuran bagian stabil.
- **Konten yang berubah di belakang.** Alasan: pertanyaan pengguna berbeda setiap kali, jadi harus berada setelah bagian yang di-cache.
- **Tanpa stempel waktu, nama pengguna, atau ID acak di dekat bagian atas.** Alasan: satu karakter yang berubah di awal merusak kecocokan. Cara memastikan: bandingkan 500 karakter pertama dari dua permintaan dengan diff.
- **Alat, contoh, dan dokumen selalu dalam urutan yang sama.** Alasan: mengubah urutan adalah perubahan.
- **Hindari suntingan kecil pada kata-kata di bagian stabil.** Alasan: setiap suntingan memaksa penulisan baru dengan harga premium.

## Kesalahan umum

- Mengaktifkan caching untuk prompt yang hanya dipakai sekali.
- Hanya membaca total jumlah input, bukan tulis dan baca secara terpisah.
- Mengira terjadi hit padahal prompt di bawah panjang minimum.
- Menaruh tanggal hari ini di system prompt.
- Membandingkan penyedia dari diskon utamanya tanpa memeriksa biaya tulis dan masa berlaku.

## Lebih dalam

**Penyedia lain.** [Panduan prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) OpenAI menggambarkan caching sebagai aktif secara default untuk model yang didukung, dengan input yang di-cache didiskon sebesar angka yang bergantung pada model. [Dokumentasi caching Gemini](https://aistudio.google.com/docs/caching) Google menggambarkan caching implisit dan caching eksplisit yang Anda kelola sendiri. Logika titik impasnya sama; angkanya berbeda.

**Latensi.** Caching juga bisa mengurangi waktu hingga token pertama untuk prefiks yang panjang. Ukur, jangan berasumsi.

**Gelombang paralel.** Jika Anda mengirim banyak permintaan identik pada saat yang sama, permintaan pertama mungkin masih menulis cache ketika yang lain mulai. Kami belum mengujinya; ukur dengan uji tiga panggilan sebelum mengandalkannya.

**Kapan saran kami tidak berlaku:** Prompt pendek, tugas sekali pakai, dan prompt yang berubah di bagian atas tidak mendapat apa-apa. Dan caching mengubah penagihan dan kecepatan, bukan jawabannya.

## Pertanyaan yang sering diajukan

### Apakah caching mengubah jawaban model?

Tidak. Caching mengubah cara input berulang diproses dan ditagih.

### Bagaimana saya tahu caching berhasil?

Baca field usage: baca cache di atas nol pada permintaan kedua dan seterusnya. Jika baca tetap nol, bandingkan dua prompt berurutan dengan diff dan lihat perbedaan pertamanya.

### Bagaimana jika permintaan saya berjarak beberapa menit?

Bandingkan cache default 5 menit dengan opsi 1 jam memakai jeda sebenarnya, seperti di Eksperimen 2.

### Apakah prefiks saya terlalu pendek?

Model punya panjang minimum yang bisa di-cache. Di bawahnya, tidak ada yang di-cache dan tidak ada error yang muncul.

### Bisakah saya memakai angka yang sama untuk penyedia lain?

Tidak. Pengali, minimum, dan masa berlaku berbeda. Buat ulang tabelnya dengan daftar harga terkini mereka.

## Sumber

Terakhir diverifikasi: 2026-12-02.

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

Harga, panjang minimum, dan masa berlaku berubah, jadi periksa ulang sebelum Anda mengandalkan angka apa pun di sini.

## Terkait

- [Prompt caching dijelaskan](@guide:caching)
- [Apa itu token](@guide:tokens)
- [Jendela konteks dijelaskan](@guide:context)
- [System prompt dijelaskan](@guide:system-prompts)
- [Mengapa AI lupa: pemecahan masalah konteks](@res:context)

## Checklist siap cetak {#print}

### Apakah caching cocok untuk prompt ini?

- [ ] Teks panjang yang sama (instruksi, dokumen, contoh) dikirim berkali-kali.
- [ ] Permintaan datang cukup sering untuk memakai ulang cache sebelum kedaluwarsa.
- [ ] Prompt lebih panjang daripada panjang minimum yang bisa di-cache menurut penyedia.

Jika ketiganya benar, caching kemungkinan besar membantu.

### Struktur

- [ ] Konten stabil di depan: instruksi, bahan referensi, contoh.
- [ ] Konten yang berubah di belakang: pertanyaan pengguna saat ini.
- [ ] Tidak ada stempel waktu, nama pengguna, atau ID acak di dekat bagian atas.
- [ ] Alat, contoh, dan dokumen selalu dalam urutan yang sama.
- [ ] Saya menghindari suntingan kecil pada kata-kata di bagian stabil.

### Verifikasi

- [ ] Saya membaca laporan usage: tulis cache, baca cache, dan token input normal.
- [ ] Baca cache di atas nol pada permintaan kedua dan seterusnya.
- [ ] Jika baca nol, saya membandingkan dua prompt berurutan dengan diff untuk menemukan perbedaan pertama.

### Pengingat

- [ ] Saya memeriksa dokumentasi terkini penyedia saya untuk harga, panjang minimum, dan masa berlaku.
- [ ] Saya ingat bahwa caching tidak mengubah jawaban, hanya cara input berulang diproses dan ditagih.
