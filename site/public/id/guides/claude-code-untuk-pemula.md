# Claude Code untuk Pemula: Panduan Sesi Pertama

> Apa itu Claude Code, cara instal dan memulainya, perintah serta kebiasaan terpenting, dan cara tetap aman saat ia mengedit file kamu.

Claude Code adalah asisten pemrograman dari Anthropic. Panduan ini memakai versi terminal (tersedia juga di aplikasi desktop, web, dan IDE). Berbeda dengan jendela chat tempat kamu menyalin dan menempel kode bolak-balik, Claude Code bisa **membaca proyekmu, mengedit file, menjalankan perintah dan tes**, lalu menjelaskan apa yang sudah dikerjakannya, sambil meminta izinmu untuk tindakan yang penting. Panduan ini merangkum semua yang kamu butuhkan agar sesi pertama berjalan tenang dan produktif. Fitur dan perintah terus berkembang, jadi anggap dokumentasi resmi sebagai sumber kebenaran dan pakai artikel ini sebagai peta.

## Apa itu Claude Code, dan apa yang bukan

Claude Code adalah [agen AI](https://aistepguide.com/id/guides/agen-ai-adalah/) yang dikhususkan untuk pekerjaan perangkat lunak. Kamu menjelaskan tujuan dengan bahasa sehari-hari, lalu ia memutuskan sendiri file mana yang dibuka, apa yang diubah, dan perintah apa yang dijalankan, terus berulang sampai ia merasa tugasnya selesai.

Claude Code cocok untuk:

- menjelaskan basis kode yang belum kamu kenal
- memperbaiki bug ketika kamu menggambarkan gejalanya
- menambah fitur kecil atau menulis tes
- refactor berulang di banyak file
- menyusun draf pesan commit dan dokumentasi

Claude Code **bukan** jaminan kode yang benar. Perlakukan hasilnya seperti pekerjaan rekan junior yang sangat cepat: berguna, sering benar, dan selalu layak diperiksa ulang.

## Sebelum mulai

Kamu membutuhkan:

1. **Komputer dengan terminal** (macOS, Linux, atau Windows dengan pengaturan yang didukung).
2. **Folder proyek**, sebaiknya dikelola dengan Git, supaya setiap perubahan mudah ditinjau dan dibatalkan.
3. **Akun yang mencakup Claude Code**: menurut [quickstart](https://code.claude.com/docs/en/quickstart), yaitu langganan Claude (Pro, Max, Ultra, Team, atau Enterprise), akun Claude Console, atau penyedia cloud yang didukung. Paket dan batas pemakaian bisa berubah, jadi cek dokumentasi terbaru.

Memakai Git adalah jaring pengaman terbaik. Lakukan commit sebelum mulai, dan kamu selalu bisa membandingkan atau mengembalikan kondisi semula.

## Cara instal dan memulai Claude Code

Cara instalasi dijelaskan di halaman resmi Claude Code milik Anthropic dan sudah beberapa kali berubah, dengan opsi seperti installer bawaan dan paket npm. Per 2026-12-02, [quickstart](https://code.claude.com/docs/en/quickstart) mencantumkan installer bawaan sebagai yang direkomendasikan, dan perintahnya bisa berubah, jadi pastikan di sana sebelum menyalin. Setelah terpasang, cek dengan `claude --version`, lalu mulai:

```
cd path/ke/proyek-kamu
claude
```

Saat pertama dijalankan, kamu akan dipandu untuk masuk ke akunmu. Setelah itu muncul kolom tempat kamu mengetik permintaan dengan bahasa biasa.

## Sesi pertamamu, langkah demi langkah

### 1. Minta ia menjelaskan proyek

Mulailah dengan mode baca saja. Coba ketik: "Berikan gambaran umum proyek ini: apa fungsinya, bagaimana strukturnya, dan cara menjalankannya." Langkah ini menunjukkan bagaimana Claude Code membaca file dan apakah ia memahami basis kodemu.

### 2. Jalankan `/init`

Perintah `/init` menganalisis proyek dan membuat file bernama **CLAUDE.md**. File ini berisi instruksi tetap untuk proyekmu: cara build dan tes, konvensi penulisan kode, folder yang penting, serta aturan seperti "jangan pernah mengedit file hasil generate". Claude Code membacanya di awal sesi, jadi fungsinya seperti catatan permanen. Tinjau dan edit isinya. Catatan yang singkat dan akurat lebih berguna daripada catatan panjang.

### 3. Lakukan satu perubahan kecil

Minta sesuatu yang berisiko rendah: "Tambahkan unit test untuk fungsi yang mem-parsing tanggal" atau "Ganti nama variabel ini di seluruh proyek." Perhatikan apa yang ia usulkan.

### 4. Baca setiap permintaan izin

Claude Code bertanya dulu sebelum mengedit file atau menjalankan perintah, kecuali kamu sudah mengizinkannya. Baca setiap permintaan. Kamu bisa menyetujui sekali, menyetujui untuk satu sesi, atau menolak dan menjelaskan apa yang kamu inginkan. Paling hati-hati dengan perintah yang menghapus sesuatu, memasang paket, mengubah pengaturan sistem, atau mengakses jaringan.

### 5. Periksa hasilnya sendiri

Jalankan tesnya. Baca perubahan dengan `git diff`. Minta Claude menjelaskan bagian yang belum kamu pahami. Kalau perubahannya salah, sebutkan dengan spesifik apa yang salah.

## Perintah yang perlu dipelajari lebih dulu

Perintah diketik dengan awalan garis miring. Daftar persisnya berbeda antarversi, jadi ketik `/help` untuk melihat apa yang tersedia di versimu. Perintah berikut umumnya berguna:

| Perintah | Fungsinya |
| --- | --- |
| `/help` | Menampilkan perintah yang tersedia |
| `/init` | Membuat CLAUDE.md awal untuk proyek |
| `/clear` | Mengosongkan percakapan agar tugas baru mulai dari nol |
| `/compact` | Meringkas percakapan untuk membebaskan ruang |
| `/model` | Memilih model yang dipakai |

Terminalmu mungkin juga memungkinkan peralihan ke **mode rencana (plan mode)**, di mana Claude mengusulkan rencana dan menunggu persetujuanmu sebelum mengubah apa pun. Mode ini sangat bagus untuk tugas yang lebih besar. Cek dokumentasi untuk pintasan keyboard dan perilakunya yang terbaru.

## Prompt yang bekerja dengan baik

Semua yang kami bahas di panduan [cara menulis prompt yang lebih baik](https://aistepguide.com/id/guides/cara-menulis-prompt-ai/) juga berlaku di sini. Untuk kode, tambahkan hal berikut:

- **Tujuan dan gejala**: "Login gagal dengan error 500 ketika email mengandung tanda plus."
- **Cara memverifikasi**: "Jalankan tes di `tests/auth` setelah perubahan."
- **Batasan**: "Jangan ubah API publik" atau "Hanya sentuh file di `src/billing`."
- **File rujukan**: sebutkan nama file yang relevan supaya ia tidak perlu mencari secara membabi buta.

Untuk tugas besar, minta rencana dulu: "Usulkan rencana beserta file yang akan kamu ubah. Jangan edit apa pun dulu."

## Mengelola konteks dan biaya

Claude Code bekerja di dalam [jendela konteks](https://aistepguide.com/id/guides/jendela-konteks-ai-dijelaskan/), dan sesi yang panjang akan memenuhinya dengan isi file, keluaran perintah, dan pesan-pesan sebelumnya. Pemakaian juga dihitung dalam [token](https://aistepguide.com/id/guides/apa-itu-token-ai/) terhadap paket atau tagihan API kamu. Kebiasaan yang membantu:

- Pakai `/clear` ketika berpindah ke tugas yang tidak berkaitan.
- Pakai `/compact` ketika tugas panjang masih berjalan tetapi riwayatnya sudah menumpuk.
- Jaga CLAUDE.md tetap ringkas, karena file ini sering dimuat. Sistem di balik alat semacam ini memakai [prompt caching](https://aistepguide.com/id/guides/prompt-caching-adalah/) agar konteks yang berulang tetap murah, jadi catatan proyek yang stabil ikut membantu.
- Minta pekerjaan yang terfokus pada file tertentu, bukan "perbaiki semuanya".

## Daftar periksa keamanan

- Bekerjalah di repositori Git dan lakukan commit sebelum perubahan besar.
- Jangan simpan rahasia seperti API key di file yang bisa dibaca alat ini, kecuali kamu memang siap dengan risikonya. Gunakan environment variable dan pengelola rahasia, lalu masukkan file rahasia ke daftar ignore.
- Baca perintah sebelum menyetujuinya, terutama yang mengandung `rm`, `sudo`, `curl | sh`, atau instalasi paket.
- Coba eksperimen berisiko di branch terpisah atau salinan proyek sekali pakai.
- Berhati-hatilah ketika alat membaca konten yang tidak tepercaya, seperti issue atau halaman web, karena isinya bisa memuat teks yang mencoba mengarahkan perilakunya.
- Tinjau setiap diff sebelum commit atau deploy.

## Kesalahan umum pemula

1. **Meminta terlalu banyak sekaligus.** Pecah pekerjaan menjadi langkah kecil yang bisa dites.
2. **Melewatkan CLAUDE.md.** Tanpa catatan, kamu mengulang instruksi yang sama di setiap sesi.
3. **Menyetujui semuanya tanpa membaca.** Permintaan izin adalah titik kendalimu.
4. **Tidak menjalankan tes.** Asisten bisa saja bilang kodenya berfungsi. Buktikan sendiri.
5. **Tidak pernah memulai dari awal.** Sesi yang panjang dan berantakan akan melenceng. Kosongkan percakapan dan tegaskan kembali tujuanmu.

## Pembahasan lebih dalam: memori, izin, dan batasan

Panduan ini membahas sesi pertama. Untuk menghubungkan alat eksternal, lihat [panduan MCP](https://aistepguide.com/id/guides/apa-itu-mcp/).

**CLAUDE.md adalah konteks, bukan penegakan aturan.** [Dokumentasi memori](https://code.claude.com/docs/en/memory) Anthropic menyebut file ini diperlakukan sebagai konteks; untuk memblokir sebuah tindakan apa pun keputusan model, kamu butuh hook atau aturan izin. Mereka juga menyarankan setiap file di bawah sekitar 200 baris. Templat awal (placeholder dalam kurung siku):

```markdown
# Catatan proyek
## Perintah
- Tes: [perintah tesmu]
- Lint: [perintah lintmu]
## Aturan
- Jangan edit [folder hasil generate]/
- Tanya dulu sebelum menambah dependensi
```

**Aturan izin.** [Dokumentasi izin](https://code.claude.com/docs/en/permissions) menjelaskan aturan allow, ask, dan deny, diperiksa dengan urutan deny, ask, allow, sehingga deny selalu menang. Contoh berdasarkan sintaks dari dokumentasinya (lokasi file dan kunci bisa berubah, jadi cek dokumentasinya):

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

Taruh `*` setelah subperintah: dokumentasi memperingatkan bahwa `Bash(git * main)` juga cocok dengan opsi git yang tidak kamu maksudkan.

**Daftar jebakan**

- Mengizinkan pola luas seperti `Bash(git *)` hanya agar tidak ditanya terus. Itu mengizinkan setiap subperintah git.
- Menyimpan rahasia di file yang bisa dibaca alat.
- Sesi panjang: menurut dokumentasi, setiap sesi dimulai dengan jendela konteks baru, jadi aturan yang harus awet ditaruh di CLAUDE.md, bukan di chat.
- Memercayai "tes lulus" tanpa menjalankannya sendiri.

**Cek instalasi.** [Quickstart](https://code.claude.com/docs/en/quickstart) mencantumkan installer bawaan untuk macOS, Linux, dan WSL (`curl -fsSL https://claude.ai/install.sh | bash`), plus varian Homebrew, WinGet, dan Windows. Verifikasi dengan `claude --version`. Perhatikan bahwa `curl | bash` menjalankan skrip dari jarak jauh, jadi baca dulu bila kebijakanmu mengharuskan. Tekan `Shift+Tab` untuk berganti mode izin, menurut halaman yang sama. Untuk kebiasaan keamanan lebih luas, lihat [panduan keamanan AI](https://aistepguide.com/id/guides/menggunakan-ai-dengan-aman/).

**Kapan saran ini TIDAK berlaku.** Kalau kamu tidak memakai terminal, Claude Code juga ada di aplikasi desktop, web, dan integrasi IDE, tempat langkah-langkahnya berbeda. Kalau tim kamu memakai pengaturan terkelola, aturan administrator bisa menimpa aturanmu.

## Poin penting

- Claude Code adalah agen terminal yang membaca, mengedit, dan menjalankan kode dengan izinmu.
- Pakai Git, mulai dengan mode baca saja, jalankan `/init`, dan buat perubahan kecil dulu.
- Pelajari `/help`, `/clear`, `/compact`, `/model`, dan coba mode rencana untuk pekerjaan yang lebih besar.
- Konteks dan token adalah anggaran. Jaga sesi tetap terfokus.
- Selalu tinjau diff dan hasil tes sendiri.

Unduh [lembar contekan Claude Code](https://aistepguide.com/id/resources/panduan-cepat-claude-code/) gratis di bawah ini untuk menyimpan hal-hal penting di samping terminalmu.

### Sumber (diperiksa 2026-12-02)

- [Quickstart Claude Code](https://code.claude.com/docs/en/quickstart)
- [Cara Claude mengingat proyekmu (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Konfigurasi izin](https://code.claude.com/docs/en/permissions)
- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)

## Pertanyaan yang sering diajukan

### Apakah saya harus bisa coding untuk memakai Claude Code?

Pemahaman dasar sangat membantu, karena kamu sendiri yang harus menilai apakah perubahan itu benar dan aman. Pemula bisa memakainya untuk belajar dengan meminta penjelasan, tetapi sebaiknya menjaga perubahan tetap kecil dan selalu ditinjau.

### Apakah Claude Code gratis?

Akses bergantung pada paket dan harga API Anthropic saat ini, yang bisa berubah. Cek situs resminya untuk mengetahui apa saja yang termasuk dan berapa batas pemakaiannya.

### Bisakah Claude Code merusak proyek saya?

Ia bisa membuat kesalahan, seperti alat lainnya. Kontrol versi, permintaan izin, dan menjalankan tes adalah perlindunganmu. Lakukan commit sebelum perubahan besar agar kamu bisa membatalkannya.

### Apa itu CLAUDE.md?

File teks biasa di proyekmu yang berisi instruksi dan catatan untuk Claude Code, misalnya cara menjalankan tes dan konvensi apa yang harus diikuti. Kamu bisa mengeditnya seperti dokumen apa pun.

### Apa bedanya dengan chatbot yang bisa menulis kode?

Chatbot memberimu teks untuk disalin. Claude Code bekerja di dalam proyekmu: ia membaca file, mengedit, menjalankan perintah, dan memeriksa hasilnya dalam satu siklus, sambil meminta izin di sepanjang jalan.

---
AI Step Guide · https://aistepguide.com/id/guides/claude-code-untuk-pemula/
