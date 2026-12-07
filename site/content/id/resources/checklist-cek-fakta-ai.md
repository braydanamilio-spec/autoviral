---
id: hallucination
title: Checklist Cek Fakta AI: Cara Memverifikasi Jawaban AI
description: Cara mengecek fakta jawaban AI dalam 20 menit: studi kasus dengan enam klaim, delapan jenis klaim yang selalu perlu diverifikasi, dan daftar periksa siap cetak.
date: 2026-11-27
updated: 2026-12-02
verified: 2026-12-02
format: case-study
tags: halusinasi AI | cek fakta | memverifikasi jawaban AI | sitasi | prompt untuk akurasi
value: Studi kasus yang menunjukkan persis bagaimana enam klaim dalam satu jawaban AI diperiksa, diperbaiki atau dibuang, plus jenis klaim yang layak dicek setiap kali.
image: /img/resources/ai-fact-check-checklist.svg
image_alt: Tabel enam klaim dari satu jawaban AI, masing-masing dengan pengecekan yang dilakukan dan hasilnya: dua dipertahankan, dua diperbaiki, dua dihapus.
---

Jawaban AI yang memuat enam fakta sering kali punya dua yang salah atau tidak bisa ditemukan. Itu bukan janji tentang model tertentu. Itu alasan untuk memeriksa sebelum Anda menerbitkan. Di bawah ini ada satu studi kasus, lalu daftar periksa di baliknya.

![Enam klaim dari satu jawaban AI dan temuan pengecekannya|Skenario ilustrasi: angka karangan, metode nyata.](/img/resources/ai-fact-check-checklist.svg)

## Kasusnya: presentasi dengan enam "fakta"

**Diberi label dengan jelas: ini skenario ilustrasi, bukan kejadian nyata. Perusahaan, nama, dan angkanya dikarang untuk menunjukkan metodenya.**

Mai mengelola toko kecil yang menjual sepeda listrik. Hari Jumat ia punya pertemuan dengan bank. Rabu malam ia bertanya kepada asisten AI: "Buatkan ikhtisar pasar sepeda listrik yang singkat, dengan statistik, satu sumber akademik, dan satu kutipan ahli."

Jawabannya muncul dalam hitungan detik. Tampilannya rapi. Isinya enam klaim yang bisa dicek:

1. Pasar sepeda listrik tumbuh 38% pada 2023.
2. Makalah tahun 2022 oleh "Chen dan Ruiz" menunjukkan bahwa sepeda listrik mengurangi perjalanan komuter dengan mobil.
3. Kutipan dari CEO sebuah merek terkenal: "Pengendara menginginkan jarak tempuh di atas segalanya."
4. Tautan ke laporan industri.
5. Merek terdepan itu didirikan pada 2015.
6. Baterai yang umum bertahan 80 km.

Mai tidak begitu saja percaya pada nada jawabannya. Ia melakukan apa yang dikatakan daftar periksa: tandai setiap klaim yang bisa dicek, lalu buka setiap sumbernya.

### Temuannya (sekitar 20 menit)

| # | Klaim | Yang ia lakukan | Hasil |
| --- | --- | --- | --- |
| 1 | Pertumbuhan 38% | Mencari laporan pasar aslinya | Laporan menyebut 12%. **Diperbaiki.** |
| 2 | Chen dan Ruiz, 2022 | Mencari judul dan penulis di basis data makalah | Makalah itu tidak ada. **Dihapus.** |
| 3 | Kutipan CEO | Mencari transkrip wawancaranya | Tidak ada di sana. **Dihapus.** |
| 4 | Tautan laporan industri | Membukanya, membaca halaman yang cocok | Berfungsi, isinya sesuai dengan jawaban. **Dipertahankan.** |
| 5 | Didirikan 2015 | Memeriksa situs resmi merek itu | Benar. **Dipertahankan.** |
| 6 | Baterai 80 km | Membaca lembar spesifikasi pabrikan | 60 km untuk model itu. **Diperbaiki.** |

Dua dipertahankan, dua diperbaiki, dua dihapus. Perhatikan polanya. Jawaban itu benar pada hal yang *umum* (tahun berdiri, tautan yang mudah). Jawaban itu salah pada hal yang *presisi dan sulit dicari*: persentase, makalah, kutipan.

Mai mengirim ringkasan yang lebih bersih dengan tiga fakta yang kuat dan catatan tentang asal masing-masing. Pihak bank menanyakan angka 12%. Laporannya sudah ia buka.

## Mengapa ini terus terjadi

Model bahasa menulis kata berikutnya yang paling mungkin. Ia tidak mencari fakta kecuali Anda memberinya alat pencarian atau teks Anda sendiri. Saat ia tidak tahu, tebakan yang lancar semudah pernyataan yang benar. Jadi jawaban yang salah terdengar persis seperti jawaban yang benar. Itu sebabnya kami bilang: lancar bukan berarti benar.

## Langkah 1: sebelum Anda bertanya

Empat kebiasaan ini menghilangkan banyak kesalahan sebelum muncul.

- **Tempel teks sumber** ketika jawaban harus berasal dari dokumen. Model lalu merangkum teks Anda, bukan ingatannya. Cara memastikan: tanyakan "Kalimat mana yang mendukung ini?" dan temukan kalimat itu.
- **Katakan "Jika Anda tidak yakin, katakan."** Ini memberi model jalan keluar yang aman. Cara memastikan: coba pada pertanyaan yang Anda tahu tidak punya jawaban; balasan yang baik mengakuinya.
- **Minta model tidak mengarang sumber, tautan, atau kutipan.** Ini tidak akan menghentikan semuanya, tetapi jumlah butir palsu berkurang. Cara memastikan: periksa bahwa setiap tautan bisa dibuka.
- **Jaga tugas tetap sempit.** "Rangkum halaman ini dalam lima poin" lebih aman daripada "ceritakan semua tentang sepeda listrik." Cara memastikan: hitung berapa klaim yang kini harus Anda cek; makin sedikit makin baik.

## Langkah 2: delapan jenis klaim yang selalu dicek

| Jenis klaim | Mengapa gagal | Cara verifikasi |
| --- | --- | --- |
| Nama, gelar, jabatan | Orang berganti peran; nama tercampur | Situs resmi atau direktori tepercaya |
| Angka dan statistik | Digit yang tampak masuk akal mudah dibuat | Laporan atau dataset asli |
| Tanggal dan kejadian terbaru | Data pelatihan punya batas waktu | Berita tepercaya atau pengumuman resmi |
| Sitasi dan makalah | Judul bisa dirangkai dari kata-kata nyata | Cari judul dan penulis di perpustakaan atau basis data |
| Tautan | Alamat bisa tampak benar tetapi tidak menuju ke mana-mana | Buka dan baca bagian yang relevan |
| Kutipan | Model memparafrasekan, lalu menambahkan tanda kutip | Temukan teks aslinya |
| Kode, perintah, pengaturan | Opsi berubah menurut versi | Dokumentasi resmi dan uji coba |
| Hal hukum, medis, keuangan | Aturan bergantung pada tempat dan orangnya | Profesional yang berkualifikasi atau sumber resmi |

## Langkah 3: setelah jawaban muncul

Kerjakan dengan urutan ini. Urutan yang sama dipakai Mai.

1. **Tandai setiap klaim yang bisa dicek.** Jika Anda tidak bisa menyebutkan apa yang akan membuktikannya salah, itu opini, bukan fakta.
2. **Buka setiap sumber dan pastikan isinya sesuai dengan klaim jawaban.** Sumber yang nyata pun bisa dikutip dengan salah.
3. **Cek silang poin penting dengan sumber kedua yang independen.** Dua halaman yang saling menyalin adalah satu sumber.
4. **Untuk jawaban berbasis dokumen, tanyakan "Bagian mana dari teks saya yang mendukung ini?"** Lalu temukan bagian itu sendiri.
5. **Tanyakan ulang dengan cara berbeda dan bandingkan.** Jika jawabannya berbeda, perlakukan keduanya sebagai belum terverifikasi.
6. **Hapus atau lunakkan apa pun yang tidak bisa Anda verifikasi.** "Laporan menyebutkan" jujur hanya jika laporannya memang ada.
7. **Catat sumber yang Anda pakai.** Minggu depan Anda tidak akan ingat.
8. **Minta orang yang berkualifikasi meninjau konten berisiko tinggi.** Kesehatan, hukum, uang, dan keselamatan termasuk di sini.

## Kesalahan umum

- **Hanya mengecek klaim yang tampak aneh.** Halusinasi sering tampak biasa saja.
- **Menanyakan ke model yang sama "apakah Anda yakin?"** Model bisa setuju atau berbalik tanpa bukti baru. Pakai sumber dari luar.
- **Memercayai sumber hanya karena sumbernya ada.** Baca halamannya; banyak klaim salah mengutip dokumen yang nyata.
- **Melewatkan pengecekan karena alatnya punya pencarian web.** Pencarian membantu, tetapi ringkasan atas temuannya tetap bisa salah.

## Lebih dalam

Peneliti menggambarkan dua jenis halusinasi yang luas: keluaran yang bertentangan dengan sumber yang diberikan, dan keluaran yang tidak bisa didukung oleh sumber mana pun. Perbaikan pertama Anda berbeda. Untuk jenis pertama, perketat konteks dan instruksi. Untuk jenis kedua, tambahkan retrieval atau verifikasi. Sebuah survei bidang ini memberikan taksonominya, dan OpenAI telah menerbitkan analisis yang berargumen bahwa pelatihan dan evaluasi lebih menghargai tebakan daripada pengakuan ketidakpastian, yang membantu menjelaskan mengapa model menebak dengan percaya diri.

Retrieval-augmented generation (lihat [RAG untuk pemula](@guide:rag)) mengurangi jawaban tanpa dukungan tetapi tidak menghilangkannya: model bisa mengabaikan, salah membaca, atau terlalu memercayai teks yang diambil. Di pipeline Anda sendiri, catat setiap klaim beserta sumbernya dan uji sekumpulan pertanyaan tetap setelah setiap perubahan.

**Kapan saran ini tidak berlaku:** Untuk brainstorming, penamaan, atau draf pertama, pengecekan fakta penuh hanya membuang waktu. Sesuaikan upaya dengan taruhannya. Lelucon yang salah murah; dosis yang salah tidak.

## Pertanyaan yang sering diajukan

### Bisakah saya membuat AI berhenti berhalusinasi?

Tidak. Anda bisa menguranginya dengan teks sumber, tugas yang sempit, dan izin untuk berkata "Saya tidak tahu," tetapi Anda tidak bisa menghilangkannya. Rencanakan untuk memverifikasi apa pun yang penting.

### Apakah sitasi dari AI dengan pencarian web dianggap terverifikasi?

Tidak. Buka tautannya dan baca bagian yang cocok. Sitasi menunjukkan di mana alat itu mencari, bukan bahwa ringkasannya benar.

### Berapa lama pengecekan seharusnya berlangsung?

Sesuaikan dengan taruhannya. Pada kasus di atas, enam klaim memakan waktu sekitar 20 menit. Draf santai mungkin hanya perlu dua menit membaca sekilas.

## Sumber

Terakhir diverifikasi: 2026-12-02.

- [Why language models hallucinate (OpenAI)](https://openai.com/index/why-language-models-hallucinate/)
- [Survey of Hallucination in Natural Language Generation (Ji et al.)](https://arxiv.org/abs/2202.03629)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al.)](https://arxiv.org/abs/2005.11401)
- [Reduce hallucinations (dokumentasi Anthropic)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)

## Terkait

- [Halusinasi AI dijelaskan](@guide:hallucination)
- [Memakai AI dengan aman](@guide:safety)
- [RAG untuk pemula](@guide:rag)
- [Checklist penggunaan AI yang aman](@res:safety)
- [Menulis prompt yang lebih baik](@guide:prompts)

## Checklist siap cetak {#print}

### Sebelum bertanya

- [ ] Saya menempelkan teks sumber ketika jawaban harus berasal dari dokumen.
- [ ] Saya bilang ke model: "Jika Anda tidak yakin, katakan."
- [ ] Saya meminta model tidak mengarang sumber, tautan, atau kutipan.
- [ ] Saya menjaga tugas tetap sempit dan spesifik.

### Klaim berisiko tinggi: selalu periksa

| Jenis klaim | Cara verifikasi |
| --- | --- |
| Nama, gelar, jabatan | Situs resmi atau direktori tepercaya |
| Angka dan statistik | Laporan atau dataset asli |
| Tanggal dan kejadian terbaru | Berita tepercaya atau pengumuman resmi |
| Sitasi dan makalah | Cari judul dan penulis di perpustakaan atau basis data |
| Tautan | Buka dan baca bagian yang relevan |
| Kutipan | Temukan teks aslinya |
| Kode, perintah, pengaturan | Dokumentasi resmi dan uji coba |
| Hal hukum, medis, keuangan | Profesional yang berkualifikasi atau sumber resmi |

### Setelah jawaban muncul

- [ ] Saya menandai setiap klaim yang bisa dicek.
- [ ] Saya membuka setiap sumber dan memastikan isinya sesuai dengan klaim jawaban.
- [ ] Saya mencek silang poin penting dengan sumber kedua yang independen.
- [ ] Saya bertanya "Bagian mana dari teks saya yang mendukung ini?" untuk jawaban berbasis dokumen.
- [ ] Saya menanyakan ulang dengan cara berbeda dan membandingkan jawabannya.
- [ ] Saya menghapus atau melunakkan apa pun yang tidak bisa saya verifikasi.
- [ ] Saya mencatat sumber yang saya pakai.
- [ ] Saya meminta orang yang berkualifikasi meninjau konten berisiko tinggi.

### Tanda bahaya

- Detail yang sangat presisi pada topik yang tidak lazim
- Sumber yang tidak bisa Anda temukan
- Jawaban yang berubah saat Anda bertanya lagi
- Nada percaya diri tanpa dasar yang disebutkan

### Ingat

Keluaran AI adalah draf. Lancar bukan berarti benar.
