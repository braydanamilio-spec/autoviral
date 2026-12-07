---
id: text-to-speech
title: Text to Speech Gratis: Pilihan Anda dan Pemeriksaan Lisensinya
seo_title: Text to Speech Gratis: Pilihan dan Cek Lisensi
description: Text to speech gratis dari perangkat, mesin sumber terbuka, atau cloud, serta yang perlu dicek di lisensi sebelum memublikasikan audionya.
order: 236
category: workflows
tags: text to speech|suara AI|lisensi
tagkeys: text-to-speech|ai-voice|licensing
flow: Tentukan kegunaan>Pilih jalur>Baca ketentuan>Uji satu paragraf>Simpan catatan
glance: Hanya mendengarkan=suara perangkat|Memublikasikan=baca lisensi dulu|Gratis bukan berarti=bebas dipakai ulang
anchors: text to speech gratis|lisensi text to speech|suara AI gratis untuk video|ubah teks menjadi audio
sources: Apple: macOS Tahoe software license agreement|https://www.apple.com/legal/sla/docs/macOSTahoe.pdf;;ElevenLabs: can I publish the content I generate|https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform;;Google: Gemini API Additional Terms of Service|https://aistudio.google.com/docs/terms;;Piper: open-source speech engine|https://github.com/OHF-Voice/piper1-gpl;;Piper: voices and model cards|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md;;Piper: command-line guide|https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md;;MDN: SpeechSynthesis|https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis
related: transcribe-audio, audio-loudness, sharpen-photo, ai-for-youtube-creators, voice-clone-scams
level: Pemula
value: Memisahkan mendengarkan dari memublikasikan, membandingkan empat jalur gratis berdasarkan apakah Anda mendapat file, dan mengutip isi ketentuan resmi tentang pemakaian ulang suara.
format: decision-tree
opening: question
date: 2027-03-08
publish_at: 2027-03-08T03:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Pilihan **text to speech gratis** mana yang sebaiknya Anda pakai? Itu bergantung pada satu pertanyaan: apakah ada orang selain Anda yang akan mendengar hasilnya? Jika Anda hanya ingin teks dibacakan untuk diri sendiri, suara yang sudah ada di ponsel atau komputer biasanya cukup. Jika Anda ingin file audio untuk video, kursus, toko, atau podcast, pilih alatnya berdasarkan lisensi lebih dulu, baru kemudian bunyinya.

"Gratis dipakai" dan "gratis dipublikasikan" adalah janji yang berbeda. Tombol yang membacakan teks tanpa biaya tetap bisa membatasi apa yang boleh Anda lakukan dengan rekamannya. Panduan ini menuntun Anda memilih, lalu menunjukkan apa yang perlu diperiksa. Isinya melaporkan apa yang tertulis di halaman resmi pada tanggal di atas. Ini bukan nasihat hukum.

## Mulai dari sini: untuk apa audionya?

Jawab secara berurutan dan berhenti pada kecocokan pertama.

1. **Saya hanya ingin mendengar teks saya sendiri**, untuk mengoreksi, belajar, atau aksesibilitas. Gunakan fitur baca nyaring di perangkat atau suara di browser. Anda tidak butuh file.
2. **Saya butuh file untuk proyek pribadi.** Mesin yang berjalan di komputer Anda, atau paket gratis cloud, bisa dipakai. Tetap periksa ketentuannya, karena paket bisa berubah.
3. **Saya akan memublikasikannya, tanpa melibatkan uang.** Periksa apakah berbagi diizinkan dan apakah Anda harus mencantumkan kredit penyedia.
4. **Saya akan memublikasikannya untuk bisnis atau konten yang dimonetisasi.** Anda butuh ketentuan yang jelas mengizinkan penggunaan komersial. Jika Anda tidak menemukan kalimat itu, jangan berasumsi.
5. **Saya ingin suaranya terdengar seperti orang nyata tertentu.** Berhenti. Itu memerlukan izin orang tersebut, dan suara tiruan juga dipakai dalam penipuan. Lihat [cara kerja penipuan kloning suara AI](@guide:voice-clone-scams).

## Empat jalur gratis dibandingkan

| Jalur | Dapat file? | Apakah teks keluar dari perangkat? | Lisensi yang dibaca |
| --- | --- | --- | --- |
| Suara sistem operasi | Tergantung sistem | Tergantung sistem dan suara | Perjanjian lisensi sistem |
| Fitur suara browser | Tidak lewat web API | Tergantung suara | Ketentuan browser dan sistem |
| Piper di komputer Anda | Ya, file WAV | Tidak, setelah terpasang dan terunduh | Lisensi mesin dan model card tiap suara |
| Paket gratis layanan cloud | Biasanya | Ya | Ketentuan layanan dan aturan paket |

### Suara sistem operasi

Ini cara tercepat untuk mendengarkan. Pemakaian ulang adalah tempat orang sering tersandung. Lisensi macOS Tahoe dari Apple adalah contoh yang jelas. Bagian tentang suara mengizinkan suara sistem dipakai untuk konten Anda sendiri bagi "personal, non-commercial use" (penggunaan pribadi, nonkomersial). Di sana juga dinyatakan bahwa penggunaan lain tidak diizinkan, dan disebutkan perekaman, publikasi, serta redistribusi dalam konteks laba, nirlaba, berbagi publik, atau komersial.

Jadi rekaman layar suara Mac yang membacakan deskripsi produk Anda bukan sesuatu yang bisa dipublikasikan atas dasar tersebut. Sistem lain punya perjanjiannya sendiri. Baca perjanjian untuk perangkat Anda, jangan sekadar membawa aturan Apple ke sana.

### Suara browser

Halaman web bisa meminta browser berbicara lewat antarmuka SpeechSynthesis. [Referensi MDN](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis) mendokumentasikan berbicara, jeda, melanjutkan, membatalkan, dan mendaftar suara. Tidak ada metode terdokumentasi yang mengembalikan file audio. Daftar suara juga berbeda antarperangkat, sehingga halaman yang sama bisa terdengar berbeda bagi dua pengunjung.

### Piper, berjalan lokal

[Piper](https://github.com/OHF-Voice/piper1-gpl) menggambarkan dirinya sebagai mesin text to speech neural yang cepat dan lokal, dan repositorinya menampilkan lisensi GPL-3.0. Daftar suaranya mencakup banyak bahasa, termasuk bahasa Vietnam. Kalimat pentingnya ada di [halaman suara](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/VOICES.md): setiap suara punya file MODEL_CARD berisi informasi lisensi, dan sebagian suara mungkin memiliki lisensi yang membatasi. Mesin yang bersumber terbuka tidak otomatis menentukan apa yang diizinkan oleh suara tertentu.

Jika Anda nyaman dengan terminal, perintah pemasangannya `pip install piper-tts`. [Panduan baris perintah](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md) menunjukkan dua langkah ini, yang bisa berubah seiring waktu:

```sh
python3 -m piper_tts.download_voices en_US-lessac-medium
python3 -m piper_tts -m en_US-lessac-medium -f test.wav -- 'This is a test.'
```

Suara yang disebut di sini hanyalah contoh dari dokumentasi. Baca model card-nya sebelum Anda memakai hasilnya di tempat publik mana pun. [Virtual environment Python](@guide:python-venv) menjaga pemasangan tetap terpisah dari proyek lain.

### Layanan cloud

Suaranya sering terdengar lebih alami, dan ketentuannya paling layak dibaca dengan cermat. Dua contoh menunjukkan betapa berbedanya jawaban yang bisa muncul.

ElevenLabs menyatakan dalam [artikel bantuannya](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform) bahwa paket gratis tidak mengizinkan penggunaan komersial. Jika Anda memublikasikan konten dari paket gratis, Anda harus memberi kredit kepada perusahaan dengan mencantumkan "elevenlabs.io" atau "11.ai" di judul. Disebutkan juga bahwa konten yang dibuat di luar langganan berbayar tidak boleh dipakai secara komersial, meskipun Anda berlangganan belakangan. Paket berbayar menyertakan lisensi komersial, tetapi tidak untuk konten yang dibuat dengan layanan beta, dan ketentuan lain tetap berlaku.

[Ketentuan Gemini API](https://aistudio.google.com/docs/terms) dari Google menyatakan Google tidak akan mengklaim kepemilikan atas konten yang dihasilkan. Untuk layanan tidak berbayar, ketentuan itu juga menyatakan Google memakai konten yang dikirim dan responsnya untuk menyediakan serta meningkatkan produknya, dan meminta Anda tidak mengirimkan informasi sensitif, rahasia, atau pribadi. Tidak mengklaim kepemilikan tidak sama dengan menjanjikan bahwa penggunaan Anda sah secara hukum.

## Apa yang dilakukan alat kami sendiri, dan apa yang tidak

Kami tidak punya konverter text to speech tersendiri. Yang paling dekat adalah [Script to Video Studio](/id/apps/script-to-video-studio/), pembuat video yang memiliki fitur suara:

- Anda bisa mendengar pratinjau naskah dengan suara bawaan browser. Suara pratinjau itu **tidak** direkam ke dalam video atau disimpan sebagai file.
- Dengan API key Gemini atau ElevenLabs milik Anda sendiri, alat ini bisa membuat suara AI, merekamnya ke dalam video, dan memungkinkan Anda mengunduhnya sebagai file WAV.
- Teks naskah kemudian dikirim dari browser Anda ke penyedia tersebut, di bawah ketentuan penyedia dan paket Anda.
- Anda juga bisa mengunggah rekaman suara sendiri sebagai gantinya.

Alat ini tidak memberi Anda hak tambahan apa pun atas suara tersebut. Ketentuan penyedia tetap yang menentukan. Perlakukan API key seperti kata sandi, sebagaimana dijelaskan dalam [cara menyimpan API key dengan aman](@guide:api-key-safety).

## Pemeriksaan lisensi dalam lima pertanyaan

Sebelum memublikasikan, temukan jawaban tertulis untuk tiap pertanyaan di halaman milik penyedia sendiri.

- **Penggunaan komersial:** apakah diizinkan pada paket yang benar-benar Anda pakai?
- **Atribusi:** apakah Anda harus memberi kredit kepada penyedia, dan di mana persisnya?
- **Waktu:** apakah upgrade belakangan mencakup audio yang Anda buat sebelumnya?
- **Asal suara:** apakah itu suara stok, suara komunitas, atau suara kloningan, dan apakah ia membawa ketentuannya sendiri?
- **Teks Anda:** apakah Anda berhak membacakannya? Lisensi suara tidak memberi Anda hak apa pun atas artikel atau buku orang lain.

Lalu buat catatan kecil. Salin blok ini ke file teks di samping audionya:

```text
File audio:
Alat dan paket:
Nama suara:
Halaman ketentuan (URL):
Tanggal saya membacanya:
Penggunaan komersial diizinkan? (kutip kalimatnya)
Wajib kredit? (bunyi persisnya)
Siapa penulis teksnya:
```

Jika ketentuan berubah di kemudian hari, setidaknya Anda tahu apa yang Anda jadikan pegangan dan kapan. Jika ada poin yang tidak jelas dan menyangkut uang, tanyakan kepada penyedia secara tertulis atau tanyakan kepada profesional yang berkompeten. Untuk cara situs ini menangani laporan hak cipta, lihat [hak cipta dan penghapusan konten](@page:dmca).

## Buat suaranya terdengar benar

Uji satu paragraf yang sulit sebelum mengonversi semuanya. Sertakan sebuah nama, angka, tanggal, singkatan, dan kata asing. Di situlah Anda perlu menyimak dengan saksama.

Ketika sesuatu dibaca salah, ubah teks masukannya daripada bergulat dengan pengaturan. Tulis "sebagai contoh" menggantikan singkatan. Eja sebuah simbol. Pecah kalimat panjang menjadi dua. Tambahkan titik di tempat Anda ingin jeda. Simpan naskah asli secara terpisah supaya trik ejaan Anda tidak berakhir di subtitle atau di halaman.

Dengarkan seluruh file sekali dari awal sampai akhir. Baris yang terlewat atau nama merek yang salah ucap mudah lolos jika Anda hanya memeriksa bagian pembuka. Jika levelnya jauh lebih pelan atau keras daripada klip Anda yang lain, ikuti [panduan normalisasi loudness](@guide:audio-loudness).

## Beri tahu pendengar bila itu penting

Suara sintetis bisa dikira suara manusia. Jika pendengar berpotensi terkecoh, katakan bahwa narasinya dibuat komputer. Platform mungkin punya aturan pengungkapan sendiri, jadi baca aturan terkini di tempat Anda mengunggah. Kreator bisa menemukan kebiasaan terkait di [AI untuk kreator YouTube](@guide:ai-for-youtube-creators). Arah sebaliknya, dari audio ke kata-kata, dibahas dalam [mentranskripsi rekaman secara gratis](@guide:transcribe-audio).

## Lebih dalam

**Tiga lapisan bisa masing-masing punya ketentuan.** Perangkat lunak yang menjalankan model, model suaranya sendiri, dan layanan yang menghostingnya adalah hal yang terpisah. Pada Piper ini terlihat langsung: satu lisensi di repositori, dan informasi terpisah pada setiap suara.

**Lokal tidak otomatis tanpa batasan.** Menjalankan di mesin sendiri menjaga teks tetap privat, yang penting untuk kontrak atau surat pribadi. Itu tidak mengubah lisensi yang melekat pada sebuah suara. Untuk kebiasaan yang lebih luas, lihat [checklist privasi AI](@guide:ai-privacy-checklist).

**Merekam keluaran speaker tidak mengubah apa pun.** Jika ketentuan membatasi bagaimana sebuah suara boleh dipakai, menangkapnya dengan perekam layar tidak menghapus batasan itu.

**Arsipkan buktinya.** Simpan salinan halaman ketentuan sebagaimana Anda membacanya. Tautan saja hanya menampilkan versi terkini.

## Pertanyaan yang sering diajukan

### Bisakah saya memakai text to speech gratis di video yang dimonetisasi?

Hanya jika ketentuan untuk suara dan paket tersebut mengizinkan penggunaan komersial. ElevenLabs menyatakan paket gratisnya tidak. Lisensi macOS Apple membatasi suara sistem pada penggunaan pribadi nonkomersial. Periksa alat spesifik Anda.

### Bagaimana cara mengubah teks menjadi file audio secara gratis?

Piper menulis file WAV di komputer Anda sendiri. Beberapa layanan cloud memungkinkan Anda mengunduh audio pada paket gratis. Antarmuka suara browser sebagaimana didokumentasikan MDN memutar ucapan tetapi tidak memberikan file.

### Apakah memberi kredit membolehkan penggunaan komersial?

Tidak dengan sendirinya. Atribusi dan izin komersial adalah syarat terpisah. Menurut artikel ElevenLabs, konten paket gratis wajib diberi kredit dan tetap tidak boleh dipakai secara komersial.

### Apakah teks saya privat?

Tergantung jalurnya. Mesin lokal bisa bekerja tanpa mengirim teks ke luar. Layanan cloud menerima apa yang Anda tempel, jadi jangan sertakan apa pun yang sensitif.
