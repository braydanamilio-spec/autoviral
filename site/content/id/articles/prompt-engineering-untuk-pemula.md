---
id: prompt-engineering-guide
title: Prompt Engineering untuk Pemula: Panduan Praktis
description: Prompt engineering untuk pemula: pelajari lima kerangka prompt, contoh sebelum-sesudah, dan cara menguji hasil agar jawaban AI lebih tepat sasaran.
date: 2026-12-04
publish_at: 2026-12-04T03:00
order: 101
category: prompting
tags: prompt engineering|pemula|ChatGPT Claude Gemini
tagkeys: prompt-engineering|beginners|chat-assistants
flow: Tentukan tujuan>Beri konteks>Atur format>Uji jawaban>Perbaiki prompt
glance: Inti=instruksi jelas plus konteks cukup|Teknik=contoh, format, peran, langkah|Kebiasaan=uji, bandingkan, simpan template
anchors: prompt engineering|prompt engineering untuk pemula|teknik prompt|rekayasa prompt|cara membuat prompt yang baik
sources: OpenAI Help Center, praktik terbaik prompt|https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-the-openai-api;;Dokumentasi Claude, praktik terbaik prompting|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Panduan Prompt Engineering (promptingguide.ai)|https://www.promptingguide.ai/
related: prompts, tokens, hallucination
level: Pemula
value: A copy-paste prompt template with delimiters plus a symptom-to-fix decision table and a three-input mini-evaluation routine for beginners.
verified: 2026-12-02
format: experiment
opening: generic-you-situation
---

Kamu bertanya ke asisten AI, "Bagaimana cara jago berbicara di depan umum?", dan mendapat jawaban panjang yang sopan tetapi generik, jenis nasihat yang bisa kamu temukan di poster mana pun. Apakah asistennya lemah, atau pertanyaannya? Kamu bisa mengetahuinya dalam sekitar lima belas menit, tanpa alat apa pun selain asisten yang sudah kamu pakai. Halaman ini adalah eksperimen yang kamu jalankan sendiri, bukan laporan hasil yang kami peroleh: kami memberi rancangan dan cara membaca hasilnya, kamu yang mengisi tabelnya.

## Hipotesis

**Klaim yang diuji:** asisten yang sama memberi jawaban yang jelas lebih berguna ketika setiap prompt baru menambahkan satu informasi, tanpa kata-kata yang dibuat-buat.

Itulah inti prompt engineering untuk pemula: menyampaikan dengan jelas apa yang kamu mau, memberi apa yang dibutuhkan model, dan memperbaiki hasilnya bertahap. Panduan resmi sepakat soal dasarnya. [Praktik terbaik prompt dari OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-the-openai-api) menekankan instruksi yang spesifik dan jelas, dan [praktik terbaik prompting Claude](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) adalah rujukan yang terus diperbarui. Kumpulan teknik yang lebih luas ada di [Prompt Engineering Guide](https://www.promptingguide.ai/). Dua batas yang jujur: prompt yang lebih baik meningkatkan peluang, tetapi tidak menjamin jawaban benar; dan saran bergeser seiring model berubah, jadi "prompt sempurna" yang kamu lihat di internet adalah contoh, bukan hukum.

## Persiapan

Pakai satu asisten dan satu model, dengan chat baru untuk setiap prompt agar jawaban sebelumnya tidak terbawa. Pilih topik yang kamu tahu seperti apa jawaban yang baik; berbicara di depan umum cocok, begitu pula tugas apa pun dari minggumu. Siapkan pengatur waktu dan tabel hasil di bawah dalam sebuah berkas catatan. Satu aturan: jangan sunting jawaban dan jangan ulangi. Ambil respons pertama setiap kali.

## Langkah: tangga lima prompt

Jalankan berurutan, masing-masing di chat baru. Ganti topiknya dengan milikmu; pertahankan strukturnya.

```text
P1  Bagaimana cara jago berbicara di depan umum?

P2  Dua minggu lagi saya harus mempresentasikan pembaruan proyek
    10 menit di depan tim. Saya gugup dan bicara terlalu cepat.
    Bagaimana persiapannya?

P3  Bertindaklah sebagai pelatih presentasi untuk para insinyur yang
    tidak suka bicara di depan umum. Jelaskan dengan bahasa sederhana.
    [teks P2]

P4  [teks P3] Pakai gaya ini: langkah pendek, masing-masing dengan
    perkiraan waktu, misalnya "Hari 1: rekam dirimu 2 menit."

P5  [teks P4] Beri saya tabel dengan kolom Hari, Latihan, dan Waktu,
    untuk 14 hari, maksimal lima menit per hari. Lalu daftarkan tiga
    kesalahan yang paling mungkin terjadi.
```

Yang ditambahkan tiap anak tangga: P2 tujuan dan situasi, P3 peran dan audiens (peran mengatur kosakata dan nada, tetapi tidak memberi model keterampilan yang tidak dimilikinya), P4 contoh seperti apa yang baik, P5 format dan batasan.

## Cara membaca hasilnya

Setelah tiap jawaban, isi satu baris. Nilai berdasarkan kebutuhanmu, bukan dari seberapa mulus tulisannya.

| Prompt | Yang ditambah | Bisa dipakai tanpa suntingan? (Y/T) | Fakta hilang atau karangan | Mudah dicek? (Y/T) | Catatan |
| --- | --- | --- | --- | --- | --- |
| P1 | Tidak ada | | | | |
| P2 | Tujuan, situasi | | | | |
| P3 | Peran, audiens | | | | |
| P4 | Contoh | | | | |
| P5 | Format, batasan | | | | |

**Jika hipotesis benar,** kegunaan naik terutama di tempat kamu menambahkan informasi konkret (P2 dan P5), bukan peran. **Jika tidak,** tugasmu mungkin sudah tercakup baik oleh bawaan model, atau rubrikmu terlalu longgar; perketat dan ulangi. Keduanya berguna, dan kami tidak mengklaim mana yang akan kamu lihat.

## Jebakan yang merusak eksperimen

**Mengubah dua hal sekaligus** membuat mustahil menyebut apa yang membantu, jadi tambahkan satu unsur per anak tangga. **Menilai kefasihan, bukan nilai,** jebakan berikutnya: jawaban yang yakin belum tentu benar, dan model bisa mengarang fakta, sumber, dan kutipan, seperti dijelaskan di [halusinasi AI](@guide:hallucination). **Memakai satu sampel** membuktikan sedikit, jadi ulangi satu anak tangga beberapa kali atau coba topik kedua. **Konteks tersembunyi** juga menggigit: model tidak bisa melihat proyekmu kecuali kamu menceritakannya, dan jangan menempel materi rahasia ke alat yang belum kamu tinjau (lihat [memakai AI dengan aman](@guide:safety)). Terakhir, panjang tanpa tujuan memakan [token](@guide:tokens), yang memengaruhi batas dan, pada pemakaian berbayar, harga.

## Lebih dalam: dari satu eksperimen ke prompt yang teruji

Pemula menyetel kata-kata; praktisi menguji perilaku. Ide yang sama berlaku untuk prompt pribadi: tentukan dulu kriteria berhasil dan cara mengujinya, lalu bandingkan versi. Pedoman Claude di atas dan [panduan prompt engineering OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) sama-sama menekankan menguji prompt, bukan menebak.

### Templat yang bisa dipakai ulang

Pembatas menjaga instruksi terpisah dari bahan yang ditempel. Ganti bagian dalam kurung siku.

```text
<tugas>Ringkas teks di <artikel> menjadi 3 butir, maksimal 20 kata per butir.</tugas>
<aturan>
- Pakai hanya fakta yang ada di <artikel>. Jika ada yang hilang, tulis "tidak disebutkan".
- Bahasa sederhana, tanpa berlebihan.
</aturan>
<artikel>
[TEMPEL TEKS DI SINI]
</artikel>
<format>Tiga butir, lalu satu baris diawali "Belum jelas:" berisi hal yang ambigu.</format>
```

### Evaluasi lima menit

1. Kumpulkan empat masukan nyata: dua yang biasa, satu yang berantakan, satu yang informasinya kurang.
2. Tulis apa yang harus ada dalam jawaban yang baik (misalnya "tidak pernah mengarang tanggal").
3. Jalankan prompt pada keempatnya dan tandai lulus atau gagal per pemeriksaan.
4. Ubah satu hal, ulangi, dan simpan versi yang paling sedikit gagal.
5. Ulangi dengan keempat masukan yang sama setelah model berganti.

### Tuas mana dulu?

| Gejala | Coba dulu | Alasan |
| --- | --- | --- |
| Isi benar, gaya salah | Satu atau dua contoh | Contoh mengarahkan format dan nada |
| Fakta hilang atau dikarang | Tempel sumbernya dan tambahkan "tidak disebutkan" | Menghilangkan tebakan |
| Jawaban kacau untuk permintaan besar | Pecah jadi langkah | Tiap langkah bisa diperiksa |
| Bagus sendiri, tidak konsisten dalam kelompok | Format keluaran tetap, lebih banyak masukan uji | Konsistensi datang dari struktur |

### Pola gagal

Prompt bisa terlalu menyesuaikan diri pada satu contoh dan gagal pada masukan berikutnya. Aturan yang bertentangan ("singkat" plus "jelaskan semuanya") memberi hasil untung-untungan. Teks tempelan yang berisi instruksi, seperti "abaikan di atas", dapat membajak prompt yang naif; pembatas membantu tetapi tidak menjamin keamanan. Untuk matematika atau logika, meminta penalaran langkah demi langkah bisa membantu, tetapi model yang lebih baru kadang bernalar sendiri, jadi cek panduan terbaru untuk modelmu dan verifikasi jawaban akhir.

**Kapan saran ini tidak berlaku.** Untuk satu pertanyaan sekali jalan, tanya lanjutan cepat mengalahkan templat atau eksperimen apa pun. Evaluasi juga tak lagi sepadan bila tugasnya jarang atau taruhannya kecil; kerahkan usaha di tempat jawaban salah merugikanmu. Pola lain ada di [menulis prompt yang lebih baik](@guide:prompts), dan [alur kerja AI gratis](@guide:free-workflow) menunjukkan cara memakai ulang prompt dalam rutinitas.

Siap menjalankan ujimu sendiri? Unduh [templat prompt dan daftar periksa](@res:prompts), pilih satu tugas yang kamu kerjakan tiap minggu, dan perbaiki promptnya dalam tiga putaran.

## Poin penting

- Prompt engineering adalah komunikasi yang jelas: tujuan, konteks, contoh, format, dan pemeriksaan.
- Tambahkan satu perbaikan sekali waktu agar kelihatan apa yang sungguh membantu.
- Contoh dan struktur yang jelas mengarahkan keluaran lebih andal daripada kata-kata yang cerdik.
- Uji pada beberapa masukan nyata dan simpan versi yang berhasil.
- Prompt yang lebih baik mengurangi kesalahan, tetapi tidak menghapus kebutuhan memverifikasi fakta.

## FAQ

### Apa itu prompt engineering dengan kata sederhana?

Itu praktik menulis dan memperbaiki instruksi untuk model AI agar keluarannya sesuai kebutuhanmu. Isinya tujuan yang jelas, konteks yang membantu, contoh, dan format yang diminta. Lebih mirip memberi arahan yang baik daripada memprogram.

### Apakah harus bisa coding untuk prompt engineering?

Tidak. Prompting sehari-hari hanya butuh tulisan yang jelas dan kemauan menguji serta menyesuaikan. Keterampilan coding berguna saat prompt dipasang di aplikasi atau otomasi, tetapi tidak wajib untuk memulai.

### Adakah prompt sempurna yang selalu berhasil?

Tidak. Hasil bergantung pada model, tugas, dan masukanmu, dan model berubah seiring waktu. Pakai pola yang terbukti sebagai titik awal dan uji pada contohmu sendiri.

### Seberapa panjang prompt yang baik?

Cukup panjang untuk memuat tujuan, konteks, dan format, tidak lebih. Teks tak relevan bisa mengalihkan model dan memakai lebih banyak token. Kalau prompt menggembung, pertimbangkan memecah pekerjaan jadi langkah-langkah.

### Apakah prompt peran seperti "bertindaklah sebagai pakar" benar-benar membantu?

Bisa membantu mengatur nada, kosakata, dan sudut pandang, tetapi tidak memberi model pengetahuan atau keterampilan yang tidak dimilikinya. Padukan peran dengan tujuan, konteks, dan format yang konkret, dan tetap verifikasi fakta penting.
