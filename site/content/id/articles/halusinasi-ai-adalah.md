---
id: hallucination
title: Halusinasi AI: 7 Kesalahan yang Sering Terjadi
description: Apa itu halusinasi AI, mengapa terjadi, di mana risikonya tertinggi, dan kebiasaan yang membantu Anda mendeteksi serta mengurangi jawaban karangan.
date: 2026-11-27
order: 10
resource: hallucination
related: rag, prompts, tokens
sources: Survey of Hallucination in Natural Language Generation (Ji et al.)|https://arxiv.org/abs/2202.03629;;Calibrated Language Models Must Hallucinate (Kalai and Vempala)|https://arxiv.org/abs/2311.14648;;Reduce hallucinations (Anthropic docs)|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
seo_title: Halusinasi AI: 7 Kesalahan yang Sering Terjadi
value: Tabel keputusan berdasarkan taruhan, skrip verifikasi kutipan, dan set uji 10 pertanyaan yang mengubah nasihat soal halusinasi menjadi rutinitas yang bisa Anda jalankan hari ini.
verified: 2026-12-02
format: mistakes
opening: generic-you-situation
---

Anda meminta asisten AI menyebutkan sumber untuk bahan skripsi, laporan kantor, atau artikel blog, lalu ia memberi sitasi yang rapi lengkap dengan nama penulis, jurnal, dan tahun terbit. Anda mencarinya di Google Scholar dan makalah itu tidak ada. Itulah **halusinasi**: keluaran yang terdengar fasih dan meyakinkan, tetapi salah, tidak berdasar, atau dikarang. Peneliti sudah lama mempelajarinya, misalnya dalam [survei halusinasi pada pembangkitan bahasa alami](https://arxiv.org/abs/2202.03629). Model tidak berniat menipu; ia hanya menghasilkan teks yang tampak benar.

Halusinasi punya pola, dan kekeliruan orang dalam menghadapinya pun berpola. Berikut tujuh kesalahan yang berulang kali terjadi. Untuk tiap kesalahan, kami uraikan apa yang terjadi, mengapa, dan cara memperbaikinya.

## Kesalahan soal "yang tampak benar" (1-3)

### Kesalahan 1: Menganggap fasih berarti benar

**Yang terjadi:** paragraf yang mulus dan percaya diri disalin ke laporan tanpa dicek.

**Mengapa:** model bahasa dilatih untuk memprediksi teks lanjutan yang masuk akal. Tugas intinya menghasilkan teks yang **masuk akal**, bukan memeriksa mana yang **benar**, dan nadanya sama yakinnya untuk fakta yang ia kuasai maupun yang hanya samar-samar ia ingat. Pengetahuannya juga terkompresi, bukan tersimpan rapi seperti basis data, sehingga detail yang jarang muncul bisa buram atau hilang, dan ada batas tanggal pengetahuan.

**Perbaikan:** anggap setiap keluaran sebagai draf yang harus diverifikasi. Mulailah dari klaim yang paling mudah dipalsukan: nama, angka, tanggal, kutipan, dan tautan.

### Kesalahan 2: Memercayai sitasi karena bentuknya mirip sitasi

**Yang terjadi:** Anda mempertahankan sebuah rujukan karena ada nama penulis, nama jurnal, dan format DOI yang tampak wajar.

**Mengapa:** *format* sitasi mudah ditiru tanpa ada makalah sungguhan di baliknya. Saat model tidak punya informasinya, celahnya diisi sesuatu yang cocok dengan pola jawaban.

**Perbaikan:** cari judul dan penulisnya di perpustakaan, basis data jurnal, atau situs penerbit. Kalau tidak kete Anda, anggap tidak nyata. Buka setiap tautan dan baca bagian yang katanya mendukung klaim.

### Kesalahan 3: Mengajukan pertanyaan yang menggiring

**Yang terjadi:** Anda bertanya "Apa isi laporan tahun 2019 oleh X tentang Y?" dan mendapat ringkasan rinci dari laporan yang tidak pernah ada.

**Mengapa:** pertanyaannya sudah mengandaikan laporan itu ada, sehingga model membangun di atas premis tersebut alih-alih menantangnya.

**Perbaikan:** tanyakan secara netral ("Apakah ada laporan 2019 oleh X tentang Y?") dan beri izin untuk menolak: "Kalau Anda tidak yakin, katakan. Jangan mengarang sumber."

## Kesalahan soal tindak lanjut dan sumber (4-5)

### Kesalahan 4: Mengandalkan "Anda yakin?"

**Yang terjadi:** Anda membantah, lalu model meminta maaf dan mengubah jawaban yang sebenarnya benar, atau malah membela jawaban yang salah.

**Mengapa:** jawaban kedua hanyalah pembangkitan teks masuk akal yang lain, bukan audit atas jawaban pertama.

**Perbaikan:** tanyakan dasarnya: "Kutip kalimat di teks yang mendukung ini." Atau ajukan ulang dengan cara berbeda. Kalau jawabannya berubah-ubah antarpercobaan, anggap tidak pasti. Lebih baik lagi, cocokkan dengan sumber independen.

### Kesalahan 5: Tidak memberi model teks sumbernya

**Yang terjadi:** Anda bertanya tentang sebuah dokumen hanya dari ingatan model, lalu menerima ringkasan percaya diri yang memuat hal yang tidak ada di dokumen itu.

**Mengapa:** tanpa bahan untuk bersandar, model jatuh kembali ke pola umum.

**Perbaikan:** berikan teksnya dan minta model menjawab hanya dari situ:

```
Jawab hanya berdasarkan teks di antara tag <dokumen>.
Jika jawabannya tidak ada di teks, tulis "Tidak ditemukan di dokumen."
Kutip kalimat yang Anda pakai.

<dokumen>
...tempel teks di sini...
</dokumen>
```

Kalau sumbernya terlalu besar untuk ditempel, [retrieval-augmented generation](@guide:rag) mengambil bagian yang relevan secara otomatis. Untuk tempelan panjang, ingat batas [jendela konteks](@guide:context) dan bahwa masukan yang sangat panjang bisa dipakai tidak merata. Permintaan yang kabur juga mengundang isian asal, jadi persempit tugasnya seperti dibahas di [panduan menulis prompt](@guide:prompts).

## Kesalahan soal seberapa banyak yang dicek (6-7)

### Kesalahan 6: Mengira pencarian web membuatnya aman

**Yang terjadi:** asisten menampilkan sumber, lalu Anda berhenti memeriksa.

**Mengapa:** asisten dengan pencarian web bisa salah membaca halaman, meringkas berlebihan, atau mengutip sumber yang tidak mendukung klaimnya.

**Perbaikan:** buka sumbernya dan baca bagian yang relevan. Pilih jawaban yang menampilkan sumber, dan sesuaikan usaha pengecekan dengan taruhannya:

| Situasi | Rutinitas minimum | Konsekuensi |
| --- | --- | --- |
| Curah gagasan, menulis ulang teks Anda sendiri | Baca sekilas | Cepat, perlindungan rendah |
| Fakta untuk catatan internal | Buka setiap sumber, cek angka secara acak | Beberapa menit per halaman |
| Jawaban tentang dokumen panjang | Prompt kutip-dulu plus pengecekan string (di bawah) | Prompt lebih panjang, lebih banyak [token](@guide:tokens) |
| Terbit, hukum, medis, keuangan | Sumber primer plus manusia berkualifikasi | Paling lambat, satu-satunya yang aman |

### Kesalahan 7: Hanya memeriksa klaim pertama

**Yang terjadi:** kalimat pembuka ternyata benar, sehingga sepuluh kalimat berikutnya lolos tanpa dicek.

**Mengapa:** pada jawaban panjang dan bertahap, kekeliruan kecil di awal terbawa ke belakang, dan angka, statistik, serta detail langka adalah tempat nilai yang masuk akal tetapi salah paling sering bersembunyi.

**Perbaikan:** pakai alur sederhana. Tandai semua klaim yang bisa dicek, beri status **sudah dicek**, **belum dicek**, atau **dibuang**, verifikasi ke sumber primer, ganti yang tidak bisa diverifikasi dengan kalimat yang lebih berhati-hati atau hapus, dan simpan catatan sumbernya.

## Pembahasan lebih dalam: batas bawahnya bukan nol

Hasil teoretis dari [Kalai dan Vempala](https://arxiv.org/abs/2311.14648) berargumen bahwa model bahasa yang terkalibrasi secara statistik harus berhalusinasi pada fakta "sembarang" yang tidak bisa diturunkan dari data latihnya, dengan laju kira-kira setara seberapa sering fakta itu hanya muncul sekali dalam pelatihan. Singkatnya: **fakta sekali-muncul (tanggal pendirian perusahaan kecil, nomor halaman makalah minor) adalah tempat tebakan sudah melekat.** Jadikan ini alasan untuk berhati-hati, bukan pengukuran atas produk tertentu.

[Panduan mengurangi halusinasi dari Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) mencantumkan langkah inti yang sama: izinkan "saya tidak tahu", ambil kutipan kata demi kata lebih dulu, dan buat setiap klaim merujuk pada sebuah kutipan. Dokumen itu menyatakan langkah ini mengurangi halusinasi tetapi tidak menghilangkannya. [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) memasukkan misinformasi sebagai kategori risiko tersendiri, dan untuk kebiasaan aman di luar urusan fakta, lihat [panduan menggunakan AI dengan aman](@guide:safety).

### Verifikasi kutipannya, bukan kesannya

Model bisa mengarang "kutipan". Skrip kecil ini (Python biasa, tanpa pustaka) menandai kutipan yang tidak ada di teks Anda:

```python
# Placeholder: ganti document.txt dan daftar quotes.
document = open("document.txt", encoding="utf-8").read()
norm = lambda t: " ".join(t.split()).lower()   # abaikan spasi dan huruf besar/kecil

quotes = [
    "tempel kutipan 1 dari jawaban AI",
    "tempel kutipan 2 dari jawaban AI",
]
for q in quotes:
    status = "DITEMUKAN" if norm(q) in norm(document) else "TIDAK DITEMUKAN - anggap karangan"
    print(f"{status}: {q[:60]}")
```

### Set uji 10 pertanyaan untuk bidang Anda sendiri

Tulis sepuluh pertanyaan yang jawabannya sudah Anda ketahui: empat fakta umum, tiga fakta langka, dua dengan premis palsu (laporan yang sebenarnya tidak ada), dan satu yang meminta sitasi. Jalankan di asisten yang Anda pakai, catat jumlah benar, salah, dan "mengaku tidak tahu", lalu ulangi setelah model berganti. Ini pengukuran Anda sendiri, jadi Anda tidak perlu skor dari orang lain.

**Kapan ini tidak berlaku:** untuk tulisan kreatif, fiksi, atau curah gagasan, konten "karangan" justru tujuannya dan verifikasi tidak ada artinya. Untuk tugas yang punya pemeriksa deterministik (kode dengan tes, hitungan yang bisa diulang), jalankan pemeriksa itu, bukan rutinitas manual.

Ingin versi cetak? Unduh [daftar periksa cek fakta AI](@res:hallucination) gratis di bawah ini.

## Poin penting

- Halusinasi adalah keluaran yang fasih dan meyakinkan tetapi salah atau tidak berdasar.
- Model memprediksi teks yang masuk akal, sehingga bisa mengisi celah dengan detail karangan.
- Risiko naik untuk fakta langka, angka, sitasi, dan peristiwa terbaru.
- Periksa hal-hal spesifik, buka sumber, dan silangkan klaim yang penting.
- Kurangi risiko dengan memberi teks sumber, mengizinkan "saya tidak tahu", mempersempit tugas, dan memverifikasi sebanding dengan taruhannya.

## Sumber

**Terakhir diverifikasi: 2026-12-02.**

- [Survey of Hallucination in Natural Language Generation, Ji dkk.](https://arxiv.org/abs/2202.03629)
- [Calibrated Language Models Must Hallucinate, Kalai dan Vempala](https://arxiv.org/abs/2311.14648)
- [Reduce hallucinations, dokumentasi Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [OWASP Top 10 for LLM Applications (LLM09 Misinformation)](https://genai.owasp.org/llm-top-10/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Pertanyaan yang sering diajukan

### Apakah halusinasi berarti AI berbohong?

Tidak. Berbohong membutuhkan niat. Model menghasilkan teks yang cocok dengan pola, dan kadang teks itu salah. Dampaknya bagi Anda mirip, jadi verifikasi tetap penting.

### Apakah model yang lebih baru akan berhenti berhalusinasi sepenuhnya?

Penyedia terus berusaha menguranginya, tetapi tidak bijak mengira halusinasi sudah hilang. Anggap model apa pun mampu salah, dan cek dokumentasi terbarunya untuk batasan yang diketahui.

### Apakah bertanya "Anda yakin?" memperbaiki jawaban yang salah?

Tidak andal. Model bisa mengubah jawaban yang benar atau membela yang salah. Lebih baik minta ia mengutip bagian di teks sumber Anda, atau cek klaimnya dengan sumber independen.

### Apakah pencarian web cukup untuk menghindari halusinasi?

Membantu, tetapi bukan jaminan. Asisten bisa salah membaca halaman atau mengutip sumber yang tidak mendukung klaim. Buka sumbernya dan baca bagian yang relevan.

### Bisakah saya memercayai AI untuk meringkas dokumen saya sendiri?

Ringkasan dari teks yang Anda berikan umumnya berisiko lebih rendah daripada menjawab dari ingatan, tetapi kesalahan tetap bisa terjadi, seperti nuansa yang hilang atau detail yang ditambahkan. Cocokkan poin-poin kunci dengan aslinya.
