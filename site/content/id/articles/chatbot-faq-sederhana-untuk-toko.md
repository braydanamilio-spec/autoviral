---
title: Buat Chatbot FAQ Sederhana untuk Toko, dengan Alih ke Manusia
seo_title: Chatbot FAQ Sederhana untuk Toko Anda
description: Bangun chatbot FAQ sederhana dengan Python polos untuk toko atau situs: jawaban yang disetujui, alih ke manusia, uji, dan batasan jujur.
tags: chatbot toko|Usaha kecil|Python
tagkeys: chatbot|small-business|python
flow: Kumpulkan pertanyaan>Tetapkan alih tangan>Jalankan kode>Coba rusak>Terbitkan
glance: Butuh=pustaka standar Python|Jawaban=hanya teks yang disetujui|Saat ragu=tanya atau alihkan
anchors: chatbot FAQ|chatbot sederhana untuk website|chatbot layanan pelanggan toko kecil|chatbot alih ke manusia
level: Pemula
value: Pencocok yang bisa dijalankan beserta uji, termasuk kasus seri dan alih tangan, plus penjelasan jujur tentang di mana pencocokan kata kunci gagal.
order: 241
category: workflows
sources: Python: unicodedata|https://docs.python.org/3/library/unicodedata.html;;EU AI Act Service Desk: Pasal 50|https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50;;Claude: mengurangi halusinasi|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related: ai-for-small-business, hallucination, clean-csv, ai-music-rights, llm-eval, prompt-injection
format: mini-project
opening: situation
date: 2027-03-16
publish_at: 2027-03-16T03:00
verified: 2026-12-05
code_test: run
id: faq-chatbot
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Seorang pelanggan mengirim pesan malam hari menanyakan apakah Anda melayani pengiriman, dan tidak ada yang menjawab sampai pagi. Untuk toko kecil, **chatbot FAQ** sederhana bisa menutup celah itu: ia menyimpan daftar pendek jawaban yang disetujui, mencocokkan pertanyaan dengan salah satunya, dan meneruskan sisanya ke manusia. Ia tidak butuh model bahasa, dan tidak bisa mengarang kebijakan pengembalian, karena hanya mengulang teks yang Anda tulis.

Di bawah ini Anda membangunnya dengan Python polos, mengujinya, dan memutuskan cara menampilkannya ke pelanggan.

## Pilih jenis bot

| Jenis | Cara menjawab | Risiko utama |
| --- | --- | --- |
| Tombol menu | Pelanggan mengetuk pilihan | Tidak bisa menangani teks bebas |
| Pencocok kata kunci (proyek ini) | Mencari jawaban disetujui yang paling dekat | Salah membaca susunan kata yang tidak lazim |
| Model bahasa atas dokumen Anda | Menulis kalimat baru | Bisa menyatakan hal yang tidak benar |

Mulailah dari yang paling sederhana yang mencakup pertanyaan umum Anda. Kalau nanti menambahkan model, baca dulu [mengapa AI mengarang](@guide:hallucination).

## Langkah 1: kumpulkan pertanyaan asli

Telusuri pesan yang boleh Anda gunakan dan kelompokkan. Hapus nama, nomor telepon, dan alamat. Jam buka, pengiriman, pengembalian, dan pembayaran adalah kelompok yang umum, tetapi pakai apa yang ditanyakan pelanggan Anda sendiri.

Untuk tiap kelompok, tulis satu jawaban yang disetujui pemilik. Buat pendek dan masukkan faktanya. Hal yang sering berubah, seperti stok atau status pesanan, jangan dijadikan jawaban tetap.

## Langkah 2: tentukan apa yang diteruskan ke manusia

Tulis daftar ini sebelum kode apa pun:

- sengketa uang dan pengembalian dana;
- barang rusak atau hilang;
- kemarahan atau keluhan;
- apa pun yang menyangkut kesehatan, keselamatan, atau hukum;
- pelanggan yang meminta bicara dengan manusia;
- pertanyaan apa pun yang tidak bisa dicocokkan bot dengan jelas.

Alih tangan harus sampai ke seseorang. Sebutkan kapan balasan bisa diharapkan, dan periksa antreannya.

## Langkah 3: jalankan kode

Simpan sebagai `faq_bot.py` lalu jalankan `python3 faq_bot.py`. Hanya memakai pustaka standar. Toko dan kebijakannya rekaan.

```python
import re
import unicodedata

# Made-up shop data. Replace with your real, approved answers.
FAQ = {
    "hours": ("opening hours open close time",
              "We are open 9:00 to 18:00, Monday to Saturday."),
    "shipping": ("shipping delivery ship long arrive parcel",
                 "Delivery usually takes 2 to 4 working days."),
    "returns": ("return exchange send back size wrong",
                "You can return unused items within 14 days with the receipt."),
    "payment": ("pay payment card cash transfer",
                "We accept bank transfer, card and cash on delivery."),
}
HUMAN = {"refund", "complaint", "broken", "damaged", "angry", "human", "staff"}
HANDOFF = "I will pass this to our staff. Please leave your order number."
UNSURE = "I am not sure I understood. Ask about hours, delivery, returns or payment, or type 'staff'."


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return set(re.findall(r"[a-z0-9]+", text))


def reply(message):
    asked = words(message)
    if asked & HUMAN:
        return "handoff", HANDOFF
    scores = {key: len(asked & words(keys)) for key, (keys, _) in FAQ.items()}
    best = max(scores.values())
    winners = [key for key, score in scores.items() if score == best]
    if best == 0 or len(winners) > 1:
        return "unsure", UNSURE
    return winners[0], FAQ[winners[0]][1]


TESTS = [
    ("What time do you open?", "hours"),
    ("How long does delivery take?", "shipping"),
    ("Can I exchange the wrong size?", "returns"),
    ("Can I pay by card?", "payment"),
    ("My parcel arrived broken", "handoff"),
    ("I want a refund", "handoff"),
    ("Do you sell gift wrapping?", "unsure"),
    ("Can I pay for shipping?", "unsure"),
]

for message, expected in TESTS:
    intent, text = reply(message)
    assert intent == expected, (message, intent, expected)
    print(f"{message!r} -> {intent}")
print("all", len(TESTS), "tests passed")
```

Fungsi `words` mengubah pesan ke huruf kecil dan membuang tanda aksen dengan modul [`unicodedata`](https://docs.python.org/3/library/unicodedata.html) milik Python. `reply` lebih dulu mencari kata alih tangan. Jika tidak ada, ia menghitung kata kunci yang sama dan menjawab hanya bila satu topik menang. Seri atau nol kecocokan menghasilkan "unsure". Di skrip ini "unsure" hanya mengirim pesan, jadi versi sungguhan Anda harus juga memasukkan percakapan itu ke antrean staf. Kata alih tangan cocok persis: "refunds" tidak cocok dengan "refund" sampai Anda menambahkannya.

## Langkah 4: sengaja merusaknya

Delapan uji hanya menunjukkan bahwa delapan pesan ini berperilaku sesuai harapan. Uji itu tidak mengatakan apa pun tentang seberapa sering bot benar dengan pelanggan sungguhan. Coba salah ketik, dua pertanyaan dalam satu pesan, bahasa gaul, dan penyangkalan seperti "I do not want to return it". Yang terakhir akan tetap mendapat jawaban pengembalian, karena menghitung kata mengabaikan makna.

Setiap menemukan luput, tambahkan pesan itu ke `TESTS`, lalu ubah kata kunci sampai semua uji lolos lagi. Kebiasaan ini sama dengan [set evaluasi kecil](@guide:llm-eval). Tinjau pesan yang tidak cocok secara rutin: mereka menunjukkan jawaban mana yang belum ada.

Tahan diri untuk tidak menambahkan kata yang sangat umum seperti "the" atau "you" sebagai kata kunci. Itu menaikkan skor topik yang salah.

## Langkah 5: tampilkan ke pelanggan

Skrip ini tidak punya jendela chat. Jalur yang umum adalah fitur balasan otomatis di platform tempat pelanggan sudah mengirimi Anda pesan, layanan widget chat, atau layanan web kecil milik Anda yang memanggil `reply`. Periksa apa yang diizinkan platform Anda dan apa kata aturannya sebelum menyambungkan apa pun. Jika merangkainya sendiri, [apa itu API](@guide:what-is-api) dan [memverifikasi webhook](@guide:webhook) adalah hal berikutnya yang perlu dipelajari.

Jalur mana pun yang Anda pilih:

- katakan di awal bahwa ini asisten otomatis;
- sediakan cara yang terlihat untuk menghubungi manusia;
- jangan meminta kata sandi, nomor kartu, atau dokumen identitas di chat;
- simpan hanya pesan yang diperlukan, dan batasi siapa yang bisa membacanya.

Soal pengungkapan, [Pasal 50 EU AI Act](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) menyatakan penyedia harus merancang sistem AI yang berinteraksi langsung dengan orang sehingga orang tersebut diberi tahu bahwa mereka berhadapan dengan sistem AI, kecuali hal itu sudah jelas. Apakah pencocok berbasis aturan terhitung sistem AI, dan aturan mana yang berlaku di tempat Anda berjualan, adalah pertanyaan yang tidak dijawab panduan ini. Memberi tahu pelanggan bahwa ini otomatis tetap merupakan pilihan bawaan yang masuk akal, dan ini bukan nasihat hukum.

## Jika nanti menambahkan model bahasa

Model lebih baik menangani ragam susunan kata, tetapi membawa mode kegagalan baru. Panduan Anthropic tentang [mengurangi halusinasi](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) menyarankan secara eksplisit mengizinkan model mengatakan bahwa ia tidak tahu. OWASP menjelaskan [prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), yaitu input yang mengubah perilaku model dengan cara yang tidak diinginkan, dan menyatakan tidak jelas apakah ada pencegahan yang sepenuhnya ampuh. Mitigasinya mencakup membatasi hak akses model dan mewajibkan persetujuan manusia untuk aksi berisiko tinggi.

Desain yang hati-hati menjaga jawaban yang Anda setujui sebagai satu-satunya sumber, membiarkan model memilih di antaranya alih-alih menulis bebas, dan tidak pernah membiarkannya mengembalikan dana atau mengubah pesanan. Lihat [membatasi prompt injection](@guide:prompt-injection) untuk lebih lanjut.

## Lebih dalam

Mencocokkan berdasarkan makna, bukan kata persis, bisa dilakukan dengan [embedding](@guide:embeddings). Menjawab dari dokumen yang lebih panjang mengarah ke [retrieval yang dibangun langkah demi langkah](@guide:rag-hands-on-tutorial). Sebelum salah satunya, pastikan versi sederhana benar-benar gagal: log pesan yang tidak cocok akan memberi tahu Anda. Untuk tempat lain AI bisa membantu toko, lihat [alat AI untuk usaha kecil](@guide:ai-for-small-business).

## Jaga tetap benar

Beri satu orang tanggung jawab atas jawabannya. Saat aturan harga, mitra pengiriman, atau jadwal libur berubah, perbarui bot hari itu juga dan jalankan ulang uji. Jawaban otomatis yang salah bisa lebih mahal daripada yang terlambat. Sediakan cara mudah untuk mematikan bot.

## Pertanyaan yang sering diajukan

### Apakah saya harus membayar model AI?

Tidak untuk versi ini. Pencocok berjalan tanpa model atau jaringan. Hosting dan platform chat punya ketentuannya sendiri.

### Bisakah ia mengecek status pesanan?

Tidak sebagaimana ditulis. Itu perlu sambungan ke sistem pesanan Anda dan cara memastikan siapa yang bertanya, jadi awalnya serahkan ke manusia.

### Sebaiknya mulai dengan berapa jawaban?

Hanya pertanyaan yang sering Anda terima dan bisa dijawab sama setiap kali. Daftar pendek yang benar lebih mudah dirawat.

### Bagaimana jika dua topik cocok?

Kode membalas bahwa ia tidak yakin dan mencantumkan topiknya. Menebak di antara dua jawaban lebih buruk daripada bertanya lagi.
