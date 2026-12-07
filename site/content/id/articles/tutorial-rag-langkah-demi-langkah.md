---
id: rag-hands-on-tutorial
title: Tutorial RAG Langkah demi Langkah dengan Handbook Anda
description: Tutorial RAG langkah demi langkah: pecah handbook menjadi potongan, embed dan ambil, lalu biarkan AI menjawab dari dokumen Anda beserta sumbernya.
date: 2026-12-28
publish_at: 2026-12-28T03:00
order: 111
category: agents-tools
tags: tutorial RAG|embedding|basis pengetahuan
tagkeys: rag-tutorial|embeddings|knowledge-base
flow: Kumpulkan dokumen>Pecah jadi potongan>Embed dan simpan>Ambil yang paling cocok>Jawab dengan sumber
glance: Gagasan inti=Ambil dulu, baru jawab|Bagian tersulit=Potongan bagus dan dokumen bersih|Cek keamanan=Cantumkan dan verifikasi sumber
anchors: tutorial RAG|tutorial RAG langkah demi langkah|membuat sistem RAG|cara membuat RAG|tutorial retrieval-augmented generation
sources: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)|https://arxiv.org/abs/2005.11401;;Anthropic: Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
code_test: run
code_data: handbook.md
related: rag, context, embeddings, mcp-server-tutorial, hallucination
level: Menengah
verified: 2026-12-02
value: Skrip pecah-dan-ambil tanpa dependensi yang bisa dijalankan beserta uji recall@k, tabel keputusan untuk pilihan pemotongan dan pengambilan, serta mode kegagalan keamanan (prompt injection, kontrol akses) yang dilewati kebanyakan tutorial.
format: mini-project
opening: quote-from-docs
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Makalah penelitian yang menamai RAG, karya [Lewis dan rekan](https://arxiv.org/abs/2005.11401), memasangkan generator teks terlatih dengan memori dokumen yang bisa dicari, sehingga model dapat mencari informasi alih-alih hanya mengandalkan hafalannya (parafrase kami atas abstrak makalah). Itulah seluruh gagasan retrieval-augmented generation, dan Anda bisa membuat versi mini yang berfungsi dalam waktu kurang dari satu jam. **Tutorial RAG langkah demi langkah** ini adalah mini-proyek: lima tonggak, masing-masing dengan hasil yang bisa dicek.

Jika ingin memahami konsepnya dulu, baca [penjelasan RAG untuk pemula](@guide:rag) kami.

## Yang akan Anda bangun, dan yang dibutuhkan

Anda akan membangun asisten kecil yang menjawab pertanyaan tentang handbook karyawan dan menyebut bagian yang dipakainya. Ada dua fase: **pengindeksan** (pecah dokumen menjadi potongan, ubah tiap potongan menjadi sidik jari numerik yang disebut embedding, simpan) dan **menjawab** (embed pertanyaan, cari potongan terdekat, tempel ke prompt, suruh model menjawab hanya dari situ).

Anda perlu Python 3 (hanya pustaka standar), editor teks, dan, kalau mau, asisten chat untuk menempelkan prompt akhir. Waktu: 30 sampai 60 menit. Langkah embedding di proyek ini adalah pengganti mainan bergaya bag-of-words agar semuanya berjalan offline; Tonggak 5 menunjukkan tempat memasang model embedding sungguhan. Jika ragu apakah RAG alat yang tepat, lihat catatan "tidak berlaku" di dekat akhir.

Semua yang di bawah ini kami jalankan di lingkungan Python 3 pada 2026-12-02. Keluaran yang ditampilkan adalah yang kami amati pada berkas contoh kecil, bukan klaim tentang dokumen Anda.

## Tonggak

### Tonggak 1: buat berkas sumber kecil dan bersih

Simpan ini sebagai `handbook.md`. Ini handbook contoh karangan, ditulis untuk tutorial ini (dalam bahasa Inggris, karena kode di bawah hanya mengenali huruf Latin dan angka):

```text
# Annual leave
Full-time staff get 25 days of paid annual leave per year. Request leave in the HR portal at least 14 days before the first day off. Leave of more than 10 days in a row needs written approval from your department head.

# Remote work
Staff may work from home up to 3 days per week. Core hours are 10:00 to 15:00 local time. Agree your home days with your manager each quarter.

# Expenses
Submit expense claims within 30 days of purchase, with a receipt. Purchases above 200 euros need approval from your manager before you buy. Meals while travelling are reimbursed up to 40 euros per day.

# Security
Use the company password manager. Report a lost laptop to the IT desk within 2 hours. Never paste customer data into public AI tools.
```

Hasil yang diharapkan: berkas dengan empat bagian. Untuk dokumen Anda sendiri, pertahankan judul bagian (judul membawa makna), hapus duplikat dan versi lama, ubah hasil pindaian menjadi teks asli dengan OCR, dan catat nama berkas, bagian, serta tanggal untuk sitasi. Cek kerahasiaan dulu; lihat [memakai AI dengan aman](@guide:safety).

### Tonggak 2: potong menurut judul

Simpan ini sebagai `rag.py`. Kode ini memecah berdasarkan judul markdown, lalu menjadi jendela kata yang saling tumpang tindih, dan menyimpan judul sebagai metadata:

```python
import math, re
from collections import Counter

def chunk(text, max_words=120, overlap=20):
    out = []
    for section in re.split(r"\n(?=#{1,3} )", text):
        title = section.splitlines()[0].lstrip("# ").strip() if section.strip() else ""
        words = section.split()
        for i in range(0, max(len(words), 1), max_words - overlap):
            piece = " ".join(words[i:i + max_words])
            if piece:
                out.append({"heading": title, "text": piece})
            if i + max_words >= len(words):
                break
    return out

def embed(texts):  # TODO: swap for a real embedding model
    return [Counter(re.findall(r"[a-z0-9]+", t.lower())) for t in texts]

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a if w in b)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0

def search(question, chunks, vectors, k=3):
    q = embed([question])[0]
    return sorted(range(len(chunks)), key=lambda i: cosine(q, vectors[i]), reverse=True)[:k]

def recall_at_k(tests, chunks, vectors, k=3):
    """tests = [(question, expected_heading), ...]"""
    hits = sum(any(chunks[i]["heading"] == want for i in search(q, chunks, vectors, k))
               for q, want in tests)
    return hits / len(tests)
```

Tambahkan ini di bagian bawah, lalu jalankan `python3 rag.py`:

```python
chunks = chunk(open("handbook.md").read())
vectors = embed([c["text"] for c in chunks])
print(len(chunks), "chunks:", [c["heading"] for c in chunks])
```

Hasil yang diharapkan (yang kami lihat): `4 chunks: ['Annual leave', 'Remote work', 'Expenses', 'Security']`. Tiap bagian lebih pendek dari 120 kata, jadi masing-masing satu potongan. Pada bagian panjang Anda akan melihat beberapa potongan per judul.

### Tonggak 3: cari dan baca hasil teratas

Tambahkan di akhir berkas:

```python
q = "How many days can I work from home?"
for i in search(q, chunks, vectors, 2):
    print("[%s] %s" % (chunks[i]["heading"], chunks[i]["text"]))
```

Hasil yang diharapkan (yang kami lihat): baris pertama diawali `[Remote work]` dan berisi "up to 3 days per week". Hasil kedua adalah `[Annual leave]`, pengingat bahwa peringkat 2 sering hanya derau.

### Tonggak 4: uji seperti orang skeptis

Pengambilan (retrieval) adalah tempat kebanyakan sistem RAG gagal, jadi ukur sebelum menyentuh prompt. Tambahkan pertanyaan yang bagian sumbernya sudah diketahui:

```python
tests = [
    ("How many days of annual leave do I get?", "Annual leave"),
    ("How far ahead must I request holiday?", "Annual leave"),
    ("How many days can I work from home?", "Remote work"),
    ("What is the limit for meals on a business trip?", "Expenses"),
    ("Who do I tell if I lose my laptop?", "Security"),
]
print("recall@1", recall_at_k(tests, chunks, vectors, 1))
print("recall@3", recall_at_k(tests, chunks, vectors, 3))
```

Hasil yang diharapkan (yang kami lihat): `recall@1 0.8` dan `recall@3 1.0`. Satu pertanyaan meleset di peringkat 1: pertanyaan tentang makan masuk ke "Security", karena embedding mainan mencocokkan kata yang sama, sedangkan "meals", "business", dan "trip" tidak muncul di teks Expenses, yang memakai "travelling". Luput itu pelajarannya, bukan bug di salinan Anda. Model embedding sungguhan menangkap makna dan seharusnya menanganinya lebih baik; ukur untuk mengetahuinya, jangan berasumsi. Pakai 15 sampai 30 pertanyaan nyata pada dokumen Anda sendiri, dan sertakan beberapa yang sama sekali tidak ada jawabannya. Cek pengambilan, kesetiaan pada sumber, penolakan, sitasi, dan cara Anda memperbarui indeks saat kebijakan berubah.

### Tonggak 5: rakit prompt penjawab

Tempel potongan teratas ke templat ini dan kirim ke asisten chat mana pun. [Panduan menulis prompt](@guide:prompts) dan [panduan prompt engineering](@guide:prompt-engineering-guide) kami menjelaskan fungsi tiap bagian, begitu pula [praktik terbaik prompting dari Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices):

```text
You are an assistant for our staff handbook. Answer the question using only the
excerpts below. If the answer is not in the excerpts, say "I could not find this
in the handbook." After each claim, cite the source in brackets with section name.

Excerpts:
[Remote work] Staff may work from home up to 3 days per week. ...

Question: How many days can I work from home?
```

Hasil yang diharapkan: jawaban seperti "Up to 3 days per week [Remote work]". Lalu tanyakan hal yang tidak dibahas handbook, misalnya kebijakan cuti orang tua. Yang diharapkan: kalimat penolakan. Jika model menjawab dari ingatan, perketat instruksi "hanya dari kutipan". Untuk melangkah lebih jauh, ganti `embed` dengan panggilan model embedding sungguhan; pakai model yang sama untuk potongan dan pertanyaan, catat namanya, dan embed ulang semuanya jika diganti. [Panduan embedding OpenAI](https://developers.openai.com/api/docs/guides/embeddings) adalah salah satu referensi yang mudah dibaca.

## Tidak berhasil

| Gejala | Kemungkinan penyebab | Coba |
| --- | --- | --- |
| Dokumen benar, paragraf salah | Potongan terlalu besar | Potongan lebih kecil mengikuti judul |
| Jawaban terpotong di tengah gagasan | Potongan terlalu kecil, tanpa tumpang tindih | Tambah tumpang tindih, simpan judul dalam potongan |
| Kode dan istilah persis terlewat | Embedding mengaburkannya | Tambahkan pencarian kata kunci (hybrid) |
| Potongan yang benar di peringkat 6 | Pemeringkatan lemah | Reranking, atau naikkan k |
| Model mengabaikan kutipan | Prompt tanpa batas | Tambahkan "hanya dari kutipan" dan kalimat penolakan |
| `FileNotFoundError` | Salah folder | Jalankan dari folder berisi `handbook.md` |

Tambahkan pencarian hybrid atau reranking hanya setelah versi dasar berfungsi dan Anda bisa mengukur bedanya.

## Lebih dalam: konteks potongan, keamanan, biaya, dan batasan

**Konteks yang hilang.** Potongan bisa kehilangan konteks dokumen asalnya. Tulisan Anthropic tentang [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) menambahkan penjelasan singkat tentang posisi potongan sebelum diindeks. Dilaporkan bahwa menambah konteks serta menggabungkan pencarian kata kunci dan embedding mengurangi pengambilan yang gagal dalam uji Anthropic sendiri (misalnya dari 5,7% menjadi 2,9% untuk 20 potongan teratas, dan lebih rendah lagi dengan reranking). Anggap itu hasil perusahaan pada datanya sendiri, lalu ukur pada data Anda.

**Keamanan.** Perlakukan teks yang diambil sebagai tidak tepercaya: dokumen bisa berisi instruksi yang ditujukan ke model (prompt injection). Terapkan kontrol akses saat pengambilan agar orang hanya mendapat potongan yang boleh mereka baca. Catat potongan mana yang dipakai untuk tiap jawaban.

**Biaya sebagai perhitungan.** Biaya embedding kira-kira (total token di semua potongan) x (harga per token dari penyedia), sekali, ditambah embed ulang saat ada perubahan. Hitung token dengan tokenizer (lihat [token](@guide:tokens)) dan cek harga terkini. Biaya menjawab naik sebanding k x ukuran potongan per pertanyaan, dan potongan memakan [jendela konteks](@guide:context).

**Data langsung.** Jika ingin asisten mengambil data dari alat, bukan dari folder statis, lihat [tutorial server MCP](@guide:mcp-server-tutorial) kami. RAG menurunkan halusinasi tetapi tidak menghapusnya; lihat [halusinasi AI](@guide:hallucination).

**Kapan ini tidak berlaku:** Jika seluruh handbook muat dengan nyaman di jendela konteks model dan jarang berubah, menempelkannya langsung bisa lebih baik daripada membangun pipeline. Jika Anda butuh jawaban terstruktur yang persis, seperti total, kueri basis data adalah alat yang lebih baik. Jalur tanpa kode, seperti mengunggah berkas ke asisten berbasis sumber, cukup untuk eksperimen pribadi tetapi memberi kendali lebih sedikit atas pemotongan dan pengambilan; biaya dan batasan bervariasi, jadi cek harga, dan lihat [alat AI gratis terbaik](@guide:best-free-ai-tools) kami.

## Mulai dengan daftar periksa

Sebelum mengarahkan ini ke dokumen sungguhan, telusuri [Checklist RAG untuk Pemula](@res:rag) gratis kami. Daftar periksa itu mengubah tonggak di atas menjadi rencana satu halaman yang mencakup dokumen, pemotongan, pengujian, dan keamanan, sehingga masalah tertangkap di atas kertas, bukan di depan rekan kerja.

## Poin penting

- RAG mencari bagian relevan dari dokumen Anda dulu, lalu meminta model menjawab dari situ.
- Alurnya: dokumen bersih, potongan, embedding, pencarian, prompt dengan sitasi, pengujian.
- Ukur pengambilan dengan uji recall sebelum mengubah prompt.
- Suruh model menjawab hanya dari kutipan dan mengatakan jika tidak menemukan sesuatu.
- Uji juga dengan pertanyaan yang tak terjawab; RAG menurunkan halusinasi tetapi tidak menghapusnya.

## Pertanyaan yang sering diajukan

### Apa itu RAG secara sederhana?

RAG berarti retrieval-augmented generation. Sistem mencari di dokumen Anda bagian yang paling terkait dengan pertanyaan lalu memberikannya ke AI agar menjawab dari situ, bukan hanya mengandalkan yang dipelajarinya saat pelatihan.

### Apakah saya harus bisa koding untuk membuat sistem RAG?

Tidak untuk eksperimen pertama. Beberapa asisten mengizinkan Anda mengunggah berkas dan bertanya dengan sitasi. Untuk kendali lebih atas pemotongan, pencarian, dan biaya, skrip kecil atau alur kerja low-code adalah langkah berikutnya.

### Apa beda RAG dan fine-tuning?

RAG memberi model informasi segar saat ditanya dan mudah diperbarui dengan mengganti dokumen. Fine-tuning mengubah perilaku model lewat pelatihan tambahan dan lebih cocok untuk gaya atau format daripada fakta yang berubah.

### Seberapa besar potongan saya seharusnya?

Tidak ada satu ukuran terbaik. Mulailah dengan potongan yang masing-masing memuat satu gagasan utuh, misalnya satu bagian atau beberapa paragraf, tambahkan sedikit tumpang tindih, dan uji pengambilan dengan pertanyaan nyata sebelum menyesuaikan.

### Apakah RAG menghentikan halusinasi AI?

RAG menurunkan risikonya karena teks yang benar ada di depan model, tetapi tidak menghilangkannya. Pengambilan yang buruk, dokumen yang kurang, atau prompt yang lemah tetap bisa menghasilkan jawaban salah, jadi wajibkan sitasi dan verifikasi klaim penting.
