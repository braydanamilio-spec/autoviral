---
id: llm-explained
title: LLM Adalah: Penjelasan Sederhana untuk Pemula
description: LLM adalah model bahasa besar. Pahami cara kerjanya lewat prediksi kata berikutnya, token, pelatihan, kelebihan, dan keterbatasannya dengan bahasa mudah.
date: 2026-12-29
publish_at: 2026-12-29T03:00
order: 113
category: basics
tags: LLM|model bahasa besar|dasar AI
tagkeys: llm|language-models|ai-basics
flow: Teks dipecah jadi token>Model menghitung kemungkinan>Memilih token berikutnya>Mengulang>Jawaban utuh
glance: Definisi=model bahasa besar yang dilatih dari banyak teks|Cara kerja=memprediksi token berikutnya|Batasan=bisa keliru dan terbatas pada konteks
anchors: LLM adalah|apa itu LLM|model bahasa besar|large language model|LLM itu apa
sources: Dokumentasi Claude, ikhtisar model|https://platform.claude.com/docs/en/about-claude/models/overview;;Google, panduan machine learning tentang model bahasa besar|https://developers.google.com/machine-learning/resources/intro-llms;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework;;OpenAI Help Center, praktik terbaik prompt|https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-the-openai-api
related: tokens, context, hallucination
level: Pemula
value: A runnable 15-line bigram next-word toy in Python that shows why the same prompt gives different answers, plus a when-to-use-an-LLM-vs-search-calculator-rules decision list.
verified: 2026-12-02
format: explainer-deep
opening: question
---

Kalau model bahasa besar hanya menebak kata berikutnya, bagaimana ia bisa menulis satu esai utuh? Jawaban jujurnya: "menebak kata berikutnya" jauh lebih kaya daripada kedengarannya. Panduan ini menjelaskan **apa itu LLM** dengan membongkar mesinnya lapis demi lapis. LLM, atau large language model (model bahasa besar), adalah teknologi di balik ChatGPT, Claude, Gemini, dan banyak asisten lain. Kamu tidak perlu matematika, tetapi kita turun sampai demo yang bisa dijalankan.

## Satu analogi: pelengkap otomatis yang membaca satu perpustakaan

Bayangkan baris saran kata di atas keyboard ponsel. Setelah "selamat pagi" ia menawarkan tiga kata. Sekarang bayangkan versi yang dilatih bukan dari pesanmu, melainkan dari kumpulan raksasa buku, artikel, kode, dan percakapan, serta dilatih mengikuti instruksi, bukan sekadar melanjutkan kalimat. Beri ia "Kucing itu duduk di atas" dan ia condong ke "tikar" atau "lantai". Beri satu paragraf lalu minta melanjutkan, dan ia terus memilih potongan berikutnya, berulang-ulang.

Analogi ini punya batas, dan kami tandai di sepanjang jalan. Keyboard ponsel hanya melihat satu-dua kata terakhir. LLM melihat seluruh percakapan sejauh ini. Perbedaan itulah yang melahirkan esai.

## Seluruh mesin dalam satu diagram

```text
teks kamu
   |
   v
[ 1. Tokenizer ]    "Kucing duduk" -> [Kucing][ duduk] -> angka
   |
   v
[ 2. Transformer ]  banyak lapis; attention memilih token sebelumnya
   |                yang penting untuk token berikutnya
   v
[ 3. Skor ]         satu skor untuk tiap kemungkinan token berikutnya
   |
   v
[ 4. Pengambilan ]  softmax -> probabilitas -> pilih satu (temperature)
   |
   v
token baru --> ditambahkan ke teks --> kembali ke langkah 1 (ulang)
```

Setiap jawaban adalah putaran ini yang dijalankan berkali-kali. Pelatihan menentukan angka-angka di langkah 2. Sisanya urusan administrasi.

## Isi mesin, lapis demi lapis

### Token: yang sebenarnya dibaca model

Model tidak membaca kata seperti kamu. Teks dipotong menjadi **token**: kadang satu kata utuh, kadang bagian kata, tanda baca, atau spasi. Tiap token menjadi deretan angka. Batas, kecepatan, dan tagihan biasanya dihitung dalam token, bukan kata. Panduan [apa itu token](@guide:tokens) punya contohnya, dan [lembar contekan token](@res:tokens) gratis membantu memperkirakan biaya dan batas.

### Attention: bagaimana "-nya" menemukan bendanya

Penemuan kuncinya adalah **transformer**, diperkenalkan lewat makalah 2017 [Attention Is All You Need](https://arxiv.org/abs/1706.03762). Mekanisme attention memungkinkan model menimbang token mana di depan yang paling penting untuk token berikutnya. Pada kalimat "Piala itu tidak muat di koper karena terlalu besar", attention membantu menghubungkan "terlalu besar" dengan piala, bukan koper. Menumpuk banyak lapis seperti ini membuat model sanggup menjaga benang sebuah esai sampai berparagraf-paragraf. Bagian inilah yang tidak bisa dijelaskan analogi keyboard.

### Pelatihan: dari mana angka-angka itu berasal

Pelatihan berlangsung bertahap, dan rinciannya berbeda antarperusahaan.

| Tahap | Yang terjadi | Dampak |
| --- | --- | --- |
| Pra-pelatihan | Membaca teks sangat besar dan belajar menebak token berikutnya | Kemampuan bahasa, pengetahuan luas |
| Penyetelan instruksi | Dilatih dengan contoh pertanyaan dan jawaban yang baik | Menjalankan permintaan, bukan sekadar melanjutkan teks |
| Pelatihan umpan balik | Umpan balik manusia atau otomatis meranking jawaban; model diarahkan ke yang disukai | Lebih membantu, lebih aman, format lebih rapi |
| Evaluasi | Tim menguji kesalahan, bias, dan penyalahgunaan | Perbaikan dan versi baru |

Makalah tentang [melatih model mengikuti instruksi dengan umpan balik manusia](https://arxiv.org/abs/2203.02155) menggambarkan satu cara berpengaruh untuk tahap umpan balik. Untuk dasar yang lebih luas, ada [panduan Google tentang LLM](https://developers.google.com/machine-learning/resources/intro-llms) dan [ikhtisar model Claude](https://platform.claude.com/docs/en/about-claude/models/overview) sebagai contoh dokumentasi penyedia.

### Mengapa sebuah esai bisa muncul

Agar pandai menebak token berikutnya di miliaran kalimat, model harus menangkap tata bahasa, gaya, fakta umum, struktur argumen, dan format kode. Esai tidak direncanakan seperti rencana manusia. Ia muncul dari ribuan pilihan token yang terinformasi, masing-masing dipengaruhi semua yang sebelumnya. Itu juga menjelaskan mengapa model bisa memulai kalimat dengan yakin lalu terjebak argumennya sendiri: ia tidak selalu tahu akhirnya ketika menulis awalnya.

## Lihat sendiri bagaimana token dipilih

Model mengeluarkan skor (logit) untuk setiap kemungkinan token berikutnya. Softmax mengubah skor menjadi probabilitas, dan temperature menskalakannya sebelum satu token dipilih. Ini jalan di Python 3 mana pun. Skornya karangan untuk ilustrasi, bukan dari model sungguhan:

```python
import math, random

def softmax(logits, temperature=1.0):
    scaled = [x / temperature for x in logits]
    m = max(scaled)                      # kurangi maks agar stabil secara numerik
    exps = [math.exp(x - m) for x in scaled]
    total = sum(exps)
    return [e / total for e in exps]

tokens = ["tikar", "lantai", "sofa", "demokrasi"]
logits = [4.0, 3.0, 2.5, -2.0]          # skor karangan
for t in (0.2, 1.0, 2.0):
    print(t, [f"{w}:{p:.2f}" for w, p in zip(tokens, softmax(logits, t))])
print(random.choices(tokens, weights=softmax(logits, 1.0))[0])
```

Pada temperature 0,2 "tikar" mendapat sekitar 0,99; pada 2,0 turun ke sekitar 0,47 dan kata yang kecil kemungkinannya mendapat bagian lebih besar. Temperature rendah membuat keluaran lebih stabil, yang tinggi lebih bervariasi. Bahkan pada pengaturan sangat rendah, model yang di-host sering tidak sepenuhnya bisa direproduksi, jadi jangan membuat uji yang menuntut teks identik dua kali. [Panduan prompt](@guide:prompts) menunjukkan cara bereksperimen dengan pengaturan ini.

## Di mana analogi patah: batas dan alat yang tepat

**Apa yang bukan LLM.** Ia bukan mesin pencari: kecuali tersambung ke alat pencarian atau dokumen, ia menghasilkan teks dari pola, bukan mencari rujukan. Ia bukan basis data fakta: ia menyimpan pola statistik, sehingga bisa mencampur atau mengarang detail. Kefasihannya adalah sifat tulisannya, bukan jaminan akurasi. Kerangka seperti [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) mengingatkan agar risiko ini dikelola, bukan diabaikan.

**Mengapa ia mengarang.** Tujuannya adalah kelanjutan yang masuk akal, jadi ketika informasi andal tidak ada, teks yang paling masuk akal bisa salah. Lebih mungkin terjadi pada fakta langka, peristiwa terbaru, kutipan persis, angka, dan referensi. Lihat [halusinasi AI](@guide:hallucination).

**Ingatan adalah jendela konteks.** Model hanya "melihat" token di dalam jendelanya: pesanmu, balasannya, serta berkas atau hasil alat. Ia tidak membawa ingatan tersembunyi dari chat lalu kecuali fitur memori aktif. Lihat [jendela konteks](@guide:context).

**Biaya dan batas pengetahuan.** Pada desain transformer standar, kerja attention tumbuh lebih cepat daripada linear terhadap panjang masukan, salah satu sebab masukan panjang lebih mahal dan lebih lambat. Penyedia menagih per token dan menerbitkan harga terkini. Model juga tidak tahu apa pun setelah data pelatihannya berakhir kecuali ada alat yang memasoknya.

| Pekerjaan | Paling cocok | Alasan |
| --- | --- | --- |
| Menyusun draf, menulis ulang, merangkum teks yang diberikan | LLM | Bahasa adalah kekuatannya |
| Mencari fakta terbaru | Mesin pencari, atau LLM dengan pencarian | Butuh sumber segar yang bisa dikutip |
| Hitungan, tanggal, jumlah yang pasti | Kode atau kalkulator | Deterministik dan bisa diuji |
| Jawaban dari dokumenmu | LLM plus pengambilan dokumen ([RAG](@guide:rag)) | Memberinya teks yang tepat untuk dibaca |

Kebiasaan praktis mengikuti mekanismenya: bersikap spesifik (lihat [menulis prompt yang lebih baik](@guide:prompts) dan [OpenAI tentang praktik terbaik prompt](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-the-openai-api)), sertakan teks sumber saat fakta penting, periksa nama, angka, tanggal, dan kutipan, dan perlakukan jawaban pertama sebagai draf. Bila model diberi alat untuk bertindak, itu masuk wilayah [agen AI](@guide:agents), dan kebiasaan di [memakai AI dengan aman](@guide:safety) makin penting.

**Kapan ini tidak berlaku.** Gambaran "menebak token berikutnya" akurat untuk mekanisme inti, tetapi produk nyata menambahkan tahap pelatihan, alat, pencarian, dan kadang langkah penalaran tambahan. Untuk sistem seperti itu, "ia hanya menebak kata berikutnya" meremehkan apa yang dilakukan produknya, sedangkan "ia memahami" melebih-lebihkan. Ukuran model sering tidak dipublikasikan, jadi skeptislah pada satu angka parameter yang dikutip.

## Latihan dengan token

Cara tercepat merasakan cara kerja LLM adalah melihat token dan konteks dalam praktik. Buka [lembar contekan token](@res:tokens) gratis kami, coba satu prompt milikmu, dan lihat bagaimana pesan lebih panjang memakai lebih banyak jendela. Setelah itu, prediksi token berikutnya tak lagi abstrak.

## Poin penting

- LLM adalah model bahasa besar yang dilatih menebak token berikutnya dalam teks.
- Attention terhadap token sebelumnya, diulang dalam putaran, mengubah prediksi menjadi esai, kode, dan percakapan.
- Pelatihan memadukan membaca teks dalam jumlah besar dengan contoh instruksi dan umpan balik.
- LLM bukan mesin pencari atau basis data, dan teks yang fasih tetap bisa salah.
- Beri konteks dan teks sumber, lalu verifikasi detail penting.

## FAQ

### Apa itu LLM dengan kata sederhana?

LLM adalah program komputer yang dilatih dari teks dalam jumlah sangat besar untuk menebak kelanjutan sebuah kalimat. Dengan melakukannya berulang kali, ia bisa menjawab pertanyaan, merangkum, menerjemahkan, dan menulis. Ia tidak mencari jawaban kecuali tersambung ke alat.

### Apakah ChatGPT itu LLM?

ChatGPT adalah produk obrolan yang dibangun di atas model bahasa besar. Modelnya adalah mesin; aplikasinya menambahkan antarmuka chat, aturan keamanan, dan kadang alat seperti pencarian atau pembaca berkas. Claude dan Gemini bekerja serupa.

### Bagaimana LLM belajar?

Pertama mereka belajar pola bahasa dengan menebak teks dari kumpulan data sangat besar. Lalu mereka disetel dengan contoh jawaban baik dan umpan balik agar mengikuti instruksi dan berperilaku lebih membantu. Tiap perusahaan berbeda metode dan jarang membuka semua rincian.

### Mengapa LLM salah soal fakta?

Mereka menghasilkan teks yang masuk akal, bukan mengambil fakta terverifikasi. Bila informasi langka, hilang, atau ambigu, kelanjutan paling masuk akal bisa keliru. Beri model bahan sumber dan verifikasi apa pun yang penting.

### Apakah LLM berpikir atau memahami?

Ini diperdebatkan. Ia bisa mengerjakan tugas yang tampak seperti penalaran, tetapi bekerja dengan memproses angka yang dipelajari dari teks dan bisa gagal dengan cara mengejutkan. Paling aman memperlakukannya sebagai alat teks yang kuat dan hasilnya kamu periksa, bukan pikiran yang tak pernah salah.
