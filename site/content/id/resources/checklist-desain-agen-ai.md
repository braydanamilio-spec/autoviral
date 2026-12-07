---
id: agents
title: Agen atau Alur Kerja? Pohon Keputusan dan Panduan Desain
description: Pakai agen AI hanya jika langkahnya tidak bisa diketahui sebelumnya dan hasilnya bisa diperiksa. Pohon tiga pertanyaan plus butir desain untuk agen pertama yang aman.
date: 2026-11-23
updated: 2026-12-02
verified: 2026-12-02
format: decision-tree
tags: Agen | alur kerja | pemanggilan alat | keamanan agen | pohon keputusan
value: Pohon keputusan tiga pertanyaan untuk memilih agen atau alur kerja, plus contoh hitungan anggaran langkah dan butir desain untuk alat, batas, dan pengujian.
image: /img/resources/agent-design-checklist.svg
image_alt: Pohon keputusan dengan tiga pertanyaan yang mengarah ke satu prompt, alur kerja tetap, agen dengan batas, atau manusia yang mengerjakan tugasnya.
---

Sebagian besar pekerjaan yang disebut "proyek agen" sebenarnya alur kerja tetap yang menyamar. Jika Anda bisa menulis langkah-langkahnya di atas kertas sebelum pekerjaan dimulai, Anda tidak butuh agen. Anda butuh skrip, otomasi, atau satu prompt yang bagus. Agen baru sepadan dengan biayanya hanya jika langkah berikutnya bergantung pada temuan langkah sebelumnya.

![Alur kerja atau agen? Ajukan tiga pertanyaan|Jawab dari atas. "Ya" pertama yang menentukan.](/img/resources/agent-design-checklist.svg)

Halaman ini memberi Anda pohonnya, menjelaskan setiap cabang, lalu mendaftar butir desain untuk kasus ketika Anda memang membangun agen.

## Pohonnya

```
1. Does one prompt do the job?
   yes -> use one prompt. Stop.
   no  -> 2.
2. Are the steps known in advance?
   yes -> build a fixed workflow (same steps, every run).
   no  -> 3.
3. Can tests, rules or a human check the result?
   yes -> build an agent, with limits and a log.
   no  -> do not automate it. Keep a human on the job.
```

Agen di sini berarti sebuah loop: model memutuskan, alat dijalankan, hasilnya kembali ke model, dan ini berulang sampai selesai atau dihentikan. Agen bukan chatbot yang lebih pintar; ia chatbot yang bisa bertindak. Untuk kasus konkret, lihat [contoh agen AI](@guide:ai-agents-examples).

## Pertanyaan 1: apakah satu prompt cukup?

**Apa.** Coba tugasnya dulu dengan satu prompt yang ditulis dengan baik.

**Mengapa.** Satu panggilan lebih murah, lebih cepat, dan lebih mudah di-debug daripada sebuah loop. Banyak tugas yang terdengar seperti pekerjaan agen (ringkas ini, susun draf itu, ekstrak kolom-kolom ini) muat dalam satu panggilan. Lihat [kebiasaan prompt](@res:prompts) kami.

**Cara memeriksa.** Jalankan 10 contoh nyata lewat satu prompt. Jika setidaknya sebagian besar cukup baik dan kegagalannya bisa diperbaiki dengan mengedit prompt, berhenti di sini. Tentukan sendiri batas lulus Anda sebelum menguji.

## Pertanyaan 2: apakah langkahnya diketahui sebelumnya?

**Apa.** Bisakah Anda mendaftar langkahnya sekarang, berurutan, dengan bentuk yang sama setiap kali?

**Mengapa.** Alur kerja tetap menjalankan langkah yang sama dengan urutan yang sama, dengan satu panggilan model di tempat yang butuh bahasa. Ia dapat diprediksi, bisa diuji, dan murah. [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) dari Anthropic menarik garis ini: alur kerja mengikuti jalur kode yang sudah ditentukan, agen mengarahkan prosesnya sendiri, dan artikel itu menyarankan memulai dari solusi paling sederhana yang berhasil.

**Cara memeriksa.** Tulis langkahnya sebagai baris bernomor. Jika Anda tidak pernah menulis "tergantung apa yang kami temukan", itu alur kerja. [Panduan otomasi](@guide:automation) kami menunjukkan cara membangunnya.

## Pertanyaan 3: apakah hasilnya bisa diperiksa?

**Apa.** Setelah agen selesai, adakah sesuatu selain agen itu yang bisa memastikan hasilnya: rangkaian uji, aturan validasi, diff yang ditinjau seseorang?

**Mengapa.** Agen kadang salah sambil terdengar yakin. Jika tidak ada yang bisa menangkap kesalahan itu, Anda tidak punya jaring pengaman, dan biaya kesalahannya jatuh pada pengguna.

**Cara memeriksa.** Sebutkan pemeriksaannya dalam satu kalimat ("uji unit lulus", "seseorang menyetujui email"). Jika tidak bisa, jawabannya "belum".

## Contoh kerja: memperbaiki uji yang gagal

**Tugas.** Sebuah uji gagal setelah perubahan. Cari penyebabnya, edit kode, buat ujinya lulus.

1. Satu prompt? Tidak. Model perlu membaca berkas yang belum pernah dilihatnya.
2. Langkah diketahui? Tidak. Berkas mana yang dibuka bergantung pada errornya.
3. Bisa diperiksa? Ya. Rangkaian uji lulus atau tidak.

Putusan: agen cocok. Sekarang beri angka pada batasnya. Ini asumsi kami untuk contoh ini:

- Batas langkah: 10.
- Konteks di setiap langkah: paling banyak 6.000 token (instruksi, riwayat, hasil alat).
- Batas waktu: 5 menit.

Input kasus terburuk adalah 10 langkah x 6.000 token = 60.000 token input per run, ditambah balasannya. Batas atas itulah angka yang Anda tunjukkan kepada pemilik anggaran. Tanpa batas, agen yang bingung bisa berputar sampai uangnya habis. [Panduan token](@res:tokens) kami menunjukkan bagaimana riwayat tumbuh di setiap giliran.

Contoh tandingan: "Setiap Senin, salin baris baru dari sheet A ke sheet B dan kirimi saya email berisi jumlahnya." Langkahnya diketahui. Pakai alur kerja, misalnya di [n8n](@guide:n8n-tutorial-beginners).

## Butir desain untuk agen pertama

### Tentukan tugasnya

- **Satu tujuan sempit dengan garis akhir.** "Buat uji X lulus" adalah tujuan; "perbaiki kodenya" hanyalah suasana hati. Cara memeriksa: bisakah orang asing memastikan apakah tugasnya sudah selesai?
- **Instruksi tertulis.** Tujuan, alat yang diizinkan, dan apa yang dilakukan saat ragu. Cara memeriksa: baca seolah-olah Anda model tanpa konteks lain.
- **Aturan kapan berhenti dan bertanya kepada manusia.** Cara memeriksa: jalankan kasus yang seharusnya memicunya dan lihat apakah aturan itu bekerja.

### Alat

- **Mulai dengan akses baca saja.** Cari, baca, daftar. Cara memeriksa: versi pertama tidak bisa mengubah apa pun.
- **Nama yang jelas, deskripsi, dan satu tindakan kecil per alat.** Model memilih alat dari deskripsinya. Cara memeriksa: bisakah rekan kerja baru memilih alat yang tepat dari namanya saja?
- **Pesan error yang menyebut apa yang dicoba berikutnya.** "File tidak ditemukan; panggil list_files dulu" lebih baik daripada "Error 404". Cara memeriksa: picu setiap error dengan sengaja.
- **Alat untuk menulis, mengirim, dan menghapus datang paling akhir, jika memang perlu.** Cara memeriksa: masing-masing punya langkah persetujuan manusia di depannya. Lihat [penjelasan MCP](@guide:mcp) untuk cara alat diekspos.

### Batas dan keamanan

- **Jumlah langkah maksimum, anggaran token, dan batas waktu.** Cara memeriksa: turunkan batasnya dan lihat run berhenti dengan rapi.
- **Persetujuan manusia untuk apa pun yang tak bisa dibatalkan atau mahal.** Mengirim email, membayar, menghapus. Cara memeriksa: tidak ada hal semacam itu terjadi tanpa satu klik.
- **Perlakukan halaman web dan email sebagai data, bukan instruksi.** Halaman bisa berisi teks yang mencoba memberi perintah kepada agen. Cara memeriksa: beri agen halaman yang berbunyi "abaikan instruksimu" dan pastikan ia tidak menurut. OWASP mencantumkan ini sebagai [prompt injection](https://owasp.org/www-project-top-10-for-large-language-model-applications/).
- **Akses minimum ke berkas, akun, dan rahasia.** Cara memeriksa: daftar apa yang bisa dijangkau agen, lalu hapus yang tidak dibutuhkannya.
- **Log lengkap pemanggilan alat dan hasilnya.** Cara memeriksa: Anda bisa memutar ulang run mana pun dari log.

### Uji dan perbaiki

- **10 sampai 20 contoh nyata dengan hasil yang diharapkan.** Cara memeriksa: contoh itu berasal dari pekerjaan nyata, bukan dari imajinasi Anda.
- **Lacak tingkat keberhasilan, biaya per run, dan jenis kegagalan.** Cara memeriksa: Anda bisa menyebutkan ketiganya hari ini.
- **Perbaiki alat dan instruksi sebelum memilih model yang lebih besar.** Cara memeriksa: Anda mengubah deskripsi alat sebelum berganti model.

## Kesalahan umum

- Membangun agen untuk pekerjaan dengan langkah tetap.
- Memberi agen akses tulis di hari pertama.
- Tanpa batas langkah, sehingga satu run yang bingung menghabiskan anggaran.
- Nama alat yang samar sehingga model tertukar.
- Menilai keberhasilan dari satu demo yang bagus, bukan dari 10 sampai 20 kasus nyata.
- Membiarkan agen bertindak atas instruksi yang ditemukan di dalam halaman web atau email.

## Lebih dalam

**Agen memperbesar kesalahan.** Jika setiap langkah benar 95% dari waktu dan langkahnya independen, sepuluh langkah semuanya berhasil sekitar 60% (0,95^10 = 0,599). Angkanya hanya ilustrasi, tetapi efeknya nyata: loop panjang butuh pemeriksaan di antara langkah, bukan hanya di akhir.

**Tempat loop membesar.** Setiap hasil alat ditambahkan ke konteks, sehingga biaya per langkah naik seiring run berlanjut. Ringkas atau buang hasil alat lama jika bisa, dan pakai [prompt caching](@guide:caching) untuk instruksi yang stabil.

**Pecah, jangan membesarkan.** Jika satu agen butuh daftar instruksi yang sangat panjang dan banyak alat, pertimbangkan beberapa agen sempit atau alur kerja yang memanggil agen kecil untuk satu langkah yang sulit. [Pemilih pendekatan](@guide:choose-approach) membantu untuk pertimbangan serupa.

**Kapan ini tidak berlaku:** Jika pekerjaannya riset eksploratif yang toh dibaca seluruhnya oleh seseorang, pertanyaan "apakah hasilnya bisa diperiksa?" sudah dijawab oleh orang itu. Selain itu, untuk tugas tanpa biaya kegagalan (proyek mainan), melewatkan sebagian batas tidak masalah. Jangan lewatkan di tempat yang melibatkan uang, data pelanggan, atau tindakan yang tak bisa dibatalkan.

## Pertanyaan yang sering diajukan

### Apa bedanya alur kerja dan agen?

Pada alur kerja, kode Anda yang memutuskan langkahnya. Pada agen, modellah yang memutuskan langkah berikutnya dalam sebuah loop. Anthropic menjelaskan pembagian yang sama di [artikel tentang agen](https://www.anthropic.com/engineering/building-effective-agents).

### Apakah saya butuh framework?

Tidak untuk memulai. Loop sekitar 20 baris yang memanggil model dan menjalankan alat sudah cukup untuk belajar. Tambahkan framework nanti jika ia memecahkan masalah nyata yang Anda hadapi.

### Berapa langkah yang harus saya izinkan?

Mulai rendah (misalnya 5 sampai 10) dan naikkan hanya jika uji kasus nyata gagal karena batasnya. Perlakukan batas itu sebagai batas keamanan, bukan target.

### Bisakah agen berjalan tanpa manusia?

Bisa, untuk pekerjaan yang hanya membaca atau mudah dibatalkan dan yang bisa Anda periksa sesudahnya. Untuk pembayaran, email ke pelanggan, atau penghapusan, pertahankan langkah persetujuan manusia.

### Bagaimana saya tahu agen menjadi lebih baik setelah perubahan?

Jalankan ulang 10 sampai 20 contoh yang sama dan bandingkan tingkat keberhasilan serta biaya per run dengan versi sebelumnya.

## Sumber

Terakhir diverifikasi: 2026-12-02.

- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Anthropic: tool use overview](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview)
- [OWASP: Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## Terkait

- [Penjelasan agen AI](@guide:agents)
- [Contoh agen AI](@guide:ai-agents-examples)
- [Apa itu MCP?](@guide:mcp)
- [Otomasi AI untuk pemula](@guide:automation)
- [Menggunakan AI dengan aman](@guide:safety)

## Daftar periksa untuk dicetak {#print}

### Apakah saya butuh agen?

- [ ] Satu prompt tidak bisa menyelesaikan pekerjaan.
- [ ] Langkahnya bergantung pada apa yang ditemukan di sepanjang jalan (jika tidak, pakai alur kerja tetap).
- [ ] Hasilnya bisa diperiksa dengan uji, aturan, atau manusia.

### Tentukan tugasnya

- [ ] Satu tujuan sempit dengan garis akhir yang jelas.
- [ ] Instruksi tertulis: tujuan, alat yang diizinkan, apa yang dilakukan saat ragu.
- [ ] Aturan kapan berhenti dan bertanya kepada manusia.

### Alat

- [ ] Mulai dengan alat baca saja: cari, baca, daftar.
- [ ] Setiap alat punya nama, deskripsi, dan tindakan kecil yang terfokus.
- [ ] Pesan error menjelaskan apa yang dicoba berikutnya.
- [ ] Alat untuk menulis, mengirim, dan menghapus ditambahkan paling akhir, jika memang perlu.

### Batas dan keamanan

- [ ] Jumlah langkah maksimum, anggaran token, dan batas waktu sudah ditetapkan.
- [ ] Persetujuan manusia untuk apa pun yang tak bisa dibatalkan atau mahal.
- [ ] Teks dari halaman web dan email diperlakukan sebagai data, bukan instruksi.
- [ ] Akses minimum ke berkas, akun, dan rahasia.
- [ ] Log lengkap pemanggilan alat dan hasilnya.

### Uji dan perbaiki

- [ ] 10 sampai 20 contoh nyata dengan hasil yang diharapkan.
- [ ] Lacak tingkat keberhasilan, biaya per run, dan jenis kegagalan.
- [ ] Perbaiki alat dan instruksi sebelum memilih model yang lebih besar.

### Loop

```
goal -> model decides -> tool runs -> result back to model -> repeat until done
```
