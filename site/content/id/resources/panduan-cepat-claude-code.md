---
id: claude-code
title: Sesi Pertama Claude Code: Panduan Beranotasi dan Lembar Contekan
description: Sesi pertama Claude Code yang beranotasi dengan perintah dan slash command nyata, kebiasaan aman, pola prompt untuk tugas coding, dan daftar periksa untuk dicetak.
date: 2026-11-24
updated: 2026-12-02
verified: 2026-12-02
format: session-transcript
tags: claude code | slash command | cli | pemula | alur kerja coding
value: Sesi pertama yang dianotasi baris demi baris, dengan setiap perintah dicek terhadap dokumentasi resmi Claude Code, plus pola prompt dan kebiasaan keamanan.
image: /img/resources/claude-code-cheat-sheet.svg
image_alt: Sesi terminal beranotasi yang menampilkan claude, pertanyaan ikhtisar, rencana, peninjauan diff, dan commit
---

Sesi pertama Claude Code bisa selesai dalam sekitar sepuluh menit, dan sebagian besar manfaatnya datang dari lima langkah: mulai di repositori Git yang bersih, ajukan pertanyaan yang hanya membaca, buat rencana sebelum mengedit, lakukan satu perubahan kecil, dan baca diff-nya. Halaman ini menelusuri satu contoh sesi baris demi baris, lalu mengumpulkan perintah dan kebiasaannya dalam lembar contekan. Perintah dan fitur berubah, jadi setiap perintah di sini dicek terhadap dokumentasi resmi pada 2026-12-02.

![Sesi pertama beranotasi: claude, pertanyaan ikhtisar, /init, rencana, perubahan kecil, /diff, commit|Satu sesi dalam enam langkah, masing-masing dijelaskan di bawah.](/img/resources/claude-code-cheat-sheet.svg)

## Sebelum sesi

Anda butuh terminal, sebuah proyek, dan langganan Claude, akun Console, atau penyedia cloud yang didukung. Panduan memulai di dokumentasi mencantumkan perintah instal untuk setiap sistem. Di macOS, Linux, dan WSL, installer bawaannya adalah:

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

Jika `claude --version` mencetak nomor versi diikuti `(Claude Code)`, berarti berhasil. Jika shell Anda berkata perintahnya tidak ditemukan, folder instalnya tidak ada di PATH; dokumentasi punya cara memperbaikinya. Selalu utamakan petunjuk resmi terbaru daripada salinan apa pun, termasuk halaman ini.

Lalu pastikan proyeknya adalah repositori Git dengan commit yang bersih. Itulah tombol urungkan Anda.

```bash
cd ~/projects/shop-api
git status
```

## Sesi beranotasi

Ini adalah sesi **ilustrasi**. Balasannya adalah parafrasa yang diringkas, bukan rekaman nyata, dan keluaran Anda akan berbeda. Perintahnya, di sisi lain, nyata. Baris yang diawali `>` adalah yang Anda ketik di dalam Claude Code. Baris yang diawali `#` adalah catatan kami.

```text
$ claude
# Starts interactive mode from the project folder. On first use
# it asks you to log in through the browser.

> what does this project do?
> where is the main entry point?
# Read-only questions first. Claude reads files as needed; you
# do not paste context. You learn whether it understood the repo
# before it can break anything.

> /init
# Creates a starting CLAUDE.md for the project. Open it and
# edit it: keep what is true and short, delete the rest.

> /plan fix the discount bug in checkout
# Enters plan mode with a task. Claude proposes steps and does
# not edit files yet. Read the plan. Say "step 2 is too broad,
# change only discount.py" before approving.

> Goal: apply_discount() should never return a negative total.
> Symptom: order of 20 with a 25 coupon returns -5.
> Files: shop/discount.py, tests/test_discount.py
> Boundaries: do not touch the payment module.
> Verify: run pytest tests/test_discount.py
# The prompt pattern from the cheat sheet below. Claude changes
# the code and runs the verification you named.

> /diff
# Shows the working-tree changes, including what Claude edited.
# Read them like a pull request from a new teammate.

> commit this with a short message
# Git in plain language. You can also run git yourself.

> /clear
# Starts a new conversation with empty context for the next,
# unrelated task. Bring the old one back with /resume.
```

Apa yang diberikan setiap langkah:

1. **`claude`**. Memulai sesi di folder saat ini. Variasi dari dokumentasi: `claude "task"` memulai dengan sebuah prompt, `claude -p "query"` berjalan sekali lalu keluar, `claude -c` melanjutkan percakapan terakhir di direktori ini, `claude -r` melanjutkan percakapan sebelumnya.
2. **Pertanyaan yang hanya membaca.** Contoh pertama dalam dokumentasi sendiri adalah "what does this project do?" dan "explain the folder structure." Jika jawabannya salah, masalah sebenarnya ada di CLAUDE.md atau struktur folder Anda.
3. **`/init`.** Menurut referensi perintah, perintah ini menginisialisasi proyek dengan panduan CLAUDE.md. CLAUDE.md adalah instruksi yang Anda tulis untuk Claude; ia dimuat di setiap sesi. Jaga agar tetap singkat dan akurat.
4. **`/plan`.** Masuk ke mode rencana dari prompt, dengan deskripsi opsional. Pakai untuk pekerjaan besar atau berisiko.
5. **Pola prompt.** Lima baris berlabel menghilangkan sebagian besar tebak-tebakan.
6. **`/diff` dan uji.** Kata "selesai" dari Claude bukan bukti. Halaman praktik terbaik di dokumentasi menyatakannya dengan lugas: beri Claude pemeriksaan untuk dijalankan. Uji Anda adalah pemeriksaan itu.

## Pola prompt

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Untuk pekerjaan besar tambahkan: "Propose a plan first. Do not edit anything yet." Tips dokumentasi senada: bersikaplah spesifik. "Fix the login bug where users see a blank screen after entering wrong credentials" lebih baik daripada "fix the bug."

## Lembar contekan perintah

| Perintah | Fungsinya (menurut referensi perintah) |
| --- | --- |
| `/help` | Menampilkan perintah yang tersedia |
| `/init` | Menginisialisasi proyek dengan panduan CLAUDE.md |
| `/plan [description]` | Masuk ke mode rencana, opsional dengan sebuah tugas |
| `/diff` | Meninjau perubahan di working tree, termasuk edit Claude |
| `/context` | Menampilkan penggunaan konteks saat ini sebagai kisi berwarna |
| `/compact [instructions]` | Meringkas percakapan untuk membebaskan konteks |
| `/clear` | Memulai percakapan baru dengan konteks kosong |
| `/resume [session]` | Melanjutkan percakapan berdasarkan ID atau nama, atau membuka pemilih |
| `/rewind` | Memundurkan percakapan dan/atau kode ke titik sebelumnya |
| `/model [model]` | Mengganti model dan menyimpannya sebagai default untuk sesi baru |
| `/memory` | Mengedit berkas CLAUDE.md dan pengaturan memori otomatis |
| `/permissions` | Mengelola aturan izinkan, tanya, dan tolak untuk alat |

Ketik `/` untuk melihat semua yang tersedia bagi Anda; daftarnya bergantung pada versi, plugin, dan skill Anda. Pintasan dari panduan memulai: Tab melengkapi, panah atas memanggil riwayat, `Shift+Tab` berganti mode izin.

## Kebiasaan aman

- **Commit dulu, buat cabang untuk eksperimen.** Dengan begitu setiap edit yang buruk tinggal satu `git restore` dari dibatalkan. `/rewind` juga bisa memundurkan checkpoint percakapan dan kode.
- **Ketahui mode izin Anda.** Halaman praktik terbaik menyebut sesi terminal baru dimulai dalam mode otomatis, di mana sebuah pengklasifikasi menyetujui tindakan rutin dan memblokir yang berisiko; organisasi Anda bisa mengubahnya. Tekan `Shift+Tab` untuk melihat atau mengubah modenya. Taruh aturan "jangan pernah" Anda di aturan tolak, bukan di harapan: pakai `/permissions`.
- **Baca perintah sebelum menyetujui**, terutama hapus, `sudo`, dan instalasi, saat Anda diminta.
- **Tanpa rahasia di berkas yang bisa dibaca Claude.** Pakai variabel lingkungan dan jauhkan API key asli dari repositori.
- **Berhati-hatilah dengan teks yang tak tepercaya.** Issue, halaman web, dan log yang ditempel bisa berisi instruksi yang ditujukan kepada AI. Perlakukan sebagai data.
- **Jalankan uji dan baca `git diff` sebelum commit.**

## Kesalahan umum

- Memulai di repositori yang kotor, lalu tidak tahu perubahan mana milik Claude.
- Mengedit CLAUDE.md raksasa yang tak ada yang menjaga keakuratannya.
- Meminta "perbaiki semuanya" alih-alih satu perubahan kecil.
- Tidak pernah mengosongkan konteks di antara tugas yang tak berkaitan, sehingga detail lama bocor ke jawaban baru.

## Lebih dalam

**Konteks adalah anggarannya.** Setiap sesi dimulai dengan jendela konteks yang segar. Pakai `/context` untuk melihat penggunaan, `/compact` untuk meringkas pekerjaan yang panjang (Anda bisa memberi instruksi fokus), dan `/clear` di antara tugas yang tak berkaitan. Dokumentasi menyebut percakapan juga dipadatkan otomatis sebelum jendelanya penuh, jadi pemadatan manual dipakai untuk mengarahkan apa yang dipertahankan.

**CLAUDE.md versus memori otomatis.** CLAUDE.md milik Anda: standar coding, alur kerja, arsitektur. Memori otomatis adalah catatan yang ditulis Claude sendiri dari koreksi Anda. Lihat dokumentasi memori untuk cakupan dan batas muatnya, serta [panduan setup CLAUDE.md](@guide:claude-md-project-setup) kami.

**Aturan yang tidak boleh ada pengecualiannya** termasuk dalam aturan tolak, sandboxing, atau hook, bukan di prompt. Penilaian model bisa salah; dokumentasi menyatakan itu tentang mode otomatis itu sendiri.

**Kapan ini tidak berlaku:** Halaman ini membahas CLI terminal. Versi desktop, web, dan IDE tampilannya berbeda. Selain itu, paket, ketersediaan, dan pengaturan default bervariasi menurut akun dan organisasi.

## Pertanyaan yang sering diajukan

### Apakah saya perlu tahu Git dulu?
Cukup untuk melakukan commit dan melihat diff. Commit sebelum mulai agar Anda bisa membatalkan, dan minta Claude menjelaskan perintah Git apa pun yang tidak Anda pahami.

### Apa bedanya `/clear` dan `/compact`?
`/clear` memulai percakapan baru dengan konteks kosong. `/compact` mempertahankan percakapan yang sama tetapi meringkasnya untuk membebaskan ruang. Pakai `/clear` di antara tugas yang tak berkaitan, `/compact` di dalam satu tugas panjang.

### Bagaimana saya mengembalikan percakapan yang sudah saya kosongkan?
Pakai `/resume`, atau mulai dengan `claude -r`. `claude -c` melanjutkan percakapan terbaru di direktori saat ini.

### Amankah membiarkannya menjalankan perintah?
Itu bergantung pada mode izin dan aturan tolak Anda. Baca apa yang diminta untuk Anda setujui, jauhkan rahasia dari jangkauan, dan tinjau diff serta uji sebelum commit.

### Mengapa daftar perintah saya berbeda dari halaman ini?
Perintah bervariasi menurut versi, platform, paket, plugin, dan skill. Ketik `/help` atau `/` di sesi Anda untuk daftar yang sebenarnya.

## Sumber

Terakhir diverifikasi: 2026-12-02.

- [Claude Code docs: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Claude Code docs: Commands reference](https://code.claude.com/docs/en/commands.md)
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices.md)
- [Claude Code docs: How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)

## Terkait

- [Panduan Claude Code](@guide:claude-code)
- [Setup proyek CLAUDE.md](@guide:claude-md-project-setup)
- [Penjelasan jendela konteks](@guide:context)
- [Memilih model AI](@guide:choosing-an-ai-model)
- [Penjelasan MCP](@guide:mcp)

## Daftar periksa untuk dicetak {#print}

### Sesi pertama

- [ ] Proyek ada di repositori Git dan sudah di-commit.
- [ ] Saya memasang Claude Code dengan petunjuk resmi yang terbaru.
- [ ] Saya memulainya dari folder proyek dengan `claude`.
- [ ] Saya meminta ikhtisar proyek yang hanya membaca lebih dulu.
- [ ] Saya menjalankan `/init` dan mengedit CLAUDE.md yang dihasilkan.
- [ ] Saya membuat satu perubahan kecil dan meninjau diff-nya.

### Perintah (ketik `/help` untuk daftar terbaru)

| Perintah | Kegunaan |
| --- | --- |
| `/help` | Menampilkan daftar perintah |
| `/init` | Membuat CLAUDE.md awal |
| `/clear` | Mulai dari awal untuk tugas baru |
| `/compact` | Meringkas sesi yang panjang |
| `/model` | Memilih model |

### Pola prompt untuk kode

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Untuk pekerjaan besar tambahkan: "Propose a plan first. Do not edit anything yet."

### Keamanan

- [ ] Commit sebelum perubahan besar; pakai cabang untuk eksperimen.
- [ ] Baca setiap perintah sebelum menyetujui, terutama hapus, sudo, dan instalasi.
- [ ] Tanpa rahasia di berkas yang bisa dibaca alat; pakai variabel lingkungan.
- [ ] Jalankan uji dan baca `git diff` sebelum commit.
- [ ] Berhati-hatilah dengan teks tak tepercaya dari issue dan halaman web.

### Jaga konteks tetap ramping

- [ ] `/clear` di antara tugas yang tak berkaitan.
- [ ] `/compact` saat tugas panjang punya riwayat yang menggunung.
- [ ] Jaga CLAUDE.md tetap singkat dan akurat.

Perintah dan fitur berubah. Dokumentasi resmi adalah sumber kebenarannya.
