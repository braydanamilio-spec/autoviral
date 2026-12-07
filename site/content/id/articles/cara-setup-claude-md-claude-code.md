---
id: claude-md-project-setup
title: Setup CLAUDE.md di Claude Code: Panduan Praktis
description: Siapkan CLAUDE.md di Claude Code agar aturan proyek diingat tiap sesi. Pelajari di mana file diletakkan, apa yang ditulis, dan apa yang dihindari.
date: 2027-01-11
publish_at: 2027-01-11T03:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|Setup proyek
tagkeys: claude-code|claude-md|project-setup
flow: Jalankan /init>Pangkas drafnya>Tambahkan aturan>Impor file>Tinjau berkala
glance: Cocok untuk=Instruksi proyek yang berulang|Target=Singkat dan spesifik|Ingat=Ini konteks, bukan penegakan
anchors: CLAUDE.md|setup CLAUDE.md Claude Code|file CLAUDE.md|setup proyek Claude Code
sources: How Claude remembers your project (Claude Code docs)|https://code.claude.com/docs/en/memory;;Claude Code overview|https://code.claude.com/docs/en/overview;;Model Context Protocol|https://modelcontextprotocol.io;;Building effective agents (Anthropic)|https://www.anthropic.com/research/building-effective-agents
related: claude-code, context, claude-code-vs-codex-copilot, mcp-server-tutorial, ai-agents-examples
level: Menengah
verified: 2026-12-02
format: teardown
opening: number-from-a-source
value: Template CLAUDE.md berisi aturan yang bisa diverifikasi, file aturan berbasis path, dan tabel keputusan tentang isi CLAUDE.md dibanding rules, permissions, atau hooks, beserta tes untuk membuktikan file itu benar-benar diikuti.
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Dokumentasi Claude Code menyarankan setiap CLAUDE.md dijaga di bawah sekitar 200 baris, karena file yang lebih panjang memakai lebih banyak konteks dan bisa mengurangi kepatuhan terhadap instruksi ([dokumentasi memory](https://code.claude.com/docs/en/memory)). Kebanyakan file yang melewati batas itu tidak gagal karena satu kesalahan besar. File itu gagal karena puluhan baris kecil yang tampak masuk akal.

Jadi, alih-alih ringkasan umum lagi, ini adalah bedah file. Di bawah ada satu file yang realistis, diberi label **contoh** (kami menulisnya untuk artikel ini; ini bukan dari proyek nyata). Kita bongkar baris demi baris, lalu tampilkan versi yang sudah diperbaiki. Jika Anda baru memakai alat ini, mulailah dengan [panduan Claude Code untuk pemula](@guide:claude-code) dan [ringkasan resmi](https://code.claude.com/docs/en/overview).

## Contohnya: CLAUDE.md yang tampak baik tetapi tidak

```markdown
# My App
This is a web app. It uses TypeScript and React and a Node backend.
We love clean code. Write good code and be careful.
The project has these files: src/index.ts, src/app.tsx, src/api/users.ts, ... (40 more lines)
Always use tabs. Never use tabs. (see style guide)
Tests: npm test
The db password is hunter2 for staging.
Please don't touch the generated folder, it is really important!!!
For auth, see the long essay below.
(180 lines of pasted auth design essay)
```

Tidak ada niat buruk di sini. Setiap baris ditambahkan seseorang dengan alasan yang baik. Sekarang pembedahannya.

## Baris demi baris: apa yang salah dan mengapa

| Baris contoh | Masalah | Mengapa merugikan |
| --- | --- | --- |
| "It uses TypeScript and React and a Node backend." | Claude bisa membacanya dari kode | Memakan konteks, tidak menambah informasi |
| "Write good code and be careful." | Tidak bisa diverifikasi | Tidak ada, termasuk Claude, yang bisa tahu apakah diikuti |
| Daftar semua file | Menduplikasi repositori | Cepat usang; dokumentasi menyebut pemangkasan `/doctor` membuang struktur direktori dan konten lain yang bisa diturunkan Claude dari basis kode |
| "Always use tabs. Never use tabs." | Kontradiksi | Dokumentasi memperingatkan Claude bisa memilih salah satunya |
| "db password is hunter2" | Rahasia di file yang di-commit | Masuk ke kontrol versi; gunakan variabel lingkungan atau aturan izin |
| "Please don't touch the generated folder!!!" | Aturan keras yang ditulis sebagai teks | Dokumentasi memperlakukan CLAUDE.md sebagai konteks, bukan penegakan |
| "(180 lines of essay)" | Penjelasan panjang di dalam file | Mendorong file melewati panduan 200 baris; lebih baik tautkan atau impor |

Dua fakta dari dokumentasi menjelaskan sebagian besar tabel itu. Pertama, CLAUDE.md adalah **konteks, bukan konfigurasi yang ditegakkan**; untuk tindakan yang tidak boleh pernah terjadi, dokumentasi mengarahkan ke hooks dan permissions. Kedua, **yang spesifik dan ringkas bekerja paling baik**: makin presisi instruksinya, makin konsisten diikuti. Penjelasan kami tentang [jendela konteks](@guide:context) menunjukkan mengapa tiap baris tambahan ada biayanya, dan [panduan token](@guide:tokens) menjelaskan mengapa biaya itu berulang di setiap sesi.

### Sesudah: file yang diperbaiki

```markdown
# <Project name>
<!-- Maintainer note: block-level HTML comments are stripped before loading, so they cost no context -->

## Commands
- Install: `<npm ci>`   Test: `<npm test>`   Lint: `<npm run lint>`

## Rules
- Run tests and lint before saying a task is done.
- Do not edit `<src/generated/>`; regenerate with `<npm run codegen>`.
- Ask before adding a new dependency.
- Use TypeScript strict mode; API handlers live in `src/api/`.

## More detail
@docs/architecture.md
```

Setiap baris yang bertahan bisa dicek ("apakah tesnya dijalankan?"), merupakan hal yang tidak bisa ditebak Claude, atau menunjuk ke file yang lebih panjang. Ganti bagian dalam kurung sudut dan hapus baris yang tidak bisa Anda verifikasi.

Impor juga tidak gratis. Sintaks `@path/to/file` memuat isi file yang diimpor ke konteks bersama file yang mengimpornya. Jadi, seperti dijelaskan dokumentasi, impor membantu kerapian tetapi tidak mengurangi biaya konteks. Bungkus path dengan backtick jika Anda hanya ingin menyebutnya.

### Di mana tiap baris seharusnya berada

Beberapa baris dalam contoh sebenarnya berada di tempat yang salah. Tabel ini mengikuti dokumentasi memory.

| Anda ingin... | Gunakan | Mengapa |
| --- | --- | --- |
| Berbagi perintah dan konvensi dengan tim | `CLAUDE.md` proyek (`./CLAUDE.md` atau `./.claude/CLAUDE.md`) | Dimuat tiap sesi, berversi di git |
| Menyimpan preferensi pribadi untuk semua proyek | `~/.claude/CLAUDE.md` | Berlaku di mana saja |
| Menyimpan URL sandbox atau data uji pribadi | `CLAUDE.local.md`, masuk gitignore | Privat, dimuat sama seperti CLAUDE.md |
| Menetapkan standar seluruh perusahaan | File kebijakan terkelola (managed policy) | Diatur oleh IT |
| Menerapkan aturan hanya pada file tertentu | `.claude/rules/*.md` dengan field `paths` | Dimuat hanya saat Claude menyentuh file yang cocok |
| Menjamin sesuatu tidak pernah terjadi | Aturan izin atau hook | Ditegakkan oleh klien, bukan oleh penilaian model |

File dari direktori kerja dan direktori di atasnya dimuat saat sesi dimulai, sedangkan file di subdirektori dimuat saat dibutuhkan. Semuanya digabung, bukan saling menimpa, sehingga file induk, file pengguna, dan file bertingkat bisa diam-diam saling bertentangan.

Aturan berbasis path, disimpan sebagai `.claude/rules/api.md`:

```markdown
---
paths:
  - "src/api/**/*.ts"
---
- Every endpoint validates input and returns the standard error shape.
```

Dan ini aturan izin yang menggantikan "please don't touch it!!!". Aturan ini memblokir pembacaan file rahasia; periksa bagian permissions di dokumentasi resmi, yang bisa dicapai dari [ringkasan](https://code.claude.com/docs/en/overview), untuk sintaks terbaru sebelum mengandalkannya.

```json
{ "permissions": { "deny": ["Read(./.env)"] } }
```

## Lakukan pada file Anda sendiri

1. Buka proyek Anda di terminal dan jalankan Claude Code.
2. Jalankan `/init`. Menurut dokumentasi, perintah ini menganalisis basis kode dan menyusun draf perintah serta konvensi; jika CLAUDE.md sudah ada, ia menyarankan perbaikan, bukan menimpanya.
3. Terapkan tabel bedah pada draf: hapus yang sudah jelas, selesaikan kontradiksi, buang rahasia.
4. Tambahkan hal yang tidak bisa ditebak Claude: kebiasaan tim, jebakan tersembunyi, keanehan yang disengaja.
5. Uji. Mulai sesi baru dan tanyakan "What commands do you know for this project?" Lalu beri tugas yang seharusnya memicu satu aturan, misalnya mengedit folder hasil generate, dan lihat apakah Claude menolak atau bertanya. Jika sebuah aturan diabaikan, buat lebih pendek dan konkret sebelum menambah penekanan.
6. Commit file tersebut; simpan catatan pribadi di file lokal dan tambahkan ke `.gitignore`.

Jaga tetap sehat: saat Anda mengoreksi Claude untuk hal yang sama dua kali, tambahkan satu baris; sebulan sekali hapus aturan yang sudah tidak berlaku; buka `/memory` untuk mengelola pengaturan memori. CLAUDE.md juga berbeda dari auto memory: CLAUDE.md adalah yang Anda tulis, auto memory adalah yang dipelajari Claude. Padukan file ini dengan kebiasaan prompting yang baik dari [menulis prompt yang lebih baik](@guide:prompts) dan [panduan prompt engineering](@guide:prompt-engineering-guide).

## Lebih dalam: agen, AGENTS.md, dan batasan

Claude Code bisa bertindak sebagai agen yang membaca file, menjalankan perintah, dan memakai alat yang terhubung. Artikel Anthropic tentang [membangun agen yang efektif](https://www.anthropic.com/research/building-effective-agents) menyarankan instruksi yang jelas dan batas yang wajar, dan itulah yang disediakan file catatan proyek. Untuk memperluas jangkauan alat, baca tentang [Model Context Protocol](https://modelcontextprotocol.io) dan [tutorial server MCP](@guide:mcp-server-tutorial) kami; untuk contoh agen kecil dalam praktik, lihat [contoh agen AI](@guide:ai-agents-examples). Jika repositori Anda sudah punya `AGENTS.md`, dokumentasi menyatakan Claude bisa membacanya ketika tidak ada CLAUDE.md, dan CLAUDE.md bisa mengimpornya agar aturan tidak dobel. Rinciannya tergantung versi, jadi periksa dokumentasi.

**Kapan ini tidak berlaku:** Untuk skrip sekali pakai atau folder sementara, file catatan itu berlebihan; cukup sebutkan tugasnya. File catatan tidak pernah menggantikan tes, tinjauan kode, atau izin untuk hal yang berisiko.

Ingin referensi cepat saat merapikan file Anda? Unduh [lembar contekan Claude Code](@res:claude-code) gratis dan letakkan perintah serta langkah setup di samping terminal Anda.

## Poin penting

- CLAUDE.md menyimpan instruksi yang dibaca Claude di awal setiap sesi.
- Jalankan `/init` untuk membuat draf, lalu pangkas dan tambahkan hal yang tidak jelas dengan sendirinya.
- Jaga tetap singkat dan spesifik, dengan target di bawah sekitar 200 baris.
- File ini memandu perilaku tetapi tidak menegakkannya; gunakan hooks atau permissions untuk aturan keras.
- Gunakan file pengguna, proyek, dan lokal untuk cakupan berbeda, dan jauhkan rahasia.
- Tinjau file secara berkala untuk menghapus aturan usang atau bertentangan.

## Pertanyaan yang sering diajukan

### Apa itu CLAUDE.md di Claude Code?

Itu file markdown berisi instruksi yang dibaca Claude Code di awal setiap sesi, sehingga Anda tidak perlu mengulang aturan proyek, perintah, dan konvensi. File ini bisa ada di tingkat proyek, pengguna, lokal, dan organisasi.

### Di mana file CLAUDE.md sebaiknya diletakkan?

Untuk file proyek bersama, gunakan `./CLAUDE.md` atau `./.claude/CLAUDE.md` di root proyek lalu commit. Untuk preferensi pribadi lintas proyek, gunakan `~/.claude/CLAUDE.md`. Untuk catatan privat per proyek, gunakan file lokal dan tambahkan ke `.gitignore`.

### Seberapa panjang file CLAUDE.md seharusnya?

Dokumentasi resmi menyarankan di bawah sekitar 200 baris per file, karena file yang lebih panjang memakai lebih banyak konteks dan bisa mengurangi kepatuhan terhadap instruksi. Pindahkan detail yang jarang dibutuhkan ke aturan berbasis path atau file tautan.

### Apakah Claude selalu mengikuti CLAUDE.md?

Tidak dijamin. File ini diperlakukan sebagai konteks, bukan konfigurasi yang ditegakkan, jadi instruksi yang konkret dan ringkas bekerja paling baik. Untuk tindakan yang tidak boleh terjadi, gunakan permissions atau hooks, jangan mengandalkan teks.

### Bisakah CLAUDE.md dibuat otomatis?

Bisa. Menjalankan `/init` membuat Claude menganalisis basis kode Anda dan menyusun file awal berisi perintah dan konvensi yang ditemukannya. Tinjau dan sunting draf itu, karena ia tidak bisa tahu aturan tidak tertulis tim Anda.
