---
id: claude-code
title: Lembar Contekan Claude Code untuk Pemula (siap cetak)
description: Langkah sesi pertama, perintah garis miring yang umum, kebiasaan aman, dan pola prompt untuk tugas pemrograman.
date: 2026-11-24
---

## Sesi pertama

- [ ] Proyek berada di repositori Git dan sudah di-commit.
- [ ] Saya memasang Claude Code dengan mengikuti petunjuk resmi yang terbaru.
- [ ] Saya menjalankannya dari folder proyek dengan `claude`.
- [ ] Saya meminta gambaran umum proyek lebih dulu, hanya mode baca.
- [ ] Saya menjalankan `/init` dan mengedit CLAUDE.md yang dihasilkan.
- [ ] Saya membuat satu perubahan kecil dan meninjau diff-nya.

## Perintah (ketik `/help` untuk daftar terbaru)

| Perintah | Kegunaan |
| --- | --- |
| `/help` | Menampilkan daftar perintah |
| `/init` | Membuat CLAUDE.md awal |
| `/clear` | Mulai dari nol untuk tugas baru |
| `/compact` | Meringkas sesi yang panjang |
| `/model` | Memilih model |

## Pola prompt untuk kode

```
Tujuan: [apa yang harus berfungsi]
Gejala atau konteks: [apa yang terjadi sekarang]
File: [path yang relevan]
Batasan: [apa yang tidak boleh diubah]
Verifikasi: [tes atau perintah yang dijalankan]
```

Untuk tugas besar, tambahkan: "Usulkan rencana dulu. Jangan edit apa pun dulu."

## Keamanan

- [ ] Commit sebelum perubahan besar; pakai branch untuk eksperimen.
- [ ] Baca setiap perintah sebelum menyetujui, terutama hapus, sudo, dan instalasi.
- [ ] Tidak ada rahasia di file yang bisa dibaca alat; pakai environment variable.
- [ ] Jalankan tes dan baca `git diff` sebelum commit.
- [ ] Hati-hati dengan teks tak tepercaya dari issue dan halaman web.

## Jaga konteks tetap ringkas

- [ ] `/clear` di antara tugas yang tidak berkaitan.
- [ ] `/compact` saat tugas panjang menumpuk riwayat.
- [ ] Jaga CLAUDE.md tetap singkat dan akurat.

Perintah dan fitur berubah. Dokumentasi resmi adalah sumber kebenaran.
