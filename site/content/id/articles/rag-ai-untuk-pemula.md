---
id: rag
title: RAG untuk Pemula: Jawaban atas Pertanyaan Skeptis
description: RAG (retrieval-augmented generation) lewat pertanyaan rekan yang skeptis: apa itu, kapan tidak perlu, bagaimana gagal, dan cara mengujinya sendiri.
date: 2026-11-22
order: 5
resource: rag
related: context, caching, settings, choose-approach, agents
value: A measurable retrieval check, a decision table for paste vs RAG vs fine-tuning, and sourced failure modes.
verified: 2026-12-02
sources: Lewis et al., Retrieval-Augmented Generation (2020)|https://arxiv.org/abs/2005.11401;;Liu et al., Lost in the Middle|https://arxiv.org/abs/2307.03172;;Anthropic, Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/;;Sentence Transformers documentation|https://www.sbert.net/
format: qa-interview
opening: mistake
---

Kesalahan RAG yang paling sering terjadi adalah membangunnya terlalu dini: tim memasang basis data vektor, jalur embedding, dan skrip pemotong teks untuk kebijakan tiga halaman yang sebenarnya muat di dalam prompt. Kesalahan sebaliknya sama umumnya: menempel seribu halaman ke setiap permintaan lalu heran kenapa lambat, mahal, dan jawabannya kabur. Halaman ini berbentuk tanya jawab, disusun dari pertanyaan yang biasanya diajukan rekan kerja yang skeptis sebelum menyetujui proyek RAG. Jawabannya sengaja pendek.

## Dasar-dasarnya

### Apa itu RAG dalam satu kalimat?

Sebelum model menjawab, perangkat lunak Anda mencari teks yang relevan dari sumber tepercaya dan memasukkannya ke prompt, sehingga model menjawab dari bahan itu, bukan hanya dari ingatannya. Namanya retrieval-augmented generation.

### Kenapa tidak tempel saja semua dokumen kita ke prompt?

Kalau muat, lakukan persis itu. Setiap model punya [jendela konteks](@guide:context) yang terbatas, dan bahkan ketika kumpulan dokumen besar muat, mengirim semuanya di setiap pertanyaan itu lambat, mahal, dan bisa menenggelamkan bagian yang relevan. RAG hanya mengirim beberapa potongan paling relevan untuk tiap pertanyaan.

### Apa saja bagian yang bergerak?

Dua fase. Sebelumnya, Anda mengumpulkan, membersihkan, memotong menjadi chunk, meng-embed, dan menyimpan dokumen. Untuk tiap pertanyaan, Anda meng-embed pertanyaan, mengambil chunk terdekat, menyusun prompt, lalu membuat jawaban.

```
pertanyaan -> embed -> cari di indeks -> chunk teratas
                                          |
     prompt = instruksi + chunk + pertanyaan -> model -> jawaban + sumber
```

### Embedding itu sebenarnya apa?

Daftar angka yang menempatkan sepotong teks pada peta makna. "Bagaimana cara reset kata sandi?" dan "saya lupa login" mendarat berdekatan meski hampir tidak berbagi kata. Itu sebabnya pencarian ini menemukan bagian yang terlewat oleh pencarian kata kunci. Banyak sistem produksi menggabungkan keduanya, sering disebut hybrid search, agar istilah persis seperti kode produk tetap cocok.

## Keberatan sang skeptis

### Bukankah fine-tuning cara yang "benar" untuk mengajari model data kita?

Biasanya bukan untuk fakta. Fine-tuning mengubah perilaku dan gaya, bukan memberi pengetahuan yang andal, bisa dikutip, dan mudah diperbarui.

| | RAG | Fine-tuning |
| --- | --- | --- |
| Paling cocok untuk | Fakta, dokumen, informasi yang berubah | Gaya, format, perilaku khusus |
| Memperbarui pengetahuan | Ganti atau tambah dokumen | Latih ulang model |
| Bisa menunjukkan sumber | Ya | Tidak secara alami |
| Usaha penyiapan | Sedang | Lebih tinggi |

### Apakah RAG menghentikan halusinasi?

Tidak. Ia mengurangi halusinasi dengan mendasarkan jawaban pada teks yang diberikan. Model tetap bisa salah membaca satu bagian, menggabungkan dua bagian dengan keliru, atau menjawab melampaui isi teks. Gambaran umumnya ada di [panduan halusinasi](@guide:hallucination).

### Bisakah saya percaya jawaban yang mencantumkan sumber?

Hanya kalau Anda memeriksa bahwa bagian yang dikutip memang mendukung klaimnya. Kutipan membuktikan apa yang berhasil diambil, bukan bahwa model membacanya dengan benar. Ambil sampel kutipan dan periksa dengan tangan.

### Instruksi apa untuk langkah penjawab?

Yang lugas:

```
Jawab pertanyaan hanya dengan memakai bagian di bawah.
Jika bagian-bagian itu tidak memuat jawabannya, katakan bahwa jawabannya tidak ditemukan.
Setelah setiap klaim, sebutkan nomor bagian seperti [2].

Bagian:
[1] ...
[2] ...

Pertanyaan: ...
```

### Apakah ini privat?

Tergantung di mana dokumen dan embedding disimpan dan layanan apa yang memprosesnya. Baca kebijakan data tiap penyedia dan pertahankan kontrol akses. Lihat juga [daftar periksa privasi](@guide:ai-privacy-checklist).

## Keputusan

### Kapan sebaiknya melewatkan RAG?

Saat bahan muat dengan lega di prompt (mungkin dengan [prompt caching](@guide:caching) agar pembacaan berulang tetap murah), saat tugasnya penalaran atau penulisan bukan pencarian fakta, atau saat pengetahuannya cukup kecil dan stabil untuk ditaruh di instruksi.

### Bagaimana memilih antara tempel, RAG, dan fine-tuning?


| Situasi Anda | Coba dulu | Konsekuensi |
| --- | --- | --- |
| Di bawah beberapa lusin halaman, jarang berubah | Tempel semuanya, cache | Sederhana, tetapi biaya naik di setiap pertanyaan |
| Ratusan halaman, berubah tiap minggu | RAG dengan hybrid search | Anda mengurus chunking, indeks, dan evaluasi |
| Jawaban butuh gaya khas, bukan fakta | Prompt yang lebih baik, lalu fine-tuning | Fine-tuning tidak menambah fakta yang andal dan bisa dikutip |

### Apa hubungan RAG dengan agen?

[Agen AI](@guide:agents) bisa memakai pencarian sebagai salah satu alat, memutuskan kapan mencari, apa yang dicari, dan apakah perlu mencari lagi bila hasilnya lemah. Banyak sistem modern memadukan keduanya.

## Cara RAG gagal

### Mengapa sistem RAG memberi jawaban buruk?

Terutama karena lima hal, kira-kira dalam urutan yang sebaiknya Anda periksa:

- Chunk buruk: potongan memotong tabel jadi dua atau kehilangan judulnya.
- Pencarian salah: bagian yang tepat ada, tetapi tidak masuk hasil teratas. Chunking yang lebih baik, hybrid search, dan re-ranking membantu.
- Jumlah konteks keliru: sepuluh chunk yang setengah relevan mengganggu, satu chunk mungkin tidak memuat jawabannya.
- Model mengabaikan sumber: katakan secara eksplisit agar menjawab hanya dari sumber.
- Dokumen usang atau bertentangan: versi kebijakan lama di indeks menghasilkan jawaban lama.

### Bagaimana dengan kontrol akses?

Saring berdasarkan izin penanya sebelum pencarian, bukan setelah jawaban dibuat. Kalau tidak, pengguna bisa menerima teks yang tidak boleh ia lihat.

## Lebih dalam: membuat pencarian terukur

### Bagaimana saya tahu pencarian saya sudah bagus?

Ukur sebelum menyentuh prompt. Sketsa di bawah mengasumsikan `pip install sentence-transformers numpy`. Nama model adalah satu opsi kecil yang umum, jadi cek [dokumentasi Sentence Transformers](https://www.sbert.net/) untuk pilihan terbaru.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

chunks = ["...teks chunk 0...", "...teks chunk 1..."]       # chunk milik Anda sendiri
tests = [("Bagaimana cara reset kata sandi?", 0)]            # (pertanyaan, indeks chunk yang benar)

model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(chunks, normalize_embeddings=True)   # vektor satuan, jadi dot product = cosine

hits = 0
for question, right in tests:
    q = model.encode([question], normalize_embeddings=True)[0]
    top3 = np.argsort(-(emb @ q))[:3]
    hits += right in top3
print(f"hit rate@3: {hits}/{len(tests)}")
```

Jalankan pada 20 pertanyaan yang Anda tulis sendiri. Kalau chunk yang benar tidak masuk 3 teratas, benahi pencarian dulu. Angka yang tercetak adalah milik Anda, bukan tolok ukur.

### Apa mode kegagalan yang dikhawatirkan para ahli?


- **Chunk yatim.** Chunk yang berbunyi "pendapatan naik 3%" tidak menyebut nama perusahaannya. Tulisan [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) dari Anthropic menambahkan penjelasan singkat di depan tiap chunk. Pada set uji mereka sendiri, kegagalan pencarian top-20 turun dari 5,7% ke 2,9% jika digabung dengan pencarian kata kunci (hasil Anda akan berbeda).
- **Bias posisi.** Model memakai informasi di tengah input panjang kurang andal dibanding di awal atau akhir ([Liu dkk.](https://arxiv.org/abs/2307.03172)). Taruh chunk terbaik di depan dan jaga jumlahnya kecil.
- **Dokumen beracun.** Halaman yang diambil bisa memuat instruksi yang ditujukan ke model. Perlakukan teks hasil pencarian sebagai data dan ikuti [panduan prompt injection OWASP](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): hak akses minimum, konten tidak tepercaya diberi label, persetujuan manusia untuk tindakan berisiko.

### Kapan semua ini tidak berlaku?

Kalau seluruh korpus Anda muat dalam satu prompt, lewati jalurnya. Kalau pertanyaan butuh penalaran lintas banyak dokumen sekaligus (misalnya "ringkas semua kontrak"), pencarian top-k biasa kurang cocok. Pertimbangkan pencarian berbasis agen atau peringkasan di muka. Gagasan aslinya ada di [Lewis dkk. (2020)](https://arxiv.org/abs/2005.11401), anggap sebagai latar belakang, bukan resep. Untuk membangun lewat kode, ikuti [tutorial RAG praktik](@guide:rag-hands-on-tutorial) kami.

## Membangun versi pertama Anda dalam tujuh langkah

1. Pilih kasus nyata yang kecil, misalnya FAQ 30 halaman.
2. Tulis 20 pertanyaan uji beserta jawaban benar dan halaman asalnya.
3. Pecah dokumen berdasarkan judul, embed, dan simpan di indeks ringan.
4. Ambil 3 sampai 5 chunk teratas dan pakai instruksi di atas.
5. Tandai tiap jawaban benar, sebagian benar, atau salah, dan catat apakah pencarian atau penjawabnya yang gagal.
6. Ubah satu hal setiap kali: ukuran chunk, hybrid search, re-ranking, redaksi.
7. Tampilkan sumber ke pengguna dan beri mereka cara melaporkan jawaban buruk.

Pakai [daftar periksa awal RAG](@res:rag) gratis di bawah saat merencanakan proyek pertama Anda.

## Poin penting

- RAG mengambil teks relevan lebih dulu, lalu meminta model menjawab darinya.
- Lewati saja bila bahannya muat di prompt.
- Ia mengungguli fine-tuning untuk fakta yang berubah, dan bisa menunjukkan sumber.
- Mutu bergantung terutama pada chunking, pencarian, dan instruksi yang lugas.
- Uji dengan set pertanyaan tetap sebelum memercayainya.

## Sumber

**Terakhir diverifikasi: 2026-12-02.**

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2020)](https://arxiv.org/abs/2005.11401)
- [Liu et al., Lost in the Middle](https://arxiv.org/abs/2307.03172)
- [Anthropic, Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Sentence Transformers documentation](https://www.sbert.net/)

## Pertanyaan yang sering diajukan

### RAG singkatan dari apa?

Retrieval-augmented generation: pembuatan jawaban oleh model diperkaya dengan informasi hasil pencarian.

### Apakah RAG menghentikan halusinasi sepenuhnya?

Tidak. Ia menguranginya dengan mendasarkan jawaban pada teks yang diberikan, tetapi model masih bisa salah membaca atau menggeneralisasi berlebihan. Kutipan sumber, instruksi yang ketat, dan evaluasi membantu.

### Apakah saya butuh basis data vektor?

Untuk prototipe kecil, belum tentu. Berkas sederhana atau indeks di memori mungkin cukup. Untuk kumpulan besar atau yang sering diperbarui, basis data vektor atau basis data dengan pencarian vektor lebih praktis.

### Seberapa besar chunk seharusnya?

Tidak ada angka yang berlaku universal. Banyak proyek mulai dari beberapa ratus kata lalu menyesuaikan setelah pengujian. Hormati batas alami seperti judul, dan uji beberapa ukuran dengan set pertanyaan Anda.

### Apakah RAG itu privat?

Tergantung di mana dokumen dan embedding Anda disimpan dan layanan apa yang memprosesnya. Baca kebijakan data setiap penyedia yang terlibat, dan pertahankan kontrol akses.
