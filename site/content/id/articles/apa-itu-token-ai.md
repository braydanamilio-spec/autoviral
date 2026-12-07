---
id: tokens
title: Token AI: 6 Mitos yang Bikin Tagihan Anda Membengkak
description: Enam anggapan keliru soal token AI, apa yang sebenarnya benar, bukti dari sumber resmi, plus cara menghitung dan menganggarkan token sendiri.
date: 2026-11-18
order: 1
resource: tokens
related: context, caching, prompts
value: Cuplikan penghitung token yang sudah diverifikasi, contoh hitungan biaya untuk chat yang terus memanjang, dan daftar pola gagal dengan tautan ke sumber primer.
verified: 2026-12-02
format: myth-fact
opening: generic-you-situation
---

Anda menempelkan laporan panjang ke aplikasi chat, minta diringkas, dan mendapat jawaban yang pendek. Wajar kalau Anda mengira pekerjaan itu murah. Lalu muncul peringatan pemakaian, tagihan API yang lebih besar dari dugaan, atau pesan galat "maximum context length exceeded". Tidak ada yang rusak. Anda hanya menghitung dalam kata, sedangkan model menghitung dalam **token**.

Token adalah potongan kecil teks yang dibaca dan ditulis model. Potongan itu dibuat oleh program bernama tokenizer (lihat [panduan LLM dengan bahasa sederhana](@guide:llm-explained) untuk tempatnya dalam gambar besar). Di bawah ini ada enam anggapan yang paling sering kami temui. Setiap anggapan diikuti penjelasan tentang apa yang benar, lalu bukti yang bisa Anda periksa sendiri.

## Enam mitos tentang token

### Mitos 1: "Satu token sama dengan satu kata"

**Faktanya:** Kata pendek yang umum memang sering menjadi satu token. Kata panjang, nama yang jarang, angka, dan tanda baca bisa memakai beberapa token. Patokan OpenAI untuk teks bahasa Inggris biasa: satu token kira-kira empat karakter, atau sekitar tiga perempat kata.

**Bukti:** [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) menyebut patokan itu dan menegaskan bahwa hitungan bisa bervariasi. Pakai tabel ini hanya untuk gambaran kasar:

| Teks bahasa Inggris | Perkiraan ukuran dalam token |
| --- | --- |
| Satu paragraf sekitar 100 kata | 130 sampai 140 |
| Satu halaman sekitar 500 kata | 650 sampai 700 |
| Artikel 5.000 kata | 6.500 sampai 7.000 |

### Mitos 2: "Token hanyalah apa yang saya ketik"

**Faktanya:** Hitungan mencakup system prompt, pesan-pesan sebelumnya, berkas lampiran, hasil alat (tool), dan balasan model itu sendiri. Kebanyakan API menagih input dan output secara terpisah, dan output biasanya lebih mahal per token.

**Bukti:** Dokumentasi [jendela konteks dari Anthropic](https://platform.claude.com/docs/en/build-with-claude/context-windows) merinci apa saja yang memenuhi jendela, dan halaman harga penyedia menampilkan tarif input dan output yang berbeda. Inilah sebabnya [jendela konteks](@guide:context) terisi lebih cepat daripada dugaan Anda.

### Mitos 3: "Jawaban pendek berarti tagihan kecil"

**Faktanya:** Sebagian model memakai token ekstra untuk bernalar secara internal sebelum menjawab. Token penalaran (thinking) itu bisa dihitung sebagai output dan ikut memakai jendela. Balasan dua baris bisa berdiri di atas banyak kerja tersembunyi.

**Bukti:** Halaman jendela konteks dari Anthropic di atas menjelaskan bagaimana token thinking diperlakukan terhadap jendela. Aturan penagihan berbeda di tiap penyedia dan model, jadi baca catatan harga untuk model yang Anda pakai, jangan berasumsi.

### Mitos 4: "Semua penyedia menghitung dengan cara yang sama"

**Faktanya:** Setiap keluarga model punya tokenizer dan kosakata sendiri, sehingga teks yang sama menghasilkan jumlah berbeda. Kosakata juga berubah antargenerasi dalam satu keluarga.

**Bukti:** [Dokumen token counting Anthropic](https://platform.claude.com/docs/en/build-with-claude/token-counting) membahas hitungan untuk Claude, pustaka sumber terbuka [tiktoken](https://github.com/openai/tiktoken) membahas encoding OpenAI, dan Google mendokumentasikan [token Gemini](https://aistudio.google.com/docs/tokens) secara terpisah. Dokumentasi Anthropic juga menyebut Claude 4.7 ke atas memakai tokenizer yang lebih baru dan menghasilkan sekitar 30% lebih banyak token untuk teks yang sama. Jadi perkiraan lama bisa meleset setelah model dinaikkan versinya.

### Mitos 5: "Bahasa Indonesia dan kode sama murahnya dengan bahasa Inggris"

**Faktanya:** Tokenizer dibangun dari kumpulan teks besar yang biasanya didominasi bahasa Inggris. Akibatnya, bahasa Indonesia, Portugis, Jerman, Vietnam, dan banyak bahasa lain sering terpecah menjadi lebih banyak potongan. Kata berimbuhan panjang adalah calon kuat untuk terbelah. Kode dan JSON yang dirapikan menambah token lewat indentasi, kurung, tanda kutip, dan nama variabel yang panjang. Tidak ada satu pengali yang bisa dipercaya begitu saja.

**Bukti:** Artikel bantuan OpenAI di atas mencatat bahwa hitungan berbeda menurut bahasa. Kami tidak menjalankan tolok ukur sendiri untuk bahasa Indonesia, jadi kebiasaan yang aman adalah mengukur teks Anda sendiri (bagian berikutnya).

### Mitos 6: "Hitungan token itu pasti"

**Faktanya:** Penghitung sangat berguna, tetapi belum tentu pas untuk ramalan tagihan. Anthropic sendiri menyebut hasil hitungannya sebagai perkiraan, dan angka sebenarnya bisa sedikit berbeda.

**Bukti:** [Halaman token counting Anthropic](https://platform.claude.com/docs/en/build-with-claude/token-counting) menyatakannya langsung. Pakai penghitung untuk perencanaan, dan pakai kolom usage yang dikembalikan bersama setiap respons untuk angka yang sebenarnya.

## Cek sendiri dalam lima menit

Pasang dengan `pip install tiktoken`, lalu jalankan skrip ini pada teks Anda sendiri. Skrip ini hanya menghitung encoding OpenAI.

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # cek README tiktoken untuk encoding model yang Anda pakai
samples = {
    "en": "Where is the nearest train station?",
    "id": "Di mana stasiun kereta terdekat?",   # ganti dengan teks Anda sendiri
    "kode": "def add(a, b):\n    return a + b",
}
for name, text in samples.items():
    print(name, len(text), "karakter ->", len(enc.encode(text)), "token")
```

Cara membacanya: bandingkan jumlah karakter per token di tiap contoh. Kalau baris bahasa Indonesia atau kode menghasilkan lebih sedikit karakter per token daripada baris bahasa Inggris, data Anda sendiri membenarkan mitos 5 untuk encoding itu. Untuk Claude atau Gemini, pakai endpoint penyedia yang ditautkan di atas. Jalankan pada prompt asli Anda, bukan pada contoh kami.

## Berapa biaya chat yang terus memanjang

Ambil contoh hitungan dengan asumsi yang disebutkan. Anda menempelkan laporan 3.000 kata, kira-kira 4.000 token menurut patokan tadi. Instruksi Anda yang 50 kata sekitar 70 token, dan ringkasan 200 kata sekitar 270 token. Giliran pertama mengirim sekitar 4.070 token input dan menerima sekitar 270 token output.

Kalau Anda bertanya lanjutan di chat yang sama, banyak aplikasi mengirim ulang seluruh percakapan sebelumnya. Giliran berikutnya sudah mulai di atas 4.300 token sebelum Anda mengetik apa pun. Membuka chat baru, atau bekerja dari ringkasan pendek buatan Anda sendiri, menghindari pengulangan itu. Kalau instruksi panjang yang sama dikirim di setiap permintaan, [prompt caching](@guide:caching) bisa menurunkan harga bagian yang berulang. Permintaan yang ketat dan spesifik ([kebiasaan menulis prompt](@guide:prompts)) menjaga kedua sisi tetap pendek, dan [RAG](@guide:rag) hanya mengirim kutipan yang relevan, bukan seluruh laporan.

## Lebih dalam: cara hitung, biaya, dan jebakan

**Cara kerja penghitungan.** Kebanyakan tokenizer memakai varian byte pair encoding: urutan karakter yang sering muncul dijadikan satu entri kosakata, yang jarang dipecah. Itu sebabnya `water` bisa satu token, sedangkan nama yang langka terbelah jadi beberapa.

**Biaya chat panjang (asumsi disebutkan).** Misalkan chat dimulai dengan system prompt 1.000 token dan setiap giliran menambah 500 token (pesan Anda plus balasan), tanpa caching. Giliran ke-*n* mengirim sekitar 1.000 + 500 x (n - 1) token input. Selama 10 giliran Anda ditagih sekitar 32.500 token input, padahal chat-nya sendiri berakhir di kira-kira 6.000 token. Biayanya `(input x harga_input + output x harga_output) / 1.000.000`, memakai harga per juta token dari halaman harga penyedia. (Penyederhanaan ini mengabaikan pesan baru Anda pada giliran yang sedang dikirim.) Angka ini ilustrasi asumsi, bukan hasil pengukuran.

**Jebakan yang perlu diwaspadai:**

- Memperkirakan dari jumlah kata untuk bahasa Indonesia, kode, atau JSON, padahal rasionya bergeser.
- Lupa pada input tersembunyi: definisi alat, system prompt, dokumen hasil pencarian.
- Menetapkan batas output terlalu kecil, sehingga balasan terpotong di tengah kalimat.
- Memakai perkiraan lama setelah penyedia mengganti tokenizer.

**Kapan ini tidak berlaku:** Kalau Anda hanya memakai aplikasi chat berlangganan tarif tetap dan tidak pernah kena batas, menghitung token tidak sepadan dengan waktu Anda. Aturan empat karakter juga berpusat pada bahasa Inggris. Untuk bahasa Indonesia dan bahasa lain, ukur sendiri.

Mau pengingat satu halaman? Unduh [lembar contekan token](@res:tokens) gratis di bawah dan simpan di dekat keyboard Anda.

## Poin penting

- Token adalah potongan teks, kira-kira empat karakter bahasa Inggris, dan tidak pernah persis satu kata.
- Input dan output sama-sama dihitung, dan biasanya sama-sama ditagih.
- Bahasa, kode, format, dan tokenizer model mengubah jumlahnya, jadi pakai penghitung sungguhan saat hasilnya penting.
- Chat baru, prompt yang fokus, dan caching adalah penghematan paling mudah.

## Sumber

**Terakhir diverifikasi: 2026-12-02.**

- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken di GitHub](https://github.com/openai/tiktoken)
- [Anthropic: Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API: Tokens](https://aistudio.google.com/docs/tokens)

## Pertanyaan yang sering diajukan

### Berapa token dalam 1.000 kata?

Untuk bahasa Inggris biasa, sekitar 1.300 sampai 1.400 token, memakai patokan tiga perempat kata per token. Bahasa lain dan kode bisa menghasilkan jumlah yang lebih tinggi, jadi gunakan penghitung dari penyedia layanan Anda untuk angka yang pasti.

### Apakah spasi dan tanda baca dihitung sebagai token?

Ya, keduanya bagian dari teks yang diproses tokenizer. Spasi biasanya menempel pada kata berikutnya, dan tanda baca sering menjadi token tersendiri.

### Apakah gambar dan file juga memakai token?

Kebanyakan model modern bisa menerima gambar, PDF, dan file lain, dan semuanya juga diubah menjadi token. Jumlahnya bergantung pada jenis file, ukuran, dan aturan penyedia, jadi cek dokumentasi untuk model yang Anda pakai.

### Mengapa teks yang sama menghasilkan jumlah token berbeda di alat yang berbeda?

Setiap keluarga model punya tokenizer dan kosakata sendiri. Kosakata yang berbeda memotong teks yang sama dengan cara yang berbeda, sehingga jumlahnya pun berbeda.

### Bisakah saya melihat pemakaian token di aplikasi chat?

Sebagian aplikasi menampilkan pemakaian atau memberi peringatan saat percakapan mulai terlalu panjang. Kalau aplikasi Anda tidak punya fitur itu, perkirakan dengan aturan empat karakter per token, atau tempel teks Anda ke penghitung token milik penyedia.
