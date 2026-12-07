---
id: ai-resume-builder
title: Membuat CV dengan AI: 7 Kesalahan yang Membuat CV Tidak Jujur
description: Pakai AI pembuat CV secara jujur: tulis ulang CV agar dipahami perekrut maupun perangkat lunak penyaring, tanpa keterampilan atau fakta karangan.
date: 2026-12-17
publish_at: 2026-12-17T03:00
order: 107
category: workflows
tags: AI pembuat CV|cari kerja|menulis CV
tagkeys: resume-builder|job-search|cv-writing
flow: Kumpulkan fakta>Tempel lowongan>Tulis ulang>Cek fakta>Format dan ekspor
glance: Waktu=Sekitar satu malam|Biaya=Paket gratis sudah cukup|Risiko=Keterampilan dan tanggal karangan
anchors: AI pembuat CV|penulis CV AI|tulis ulang CV dengan AI|alat resume AI|CV ramah ATS
sources: Responsible AI in Recruitment (UK Government)|https://www.gov.uk/government/publications/responsible-ai-in-recruitment-guide/responsible-ai-in-recruitment;;ICO: automated decision-making and profiling for recruitment|https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/recruitment-and-selection/automated-decision-making-and-profiling-for-recruitment-and-selection;;Santa Clara University Career Center: common ATS formatting mistakes|https://www.scu.edu/careercenter/toolkit/job-scan-common-ats-resume-formatting-mistakes/;;Anthropic prompting documentation|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, hallucination, ai-interview-practice, prompt-engineering-guide, best-free-ai-tools
level: Pemula
verified: 2026-12-02
value: Alur audit klaim untuk CV yang disunting AI (buku bukti, placeholder [NUMBER?], prompt putaran kedua untuk klaim tanpa dukungan) plus tabel keputusan antara menyesuaikan CV atau mempertahankan satu CV induk.
format: mistakes
opening: command-or-code
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
Tulis ulang CV saya. Buat jadi luar biasa.
```

Prompt satu baris itu adalah kesalahan pertama yang paling umum, dan menjelaskan sebagian besar kesalahan lainnya. Model yang tidak diberi fakta dan aturan akan menulis sosok yang terdengar paling hebat semampunya, dan sosok itu mungkin "memimpin tim beranggotakan dua belas orang" dan "menguasai Kubernetes" padahal Anda tidak melakukan keduanya. **AI pembuat CV** bukan mesin kebenaran. Ia editor yang memprediksi teks lancar dari apa pun yang Anda berikan.

Halaman ini disusun sebagai daftar kesalahan yang sering dilakukan, masing-masing dengan apa yang terjadi, mengapa terjadi, dan cara memperbaikinya. Perbaiki secara berurutan dan Anda akan punya CV yang bisa dibaca perekrut maupun alat penyaring, dan bisa Anda pertahankan baris demi baris saat wawancara. Saran yang sama berlaku entah Anda menyebutnya resume atau CV, dan entah memakai chatbot gratis atau pembuat CV khusus.

## Di mana AI pembuat CV membantu dan di mana merugikan

Sebagian besar alat, dari chatbot umum seperti ChatGPT, Claude, dan Gemini sampai situs khusus dengan templat dan tombol unduh, melakukan hal yang sama di balik layar. Mereka melanjutkan teks. Karena itu mereka pandai memadatkan kalimat panjang, mengubah daftar tugas menjadi kalimat pencapaian, mencocokkan pilihan kata Anda dengan lowongan, dan menemukan ketidakkonsistenan. Mereka berisiko karena bisa mengarang angka, jabatan, dan alat, menutupi jeda kerja dengan tanggal palsu, serta memakai lagi frasa generik yang juga dipakai setiap pelamar lain.

Mengapa model menyatakan hal keliru dengan percaya diri dijelaskan di panduan [halusinasi AI](@guide:hallucination). Di CV, halusinasi bukan selip yang lucu. Ia bisa membuat Anda kehilangan tawaran kerja, atau pekerjaan di kemudian hari jika ketahuan.

## Kesalahan pada masukan

### Kesalahan 1: tidak memberi AI bahan kerja apa pun

**Yang terjadi:** Anda menempelkan CV lama yang tipis dan minta diperbaiki, lalu model mengisi celahnya dengan pengisi yang terdengar masuk akal.
**Mengapa:** model bahasa harus menghasilkan sesuatu, dan tanpa fakta, teks yang paling mungkin adalah teks generik.
**Perbaikan:** sebelum membuka alat apa pun, tulis dokumen polos bernama "fakta sumber". Isinya, untuk setiap pekerjaan, pemberi kerja, jabatan Anda, bulan mulai dan selesai, serta tanggung jawab Anda. Tambahkan hasil yang bisa Anda buktikan, alat yang dibagi menjadi "harian", "kadang-kadang", dan "sedikit saja", serta pendidikan beserta tanggalnya. Beri tanda tanya pada apa pun yang Anda ragukan. Jika tidak tahu angkanya, jangan cantumkan, atau cari di laporan lama atau dasbor. Kalimat yang bisa dipercaya tanpa angka lebih baik daripada karangan yang tampak presisi.

### Kesalahan 2: melewatkan lowongan kerja

**Yang terjadi:** tulisan ulangnya terdengar rapi tetapi sama sekali tidak memakai bahasa pemberi kerja, sehingga perekrut yang lelah atau pencarian kata kunci tidak menemukan yang cocok.
**Mengapa:** jika lowongan menulis "stakeholder management" dan CV Anda menulis "berurusan dengan orang", mungkin Anda menggambarkan keterampilan yang sama dengan kata berbeda.
**Perbaikan:** tempel lowongan ke obrolan baru dan minta daftar saja, belum menulis ulang:

```text
Ini sebuah lowongan kerja. Buat daftar (1) persyaratan wajib,
(2) nilai tambah, (3) kata kunci dan frasa persis yang dipakai.
Jangan tulis ulang apa pun dulu.
```

Lalu Anda yang memutuskan poin mana yang benar untuk Anda. Memakai istilah pemberi kerja untuk hal yang sungguh Anda lakukan adalah penerjemahan. Memakainya untuk hal yang tidak Anda lakukan adalah pemalsuan.

### Kesalahan 3: menulis ulang seluruh CV sekaligus

**Yang terjadi:** detail dari satu pekerjaan merembes ke pekerjaan lain, dan Anda tidak tahu baris mana berasal dari mana.
**Mengapa:** prompt panjang dengan banyak posisi memberi model lebih banyak ruang untuk mencampur dan memuluskan.
**Perbaikan:** tulis ulang satu posisi setiap kali. Beri model fakta sumber pekerjaan itu, daftar kata kunci, dan aturan ketat: "Anda editor. Jangan menambah fakta. Pakai hanya informasi yang saya berikan. Jika ada angka yang tidak ada, tulis [NUMBER?] alih-alih menebak. Awali setiap butir dengan kata kerja yang kuat, maksimum 20 kata. Berikan 4 sampai 6 butir dan daftar apa pun yang Anda ragukan." [Panduan menulis prompt](@guide:prompts) kami menjelaskan mengapa aturan mengalahkan permintaan samar, dan [panduan prompt engineering](@guide:prompt-engineering-guide) membahas lebih dalam. Placeholder adalah bagian paling berguna: setiap [NUMBER?] menandai titik tempat model ingin mengarang, sehingga Anda bisa memberi angka asli atau menghapus klaimnya.

## Kesalahan pada keluaran

### Kesalahan 4: mempercayai draf tanpa cek fakta

**Yang terjadi:** peningkatan diam-diam lolos. Ini langkah yang sering dilewati orang, padahal inilah yang melindungi Anda.
**Mengapa:** kata kerja cenderung naik kelas karena kata kerja yang lebih kuat terdengar lebih bagus.
**Perbaikan:** letakkan draf di samping fakta sumber dan tandai setiap butir hijau, kuning, atau merah. Hijau cocok persis dengan fakta Anda, pertahankan. Kuning lebih kuat atau lebih samar daripada kenyataan, jadi lunakkan kata kerjanya atau tambahkan detail asli. Merah sama sekali tidak ada di fakta Anda, hapus. Periksa juga tanggal, jabatan, ukuran tim, dan nama alat. [Daftar periksa cek fakta](@res:hallucination) kami adalah cara yang bisa dicetak. Contoh kuning yang khas:

```diff
- Memimpin tim beranggotakan dua belas orang untuk menyelesaikan migrasi
+ Membantu tim beranggotakan dua belas orang menyelesaikan migrasi (bagian saya: pemeriksaan data)
- Menguasai Kubernetes
+ Memakai Kubernetes untuk deployment, beberapa kali sebulan
```

Kebohongan halus yang umum: "membantu" menjadi "memimpin", "memakai" menjadi "menguasai", dan "mengikuti" menjadi "mengelola".

### Kesalahan 5: mengabaikan cara perangkat lunak membaca berkas

**Yang terjadi:** tata letak yang indah kehilangan konten saat applicant tracking system, atau ATS, mengurainya.
**Mengapa:** sistem berbeda di tiap perusahaan, dan tidak ada pihak luar yang bisa menjanjikan bagaimana sistem tertentu menilai Anda, jadi anggap saran sebagai cara menghindari kerusakan, bukan rumus ajaib.
**Perbaikan:** mulai dari panduan pusat karier. [Pusat karier Santa Clara University](https://www.scu.edu/careercenter/toolkit/job-scan-common-ats-resume-formatting-mistakes/) memperingatkan bahwa header, footer, dan tabel mungkin tidak terurai dengan benar, serta meminta format tanggal yang konsisten. Saran umum lain, yang belum tentu dibahas halaman itu, adalah tata letak satu kolom sederhana dengan judul polos, tidak menaruh hal penting di dalam kotak teks atau gambar, dan berkas berbasis teks dari pengolah kata. Uji cepat sendiri: simpan CV sebagai teks polos lalu baca. Jika urutannya kacau atau konten hilang, pengurai mungkin juga kesulitan. Abaikan tips menyembunyikan teks putih penuh kata kunci; itu tidak bisa diandalkan dan membuat pembaca manusia tidak percaya pada Anda.

### Kesalahan 6: kehilangan suara sendiri

**Yang terjadi:** ringkasan terbaca seperti brosur, dengan frasa seperti "profesional berorientasi hasil" yang dilihat manajer perekrutan di banyak CV.
**Mengapa:** model meraih susunan kata yang paling umum.
**Perbaikan:** baca ringkasan dengan suara keras. Jika terdengar seperti iklan, tulis ulang dengan lugas: apa yang Anda kerjakan dan untuk siapa. Minta tiga opsi lalu gabungkan bagian favorit, atau tempel dua paragraf yang Anda tulis secara alami dan minta model meniru nadanya. Anda tetap penulisnya; alat itu editornya.

### Kesalahan 7: mengunggah semuanya tanpa memikirkan privasi atau keadilan

**Yang terjadi:** alamat, nomor telepon, dan riwayat kerja Anda masuk ke situs yang kebijakan datanya tidak pernah Anda baca.
**Mengapa:** pembuat CV khusus mudah dimulai dan halaman privasinya mudah dilewati.
**Perbaikan:** baca kebijakannya, buang detail yang tidak diperlukan di tahap draf, dan lihat panduan [menggunakan AI dengan aman](@guide:safety). Soal keadilan, pemberi kerja makin sering memakai alat otomatis untuk memilah lamaran. UK Information Commissioner's Office menerbitkan [panduan tentang pengambilan keputusan otomatis dalam rekrutmen](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/recruitment-and-selection/automated-decision-making-and-profiling-for-recruitment-and-selection) (halaman itu mencatat sedang ditinjau setelah perubahan undang-undang 2025, jadi periksa statusnya), dan pemerintah Inggris menerbitkan [Responsible AI in Recruitment](https://www.gov.uk/government/publications/responsible-ai-in-recruitment-guide/responsible-ai-in-recruitment), yang membahas risiko bias. Aturan berbeda antarnegara, jadi cari aturan di tempat tinggal Anda jika menurut Anda keputusan otomatis memengaruhi lamaran Anda.

## Lebih dalam: jejak audit untuk setiap klaim

Pemeriksaan hijau-kuning-merah cukup untuk satu malam. Jika Anda melamar banyak pekerjaan, Anda butuh sesuatu yang lebih kokoh, karena setiap versi yang disesuaikan adalah peluang lain bagi kebohongan kecil untuk menyelinap.

**Simpan buku bukti.** Satu berkas, satu baris per klaim: teks butirnya, sumber nyatanya (laporan lama, penilaian kinerja, repository, rekan yang bisa mengonfirmasi), dan catatan tingkat keyakinan. Butir tanpa baris sumber tidak boleh keluar rumah. Saat perekrut bertanya "bagaimana Anda mengukurnya?", buku itu jawabannya.

**Jalankan prompt audit putaran kedua.** Setelah penulisan ulang, mulai obrolan baru dan tempel hanya fakta serta butir akhir:

```text
Anda pemeriksa fakta yang ketat, bukan editor.
FAKTA: <tempel fakta sumber>
BUTIR DRAF: <tempel butir akhir>
Untuk setiap butir, jawab SUPPORTED, STRETCHED, atau UNSUPPORTED, dan kutip fakta yang menjadi dasarnya.
Jangan tulis ulang apa pun. Jika tidak ada fakta yang mendukung, katakan UNSUPPORTED.
```

Anggap ini sekadar uji awal (smoke test), bukan bukti. Model yang memeriksa model bisa melewatkan peningkatan halus, jadi pembacaan Anda sendiri tetap gerbang terakhir.

**CV induk atau CV yang disesuaikan?**

| Situasi | Pilihan lebih baik | Alasan |
| --- | --- | --- |
| Melamar satu jenis posisi | Satu CV induk, suntingan ringan | Versi lebih sedikit, kesalahan yang dilacak lebih sedikit |
| Posisi yang menghargai keterampilan berbeda | Ringkasan dan keterampilan disesuaikan, fakta sama | Kata-katanya berubah, faktanya tidak |
| Ratusan lamaran | CV induk plus surat pengantar pendek yang disesuaikan | Menulis ulang penuh tidak bisa diskalakan dan mengundang kesalahan |

Pola kegagalan lain: menjejalkan kata kunci sampai butir tak terbaca, tanggal "dihaluskan" untuk menyembunyikan jeda, daftar alat yang mencampur pemakaian harian dengan satu tutorial, dan setiap butir diawali kata kerja yang sama karena prompt memintanya. Klaim yang dibesar-besarkan juga mudah diuji dalam wawancara atau seleksi teknis.

**Kapan ini tidak berlaku:** CV akademik, lamaran medis, hukum, dan pemerintahan, serta negara atau sektor dengan format baku dan kredensial terverifikasi punya aturan sendiri, dan sebagian mewajibkan formulir tertentu. Rekomendasi dan jaringan pribadi juga mengubah gambaran, karena manusia membaca CV Anda lebih dulu. Dalam kasus itu pakai AI hanya untuk proofreading (koreksi akhir) dan ikuti templat resmi.

## Coba dengan prompt yang bisa dipakai ulang

Anda tidak perlu mengarang prompt ini dari nol. Ambil lembar contekan templat prompt gratis kami, yang memuat prompt bergaya editor dengan aturan "jangan menambah fakta" yang bisa Anda adaptasi. Unduh [lembar contekan templat prompt](@res:prompts), tempel fakta sumber Anda, dan kerjakan satu posisi setiap kali. Jika sedang membandingkan alat untuk menjalankannya, daftar [alat AI gratis terbaik](@guide:best-free-ai-tools) kami adalah titik awal yang baik, dan jika nanti ingin mengotomatiskan tugas cari kerja yang berulang, [tutorial n8n untuk pemula](@guide:n8n-tutorial-beginners) menunjukkan cara membangun alur kerja sederhana.

## Poin penting

- AI pembuat CV paling efektif sebagai editor atas fakta yang Anda berikan, bukan penulis fakta baru.
- Mulai dengan dokumen "fakta sumber" dan larang model memakai apa pun di luarnya.
- Pakai placeholder seperti [NUMBER?] agar setiap tebakan terlihat dan bisa diperiksa.
- Tandai setiap baris hijau, kuning, atau merah, dan hapus yang tidak bisa Anda buktikan.
- Pakai format sederhana dan istilah pemberi kerja untuk keterampilan yang benar-benar Anda miliki; tidak ada alat yang bisa menjamin bagaimana sistem penyaring tertentu memperlakukan CV Anda.

## Pertanyaan yang sering diajukan

### Bolehkah memakai AI pembuat CV?

Boleh, selama dokumen akhirnya akurat dan Anda bisa menjelaskan setiap baris dalam wawancara. Memakai AI untuk memperbaiki susunan kata mirip meminta teman mengoreksi. Memakainya untuk mengarang pengalaman tidak jujur, dan justru bagian itu yang bisa berbalik merugikan.

### Apakah ATS akan menolak resume yang ditulis AI?

Tidak ada bukti tepercaya bahwa sistem otomatis menolak teks hanya karena AI membantu menulisnya, dan sistem berbeda di tiap pemberi kerja. Masalah biasanya berasal dari format berantakan atau tidak adanya istilah yang relevan. Jaga tata letak sederhana dan isinya jujur serta spesifik.

### AI mana yang paling baik untuk menulis CV?

Beberapa asisten umum, seperti ChatGPT, Claude, dan Gemini, bisa mengerjakannya, dan pembuat CV khusus menambahkan templat serta ekspor. Fitur dan batas gratis sering berubah, jadi coba versi gratis satu atau dua alat dan bandingkan seberapa patuh mereka pada aturan "jangan menambah fakta".

### Perlukah memasukkan kata kunci dari lowongan ke resume?

Ya, jika kata kunci itu menggambarkan hal yang benar-benar Anda lakukan. Cerminkan susunan kata lowongan di butir dan bagian keterampilan. Jangan menempel seluruh lowongan atau menyembunyikan kata kunci dalam teks putih, karena mudah ketahuan dan terlihat tidak jujur.

### Amankah mengunggah CV ke alat AI?

Tergantung alatnya. CV memuat data pribadi, jadi baca dulu pengaturan privasi dan data penyedia, buang yang tidak perlu dibagikan, dan pertimbangkan tidak mencantumkan alamat lengkap dan nomor telepon di tahap draf. Anda bisa menambahkannya kembali di dokumen akhir.
