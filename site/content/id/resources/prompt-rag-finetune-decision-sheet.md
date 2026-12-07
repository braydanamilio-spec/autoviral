---
id: choose-approach
title: Prompting vs RAG vs Fine-Tuning: Cara Memilih
description: Prompting, RAG, dan fine-tuning dibandingkan langsung: tabel keputusan berskor, panduan gejala, dan uji 30 kasus yang bisa Anda jalankan sebelum mengeluarkan uang.
date: 2026-12-02
updated: 2026-12-02
verified: 2026-12-02
format: head-to-head
tags: prompting | rag | fine-tuning | evaluasi | panduan keputusan
value: Tabel skor berbobot dan metode set uji kecil yang membantu Anda memilih antara prompting, RAG, dan fine-tuning berdasarkan bukti, bukan kebiasaan.
image: /img/resources/prompt-rag-finetune-decision-sheet.svg
image_alt: Diagram batang skor berbobot untuk prompting, RAG, dan fine-tuning pada contoh proyek bot dukungan pelanggan
---

Sebuah tim membangun bot dukungan pelanggan. Jawabannya sopan, tetapi salah soal kebijakan pengembalian dana. Seseorang berkata, "kita butuh fine-tuning." Yang lain berkata, "kita butuh basis data vektor." Keduanya menebak. Jawaban yang salah itu berasal dari fakta yang hilang, dan satu dari tiga opsi mengatasinya jauh lebih baik daripada dua lainnya. Halaman ini menaruh ketiga opsi berdampingan, lalu menunjukkan cara menilainya dengan angka Anda sendiri.

![Contoh skor berbobot: prompting 33, RAG 45, fine-tuning 20 (proyek hipotetis)|Skor berbobot untuk satu contoh proyek. Bobot Anda akan berbeda.](/img/resources/prompt-rag-finetune-decision-sheet.svg)

## Tiga opsi dalam sekali napas

- **Prompting** mengubah apa yang Anda tanyakan. Anda menulis instruksi yang lebih jelas, menambahkan contoh, dan menetapkan format.
- **RAG** (retrieval-augmented generation) mengubah apa yang dilihat model. Perangkat lunak Anda mencari teks yang tepat lalu memasukkannya ke prompt. Lihat [RAG untuk pemula](@guide:rag).
- **Fine-tuning** mengubah perilaku model. Anda melatihnya lebih lanjut dengan contoh keluaran yang Anda inginkan.

Aturan yang berguna dari panduan akurasi OpenAI: bagi masalah menjadi **masalah konteks** (model tidak punya pengetahuan) dan **masalah perilaku** (format, nada, dan penalaran tidak konsisten). Masalah konteks mengarah ke RAG. Masalah perilaku mengarah ke fine-tuning. Keduanya dimulai dengan prompting, karena menulis prompt yang baik memaksa Anda menentukan arti "baik".

## Adu langsung

| Kriteria | Prompting | RAG | Fine-tuning |
| --- | --- | --- | --- |
| Yang diubah | Pertanyaannya | Bukti di dalam prompt | Kebiasaan model |
| Mengatasi fakta yang hilang | Hanya jika Anda menempelkannya | Ya, ini tugasnya | Kurang baik; fakta menjadi usang |
| Menangani fakta yang berubah tiap minggu | Tempel ulang | Indeks ulang dokumennya | Latih ulang |
| Bisa menunjukkan sumber | Hanya jika ditempel | Ya, Anda tahu chunk mana yang dipakai | Tidak |
| Memperbaiki nada, format, gaya ketat | Sering, dengan contoh | Bukan tugasnya | Ya, dalam skala besar |
| Waktu untuk mencoba | Menit | Berjam-jam sampai berhari-hari | Berhari-hari atau lebih |
| Siapa yang merawat | Pemilik prompt | Siapa pun pemilik dokumennya | Siapa pun pemilik data pelatihannya |
| Kegagalan khas | Prompt membengkak dan rapuh | Retriever mengembalikan chunk yang salah | Data pelatihan terlalu sedikit atau tidak mirip masukan nyata |

Anggap tabel ini titik awal. Fitur dan batas dari penyedia berubah, jadi periksa dokumentasi terbaru sebelum Anda memutuskan (lihat Sumber).

## Beri skor untuk proyek Anda sendiri

Pilih 4 sampai 6 kriteria yang penting bagi Anda. Beri tiap kriteria bobot dari 1 sampai 3. Beri skor tiap opsi dari 1 (buruk) sampai 5 (baik). Kalikan, lalu jumlahkan.

Berikut bot dukungan pelanggan hipotetis. Bobot dan skornya adalah asumsi untuk ilustrasi, bukan hasil pengukuran.

| Kriteria | Bobot | Prompting | RAG | Fine-tuning |
| --- | --- | --- | --- | --- |
| Jawaban tetap mutakhir | 3 | 2 | 5 | 1 |
| Harus mengutip sumber | 3 | 2 | 5 | 1 |
| Gaya khas perusahaan konsisten | 2 | 3 | 3 | 5 |
| Usaha penyiapan rendah | 2 | 5 | 3 | 1 |
| Perawatan rendah | 1 | 5 | 3 | 2 |

Total berbobot: prompting = 3 x 2 + 3 x 2 + 2 x 3 + 2 x 5 + 1 x 5 = **33**. RAG = 15 + 15 + 6 + 6 + 3 = **45**. Fine-tuning = 3 + 3 + 10 + 2 + 2 = **20**.

RAG menang di sini karena kemutakhiran dan kutipan punya bobot terbesar. Ubah bobotnya dan jawabannya berubah. Jika bot ini butuh satu gaya bicara yang kaku untuk jutaan balasan dan faktanya statis, fine-tuning akan naik. Intinya bukan siapa pemenangnya. Intinya, pilihan sekarang tertulis dan bisa diperdebatkan.

## Gejala mana yang Anda lihat?

| Yang Anda lihat | Kemungkinan penyebab | Langkah pertama |
| --- | --- | --- |
| Jawaban kabur atau format salah | Permintaan tidak jelas | Prompt yang lebih baik, 2 atau 3 contoh |
| Tidak tahu isi dokumen Anda | Konteks hilang | RAG, atau tempel dokumennya jika muat |
| Fakta sering berubah | Pengetahuan usang | RAG |
| Perlu menunjukkan asal sebuah jawaban | Tidak ada keterlacakan | RAG dengan nama sumber |
| Gaya bicara ketat yang sama pada volume tinggi, prompt terus membesar | Perilaku | Fine-tuning, atau sederhanakan prompt dulu |

## Uji 30 kasus yang bisa Anda jalankan minggu ini

Sebelum langkah yang mahal, ukur dulu. Panduan OpenAI menyarankan set evaluasi berisi 20 pertanyaan atau lebih dengan jawaban benar yang diketahui. Dokumentasi Anthropic menambahkan bahwa evaluasi harus mencerminkan tugas nyata dan memuat kasus tepi.

1. Tulis **30 pertanyaan realistis** dari tiket atau email nyata. Sertakan 5 pertanyaan sulit dan 3 yang jawaban benarnya adalah "saya tidak tahu."
2. Untuk tiap pertanyaan, tulis jawaban yang diharapkan dalam satu baris.
3. Tentukan tiga pemeriksaan, masing-masing bernilai 1 poin: **benar**, **format tepat**, **nada tepat**. Skor maksimum = 90.
4. Sisihkan 10 kasus. Jangan menyetel prompt terhadap kasus itu. Itulah pemeriksaan akhir Anda.
5. Jalankan prompt saat ini. Catat skornya dan, untuk setiap kegagalan, penyebabnya: fakta hilang, format salah, nada salah, detail karangan.
6. Ubah **satu** hal. Jalankan ulang 30 kasus yang sama.

Contoh satu putaran dengan angka rekaan: prompt dasar mendapat benar 18/30, format 21/30, nada 27/30 = 66/90 (73%). Dari 12 jawaban yang salah, 10 karena fakta hilang. Itu masalah konteks, jadi Anda menambahkan pencarian atas dokumen kebijakan. Jalankan ulang menghasilkan benar 27/30, format 21/30, nada 27/30 = 75/90 (83%). Format tidak bergerak, yang menunjukkan bahwa pencarian bukan solusi untuk 9 kegagalan itu. Prompt yang lebih ketat dengan dua contoh adalah langkah murah berikutnya, bukan fine-tuning.

## Kesalahan umum

- **Fine-tuning untuk menambah fakta.** Ia mengajarkan kebiasaan dengan baik dan menangani fakta yang berubah dengan buruk. Gunakan pencarian untuk fakta.
- **Membangun RAG untuk tiga halaman.** Jika teksnya muat di prompt, tempel saja.
- **Tanpa baseline.** Tanpa skor awal Anda tidak bisa tahu apakah suatu perubahan membantu.
- **Menguji pada kasus yang dipakai untuk menyetel.** Sisihkan satu set khusus.
- **Mengubah tiga hal sekaligus.** Anda tidak akan tahu mana yang berhasil.

## Lebih dalam

**Pencarian butuh skornya sendiri.** Jika chunk yang benar tidak pernah sampai ke model, tidak ada prompt yang bisa menyelamatkan Anda. Untuk setiap pertanyaan uji, catat apakah bagian yang benar ada di hasil teratas. Perbaiki pemotongan chunk dan pencarian sebelum menyentuh generatornya.

**Menggabungkan itu hal biasa.** Susunan matang yang umum adalah prompt yang baik, pencarian untuk pengetahuan, dan kadang fine-tuning kecil untuk format atau gaya. Panduan OpenAI menyatakan agar fine-tuning digabung dengan RAG hanya ketika konteks dan perilaku sama-sama perlu dibenahi.

**Kualitas data fine-tuning mengalahkan jumlah.** Contoh pelatihan harus mirip masukan produksi, dan Anda butuh set validasi yang disisihkan. Rencanakan siapa yang akan memperbarui data ketika produk Anda berubah.

**Biaya adalah asumsi, bukan konstanta.** Bandingkan biaya per permintaan (prompt yang lebih panjang akibat pencarian) dengan biaya pelatihan sekali jalan dan aturan hosting dari penyedia Anda. Gunakan halaman harga terbaru dari penyedia Anda, bukan angka dari panduan ini.

**Kapan saran ini tidak berlaku:** Bidang yang kritis bagi keselamatan memerlukan tinjauan ahli bidangnya di luar uji-uji ini. Tugas yang sangat kecil tidak butuh semua ini: tulis prompt-nya lalu luncurkan.

## Pertanyaan yang sering diajukan

### Haruskah saya selalu mulai dengan prompting?
Ya, hampir di semua kasus. Murah, cepat, dan memaksa Anda menentukan arti sukses. Lanjut ke opsi lain hanya jika uji Anda menunjukkan celah yang tidak bisa ditutup prompting.

### Apakah RAG lebih baik daripada fine-tuning?
Keduanya menyelesaikan masalah yang berbeda. RAG menyediakan pengetahuan pada saat pertanyaan diajukan. Fine-tuning membentuk perilaku. Pilih berdasarkan gejala, bukan tren.

### Berapa banyak kasus uji yang cukup?
Dua puluh sampai lima puluh kasus realistis adalah awal yang praktis, seperti di panduan OpenAI. Lebih banyak lebih baik jika Anda punya. Cakup juga kasus sulit dan kasus "saya tidak tahu."

### Bisakah saya melakukan fine-tuning agar model mengenal dokumen saya?
Model bisa menyerap sebagian isinya, tetapi pembaruannya lambat dan Anda tidak bisa menunjuk sumbernya. Untuk dokumen yang berubah, pencarian lebih aman.

### Bagaimana jika uji menunjukkan prompting sudah cukup?
Berhentilah di situ. Opsi termurah yang lolos uji Anda adalah yang tepat.

## Sumber

Terakhir diverifikasi: 2026-12-02.

- [OpenAI: Optimizing LLM accuracy](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
- [Anthropic: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv 2005.11401)](https://arxiv.org/abs/2005.11401)

## Terkait

- [RAG untuk pemula](@guide:rag)
- [Tutorial praktik RAG](@guide:rag-hands-on-tutorial)
- [Panduan prompt engineering](@guide:prompt-engineering-guide)
- [Mengapa AI mengarang jawaban](@guide:hallucination)
- [Jendela konteks dijelaskan](@guide:context)

## Daftar periksa untuk dicetak {#print}

### Urutan yang diikuti

- [ ] Tentukan seperti apa jawaban yang baik.
- [ ] Coba prompting lebih dulu.
- [ ] Tambahkan RAG jika model kekurangan pengetahuan.
- [ ] Pertimbangkan fine-tuning untuk perilaku, gaya, atau format dalam skala besar.

### Evaluasi

- [ ] Saya menulis 20 sampai 50 kasus uji yang realistis.
- [ ] Saya menyertakan kasus sulit dan kasus "saya tidak tahu."
- [ ] Saya menentukan penilaian: benar, format tepat, nada tepat.
- [ ] Saya menyisihkan beberapa kasus sebagai pemeriksaan akhir.
- [ ] Saya mengukur sebelum membuat perubahan apa pun.
- [ ] Saya mengubah satu hal sekali waktu dan menjalankan ulang kasus yang sama.

### Sebelum memilih opsi yang mahal

- [ ] Saya sudah membuktikan bahwa prompting tidak cukup.
- [ ] Saya tahu siapa yang akan merawat dokumen atau data pelatihannya.
- [ ] Saya memeriksa dokumentasi terbaru penyedia untuk dukungan dan batasnya.

Prompt dulu, cari untuk pengetahuan, fine-tuning untuk perilaku, dan biarkan bukti yang menentukan.
