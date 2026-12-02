---
id: agents
title: Checklist Desain Agen AI (untuk dicetak)
description: Checklist untuk memilih antara workflow dan agen, serta meluncurkan agen pertama dengan aman.
date: 2026-11-23
---

## Apakah saya butuh agen?

- [ ] Satu prompt saja tidak bisa menyelesaikan pekerjaan ini.
- [ ] Langkah-langkahnya bergantung pada apa yang ditemukan di tengah jalan (kalau tidak, pakai workflow tetap).
- [ ] Hasilnya bisa diperiksa lewat tes, aturan, atau manusia.

## Tentukan pekerjaannya

- [ ] Satu tujuan yang sempit dengan garis akhir yang jelas.
- [ ] Instruksi tertulis: tujuan, alat yang diizinkan, apa yang dilakukan saat ragu.
- [ ] Aturan kapan harus berhenti dan bertanya kepada manusia.

## Alat

- [ ] Mulai dengan alat baca-saja: cari, baca, tampilkan daftar.
- [ ] Setiap alat punya nama, deskripsi, dan tindakan yang kecil dan terfokus.
- [ ] Pesan galat menjelaskan apa yang bisa dicoba selanjutnya.
- [ ] Alat menulis, mengirim, dan menghapus ditambahkan terakhir, kalau memang perlu.

## Batas dan keamanan

- [ ] Jumlah langkah maksimum, anggaran token, dan batas waktu sudah ditetapkan.
- [ ] Persetujuan manusia untuk apa pun yang tidak bisa dibatalkan atau mahal.
- [ ] Teks dari halaman web dan email diperlakukan sebagai data, bukan instruksi.
- [ ] Akses minimum ke file, akun, dan rahasia.
- [ ] Log lengkap dari panggilan alat dan hasilnya.

## Uji dan tingkatkan

- [ ] 10 sampai 20 contoh nyata dengan hasil yang diharapkan.
- [ ] Pantau tingkat keberhasilan, biaya per proses, dan jenis kegagalan.
- [ ] Perbaiki alat dan instruksi sebelum memilih model yang lebih besar.

## Siklus

```
tujuan -> model memutuskan -> alat berjalan -> hasil kembali ke model -> ulangi sampai selesai
```
