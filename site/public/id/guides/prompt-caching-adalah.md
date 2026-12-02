# Prompt Caching Adalah: Hemat Biaya Teks Berulang

> Apa itu prompt caching, bagaimana penyedia AI memakai ulang input yang berulang, dan cara menyusun prompt agar biaya serta latensi turun.

Kalau kamu membangun aplikasi dengan API AI, atau memakai alat yang dibangun di atasnya, kamu mungkin memperhatikan bahwa sebagian besar permintaan mengulang blok teks besar yang sama: instruksi panjang, panduan gaya, ringkasan basis kode, dokumen referensi. Kamu membayar untuk memproses teks yang identik itu berulang-ulang. **Prompt caching** adalah fitur yang ditawarkan beberapa penyedia agar bagian yang berulang bisa dipakai ulang, bukan dihitung ulang, sehingga biaya maupun waktu tunggu bisa berkurang.

Panduan ini menjelaskan idenya tanpa mengasumsikan kamu seorang developer, lalu menunjukkan apa yang berubah kalau kamu memang developer.

## Masalah yang diselesaikan caching

Model bahasa membaca seluruh inputnya setiap kali kamu mengirim permintaan. Bayangkan bot layanan pelanggan yang instruksinya 6.000 token, diikuti pertanyaan pelanggan sepanjang 50 token. Tanpa caching, setiap dari seribu pertanyaan harian membuat model memproses sekitar 6.050 token, dan 99 persen di antaranya identik setiap kali.

Pengulangan itu memakan uang, karena input ditagih per [token](https://aistepguide.com/id/guides/apa-itu-token-ai/), dan memakan waktu, karena memproses input yang panjang lebih lama daripada input yang pendek.

## Apa yang sebenarnya dilakukan prompt caching

Saat penyedia memproses promptmu, ia membangun representasi internal dari teks itu. Dengan caching, penyedia dapat **menyimpan hasil pemrosesan untuk bagian awal promptmu** selama waktu singkat. Kalau permintaan berikutnya diawali dengan teks yang persis sama, penyedia memuat hasil yang tersimpan itu alih-alih menghitung ulang, dan hanya memproses bagian yang baru.

Poin kuncinya:

- Kecocokan harus ada di **bagian awal** prompt dan harus **identik**, karakter demi karakter. Ini disebut prefix match.
- Penyimpanannya sementara. Penyedia menyimpannya untuk waktu terbatas, sering kali beberapa menit, dan waktu itu diperpanjang saat cache dipakai kembali. Durasi pastinya berbeda-beda dan bisa dikonfigurasi, jadi baca dokumentasinya.
- Jawaban yang kamu terima sama jenisnya dengan jawaban tanpa caching. Caching adalah optimasi cara input diproses, bukan perubahan perilaku model.

## Bagaimana biasanya penetapan harganya

Detail harga berubah-ubah, jadi anggap ini sebagai pola dan konfirmasikan angkanya di halaman harga penyedia layananmu.

- [Dokumentasi prompt caching Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) menjelaskan **biaya tambahan untuk menulis** prefiks (1,25x harga input dasar untuk masa hidup bawaan 5 menit, 2x untuk opsi 1 jam) dan **harga jauh lebih rendah untuk membaca** (0,1x secara bawaan, lebih rendah lagi di sebagian model), sesuai pemeriksaan pada 2026-12-02.
- [Panduan prompt caching OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching) menyebut caching aktif secara bawaan untuk model yang didukung dan memberi diskon pada input ter-cache, hingga 95 persen tergantung model.
- [Dokumentasi caching Gemini](https://aistudio.google.com/docs/caching) dari Google menjelaskan caching implisit (aktif bawaan, tanpa biaya tulis tambahan) dan caching eksplisit yang kamu kelola sendiri, dengan harga diskon untuk cache hit.

Karena penulisan ke cache bisa sedikit lebih mahal, caching menguntungkan saat prefiks yang sama dipakai ulang beberapa kali dalam masa hidup cache. Untuk prompt yang hanya kamu kirim sekali, caching tidak membantu.

## Kapan caching layak dipakai

Kandidat yang baik:

1. **System prompt yang panjang** dan dipakai bersama oleh semua pengguna, seperti kebijakan, panduan nada bicara, dan deskripsi alat.
2. **Dokumen referensi** yang banyak ditanyakan: manual, kontrak, makalah riset.
3. **Contoh few-shot**, yaitu contoh input dan output yang kamu sertakan untuk mengajarkan sebuah format.
4. **Percakapan multi-giliran dan agen**, tempat bagian awal percakapan diulang di setiap giliran.
5. **Basis kode atau basis pengetahuan besar** yang diberikan sebagai konteks kepada asisten pemrograman.

Kandidat yang buruk: prompt pendek, prompt yang berubah total di setiap permintaan, dan pekerjaan sekali jalan.

## Cara menyusun prompt untuk caching

Karena hanya **prefiks** yang identik yang bisa dipakai ulang, urutan itu penting.

**Taruh konten yang tetap di depan dan konten yang berubah di belakang.**

```
[ tetap ] instruksi sistem
[ tetap ] dokumen referensi
[ tetap ] contoh
[ berubah ] pertanyaan pengguna saat ini
```

Kesalahan umum yang merusak cache:

- Menaruh stempel waktu, nama pengguna, atau ID acak di bagian atas prompt.
- Mengubah urutan contoh atau alat di antara permintaan.
- Membuat suntingan kecil pada instruksi, yang mengubah prefiks dan memulai entri cache baru.
- Menyisipkan item yang berubah di tengah dan berharap teks sesudahnya dipakai ulang. Semua yang berada setelah perbedaan pertama dihitung ulang.

## Panjang minimum dan batasan lain

Penyedia biasanya mensyaratkan panjang prompt minimum sebelum caching berlaku, dan batas minimum ini berbeda menurut penyedia dan model. Prompt yang sangat pendek memang tidak di-cache. Penyedia juga membatasi berapa banyak titik cache terpisah yang bisa kamu tandai dan berapa lama entri bertahan. Selalu periksa dokumentasi terbaru untuk model yang kamu pakai, karena detail ini sering diperbarui.

## Caching di alat yang sudah kamu pakai

Kamu tidak harus memanggil API untuk mendapat manfaatnya. Banyak asisten pemrograman dan alat berbasis chat memakai caching di balik layar agar percakapan panjang dan konteks proyek besar tetap terjangkau dan responsif. Meski begitu, kebiasaanmu tetap berpengaruh: menjaga deskripsi proyek yang stabil di awal konteks dan menghindari suntingan yang tidak perlu membantu sistem tersebut memakai ulang apa yang sudah diproses. Kalau kamu memakai asisten seperti Claude Code, [panduan pemula](https://aistepguide.com/id/guides/claude-code-untuk-pemula/) kami menjelaskan bagaimana file proyek dan sesi berperan dalam hal ini.

## Caching dibandingkan cara hemat lainnya

| Teknik | Yang dihemat | Konsekuensi |
| --- | --- | --- |
| Prompt caching | Biaya dan waktu untuk input berulang | Butuh prefiks yang stabil, penyimpanan sementara |
| Prompt lebih pendek | Token dalam bentuk apa pun | Detail untuk model berkurang |
| Model lebih kecil | Harga per token | Kualitas bisa turun pada tugas sulit |
| [RAG](https://aistepguide.com/id/guides/rag-ai-untuk-pemula/) | Tidak perlu mengirim seluruh dokumen | Butuh penyiapan retrieval |
| Merangkum riwayat | Token di chat panjang | Sebagian detail hilang |

Pendekatan-pendekatan ini bisa digabungkan dengan baik. Rancangan yang umum adalah system prompt yang di-cache, retrieval untuk dokumen yang relevan, dan ringkasan singkat dari giliran-giliran sebelumnya.

## Cara memastikan caching bekerja

Kalau kamu memakai API, baca informasi pemakaian yang dikembalikan bersama setiap respons. Penyedia melaporkan berapa token input yang ditulis ke cache, dibaca dari cache, dan diproses secara normal. Kalau angka "baca" tetap nol padahal kamu mengharapkan cache hit, kemungkinan prefiksmu berubah di antara permintaan, atau prompt lebih pendek dari batas minimum.

## Pembahasan lebih dalam

**Hitungan titik impas.** Asumsi: cache bawaan Anthropic 5 menit, tulis 1,25x, baca 0,1x harga input dasar (sebagian model membaca lebih murah), prefiks sepanjang P token, N permintaan dalam masa hidup cache, dan setiap permintaan kena cache. Biaya dalam satuan P x harga dasar: tanpa caching N; dengan caching 1,25 + 0,1 x (N - 1). Untuk N = 2 hasilnya 1,35 lawan 2. Untuk N = 10 hasilnya 2,15 lawan 10. Untuk N = 1, caching justru rugi: 1,25 lawan 1. Kalau permintaan datang berjarak lebih dari 5 menit, setiap permintaan membayar biaya tulis lagi, dan opsi 1 jam (tulis 2x) mungkin lebih cocok. Hitung ulang dengan daftar harga terbaru penyedia.

**Contoh siap salin (Anthropic Messages API, SDK Python; cek dokumentasi terbaru untuk nama model dan versi).**

```python
import anthropic

client = anthropic.Anthropic()  # membaca ANTHROPIC_API_KEY dari environment
resp = client.messages.create(
    model="MODEL_ID_HERE",  # placeholder: pilih model terbaru
    max_tokens=300,
    system=[{
        "type": "text",
        "text": LONG_STABLE_INSTRUCTIONS,           # prefiks tetapmu
        "cache_control": {"type": "ephemeral"},     # titik cache setelah blok ini
    }],
    messages=[{"role": "user", "content": "Pertanyaan yang berubah ditulis di sini"}],
)
print(resp.usage.cache_creation_input_tokens, resp.usage.cache_read_input_tokens, resp.usage.input_tokens)
```

Jalankan dua kali dalam lima menit. Panggilan pertama seharusnya melaporkan token pembuatan cache, panggilan kedua token pembacaan cache. Menurut dokumentasi, total input = token baca + token buat + token tanpa cache.

**Runbook saat cache hit tetap nol:**

1. Apakah prefiks melewati panjang minimum model? Anthropic mencantumkan minimum 512 sampai 4.096 token tergantung model, dan prompt yang lebih pendek diproses tanpa caching secara diam-diam.
2. Bandingkan (diff) 500 karakter pertama dari dua permintaan. Stempel waktu dan ID biasanya pelakunya.
3. Apakah definisi alat atau urutannya berubah?
4. Apakah jeda antarpanggilan melebihi masa hidup cache?
5. Di OpenAI, baca `cached_tokens` pada rincian pemakaian dan pertimbangkan `prompt_cache_key` yang stabil; kunci memengaruhi perutean tetapi tidak menjamin cache hit.

**Keamanan dan privasi.** Konten yang di-cache tetap datamu. Baca ketentuan retensi data penyedia, dan jangan pernah menaruh rahasia per pengguna di prefiks bersama.

**Kapan saran ini TIDAK berlaku.** Aplikasi bervolume rendah, prompt di bawah batas minimum, dan lalu lintas yang tersebar tipis sepanjang jam hanya akan merasakan sedikit manfaat. Pengguna aplikasi chat tidak bisa mengendalikan semua ini. Untuk posisi token ter-cache terhadap jendela, lihat [panduan jendela konteks](https://aistepguide.com/id/guides/jendela-konteks-ai-dijelaskan/).

## Contoh sederhana: bot layanan pelanggan

Kembali ke bot tadi. Instruksinya 6.000 token dan stabil, sedangkan pertanyaan pelanggan hanya 50 token dan selalu berbeda. Dengan susunan yang benar, instruksi diletakkan di depan sebagai prefiks yang identik, dan pertanyaan pelanggan di belakang. Permintaan pertama menulis prefiks ke cache. Permintaan-permintaan berikutnya dalam masa hidup cache membaca prefiks itu dari cache dan hanya memproses 50 token baru secara penuh. Kalau seseorang menyisipkan tanggal hari ini di baris pertama instruksi, prefiks berubah setiap hari, atau bahkan setiap menit jika yang disisipkan adalah jam, dan manfaat caching hilang. Jadi, pindahkan informasi yang berubah ke bagian akhir prompt.

## Kesalahpahaman yang umum

**"Caching membuat jawaban model kurang akurat."** Tidak. Yang di-cache adalah hasil pemrosesan input yang identik, bukan jawabannya.

**"Semua prompt otomatis di-cache."** Tidak selalu. Sebagian penyedia menerapkannya otomatis untuk prompt yang cukup panjang, sebagian lain meminta kamu menandai titik cache sendiri, dan prompt yang pendek tidak memenuhi syarat.

**"Cache bertahan selamanya."** Tidak. Penyimpanannya sementara dan kedaluwarsa jika tidak dipakai.

## Poin-poin penting

- Prompt caching memakai ulang bentuk olahan dari prefiks prompt yang identik.
- Ia mengurangi biaya dan latensi untuk konten berulang, bukan untuk prompt sekali pakai.
- Taruh konten tetap di depan dan konten yang bervariasi di belakang.
- Jangan mengandalkan harga atau batas waktu pasti dari sebuah artikel. Periksa dokumentasi terbaru penyedia.
- Pastikan lewat laporan pemakaian bahwa cache hit memang terjadi.

Ambil [checklist prompt caching](https://aistepguide.com/id/resources/checklist-prompt-caching/) gratis di bawah untuk mengaudit promptmu sendiri sebelum dirilis.

**Sumber (diperiksa 2026-12-02)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Tanya Jawab (FAQ)

### Apakah prompt caching mengubah jawaban yang saya terima?

Tidak. Ia mengubah cara input diproses dan ditagih, bukan apa yang ditanyakan kepada model. Kualitas output tidak dimaksudkan terpengaruh.

### Berapa lama prompt yang di-cache bertahan?

Berbeda menurut penyedia dan pengaturan. Banyak cache bertahan beberapa menit dan diperpanjang setiap kali dipakai, dan sebagian penyedia menawarkan opsi yang lebih lama. Cek dokumentasi untuk angka pastinya.

### Apakah saya harus seorang developer untuk memakainya?

Kendali langsung membutuhkan akses API. Pengguna non-developer mendapat manfaat secara tidak langsung karena banyak produk AI memakai caching secara internal.

### Apakah caching sama dengan model yang mengingat saya?

Bukan. Caching adalah optimasi performa sementara pada teks yang identik. Ia bukan ingatan tentang kamu atau chat-chat lamamu.

### Apa yang membuat cache hit gagal?

Perubahan apa pun pada prefiks: kata-kata yang berbeda, urutan konten yang diubah, stempel waktu baru, atau model atau daftar alat yang berbeda. Jaga agar bagian awal prompt tetap stabil.

---
AI Step Guide · https://aistepguide.com/id/guides/prompt-caching-adalah/
