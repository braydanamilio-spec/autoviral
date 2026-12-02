---
id: mcp
title: Apa Itu MCP (Model Context Protocol)? Panduan Pemula
description: MCP adalah standar terbuka untuk menghubungkan aplikasi AI ke alat dan data. Pelajari klien, server, tools, resources, prompts, dan dasar keamanannya.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
seo_title: Apa Itu MCP dalam AI? Panduan Pemula
value: A copy-paste minimal MCP server, a threat-to-mitigation table based on the spec's own security principles and a pre-install checklist for third-party servers.
verified: 2026-12-02
---

Kalau kamu mengikuti berita AI, kamu pasti pernah melihat huruf **MCP** di samping kata seperti "konektor", "integrasi", dan "agen". Banyak yang bertanya: apa itu MCP? MCP adalah singkatan dari **Model Context Protocol**. Ini adalah standar terbuka yang [diumumkan Anthropic pada 25 November 2024](https://www.anthropic.com/news/model-context-protocol) untuk memberi aplikasi AI satu cara bersama dalam terhubung ke alat dan data. Sejak itu, banyak perusahaan lain dan proyek open source ikut membangun dukungan untuknya.

Panduan ini menjelaskan MCP tanpa jargon: masalah apa yang dipecahkannya, bagaimana bagian-bagiannya saling terhubung, tiga konsep utamanya, perbedaan server lokal dan remote, serta kebiasaan keamanan yang kamu perlukan sebelum menyambungkan apa pun.

## Apa itu MCP dan masalah yang dipecahkannya

Model bahasa sendirian hanya bisa bekerja dengan teks yang kamu berikan. Agar berguna dalam pekerjaan nyata, ia sering perlu menjangkau ke luar: membaca file, mencari di basis data, memeriksa kalender, membuat tiket. Sebelum ada standar bersama, setiap aplikasi AI membutuhkan integrasi khusus untuk setiap alat. Kalau ada lima aplikasi dan sepuluh alat, bisa ada sampai lima puluh koneksi terpisah yang harus dibangun dan dirawat.

MCP menawarkan "bentuk colokan" yang sama. Sebuah alat dibungkus sekali sebagai **server** MCP, dan aplikasi AI mana pun yang mendukung MCP bisa memakainya. [Spesifikasinya](https://modelcontextprotocol.io/specification/latest) menjelaskan pesan JSON-RPC 2.0 antara host, klien, dan server, dan terinspirasi dari Language Server Protocol. Analogi yang populer adalah port universal: alih-alih kabel berbeda untuk setiap perangkat, kamu memakai satu konektor standar.

## Arsitektur dasar

MCP punya tiga peran:

- **Aplikasi host atau klien**: aplikasi AI yang kamu pakai, seperti asisten chat, alat pemrograman, atau kerangka kerja agen. Di dalamnya ada **klien** MCP yang berbicara dengan server.
- **Server**: program kecil yang membuka kemampuan dari sebuah alat atau sumber data, seperti sistem file, basis data, kalender, atau pelacak proyek.
- **Model**: ia memutuskan, berdasarkan permintaanmu, apakah akan memakai apa yang ditawarkan server.

Alurnya seperti ini:

1. Kamu menghubungkan (mengonfigurasi) sebuah server di aplikasi AI-mu.
2. Aplikasi bertanya kepada server apa yang ia tawarkan.
3. Ketika kamu membuat permintaan, model bisa memilih untuk memanggil sebuah kemampuan.
4. Aplikasi mengirim panggilan itu ke server dan mengembalikan hasilnya ke model.
5. Model memakai hasil itu untuk menjawabmu.

Banyak aplikasi meminta persetujuanmu sebelum sebuah panggilan dijalankan. Biarkan langkah persetujuan itu menyala sampai kamu benar-benar paham apa yang dilakukan sebuah server.

## Tiga konsep inti

Server MCP bisa menawarkan tiga jenis hal:

| Konsep | Apa itu | Contoh sederhana |
| --- | --- | --- |
| **Tools** | Tindakan yang bisa diminta model untuk dijalankan | "Buat acara kalender," "jalankan kueri basis data" |
| **Resources** | Data yang bisa dibaca aplikasi sebagai konteks | Sebuah file, dokumen, atau rekaman basis data |
| **Prompts** | Templat prompt yang bisa dipakai ulang dan dipilih pengguna | "Ringkas laporan ini dalam format standar" |

Patokan mudahnya: **tools melakukan sesuatu, resources memberi informasi, prompts memberi titik awal.** Satu server bisa menawarkan salah satunya atau ketiganya. Tidak semua aplikasi AI mendukung semua konsep, jadi cek dokumentasi aplikasi yang kamu pakai.

## Server lokal versus server remote

Server bisa berjalan di dua tempat:

- **Server lokal** berjalan di komputermu sendiri, sering dijalankan oleh aplikasi AI-mu. Cocok untuk bekerja dengan file atau alat lokalmu. Ia mungkin punya akses ke apa pun yang bisa dijangkau akun penggunamu, jadi hati-hati dengan apa yang boleh disentuhnya.
- **Server remote** berjalan di internet, biasanya dioperasikan oleh penyedia layanan. Kamu terhubung lewat jaringan, sering dengan layar login atau izin. Ini praktis untuk layanan online, tetapi kamu mempercayakan permintaan dan datamu kepada penyedia itu.

Tidak ada yang otomatis lebih aman. Pertanyaan yang tepat: siapa yang menulis server ini, apa yang bisa diaksesnya, dan apa yang dilakukannya dengan dataku?

## Apa yang bisa dilakukan dengan MCP?

Beberapa contoh sehari-hari yang bisa dilakukan asisten berkemampuan MCP, tergantung server yang kamu sambungkan:

- membaca dan meringkas file dari folder yang kamu pilih
- mencari informasi di situs dokumentasi
- menjalankan kueri ke basis data dalam mode hanya-baca
- membuat atau memperbarui tugas di alat manajemen proyek
- membantu asisten pemrograman memeriksa sebuah repositori

MCP adalah salah satu cara [agen AI](@guide:agents) mendapatkan tangan dan matanya. Alat seperti [Claude Code](@guide:claude-code) bisa memakai server MCP untuk memperluas kemampuannya. MCP juga melengkapi [RAG](@guide:rag): sebuah server bisa menjadi jembatan tempat asisten mengambil data yang relevan.

## Keamanan: bagian yang jangan dilewatkan

Memberi AI akses ke alat berarti memberinya kekuatan untuk bertindak, jadi terapkan kehati-hatian yang sama seperti pada perangkat lunak apa pun yang punya akses ke akunmu (panduan [memakai AI dengan aman](@guide:safety) membahas kebiasaan umumnya).

### Terapkan hak akses minimal

Beri tiap server akses sekecil yang ia butuhkan. Pilih akses hanya-baca bila mungkin. Batasi server file pada satu folder, bukan seluruh disk. Gunakan akun atau token dengan izin sempit, dan hindari menghubungkan akun administrator utama.

### Percayai hanya server yang kamu percaya

Server adalah kode yang bisa berjalan di mesinmu atau menangani datamu. Pasang server hanya dari sumber yang kamu kenal, baca izin yang diminta, dan cek dokumentasi terbaru proyeknya. Waspadai paket asing dengan nama yang menarik.

### Waspadai prompt injection

Teks yang dibaca model bisa memuat instruksi tersembunyi, misalnya di halaman web, email, atau dokumen. Ini disebut **prompt injection**. Jika asisten membaca konten yang tidak tepercaya dan juga memiliki alat yang kuat, penyerang bisa mencoba menipunya agar menyalahgunakan alat itu. Kurangi risikonya dengan:

- membiarkan permintaan persetujuan tetap aktif untuk tindakan sensitif
- tidak menggabungkan konten tak tepercaya dengan akses ke data pribadi dan kemampuan mengirimkannya keluar
- meninjau apa yang akan dilakukan asisten sebelum kamu mengizinkannya

### Lindungi rahasia

Jauhkan kunci dan token dari prompt dan dokumen bersama. Gunakan opsi konfigurasi aman yang disediakan aplikasi atau server, dan cabut akses yang tidak lagi dipakai.

### Jaga tetap rapi

Nonaktifkan server yang tidak kamu pakai, tinjau daftar yang terhubung sesekali, dan cek dokumentasi terbaru penyedia untuk pembaruan dan pemberitahuan keamanan.

## Cara aman untuk memulai

1. Pilih satu kasus pemakaian berisiko rendah, misalnya membaca folder berisi catatan yang tidak sensitif.
2. Pilih server dari sumber yang kamu kenal dan baca dokumentasinya.
3. Berikan akses hanya-baca dengan cakupan yang sempit.
4. Biarkan persetujuan manual tetap aktif.
5. Uji dengan data yang tidak berbahaya dan perhatikan apa yang diminta asisten untuk dilakukan.
6. Perluas langkah demi langkah hanya jika kamu sudah nyaman.

## Pembahasan lebih dalam: server minimal, model ancaman, dan daftar periksa

MCP adalah pipanya; [agen AI](@guide:agents) adalah pemakainya. Berikut bentuk paling singkat yang berguna.

### Server minimal (Python, stdio)

[Panduan cepat resmi](https://modelcontextprotocol.io/docs/develop/build-server) memasang `mcp[cli]` dengan `uv`, membutuhkan Python 3.10 ke atas, dan meminta SDK Python 2.0.0 ke atas. Nama kelas SDK berubah antarversi, jadi **cek dokumentasi terbaru** sebelum menyalin.

```python
# Sketsa berdasarkan panduan cepat resmi. Nama dalam tanda kutip adalah placeholder.
from mcp.server import MCPServer

mcp = MCPServer("notes-demo")          # nama server yang tampil di klien

@mcp.tool()
async def word_count(text: str) -> str:
    """Hitung jumlah kata dalam sebuah teks."""   # deskripsi ini dibaca oleh model
    return str(len(text.split()))

if __name__ == "__main__":
    mcp.run(transport="stdio")          # server lokal yang dijalankan aplikasi AI
```

Panduan cepat itu mengingatkan bahwa server stdio tidak boleh menulis ke stdout (jadi tidak ada `print()`), karena itu merusak pesan JSON-RPC. Catat log ke stderr.

### Ancaman dan mitigasi

[Prinsip keamanan dalam spesifikasi](https://modelcontextprotocol.io/specification/latest) menyatakan pengguna harus memberi persetujuan sebelum data dibagikan atau alat apa pun dipanggil, bahwa alat mewakili eksekusi kode sembarang, dan bahwa deskripsi alat harus dianggap tidak tepercaya kecuali servernya tepercaya. Protokol tidak bisa memaksakan ini, jadi host dan kamulah yang harus menegakkannya.

| Risiko | Contoh | Mitigasi |
| --- | --- | --- |
| Cakupan terlalu luas | Server file diarahkan ke seluruh disk | Satu folder, hanya-baca |
| Teks alat tak tepercaya | Deskripsi atau hasil berisi instruksi tersembunyi | Hanya sumber tepercaya, persetujuan tetap aktif |
| Prompt injection lewat konten | Halaman web yang dibaca asisten | Jangan gabungkan input tak tepercaya, data pribadi, dan alat pengirim keluar |
| Kewenangan berlebih | Alat yang bisa menghapus atau membayar | Pisahkan alat baca dan tulis, wajibkan konfirmasi |
| Kebocoran rahasia | Token di konfigurasi yang dibagikan | Variabel lingkungan, token sempit berumur pendek |

Semua ini berkaitan dengan entri seperti Prompt Injection dan Excessive Agency dalam [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/).

### Daftar periksa sebelum memasang

1. Siapa yang memeliharanya, dan bisakah kamu membaca kode sumbernya?
2. Izin atau cakupan persis apa yang ia minta?
3. Apakah ia berjalan lokal dengan hak penggunamu, atau jarak jauh sehingga datamu keluar dari mesin?
4. Bisakah kamu mulai dengan akun percobaan dan akses hanya-baca?
5. Apakah kamu tahu cara menghapusnya dan mencabut tokennya?

**Kapan saran ini TIDAK berlaku:** kalau kamu hanya memakai konektor bawaan aplikasi terkelola dengan kebijakan yang diatur admin, sebagian besar hal ini sudah ditangani untukmu, meski prinsip hak akses minimal tetap berlaku. Dan untuk tugas sekali jalan, skrip biasa atau panggilan API mungkin lebih sederhana daripada MCP.

## Poin penting

- MCP adalah standar terbuka, diperkenalkan Anthropic pada akhir 2024, untuk menghubungkan aplikasi AI (klien) ke alat dan data (server).
- Ia menggantikan banyak integrasi khusus dengan satu cara koneksi yang sama.
- Server bisa menawarkan tools (tindakan), resources (data), dan prompts (templat).
- Server lokal berjalan di mesinmu; server remote berjalan secara online. Tidak ada yang otomatis aman.
- Terapkan hak akses minimal, percayai hanya server yang kamu percaya, waspadai prompt injection, dan biarkan persetujuan tetap aktif.

**Sumber (diperiksa 2026-12-02)**

- [Introducing the Model Context Protocol, Anthropic, 25 Nov 2024](https://www.anthropic.com/news/model-context-protocol)
- [Spesifikasi MCP](https://modelcontextprotocol.io/specification/latest)
- [Build an MCP server, panduan cepat resmi](https://modelcontextprotocol.io/docs/develop/build-server)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

## Pertanyaan yang sering diajukan

### Apakah MCP hanya untuk Claude?

Tidak. Anthropic yang memperkenalkannya, tetapi ini adalah standar terbuka dan aplikasi serta alat AI lain bisa mendukungnya. Cek dokumentasi tiap aplikasi untuk melihat apa yang didukung.

### Apakah saya perlu bisa coding untuk memakai MCP?

Tidak selalu. Banyak aplikasi memungkinkan kamu menambahkan server siap pakai lewat pengaturan. Membangun server sendiri memang membutuhkan kemampuan pemrograman.

### Apa bedanya MCP dengan API?

API adalah antarmuka khusus untuk satu layanan. MCP adalah protokol bersama yang memungkinkan aplikasi AI menemukan dan memakai kemampuan dari banyak server dengan cara yang konsisten, dan sebuah server sering membungkus API di bawahnya.

### Apakah MCP aman?

Protokolnya hanyalah cara menghubungkan hal-hal, jadi keamanan bergantung pada server yang kamu pilih, izin yang kamu berikan, dan pengaturanmu. Terapkan hak akses minimal dan biarkan persetujuan tetap aktif.

### Apa itu prompt injection?

Yaitu ketika teks yang dibaca AI, seperti halaman web atau email, memuat instruksi yang mencoba membuat AI melakukan sesuatu yang tidak kamu minta. Ini alasan yang baik untuk berhati-hati dengan alat yang kuat dan konten yang tidak tepercaya.
