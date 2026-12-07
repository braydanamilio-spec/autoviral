---
id: agent-skills
title: Apa Itu Agent Skills? Cara Menulis SKILL.md Pertama Anda
seo_title: Apa Itu Agent Skills? Tulis SKILL.md Pertama
description: Agent skills adalah folder instruksi yang dimuat agen AI saat perlu. Lihat format SKILL.md, perbaiki draf lemah, cek dengan Python, lalu uji.
order: 243
category: agents-tools
tags: skill agen AI|berkas SKILL.md|Agen
tagkeys: agent-skills|skill-md|ai-agents
flow: Temukan tugas berulang>Tulis deskripsi>Tulis langkah>Periksa berkas>Uji pemicuan
glance: Skill adalah=folder berisi SKILL.md|Wajib=name dan description|Pemuatan=bertahap, hanya saat perlu
anchors: apa itu agent skills|cara menulis SKILL.md|tutorial agent skills|Claude skills
sources: Spesifikasi Agent Skills|https://agentskills.io/specification;;Ringkasan Agent Skills (format terbuka)|https://agentskills.io/home;;Claude: ringkasan Agent Skills|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: praktik terbaik menulis skill|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: Menengah
value: Perbaikan baris demi baris atas SKILL.md yang lemah, pemeriksa frontmatter dengan pustaka standar yang bisa dijalankan, dan tabel uji kapan harus dan tidak harus terpicu.
format: teardown
opening: definition-contrast
date: 2027-03-11
publish_at: 2027-03-11T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Prompt memberi tahu model apa yang harus dilakukan **kali ini**. Agent skill adalah prosedur tersimpan yang bisa diambil agen **setiap kali muncul tugas yang cocok**. Konkretnya, skill adalah folder berisi berkas bernama `SKILL.md`: nama pendek dan deskripsi di bagian atas, lalu instruksi dalam Markdown, ditambah skrip dan berkas referensi yang opsional. Agen melihat nama dan deskripsinya dulu dan membuka sisanya hanya saat tugas memerlukannya.

Format ini dikembangkan Anthropic dan dirilis sebagai [standar terbuka](https://agentskills.io/home) yang didukung sejumlah produk agen. Dukungan untuk tiap fitur berbeda-beda, jadi periksa dokumentasi alat Anda.

## Isi sebuah skill

[Spesifikasinya](https://agentskills.io/specification) hanya mewajibkan `SKILL.md`. Folder lain bersifat konvensi:

```text
weekly-report/
├── SKILL.md        wajib: metadata dan instruksi
├── scripts/        opsional: kode yang bisa dijalankan agen
├── references/     opsional: dokumen yang dibaca saat perlu
└── assets/         opsional: templat dan berkas lain
```

Pemuatan terjadi bertahap, yang di dokumentasi disebut progressive disclosure (pengungkapan bertahap):

| Tahap | Yang dimuat | Kapan |
| --- | --- | --- |
| Penemuan | `name` dan `description` | Saat mulai, untuk setiap skill |
| Aktivasi | Isi `SKILL.md` | Saat tugasnya cocok |
| Eksekusi | Berkas dan skrip yang dirujuk | Hanya bila perlu |

Dengan begitu [jendela konteks](@guide:context) tetap lega sampai skill relevan. Spesifikasi menyarankan berkas utama di bawah 500 baris dan memindahkan detail ke berkas terpisah.

## Skill, berkas proyek, server MCP, atau prompt?

| Anda butuh | Pakai |
| --- | --- |
| Permintaan sekali jalan | [Prompt yang ditulis baik](@guide:prompts) biasa |
| Fakta dan aturan yang berlaku di setiap sesi | Berkas proyek seperti [CLAUDE.md](@guide:claude-md-project-setup) |
| Prosedur banyak langkah yang dipakai sesekali | Skill |
| Akses ke sistem atau data luar | Sebuah alat atau [server MCP](@guide:mcp) |
| Sesuatu yang harus terjadi setiap kali tanpa kecuali | Kode atau hook, bukan susunan kata |

[Dokumentasi Claude Code](https://code.claude.com/docs/en/skills) membuat baris kedua lebih konkret: buat skill saat Anda terus menempelkan prosedur yang sama ke chat, atau saat satu bagian CLAUDE.md sudah tumbuh dari fakta menjadi prosedur. Skill dan server MCP bisa bekerja bersama: server menyediakan aksinya, skill menjelaskan cara tim Anda memakainya.

## Bedah: draf yang lemah

Ini contoh yang ditulis untuk artikel ini, bukan berkas proyek sungguhan.

```markdown
---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
```

**`name: Weekly_Report`** melanggar format. Nama maksimal 64 karakter, memakai huruf kecil, angka, dan tanda hubung, tidak diawali atau diakhiri tanda hubung, tidak punya tanda hubung ganda, dan harus sama dengan nama folder. Platform Claude juga [mencadangkan kata](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) "claude" dan "anthropic".

**`description: Helps with reports.`** sah tetapi tidak berguna. Baris inilah yang dibandingkan agen dengan permintaan Anda. Ia harus menyatakan apa yang dilakukan skill **dan kapan memakainya**, dengan kata yang benar-benar diketik orang. Panjangnya boleh sampai 1024 karakter. [Panduan penulisan](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) dari Anthropic menyarankan menulisnya dengan sudut pandang orang ketiga.

**Isinya** hanya menunjuk ke tempat lain, dan berkas yang dirujuk tidak ada dalam contoh. Pembaca berkas ini tidak mendapat langkah, batas, maupun bentuk keluaran.

## Versi yang sudah diperbaiki

```markdown
---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report

## Steps
1. Read the notes the user gives. Ask for them if there are none.
2. Group items into Done, Blocked and Next.
3. For each blocked item, name what is needed and from whom.

## Rules
- Never invent progress, dates or numbers. Ask when a status is unclear.
- Keep it under 200 words.
- Show the draft. Do not send it anywhere.

## Output
Three headings (Done, Blocked, Next), each a bullet list.
```

Apa yang berubah, dan mengapa:

- Deskripsi kini menyebut tugasnya dan frasa yang seharusnya memicunya.
- Langkahnya berurutan dan menyatakan apa yang dilakukan saat input tidak ada.
- Aturannya menyatakan batas, termasuk larangan mengirim.
- Keluarannya punya bentuk yang bisa Anda periksa.

Panduan penulisan juga meminta Anda menganggap model sudah cakap. Jangan jelaskan apa itu laporan. Tulis hal yang tidak mungkin ia ketahui: judul bagian Anda, batas Anda, pengecualian Anda.

## Periksa berkas dengan Python

Simpan sebagai `check_skill.py` lalu jalankan `python3 check_skill.py`. Hanya memakai pustaka standar. Skrip ini membaca bidang `key: value` satu baris, jadi ia lint cepat, bukan parser YAML. Ia juga lebih ketat daripada spesifikasi soal huruf, hanya menerima a sampai z.

```python
import re

SAMPLE = """---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
"""

FIXED = """---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report
1. Group the notes into Done, Blocked and Next.
2. Never invent progress. Ask when a status is unclear.
"""


def check(text, folder):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return ["frontmatter must start on line 1 and be closed by ---"]
    meta = dict(line.split(":", 1) for line in m[1].splitlines() if ":" in line)
    name = meta.get("name", "").strip()
    desc = meta.get("description", "").strip()
    problems = []
    if not (len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        problems.append("name: 1-64 of a-z, 0-9, single hyphens inside")
    if name != folder:
        problems.append("name must match the folder name")
    if not 1 <= len(desc) <= 1024:
        problems.append("description: 1-1024 characters")
    if "use when" not in desc.lower():
        problems.append("hint: say when to use it ('Use when ...')")
    if len(m[2].splitlines()) >= 500:
        problems.append("hint: keep SKILL.md under 500 lines")
    return problems


for label, text in (("draft", SAMPLE), ("fixed", FIXED)):
    print(label, check(text, "weekly-report") or "OK")

assert len(check(SAMPLE, "weekly-report")) == 3
assert check(FIXED, "weekly-report") == []
assert check("name: x", "x")
```

Keluarannya:

```text
draft ['name: 1-64 of a-z, 0-9, single hyphens inside', 'name must match the folder name', "hint: say when to use it ('Use when ...')"]
fixed OK
```

Pemeriksaan "Use when" adalah kebiasaan kami sendiri, bukan aturan format. Untuk pemeriksaan format yang lebih lengkap, spesifikasi merujuk pada pustaka acuan `skills-ref`.

## Di mana menaruhnya

Di Claude Code, lokasi yang terdokumentasi adalah `~/.claude/skills/<skill-name>/SKILL.md` untuk proyek Anda sendiri dan `.claude/skills/<skill-name>/SKILL.md` di dalam repositori, yang bisa Anda commit untuk dibagikan. Anda bisa membiarkan agen memilih skill atau mengetik `/skill-name`. Lokasi bisa berubah dan produk lain berbeda. Ringkasan Anthropic juga mencatat bahwa skill buatan sendiri tidak tersinkron antara claude.ai, API, dan Claude Code. Jika alat ini baru bagi Anda, mulai dari [panduan pemula Claude Code](@guide:claude-code).

## Uji apakah ia terpicu

Buka sesi baru agar obrolan sebelumnya tidak membantu, lalu coba:

| Anda mengetik | Haruskah skill dimuat? |
| --- | --- |
| "Tulis laporan mingguanku dari catatan ini" | Ya |
| "Ringkas apa yang kuselesaikan minggu ini" | Ya |
| "Ringkas makalah penelitian ini" | Tidak |
| "Apa itu status code?" | Tidak |

Jika tidak termuat, tambahkan kata yang benar-benar Anda pakai ke deskripsi dan pastikan berkas berada di lokasi yang dimuat dengan frontmatter di baris 1. Jika terlalu sering termuat, persempit deskripsinya. Di Claude Code, skill yang punya efek samping bisa mengatur `disable-model-invocation: true` sehingga hanya Anda yang bisa memulainya.

Pemicuan baru separuh uji. Bandingkan keluaran dengan dan tanpa skill pada beberapa input yang sama. Metode di [evaluasi LLM untuk pemula](@guide:llm-eval) berlaku di sini.

## Keamanan sebelum memasang

Skill adalah instruksi ditambah, mungkin, kode. Perlakukan pemasangannya seperti memasang perangkat lunak.

- Pakai skill yang Anda tulis sendiri atau yang berasal dari sumber tepercaya.
- Baca setiap berkas, termasuk skrip, untuk mencari panggilan jaringan atau akses berkas yang tidak dijelaskan oleh tujuannya.
- Waspadai skill yang mengambil konten dari luar, yang bisa membawa [instruksi sisipan](@guide:prompt-injection).
- Jangan menaruh kata sandi atau kunci di berkas skill.
- Tinjau alat yang sudah disetujui di muka dengan cermat; bidang `allowed-tools` ditandai eksperimental dalam spesifikasi. Di Claude Code, skill di dalam repositori bisa memakainya untuk menjalankan alat tanpa bertanya kepada Anda, jadi periksa sebelum bekerja di repositori orang lain.
- Cari baris yang diawali `!` diikuti perintah, atau blok kode yang dibuka dengan tiga backtick dan `!`. Claude Code bisa menjalankannya sebelum model membaca skill.

Kebiasaan dalam [meninjau kode buatan AI](@guide:review-ai-code) juga berlaku untuk skrip yang disertakan. Untuk referensi satu halaman tentang alatnya, lihat [lembar contekan Claude Code](@res:claude-code).

## Lebih dalam

**Tulis kasus uji sejak awal.** Anthropic menyarankan menjalankan tugas tanpa skill dulu, mencatat di mana gagal, membangun beberapa skenario uji, lalu menulis secukupnya untuk menutup celah tersebut.

**Jaga referensi sedalam satu tingkat.** Tautkan berkas pendukung langsung dari `SKILL.md`. Rantai berkas yang menunjuk berkas lain mungkin hanya terbaca sebagian.

**Pakai skrip untuk langkah yang rapuh.** Skrip yang teruji berperilaku sama setiap kali, dan hanya keluarannya yang perlu masuk ke konteks. Nyatakan dengan jelas apakah agen harus menjalankan skrip atau cukup membacanya.

**Perhatikan lingkungan.** Skrip yang jalan di laptop Anda bisa gagal di tempat lain. Ringkasan itu menyatakan skill di Claude API tidak punya akses jaringan dan tidak bisa memasang paket saat runtime.

## Pertanyaan yang sering diajukan

### Apakah harus bisa coding untuk menulis skill?

Tidak. Skill bisa berupa satu berkas Markdown. Skrip bersifat opsional.

### Apakah skill sama dengan agen?

Tidak. [Agen](@guide:agents) adalah yang merencanakan dan bertindak. Skill adalah pengetahuan dan langkah yang bisa dimuatnya.

### Apakah skill selalu diikuti?

Tidak. Ia panduan bagi model, dan agen bisa saja gagal memuatnya atau tidak mengikuti setiap baris. Tegakkan batas keras dengan izin atau kode.

### Apakah skill saya akan jalan di alat lain?

Format dasar `SKILL.md` dipakai bersama, tetapi bidang tambahan, lokasi, dan alat yang tersedia berbeda. Uji di setiap produk yang akan Anda pakai.
