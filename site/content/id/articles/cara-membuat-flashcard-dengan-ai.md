---
id: ai-flashcards
title: Cara Membuat Flashcard dan Rencana Belajar dengan AI
description: Ubah catatan Anda menjadi flashcard AI yang sudah diperiksa, ekspor ke Anki, dan susun jadwal belajar berjarak dengan skrip Python offline.
order: 225
category: workflows
tags: Flashcard|Belajar|Pelajar
tagkeys: flashcards|study|students
flow: Pilih catatan>Minta kartu dengan kutipan>Periksa tiap kartu>Impor>Jadwalkan ulasan
glance: Setiap kartu butuh=kutipan dari catatan Anda|Format=teks dipisah tab|Rencana=sebar ulasan, lalu ingat kembali
anchors: membuat flashcard dengan AI|pembuat flashcard AI|rencana belajar dengan AI|catatan ke kartu Anki
sources: Anki Manual: importing text files|https://docs.ankiweb.net/importing/text-files.html;;Anki Manual: background|https://docs.ankiweb.net/background.html;;Dunlosky: Strengthening the Student Toolbox (American Educator)|https://www.aft.org/ae/fall2013/dunlosky;;Gemini Notebook Help: flashcards and quizzes|https://support.google.com/gemininotebook/answer/16958963?hl=en
related: ai-tools-for-students, notebooklm-guide, ai-essay-rules, ai-music-rights, hallucination, ai-summarize-documents
level: Pemula
value: Skrip yang bisa dijalankan untuk menolak kartu AI tanpa dukungan di catatan Anda, mengekspor file teks Anki, dan menempatkan putaran ulasan sebelum tanggal ujian.
format: checklist
opening: question
date: 2027-02-23
publish_at: 2027-02-23T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Bisakah AI mengubah setumpuk catatan menjadi flashcard yang bisa diandalkan? Bisa, asal Anda memperlakukan keluarannya sebagai draf. Cara singkat **membuat flashcard dengan AI** adalah: beri hanya catatan Anda sendiri, minta satu fakta per kartu beserta kalimat persis yang mendukungnya, tolak setiap kartu yang kalimatnya tidak ada di catatan Anda, baca sisanya sendiri, lalu sebar ulasan pada hari-hari sebelum ujian. AI menghemat pengetikan. Mengingatnya tetap tugas Anda.

Panduan ini hanya tentang kartu dan kalender ulasan. Untuk apa yang diizinkan di sekolah dan di bagian mana AI tidak boleh menggantikan pikiran Anda, baca [alat AI untuk pelajar](@guide:ai-tools-for-students) terlebih dahulu.

## Apa kata penelitian tentang belajar dengan kartu

Flashcard berguna karena membuat Anda mengambil jawaban dari ingatan, bukan membacanya lagi. Dalam [artikel American Educator yang merangkum sebuah tinjauan penelitian](https://www.aft.org/ae/fall2013/dunlosky), John Dunlosky menilai latihan tes dan latihan terdistribusi (menyebar belajar sepanjang waktu) termasuk strategi paling efektif, dan melaporkan bahwa membaca ulang memberi efek yang tidak konsisten. [Manual Anki](https://docs.ankiweb.net/background.html) bertumpu pada dua gagasan yang sama, yang disebutnya active recall dan spaced repetition.

Penelitian itu tentang cara orang belajar. Penelitian itu bukan tentang kartu buatan AI, dan tidak menjanjikan nilai.

## Langkah 1: pilih sumber yang kecil

Pilih satu kuliah atau satu bagian bab. Sumber pendek mudah diperiksa, dan memeriksa adalah bagian yang lambat. Pakai catatan Anda sendiri atau materi yang boleh Anda unggah. Hapus nama, nomor induk, dan detail orang lain; [Checklist Pemakaian AI yang Aman](@res:safety) membahas ini. Penanganan data pribadi oleh sebuah situs dijelaskan dalam kebijakannya, seperti kebijakan kami di [halaman privasi](@page:privacy).

Jika sumber Anda PDF panjang, [merangkumnya dengan AI](@guide:ai-summarize-documents) bisa membantu Anda menentukan bagian mana yang penting. Buat kartu dari teks asli, bukan dari rangkuman, agar kesalahan tidak menumpuk.

## Langkah 2: minta kartu yang bisa diperiksa

```text
Buat flashcard dari catatan di antara penanda. Jangan pakai sumber lain.
Aturan:
- Satu fakta per kartu. Jawaban maksimal 15 kata.
- Tambahkan kolom ketiga: kutipan persis dari catatan yang mendukung jawaban.
- Lewati apa pun yang tidak dinyatakan catatan. Jangan mengisi celah.
- Tulis baris dengan format: pertanyaan | jawaban | kutipan
AWAL CATATAN
(tempel catatan Anda)
AKHIR CATATAN
```

Kutipan adalah bagian pentingnya. Ia mengubah pertanyaan "apakah ini benar?" menjadi "apakah kalimat ini ada di catatan saya, dan apakah isinya memang begitu?". Bagian pertama bisa diperiksa skrip. Bagian kedua membutuhkan Anda.

Alat yang berpijak pada sumber adalah jalur lain. Menurut [halaman bantuan Google](https://support.google.com/gemininotebook/answer/16958963?hl=en), Gemini Notebook (dulu NotebookLM) bisa membuat flashcard dari sumber yang Anda unggah, memungkinkan Anda mengatur tingkat kesulitan dan menghapus kartu, serta menawarkan unduhan CSV. Unduhan mungkin diblokir untuk sebagian sumber yang dibatasi. Lihat [panduan NotebookLM](@guide:notebooklm-guide). Berpijak pada sumber mempersempit risiko [konten karangan](@guide:hallucination); itu tidak menghapus kewajiban memeriksa.

## Langkah 3: periksa kartu, ekspor, rencanakan ulasan

Simpan ini sebagai `cards.py` lalu jalankan `python3 cards.py`. Skrip hanya memakai pustaka standar. Catatan dan enam draf kartunya adalah **data contoh yang saya tulis sendiri**; tidak ada model yang membuatnya. Salin balasan Anda ke `DRAFT` sebagai tuple berisi pertanyaan, jawaban, dan kutipan.

```python
import csv
import io
from datetime import date, timedelta
from unicodedata import normalize

# Your own study notes. These three lines are sample data.
NOTES = """A token is a piece of text that a model reads and writes.
The context window is the limit on how much a model can handle at once.
An embedding is a list of numbers that represents a piece of text."""

# Hand-written sample of an AI reply: (question, answer, quote). Not model output.
DRAFT = [
    ("What is a token?", "A piece of text a model reads and writes",
     "A token is a piece of text"),
    ("What does the context window limit?", "How much a model can handle at once",
     "limit on how much a model can handle at once"),
    ("What is an embedding?", "A list of numbers representing text",
     "An embedding is a list of numbers"),
    ("How many letters is one token?", "Always four", "one token is four letters"),
    ("What is a token?", "A unit of text", "A token is a piece of text"),
    ("Describe embeddings.", "An embedding is a list of numbers that represents a piece of text and is used for many things such as search",
     "An embedding is a list of numbers"),
]
MAX_ANSWER_WORDS = 15


def fold(s):
    return " ".join(normalize("NFC", s).casefold().split())


def check(cards, notes):
    good, bad, seen = [], [], set()
    for number, card in enumerate(cards, 1):
        question, answer, quote = (part.strip() for part in card)
        if not (question and answer and quote):
            bad.append((number, "empty field"))
        elif fold(quote) not in fold(notes):
            bad.append((number, "quote not in notes"))
        elif fold(question) in seen:
            bad.append((number, "duplicate question"))
        elif len(answer.split()) > MAX_ANSWER_WORDS:
            bad.append((number, "answer too long"))
        else:
            seen.add(fold(question))
            good.append((question, answer))
    return good, bad


def to_anki(cards):
    out = io.StringIO()
    out.write("#separator:tab\n#html:false\n")
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(cards)
    return out.getvalue()


def plan(topics, start, exam, gaps=(0, 1, 3, 7), per_day=3):
    """Put each review round on the first day with room, before the exam day."""
    days = {start + timedelta(d): [] for d in range((exam - start).days)}
    missed = []
    for topic in topics:
        earliest = start
        for round_number, gap in enumerate(gaps, 1):
            if round_number > 1:
                earliest = previous + timedelta(gap)
            day = earliest
            while day in days and len(days[day]) >= per_day:
                day += timedelta(1)
            if day not in days:
                missed.append((topic, round_number))
                break
            days[day].append(f"{topic} #{round_number}")
            previous = day
    return days, missed


good, bad = check(DRAFT, NOTES)
print("kept:", len(good), "rejected:", bad)
print(to_anki(good), end="")

topics = ["tokens", "context", "embeddings", "prompts"]
days, missed = plan(topics, date(2027, 3, 1), date(2027, 3, 15))
for day, work in days.items():
    if work:
        print(day.isoformat(), ", ".join(work))
print("does not fit:", missed)

assert len(good) == 3 and [n for n, _ in bad] == [4, 5, 6]
assert missed == []
assert all(len(work) <= 3 for work in days.values())
assert plan(topics, date(2027, 3, 1), date(2027, 3, 3))[1]
assert plan(topics, date(2027, 3, 1), date(2027, 3, 1))[0] == {}
```

Skrip mencetak (tab antara pertanyaan dan jawaban ditampilkan sebagai spasi):

```text
kept: 3 rejected: [(4, 'quote not in notes'), (5, 'duplicate question'), (6, 'answer too long')]
#separator:tab
#html:false
What is a token?    A piece of text a model reads and writes
What does the context window limit? How much a model can handle at once
What is an embedding?   A list of numbers representing text
2027-03-01 tokens #1, context #1, embeddings #1
2027-03-02 tokens #2, context #2, embeddings #2
2027-03-03 prompts #1
2027-03-04 prompts #2
2027-03-05 tokens #3, context #3, embeddings #3
2027-03-07 prompts #3
2027-03-12 tokens #4, context #4, embeddings #4
2027-03-14 prompts #4
does not fit: []
```

Tiga kartu lolos. Kartu 4 mengutip kalimat yang tidak ada di catatan. Kartu 5 mengulang pertanyaan. Kartu 6 menjejalkan terlalu banyak ke dalam satu jawaban.

## Apa yang tidak bisa ditangkap skrip

Sebuah kartu bisa mengutip catatan Anda dengan sempurna dan tetap salah. Kutipannya mungkin tidak mendukung jawaban, pertanyaannya mungkin ambigu, atau catatan Anda sendiri mungkin mengandung kekeliruan. Baca setiap kartu yang lolos dan jalankan daftar periksa ini:

- Apakah kutipan itu benar-benar menjawab pertanyaan ini?
- Apakah hanya ada satu jawaban yang masuk akal?
- Bisakah Anda memahami pertanyaannya sebulan lagi, tanpa membuka materi kuliah?
- Apakah isinya satu fakta, bukan daftar lima?
- Apakah rumus, tanggal, atau nama cocok dengan buku teks Anda?

| Kartu lemah | Masalah | Kartu lebih baik |
| --- | --- | --- |
| "Jelaskan tentang token" | Tidak ada jawaban yang jelas | "Apa itu token?" |
| "Apakah embedding itu daftar angka?" | Bisa ditebak ya atau tidak | "Embedding terdiri dari apa?" |
| "Sebutkan semua sifat jendela konteks" | Terlalu banyak fakta | Satu kartu per sifat |

## Langkah 4: impor ke aplikasi flashcard

Keluaran skrip adalah file teks yang dipisah tab dengan dua baris header. Untuk menuliskannya ke disk, simpan hasil `to_anki(good)` dengan encoding UTF-8, misalnya `open("cards.txt", "w", encoding="utf-8").write(to_anki(good))`.

[Manual Anki tentang impor teks](https://docs.ankiweb.net/importing/text-files.html) mengatakan agar memakai file teks UTF-8 biasa, dan mendokumentasikan baris header seperti `#separator` dan `#html` untuk Anki 2.1.54 ke atas. Manual itu juga mengatakan Anki memakai kolom pertama untuk menemukan duplikat dan, secara bawaan, memperbarui note yang cocok dengan tipe yang sama. Periksa opsi impor sebelum mengonfirmasi, terutama jika Anda sudah punya deck.

Kertas juga bisa. Tulis pertanyaan di satu sisi dan jawaban di sisi lain.

## Langkah 5: susun rencana belajar

Fungsi `plan` memberi setiap topik empat putaran. Setiap putaran berikutnya datang setidaknya 1, lalu 3, lalu 7 hari setelah putaran sebelumnya, dengan maksimal tiga item per hari. **Jarak itu hanya contoh pilihan saya, bukan hasil penelitian.** Ubah agar sesuai kalender Anda. Hal yang didukung sumber di atas adalah bahwa ulasan disebar dan melibatkan mengingat kembali.

Jika ujian terlalu dekat, fungsi ini mencantumkan apa yang tidak muat, bukan menyembunyikannya. Lalu putuskan: kurangi topik, kurangi putaran, atau tambah item per hari. Fungsi mengisi hari menurut urutan daftar topik Anda, jadi taruh topik tersulit atau berbobot paling besar di awal.

Jika Anda memakai aplikasi dengan penjadwal spaced repetition bawaan, biarkan aplikasi mengatur waktu tiap kartu. Pakai kalender hanya untuk materi baru dan soal ujian lama.

Anda juga bisa meminta asisten menyusun draf rencana, tetapi beri ia fakta lalu periksa hitungannya:

```text
Tanggal ujian: <tanggal>. Hari dan menit belajar: <daftar>.
Topik beserta penilaian diri 1-5: <daftar>.
Susun draf rencana yang mengunjungi ulang tiap topik di hari terpisah dan dimulai dengan mengingat kembali.
Cantumkan apa pun yang tidak muat. Jangan berasumsi ada waktu tambahan.
```

## Sesi yang memanfaatkan kartu dengan baik

1. Baca pertanyaannya dan ucapkan atau tulis jawaban Anda sebelum membalik kartu.
2. Nilai dengan jujur. "Sebenarnya saya bisa" dihitung sebagai meleset.
3. Untuk yang meleset, buka catatan asli di kalimat yang dikutip.
4. Tulis ulang kartu yang membingungkan Anda daripada menghafal susunan katanya.
5. Akhiri dengan mengerjakan satu soal atau menjelaskan satu gagasan tanpa kartu apa pun.

Langkah terakhir penting karena kartu mencakup fakta-fakta kecil. Esai, pembuktian, dan pemecahan masalah perlu latihan dalam bentuknya sendiri.

## Lebih dalam

**Unicode dan spasi.** Skrip menormalkan teks serta mengabaikan huruf besar-kecil dan spasi berulang sebelum membandingkan kutipan. Kutipan dengan tanda baca yang berubah tetap akan ditolak. Itu disengaja: lihat kutipannya daripada melonggarkan pemeriksaan.

**Awalan `#`.** Manual Anki mengatakan baris yang diawali `#` diperlakukan sebagai komentar. Jika sebuah pertanyaan diawali karakter itu, ubah susunan katanya sebelum ekspor.

**Kutipan pendek.** Kutipan satu kata lolos tes tetapi hampir tidak membuktikan apa-apa. Jika sering terjadi, wajibkan panjang minimum.

**Dua arah.** Untuk kosakata, Anda mungkin ingin istilah ke definisi dan definisi ke istilah. Tambahkan pasangan terbalik setelah diperiksa, dan pastikan setiap pertanyaan terbalik tetap punya satu jawaban.

**Simpan penanda sumber.** Tambahkan bab atau halaman pada setiap kartu agar Anda bisa menemukan bagian itu nanti.

**Aturan mata kuliah.** Sebagian mata kuliah membatasi pengunggahan materi kuliah ke layanan online. Tanyakan sebelum mengunggah, dan lihat [pengungkapan konten AI](@page:ai) di situs ini tentang cara kami melabeli pemakaian kami sendiri.

## Poin penting

- Beri AI hanya catatan Anda dan minta kutipan pendukung di setiap kartu.
- Tolak kartu tanpa dukungan dengan skrip, lalu baca sisanya sendiri.
- Pertahankan satu fakta per kartu dengan satu jawaban jelas.
- Sebar ulasan ke beberapa hari dan jawab sebelum melihat.
- Anggap jarak ulasan bisa disesuaikan, bukan aturan.

## Pertanyaan yang sering diajukan

### Apakah flashcard buatan AI akurat?

Tidak otomatis. Kartu bisa salah menyatakan sumber atau menambahkan hal yang tidak pernah dikatakan. Pemeriksaan kutipan menangkap sumber yang hilang, dan pembacaan Anda menangkap yang salah.

### Berapa banyak kartu yang sebaiknya saya buat?

Tidak ada angka universal. Buat sebanyak yang bisa Anda periksa dan benar-benar ulas. Hapus kartu yang menguji hal remeh yang tidak dibutuhkan mata kuliah Anda.

### Apakah saya perlu Anki?

Tidak. Aplikasi flashcard apa pun, spreadsheet, atau kertas bisa dipakai. File teks di sini mengikuti format impor Anki yang terdokumentasi.

### Bisakah AI merencanakan seluruh persiapan ujian saya?

Ia bisa membuat drafnya. Anda yang tahu jam nyata dan topik lemah Anda, jadi sunting, dan susun ulang setelah setiap latihan ujian.

Selanjutnya: ambil sepuluh kalimat dari catatan terbaru Anda dan buat lima kartu. Jika Anda juga ingin lembar yang bisa dicetak, [Pembuat RPP & Lembar Kerja](/id/apps/worksheet-maker/) memungkinkan Anda mengetik pertanyaan yang sudah diperiksa ke dalam dokumen.
