---
id: ai-writing-detectors
title: Keandalan Detektor Tulisan AI: Apa yang Bisa Dibuktikan Sebuah Skor
seo_title: Detektor Tulisan AI: Seberapa Bisa Diandalkan?
description: Detektor tulisan AI memberi perkiraan, bukan bukti. Lihat hasil uji, mengapa positif palsu penting, dan cara adil meninjau teks yang ditandai.
order: 235
category: basics
tags: detektor AI|positif palsu|integritas akademik
tagkeys: ai-detectors|false-positives|academic-integrity
flow: Dapatkan skor>Anggap sebagai petunjuk>Kumpulkan bukti lain>Bicara dengan penulisnya>Putuskan dengan adil
glance: Skor adalah=perkiraan, bukan bukti|Risiko utama=menuduh penulis asli|Bukti lebih baik=draf, sumber, percakapan
anchors: detektor tulisan AI|seberapa akurat detektor AI|positif palsu detektor AI|keandalan deteksi teks AI
sources: OpenAI: AI classifier for indicating AI-written text|https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/;;OpenAI Help: educators and AI-generated content|https://help.openai.com/en/articles/8313351-how-can-educators-respond-to-students-presenting-ai-generated-content-as-their-own;;Weber-Wulff et al.: testing of detection tools|https://arxiv.org/abs/2306.15666;;Liang et al.: GPT detectors and non-native writers|https://arxiv.org/abs/2304.02819;;University of Sydney: responsible AI use for students|https://www.sydney.edu.au/students/exams-assessments/responsible-ai-use.html;;Vanderbilt University: disabling Turnitin's AI detector|https://www.vanderbilt.edu/brightspace/2023/08/16/guidance-on-ai-detection-and-why-were-disabling-turnitins-ai-detector/
related: ai-essay-rules, hallucination, spot-ai-images, safety
level: Pemula
value: Kalkulator base rate yang bisa dijalankan untuk menunjukkan berapa banyak tanda yang mengenai penulis asli pada asumsi tingkat kesalahan tertentu, ditambah daftar periksa untuk peninjauan yang adil.
format: explainer-deep
opening: number-from-a-source
date: 2027-03-04
publish_at: 2027-03-04T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

26% dan 9%. Itulah angka yang dipublikasikan OpenAI untuk pengklasifikasi buatannya sendiri pada satu set uji berbahasa Inggris. Alat itu melabeli 26% teks buatan AI sebagai "kemungkinan ditulis AI", dan memberikan label yang sama kepada 9% teks buatan manusia. OpenAI menarik alat tersebut pada 20 Juli 2023 dengan alasan tingkat akurasinya rendah.

Itu satu alat lama, jadi angkanya tidak menggambarkan semua produk saat ini. Pelajarannya tetap berlaku: **detektor tulisan AI** mengembalikan tebakan tentang sebuah teks. Ia tidak mengamati siapa yang menulisnya. Pakai skor sebagai alasan untuk memeriksa lebih jauh, jangan pernah sebagai buktinya.

## Apa yang bisa dan tidak bisa diketahui detektor

Detektor membaca teks yang sudah jadi dan membandingkan polanya dengan pola yang dipelajarinya dari contoh. Ia tidak hadir saat teks itu ditulis. Ia tidak bisa melihat draf, catatan, atau penulisnya.

| Sebuah hasil mungkin mengisyaratkan | Sebuah hasil tidak menunjukkan |
|---|---|
| Susunan katanya mirip teks yang dianggap alat itu buatan mesin | Siapa yang mengetik kata-kata tersebut |
| Bagian ini mungkin layak dilihat sekali lagi | Bahwa ada aturan yang dilanggar |
| Perkiraan alat untuk versi teks ini | Apakah bantuan AI diizinkan untuk tugas ini |
| Tidak ada yang pasti saat skornya rendah | Bahwa seorang manusia yang menulisnya |

Dua baris terakhir mudah terlupakan. Seorang siswa mungkin memakai alat yang diizinkan dan sudah menyatakannya. Skor rendah juga bukan sertifikat.

## Temuan uji yang dipublikasikan

- **Uji banyak alat.** Weber-Wulff dan rekan menguji 12 alat publik dan dua sistem komersial pada teks era ChatGPT. Mereka menyimpulkan bahwa alat-alat itu "neither accurate nor reliable" (tidak akurat dan tidak andal), serta cenderung melabeli teks sebagai tulisan manusia.
- **Penulis non-penutur asli.** Liang dan rekan menguji beberapa detektor yang banyak dipakai. Tulisan penutur bahasa Inggris non-asli secara konsisten salah diklasifikasikan sebagai buatan AI, sementara tulisan penutur asli dikenali dengan akurat. Para penulis mengimbau kehati-hatian dalam konteks penilaian atau pendidikan.
- **Pembuat ChatGPT.** Sebuah artikel bantuan OpenAI untuk pendidik menyatakan bahwa riset mereka tidak menunjukkan detektor cukup andal untuk mengambil keputusan tentang siswa. Artikel itu juga memperingatkan bahwa tulisan manusia kadang ditandai sebagai buatan AI.
- **Input pendek dan tidak biasa.** OpenAI melaporkan bahwa pengklasifikasinya tidak andal pada teks pendek, lebih buruk di luar bahasa Inggris, dan tidak andal pada kode.

Studi-studi ini berasal dari tahun 2023. Alat dan model sudah berubah sejak itu, ke dua arah. Perlakukan hasilnya sebagai bukti adanya jenis kegagalan yang dikenal, bukan sebagai peringkat terkini. Untuk alat apa pun yang Anda pertimbangkan, tanyakan pada bahasa, panjang teks, dan kelompok penulis mana klaim akurasinya diuji.

## Mengapa tingkat kesalahan kecil tetap merugikan orang

Ada dua angka yang penting. **Tingkat positif palsu** adalah porsi teks manusia yang ditandai. **Tingkat deteksi** adalah porsi teks AI yang ditandai. Tidak satu pun dari keduanya memberi tahu peluang bahwa teks tertentu yang ditandai benar-benar ditulis AI. Itu juga bergantung pada seberapa umum teks AI di dalam tumpukan tersebut.

Vanderbilt University mengemukakan hal ini ketika mematikan detektor AI milik Turnitin pada 2023. Universitas itu mencatat bahwa Turnitin mengklaim tingkat positif palsu 1%. Jika diterapkan pada 75.000 makalah yang diserahkan di universitas tersebut pada 2022, tingkat itu bisa berarti sekitar 750 makalah salah dilabeli.

Anda bisa mencoba asumsi sendiri dengan skrip pendek ini. Semua inputnya dikarang untuk ilustrasi. Tidak satu pun mengukur produk apa pun.

```python
def review(total, ai_share, detection_rate, false_positive_rate):
    ai = total * ai_share
    human = total - ai
    true_flags = ai * detection_rate
    false_flags = human * false_positive_rate
    flagged = true_flags + false_flags
    wrong_share = false_flags / flagged if flagged else 0.0
    return round(flagged), round(false_flags), wrong_share

# Assumed values only, not measurements of a real tool
for ai_share in (0.50, 0.10, 0.02):
    flagged, wrong, share = review(1000, ai_share, 0.80, 0.02)
    print(f"AI share {ai_share:>4.0%}: {flagged:>3} flagged, "
          f"{wrong:>2} are human ({share:.0%} of flags)")
```

Output-nya:

```text
AI share  50%: 410 flagged, 10 are human (2% of flags)
AI share  10%:  98 flagged, 18 are human (18% of flags)
AI share   2%:  36 flagged, 20 are human (55% of flags)
```

Alatnya identik pada ketiga baris. Yang berubah hanya porsi teks AI. Pada baris terakhir, lebih dari separuh penulis yang ditandai tidak melakukan hal semacam itu. Dalam kehidupan nyata Anda jarang mengetahui porsi tersebut, sehingga Anda tidak bisa menghitung peluang untuk satu orang.

## Cara adil menangani sebuah tanda

Bagi guru, editor, dan manajer, sebuah tanda seharusnya memulai proses, bukan mengakhirinya.

1. Catat alatnya, tanggal, teks yang diperiksa, dan bunyi persis hasilnya.
2. Periksa aturan yang berlaku. Apakah bantuan AI dilarang, dibatasi, atau diizinkan dengan pernyataan?
3. Buka sumber yang dikutip. Referensi karangan adalah hal yang bisa Anda verifikasi langsung. Lihat [mengapa AI suka mengarang](@guide:hallucination).
4. Minta draf, catatan, atau riwayat versi, sambil mengingat bahwa tidak semua orang menyimpannya.
5. Bicarakan argumennya dengan penulis dan bagaimana ia menyusunnya. Beri kesempatan menanggapi sebelum ada keputusan apa pun.
6. Ikuti prosedur yang dipublikasikan, termasuk banding. Jangan menyandarkan temuan pada skor saja.

Halaman mahasiswa University of Sydney menyatakan bahwa skor detektor bukan satu-satunya bukti yang dipakai dalam kasus integritas mereka. Institusi lain punya prosedur sendiri, jadi bacalah prosedur di tempat Anda.

Pikirkan juga soal privasi. Menempelkan karya orang lain ke situs pihak ketiga berarti mengirimkannya ke perusahaan tersebut. Vanderbilt mencantumkan ketidakjelasan penanganan data sebagai salah satu kekhawatirannya. Periksa dulu alat yang disetujui institusi Anda dan [checklist privasi AI](@guide:ai-privacy-checklist).

## Jika tulisan Anda sendiri yang ditandai

Jangan panik, dan jangan mengarang apa pun. Tanyakan alat apa yang dipakai, apa bunyi hasilnya, dan bukti lain apa yang ada. Kumpulkan draf, catatan, sumber, dan riwayat berkas Anda. Jelaskan alur pikir Anda secara lisan. Jika Anda memakai AI dengan cara apa pun, katakan persis bagaimana.

Jangan memasukkan teks Anda ke detektor demi detektor lalu menulis ulang sampai skornya turun. Itu mengubah bukti dan tidak mengajarkan apa pun tentang kepengarangan. Untuk tugas berikutnya, pelajari aturan mata kuliah Anda dan simpan catatan, seperti dalam [cara pakai AI untuk esai sesuai aturan sekolah](@guide:ai-essay-rules).

## Lebih dalam

**Akurasi bukan satu angka.** Sebuah alat bisa disetel agar lebih jarang menandai. Hasilnya, lebih sedikit penulis asli yang dituduh dan lebih banyak teks AI yang lolos. Vendor yang hanya mengutip satu sisi baru menceritakan setengah kisah.

**Kepengarangan campuran.** Banyak teks sebagian buatan manusia dan sebagian buatan alat: saran tata bahasa di sini, kalimat terjemahan di sana. Pertanyaan "Apakah ini ditulis AI?" mungkin tidak punya jawaban ya atau tidak. Kebijakan yang jelas tentang bantuan yang diizinkan lebih berguna daripada vonis atas gaya tulisan.

**Desain asesmen.** Draf bertahap, tanya jawab lisan singkat sebagai tindak lanjut, dan pertanyaan yang terikat pada kegiatan kelas memberi bukti langsung tentang pembelajaran. Siswa bisa diberi tahu hal-hal ini sejak awal.

**Chatbot sebagai hakim.** Bertanya kepada ChatGPT apakah ia yang menulis suatu paragraf bukanlah pengujian. OpenAI menyatakan jawaban semacam itu tidak punya dasar yang andal dan bisa saja dikarang.

**Gambar adalah masalah terpisah.** Detektor teks tidak mengatakan apa pun tentang foto atau gambar. Lihat [cara mengetahui apakah gambar dibuat AI](@guide:spot-ai-images). Untuk kebiasaan sehari-hari, baca [memakai AI dengan aman](@guide:safety), dan untuk bantuan belajar, [alat AI untuk pelajar](@guide:ai-tools-for-students).

## Pertanyaan yang sering diajukan

### Bisakah detektor AI membuktikan bahwa seseorang memakai AI?

Tidak. Ia memperkirakan hanya dari teksnya. Pembuktian atau temuan yang adil memerlukan bukti lain, seperti penjelasan orang itu sendiri, draf, atau kesalahan yang bisa dicek, di bawah prosedur yang dipublikasikan.

### Mengapa tulisan saya sendiri ditandai?

Biasanya Anda tidak bisa mengetahuinya, karena banyak alat tidak menjelaskan hasilnya. Riset yang dipublikasikan menemukan bahwa tulisan bahasa Inggris non-penutur asli lebih sering salah diklasifikasikan. OpenAI juga menyebut tulisan yang berpola baku atau sangat ringkas sebagai faktor yang mungkin.

### Apakah detektor berbayar lebih akurat daripada yang gratis?

Harga saja tidak memberi tahu Anda. Studi banyak alat tahun 2023 menyertakan dua sistem komersial dan tetap sampai pada kesimpulan umum yang kritis. Mintalah pengujian independen pada teks seperti milik Anda.

### Apakah detektor berfungsi untuk bahasa Vietnam atau bahasa lain?

Jangan berasumsi begitu. OpenAI melaporkan kinerja yang lebih lemah di luar bahasa Inggris untuk pengklasifikasinya sendiri. Untuk alat lain, carilah pengujian dalam bahasa Anda sebelum mengandalkannya.
