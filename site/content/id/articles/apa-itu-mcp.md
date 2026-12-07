---
id: mcp
title: Apa Itu MCP (Model Context Protocol)? Panduan Pemula
description: MCP adalah standar terbuka untuk menghubungkan aplikasi AI ke alat dan data. Pelajari klien, server, tools, resources, prompts, dan dasar keamanannya.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
seo_title: Apa Itu MCP dalam AI? Panduan Pemula
value: Server MCP minimal siap salin, tabel ancaman dan mitigasinya berdasarkan prinsip keamanan dari spesifikasi sendiri, dan daftar periksa sebelum memasang server pihak ketiga.
verified: 2026-12-02
format: explainer-deep
opening: mistake
---

Kesalahan pertama yang paling sering terjadi pada MCP kira-kira begini: Anda menemukan server file, mengarahkannya ke seluruh folder home, mematikan permintaan persetujuan "biar tidak repot klik", lalu menyuruh asisten "rapikan semuanya". Tidak ada yang menghentikan Anda di level protokol, karena MCP itu pipa, bukan sistem keamanan. Supaya tidak jatuh ke kesalahan itu, Anda perlu gambaran jelas tentang apa itu MCP dan di mana letak tiap bagiannya. Itulah yang dibangun panduan ini, mulai dari satu perumpamaan sampai detail di tingkat kabel.

**MCP** adalah singkatan dari **Model Context Protocol**. Ini standar terbuka yang [diumumkan Anthropic pada 25 November 2024](https://www.anthropic.com/news/model-context-protocol) agar aplikasi AI punya satu cara bersama untuk terhubung ke alat dan data. Sejak itu, banyak perusahaan dan proyek sumber terbuka lain ikut mendukungnya.

## Satu perumpamaan: colokan serbaguna

Sebelum ada standar bersama, setiap aplikasi AI membutuhkan integrasi khusus untuk setiap alat. Dengan lima aplikasi dan sepuluh alat, bisa ada sampai lima puluh sambungan terpisah yang harus dibuat dan dirawat. Bayangkan laptop dengan lubang colokan berbeda untuk setiap perangkat yang Anda punya. MCP adalah satu lubang standar: bungkus sebuah alat sekali sebagai server MCP, dan aplikasi mana pun yang paham MCP bisa memakainya. [Spesifikasinya](https://modelcontextprotocol.io/specification/latest) menyebut pesan memakai JSON-RPC 2.0 dan desainnya terinspirasi dari Language Server Protocol.

Perumpamaan ini punya batas yang perlu diingat: colokan hanya memindahkan data, tidak lebih. Ia tidak menentukan apakah perangkat di ujung sana layak dipercaya.

## Gambarnya, dalam kata-kata

```
  ANDA
   |  bertanya, menyetujui atau menolak
   v
+--------------------------+        +-------------------+
| HOST (aplikasi AI)       |        | MODEL             |
|  +--------------------+  | <----> | memutuskan perlu  |
|  | KLIEN MCP          |  |        | tidaknya pakai    |
|  +---------+----------+  |        | sebuah alat       |
+------------|-------------+        +-------------------+
             |  pesan JSON-RPC 2.0
             |  (lokal: stdio  |  jarak jauh: jaringan)
             v
+--------------------------+
| SERVER MCP               |   menyediakan: tools / resources / prompts
|  membungkus sistem file, |
|  basis data, kalender... |
+--------------------------+
```

Alurnya lima langkah. Anda mengatur sebuah server di aplikasi AI. Aplikasi menanyakan ke server apa yang ia tawarkan. Saat Anda membuat permintaan, model bisa memilih memanggil satu kemampuan. Aplikasi meneruskan panggilan itu ke server dan mengembalikan hasilnya ke model. Model memakai hasil itu untuk menjawab Anda. Banyak aplikasi meminta persetujuan Anda sebelum panggilan dijalankan: biarkan tetap aktif sampai Anda benar-benar paham servernya.

## Isi kotaknya: tiga hal yang ditawarkan server

| Konsep | Apa itu | Siapa yang mengendalikan | Contoh sederhana |
| --- | --- | --- | --- |
| **Tools** | Aksi yang bisa diminta model untuk dijalankan | Model mengusulkan, Anda menyetujui | "Buat acara kalender", "jalankan kueri basis data" |
| **Resources** | Data yang bisa dibaca aplikasi sebagai konteks | Aplikasi atau pengguna memilihnya | Sebuah file, dokumen, atau catatan basis data |
| **Prompts** | Templat prompt yang bisa dipakai ulang | Pengguna memilih salah satu | "Ringkas laporan ini dengan format standar" |

Pegangan mudahnya: **tools melakukan sesuatu, resources memberi informasi, prompts memberi titik awal.** Sebuah server bisa menawarkan satu atau ketiganya, dan tidak semua aplikasi mendukung semua konsep, jadi cek dokumentasi aplikasi yang Anda pakai.

Server juga berjalan di dua tempat. **Server lokal** berjalan di komputer Anda sendiri, sering dijalankan oleh aplikasinya, dan bisa menjangkau apa pun yang bisa dijangkau akun pengguna Anda. **Server jarak jauh** berjalan di internet, biasanya dioperasikan sebuah penyedia, sehingga Anda mempercayakan permintaan dan data Anda kepada penyedia itu. Tidak ada yang otomatis lebih aman. Tanyakan: siapa yang menulis server ini, apa yang bisa diaksesnya, dan apa yang dilakukannya dengan data Anda? Dalam praktik, MCP adalah salah satu cara [agen AI](@guide:agents) mendapat tangan dan mata, alat seperti [Claude Code](@guide:claude-code) bisa memakai server untuk memperluas kemampuannya, dan sebuah server bisa menjadi jembatan bagi asisten untuk mengambil data, melengkapi [RAG](@guide:rag).

## Server minimal (Python, stdio)

[Quickstart resminya](https://modelcontextprotocol.io/docs/develop/build-server) memasang `mcp[cli]` dengan `uv`, membutuhkan Python 3.10 atau lebih baru, dan menyarankan memakai Python SDK 2.0.0 atau lebih baru. Nama kelas SDK pernah berubah antarversi, jadi **cek dokumentasi terbaru** sebelum menyalin.

```python
# Sketsa berdasarkan quickstart resmi. Nama dalam tanda kutip hanyalah placeholder.
from mcp.server import MCPServer

mcp = MCPServer("notes-demo")          # nama server yang tampil di klien

@mcp.tool()
async def word_count(text: str) -> str:
    """Hitung jumlah kata dalam sebuah teks."""   # deskripsi ini dibaca model
    return str(len(text.split()))

if __name__ == "__main__":
    mcp.run(transport="stdio")          # server lokal yang dijalankan aplikasi AI
```

Dua detail menunjukkan bagaimana bagian-bagiannya tersambung. Docstring menjadi deskripsi alat yang dibaca model, itulah sebabnya spesifikasi memperlakukan deskripsi sebagai masukan yang tak tepercaya dari server yang tak tepercaya. Lalu quickstart mengingatkan bahwa server stdio tidak boleh menulis ke stdout (jadi jangan pakai `print()`), karena itu merusak pesan JSON-RPC. Catat log ke stderr sebagai gantinya. Untuk membangunnya secara lengkap, ikuti [tutorial server MCP](@guide:mcp-server-tutorial) kami.

## Tempat perumpamaannya patah: bagian dalam keamanan

[Prinsip keamanan](https://modelcontextprotocol.io/specification/latest) dalam spesifikasi menyatakan pengguna harus memberi persetujuan sebelum data dibagikan atau alat dipanggil, bahwa alat berarti eksekusi kode sembarang, dan bahwa deskripsi alat harus dianggap tak tepercaya kecuali servernya tepercaya. Protokol tidak bisa memaksakan hal ini, jadi host dan kamulah yang harus. Kebiasaan umumnya ada di [panduan menggunakan AI dengan aman](@guide:safety), dan karena hasil alat bisa memuat klaim keliru, ingat juga [halusinasi AI](@guide:hallucination).

| Risiko | Contoh | Mitigasi |
| --- | --- | --- |
| Cakupan terlalu luas | Server file diarahkan ke seluruh disk | Satu folder saja, hanya-baca |
| Teks alat tak tepercaya | Deskripsi atau hasil dengan instruksi tersembunyi | Hanya sumber tepercaya, persetujuan tetap aktif |
| Prompt injection lewat konten | Halaman web yang dibaca asisten | Jangan gabungkan masukan tak tepercaya, data pribadi, dan alat pengirim keluar |
| Kewenangan berlebih | Alat yang bisa menghapus atau membayar | Pisahkan alat baca dan tulis, wajibkan konfirmasi |
| Rahasia bocor | Token di berkas konfigurasi yang dibagikan | Variabel lingkungan, token sempit berumur pendek |

**Prompt injection** adalah teks yang dibaca model, di halaman web, email, atau dokumen, yang berisi instruksi untuk membuatnya melakukan sesuatu yang tidak Anda minta. Risiko ini sepadan dengan entri seperti Prompt Injection dan Excessive Agency di [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).

Sebelum memasang server pihak ketiga, jawab lima pertanyaan: siapa yang merawatnya dan bisakah Anda membaca kodenya; izin atau cakupan persis apa yang diminta; apakah ia berjalan lokal dengan hak pengguna Anda atau jarak jauh sehingga data Anda keluar dari mesin; apakah Anda bisa mulai dengan akun percobaan dan akses hanya-baca; dan apakah Anda tahu cara menghapusnya serta mencabut tokennya. Lalu mulai kecil: satu kasus berisiko rendah seperti folder catatan yang tidak sensitif, akses hanya-baca, persetujuan manual aktif, data uji yang tidak berbahaya, lalu perluas bertahap.

**Kapan ini tidak berlaku:** kalau Anda hanya memakai konektor bawaan sebuah aplikasi yang kebijakannya diatur administrator, sebagian besar hal di atas sudah ditangani untuk Anda, meski prinsip hak akses minimum tetap berlaku. Untuk tugas sekali jalan, skrip biasa atau panggilan API mungkin lebih sederhana daripada MCP.

Berencana memberi asisten sejumlah alat? Unduh [daftar periksa desain agen](@res:agents) gratis kami dan telusuri tujuan, alat, batasan, dan titik tinjau sebelum menyambungkan apa pun.

## Poin penting

- MCP adalah standar terbuka, diperkenalkan Anthropic pada November 2024, untuk menghubungkan aplikasi AI (klien) ke alat dan data (server).
- Ia menggantikan banyak integrasi khusus dengan satu cara sambung yang sama.
- Server bisa menawarkan tools (aksi), resource (data), dan prompt (templat).
- Server lokal berjalan di mesin Anda; server jarak jauh berjalan secara online. Tidak ada yang otomatis aman.
- Terapkan hak akses minimum, percayai hanya server yang Anda percaya, waspadai prompt injection, dan biarkan persetujuan tetap aktif.

## Sumber

**Terakhir diverifikasi: 2026-12-02.**

- [Introducing the Model Context Protocol, Anthropic, 25 Nov 2024](https://www.anthropic.com/news/model-context-protocol)
- [Spesifikasi MCP](https://modelcontextprotocol.io/specification/latest)
- [Build an MCP server, quickstart resmi](https://modelcontextprotocol.io/docs/develop/build-server)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

## Pertanyaan yang sering diajukan

### Apakah MCP hanya untuk Claude?

Tidak. Anthropic yang memperkenalkannya, tetapi ini standar terbuka dan aplikasi serta alat AI lain bisa mendukungnya. Cek dokumentasi tiap aplikasi untuk tahu apa yang didukung.

### Apakah saya perlu bisa coding untuk memakai MCP?

Tidak selalu. Banyak aplikasi memungkinkan Anda menambah server siap pakai lewat pengaturan. Membuat server sendiri memang butuh kemampuan pemrograman.

### Apa bedanya MCP dengan API?

API adalah antarmuka khusus untuk satu layanan. MCP adalah protokol bersama yang memungkinkan aplikasi AI menemukan dan memakai kemampuan dari banyak server secara konsisten, dan server sering membungkus sebuah API di bawahnya.

### Apakah MCP aman?

Protokol hanyalah cara menghubungkan, jadi keamanan bergantung pada server yang Anda pilih, izin yang Anda berikan, dan pengaturan Anda. Terapkan hak akses minimum dan biarkan persetujuan tetap aktif.

### Apa itu prompt injection?

Yaitu ketika teks yang dibaca AI, seperti halaman web atau email, berisi instruksi yang berusaha membuat AI melakukan hal yang tidak Anda minta. Ini alasan bagus untuk berhati-hati dengan alat yang berkuasa dan konten yang tak tepercaya.
