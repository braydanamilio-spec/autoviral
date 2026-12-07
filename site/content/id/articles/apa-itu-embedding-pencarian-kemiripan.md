---
id: embeddings
title: Apa Itu Embedding? Pencarian Kemiripan Mini yang Bisa Dijalankan
seo_title: Apa Itu Embedding? Contoh Pencarian Kemiripan
description: Embedding mengubah teks menjadi deretan angka agar software bisa membandingkan makna. Lihat cosine similarity di Python, kelemahannya, dan cara menguji.
order: 215
category: basics
tags: embedding|pencarian semantik|cosine similarity
tagkeys: embeddings|semantic-search|how-ai-works
flow: Teks>Model embedding>Vektor>Bandingkan vektor>Hasil berperingkat
glance: Embedding=deretan angka|Dibandingkan dengan=cosine similarity|Aturan=model yang sama untuk semua vektor
anchors: apa itu embedding|penjelasan embedding|contoh cosine similarity|pencarian semantik untuk pemula
sources: Google ML Crash Course: embedding space|https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Claude docs: embeddings|https://platform.claude.com/docs/en/build-with-claude/embeddings;;Sentence Transformers: semantic search|https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html;;Sentence Transformers: pretrained models|https://www.sbert.net/docs/sentence_transformer/pretrained_models.html
related: llm-explained, tokens, rag, rag-hands-on-tutorial
level: Pemula
value: Eksperimen yang bisa dijalankan untuk membandingkan vektor bergaya makna dengan vektor ejaan saja, menunjukkan mengapa kata yang sama bukan berarti makna sama, plus metode menguji model sungguhan.
format: experiment
opening: definition-contrast
date: 2027-02-03
publish_at: 2027-02-03T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

**Embedding** adalah deretan angka yang mewakili sepotong teks (atau gambar, atau item lain), dihasilkan oleh sebuah model sehingga item dengan makna berkaitan mendapat deretan yang berdekatan. Ini bukan ringkasan, dan bukan kata-katanya sendiri. Anda membandingkan dua deretan dengan sedikit aritmetika, dan skornya memberi tahu seberapa berkaitan model menganggapnya. Itulah mesin di balik pencarian berdasarkan makna.

Perbedaannya dengan pencarian biasa adalah intinya. Pencarian kata kunci bertanya "apakah teks-teks ini punya kata yang sama?". Pencarian embedding bertanya "apakah model menempatkan teks-teks ini berdekatan?". "I cannot log in" dan "Reset your password" tidak berbagi satu pun kata bermakna, tetapi manusia langsung melihat hubungannya.

## Sebuah peta, dengan bahasa sederhana

Bayangkan menancapkan kalimat-kalimat pada sebuah peta. Kalimat tentang kata sandi berkumpul di satu sudut, kalimat tentang pengembalian dana di sudut lain. Embedding adalah koordinat sebuah pin. Peta sungguhan punya dua koordinat; embedding punya jauh lebih banyak, sering ratusan atau ribuan.

[Machine Learning Crash Course dari Google](https://developers.google.com/machine-learning/crash-course/embeddings/embedding-space) menggambarkan embedding sebagai vektor dalam ruang embedding, tempat jarak antara dua item bisa dibaca sebagai kemiripan relatifnya. Kursus itu juga memperingatkan bahwa satu dimensi jarang semudah dipahami seperti label semacam "dessertness" (kadar kemiripan dengan makanan penutup). Jadi jangan berharap posisi ke-17 berarti "uang".

Model embedding berkerabat dengan [model bahasa besar (LLM)](@guide:llm-explained), tetapi keluarannya berbeda. Model obrolan menulis teks. Model embedding mengembalikan angka. Keduanya membaca teks sebagai [token](@guide:tokens) lebih dulu.

## Untuk apa orang memakainya

[Panduan embedding OpenAI](https://developers.openai.com/api/docs/guides/embeddings) mencantumkan kegunaan seperti ini:

| Kegunaan | Pertanyaan yang dijawab |
| --- | --- |
| Pencarian | Teks mana yang paling berkaitan dengan kueri saya? |
| Pengelompokan | Pesan mana yang membentuk kelompok? |
| Rekomendasi | Apa lagi yang menyerupai item ini? |
| Deteksi anomali | Item mana yang tidak seperti yang lain? |
| Klasifikasi | Label mana yang paling dekat dengan teks ini? |

Kelimanya adalah gerakan yang sama: ubah sesuatu menjadi vektor, lalu bandingkan jaraknya.

## Cosine similarity, sekali saja

Skor yang umum adalah **cosine similarity**: seberapa searah dua anak panah. Kalikan posisi yang bersesuaian, jumlahkan, lalu bagi dengan kedua panjangnya. Arah sama menghasilkan 1. Tegak lurus menghasilkan 0. Panjang diabaikan, jadi `[1, 2]` dan `[10, 20]` mendapat skor 1.

Contoh hitungan dengan dua posisi: ambil `a = [3, 4]` dan `b = [4, 3]`. Hasil kali yang bersesuaian adalah 12 dan 12, total 24. Setiap anak panah panjangnya 5. Jadi skornya 24 dibagi 25, atau 0,96.

OpenAI menyarankan cosine similarity untuk embedding-nya dan mencatat bahwa embedding itu dinormalkan ke panjang 1, sehingga dot product biasa memberi nilai yang sama. [Dokumentasi Claude](https://platform.claude.com/docs/en/build-with-claude/embeddings) mengatakan hal serupa tentang embedding Voyage AI, dan menyatakan bahwa Anthropic tidak menawarkan model embedding sendiri.

## Eksperimen: makna melawan ejaan

Ini pencarian mini yang bisa Anda jalankan hanya dengan Python. Ada dua bagian:

- **Vektor bergaya makna** yang saya isi manual, dengan tiga posisi berlabel. Tidak ada model yang membuatnya. Tujuannya menunjukkan apa yang ingin dilakukan model embedding yang baik.
- **Vektor ejaan saja** yang dihitung dari teks: jumlah potongan tiga huruf. Ini perhitungan sungguhan, dan ia tidak tahu apa-apa tentang makna.

Simpan sebagai `embed_demo.py` dan jalankan `python3 embed_demo.py`.

```python
from math import sqrt

# Hand-made teaching vectors, NOT output of any model. Real embeddings are
# produced by a model, are much longer, and their positions have no labels.
# Positions here: [account access, payment, delivery]
DOCS = {
    "Reset your password from the sign-in page.": [0.9, 0.1, 0.0],
    "Refunds go back to the card you paid with.": [0.1, 0.9, 0.2],
    "Parcels can be tracked with your order code.": [0.0, 0.2, 0.9],
}
QUERIES = {
    "I cannot log in": [0.8, 0.0, 0.1],
    "Where is my package?": [0.1, 0.1, 0.8],
    "I want my money back": [0.0, 0.8, 0.1],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b)))


def search(vector, index):
    return sorted(((cosine(vector, v), text) for text, v in index.items()), reverse=True)


def trigrams(text):
    """Spelling-only vector: counts of 3-character pieces."""
    t = f"  {text.lower()}  "
    counts = {}
    for i in range(len(t) - 2):
        counts[t[i:i + 3]] = counts.get(t[i:i + 3], 0) + 1
    return counts


def sparse_cosine(a, b):
    keys = sorted(set(a) | set(b))
    return cosine([a.get(k, 0) for k in keys], [b.get(k, 0) for k in keys])


print("meaning-style vectors (hand-made):")
for query, vector in QUERIES.items():
    score, best = search(vector, DOCS)[0]
    print(f"  {query!r} -> {best!r} ({score:.2f})")

print("spelling-only vectors (computed):")
for query in QUERIES:
    ranked = sorted(((sparse_cosine(trigrams(query), trigrams(d)), d) for d in DOCS), reverse=True)
    print(f"  {query!r} -> {ranked[0][1]!r} ({ranked[0][0]:.2f})")

assert round(cosine([1, 0], [0, 1]), 6) == 0
assert round(cosine([1, 2], [10, 20]), 6) == 1
assert search(QUERIES["I cannot log in"], DOCS)[0][1].startswith("Reset")
assert search(QUERIES["Where is my package?"], DOCS)[0][1].startswith("Parcels")
assert search(QUERIES["I want my money back"], DOCS)[0][1].startswith("Refunds")
```

Keluarannya:

```text
meaning-style vectors (hand-made):
  'I cannot log in' -> 'Reset your password from the sign-in page.' (0.99)
  'Where is my package?' -> 'Parcels can be tracked with your order code.' (0.99)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.99)
spelling-only vectors (computed):
  'I cannot log in' -> 'Parcels can be tracked with your order code.' (0.07)
  'Where is my package?' -> 'Reset your password from the sign-in page.' (0.09)
  'I want my money back' -> 'Refunds go back to the card you paid with.' (0.13)
```

## Apa yang ditunjukkan hasilnya

Blok pertama berhasil karena saya menuliskan jawabannya ke dalam angka. Itu bukan bukti tentang model apa pun. Ia hanya menunjukkan mekanismenya: begitu teks yang berkaitan punya vektor berdekatan, pencarian hanyalah pengurutan berdasarkan skor.

Blok kedua adalah pelajaran sebenarnya. Dengan ejaan saja, ketiga kueri memilih kalimat yang salah, dengan skor mendekati nol. Pasangan yang seharusnya bersama berbagi sangat sedikit potongan tiga huruf. Menutup celah itu adalah tugas model embedding terlatih: ia belajar dari teks dalam jumlah besar ungkapan mana yang sejalan, sehingga Anda tidak melabeli posisi sendiri.

Perhatikan juga bahwa setiap pencarian selalu mengembalikan sesuatu. Skor 0,07 pun menghasilkan "kecocokan terbaik". Sistem yang tidak pernah berkata "tidak ada yang relevan" akan dengan percaya diri menampilkan omong kosong. Tetapkan skor minimum, dan pilih berdasarkan pertanyaan uji Anda sendiri, karena rentang skor berbeda antarmodel.

## Ganti dengan model sungguhan

Ganti vektor buatan manual dengan pemanggilan model. Yang lainnya (`cosine` dan `search`) tetap. Anda punya dua pilihan besar:

- **API yang di-host.** Anda mengirim teks dan menerima vektor. Periksa ketentuan data dan biaya terkini penyedia sebelum mengirim apa pun yang privat.
- **Pustaka lokal** seperti Sentence Transformers. [Halaman pencarian semantiknya](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) menjelaskan cara membuat embedding untuk koleksi dan kueri ke ruang yang sama. Berkas model harus diunduh sekali, dan kualitasnya bervariasi.

Untuk bahasa selain Inggris, cari model multibahasa. [Halaman model pralatih](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) mencantumkan beberapa yang mencakup bahasa Vietnam di antara banyak bahasa, dan menyarankan menguji kandidat pada tugas Anda sendiri alih-alih memercayai papan peringkat.

Satu aturan tidak pernah bisa ditawar: buat embedding dokumen dan kueri dengan **model yang sama**. Vektor dari model berbeda hidup di peta yang berbeda. Jika Anda mengganti model, buat ulang semua embedding.

Sebagian model perlu tahu apakah sebuah teks adalah kueri atau dokumen. [Halaman Sentence Transformers](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) menyebut pencarian dari pertanyaan pendek ke paragraf panjang sebagai "asymmetric" dan menyediakan metode terpisah untuk kueri dan dokumen. Parameter `input_type` milik Voyage punya tujuan serupa.

## Uji sebelum percaya

Tulis 20 kueri nyata dan tandai teks mana yang seharusnya muncul pertama untuk masing-masing. Jalankan pencarian dan hitung seberapa sering teks yang benar ada di urutan pertama, dan seberapa sering masuk tiga besar. Tambahkan beberapa kueri yang seharusnya tidak cocok dengan apa pun. Lalu bandingkan dua model pada daftar yang sama. Ini kebiasaan yang sama dengan [evaluasi kecil](@guide:llm-eval) apa pun.

Baca yang meleset. Penyebab yang lazim: teks sangat pendek, teks panjang yang mencampur beberapa topik, jargon internal, dan kode persis. Untuk kode seperti `ERR-4012`, tambahkan pencarian kata kunci biasa di sampingnya.

## Hubungannya dengan RAG

Retrieval-augmented generation (RAG) memakai pencarian embedding untuk menemukan bagian teks lalu menyerahkannya ke model obrolan. Halaman ini berhenti di tahap pencarian. Untuk keseluruhan alurnya, baca [RAG untuk pemula](@guide:rag) lalu bangun [tutorial RAG praktik langsung](@guide:rag-hands-on-tutorial). Jika Anda ragu apakah perlu retrieval sama sekali, bandingkan dengan opsi lain dalam [pilihan antara prompting, RAG, atau fine-tuning](@guide:choose-approach). [Daftar periksa awal RAG](@res:rag) membantu merencanakan proyek pertama.

Banyak proyek embedding yang berguna tidak memerlukan model obrolan: mengelompokkan tiket dukungan, menemukan pertanyaan yang nyaris duplikat, atau menyarankan artikel terkait. Masing-masing menghasilkan daftar yang bisa Anda periksa.

## Lebih dalam

**Normalkan sekali saja.** Bagi setiap vektor dengan panjangnya saat Anda menyimpannya. Setelahnya, cosine similarity hanyalah dot product, yang lebih murah.

**Dimensi memakan memori.** Hitungan sederhana: 100.000 vektor dikali 1.024 angka dikali 4 byte kira-kira 410 megabyte, belum termasuk indeks apa pun. Vektor lebih pendek menghemat ruang; ukur akurasi yang Anda korbankan. Jika Anda memendekkan vektor OpenAI sendiri, panduannya menyatakan untuk menormalkan lagi.

**Pencarian dalam skala besar.** Membandingkan kueri dengan setiap vektor itu sederhana dan eksak. Halaman Sentence Transformers menyarankan pendekatan ini untuk koleksi hingga sekitar satu juta entri; di atas itu, lihat indeks approximate nearest neighbour, yang menukar sedikit akurasi demi kecepatan.

**Mirip bukan berarti benar.** "The shop is open on Sunday" dan "The shop is closed on Sunday" membahas hal yang sama dan bisa mendapat skor berdekatan. Kemiripan bukan persetujuan dan bukan pengecekan fakta.

**Vektor tersimpan adalah data.** Perlakukan dengan kehati-hatian dan aturan akses yang sama seperti teks asalnya.

## Batas halaman ini

Vektor yang diisi manual hanya menggambarkan geometrinya. Saya tidak menjalankan model embedding sungguhan di sini, jadi halaman ini tidak membuat klaim tentang bagaimana model mana pun menilai kalimat Anda. Jalankan daftar uji Anda sendiri sebelum mengandalkannya.

## Poin penting

- Embedding adalah deretan angka yang diatur agar item berkaitan berada berdekatan.
- Cosine similarity membandingkan arah, bukan panjang.
- Gunakan satu model untuk dokumen dan kueri.
- Setiap pencarian mengembalikan hasil teratas, jadi tetapkan dan uji ambang batas.
- Mirip tidak berarti benar.

## Pertanyaan yang sering diajukan

### Apakah embedding sama dengan token?

Tidak. Token adalah potongan teks yang dibaca model. Embedding adalah vektor yang menggambarkan sebuah item, yang bisa berupa satu kalimat atau dokumen utuh.

### Apakah saya perlu basis data vektor?

Tidak untuk koleksi kecil. Daftar di memori dan fungsi `search` di atas sudah cukup untuk belajar dan menguji.

### Bisakah teks dipulihkan dari embedding?

Embedding tidak dirancang untuk didekode, tetapi jangan menganggapnya anonim. Lindungi seperti teks sumbernya.

### Mengapa kecocokan terbaik saya salah?

Sering kali potongan teksnya mencakup beberapa topik, modelnya lemah untuk bahasa Anda, atau kuerinya memakai kode persis. Periksa yang meleset dan tambahkan pencarian kata kunci untuk istilah yang harus cocok persis.

Berikutnya: [cara RAG memakai pencarian ini](@guide:rag).
