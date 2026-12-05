---
id: ai-interview-practice
title: Latihan Wawancara Kerja dengan AI: Proyek Mini
seo_title: Latihan Wawancara Kerja dengan AI: Proyek Mini
description: Berlatih wawancara kerja dengan AI: susun bank cerita, jalankan simulasi satu pertanyaan per giliran, dan cek jawaban dengan script Python offline kecil.
order: 233
category: workflows
tags: latihan wawancara kerja|simulasi wawancara|mencari kerja
tagkeys: interview-practice|mock-interview|job-search
flow: Baca lowongan>Tulis cerita nyata>Jalankan simulasi>Cek jawaban>Ulangi dengan suara
glance: Waktu=Sekitar satu malam|Anda butuh=Lowongan dan 4 cerita nyata|Risiko=Jawaban hafalan atau karangan
anchors: latihan wawancara kerja dengan AI|simulasi wawancara AI|prompt latihan wawancara|latihan metode STAR
sources: National Careers Service: the STAR method|https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method;;MIT CAPD: STAR method for behavioral interviews|https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: ai-resume-builder, prompts, hallucination, ai-privacy-checklist
level: Pemula
value: Prompt pewawancara simulasi yang bisa disalin dan pemeriksa offline yang bisa dijalankan, yang menandai bagian STAR yang hilang, jawaban serba "we", dan angka yang tidak bisa Anda buktikan.
format: mini-project
opening: generic-you-situation
date: 2027-03-03
publish_at: 2027-03-03T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Anda punya wawancara beberapa hari lagi, tidak ada yang bisa diajak berlatih, dan merasa jawaban Anda akan keluar dengan urutan berantakan. Anda bisa **berlatih wawancara kerja dengan AI** seperti ini: berikan lowongannya, minta ia berperan sebagai pewawancara dan mengajukan satu pertanyaan per giliran, jawab dengan suara, dan baru setelah itu minta umpan balik. Gunakan cerita nyata saja. AI adalah mitra latihan, bukan juri yang menentukan apakah Anda akan diterima.

Proyek mini ini memakan waktu sekitar satu malam. Di akhir Anda punya bank cerita kecil, satu transkrip wawancara simulasi, dan script yang memeriksa jawaban tertulis Anda.

## Yang Anda bangun

| Bagian | Apa itu | Selesai jika |
| --- | --- | --- |
| Daftar pertanyaan | Pertanyaan yang diambil dari lowongan | Masing-masing terkait satu persyaratan |
| Bank cerita | Empat contoh nyata dari hidup Anda | Masing-masing punya empat bagian pendek |
| Sesi simulasi | Obrolan yang mengajukan satu pertanyaan per giliran | Anda menjawab lima dengan suara |
| Pemeriksa | Script Python offline | Setiap tanda sudah diperbaiki atau dijelaskan |

CV adalah pekerjaan terpisah. Jika masih perlu dikerjakan, selesaikan dulu dengan panduan [menyunting CV dengan AI secara jujur](@guide:ai-resume-builder). Di sini kita hanya berlatih berbicara tentang hal yang sudah benar adanya.

## Langkah 1: ubah lowongan menjadi pertanyaan

Salin lowongan ke obrolan baru dengan permintaan ini:

```text
Berikut sebuah lowongan kerja. Daftar lima keterampilan yang paling jelas diminta.
Untuk masing-masing, kutip kata-kata dari lowongan, lalu berikan satu
pertanyaan wawancara yang akan mengujinya. Jangan mengarang persyaratan.
```

Cek sendiri kutipan tersebut terhadap lowongannya. Model bisa menambahkan persyaratan yang terdengar lazim tetapi tidak ada, yang merupakan salah satu bentuk [halusinasi AI](@guide:hallucination). Tambahkan juga pertanyaan biasa: mengapa posisi ini, mengapa Anda keluar atau sedang punya waktu luang, dan apa yang ingin Anda tanyakan kepada mereka.

## Langkah 2: tulis bank cerita sebelum mengobrol

Banyak pertanyaan wawancara meminta contoh. Struktur yang umum adalah STAR. [National Careers Service](https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method) menggambarkannya sebagai:

- **Situation (situasi):** konteks yang Anda hadapi.
- **Task (tugas):** apa yang menjadi tanggung jawab Anda.
- **Action (tindakan):** langkah spesifik yang Anda ambil.
- **Result (hasil):** apa yang terjadi dan apa yang Anda pelajari.

Halaman yang sama menyarankan mencocokkan contoh dengan deskripsi pekerjaan dan mengambil dari pekerjaan, rumah, atau kegiatan sukarela. [Kantor karier MIT](https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews) menyarankan menyiapkan tiga sampai lima cerita yang bisa disesuaikan. Mereka juga menyarankan menghabiskan sebagian besar jawaban pada tindakan Anda, dengan patokan kira-kira 60 persen, dan mengatakan "saya" untuk bagian Anda sendiri.

Tulis setiap cerita sebagai empat catatan pendek, bukan naskah. Jika Anda belum punya pekerjaan berbayar, gunakan proyek kuliah, klub, atau tanggung jawab keluarga. Jika hasilnya tidak berupa angka, jelaskan apa yang berubah dengan kata-kata. Jangan pernah mengarang angka.

## Langkah 3: jalankan wawancara simulasi

Tempel ini ke obrolan baru, lalu tambahkan lowongan dan catatan Anda:

```text
Berperanlah sebagai pewawancara untuk lowongan di bawah.
Aturan:
1. Ajukan SATU pertanyaan, lalu berhenti dan tunggu jawaban saya.
2. Setelah saya menjawab, ajukan satu pertanyaan lanjutan yang menggali titik lemah.
3. Jangan memuji, menulis ulang, atau memberi nilai sampai saya mengetik FEEDBACK.
4. Jangan pernah menambahkan fakta ke pengalaman saya.
5. Setelah lima pertanyaan, beri umpan balik: kutip kata-kata saya,
   sebutkan apa yang tidak jelas, dan tanyakan apa yang kurang.
Lowongan: [tempel]
Catatan cerita saya: [tempel, tanpa nama]
```

Memberi peran dan instruksi yang jelas serta spesifik mengikuti [saran prompting dari Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), dan gagasannya berlaku juga untuk asisten lain. Asisten obrolan apa pun bisa mencobanya. Jika ia masih mengajukan tiga pertanyaan sekaligus, ulangi aturan 1. Untuk memahami mengapa pilihan kata mengubah perilaku, lihat [cara menulis prompt yang lebih baik](@guide:prompts).

Jawab dengan suara memakai pengatur waktu, lalu ketik atau diktekan kira-kira apa yang Anda katakan. Membaca jawaban rapi dari layar melatih keterampilan yang salah. Mode suara membantu jika alat Anda memilikinya, tetapi cek pengaturan privasinya secara terpisah.

## Langkah 4: periksa jawaban secara offline

Script tidak bisa menilai apakah sebuah cerita meyakinkan. Ia bisa menangkap celah mekanis tanpa mengirim apa pun ke mana pun. Simpan ini sebagai `interview_check.py` dan jalankan `python3 interview_check.py`. Cerita contohnya **dikarang untuk mendemonstrasikan kode**. Ganti dengan milik Anda. Catatan: script ini dibuat untuk teks bahasa Inggris (ia menghitung "i" dan "we").

```python
import re

PARTS = ("situation", "task", "action", "result")


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def check(story, facts, max_seconds=120, words_per_minute=130):
    """Return a list of things to look at. An empty list is not a pass mark."""
    flags = []
    for part in PARTS:
        if not story.get(part, "").strip():
            flags.append("missing " + part)
    text = " ".join(story.get(p, "") for p in PARTS)
    total = len(words(text))
    seconds = round(total * 60 / words_per_minute)
    if seconds > max_seconds:
        flags.append(f"too long: about {seconds} s")
    if total and len(words(story.get("action", ""))) / total < 0.4:
        flags.append("action part is thin")
    # "I'm" and "we've" count as "i" and "we", with straight or curly apostrophes
    action = [w.split("'")[0] for w in words(story.get("action", "").replace("\u2019", "'"))]
    if action.count("we") > action.count("i"):
        flags.append("more 'we' than 'I' in action")
    for number in re.findall(r"\d+(?:[.,]\d+)?", text):
        if number not in facts:
            flags.append("unconfirmed number: " + number)
    return flags


draft = {
    "situation": "Our club's sign-up sheet was on paper and names got lost before events.",
    "task": "I was asked to sort out sign-ups.",
    "action": "We made a form. We told people.",
    "result": "Complaints fell by 90 percent.",
}
revised = {
    "situation": "Our club's sign-up sheet was on paper and names got lost.",
    "task": "I had to fix sign-ups before the next event.",
    "action": ("I asked two organisers what information they needed. I built an online form, "
               "tested it with three members, removed a confusing question, and I wrote "
               "a short note explaining how to use it."),
    "result": "At the next event the organisers had one list. I learned to test before announcing.",
}
confirmed = set()  # numbers you can prove, as strings

for name, story in (("draft", draft), ("revised", revised)):
    print(name, check(story, confirmed))

assert "unconfirmed number: 90" in check(draft, confirmed)
assert "action part is thin" in check(draft, confirmed)
assert check(revised, confirmed) == []
assert check({}, set())[:4] == ["missing " + p for p in PARTS]
```

Hasil cetaknya:

```text
draft ['action part is thin', "more 'we' than 'I' in action", 'unconfirmed number: 90']
revised []
```

Kecepatan bicara 130 kata per menit dan batas dua menit adalah asumsi untuk latihan ini, bukan standar. Ukur waktu Anda sekali lalu ubah angkanya. Garis 40 persen sengaja lebih longgar daripada panduan MIT, sehingga hanya menandai bagian tindakan yang jelas-jelas tipis.

## Langkah 5: minta umpan balik yang bisa dipakai

Ketik FEEDBACK, lalu desak untuk hal spesifik:

```text
Untuk setiap jawaban saya: kutip satu kalimat yang tidak jelas,
sebutkan bagian pertanyaan mana yang tidak saya jawab, dan ajukan
satu pertanyaan yang jawabannya akan membuatnya lebih kuat.
Jangan tulis contoh jawaban.
```

Meminta pertanyaan, bukan contoh jawaban, menjaga kata-kata tetap milik Anda. Jika asisten tetap menulis ulang, bandingkan baris demi baris dan hapus setiap klaim yang tidak Anda berikan.

Sikapi komentar tentang nada atau kepercayaan diri dengan hati-hati. Obrolan teks belum mendengar suara Anda. Rekam diri di ponsel dan dengarkan sekali untuk menilai kecepatan, kata pengisi, dan akhir kalimat yang menghilang.

## Langkah 6: ulangi dalam bentuk yang lebih sulit

Jalankan putaran kedua dengan perubahan:

1. Singkirkan catatan dari pandangan.
2. Minta AI mengacak urutan pertanyaan.
3. Minta satu pertanyaan tentang kesalahan yang pernah Anda buat.
4. Minta satu pertanyaan yang tidak bisa Anda jawab, dan latih mengatakannya dengan jujur.
5. Akhiri dengan mengajukan dua pertanyaan Anda sendiri tentang posisi itu.

Untuk "saya tidak tahu", pola sederhana berhasil: katakan apa yang tidak Anda ketahui, apa yang Anda ketahui yang mendekati, dan bagaimana Anda akan mencari tahu.

## Lindungi privasi Anda

Hapus alamat, nomor telepon, nomor identitas, dan nama orang lain sebelum menempel. Tinggalkan apa pun yang akan dianggap rahasia oleh pemberi kerja Anda sekarang atau sebelumnya. Di ChatGPT, [halaman data controls OpenAI](https://help.openai.com/en/articles/7730893-data-controls-faq) menjelaskan pengaturan untuk menghentikan obrolan baru dipakai untuk pelatihan, serta opsi obrolan sementara. Alat lain berbeda, jadi cek masing-masing. [Checklist pengaturan privasi](@guide:ai-privacy-checklist) dan [checklist penggunaan AI yang aman](@res:safety) mencakup sisanya.

## Lebih dalam

**Minta pewawancara yang skeptis.** Model yang ramah mungkin menerima jawaban samar. Suruh ia bertanya "apa persisnya yang Anda lakukan?" setiap kali suatu tindakan tidak jelas.

**Bandingkan dua sesi.** Gunakan lima pertanyaan yang sama dengan jeda sehari. Catat pertanyaan lanjutan mana yang masih membuat Anda tersandung.

**Latih bahasa wawancaranya.** Jika akan memakai bahasa kedua, jawab dalam bahasa itu dan minta koreksi setelah putaran selesai, bukan di tengahnya.

**Kenali batasnya.** AI tidak tahu cara pemberi kerja ini menilai, dan informasi publik tentang perusahaan yang ia sebutkan bisa usang atau salah. Verifikasi di halaman perusahaan itu sendiri. Teman, mentor, atau penasihat karier bisa menangkap hal yang tidak bisa ditangkap obrolan.

## Poin utama

- Tulis cerita nyata dulu, lalu biarkan AI mempertanyakannya.
- Satu pertanyaan per giliran, dijawab dengan suara, umpan balik belakangan.
- Hapus angka yang tidak bisa Anda buktikan.
- Berhenti sebelum jawaban terdengar seperti hafalan.

Jika simulasi menyingkap kekurangan keterampilan, rencanakan dengan [roadmap belajar 30 hari](@guide:ai-learning-roadmap). Untuk bentuk prompt lain yang bisa dipakai ulang, lihat [lembar contekan template prompt](@res:prompts).

## Pertanyaan yang sering diajukan

### Bisakah AI memberi tahu apakah saya akan lolos wawancara?

Tidak. Ia tidak mengenal kandidat lain atau cara pemberi kerja memutuskan. Gunakan untuk menemukan jawaban yang tidak jelas.

### Apakah berlatih dengan AI itu curang?

Berlatih sebelumnya adalah persiapan. Memakai bantuan tersembunyi saat wawancara berlangsung itu berbeda, jadi ikuti aturan pemberi kerja.

### Haruskah saya menghafal jawaban terbaik?

Tidak. National Careers Service menyarankan berbicara secara alami, dan MIT menyarankan tidak memakai naskah hafalan. Ingat poinnya, bukan kalimatnya.

### Bagaimana jika pengalaman kerja saya sedikit?

Gunakan contoh nyata dari studi, kegiatan sukarela, atau rumah, dan katakan terus terang asalnya.
