---
id: claude-code
title: Mini Proyek Claude Code: Sesi Pertama yang Aman
description: Mini proyek 45 menit dari instalasi sampai perubahan kode teruji yang Anda tinjau sendiri dengan Claude Code, plus aturan izin dan perbaikan bila gagal.
date: 2026-11-24
order: 7
resource: claude-code
related: agents, context, prompts
seo_title: Mini Proyek Claude Code: Sesi Pertama yang Aman
value: Jalur instalasi yang sudah diverifikasi, templat CLAUDE.md, dan aturan izin allow/deny beserta urutan prioritasnya.
sources: Claude Code quickstart|https://code.claude.com/docs/en/quickstart;;How Claude remembers your project (CLAUDE.md)|https://code.claude.com/docs/en/memory;;Configure permissions|https://code.claude.com/docs/en/permissions;;Claude Code commands reference|https://code.claude.com/docs/en/commands
verified: 2026-12-02
updated: 2026-12-10
format: mini-project
opening: generic-you-situation
---

Anda sedang membuka terminal di depan folder kode yang baru setengah Anda pahami. Anda pernah dengar ada asisten pemrograman yang bisa membaca proyek, mengubah file, dan menjalankan tes sendiri, dan Anda ingin mencobanya tanpa mempertaruhkan pekerjaan Anda. Mini proyek ini dibuat untuk momen itu. Dalam sekitar 45 menit Anda akan memasang Claude Code, membiarkannya menjelaskan sebuah proyek, menambah satu perubahan kecil yang teruji, lalu meninjau hasilnya sendiri. Fitur dan perintah terus berkembang, jadi anggap dokumentasi resmi sebagai sumber kebenaran dan halaman ini sebagai peta.

**Yang akan Anda hasilkan:** satu perubahan kecil yang teruji di repositori Git percobaan, ditambah CLAUDE.md pendek dan dua aturan izin.

**Waktu:** 30 sampai 60 menit. **Yang Anda butuhkan:** terminal (macOS, Linux, atau Windows dengan pengaturan yang didukung), Git, dan akun yang mencakup Claude Code. Menurut [quickstart](https://code.claude.com/docs/en/quickstart), itu berarti langganan Claude (Pro, Max, Ultra, Team, atau Enterprise), akun Claude Console, atau penyedia cloud yang didukung. Paket dan batas pemakaian bisa berubah, jadi cek halaman terbarunya.

## Pembuatannya, tonggak demi tonggak

### Tonggak 0: siapkan tempat uji yang aman (5 menit)

Pakai proyek kecil yang tidak masalah kalau rusak: salinan proyek sampingan, atau folder baru berisi satu fungsi dan satu tes. Letakkan di bawah Git dan lakukan commit, sehingga setiap perubahan mudah ditinjau dan dibatalkan.

```
git status          # harus berbunyi: nothing to commit, working tree clean
git switch -c claude-trial
```

**Hasil yang diharapkan:** direktori kerja bersih di cabang baru. Kalau `git status` menampilkan perubahan, commit atau stash dulu.

### Tonggak 1: instal dan mulai (10 menit)

Per 2026-12-06, [quickstart](https://code.claude.com/docs/en/quickstart) mencantumkan installer bawaan sebagai yang direkomendasikan untuk macOS, Linux, dan WSL (`curl -fsSL https://claude.ai/install.sh | bash`), plus varian Homebrew, WinGet, dan Windows. Perintah bisa berubah, jadi konfirmasi di halaman itu sebelum menyalin. Perhatikan bahwa `curl | bash` menjalankan skrip dari jarak jauh, jadi baca dulu bila kebijakan Anda mengharuskan.

```
claude --version
cd path/ke/proyek-anda
claude
```

**Hasil yang diharapkan:** nomor versi tercetak, lalu saat pertama dijalankan Anda dipandu masuk ke akun, dan muncul kolom tempat Anda mengetik permintaan dengan bahasa biasa.

### Tonggak 2: tur hanya-baca (5 menit)

Ketik: "Berikan gambaran umum proyek ini: apa fungsinya, bagaimana strukturnya, dan cara menjalankannya." Anda sedang menguji apakah ia memahami basis kode Anda, sekaligus belajar bagaimana ia membaca file. Tidak ada yang boleh berubah di disk.

**Hasil yang diharapkan:** ringkasan dengan bahasa mudah dipahami. Pastikan dengan `git status` bahwa direktori kerja masih bersih.

### Tonggak 3: buat CLAUDE.md (5 menit)

Jalankan `/init`. Perintah ini menganalisis proyek dan menulis **CLAUDE.md** berisi perintah build dan tes, konvensi, serta folder yang penting. Buka filenya dan buang yang keliru atau kabur. [Dokumentasi memori](https://code.claude.com/docs/en/memory) Anthropic menyebut file ini diperlakukan sebagai konteks, bukan penegakan aturan, dan menyarankan setiap file di bawah sekitar 200 baris. Bentuk awal (placeholder dalam kurung siku):

```markdown
# Catatan proyek
## Perintah
- Tes: [perintah tes Anda]
- Lint: [perintah lint Anda]
## Aturan
- Jangan edit [folder hasil generate]/
- Tanya dulu sebelum menambah dependensi
```

**Hasil yang diharapkan:** CLAUDE.md pendek di akar proyek, dengan perintah yang benar-benar menjalankan tes Anda.

### Tonggak 4: satu perubahan kecil, dengan rencana (10 menit)

Pilih yang berisiko rendah: "Tambahkan unit test untuk fungsi yang mem-parsing tanggal." Mulai dengan meminta rencana: "Usulkan rencana beserta file yang akan Anda ubah. Jangan edit apa pun dulu." Terminal Anda mungkin menawarkan mode rencana, tempat Claude mengusulkan lalu menunggu persetujuan; tekan `Shift+Tab` untuk berganti mode izin, menurut quickstart. Setelah itu setujui.

Prompt yang baik punya empat bagian: tujuan dan gejala ("Login gagal dengan galat 500 saat email memuat tanda plus"), cara memverifikasi ("Jalankan tes di `tests/auth`"), batasan ("Hanya sentuh file di `src/billing`"), dan nama file yang relevan. Selengkapnya di [panduan prompt](@guide:prompts).

Untuk setiap permintaan izin, baca isinya. Anda bisa menyetujui sekali, menyetujui untuk satu sesi, atau menolak dan menjelaskan apa yang Anda inginkan. Paling hati-hati dengan perintah yang menghapus sesuatu, memasang paket, mengubah pengaturan sistem, atau mengakses jaringan.

**Hasil yang diharapkan:** rencana yang Anda pahami, lalu diff kecil yang hanya menyentuh file yang Anda duga.

### Tonggak 5: verifikasi sendiri (5 menit)

```
git diff
[perintah tes Anda]
```

Baca diff-nya. Jalankan tes sendiri, jangan hanya percaya kata "tes lulus". Minta Claude menjelaskan bagian yang belum Anda pahami. Kalau salah, sebutkan dengan spesifik apa yang salah.

**Hasil yang diharapkan:** tes lulus di terminal Anda sendiri, dan Anda bisa menjelaskan setiap baris yang berubah. Setelah itu lakukan `git commit` di cabang percobaan.

### Tonggak 6: kunci dua aturan (5 menit)

[Dokumentasi izin](https://code.claude.com/docs/en/permissions) menjelaskan aturan allow, ask, dan deny, diperiksa dengan urutan deny, ask, allow, sehingga deny selalu menang. Contoh berdasarkan sintaks dari dokumentasinya (lokasi file dan kunci bisa berubah, jadi cek dokumentasinya):

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

Taruh `*` setelah subperintah: dokumentasi memperingatkan bahwa `Bash(git * main)` juga cocok dengan opsi git yang tidak Anda maksudkan.

**Hasil yang diharapkan:** perintah rutin tidak lagi menanyakan izin, sementara push dan pembacaan `.env` tetap terblokir.

## Latihan dengan jawaban yang bisa diperiksa: tangkap perbaikan yang hanya lolos contoh

Belum punya proyek untuk dicoba? Pakai latihan ini. Sebuah fungsi yang membagi suatu jumlah (bilangan bulat) ke beberapa orang kehilangan sisanya: 100 dibagi 3 menghasilkan tiga bagian bernilai 33. Simpan `split_v1` dalam sebuah file, commit, lalu minta Claude Code:

```
split_v1 harus mengembalikan satu bagian per orang, total semua bagian sama dengan jumlah asli, dan selisih antarbagian paling banyak 1.
Tulis tes untuk banyak jumlah dan banyak ukuran kelompok, bukan satu tes per contoh. Hanya ubah file ini.
```

Kode di bawah ini sudah kami jalankan. Ketiga versinya ditulis tangan, **bukan keluaran Claude**: versi asli, sebuah "perbaikan" yang hanya menambal contoh, dan perbaikan yang benar.

```python
def split_v1(total, people):            # asli, ada bug
    return [round(total / people)] * people

def split_v2(total, people):            # "perbaikan" yang hanya lolos contoh
    if (total, people) == (100, 3):
        return [34, 33, 33]
    return [round(total / people)] * people

def split_v3(total, people):            # perbaikan yang benar
    share, rest = divmod(total, people)
    return [share + 1] * rest + [share] * (people - rest)

def correct(fn, total, people):
    out = fn(total, people)
    return len(out) == people and sum(out) == total and max(out) - min(out) <= 1

for name, fn in [("v1", split_v1), ("v2", split_v2), ("v3", split_v3)]:
    examples = correct(fn, 100, 4) and correct(fn, 100, 3)
    bad = sum(not correct(fn, t, n) for t in range(501) for n in range(1, 13))
    print(name, "| 2 contoh:", "lolos" if examples else "gagal", "| kasus salah:", bad, "/", 501 * 12)
```

```
v1 | 2 contoh: gagal | kasus salah: 4452 / 6012
v2 | 2 contoh: lolos | kasus salah: 4451 / 6012
v3 | 2 contoh: lolos | kasus salah: 0 / 6012
```

Pelajarannya ada di baris `v2`: ia lolos kedua contoh tetapi tetap salah pada sangat banyak masukan. Kalau Anda hanya memberi contoh lalu bertanya apakah tesnya sudah lolos, Anda tidak bisa membedakan `v2` dari `v3`. Sebutkan **sifatnya** (total tidak berubah, selisih antarbagian paling banyak 1), tempel fungsi tulisan Claude menggantikan `split_v3`, lalu jalankan sendiri.

## Kalau tidak berhasil: perbaikan cepat

- **`claude` tidak ditemukan setelah instal.** Buka terminal baru agar path diperbarui, lalu cek ulang `claude --version` dengan quickstart.
- **Ia mengubah lebih banyak file dari yang Anda minta.** Tolak, nyatakan ulang batasannya ("hanya sentuh `src/billing`") dan minta rencana lebih dulu.
- **Ia bilang tes lulus tetapi di tempat Anda gagal.** Percayai terminal Anda. Tempel kegagalannya kembali dan minta perbaikan.
- **Jawaban melenceng di sesi yang panjang.** Pakai `/clear` untuk tugas baru atau `/compact` untuk merangkum yang panjang, sesuai kebiasaan [jendela konteks](@guide:context).
- **Permintaan izin tak pernah berhenti.** Tahan diri dari aturan luas seperti `Bash(git *)`: itu mengizinkan setiap subperintah git.

## Pembahasan lebih dalam: memori, biaya, dan batas

Claude Code bekerja di dalam jendela konteks yang di sesi panjang terisi isi file dan keluaran perintah, dan pemakaiannya dihitung dalam [token](@guide:tokens) terhadap paket atau tagihan API Anda. Jaga CLAUDE.md tetap ringkas karena sering dimuat; sistem di balik alat seperti ini mengandalkan [prompt caching](@guide:caching) agar konteks yang berulang tetap terjangkau. Menurut dokumentasi, setiap sesi dimulai dengan jendela konteks baru, jadi aturan yang harus awet ditaruh di CLAUDE.md, bukan di chat. Claude Code adalah [agen AI](@guide:agents) yang dikhususkan untuk pekerjaan perangkat lunak; untuk panduan CLAUDE.md lengkap lihat [setup CLAUDE.md di proyek](@guide:claude-md-project-setup), dan untuk menyambungkan alat eksternal lihat [panduan MCP](@guide:mcp).

**Kebiasaan aman:** jangan simpan rahasia di file yang bisa dibaca alat; pakai variabel lingkungan dan daftar abaikan. Waspadai konten tak tepercaya seperti isu atau halaman web, yang bisa memuat teks yang berusaha mengarahkan alat. Coba eksperimen berisiko di cabang tersendiri. Kebiasaan keamanan yang lebih luas ada di [panduan menggunakan AI dengan aman](@guide:safety).

**Kapan ini tidak berlaku:** Kalau Anda tidak memakai terminal, Claude Code juga ada di aplikasi desktop, web, dan integrasi IDE, tempat langkah-langkahnya berbeda. Kalau tim Anda memakai pengaturan terkelola, aturan administrator bisa menimpa aturan Anda. Perlakukan keluarannya seperti pekerjaan rekan junior yang sangat cepat: berguna, sering benar, dan selalu layak ditinjau.

Unduh [lembar contekan Claude Code](@res:claude-code) gratis di bawah ini untuk menyimpan hal-hal penting di samping terminal Anda.

## Poin penting

- Kerjakan di cabang Git, mulai dengan mode hanya-baca, jalankan `/init`, lalu buat satu perubahan kecil.
- Minta rencana sebelum edit, dan baca setiap permintaan izin.
- Verifikasi dengan `git diff` dan menjalankan tes sendiri.
- Aturan deny menang; hindari pola allow yang luas hanya demi menghentikan pertanyaan.
- Jaga sesi tetap terfokus: `/clear` antar-tugas, `/compact` untuk yang panjang.

## Sumber

**Terakhir diverifikasi: 2026-12-06.**

- [Claude Code quickstart](https://code.claude.com/docs/en/quickstart)
- [How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [Configure permissions](https://code.claude.com/docs/en/permissions)
- [Claude Code commands reference](https://code.claude.com/docs/en/commands)

## Pertanyaan yang sering diajukan

### Apakah saya harus bisa coding untuk memakai Claude Code?

Pemahaman dasar sangat membantu, karena Anda sendiri yang harus menilai apakah perubahan itu benar dan aman. Pemula bisa memakainya untuk belajar dengan meminta penjelasan, tetapi sebaiknya menjaga perubahan tetap kecil dan selalu ditinjau.

### Apakah Claude Code gratis?

Akses bergantung pada paket dan harga API Anthropic saat ini, yang bisa berubah. Cek situs resminya untuk mengetahui apa saja yang termasuk dan berapa batas pemakaiannya.

### Bisakah Claude Code merusak proyek saya?

Ia bisa membuat kesalahan, seperti alat lainnya. Kontrol versi, permintaan izin, dan menjalankan tes adalah perlindungan Anda. Lakukan commit sebelum perubahan besar agar Anda bisa membatalkannya.

### Apa itu CLAUDE.md?

File teks biasa di proyek Anda yang berisi instruksi dan catatan untuk Claude Code, misalnya cara menjalankan tes dan konvensi apa yang harus diikuti. Anda bisa mengeditnya seperti dokumen apa pun.

### Apa bedanya dengan chatbot yang bisa menulis kode?

Chatbot memberi Anda teks untuk disalin. Claude Code bekerja di dalam proyek Anda: ia membaca file, mengedit, menjalankan perintah, dan memeriksa hasilnya dalam satu siklus, sambil meminta izin di sepanjang jalan.
