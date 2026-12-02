---
id: caching
title: Checklist Prompt Caching (untuk dicetak)
description: Checklist sebelum rilis untuk menyusun prompt agar teks berulang dipakai ulang dan biaya AI tetap rendah.
date: 2026-11-20
---

## Apakah caching cocok untuk prompt ini?

- [ ] Teks panjang yang sama (instruksi, dokumen, contoh) dikirim berkali-kali.
- [ ] Permintaan datang cukup sering sehingga cache terpakai ulang sebelum kedaluwarsa.
- [ ] Prompt lebih panjang daripada panjang minimum yang bisa di-cache menurut penyedia.

Kalau ketiganya benar, caching kemungkinan besar membantu.

## Struktur

- [ ] Konten tetap berada di depan: instruksi, materi referensi, contoh.
- [ ] Konten yang berubah berada di belakang: pertanyaan pengguna saat ini.
- [ ] Tidak ada stempel waktu, nama pengguna, atau ID acak di dekat bagian atas.
- [ ] Alat, contoh, dan dokumen selalu berada dalam urutan yang sama.
- [ ] Saya menghindari suntingan kata-kata kecil pada bagian yang tetap.

## Verifikasi

- [ ] Saya membaca laporan pemakaian: tulis cache, baca cache, dan token input normal.
- [ ] Pembacaan cache di atas nol pada permintaan kedua dan seterusnya.
- [ ] Jika pembacaan nol, saya membandingkan dua prompt berurutan untuk menemukan perbedaan pertama.

## Gambaran prefiks

```
[ tetap ]    instruksi sistem
[ tetap ]    dokumen referensi
[ tetap ]    contoh
[ berubah ]  pertanyaan saat ini   <- hanya bagian ini yang baru
```

## Pengingat

- Harga, panjang minimum, dan masa berlaku bisa berubah. Periksa dokumentasi terbaru penyedia layananmu.
- Caching tidak mengubah jawaban. Ia mengubah cara input yang berulang diproses dan ditagih.
