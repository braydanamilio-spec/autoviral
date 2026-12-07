---
id: caching
title: Mini-Proyek Prompt Caching: Lihat Cache Hit dalam 45 Menit
description: Buat skrip kecil yang membuktikan prompt caching bekerja: tulis cache, baca kembali, patahkan dengan sengaja, lalu hitung titik impas biaya Anda sendiri.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Perhitungan titik impas dari pengali harga yang dipublikasikan, potongan cache_control yang benar, dan panduan penelusuran masalah tingkat cache hit.
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Context caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
verified: 2026-12-02
format: mini-project
opening: quote-from-docs
---

Dokumentasi prompt caching milik Anthropic menyatakan, kurang lebih (parafrasa kami), bahwa penyedia dapat memakai ulang awalan prompt yang sudah tersimpan alih-alih memprosesnya lagi, dan laporan pemakaian memberi tahu berapa banyak yang ditulis dan berapa banyak yang dibaca. Panduan OpenAI dan Google menjelaskan gagasan yang sama dengan rincian masing-masing. Membaca itu mudah dan gampang diiyakan. Melihat angkanya berubah di layar Anda sendiri jauh lebih meyakinkan.

Di mini-proyek ini Anda akan membuat satu skrip Python kecil, menjalankannya beberapa kali, dan melihat cache tertulis, terpakai, rusak, lalu pulih. Siapkan 30 sampai 45 menit dan biaya API beberapa sen. Anda butuh API key Anthropic di variabel lingkungan dan Python 3. Kalau Anda hanya memakai aplikasi chat, Anda tidak bisa mengatur caching sendiri (alat yang Anda pakai mungkin melakukannya di belakang layar), tetapi model mental di bawah tetap berguna untuk menyusun prompt yang panjang.

## Mengapa repot: masalahnya dalam satu paragraf

Model bahasa membaca seluruh inputnya pada setiap permintaan. Bayangkan bot layanan pelanggan sebuah toko online dengan 6.000 token instruksi dan pertanyaan pelanggan sepanjang 50 token. Tanpa caching, setiap dari seribu pertanyaan harian membuat model memproses sekitar 6.050 token, dan 99 persennya identik. Input ditagih per [token](@guide:tokens), dan input panjang juga butuh waktu lebih lama. Dengan caching, penyedia menyimpan hasil pemrosesan **bagian awal** prompt untuk waktu terbatas. Kalau permintaan berikutnya diawali teks yang persis sama, ia memuat hasil itu dan hanya memproses bagian barunya. Jawabannya tetap jawaban yang sama jenisnya: caching mengubah cara input diproses dan ditagih, bukan perilaku model.

## Lima milestone

### Milestone 0: persiapan (5 menit)

```
pip install anthropic
export ANTHROPIC_API_KEY="key-Anda"   # jangan tempel ke kode atau chat
```

Pilih nama model terkini dari daftar model Anthropic dan siapkan. Di bawah kami sengaja memakai placeholder karena nama model sering berganti.

**Hasil yang diharapkan:** `python -c "import anthropic"` tidak mencetak apa pun dan selesai tanpa galat.

### Milestone 1: buat awalan yang cukup panjang (5 menit)

Penyedia mensyaratkan panjang prompt minimum agar caching berlaku. Anthropic mencantumkan minimum dari 512 sampai 4.096 token tergantung model, dan prompt yang lebih pendek diproses tanpa caching serta tanpa pesan galat. Jadi buat bagian yang stabil jelas-jelas panjang. Simpan sebagai `cache_test.py`:

```python
import sys, time
import anthropic

client = anthropic.Anthropic()  # membaca ANTHROPIC_API_KEY dari variabel lingkungan
MODEL = "MODEL_ID_HERE"         # placeholder: pilih model terkini

SENTENCE = "Refunds are reviewed by the support team within the policy window described in section four. "
STABLE = "You are a support assistant. Follow this policy.\n" + SENTENCE * 400   # panjang, tidak pernah berubah

def ask(question, prefix=STABLE):
    resp = client.messages.create(
        model=MODEL,
        max_tokens=100,
        system=[{
            "type": "text",
            "text": prefix,
            "cache_control": {"type": "ephemeral"},   # titik cache setelah blok ini
        }],
        messages=[{"role": "user", "content": question}],
    )
    u = resp.usage
    print("created:", u.cache_creation_input_tokens or 0,
          "| read:", u.cache_read_input_tokens or 0,
          "| uncached:", u.input_tokens)

mode = sys.argv[1]
if mode == "a":
    ask("Summarize the policy in one sentence.")
elif mode == "b":
    ask("What is the review window called?")
elif mode == "c":   # merusak awalan dengan sengaja
    ask("Summarize the policy in one sentence.", prefix=f"Time: {time.time()}\n" + STABLE)
```

**Hasil yang diharapkan:** berkas berjalan tanpa galat sintaks. Ganti `MODEL_ID_HERE` sebelum langkah berikutnya.

### Milestone 2: tulis cache (5 menit)

Jalankan `python cache_test.py a`.

**Hasil yang diharapkan:** `created` berupa angka besar (ukuran awalan Anda), `read` bernilai 0, dan `uncached` kecil (hanya pertanyaan Anda). Menurut dokumentasi, total input adalah read ditambah created ditambah uncached. Penulisan cache bisa sedikit lebih mahal daripada input biasa, itulah tiket masuknya.

### Milestone 3: kena cache (5 menit)

Dalam lima menit, jalankan `python cache_test.py b`. Pertanyaannya berbeda, tetapi awalannya identik.

**Hasil yang diharapkan:** `read` kini kira-kira sebesar `created` tadi, `created` bernilai 0, dan `uncached` kecil. Itu cache hit: bagian panjangnya Anda bayar dengan harga baca yang murah.

### Milestone 4: rusakkan dengan sengaja (5 menit)

Jalankan `python cache_test.py c`. Mode ini menaruh cap waktu yang selalu berubah di bagian paling atas.

**Hasil yang diharapkan:** `read` kembali ke 0 dan `created` besar lagi. Perubahan kecil di bagian awal membatalkan semua yang ada sesudahnya, karena pencocokan harus dimulai dari awal dan identik karakter demi karakter (prefix match).

Urutan sangat berpengaruh, jadi inilah tata letak yang perlu dipertahankan di proyek nyata:

```
[ stabil ] instruksi sistem
[ stabil ] dokumen referensi
[ stabil ] contoh
[ berubah ] pertanyaan pengguna saat ini
```

Perusak cache lain yang umum: nama pengguna atau ID acak di dekat bagian atas, urutan contoh atau alat yang berganti antarpermintaan, suntingan kecil pada instruksi, dan satu bagian yang berubah di tengah (semua sesudah perbedaan pertama dihitung ulang).

### Milestone 5: hitung titik impas Anda (5 sampai 10 menit)

Dengan pengali harga terbitan Anthropic yang dicek pada 2026-12-06 (tulis 1,25x untuk masa berlaku standar 5 menit, 2x untuk opsi 1 jam, baca 0,1x untuk sebagian besar model; dokumentasi mencantumkan pengali baca yang lebih rendah untuk beberapa model yang lebih baru, 0,05x untuk Opus 5.5 dan Sonnet 5.5, jadi gunakan baris untuk model Anda), biaya dalam satuan ukuran awalan kali harga input dasar adalah:

| Permintaan dalam masa berlaku cache (N) | Tanpa caching | Dengan caching |
| --- | --- | --- |
| 1 | 1 | 1,25 |
| 2 | 2 | 1,35 |
| 10 | 10 | 2,15 |

Rumusnya `1,25 + 0,1 x (N - 1)`, dengan asumsi setiap permintaan kena cache. Untuk prompt sekali pakai, caching rugi. Kalau permintaan datang berjarak lebih dari 5 menit, tiap permintaan membayar penulisan lagi, dan opsi 1 jam mungkin lebih cocok. Hitung ulang dengan daftar harga terbaru penyedia. Penyedia lain berbeda: [panduan prompt caching OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching) menyebut caching aktif otomatis untuk model yang didukung dan memberi diskon input ter-cache hingga 95 persen tergantung model, sedangkan [dokumentasi caching Gemini](https://aistudio.google.com/docs/caching) menjelaskan caching implisit (tanpa biaya tambahan penulisan) dan caching eksplisit yang Anda kelola sendiri.

**Hasil yang diharapkan:** satu angka N di mana caching mulai untung untuk lalu lintas Anda sendiri.

## Kalau tidak berhasil: runbook

Kalau `read` tetap 0 padahal Anda mengharapkan hit, periksa berurutan:

1. Apakah awalan melebihi panjang minimum model? Prompt pendek diam-diam tidak di-cache. Tambah kalimat berulang lalu coba lagi.
2. Bandingkan 500 karakter pertama dari dua permintaan. Cap waktu dan ID biasanya pelakunya.
3. Apakah definisi alat atau urutannya berubah antarpanggilan?
4. Apakah jeda antarpanggilan melewati masa berlaku cache? Jalankan a lalu b berurutan.
5. Apakah blok `cache_control` ada di blok stabil yang terakhir, dan apakah nama model sama di kedua panggilan?
6. Di OpenAI, baca `cached_tokens` pada rincian usage dan pertimbangkan `prompt_cache_key` yang stabil. Key itu memengaruhi perutean, tetapi tidak menjamin hit.

## Lebih dalam: posisi caching, batas, dan keamanan

**Posisi caching.** Caching hanyalah salah satu tuas biaya. Prompt yang lebih pendek menghemat semua jenis token, model yang lebih kecil memangkas harga per token, [RAG](@guide:rag) menghindari pengiriman dokumen utuh, dan meringkas riwayat memangkas chat panjang. Rancangan yang umum menggabungkan system prompt yang di-cache, pencarian dokumen relevan, dan ringkasan giliran sebelumnya. Token yang di-cache tetap menempati jendela: caching mengubah apa yang Anda bayar, bukan apakah token itu dihitung. Lihat [panduan jendela konteks](@guide:context).

**Masa berlaku dan batas.** Keadaan yang tersimpan bersifat sementara, sering hanya beberapa menit, dan diperpanjang saat dipakai lagi. Penyedia juga membatasi berapa banyak titik cache yang boleh Anda tandai. Durasi dan minimum sering berubah, jadi baca dokumentasi terbaru untuk model Anda.

**Caching yang sudah Anda pakai.** Banyak asisten coding memakai caching di belakang layar supaya sesi panjang tetap terjangkau. Menaruh deskripsi proyek yang stabil di awal konteks membantu mereka memakainya ulang. [Panduan Claude Code](@guide:claude-code) menjelaskan bagaimana berkas proyek dan sesi berperan.

**Keamanan dan privasi.** Konten yang di-cache tetaplah data Anda. Baca ketentuan retensi data penyedia, dan jangan pernah menaruh rahasia per pengguna di awalan yang dipakai bersama.

**Kapan ini tidak berlaku:** Aplikasi dengan volume rendah, prompt di bawah minimum, dan lalu lintas yang tersebar tipis sepanjang jam akan merasakan manfaat kecil. Pengguna aplikasi chat tidak bisa mengendalikan semua ini. Angka kami juga berasal dari pengali harga yang dipublikasikan dan satu skrip ilustrasi. Kami tidak mengukur latensi, jadi ukurlah sendiri.

Unduh [daftar periksa prompt caching](@res:caching) gratis di bawah untuk mengaudit prompt Anda sendiri sebelum dirilis.

## Poin penting

- Prompt caching memakai ulang bentuk terproses dari awalan prompt yang identik.
- Ia menurunkan biaya dan latensi untuk konten berulang, bukan untuk prompt sekali pakai.
- Taruh konten stabil di depan dan konten yang berubah di belakang.
- Jangan bergantung pada harga atau batas waktu dari sebuah artikel. Cek dokumentasi terbaru penyedia.
- Pastikan lewat angka usage bahwa cache hit benar terjadi, seperti di milestone 2 sampai 4.

## Sumber

**Terakhir diverifikasi: 2026-12-06.**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Pertanyaan yang sering diajukan

### Apakah prompt caching mengubah jawaban yang saya dapatkan?

Tidak. Ia mengubah cara input diproses dan ditagih, bukan apa yang ditanyakan ke model. Kualitas keluaran tidak dimaksudkan terpengaruh.

### Berapa lama prompt yang di-cache bertahan?

Berbeda menurut penyedia dan pengaturan. Banyak cache bertahan beberapa menit dan diperpanjang setiap kali dipakai, dan sebagian penyedia menawarkan opsi lebih lama. Cek dokumentasi untuk angka pastinya.

### Apakah saya harus jadi developer untuk memakainya?

Kendali langsung butuh akses API. Non-developer tetap mendapat manfaat secara tidak langsung karena banyak produk AI memakai caching secara internal.

### Apakah caching sama dengan model mengingat saya?

Bukan. Caching adalah optimasi performa sementara untuk teks yang identik. Ia bukan ingatan tentang Anda atau chat lama Anda.

### Apa yang membuat cache hit gagal?

Setiap perubahan pada awalan: kata-kata berbeda, urutan konten yang ditukar, cap waktu baru, atau model dan daftar alat yang berbeda. Jaga bagian awal prompt tetap stabil.
