---
id: rag
title: Bangun RAG Mini dari Dokumen Anda Sendiri, lalu Ujilah
description: Bangun RAG mini dengan sekitar 25 baris Python, jalankan set uji 17 pertanyaan, dan lihat di mana retrieval gagal: 11 dari 12 pertanyaan literal tepat sasaran, 0 dari 5 parafrasa.
date: 2026-11-22
updated: 2026-12-02
verified: 2026-12-02
format: mini-project
tags: rag | retrieval | set uji | chunking | embedding | evaluasi
value: Retriever 25 baris yang bisa langsung dijalankan, set uji 17 pertanyaan dengan hasil nyata kami, dan cara membedakan kegagalan retrieval dari kegagalan generasi.
image: /img/resources/rag-starter-checklist.svg
image_alt: Alur dari dokumen ke chunk, indeks, lalu hasil teratas, dengan skor uji 11 dari 12 untuk pertanyaan literal dan 0 dari 5 untuk pertanyaan yang diparafrasa.
---

Kami membangun RAG kecil di atas tiga dokumen pendek, lalu mengajukan 17 pertanyaan. Pada 12 pertanyaan yang memakai kata-kata dokumen itu sendiri, chunk yang benar muncul di urutan pertama 11 kali. Pada 5 pertanyaan yang menyampaikan hal sama dengan kata lain, chunk yang benar muncul di urutan pertama **0 kali**. Selisih itulah pelajaran sebenarnya dari RAG: pipeline-nya mudah dibuat, dan set ujilah yang memberi tahu apakah RAG Anda berfungsi.

![Pipeline RAG mini dan hasil uji kami|Dokumen, chunk, indeks, hasil teratas, dan skor 17 pertanyaan](/img/resources/rag-starter-checklist.svg)

Ini adalah proyek mini. Anda akan membangun retriever, menulis set uji, membaca hasilnya, dan memutuskan apa yang perlu diubah. Jika Anda ingin memahami konsepnya dulu, baca [RAG untuk pemula](@guide:rag). Jika Anda ingin tutorial lengkap dengan buku panduan, lihat [tutorial RAG langkah demi langkah](@guide:rag-hands-on-tutorial).

## Mengapa mulai dari versi mini

RAG berarti: sebelum model menjawab, kode Anda mencari teks yang paling relevan dan menaruhnya di prompt. Sebagian besar kegagalan terjadi di pencarian itu, bukan di model. Versi mini memungkinkan Anda melihat pencarian itu gagal, pada data yang cukup kecil untuk Anda baca sendiri.

**Kumpulan dokumen kami.** Tiga checklist asli dari keluarga sumber ini (RAG, jendela konteks, prompt caching), sebagaimana adanya sebelum penulisan ulang ini. Setelah dipecah di heading `##` dan membuang bagian yang kurang dari 8 kata, kami mendapat **16 chunk** dan sekitar 450 kata isi. Jumlahnya kecil, tetapi ini teks nyata dengan tumpang tindih nyata antartopik (ketiganya menyebut "prompt", "pertanyaan" dan "jawaban"), dan itulah yang membuat retrieval sulit.

## Langkah 1: Putuskan apakah Anda butuh RAG

- **Materinya terlalu besar untuk ditempel di setiap prompt.** Mengapa: menempel lebih sederhana dan sering lebih baik. Cara memeriksa: hitung token (sekitar 100 token per 75 kata bahasa Inggris, menurut [artikel bantuan OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)). Jika semuanya muat di jendela model Anda dengan ruang untuk jawaban, tempel saja dan berhenti di situ. Lihat [prompting vs RAG vs fine-tuning](@res:choose-approach).
- **Satu kasus penggunaan yang kecil dan nyata.** Mengapa: "ngobrol dengan semua dokumen kami" tidak bisa diuji. Cara memeriksa: Anda bisa menulis 20 pertanyaan untuknya.
- **Siapa boleh melihat dokumen yang mana.** Mengapa: retrieval mengabaikan izin akses kecuali Anda menambahkannya. Cara memeriksa: pilih dua pengguna dengan hak berbeda, lalu pastikan chunk dari berkas terbatas tidak pernah sampai ke prompt pengguna lain.

## Langkah 2: Siapkan dan pecah

Bersihkan dulu: buang menu, duplikat, dan versi lama. Lalu pecah menurut heading dan paragraf, dengan sedikit tumpang tindih jika bagiannya panjang. Setiap chunk menyimpan nama berkas dan heading-nya, supaya jawaban bisa mengutipnya. Skrip kami melakukannya dalam beberapa baris.

```python
import re, math, glob, os, sys
from collections import Counter

STOP = set("the a an of to and or in is it for on do i my are be with that this at as by from".split())
tok = lambda s: [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]

chunks = []
for f in sorted(glob.glob(sys.argv[1] + "/*.md")):
    body = open(f).read().split("---", 2)[2]          # skip front matter
    for sec in re.split(r"\n(?=## )", body):
        sec = sec.strip()
        if len(sec.split()) >= 8:
            chunks.append((os.path.basename(f), sec.splitlines()[0].lstrip("# "), tok(sec)))

N = len(chunks)
df = Counter(w for _, _, d in chunks for w in set(d))

def score(q, d):
    c = Counter(d)
    s = sum((1 + math.log(c[w])) * math.log(1 + N / df[w]) for w in set(q) if w in c)
    return s / math.sqrt(len(d) + 1)

def retrieve(question, k=3):
    q = tok(question)
    ranked = sorted(chunks, key=lambda ch: -score(q, ch[2]))
    return [(f, h) for f, h, _ in ranked[:k]]
```

Kami menjalankannya pada 2026-12-02 dengan Python 3. Skrip ini memberi skor pada chunk berdasarkan kata yang sama, dibobot menurut kelangkaannya (skor bergaya TF-IDF). Skrip ini **tidak memakai embedding**, jadi ini adalah retriever kata kunci. Itu disengaja: inilah garis dasar yang harus dikalahkan model embedding.

## Langkah 3: Embed dan simpan (versi sebenarnya)

Pada RAG produksi, Anda mengganti `score` dengan ini: meng-embed setiap chunk satu kali dengan satu model embedding, menyimpan vektornya di indeks, meng-embed setiap pertanyaan dengan **model yang sama**, lalu mengambil chunk terdekat. Mencampur dua model menghasilkan jarak yang tidak bermakna. Cara memeriksa: simpan nama model di samping indeks dan tolak kueri dengan model yang berbeda.

## Langkah 4: Menjawab dari kutipan

Kirim 3 sampai 5 chunk teratas ke model dengan instruksi yang ketat. Pakai pencarian hibrida (kata kunci plus vektor) jika istilah yang persis, seperti kode produk, penting. Prompt-nya:

```text
Answer the question using only the passages below.
If the passages do not contain the answer, say you could not find it.
After each claim, cite the passage number like [2].
```

Cara memeriksa: ajukan satu pertanyaan yang jawabannya tidak ada di dokumen Anda. Jawaban yang benar adalah "Saya tidak menemukannya". Jika model tetap menjawab, perketat prompt sebelum mengubah hal lain.

## Langkah 5: Set uji dan hasil kami

Tulis 20 pertanyaan dengan jawaban yang diketahui dan sumber yang diketahui. Kami menulis 17: 12 yang memakai kata-kata dokumen dan 5 parafrasa. Untuk masing-masing, kami mencatat peringkat chunk yang benar.

| Set pertanyaan | Pertanyaan | Chunk benar di peringkat 1 | Chunk benar di 3 teratas |
| --- | --- | --- | --- |
| Literal (memakai kata dokumen) | 12 | 11 | 12 |
| Parafrasa (makna sama, kata lain) | 5 | 0 | 1 |

Empat parafrasa dan di mana hasilnya mendarat:

| Pertanyaan | Chunk yang benar | Peringkat yang kami dapat (dari 16) |
| --- | --- | --- |
| Hal apa saja yang ditagihkan ke anggaran token saya? | Apa yang mengisi jendela | 6 |
| Tagihan saya tidak turun setelah perubahan itu, apa sekarang? | Verifikasi (caching) | 12 |
| Bagaimana cara menghentikan bot mengarang jawaban? | Prompt untuk langkah generasi | 16 |
| Amankah ini dikirim ke pelanggan? | Peluncuran | 15 |

Peringkat 16 dari 16: chunk yang benar justru paling akhir. Ini adalah **masalah retrieval**: kutipan yang tepat tidak pernah sampai ke model, sehingga perubahan prompt apa pun tidak bisa memperbaikinya. Tandai setiap kegagalan sebagai retrieval (chunk salah) atau generasi (chunk benar, jawaban buruk). Perbaikannya bergantung pada yang mana.

**Catatan.** Kami menulis 12 pertanyaan literal setelah membaca chunk-nya, jadi skor itu terlalu optimistis. Pengguna sungguhan lebih mirip dengan parafrasa.

## Langkah 6: Ubah satu hal pada satu waktu

Eksperimen berikutnya, dengan urutan ini, masing-masing dijalankan ulang pada 17 pertanyaan yang sama:

1. Ganti skor kata kunci dengan embedding. Parafrasa seharusnya membaik.
2. Tambahkan pencarian hibrida, supaya istilah yang persis tetap cocok.
3. Coba ukuran chunk. Terlalu kecil kehilangan konteks; terlalu besar mengencerkan kecocokan.
4. Tambahkan re-ranker di atas 10 teratas untuk memilih 3 terbaik.
5. Baru setelah itu ubah prompt.

Jika suatu perubahan membantu satu set tetapi merugikan set lain, pertahankan pengaturan lama. Jika Anda mengubah dua hal sekaligus, Anda tidak akan tahu mana yang berhasil.

## Sebelum diluncurkan

Tampilkan sumber kepada pengguna, beri mereka cara untuk melaporkan jawaban yang buruk, hapus atau beri label pada versi dokumen lama, dan periksa kebijakan privasi setiap penyedia yang terlibat. Daftar periksa untuk dicetak di bawah memuat kumpulan lengkapnya.

## Kesalahan umum

- Menguji dengan pertanyaan yang disalin dari dokumen, lalu memercayai skornya.
- Mengubah chunking dan prompt dalam satu putaran uji.
- Membiarkan versi dokumen lama tetap di indeks.
- Menyembunyikan sumber: tanpa kutipan, tak seorang pun bisa memeriksa jawaban.
- Melewatkan uji "tidak ditemukan", sehingga bot mengarang jawaban.

## Lebih dalam

**Metrik.** Angka di atas adalah hit rate pada k (apakah chunk yang benar ada di k teratas). Jika ada beberapa chunk relevan per pertanyaan, tambahkan recall pada k dan skor yang memperhitungkan peringkat. Pisahkan metrik ini dari kualitas jawaban, yang butuh penilaian manusia atau rubrik.

**Contextual retrieval.** [Tulisan contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) dari Anthropic menjelaskan cara menambahkan konteks pendek khusus chunk sebelum embedding untuk mengurangi kegagalan akibat konteks yang hilang. Ujilah pada set Anda sendiri; jangan berasumsi hasilnya berlaku juga untuk Anda.

**Keamanan.** Teks hasil retrieval adalah input yang tak tepercaya. Dokumen bisa berisi instruksi yang ditujukan kepada model, dan chunk dari berkas terbatas harus disaring sebelum sampai ke prompt.

**Kapan ini tidak berlaku:** Jika data Anda muat di jendela konteks, jika Anda butuh jawaban basis data yang persis (pakai SQL), atau jika Anda butuh keterampilan baru, bukan fakta baru, RAG kemungkinan alat yang keliru.

## Pertanyaan yang sering diajukan

### Berapa pertanyaan uji yang saya butuhkan?

Mulai dengan 20: cukup untuk melihat pola, cukup sedikit untuk dinilai dengan tangan. Tambahkan setiap kegagalan pengguna nyata ke set itu nanti.

### Apakah retriever kata kunci termasuk RAG "sungguhan"?

Langkah retrieval bisa berupa kata kunci, vektor, atau hibrida. Versi kata kunci kami adalah garis dasar yang harus dikalahkan, bukan rekomendasi.

### Mengapa retrieval gagal padahal jawabannya ada di dokumen?

Pertanyaan dan kutipan memiliki makna yang sama tetapi kata yang berbeda. Embedding, pencarian hibrida, dan judul chunk yang lebih baik biasanya membantu. Ukur, jangan menebak.

### Apakah saya butuh basis data vektor?

Untuk beberapa ratus chunk, sebuah berkas dan indeks di memori sudah cukup. Pindah ke penyimpanan vektor saat ukuran atau kecepatan memaksa Anda.

### Bisakah RAG menghentikan halusinasi sepenuhnya?

Tidak. RAG menguranginya dengan memberi model sumber, tetapi model tetap bisa salah membaca kutipan. Kutipan sumber memungkinkan pembaca memeriksa. Lihat [penjelasan halusinasi AI](@guide:hallucination).

## Sumber

Terakhir diverifikasi: 2026-12-02.

- [Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Anthropic: Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [OpenAI API docs: vector embeddings](https://developers.openai.com/api/docs/guides/embeddings)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

Angka uji kami berasal dari proses menjalankan skrip di atas pada 2026-12-02. Angka itu hanya berlaku untuk kumpulan dokumen mini tersebut.

## Terkait

- [RAG untuk pemula: pertanyaan kaum skeptis dijawab](@guide:rag)
- [Tutorial RAG langkah demi langkah](@guide:rag-hands-on-tutorial)
- [Prompting vs RAG vs fine-tuning](@res:choose-approach)
- [Penjelasan jendela konteks](@guide:context)
- [Pemecahan masalah jendela konteks](@res:context)

## Daftar periksa untuk dicetak {#print}

### Putuskan

- [ ] Materinya terlalu besar untuk ditempel di setiap prompt.
- [ ] Saya memilih satu kasus penggunaan yang kecil dan nyata (misalnya FAQ atau manual).
- [ ] Saya tahu siapa boleh melihat dokumen yang mana (aturan akses).

### Siapkan pengetahuan

- [ ] Dokumen sudah dikumpulkan dan dibersihkan (menu dan duplikat dibuang).
- [ ] Dipecah menjadi chunk menurut heading dan paragraf, dengan sedikit tumpang tindih.
- [ ] Setiap chunk menyimpan judul dan sumbernya supaya bisa dikutip.
- [ ] Embedding dibuat dengan satu model embedding, dipakai untuk chunk maupun pertanyaan.
- [ ] Chunk dan embedding disimpan di indeks (penyimpanan vektor atau basis data dengan pencarian vektor).

### Menjawab

- [ ] Pertanyaan di-embed dengan model yang sama.
- [ ] 3 sampai 5 chunk teratas diambil (coba pencarian hibrida untuk istilah yang persis).
- [ ] Prompt berbunyi: jawab hanya dari kutipan, kutip [n], katakan jika tidak ditemukan.

### Uji

- [ ] 20 pertanyaan uji dengan jawaban dan halaman sumber yang diketahui.
- [ ] Setiap hasil ditandai benar, sebagian benar, atau salah.
- [ ] Untuk setiap kegagalan saya mencatat: masalah retrieval atau masalah generasi.
- [ ] Saya mengubah satu hal pada satu waktu: ukuran chunk, pencarian hibrida, re-ranking, prompt.

### Peluncuran

- [ ] Sumber terlihat oleh pengguna.
- [ ] Ada cara untuk melaporkan jawaban yang buruk.
- [ ] Versi dokumen lama dihapus atau diberi label.
- [ ] Kebijakan privasi semua penyedia yang terlibat sudah diperiksa.
