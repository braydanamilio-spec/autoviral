---
id: tokens
title: Lembar Contekan Token AI (untuk dicetak)
description: Satu halaman berisi patokan token, tabel ukuran, dan checklist 10 poin untuk menghemat token.
date: 2026-11-18
---

## Apa itu token

- Token adalah potongan teks: satu kata, bagian dari kata, tanda baca, atau sepotong kode.
- Token input (yang kamu kirim) dan token output (yang ditulis model) sama-sama dihitung.
- Jendela konteks = jumlah token maksimum yang bisa ditangani model dalam satu percakapan, input dan output digabung.

## Patokan kasar (teks bahasa Inggris)

| Item | Perkiraan token |
| --- | --- |
| 1 token | sekitar 4 karakter atau 0,75 kata |
| 100 kata | 130 sampai 140 |
| 1 halaman (500 kata) | 650 sampai 700 |
| 1.000 kata | 1.300 sampai 1.400 |

Bahasa lain, kode, dan data dengan format rumit biasanya butuh lebih banyak. Untuk angka yang pasti, pakai penghitung token dari penyedia layananmu.

## Checklist hemat token

- [ ] Saya membuka chat baru saat topik berganti.
- [ ] Saya meminta format dan panjang output yang spesifik.
- [ ] Saya hanya menempelkan bagian dokumen yang relevan.
- [ ] Saya membuang tanda tangan, header berulang, dan teks pengisi.
- [ ] Saya mengganti penjelasan panjang dengan daftar poin singkat.
- [ ] Saya memakai ulang instruksi tetap dengan prompt caching jika penyedia saya mendukungnya.
- [ ] Saya memakai model yang lebih kecil untuk tugas sederhana.
- [ ] Saya memeriksa jumlah token yang sebenarnya untuk pekerjaan yang penting atau mahal.
- [ ] Saya tahu bahwa penalaran dan hasil alat bisa menambah token.
- [ ] Saya meminta model merangkum utas yang panjang sebelum melanjutkan.

## Ingat

Token yang lebih sedikit dan lebih tepat: prompt yang fokus biasanya lebih murah dan memberi jawaban yang lebih baik.
