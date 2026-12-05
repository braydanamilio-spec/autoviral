---
id: ai-crawlers
title: Blokir Bot AI di robots.txt, Tetap di Pencarian AI
description: Bot AI mana yang melatih dan mana yang mencari, robots.txt siap salin, serta cek Python, karena pustaka standar bisa menjawab beda antar versi.
order: 201
category: workflows
tags: robots.txt|perayap AI|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: Tentukan tujuan>Cari nama bot>Tulis robots.txt>Jalankan pengecekan>Baca log server
glance: Pelatihan=GPTBot, ClaudeBot|Pencarian=OAI-SearchBot, Claude-SearchBot|Bukan=pagar keamanan
anchors: blokir bot AI|robots.txt untuk bot AI|blokir GPTBot|apa itu llms.txt
sources: OpenAI: Ikhtisar crawler|https://developers.openai.com/api/docs/bots;;Anthropic: perayapan web dan cara memblokirnya|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google: crawler umum|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity: crawler|https://docs.perplexity.ai/guides/bots;;RFC 9309: Robots Exclusion Protocol|https://www.rfc-editor.org/rfc/rfc9309;;Python: urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google: fitur AI dan situs web Anda|https://developers.google.com/search/docs/appearance/ai-features;;Proposal llms.txt|https://llmstxt.org/
related: safety, mcp, tokens
level: Pemula
value: robots.txt yang memisahkan bot pelatihan dari bot pencarian, pencocok RFC 9309 yang bisa dijalankan, dan hasil terukur bahwa Python 3.9.6 dan 3.15.2 membaca berkas yang sama secara berbeda.
format: mini-project
opening: question
date: 2026-12-08
publish_at: 2026-12-08T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Bagaimana menjaga tulisan Anda agar tidak masuk data latih AI, tetapi tetap dikutip saat orang bertanya kepada ChatGPT atau Claude? Jawaban singkatnya: di `robots.txt`, **blokir bot pelatihan** (`GPTBot`, `ClaudeBot`, token `Google-Extended`) dan **biarkan bot pencarian** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`). Letakkan berkas ini di akar domain Anda:

```text
# Training crawlers: blocked
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

# Everyone else, including AI search bots
User-agent: *
Disallow: /private/

Sitemap: https://example.com/sitemap.xml
```

Ganti `/private/` dan alamat sitemap dengan milik Anda. Kalau lebih suka mengisi formulir, pakai [generator robots.txt dan llms.txt](/id/apps/llms-txt-robots-generator/) kami.

## Apa tugas tiap bot

Tabel ini merangkum dokumentasi masing-masing perusahaan, dibaca pada 5 Desember 2026. Nama dan kebijakan bisa berubah, jadi buka sumbernya sebelum mengubah berkas yang sedang aktif.

| Nama di robots.txt | Perusahaan | Tujuan menurut dokumentasi | Catatan |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | Konten yang mungkin dipakai untuk pelatihan | Diatur terpisah dari bot pencarian |
| `OAI-SearchBot` | OpenAI | Menampilkan halaman di pencarian ChatGPT | Jika menolak, Anda hilang dari jawaban pencarian; tautan navigasi bisa tetap ada |
| `ChatGPT-User` | OpenAI | Pengambilan atas permintaan pengguna | robots.txt "may not apply" (mungkin tidak berlaku) |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | Konten yang mungkin berkontribusi pada pelatihan | `Crawl-delay` didukung |
| `Claude-SearchBot` | Anthropic | Meningkatkan hasil pencarian | Memblokirnya bisa mengurangi visibilitas |
| `Claude-User` | Anthropic | Mengambil halaman untuk menjawab pengguna | Memblokirnya menghentikan pengambilan itu |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | Melatih model Gemini masa depan dan [grounding di produk Gemini](https://developers.google.com/crawling/docs/google-extended); tidak berpengaruh pada Google Search | Tidak punya user agent HTTP tersendiri; memblokirnya bisa menghapus Anda sebagai sumber di sana |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | Hasil pencarian Perplexity | Dinyatakan tidak dipakai untuk melatih model fondasi |
| `Perplexity-User` | Perplexity | Pengambilan atas permintaan pengguna | Dinyatakan umumnya mengabaikan robots.txt |

Baris yang dipicu pengguna menunjukkan batasnya: robots.txt tidak menjamin tidak akan pernah ada mesin yang membaca halaman.

## Tiga hal yang tidak bisa dilakukan robots.txt

- **Ini bukan pengaman.** [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309) menyatakan aturan ini bukan bentuk otorisasi akses. Materi privat harus berada di balik login.
- **Ini tidak menghapus halaman dari Google.** [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro) menyatakan URL yang diblokir masih bisa diindeks jika ditautkan pihak lain. Untuk itu, pakai `noindex` atau kata sandi.
- **Ini tidak menarik kembali data yang sudah dikumpulkan.** Anthropic menjelaskan pemblokiran `ClaudeBot` sebagai sinyal untuk mengecualikan materi **di masa depan** dari dataset pelatihan.

## Jebakan urutan aturan

RFC 9309 menyatakan **aturan cocok yang terpanjang** yang menang, dan jika `Allow` dan `Disallow` setara, `Allow` sebaiknya dipakai. Banyak orang mengira baris pertama yang menang.

Kami menjalankan satu berkas lewat `urllib.robotparser` dari [pustaka standar Python](https://docs.python.org/3/library/urllib.robotparser.html). Berkas itu menulis `Disallow: /private/` sebelum `Allow: /private/press/`:

| Python | Bolehkah bot pencarian membaca `/private/press/a`? |
| --- | --- |
| 3.9.6 | Tidak (aturan yang lebih awal menang) |
| 3.15.2 | Ya (kecocokan terpanjang) |

Kami hanya menguji dua versi ini, di macOS. Pelajaran praktisnya: jangan percaya sebuah pemeriksa sebelum tahu cara ia mencocokkan aturan. Agar aman untuk kedua cara baca, letakkan baris `Allow` yang sempit **sebelum** `Disallow` yang luas.

## Cek berkas Anda dalam lima menit

Skrip di bawah hanya memakai pustaka standar. Ganti `ROBOTS` dengan berkas Anda lalu jalankan `python3 check_robots.py`. Kolom `rfc` adalah pencocok pendek yang kami tulis berdasarkan RFC 9309 (cukup untuk `*` dan `$`). Kolom `stdlib` adalah jawaban Python Anda.

```python
import re
from urllib import robotparser

ROBOTS = """\
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: *
Disallow: /private/
Allow: /private/press/
"""

def groups(text):
    out, agents, rules = [], [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        key, value = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if rules:
                out.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
    out.append((agents, rules))
    return out

def allowed(text, bot, path):
    g = groups(text)
    rules = [r for a, rs in g if bot.lower() in a for r in rs]
    if not any(bot.lower() in a for a, _ in g):
        rules = [r for a, rs in g if "*" in a for r in rs]
    best = (0, True)
    for kind, pattern in rules:
        if not pattern:
            continue
        regex = re.escape(pattern).replace(r"\*", ".*").replace(r"\$", "$")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]

def stdlib(text, bot, path):
    p = robotparser.RobotFileParser()
    p.parse(text.splitlines())
    return p.can_fetch(bot, "https://example.com" + path)

for bot in ["GPTBot", "OAI-SearchBot", "Claude-SearchBot", "ClaudeBot", "PerplexityBot"]:
    for path in ["/guide/", "/private/a", "/private/press/a"]:
        print(f"{bot:17} {path:17} rfc={allowed(ROBOTS, bot, path)!s:5} stdlib={stdlib(ROBOTS, bot, path)}")

```

Yang perlu diperhatikan pada berkas contoh (nilai Anda bergantung pada aturan Anda sendiri): `GPTBot` seharusnya `False` untuk semua path, dan `OAI-SearchBot` seharusnya `True` untuk `/guide/`. Jika kedua kolom berbeda, arti berkas Anda bergantung pada siapa yang membacanya, jadi ubah urutan barisnya.

Satu kesalahan yang mudah terjadi: bila sebuah bot punya grup sendiri, ia **hanya** memakai grup itu dan tidak menambahkan aturan `*`. Pada contoh di atas `GPTBot` diblokir di mana-mana, jadi tidak ada yang terlewat. Jika Anda membuat grup hanya untuk menambah `Crawl-delay`, salin baris `Disallow` Anda ke dalamnya.

## Apakah Anda perlu llms.txt?

[llms.txt](https://llmstxt.org/) adalah **proposal** yang terbit pada September 2024: berkas Markdown, biasanya di akar situs, dengan judul H1 wajib, lalu ringkasan opsional dan daftar tautan. Ia tidak memblokir apa pun.

Untuk Google Search, [dokumentasi resmi](https://developers.google.com/search/docs/appearance/ai-features) menyatakan berkas ini tidak dipakai dan tidak membantu maupun merugikan peringkat. Anggap sebagai tambahan untuk alat yang memilih membacanya, bukan trik SEO.

## Lebih dalam

Setelah deploy, buka `https://example.com/robots.txt` (dengan domain Anda) dan pastikan server mengembalikan teks yang benar. Menurut RFC 9309, crawler sebaiknya tidak memakai salinan cache lebih dari 24 jam kecuali berkas tidak bisa dijangkau. OpenAI mencatat perubahan untuk pencarian butuh sekitar 24 jam.

Lalu baca log server Anda. String user-agent bisa dipalsukan, jadi jika memfilter di firewall, bandingkan dengan daftar IP yang diterbitkan perusahaan (OpenAI dan Perplexity menerbitkannya). Anthropic mencatat bahwa pemblokiran IP mungkin tidak mempertahankan opt-out Anda secara andal.

Bacaan terkait: [memakai AI dengan aman](@guide:safety), [apa itu token](@guide:tokens), [apa itu MCP](@guide:mcp), pengaturan privasi AI, dan [halusinasi AI](@guide:hallucination).

→ [Perlu Agen AI? Pohon Keputusan dari Prompt sampai Agen](@guide:agents)

## Pertanyaan yang sering diajukan

### Apakah memblokir GPTBot menghilangkan trafik ChatGPT saya?

OpenAI mendokumentasikan `GPTBot` dan `OAI-SearchBot` sebagai pengaturan independen. Memblokir yang pertama sambil mengizinkan yang kedua adalah konfigurasi yang sah.

### Apakah memblokir Google-Extended merugikan peringkat Google?

Google menjelaskan `Google-Extended` sebagai token kontrol, terpisah dari `Googlebot` yang melayani Search. Jangan blokir `Googlebot` jika ingin tetap ada di Google.

### Bagaimana jika saya ingin memblokir semua bot AI?

Tabel ini hanya mencakup OpenAI, Anthropic, Google, dan Perplexity. Tambahkan nama-nama itu ke grup `Disallow: /`, ditambah nama lain yang Anda temukan di log; robots.txt tidak bisa menjamin semua bot AI terblokir. Anda menukarnya dengan hilangnya kutipan di pencarian AI, dan pengambilan atas permintaan pengguna mungkin tetap terjadi.

### Seberapa sering berkas ini perlu ditinjau?

Setiap beberapa bulan. Perusahaan bisa menambah nama bot, dan nama yang tidak Anda daftarkan masuk ke grup `*`.
