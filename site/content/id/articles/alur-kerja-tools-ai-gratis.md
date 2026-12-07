---
id: free-workflow
title: Alat AI Gratis: Daftar Periksa Alur Kerja
description: Daftar periksa yang merangkai alat AI gratis untuk rencana, riset, draf, sunting, dan visual, plus catatan batas pakai dan aturan kapan harus bayar.
date: 2026-11-25
order: 8
resource: free-workflow
related: prompts, tokens, rag
seo_title: Alat AI Gratis: Daftar Periksa Alur Kerja
value: Templat catatan batas pakai dan aturan bayar-atau-berganti alat, didukung halaman batas pemakaian dan kontrol data resmi dari para vendor.
verified: 2026-12-02
format: checklist
opening: command-or-code
---

```
Alat | Tahap | Jenis batas | Reset | Dipakai melatih model? | Boleh komersial? | URL sumber | Tanggal cek
```

Satu baris di atas adalah kebiasaan paling berguna di panduan ini: sebuah **catatan batas pakai**, satu baris untuk setiap alat gratis. Paket gratis berubah cepat, jadi keterampilan yang awet bukan menghafal angka, melainkan mengecek dengan cepat. Di bawah ini seluruh alur kerjanya disusun sebagai daftar periksa yang bisa Anda centang untuk setiap proyek: rencana, riset, draf, sunting, visual, terbit. Kami sengaja tidak menyebut angka batas yang rawan basi. Buka halaman resmi tiap vendor, lalu tulis apa yang tertera hari ini.

Cara pakai: salin daftar ini ke catatan teks biasa, centang per proyek, dan hapus butir yang tidak relevan. Daftar yang pendek dan benar-benar dipakai lebih berguna daripada daftar lengkap yang tak pernah dibuka.

## Persiapan sebelum proyek dimulai

- [ ] Buat catatan batas pakai (baris di atas) dalam file teks biasa yang Anda pegang sendiri, supaya catatan bisa pindah antar alat.
- [ ] Untuk setiap alat yang akan dipakai, isi barisnya dari halaman resmi, bukan dari blog atau video.
- [ ] Cek ulang baris yang umurnya lebih dari sebulan sebelum Anda bergantung padanya.
- [ ] Matikan pelatihan model atau riwayat bila alat memberi pilihan itu (lihat kelompok privasi di bawah).
- [ ] Tentukan alat mana untuk tahap mana, agar model terbesar disimpan untuk tahap tersulit.

## Tahap 1 dan 2: rencana dan riset

- [ ] Tulis empat baris dengan kata-kata Anda sendiri: tujuan, pembaca, format, dan batasan (panjang, tenggat, nada).
- [ ] Tempel keempatnya ke asisten umum dan minta kerangka beserta pertanyaan yang ia butuhkan. Pakai kebiasaan dari [panduan prompt](@guide:prompts): tujuan jelas, konteks, format.
- [ ] Masukkan sumber tepercaya ke alat riset berbasis dokumen seperti NotebookLM dari Google. Ini gagasan [RAG](@guide:rag) yang sudah dikemas jadi produk.
- [ ] Minta ringkasan, perbandingan, dan kutipan **beserta lokasinya**, lalu buka lokasi itu satu per satu.
- [ ] Utamakan sumber primer: dokumentasi resmi, makalah, pengumuman perusahaan, siaran pers lembaga.
- [ ] Anggap statistik tanpa sumber sebagai belum terverifikasi, dan jangan diterbitkan. [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) adalah rujukan primer yang baik untuk berpikir soal risiko AI.
- [ ] Catat tanggal Anda mengecek tiap fakta yang cepat berubah, misalnya harga atau kebijakan.

## Tahap 3 dan 4: draf dan sunting

- [ ] Beri asisten kerangka, catatan Anda, dan gambaran pembaca; minta satu bagian per permintaan. Permintaan yang pendek dan spesifik memakai lebih sedikit [token](@guide:tokens).
- [ ] Tempel contoh singkat tulisan Anda sendiri dan minta ia menyesuaikan gaya.
- [ ] Kalau kena batas, pindah ke alat lain untuk bagian berikutnya, atau tunggu reset.
- [ ] Tukar peran saat menyunting: asisten jadi editor, bukan penulis. Minta ia mendaftar klaim yang butuh sumber, kalimat lebih dari 25 kata, istilah teknis, serta nama, tanggal, dan angka yang perlu dicek.
- [ ] Baca naskah dengan suara keras sendiri dan perbaiki yang terdengar janggal.
- [ ] Jalankan pemeriksa ejaan dan tata bahasa biasa.

## Tahap 5 dan 6: visual dan terbit

- [ ] Cek lisensi dan syarat pemakaian untuk penggunaan komersial gambar buatan AI maupun templat.
- [ ] Tambahkan teks alternatif pada gambar penting.
- [ ] Jangan membuat gambar yang menyesatkan tentang orang sungguhan.
- [ ] Beri keterangan bila media dibuat AI, jika platform mewajibkan atau pembaca wajar ingin tahu.
- [ ] Cocokkan fakta dan angka dengan sumbernya, dan pastikan tidak ada data pribadi atau rahasia yang terbawa.
- [ ] Klik setiap tautan; pastikan keterangan (bantuan AI, tautan afiliasi) sudah ada.
- [ ] Minta orang lain, sebaiknya bukan hanya penulisnya, membaca naskah sebelum terbit.
- [ ] Setelah terbit, catat apa yang ditanyakan atau disalahpahami pembaca, lalu masukkan ke rencana berikutnya.

## Membuat jatah gratis tahan lama

- [ ] Pakai alat terkecil yang cukup untuk tugasnya.
- [ ] Mulai obrolan baru untuk tugas baru agar konteks lama tidak menumpuk (lihat [jendela konteks](@guide:context)).
- [ ] Gabungkan beberapa pertanyaan dalam satu pesan yang tertata.
- [ ] Batasi keluaran: "lima poin" atau "di bawah 150 kata".
- [ ] Simpan pustaka prompt berisi templat yang sudah terbukti jalan.
- [ ] Jadwalkan pekerjaan berat mendekati waktu reset kuota.

## Kelompok privasi

- [ ] Baca pengaturan privasi setiap alat gratis. Layanan gratis bisa memperlakukan data berbeda dari paket berbayar atau bisnis.
- [ ] Jangan tempel kata sandi, daftar pelanggan, laporan keuangan yang belum rilis, atau data rahasia lain ke alat yang belum Anda periksa.
- [ ] Untuk panduan pengaturan lengkap, pakai [daftar periksa privasi AI](@guide:ai-privacy-checklist), dan baca juga [panduan menggunakan AI dengan aman](@guide:safety).

## Lebih dalam: apa kata sumber primer, dan kapan harus bayar

**Dicek 2026-12-02.** Halaman bantuan Google kini menamai NotebookLM sebagai "Gemini Notebook". [Halaman batas pemakaiannya](https://support.google.com/notebooklm/answer/17670842) tidak menyebut angka tetap untuk paket "standar" yang gratis, menyatakan kuota diperbarui tiap 5 jam sampai mencapai batas mingguan, dan memperingatkan bahwa batas bisa berubah. [Halaman paketnya](https://support.google.com/notebooklm/answer/16213268) mencantumkan 100 notebook per pengguna dan 50 sumber per notebook tanpa paket berbayar. [Halaman kontrol data OpenAI](https://help.openai.com/en/articles/7730893-data-controls-faq) menyebut pengaturan "Improve the model for everyone" aktif secara bawaan untuk akun pribadi dan bisa dimatikan tanpa kehilangan riwayat, dan menggambarkan pembagian data aktif secara bawaan di ruang kerja ChatGPT Free, Plus, dan Pro pribadi. Untuk membandingkan produk satu per satu, lihat [perbandingan ChatGPT, Claude, dan Gemini](@guide:compare).

**Aturan keputusan: kapan bayar.** Bayar hanya jika ketiganya terpenuhi: batas yang sama menghambat Anda setidaknya seminggu sekali, tugasnya menghasilkan atau menghemat uang, dan tidak ada alternatif gratis untuk tahap itu. Selain itu, putar saja alat per tahap. Konsekuensinya: berpindah-pindah memakan waktu salin-tempel, dan catatan Anda harus tersimpan di file teks yang Anda kuasai.

**Jebakan yang sering terjadi**

- Memercayai angka batas dari blog; angka basi dalam hitungan minggu.
- Tombol umpan balik pada sebagian layanan bisa mengubah apa yang layak dipakai untuk pelatihan. Baca halaman pengaturannya, bukan hanya nama tombolnya.
- Mencampur data klien atau pelanggan ke akun konsumen gratis.
- Menerbitkan angka dari asisten tanpa membuka sumbernya.

**Kapan ini tidak berlaku:** Kalau Anda bekerja memakai akun kantor atau sekolah, syarat dan kontrol data lembaga itu menggantikan aturan konsumen di atas; tanyakan ke administrator. Tim yang butuh jejak audit atau batas pemakaian yang terjamin sebaiknya melihat paket bisnis.

Unduh [daftar periksa alur kerja gratis](@res:free-workflow) di bawah ini dan pakai ulang untuk setiap proyek.

## Poin penting

- Rangkai alat per tahap: rencana, riset, draf, sunting, visual, terbit.
- Simpan catatan batas pakai dari halaman resmi dan cek ulang tiap bulan.
- Perlakukan AI sebagai pembantu menulis dan menyunting, bukan sumber kebenaran.
- Bayar untuk satu hambatan yang terbukti, bukan untuk semua alat.
- Lindungi privasi dan beri keterangan bantuan AI bila pantas.

## Sumber

**Terakhir diverifikasi: 2026-12-02.**

- [Batas pemakaian Gemini Notebook (NotebookLM)](https://support.google.com/notebooklm/answer/17670842)
- [Paket Gemini Notebook (NotebookLM)](https://support.google.com/notebooklm/answer/16213268)
- [OpenAI, Data controls di ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Pertanyaan yang sering diajukan

### Alat AI gratis mana yang terbaik?

Tidak ada yang terbaik untuk semua orang. Tiap asisten unggul di tugas berbeda, dan paket gratis serta modelnya sering berubah. Coba dua atau tiga pada tugas Anda sendiri, lalu simpan yang paling cocok.

### Bolehkah saya memakai konten buatan AI untuk keperluan komersial?

Sering boleh, tetapi bergantung pada syarat tiap alat, hukum setempat, dan platform tempat Anda menerbitkan. Baca syarat lisensinya dan beri keterangan penggunaan AI bila diwajibkan.

### Bagaimana cara menghindari fakta yang salah?

Minta sumber, buka sumbernya, cocokkan dengan dokumen primer, dan jangan menerbitkan statistik yang belum diverifikasi. Model bisa terdengar yakin padahal keliru.

### Apakah paket gratis melindungi data saya?

Belum tentu. Syaratnya berbeda-beda. Periksa pengaturan privasi dan hindari menempel materi rahasia.

### Bagaimana kalau jatah gratis habis di tengah proyek?

Simpan catatan Anda di file teks biasa, pindah ke alat lain untuk langkah berikutnya, atau tunggu reset. Merencanakan per tahap membuat perpindahan ini mudah.
