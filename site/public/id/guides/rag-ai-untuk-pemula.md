# RAG AI Adalah: Panduan untuk Pemula

> RAG AI adalah retrieval-augmented generation. Pahami cara kerjanya, kapan memilihnya dibanding fine-tuning, dan cara membuat versi pertamamu.

Asisten AI tahu banyak hal, tetapi mereka tidak tahu **dokumenmu**: buku panduan perusahaanmu, manual produkmu, catatanmu. Mereka juga berhenti belajar pada tanggal batas pelatihan. **Retrieval-augmented generation**, yang hampir selalu disingkat **RAG**, adalah cara paling umum untuk menjembatani celah itu. Panduan ini menjelaskan apa itu RAG AI, bagaimana cara kerjanya, apa saja komponennya, di mana ia sering gagal, dan bagaimana membuat versi kecil pertamamu.

## Idenya dalam satu kalimat

RAG berarti: **sebelum model menjawab, cari informasi yang relevan dari sumber tepercaya dan masukkan ke dalam prompt**, sehingga model menjawab memakai materi itu dan tidak hanya mengandalkan ingatannya.

Ini seperti ujian buka buku. Siswa (model) tetap yang menulis jawaban, tetapi ia boleh membuka buku teks terlebih dahulu, dan kamu bisa melihat halaman mana yang ia pakai.

## Mengapa tidak tempel semuanya saja ke prompt?

Kalau materimu pendek, boleh, dan sebaiknya begitu. Untuk kebijakan 3 halaman, menempelkannya lebih sederhana daripada membangun sesuatu. Masalah muncul saat materinya besar. Setiap model punya [jendela konteks](https://aistepguide.com/id/guides/jendela-konteks-ai-dijelaskan/) yang terbatas, dan meskipun kumpulan yang besar muat, mengirim semuanya di setiap pertanyaan itu lambat dan mahal, serta bisa mengubur bagian yang relevan. RAG mengatasinya dengan hanya mengirim **beberapa potongan paling relevan** untuk setiap pertanyaan.

## Cara kerja RAG: alur kerjanya

Sistem RAG yang umum punya dua fase.

### Fase 1: Menyiapkan pengetahuan (dikerjakan di muka)

1. **Kumpulkan** dokumenmu: PDF, halaman web, halaman wiki, tiket dukungan, catatan.
2. **Bersihkan**: buang menu, duplikat, dan noise yang jelas.
3. **Pecah menjadi chunk**: bagi setiap dokumen menjadi bagian-bagian, misalnya beberapa ratus kata masing-masing, sering dengan sedikit tumpang tindih agar gagasan tidak terpotong di tengah. Memecah di batas yang alami seperti judul dan paragraf biasanya lebih baik daripada memotong pada panjang tetap.
4. **Buat embedding**: model embedding mengubah setiap chunk menjadi daftar angka yang menangkap maknanya. Chunk dengan topik yang mirip akan mendapat angka yang mirip.
5. **Simpan** embedding beserta teks aslinya di **vector database** atau indeks pencarian. Banyak database serbaguna sekarang juga mendukung pencarian vektor.

### Fase 2: Menjawab pertanyaan (setiap kali ada yang bertanya)

1. **Ubah pertanyaan menjadi embedding** dengan model embedding yang sama.
2. **Ambil (retrieve)** chunk yang embedding-nya paling dekat dengan pertanyaan. Ini disebut pencarian kemiripan.
3. **Susun prompt**: instruksi, chunk yang diambil, dan pertanyaan.
4. **Hasilkan jawaban**, idealnya dengan rujukan ke chunk mana yang dipakai.

```
pertanyaan -> embedding -> cari di indeks -> chunk teratas
                                              |
        prompt = instruksi + chunk + pertanyaan -> model -> jawaban + sumber
```

## Embedding dengan kata-kata sederhana

Embedding adalah cara menempatkan teks pada peta raksasa yang tak terlihat, sehingga teks dengan makna serupa berada berdekatan. "Bagaimana cara mengatur ulang kata sandi?" dan "Saya lupa login" berdekatan meski hanya sedikit kata yang sama. Itulah sebabnya RAG bisa menemukan bagian yang relevan walaupun pilihan katanya berbeda, sesuatu yang sering terlewat oleh pencarian kata kunci saja.

Banyak sistem produksi menggabungkan keduanya: pencarian kata kunci untuk istilah persis seperti kode produk, dan pencarian embedding untuk makna. Ini sering disebut **hybrid search**.

## RAG versus fine-tuning

Orang sering bertanya apakah mereka sebaiknya "melatih model dengan data kita". Fine-tuning dan RAG menyelesaikan masalah yang berbeda.

| | RAG | Fine-tuning |
| --- | --- | --- |
| Paling cocok untuk | Fakta, dokumen, informasi yang sering berubah | Gaya, format, perilaku khusus |
| Memperbarui pengetahuan | Ganti atau tambah dokumen | Latih ulang model |
| Bisa menampilkan sumber | Ya | Tidak secara alami |
| Upaya penyiapan | Sedang | Lebih tinggi |
| Risiko jawaban usang | Rendah jika indeks diperbarui | Lebih tinggi |

Untuk kebutuhan "menjawab pertanyaan dari dokumen kita", RAG biasanya pilihan pertama yang tepat.

## Di mana RAG sering gagal

RAG bukan akurasi otomatis. Kebanyakan kegagalan berasal dari beberapa penyebab:

- **Chunk yang buruk.** Kalau sebuah chunk memotong tabel menjadi dua atau kehilangan judulnya, model melihat teks yang membingungkan.
- **Retrieval yang salah.** Bagian yang tepat ada, tetapi tidak muncul di hasil teratas. Perbaikannya termasuk chunking yang lebih baik, hybrid search, dan mengurutkan ulang hasil (re-ranking) dengan model lain.
- **Konteks terlalu banyak atau terlalu sedikit.** Mengambil sepuluh chunk yang hanya sedikit relevan bisa mengganggu model. Mengambil hanya satu bisa melewatkan jawabannya.
- **Model mengabaikan sumber.** Katakan secara eksplisit: jawab hanya dari bagian yang diberikan, dan katakan "saya tidak tahu" jika jawabannya tidak ada.
- **Dokumen usang atau bertentangan.** Versi lama sebuah kebijakan di dalam indeks menghasilkan jawaban lama. Jaga indeks tetap mutakhir dan beri label versi.
- **Paparan data sensitif.** Kalau pertanyaan semua pengguna mencari di indeks yang sama, pastikan aturan akses dihormati, sehingga orang hanya mengambil apa yang boleh mereka lihat.

## Instruksi sederhana untuk tahap pembuatan jawaban

```
Jawab pertanyaan hanya dengan memakai bagian di bawah ini.
Jika bagian tersebut tidak memuat jawabannya, katakan bahwa kamu tidak menemukannya.
Setelah setiap klaim, sebutkan nomor bagian seperti [2].

Bagian:
[1] ...
[2] ...

Pertanyaan: ...
```

Satu prompt ini mencegah banyak halusinasi dan membuat jawaban lebih mudah diperiksa.

## Cara membuat RAG pertamamu, langkah demi langkah

1. **Pilih kasus penggunaan yang kecil dan nyata**: misalnya FAQ 30 halaman atau satu folder manual produk.
2. **Tulis 20 pertanyaan uji** beserta jawaban yang benar dan halaman tempat jawabannya berada. Inilah set evaluasimu.
3. **Mulai dengan penyiapan sederhana**: pecah berdasarkan judul, buat embedding dengan model embedding hosted, simpan di vector store yang ringan atau bahkan file lokal untuk prototipe.
4. **Ambil 3 sampai 5 chunk teratas** dan pakai instruksi di atas.
5. **Jalankan 20 pertanyaanmu** dan tandai setiap jawaban sebagai benar, sebagian benar, atau salah. Catat apakah kegagalannya di retrieval atau di generation.
6. **Perbaiki satu hal dalam satu waktu**: ukuran chunk, hybrid search, re-ranking, redaksi prompt.
7. **Tampilkan sumber kepada pengguna** dan sediakan cara untuk melaporkan jawaban yang buruk.

Ada framework dan layanan terkelola yang mengotomatiskan sebagian besar langkah ini, dan beberapa produk AI sudah menyertakan fitur bawaan "chat dengan file-mu". Itu cara yang baik untuk mempelajari konsepnya sebelum menulis kode.

## Kapan kamu tidak membutuhkan RAG

- Materimu muat dengan nyaman di dalam prompt, mungkin dengan [prompt caching](https://aistepguide.com/id/guides/prompt-caching-adalah/) agar pembacaan berulang tetap murah.
- Tugasnya membutuhkan penalaran atau penulisan, bukan pencarian fakta.
- Pengetahuannya cukup kecil dan stabil untuk dimasukkan ke dalam instruksi.

## RAG dan agen

Sebuah [agen AI](https://aistepguide.com/id/guides/agen-ai-adalah/) dapat memakai retrieval sebagai salah satu alatnya, memutuskan kapan mencari, apa yang dicari, dan apakah perlu mencari lagi jika hasil pertama lemah. Banyak sistem modern adalah campuran dari kedua gagasan ini.

## Pembahasan lebih dalam: membuat retrieval bisa diukur

Artikel ini panduan konsep. Bagian ini fokus pada memutuskan dan memeriksa.

**Kerangka keputusan**

| Situasimu | Coba dulu | Konsekuensi |
| --- | --- | --- |
| Di bawah beberapa lusin halaman, jarang berubah | Tempel semuanya, lalu cache ([prompt caching](https://aistepguide.com/id/guides/prompt-caching-adalah/)) | Sederhana, tetapi biaya naik di setiap pertanyaan |
| Ratusan halaman, berubah tiap minggu | RAG dengan hybrid search | Kamu mengurus chunking, indeks, dan evaluasi |
| Jawaban butuh gaya khas, bukan fakta | Prompt yang lebih baik, baru fine-tuning | Fine-tuning tidak menambah fakta yang andal dan bisa dikutip |

**Pemeriksaan retrieval minimal (sekitar 15 baris).** Asumsinya kamu sudah `pip install sentence-transformers numpy`; nama model di bawah hanyalah satu opsi kecil yang umum, jadi cek [dokumentasi Sentence Transformers](https://www.sbert.net/) untuk pilihan terbaru.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

chunks = ["...teks chunk 0...", "...teks chunk 1..."]   # chunk milikmu sendiri
tests = [("Bagaimana cara mengatur ulang kata sandi?", 0)]  # (pertanyaan, indeks chunk yang benar)

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(chunks, normalize_embeddings=True)   # vektor satuan, jadi dot product = cosine

hits = 0
for question, right in tests:
    q = model.encode([question], normalize_embeddings=True)[0]
    top3 = np.argsort(-(emb @ q))[:3]
    hits += right in top3
print(f"hit rate@3: {hits}/{len(tests)}")
```

Jalankan pada 20 pertanyaanmu. Kalau chunk yang benar tidak muncul di 3 teratas, perbaiki retrieval sebelum menyentuh prompt. Angka yang keluar adalah milikmu sendiri, bukan tolok ukur umum. Model sederhana ini dilatih terutama untuk bahasa Inggris; untuk dokumen berbahasa Indonesia, pilih model embedding multibahasa dan uji ulang.

**Mode kegagalan yang perlu diketahui**

- **Chunk yatim.** Chunk yang berbunyi "pendapatan naik 3%" tidak menyebut nama perusahaannya. Tulisan [contextual retrieval dari Anthropic](https://www.anthropic.com/news/contextual-retrieval) menambahkan penjelasan singkat di depan setiap chunk; pada set ujinya sendiri, kegagalan retrieval top-20 turun dari 5,7% ke 2,9% bila digabung dengan pencarian kata kunci (hasilmu akan berbeda).
- **Bias posisi.** Model memakai informasi di tengah input panjang kurang andal dibanding di awal atau akhir ([Liu dkk.](https://arxiv.org/abs/2307.03172)). Taruh chunk terbaik di depan dan jaga jumlahnya tetap sedikit.
- **Dokumen beracun.** Halaman yang diambil bisa memuat instruksi yang ditujukan ke model. Perlakukan teks hasil retrieval sebagai data dan ikuti [panduan prompt injection OWASP](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): hak akses minimum, konten tak tepercaya diberi label, tindakan berisiko perlu persetujuan manusia. Lihat juga [panduan keamanan AI](https://aistepguide.com/id/guides/menggunakan-ai-dengan-aman/).
- **Kebocoran akses.** Saring berdasarkan izin si penanya sebelum retrieval, bukan setelah jawaban dibuat.

**Kapan saran ini TIDAK berlaku.** Kalau seluruh korpusmu muat dalam satu prompt, lewati pipeline ini. Kalau pertanyaanmu menuntut penalaran lintas banyak dokumen sekaligus (misalnya "rangkum semua kontrak"), top-k retrieval biasa kurang cocok, jadi pertimbangkan pencarian berbasis agen atau meringkas lebih dulu. Gagasan aslinya ada di [Lewis dkk. (2020)](https://arxiv.org/abs/2005.11401); anggap itu latar belakang, bukan resep.

## Poin-poin penting

- RAG mengambil teks yang relevan lebih dulu, lalu meminta model menjawab berdasarkan teks itu.
- Alurnya: chunk, embed, simpan, ambil, hasilkan jawaban dengan kutipan.
- Lebih baik daripada fine-tuning untuk fakta yang berubah, dan bisa menampilkan sumber.
- Kualitas sebagian besar ditentukan oleh chunking, retrieval, dan instruksi yang jelas.
- Uji dengan set pertanyaan tetap sebelum mempercayainya.

Pakai [checklist pemula RAG](https://aistepguide.com/id/resources/checklist-rag-pemula/) gratis di bawah saat merencanakan proyek pertamamu.

### Sumber (diperiksa 2026-12-02)

- [Lewis dkk., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)](https://arxiv.org/abs/2005.11401)
- [Liu dkk., Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Dokumentasi Sentence Transformers](https://www.sbert.net/)

## Tanya Jawab (FAQ)

### RAG singkatan dari apa?

Retrieval-augmented generation: generasi jawaban oleh model diperkaya dengan informasi yang diambil.

### Apakah RAG menghentikan halusinasi sepenuhnya?

Tidak. Ia menguranginya dengan mendasarkan jawaban pada teks yang diberikan, tetapi model masih bisa salah membaca atau menggeneralisasi berlebihan. Kutipan, instruksi yang ketat, dan evaluasi membantu.

### Apakah saya butuh vector database?

Untuk prototipe kecil, belum tentu. File sederhana atau indeks di memori mungkin sudah cukup. Untuk kumpulan yang besar atau sering diperbarui, vector database atau database dengan pencarian vektor lebih praktis.

### Seberapa besar sebaiknya chunk?

Tidak ada angka yang berlaku universal. Banyak proyek mulai dengan beberapa ratus kata lalu menyesuaikan setelah pengujian. Hormati batas alami seperti judul, dan uji beberapa ukuran terhadap set pertanyaanmu.

### Apakah RAG itu privat?

Tergantung di mana dokumen dan embedding-mu disimpan dan layanan mana yang memprosesnya. Baca kebijakan data semua penyedia yang terlibat, dan pertahankan kontrol akses.

---
AI Step Guide · https://aistepguide.com/id/guides/rag-ai-untuk-pemula/
