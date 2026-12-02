# Apa Itu Token AI? Panduan Sederhana untuk Pemula

> Apa itu token AI: satuan yang dibaca, ditulis, dan ditagih oleh model AI. Pelajari cara menghitungnya dan cara menghemat token sehari-hari.

Kalau kamu pernah memakai ChatGPT, Claude, atau Gemini, kamu pasti pernah bertemu dengan kata **token**. Kata ini muncul di halaman harga, di batas pemakaian, dan di pesan galat seperti "maximum context length exceeded". Namun, kebanyakan penjelasan tentang token entah melewatkannya begitu saja atau menguburnya di balik rumus matematika. Panduan ini menjelaskan **apa itu token AI** dengan bahasa sehari-hari, menunjukkan cara memperkirakan jumlahnya tanpa alat apa pun, dan memberi kamu kebiasaan praktis yang menghemat uang sekaligus waktu.

## Apa itu token?

Token adalah potongan teks terkecil yang diolah oleh model bahasa AI. Sebelum model membaca pesanmu, sebuah program bernama **tokenizer** memotong teks menjadi beberapa bagian. Bagian-bagian itulah yang disebut token. Model tidak pernah melihat huruf atau kalimat utuh seperti yang kamu lihat. Yang ia terima adalah urutan ID token, yaitu angka-angka yang menunjuk ke entri dalam sebuah kosakata tetap.

Satu token bisa berupa:

- satu kata utuh yang umum, seperti `the` atau `water`
- bagian dari kata yang panjang atau jarang dipakai, misalnya `un` + `believ` + `able`
- satu karakter atau satu tanda baca
- spasi yang menempel pada kata sesudahnya
- potongan kode, seperti `def` atau `();`

Pembagian yang persis bergantung pada tokenizer milik model tersebut. Keluarga model yang berbeda memakai tokenizer yang berbeda, sehingga kalimat yang sama bisa menghasilkan jumlah token yang berbeda di produk yang berbeda.

## Cara cepat memperkirakan jumlah token

Untuk perkiraan kasar, kamu tidak butuh perangkat lunak. [Artikel bantuan OpenAI tentang token](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) memberikan patokan untuk teks bahasa Inggris biasa: **satu token kira-kira empat karakter, atau sekitar tiga perempat kata**. Artinya:

| Teks | Perkiraan ukuran dalam token |
| --- | --- |
| Satu kalimat pendek | 15 sampai 25 |
| Satu paragraf sekitar 100 kata | 130 sampai 140 |
| Satu halaman sekitar 500 kata | 650 sampai 700 |
| Artikel 5.000 kata | 6.500 sampai 7.000 |

Anggap angka-angka ini hanya sebagai gambaran kasar. Jumlah sebenarnya bervariasi menurut kosakata, format, dan bahasa. Kalau kamu butuh angka yang tepat, pakai penghitung token yang disediakan penyedia layananmu. Anthropic menyediakan [endpoint penghitung token](https://platform.claude.com/docs/en/build-with-claude/token-counting), OpenAI merilis pustaka sumber terbuka [tiktoken](https://github.com/openai/tiktoken), dan API Gemini punya [metode count tokens](https://aistudio.google.com/docs/tokens).

## Mengapa bahasa lain dan kode sering lebih boros

Tokenizer dibangun dari kumpulan teks yang sangat besar, dan bahasa Inggris biasanya mendominasi kumpulan itu. Akibatnya, kata bahasa Inggris sering kali hanya satu token, sedangkan kata dalam bahasa Indonesia, Portugis, Jerman, atau Vietnam bisa terpecah menjadi lebih banyak potongan. Kata berimbuhan yang panjang, seperti "ketidakpastian", bisa terbelah menjadi beberapa token. Jadi, gagasan yang sama yang ditulis dalam dua bahasa bisa memakai jumlah token yang jelas berbeda. Selisihnya bergantung pada tokenizer, sehingga tidak ada satu angka pengali yang bisa kamu percaya begitu saja.

Kode dan data terstruktur berperilaku serupa. Indentasi, tanda kurung, tanda kutip, dan nama variabel yang panjang semuanya menambah token. File JSON yang dirapikan dengan banyak tingkat bersarang bisa jauh lebih berat daripada informasi yang sama yang ditulis sebagai daftar pendek.

Pelajaran praktisnya: **ukur, jangan menebak**, terutama kalau kamu bekerja dengan beberapa bahasa atau menempelkan banyak kode.

## Mengapa token penting

Token juga menentukan seberapa mahal sebuah [agen AI](https://aistepguide.com/id/guides/agen-ai-adalah/) yang berputar banyak langkah, karena setiap langkah mengirim ulang riwayat.

### 1. Token menentukan harga

Sebagian besar API AI menagih per token. Biasanya ada satu tarif untuk **token input** (apa yang kamu kirim) dan tarif lain, yang sering kali lebih mahal, untuk **token output** (apa yang ditulis balik oleh model). Langganan seperti aplikasi chat menyembunyikan hal ini di balik harga bulanan, tetapi tetap ada batas pemakaian, dan batas itu terkait dengan konsumsi token.

### 2. Token menentukan batas memori

Setiap model punya **jendela konteks**, yaitu jumlah token maksimum yang bisa ditangani dalam satu percakapan. Promptmu, pesan-pesan sebelumnya, file yang dilampirkan, dan jawaban model, semuanya dihitung. Ketika batas tercapai, aplikasi akan menolak, memotong pesan lama, atau merangkumnya. Panduan kami tentang [jendela konteks](https://aistepguide.com/id/guides/jendela-konteks-ai-dijelaskan/) membahas hal ini lebih dalam.

### 3. Token memengaruhi kecepatan

Model menghasilkan teks satu token demi satu token. Jawaban yang lebih panjang butuh waktu lebih lama untuk tiba, dan input yang lebih panjang butuh waktu lebih lama untuk diproses. Kalau kamu ingin balasan lebih cepat, minta output yang lebih pendek.

### 4. Token memengaruhi kualitas

Lebih banyak token belum tentu lebih baik. Prompt raksasa yang tidak fokus bisa mengubur instruksi yang penting. Memberi model persis apa yang ia butuhkan, tidak kurang dan tidak lebih, sering kali memperbaiki jawaban sekaligus menurunkan biaya.

## Cara menghemat token

Berikut kebiasaan yang berlaku hampir di semua alat.

1. **Buka chat baru untuk topik baru.** Percakapan yang panjang dikirim ulang ke model pada setiap giliran, jadi pesan lama yang tidak relevan terus memakan biaya.
2. **Jelaskan output dengan spesifik.** "Rangkum dalam lima poin" lebih hemat dan lebih berguna daripada permintaan yang terbuka.
3. **Tempel hanya yang dibutuhkan** (lihat [kebiasaan menulis prompt](https://aistepguide.com/id/guides/cara-menulis-prompt-ai/)). Alih-alih seluruh dokumen, tempel bagian yang relevan, atau minta model bekerja dari ringkasan singkat yang kamu tulis sendiri.
4. **Buang teks pengisi.** Tanda tangan email, header yang berulang, dan penafian panjang menambah token tanpa menambah makna.
5. **Gunakan struktur dengan bijak.** Daftar poin yang rapi biasanya lebih ringan daripada paragraf panjang berisi konteks, tetapi JSON dengan banyak tingkat bersarang bisa lebih berat daripada teks biasa.
6. **Pakai ulang instruksi yang tetap.** Kalau kamu mengirim instruksi panjang yang sama setiap kali, pelajari [prompt caching](https://aistepguide.com/id/guides/prompt-caching-adalah/), yang ditawarkan banyak penyedia untuk menurunkan biaya teks yang berulang.
7. **Pilih ukuran model yang tepat.** Model yang lebih kecil lebih murah per token dan sering kali cukup untuk tugas sederhana seperti klasifikasi atau pemformatan.

## Kesalahpahaman yang umum

**"Satu token sama dengan satu kata."** Tidak benar. Kata pendek yang umum sering kali satu token, tetapi kata panjang, nama, dan angka bisa memakai beberapa token.

**"Token hanya soal apa yang saya ketik."** Juga tidak benar. Instruksi sistem, pesan sebelumnya, file yang diunggah, hasil alat, dan balasan model semuanya dihitung.

**"Kalau jawabannya pendek, tagihannya kecil."** Beberapa model memakai token tambahan untuk bernalar secara internal sebelum menjawab, dan token penalaran itu bisa ditagih sebagai output. Cek dokumentasi penyedia layananmu untuk mengetahui cara kerjanya pada model yang kamu pakai.

**"Semua penyedia menghitung dengan cara yang sama."** Tidak. Selalu periksa penghitung untuk model spesifik yang kamu gunakan.

## Contoh perhitungan kecil

Bayangkan kamu menempelkan laporan sepanjang 3.000 kata lalu meminta ringkasan. Dengan patokan tadi, laporan itu sekitar 4.000 token. Kamu menambahkan instruksi 50 kata, sekitar 70 token, dan menerima ringkasan 200 kata, sekitar 270 token. Dalam satu giliran itu kamu mengirim sekitar 4.070 token input dan menerima sekitar 270 token output. Kalau sekarang kamu mengajukan pertanyaan lanjutan di chat yang sama, banyak aplikasi mengirim ulang seluruh percakapan sebelumnya, sehingga giliran berikutnya sudah dimulai dengan lebih dari 4.300 token sebelum kamu mengetik sepatah kata pun. Itulah sebabnya memulai chat baru, atau meminta model bekerja dari ringkasan singkat, bisa menghemat begitu banyak.

## Pembahasan lebih dalam

**Cara penghitungan sebenarnya.** Kebanyakan tokenizer memakai varian byte pair encoding: rangkaian karakter yang sering muncul dijadikan satu entri kosakata, yang jarang dipecah. Itu sebabnya `water` bisa satu token, sedangkan nama yang langka terbelah jadi beberapa. Kosakata berubah antargenerasi model. Dokumentasi Anthropic menyebut model Claude 4.7 ke atas memakai [tokenizer](https://platform.claude.com/docs/en/build-with-claude/token-counting) yang lebih baru dan menghasilkan sekitar 30 persen lebih banyak token untuk teks yang sama, jadi hitung ulang sebelum memakai perkiraan lama untuk anggaran.

**Hitung sendiri (khusus encoding OpenAI).** Pasang dengan `pip install tiktoken`, lalu:

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # cek README tiktoken untuk encoding model yang kamu pakai
samples = {
    "en": "Where is the nearest train station?",
    "id": "Di mana stasiun kereta terdekat?",   # ganti dengan teksmu sendiri
    "kode": "def add(a, b):\n    return a + b",
}
for name, text in samples.items():
    print(name, len(text), "karakter ->", len(enc.encode(text)), "token")
```

Skrip ini tidak menghitung token Claude atau Gemini. Untuk keduanya, pakai endpoint penyedia yang ditautkan di bawah. Jalankan pada prompt aslimu, bukan pada contoh kami.

**Hitungan biaya (dengan asumsi yang disebutkan).** Misalkan chat dimulai dengan system prompt 1.000 token dan setiap giliran menambah 500 token (pesanmu plus balasan), tanpa caching. Giliran ke-*n* mengirim sekitar 1.000 + 500 x (n - 1) token input. Selama 10 giliran kamu ditagih sekitar 32.500 token input, padahal chat-nya sendiri berakhir di kira-kira 6.000 token. Biaya = `(input x harga_input + output x harga_output) / 1.000.000`, memakai harga per juta token di halaman harga penyedia. Angka di atas hanya ilustrasi asumsi, bukan pengukuran.

**Jebakan yang perlu diwaspadai:**

- Memperkirakan dari jumlah kata untuk bahasa Vietnam, Portugis, kode, atau JSON, padahal rasionya bergeser.
- Lupa pada input tersembunyi: definisi alat, system prompt, dokumen hasil pencarian.
- Lupa bahwa token penalaran bisa dihitung sebagai output.
- Menetapkan batas output terlalu kecil sehingga balasan terpotong di tengah kalimat.
- Menganggap jumlah token itu pasti. Anthropic sendiri menyebut hitungannya sebagai perkiraan.

**Kapan saran ini TIDAK berlaku.** Kalau kamu hanya memakai aplikasi chat berlangganan tarif tetap dan tidak pernah kena batas, menghitung token tidak sepadan dengan waktumu. Aturan empat karakter juga berpusat pada bahasa Inggris. Untuk bahasa Indonesia dan bahasa lain, ukur sendiri.

## Poin-poin penting

- Token adalah potongan kecil teks, kira-kira empat karakter dalam bahasa Inggris.
- Input dan output sama-sama dihitung, dan biasanya sama-sama ditagih.
- Jendela konteks diukur dalam token, jadi token membatasi seberapa banyak yang bisa "diingat" model sekaligus.
- Bahasa, kode, dan format mengubah jumlahnya, jadi gunakan penghitung sungguhan saat hasilnya penting.
- Prompt yang singkat dan fokus, chat baru, dan caching adalah penghematan yang paling mudah.

Mau pengingat satu halaman? Unduh [lembar contekan token](https://aistepguide.com/id/resources/lembar-contekan-token/) gratis di bawah dan simpan di dekat keyboard-mu.

**Sumber (diperiksa 2026-12-02)**

- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [OpenAI tiktoken di GitHub](https://github.com/openai/tiktoken)
- [Anthropic: Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Google Gemini API: Tokens](https://aistudio.google.com/docs/tokens)

## Tanya Jawab (FAQ)

### Berapa token dalam 1.000 kata?

Untuk bahasa Inggris biasa, sekitar 1.300 sampai 1.400 token, memakai patokan tiga perempat kata per token. Bahasa lain dan kode bisa menghasilkan jumlah yang lebih tinggi, jadi gunakan penghitung dari penyedia layananmu untuk angka yang pasti.

### Apakah spasi dan tanda baca dihitung sebagai token?

Ya, keduanya bagian dari teks yang diproses tokenizer. Spasi biasanya menempel pada kata berikutnya, dan tanda baca sering menjadi token tersendiri.

### Apakah gambar dan file juga memakai token?

Kebanyakan model modern bisa menerima gambar, PDF, dan file lain, dan semuanya juga diubah menjadi token. Jumlahnya bergantung pada jenis file, ukuran, dan aturan penyedia, jadi cek dokumentasi untuk model yang kamu pakai.

### Mengapa teks yang sama menghasilkan jumlah token berbeda di alat yang berbeda?

Setiap keluarga model punya tokenizer dan kosakata sendiri. Kosakata yang berbeda memotong teks yang sama dengan cara yang berbeda, sehingga jumlahnya pun berbeda.

### Bisakah saya melihat pemakaian token di aplikasi chat?

Sebagian aplikasi menampilkan pemakaian atau memberi peringatan saat percakapan mulai terlalu panjang. Kalau aplikasimu tidak punya fitur itu, perkirakan dengan aturan empat karakter per token, atau tempel teksmu ke penghitung token milik penyedia.

---
AI Step Guide · https://aistepguide.com/id/guides/apa-itu-token-ai/
