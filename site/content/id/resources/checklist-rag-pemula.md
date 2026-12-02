---
id: rag
title: Checklist RAG untuk Pemula (untuk dicetak)
description: Checklist langkah demi langkah untuk merencanakan, membangun, dan menguji proyek retrieval-augmented generation pertamamu.
date: 2026-11-22
---

## Putuskan

- [ ] Materinya terlalu besar untuk ditempel di setiap prompt.
- [ ] Saya memilih satu kasus penggunaan yang kecil dan nyata (misalnya FAQ atau manual).
- [ ] Saya tahu siapa boleh melihat dokumen yang mana (aturan akses).

## Siapkan pengetahuan

- [ ] Dokumen sudah dikumpulkan dan dibersihkan (menu dan duplikat dibuang).
- [ ] Dipecah menjadi chunk di sepanjang judul dan paragraf, dengan sedikit tumpang tindih.
- [ ] Setiap chunk menyimpan judul dan sumbernya agar bisa dikutip.
- [ ] Embedding dibuat dengan satu model embedding, dipakai untuk chunk dan pertanyaan.
- [ ] Chunk dan embedding disimpan dalam indeks (vector store atau database dengan pencarian vektor).

## Jawab

- [ ] Pertanyaan diubah menjadi embedding dengan model yang sama.
- [ ] 3 sampai 5 chunk teratas diambil (coba hybrid search untuk istilah persis).
- [ ] Prompt berisi: jawab hanya dari bagian yang diberikan, kutip [n], katakan jika tidak ditemukan.

## Uji

- [ ] 20 pertanyaan uji dengan jawaban dan halaman sumber yang diketahui.
- [ ] Setiap hasil ditandai benar, sebagian benar, atau salah.
- [ ] Untuk setiap kegagalan saya mencatat: masalah retrieval atau masalah generation.
- [ ] Saya mengubah satu hal dalam satu waktu: ukuran chunk, hybrid search, re-ranking, prompt.

## Rilis

- [ ] Sumber terlihat oleh pengguna.
- [ ] Ada cara untuk melaporkan jawaban yang buruk.
- [ ] Versi dokumen lama dihapus atau diberi label.
- [ ] Kebijakan privasi semua penyedia yang terlibat sudah diperiksa.

## Prompt untuk tahap pembuatan jawaban

```
Jawab pertanyaan hanya dengan memakai bagian di bawah ini.
Jika bagian tersebut tidak memuat jawabannya, katakan bahwa kamu tidak menemukannya.
Setelah setiap klaim, sebutkan nomor bagian seperti [2].
```
