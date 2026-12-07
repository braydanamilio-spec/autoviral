---
id: choosing-an-ai-model
title: Model AI Mana yang Dipakai? Pohon Keputusan per Tugas
description: Bingung model AI mana yang dipakai? Jawab beberapa pertanyaan ya/tidak soal tugas dan batasan Anda untuk menemukan tier yang tepat.
date: 2027-01-22
publish_at: 2027-01-22T03:00
order: 129
category: basics
tags: model|perbandingan|panduan keputusan
tagkeys: models|comparison|decision-guide
flow: Definisikan tugas>Tetapkan batasan>Pilih tier>Uji pada data Anda>Tinjau bulanan
glance: Metode=Tugas dulu, model belakangan|Tier=Cepat, seimbang, paling mampu|Uji kunci=Jalankan contoh Anda sendiri
anchors: model AI mana yang dipakai|cara memilih model AI|model AI terbaik|memilih model AI
sources: Anthropic Docs: Models overview|https://platform.claude.com/docs/en/models/overview;;OpenAI Docs: Models|https://developers.openai.com/api/docs/models;;Google AI for Developers: Gemini models|https://aistudio.google.com/docs/models;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: compare, tokens, caching, context
level: Pemula
verified: 2026-12-02
value: Perhitungan biaya per bulan dengan harga placeholder yang dinyatakan jelas, lembar penilaian siap salin, dan aturan biaya kesalahan yang diharapkan untuk memutuskan kapan membayar model lebih besar.
format: decision-tree
opening: definition-contrast
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Memilih model bukan memilih merek. Merek adalah logo dan langganan. Model adalah kombinasi spesifik antara kualitas, kecepatan, harga, seberapa banyak teks yang bisa dipertimbangkan, alat apa yang bisa dipakai, dan kebijakan data mana yang berlaku, dan semua itu berbeda antartier bahkan dalam satu perusahaan. Bertanya "model mana yang terbaik?" mencampur keduanya, dan tidak ada papan peringkat yang bisa menjawabnya untuk tugas hari Selasa Anda.

Karena itu panduan ini berangkat dari situasi Anda. Jawab pertanyaan di bawah secara berurutan, ikuti cabangnya, dan Anda berakhir pada sebuah tier dan uji kecil, bukan nama produk. Nama berubah tiap beberapa minggu, jadi untuk jajaran terkini buka halaman vendor sendiri: [ikhtisar model Anthropic](https://platform.claude.com/docs/en/models/overview), [halaman model OpenAI](https://developers.openai.com/api/docs/models), dan [halaman model Gemini Google](https://aistudio.google.com/docs/models). Benchmark publik berguna untuk menyusun daftar pendek, tetapi menguji hal tertentu dalam kondisi tertentu dan jarang mencerminkan dokumen, nada, atau toleransi risiko Anda.

## Pohonnya

Baca dari atas ke bawah. Berhenti di cabang pertama yang terpenuhi.

```
Q1  Apakah masukan berisi data pribadi atau rahasia?
 |- YA    -> Cek DULU jenis akun dan ketentuan data. Tidak bisa diterima? Berhenti,
 |           atau buang datanya. Bisa diterima? Lanjut ke Q2 hanya dengan alat yang disetujui.
 '- TIDAK -> Q2

Q2  Apakah jawaban salah merugikan Anda lebih dari sekitar satu jam pembenahan?
 |- YA    -> Daun C (paling mampu) + verifikasi independen
 '- TIDAK -> Q3

Q3  Apakah masukannya panjang (laporan penuh, kontrak, atau banyak halaman)?
 |- YA    -> Pilih model dengan konteks cukup; Daun B atau C. Verifikasi ke sumber.
 '- TIDAK -> Q4

Q4  Apakah dijalankan ratusan atau ribuan kali (klasifikasi, tag, ekstraksi)?
 |- YA    -> Daun A (cepat, murah) + daftar label jelas + uji pada sampel
 '- TIDAK -> Q5

Q5  Apakah Anda butuh pencarian web, file, gambar, spreadsheet, atau eksekusi kode?
 |- YA    -> Pilih aplikasi/paket yang menyediakan alat itu, lalu tier seimbangnya (Daun B)
 '- TIDAK -> Daun B (seimbang), turun ke A jika lebih dari yang Anda butuhkan
```

## Membaca setiap cabang

### Q1: Sensitivitas lebih dulu

Menguji kualitas percuma jika jenis akun atau ketentuan data sudah menggugurkan alatnya, jadi tuntaskan ini sebelum yang lain. [Daftar periksa privasi](@guide:ai-privacy-checklist) dan [panduan keamanan](@guide:safety) kami membahas apa yang perlu dilihat. Jika ketentuannya tidak bisa Anda pastikan, buang detail sensitif atau pakai alat lain yang disetujui.

### Q2: Biaya kesalahan yang diharapkan

Aturan sederhana: jika jawaban salah memakan satu jam pembenahan bahkan hanya pada beberapa persen kasus, tier yang lebih mampu bisa menutup biayanya sendiri. Untuk keputusan bertaruhan tinggi, pakai opsi paling mampu yang Anda punya, lalu verifikasi secara independen dan libatkan orang yang kompeten. [Panduan halusinasi](@guide:hallucination) kami menunjukkan cara mengecek keluaran.

### Q3: Panjang

Berapa banyak teks yang harus dipegang model sekaligus? Baca tentang [jendela konteks](@guide:context) dan [token](@guide:tokens), karena masukan panjang lebih mahal dan bisa membebani model. Untuk laporan panjang, berikan teks lengkap dan verifikasi poin kunci ke dokumen asli.

### Q4: Volume

Satu pertanyaan per hari atau sepuluh ribu permintaan per bulan? Pada volume tinggi, biaya dan caching yang dominan; lihat [penjelasan prompt caching](@guide:caching).

### Q5: Alat dan sisanya

Tidak semua model atau aplikasi menyediakan semua alat. Kecepatan dan anggaran (gratis, langganan, atau bayar sesuai pemakaian, jadi cek halaman harga terbaru) menjadi penentu bila pilihannya seimbang. Sebagian aplikasi memilih model untuk Anda secara otomatis; dalam hal itu label tier di bawah tetap menggambarkan polanya.

## Daunnya: apa yang Anda pilih dan apa konsekuensinya

Sebagian besar penyedia menawarkan kira-kira tiga tier. Labelnya beda, tetapi pertukarannya stabil.

| Daun | Tier | Cocok untuk | Konsekuensi |
| --- | --- | --- | --- |
| A | Cepat dan kecil | Menulis ulang, memberi tag, ringkasan pendek, draf yang akan Anda sunting | Bisa mengecewakan pada penalaran halus atau dokumen panjang |
| B | Seimbang | Menulis harian, analisis, bantuan koding | Default yang masuk akal, bukan yang termurah atau terkuat |
| C | Paling mampu (sering dengan penalaran diperpanjang) | Masalah sulit, dokumen panjang, kesalahan mahal | Lebih lambat dan lebih mahal |

Aturan praktisnya: **mulai di tengah, turun jika lebih dari yang Anda butuhkan, dan naik hanya jika hasilnya kurang pada uji Anda.** Naik tier harus merupakan respons terhadap bukti, bukan terhadap hype.

Tugas umum biasanya jatuh begini: menulis ulang paragraf dengan nada lebih ramah itu A atau B. Meringkas laporan panjang itu B atau C dengan verifikasi. Men-debug skrip itu B atau C, idealnya dengan eksekusi kode atau integrasi editor (untuk perbandingan koding, lihat [ChatGPT vs Claude untuk koding](@guide:chatgpt-vs-claude-coding)). Pertanyaan sehari-hari dan belajar cukup dengan asisten gratis, dan [panduan Gemini untuk pemula](@guide:gemini-beginner-guide) kami menunjukkan satu cara menjelajahi akun gratis. Mengklasifikasikan ratusan pesan dukungan itu A dengan daftar label jelas. Untuk perbandingan berdampingan asisten besar, baca [perbandingan ChatGPT vs Claude vs Gemini](@guide:compare), dan untuk kotak alat yang lebih luas lihat alat AI gratis terbaik.

## Uji sebelum berkomitmen

Pohon memberi Anda kandidat. Uji sepuluh menit mengonfirmasinya.

1. Kumpulkan **tiga sampai lima contoh nyata** tugas Anda, dengan detail sensitif dibuang.
2. Tulis **satu prompt yang jelas**, dengan kata-kata identik untuk setiap model. Lihat [prompt engineering untuk pemula](@guide:prompt-engineering-guide).
3. Jalankan setiap contoh pada dua atau tiga model atau tier kandidat.
4. **Nilai hasilnya** dari akurasi, kegunaan, nada, dan usaha untuk memperbaiki.
5. Catat **kecepatan dan biaya** di samping kualitas.
6. **Pilih opsi termurah yang memenuhi standar Anda,** dan tulis alasannya.

Nilai hasilnya sendiri, atau setidaknya cek sampel, alih-alih membiarkan model menilai jawabannya sendiri. Lalu beri keputusan itu masa berlaku: tinjau bulanan atau saat harga, kebijakan, tier, atau tugas berubah, dan abaikan pengumuman rilis di antaranya. Gonta-ganti terus membuat Anda kehilangan kebiasaan prompt dan instruksi tersimpan.

## Lebih dalam: beri angka pada keputusan

### Perkirakan biaya dengan asumsi yang dinyatakan

Untuk API atau paket bayar sesuai pemakaian, biaya bulanan kira-kira jumlah permintaan x (token masukan x harga masukan + token keluaran x harga keluaran). Harga di bawah adalah **placeholder hipotetis**, bukan harga asli vendor mana pun. Ganti dengan angka di halaman harga terbaru.

| | Tier A (placeholder) | Tier B (placeholder) |
| --- | --- | --- |
| Harga masukan per juta token | 1 | 5 |
| Harga keluaran per juta token | 4 | 20 |
| Beban kerja: 10.000 permintaan, masing-masing 2.000 token masukan dan 500 token keluaran (20M masuk, 5M keluar) | 20 + 20 = 40 per bulan | 100 + 100 = 200 per bulan |

Selisihnya 160 per bulan. Naik hanya jika hasil yang lebih baik bernilai lebih dari itu. Jika instruksi panjang yang sama berulang di setiap permintaan, [prompt caching](@guide:caching) bisa mengubah hitungan ini.

### Lembar penilaian yang bisa disalin

```
tugas: [SATU KALIMAT]      aturan wajib lolos: [mis. tidak ada angka karangan]
contoh | model/tier | benar? (0-2) | nada ok? (0-2) | menit perbaikan | detik sampai jawab
1      | [A]        |              |                |                 |
1      | [B]        |              |                |                 |
```

Pakai prompt yang sama untuk setiap baris. Satu kegagalan pada aturan wajib lolos menggugurkan model, berapa pun skor lainnya.

### Jebakan dari praktik

- **Menilai dari satu contoh:** pakai setidaknya tiga sampai lima.
- **Prompt disetel untuk satu model:** satu jam menyetel prompt A, lalu perbandingan tidak adil dengan prompt B yang tidak disetel.
- **Mengabaikan pensiun model:** vendor memensiunkan versi lama sesuai jadwal yang dipublikasikan (lihat [halaman deprecation Anthropic](https://platform.claude.com/docs/en/about-claude/model-deprecations)), jadi kunci versi di otomasi dan jadwalkan pengecekan di kalender.
- **Kebijakan data paling akhir:** itu sebabnya Q1 ada di puncak pohon.

### Kapan ini tidak berlaku

Jika aplikasi asisten memilihkan model, atau perusahaan Anda mewajibkan satu model, Anda tidak bisa memilih tier, dan bagian yang berguna adalah ujinya: pelajari apa kelemahannya dan kompensasikan lewat prompt. Harga dalam artikel ini sengaja bukan angka asli, jadi selalu cek halaman vendor.

## Ambil lembar perbandingan

Mau struktur untuk uji Anda sendiri? Pakai [sumber daya perbandingan](@res:free-workflow) gratis untuk mencatat tugas, batasan, skor, dan pilihan akhir di satu tempat.

## Poin penting

- Mulai dari tugas dan batasan, bukan dari papan peringkat atau merek.
- Tuntaskan sensitivitas data dulu, lalu biaya kesalahan, panjang, volume, dan alat.
- Berpikirlah dalam tier (cepat, seimbang, paling mampu) dan naik hanya saat uji Anda menuntutnya.
- Uji dua atau tiga opsi pada tiga sampai lima contoh nyata sebelum memutuskan.
- Tetapkan tanggal tinjauan, dan abaikan hype rilis di antaranya.

## Pertanyaan yang sering diajukan

### Model AI mana yang terbaik secara keseluruhan?
Tidak ada satu model terbaik untuk semua tugas. Kualitas, kecepatan, biaya, dan dukungan alat bervariasi, jadi pilihan terbaik bergantung pada pekerjaan Anda, batasan Anda, dan uji cepat dengan contoh Anda sendiri.

### Apakah saya selalu butuh model terbaru?
Biasanya tidak. Model terbaru atau paling mampu bisa lebih lambat dan mahal, dan model lebih kecil mungkin menangani tugas sederhana dengan sangat baik. Naik kelas saat uji Anda menunjukkan selisih nyata.

### Apakah skor benchmark bisa diandalkan untuk memilih model?
Berguna untuk menyusun daftar pendek, tetapi mengukur tugas tertentu dalam kondisi tertentu. Dokumen dan standar Anda sendiri adalah panduan yang lebih baik.

### Sebaiknya satu asisten untuk semua atau beberapa?
Satu lebih sederhana, dan banyak orang cukup dengan satu asisten seimbang. Memakai yang kedua untuk pekerjaan tertentu, seperti dokumen panjang atau koding, masuk akal setelah Anda punya bukti itu membantu.

### Seberapa sering saya harus meninjau pilihan?
Pengecekan bulanan atau triwulanan cukup bagi kebanyakan orang. Tinjau lebih cepat jika harga, kebijakan, atau tugas Anda berubah.
