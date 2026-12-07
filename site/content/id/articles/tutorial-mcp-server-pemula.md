---
id: mcp-server-tutorial
title: Tutorial MCP Server untuk Pemula: Alat Pertama Anda
description: Tutorial MCP server untuk pemula: bangun satu alat kecil yang aman, hubungkan ke aplikasi AI, lihat alat itu dipanggil, dan pelajari dasar keamanannya.
date: 2026-12-22
publish_at: 2026-12-22T03:00
order: 106
category: agents-tools
tags: MCP|Agen|Pemula
tagkeys: mcp|agents|beginners
flow: Pilih satu alat kecil>Bangun server>Hubungkan ke host>Uji dengan persetujuan>Persempit izin
glance: Target pertama=Satu alat hanya-baca|Transport=stdio untuk lokal|Kebiasaan kunci=Persetujuan tetap aktif
anchors: tutorial MCP server|MCP server|membuat MCP server|alat MCP|MCP untuk pemula
sources: MCP architecture overview|https://modelcontextprotocol.io/docs/learn/architecture;;Build an MCP server|https://modelcontextprotocol.io/docs/develop/build-server;;Claude Code overview|https://code.claude.com/docs/en/overview;;MCP documentation home|https://modelcontextprotocol.io
related: mcp, agents, safety, n8n-tutorial-beginners
level: Menengah
value: MCP server Python hanya-baca yang bisa dijalankan, lengkap dengan konfigurasi host dan daftar periksa ancaman, ditulis untuk alat pertama yang tidak bisa merusak apa pun.
format: mini-project
opening: quote-from-docs
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Bisakah Anda membangun MCP server yang berfungsi dalam waktu kurang dari satu jam tanpa memberi AI sesuatu yang berbahaya untuk disentuh? Bisa, asalkan alat pertamanya hanya-baca. **Tutorial MCP server untuk pemula** ini memandu Anda membuat satu alat Python kecil, `list_tasks`, yang membaca file teks, lalu menghubungkannya ke aplikasi AI dan menunjukkan asisten memanggilnya. MCP, Model Context Protocol, adalah standar terbuka untuk menghubungkan aplikasi AI dengan alat dan data eksternal, dan [ikhtisar arsitektur](https://modelcontextprotocol.io/docs/learn/architecture) resminya membaginya menjadi host, client, dan server. Jika ingin latar belakangnya dulu, baca pengantar kami tentang [apa itu MCP](@guide:mcp).

## Yang akan Anda bangun

Sebuah server bisa menawarkan tiga primitif: **tool** atau alat (fungsi yang bisa dipanggil model), **resource** (data untuk dibaca), dan **prompt** (templat yang bisa dipakai ulang). Anda akan membuat satu alat, `list_tasks`, yang membaca berkas teks pendek berisi tugas. Tidak ada yang bisa menghapus, mengirim, atau mengubah apa pun. Tiga pesertanya:

```text
 [ Host: Claude Desktop / IDE ]
        |  contains
 [ Client ] ---- one connection ---- [ Server: your tasks_server.py ]
                                              |
                                        tasks.txt (read-only)
```

Prasyarat: Python 3.10 atau lebih baru, dan Python MCP SDK seperti dijelaskan dalam panduan resmi [membangun MCP server](https://modelcontextprotocol.io/docs/develop/build-server). Nama di SDK berubah antar rilis, jadi ikuti panduan itu untuk perintah terkini. Kami mengadaptasi kode di bawah dari quickstart Python-nya, tetapi belum mengujinya pada setiap versi SDK.

Kita memakai **stdio**, proses lokal yang dijalankan oleh host. Tidak ada paparan jaringan dan tidak ada login yang perlu dirancang. Transport lainnya, Streamable HTTP, ditujukan untuk server jarak jauh dan memerlukan autentikasi yang layak (dokumentasi merekomendasikan OAuth untuk token), jadi tunda dulu.

## Tonggak 1: buat berkas tugas

Buat sebuah folder dan berkas `tasks.txt` berisi tiga atau empat baris, misalnya "Kirim laporan - Sel" dan "Janji dokter gigi - Kam".

Hasil yang diharapkan: `cat tasks.txt` menampilkan baris Anda. Catat path absolutnya.

## Tonggak 2: tulis server

Simpan ini sebagai `tasks_server.py`, ganti path contohnya:

```python
# tasks_server.py - one read-only tool. Replace the placeholder path.
import logging
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

logger = logging.getLogger(__name__)      # stderr only: never print() in a stdio server
mcp = MCPServer("tasks")
TASKS_FILE = Path("/ABSOLUTE/PATH/TO/tasks.txt")   # placeholder

@mcp.tool()
def list_tasks(max_lines: int = 50) -> str:
    """List tasks from the user's task file. Read-only. Use when asked what is due."""
    if not 1 <= max_lines <= 200:
        raise ToolError("max_lines must be between 1 and 200.")
    try:
        lines = TASKS_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        raise ToolError("Cannot read the task file.")
    logger.info("list_tasks called")
    return "\n".join(lines[:max_lines]) or "The task list is empty."

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Mengapa dibuat seperti ini: path dikunci di dalam kode, sehingga model tidak bisa mengarahkannya ke berkas lain. Argumennya dibatasi, pesan galatnya mudah dibaca, dan docstring menjelaskan kapan alat dipakai. Model memilih alat berdasarkan nama dan deskripsi, jadi kata-kata yang samar menyebabkan panggilan yang salah. Server stdio berkomunikasi lewat standard input dan output, jadi jangan pernah `print()`; tulis log ke standard error atau pesan protokol bisa rusak.

Hasil yang diharapkan: menjalankan berkas dari terminal membuatnya menunggu masukan tanpa suara, tanpa galat. Hentikan dengan Ctrl+C.

## Tonggak 3 dan 4: uji, lalu hubungkan

### Tonggak 3: uji tanpa model AI

Proyek MCP mencantumkan Inspector di antara alat pengembangannya, yang menampilkan daftar alat dan memungkinkan Anda mencoba panggilan tanpa melibatkan model. Ikuti panduan pembuatan untuk perintah terkini.

Hasil yang diharapkan: Anda melihat satu alat, `list_tasks`, dengan deskripsi dan argumen `max_lines`, dan sebuah panggilan mengembalikan baris tugas Anda.

### Tonggak 4: daftarkan di host

Pada host seperti Claude Desktop, konfigurasinya memakai entri `mcpServers` berisi perintah dan argumen (path hanyalah contoh; lokasi berkas berbeda di tiap host, jadi periksa dokumentasinya):

```json
{
  "mcpServers": {
    "tasks": {
      "command": "uv",
      "args": ["--directory", "/ABSOLUTE/PATH/TO/PROJECT", "run", "tasks_server.py"]
    }
  }
}
```

Mulai ulang host sepenuhnya.

Hasil yang diharapkan: host menampilkan alat atau konektor baru bernama "tasks".

## Tonggak 5: ajukan pertanyaan yang membutuhkan alat itu

Tanyakan: "Apa yang jatuh tempo minggu ini?" Host seharusnya menampilkan permintaan persetujuan untuk `list_tasks`. Memang begitu rancangannya: alat adalah fungsi yang bisa dipanggil model dengan persetujuan pengguna. Setujui.

Hasil yang diharapkan: jawabannya memuat baris tugas Anda sendiri. Yang terjadi di balik layar: client menemukan daftar alat, host memberi model nama, deskripsi, dan skemanya, model menghasilkan panggilan, host mengirimkannya ke server Anda, lalu model memakai hasilnya. Keluaran alat juga memakan [jendela konteks](@guide:context), jadi kembalikan hanya yang dibutuhkan.

## Tidak berhasil: penyebab menurut peringkat

| Gejala | Penyebab paling mungkin | Yang diperiksa |
| --- | --- | --- |
| Alat tidak pernah muncul | Host belum dimulai ulang sepenuhnya, perintah start salah, atau server crash | Jalankan perintahnya secara manual dan baca keluaran galat |
| Alat muncul tetapi tidak pernah dipanggil | Deskripsi samar | Sebutkan kapan dipakai, tambahkan contoh masukan |
| Galat protokol yang aneh | Ada yang mencetak ke standard output | Cari `print(`; tulis log ke stderr |
| Hasil tidak membantu | Keluaran terlalu panjang atau tanpa label | Kembalikan teks pendek berlabel jelas |
| Rusak setelah pembaruan | MCP dan SDK terus berkembang | Baca ulang dokumentasi versi Anda |

## Lebih dalam: keamanan dan kapan melangkah lebih jauh

Server adalah kode yang bertindak atas nama AI, jadi terapkan kehati-hatian seperti pada program apa pun yang bisa mengakses berkas Anda. Panduan kami tentang [menggunakan AI dengan aman](@guide:safety) dan [agen AI](@guide:agents) membahas lebih jauh. Hal pokok: hak akses seminimal mungkin (satu folder, bukan seluruh disk), mulai dari hanya-baca, persetujuan tetap aktif sampai Anda percaya, jalankan hanya server dari sumber yang Anda kenal setelah membaca kodenya, dan simpan rahasia di environment variable.

Sebelum menambah alat kedua, lakukan pemeriksaan ancaman ini:

1. Apakah ada alat yang sekaligus membaca teks tak tepercaya dan menulis atau mengirim sesuatu? Pisahkan. Teks dalam berkas atau email bisa membawa instruksi yang ditujukan ke model (prompt injection).
2. Apakah setiap argumen divalidasi dan dibatasi?
3. Mungkinkah keluarannya memuat instruksi? Perlakukan keluaran alat sebagai data.
4. Apakah persetujuan tetap aktif untuk apa pun yang mengubah keadaan?

| Kebutuhan | Pilihan lebih baik |
| --- | --- |
| Satu berkas atau skrip lokal untuk sendiri | Server stdio kecil seperti ini |
| Integrasi aplikasi standar | Server yang sudah ada dan Anda percaya, setelah membaca kodenya |
| Pekerjaan terjadwal berbasis aturan | Alur kerja tetap, seperti dalam [tutorial n8n](@guide:n8n-tutorial-beginners) kami |

Langkah berikutnya: tambahkan alat kedua, sediakan berkas sebagai resource, atau tulis templat prompt. [Ikhtisar Claude Code](https://code.claude.com/docs/en/overview) mencantumkan MCP sebagai salah satu cara memperluasnya, dan [beranda dokumentasi MCP](https://modelcontextprotocol.io) menautkan sisanya. Untuk alat gratis buat berlatih, lihat [alat AI gratis terbaik](@guide:best-free-ai-tools).

**Kapan ini tidak berlaku:** Jika Anda hanya ingin server siap pakai, Anda tidak perlu menulisnya sendiri. Dan server stdio di laptop adalah rancangan untuk belajar; server jarak jauh bersama membutuhkan autentikasi, pencatatan log, dan peninjauan jauh melampaui daftar periksa ini.

Sebelum memberi asisten kemampuan baru, baca [daftar periksa desain agen AI](@res:agents), yang membantu Anda memutuskan apa yang boleh dilakukan agen, apa yang perlu persetujuan, dan apa yang harus tetap terlarang.

## Poin penting

- MCP server adalah program kecil yang menyediakan alat, resource, atau prompt bagi aplikasi AI melalui client.
- Mulailah dengan satu alat hanya-baca dan koneksi stdio lokal.
- Nama dan deskripsi alat yang jelas membuat model bisa memakai alat Anda dengan benar.
- Uji dengan alat pengembang sebelum melibatkan asisten, dan ikuti panduan resmi untuk kode terkini.
- Pakai hak akses minimal, biarkan persetujuan aktif, dan anggap semua masukan tak tepercaya.

## Pertanyaan yang sering diajukan

### Apa itu MCP server?

Program yang menyediakan alat, data, atau templat prompt bagi aplikasi AI melalui Model Context Protocol. Aplikasi AI terhubung lewat client, menemukan apa yang ditawarkan server, dan bisa memanggilnya saat relevan.

### Apakah saya harus bisa ngoding untuk membuat MCP server?

Ya, membuat server sendiri memerlukan pemrograman. Memakai server siap pakai mungkin hanya perlu konfigurasi di pengaturan aplikasi. Apa pun pilihannya, baca dulu apa saja yang bisa diakses server itu.

### Apa bedanya MCP server lokal dan jarak jauh?

Server lokal berjalan di mesin Anda sendiri, biasanya lewat transport stdio. Server jarak jauh berjalan di jaringan dan diakses lewat Streamable HTTP, umumnya dengan autentikasi. Tidak ada yang otomatis lebih aman, jadi nilai masing-masing dari siapa yang menjalankannya dan apa yang bisa dijangkaunya.

### Aplikasi AI apa saja yang bisa memakai MCP server?

MCP adalah standar terbuka, dan beberapa host, termasuk Claude Desktop dan Claude Code, disebut dalam dokumentasi resmi. Dukungan berbeda menurut aplikasi dan versi, jadi periksa dokumentasi aplikasi Anda.

### Amankah menghubungkan MCP server ke asisten saya?

Bisa aman, jika Anda membatasi akses, memakai server dari sumber tepercaya, dan membiarkan persetujuan aktif. Risikonya berasal dari apa yang bisa dilakukan server dan konten apa yang dibaca model, bukan dari protokolnya saja.
