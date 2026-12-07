---
id: get-api-key
title: Cara Mendapatkan Gemini API Key, atau Kunci Claude, dengan Aman
seo_title: Cara Mendapatkan Gemini API Key dan Claude Key
description: Cara mendapatkan Gemini API key di Google AI Studio atau kunci Claude di Console: langkah resmi, tagihan, ketentuan data, batas, dan cek awal.
order: 239
category: workflows
tags: API key|keamanan AI|Gemini API
tagkeys: api-keys|ai-security
flow: Pilih penyedia>Baca ketentuan>Buat kunci>Batasi kunci>Atur variabel
glance: Di mana=hanya konsol resmi|Paket chat Claude=ditagih terpisah dari API|Aturan pertama=jangan tempel kunci di chat
anchors: cara mendapatkan Gemini API key|Gemini API key|Claude API key|cara membuat API key
sources: Gemini API: menggunakan API key|https://aistudio.google.com/docs/api-key;;Gemini API: penagihan|https://aistudio.google.com/docs/billing;;Ketentuan tambahan Gemini API|https://aistudio.google.com/docs/terms;;Dokumentasi Claude: mendapatkan API key|https://platform.claude.com/docs/en/get-api-key;;Dokumentasi Claude: autentikasi|https://platform.claude.com/docs/en/manage-claude/authentication;;Dokumentasi Claude: API key developer|https://platform.claude.com/docs/en/manage-claude/api-keys;;Bantuan Claude: paket berbayar dan API ditagih terpisah|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console;;Bantuan Claude: praktik terbaik API key|https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure
related: api-key-safety, what-is-api, ai-on-phone, gemini-beginner-guide, rate-limit-429
level: Pemula
value: Langkah pembuatan kunci dari kedua penyedia secara berdampingan, dengan keputusan yang perlu diambil sebelum dan tepat setelah membuat kunci.
format: mini-project-walkthrough
opening: direct-answer
date: 2027-03-10
publish_at: 2027-03-10T03:00
verified: 2026-12-05
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Begini cara mendapatkan Gemini API key: **masuk ke Google AI Studio, buka [halaman API keys](https://aistudio.google.com/apikey), buat kunci, batasi, dan simpan di luar kode Anda**. Untuk Claude, masuk ke Claude Console, buka halaman API keys, pilih Create key, atur masa berlaku dan cakupannya, lalu segera salin karena kunci hanya ditampilkan sekali. Bagian di bawah membahas apa yang perlu diputuskan sepanjang jalan, supaya kunci itu tidak mengejutkan Anda nanti.

Nama tombol dan tampilan layar berubah. Jika halaman ini berbeda dengan halaman penyedia, ikuti penyedia.

## Putuskan dulu apakah Anda memang butuh kunci

Kunci memungkinkan sebuah program memanggil model. Anda membutuhkannya untuk menjalankan skrip sendiri, atau menyambungkan alat yang memintanya. Anda tidak membutuhkannya untuk mengobrol di aplikasi atau situs web. Jika konsepnya masih baru, baca dulu [apa itu API](@guide:what-is-api). Jika Anda hanya ingin mencoba Gemini lewat chat, [panduan Gemini untuk pemula](@guide:gemini-beginner-guide) adalah awal yang lebih mudah.

| Pertanyaan | Gemini API | Claude API |
| --- | --- | --- |
| Tempat kunci dibuat | Google AI Studio | Claude Console |
| Variabel yang dibaca alat | `GEMINI_API_KEY` atau `GOOGLE_API_KEY` | `ANTHROPIC_API_KEY` |
| Penagihan | Ada paket gratis; paket berbayar perlu penagihan | Terpisah dari paket chat Claude |
| Membatasi kunci | Batasi ke Gemini API, dan menurut asal (origin) | Masa berlaku dan cakupan workspace |

## Periksa ini sebelum mengklik

- **Usia dan ketentuan.** [Ketentuan Gemini API](https://aistudio.google.com/docs/terms) dari Google mensyaratkan pengguna berusia 18 tahun atau lebih. Baca ketentuan terbaru dari penyedia mana pun yang Anda pilih.
- **Apa yang terjadi pada prompt Anda.** Pada layanan Gemini yang tidak berbayar, Google menyatakan memakai prompt dan respons untuk meningkatkan produknya, peninjau manusia dapat membacanya, dan Anda tidak boleh mengirim informasi sensitif, rahasia, atau pribadi. Layanan berbayar ditangani berbeda, dan ketentuannya punya aturan sendiri bagi pengguna di EEA, Swiss, dan Britania Raya. Ketentuan itu juga menyatakan bahwa hanya layanan berbayar yang boleh dipakai ketika Anda menyediakan aplikasi atau klien API bagi pengguna di wilayah tersebut.
- **Siapa yang membayar.** [Pusat bantuan Claude](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) menyatakan pemakaian API ditagih terpisah dari paket chat berbayar. Beberapa paket mungkin menyertakan kredit API, jadi periksa apa yang tertulis di paket Anda.
- **Akun siapa.** Akun kantor atau sekolah mungkin memblokir pembuatan kunci, atau mewajibkan persetujuan. Tanyakan dulu, jangan memakai kunci pribadi untuk data pekerjaan.

## Mendapatkan Gemini API key

1. Buka Google AI Studio dengan mengetik alamatnya atau lewat bookmark, lalu masuk.
2. Buka halaman API keys. Menurut [panduan kunci resmi](https://aistudio.google.com/docs/api-key), kunci dibuat di sana. Jika Anda sudah punya project Google Cloud, Anda mungkin perlu mengimpornya ke AI Studio lebih dulu.
3. Buat kunci, lalu pilih atau konfirmasi project. Beri nama yang menjelaskan kegunaannya, jika layar mengizinkan.
4. Salin kunci ke pengelola kata sandi atau pengelola rahasia. Jangan menaruhnya di aplikasi catatan, draf email, atau chat dengan diri sendiri.
5. Periksa pembatasannya.

Panduan Google menyatakan bahwa kunci baru yang dibuat di AI Studio adalah "auth keys", yang terikat pada service account dan secara bawaan dibatasi ke Gemini API. Panduan itu juga menyatakan kunci gaya lama yang tidak dibatasi akan ditolak. Jika Anda memakai ulang kunci lama dan panggilan gagal, periksa hal ini sebelum yang lain. Untuk kunci yang belum dibatasi, panduan menunjukkan cara membatasinya hanya ke Gemini API. Anda juga bisa membatasi alamat IP atau aplikasi mana yang boleh memakai kunci, lewat halaman credentials di Google Cloud.

Soal biaya, [halaman penagihan](https://aistudio.google.com/docs/billing) menyatakan akun baru dimulai di paket gratis dengan model dan batas tertentu. Pindah ke paket berbayar berarti menautkan akun penagihan, dan saat diperiksa halaman itu menyebut prabayar minimum 5 dolar AS atau setara. Halaman itu juga menjelaskan batas belanja (spend cap), dan menyatakan tagihan bisa melampaui batas project karena data penagihan terlambat. Batas adalah rem dengan jeda, bukan tembok.

## Mendapatkan Claude API key

1. Masuk ke [Claude Console](https://platform.claude.com/), atau buat akun di sana.
2. Buka halaman API keys.
3. Pilih **Create key**. [Langkah resmi](https://platform.claude.com/docs/en/get-api-key) mencatat bahwa dialog mungkin lebih dulu menawarkan cara lain untuk tersambung.
4. Beri nama kunci, lalu pilih berapa lama berlakunya, atas nama siapa ia bertindak, dan workspace mana yang dicakup.
5. Segera salin. Console menampilkan kunci lengkap hanya sekali. Jika hilang, buat yang baru.

Masa berlaku tidak bisa diubah setelah dibuat, menurut [referensi kunci](https://platform.claude.com/docs/en/manage-claude/api-keys). Untuk eksperimen akhir pekan, pilih yang pendek. Untuk sesuatu yang berjalan tanpa diawasi, tentukan siapa yang akan merotasi kunci sebelum memilih tanpa kedaluwarsa. Referensi yang sama menyarankan personal key untuk alat yang hanya Anda jalankan, dan service account key untuk pekerjaan bersama atau tanpa pengawasan.

Jika tombol Create key tidak ada atau berwarna abu-abu, peran Anda mungkin tidak mengizinkan, atau administrator organisasi mematikan pembuatan kunci. Tanyakan kepada mereka. Jangan meminjam kunci rekan kerja.

Anda mungkin juga tidak butuh kunci berumur panjang sama sekali. [Halaman autentikasi Anthropic](https://platform.claude.com/docs/en/manage-claude/authentication) menyatakan di komputer sendiri Anda bisa masuk lewat alat command line-nya, alih-alih membuat kunci. Perhatikan bahwa `ANTHROPIC_API_KEY` yang sudah diatur diprioritaskan di atas sesi masuk tersebut.

## Menyerahkan kunci ke program Anda

Kedua penyedia mendokumentasikan variabel lingkungan. Di bash atau zsh, perintah ini membaca nilainya tanpa menampilkannya di layar atau menulisnya ke riwayat perintah:

```bash
read -rs GEMINI_API_KEY
export GEMINI_API_KEY
```

Tempel kunci setelah baris pertama dan tekan Enter. Untuk Claude, pakai `ANTHROPIC_API_KEY` di kedua baris. Variabel itu hanya bertahan selama sesi terminal tersebut, dan itu bagus saat bereksperimen. Di Windows, atur lewat pengaturan environment variables lalu buka terminal baru.

Satu jebakan di sisi Gemini: Google menyatakan jika `GOOGLE_API_KEY` dan `GEMINI_API_KEY` sama-sama diatur, `GOOGLE_API_KEY` yang menang. Nilai lama di sana bisa membuat kunci baru tampak rusak.

Untuk memastikan variabel ada tanpa mencetaknya, jalankan:

```bash
test -n "$GEMINI_API_KEY" && echo "set" || echo "missing"
```

Ini hanya membuktikan variabelnya tidak kosong. Ini tidak membuktikan kuncinya valid. Untuk itu, ikuti quickstart milik penyedia, misalnya [Get started with Claude](https://platform.claude.com/docs/en/get-started), dengan permintaan yang sangat kecil. Pasang pustaka apa pun di dalam [virtual environment Python](@guide:python-venv) agar sistem Anda tetap bersih.

Menyimpan kunci lebih lama dari satu sesi, memakai berkas `.env`, menjaganya di luar Git, dan menangani kebocoran adalah topik terpisah. Semuanya dibahas langkah demi langkah di [cara menyimpan API key dengan aman](@guide:api-key-safety). Baca sebelum commit pertama Anda.

## Saat panggilan pertama gagal

| Yang Anda lihat | Tempat yang patut diperiksa |
| --- | --- |
| Error autentikasi | Variabel kosong, nama salah, spasi berlebih, kunci kedaluwarsa atau dinonaktifkan |
| Error izin | Peran, workspace, atau pembatasan kunci |
| Error yang menyebut header workspace | Kunci Claude yang cakupannya seluruh organisasi |
| Terlalu banyak permintaan | Rate limit atau kuota untuk paket Anda |
| Pesan penagihan atau kredit | Pengaturan penagihan project atau akun itu |

Untuk balasan "terlalu banyak permintaan" yang berulang, lihat [429 rate limit dan backoff](@guide:rate-limit-429). Saat meminta bantuan, kirim jenis error dan request ID, jangan pernah kuncinya.

## Lebih dalam

**Satu kunci per kegunaan.** Kunci terpisah untuk uji coba dan untuk hal yang sungguhan membuat Anda bisa mematikan satu tanpa merusak yang lain. [Artikel praktik terbaik](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure) dari Anthropic menyarankan ini, sekaligus memantau halaman pemakaian dan log.

**Alat pihak ketiga.** Menempelkan kunci ke situs atau aplikasi orang lain memberi mereka kemampuan membelanjakan uang di akun Anda. Anthropic menyarankan melakukannya hanya jika Anda memercayai developernya. Tawaran kunci gratis atau murah dari orang asing adalah alasan untuk menjauh.

**Jangan pernah menyertakan kunci di dalam aplikasi.** Panduan Google menyatakan jangan menanam kunci di aplikasi web atau seluler. Taruh server Anda sendiri di antara aplikasi dan penyedia.

**Perkirakan biaya sebelum membuat loop.** Skrip yang mencoba ulang atau berjalan terjadwal bisa memakai jauh lebih banyak daripada satu uji. Pelajari [cara token dihitung](@guide:tokens) dan mengapa [biaya agen membengkak](@guide:agent-cost). Atur batas belanja apa pun yang ditawarkan akun Anda sebelum meninggalkan sesuatu tanpa pengawasan.

**Hapus yang tidak dipakai.** Claude Console memungkinkan Anda menonaktifkan kunci, yang bisa dibatalkan, atau menghapusnya, yang permanen. Google menyarankan membuat dan memasang pengganti sebelum menonaktifkan kunci lama yang masih dipakai. Jika kunci sudah bocor, anggap kecepatan lebih penting daripada menjaga layanan tetap hidup.

## Pertanyaan yang sering diajukan

### Apakah Gemini API key gratis?

Google menjelaskan adanya paket gratis dengan model dan rate limit terbatas. Batas dan syaratnya bisa berubah, jadi baca halaman penagihan akun Anda sebelum mengandalkannya.

### Apakah paket chat Claude berbayar menyertakan API key?

API ditagih terpisah dari paket chat berbayar. Kunci dibuat di Claude Console. Periksa apakah paket Anda menyertakan kredit API.

### Saya menutup jendela tanpa menyalin kunci Claude. Bisakah melihatnya lagi?

Tidak. Kunci lengkap hanya ditampilkan sekali. Hapus yang tidak terpakai dan buat yang lain.

### Bisakah memakai kunci yang sama di dua komputer?

Secara teknis bisa, tetapi kunci terpisah lebih mudah dilacak dan dimatikan. Beri tiap orang kuncinya sendiri.

### Perlukah saya menempelkan kunci ke chatbot untuk men-debug kode?

Jangan. Ganti dengan placeholder. Jika sudah terlanjur, buat kunci baru dan pensiunkan yang lama.
