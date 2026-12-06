---
id: ai-regex
title: Tulis Regex dengan AI, Lalu Uji Sebelum Dipakai
seo_title: Menulis Regex dengan AI dan Mengujinya Sebelum Dipakai
description: Minta regex ke AI dengan cara yang benar, lalu uji dengan harness Python stdlib: kasus cocok dan tolak, jebakan tersembunyi, dan batas waktu pola lambat.
order: 224
category: prompting
tags: regex|coding dengan AI|kualitas AI
tagkeys: regex|ai-coding|ai-testing
flow: Jelaskan format>Daftar contoh>Minta pola>Jalankan tes>Ukur kasus terburuk
glance: Minta dengan=contoh yang cocok dan ditolak|Periksa dengan=re.fullmatch|Waspadai=backtracking lambat
anchors: menulis regex dengan AI|generator regex AI|menguji regex|regex dari prompt
sources: Python docs: re module|https://docs.python.org/3/library/re.html;;OWASP: Regular expression Denial of Service|https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, prompt-engineering-guide, vibe-coding-checklist, llm-eval, hallucination
level: Pemula
value: Harness stdlib yang bisa dijalankan, menunjukkan regex yang tampak masuk akal tetapi menerima dua masukan yang seharusnya ditolak, plus uji batas waktu yang menangkap pola tak terkendali.
format: mini-project
opening: command-or-code
date: 2027-02-17
publish_at: 2027-02-17T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
^ORD-\d{4}-\d{4}$
```

Baris itu tampak seperti pola yang benar untuk kode pesanan seperti `ORD-2026-0042`. Di Python dengan `re.match`, pola itu juga menerima kode yang diikuti baris baru, dan kode yang diketik dengan angka Arab-India. Jadi jawaban singkat untuk **cara menulis regex dengan AI** adalah: beri AI format yang tepat beserta contoh yang harus cocok dan tidak boleh cocok, minta pola untuk bahasa Anda, lalu jalankan contoh itu sebagai tes sebelum pola menyentuh data nyata. Ukur juga waktunya terhadap masukan panjang yang hampir cocok.

Panduan ini membangun tes tersebut dalam satu file Python. Hanya memakai pustaka standar dan tidak memerlukan jaringan.

## Mengapa regex dari AI perlu diuji

Ekspresi reguler itu padat. Satu karakter mengubah apa yang diterimanya, dan pola yang salah biasanya tidak memunculkan galat. Ia hanya meloloskan data buruk, atau membuang data baik. Asisten AI bisa menghasilkan pola yang enak dibaca tetapi tetap melenceng dari aturan Anda, sama seperti ia bisa menyatakan [fakta yang salah dengan penuh keyakinan](@guide:hallucination). Ia tidak bisa tahu aturan yang tidak pernah Anda sampaikan.

Kabar baiknya, regex adalah salah satu hal yang paling mudah diverifikasi. Untuk masukan apa pun, jawabannya ya atau tidak. Anda tidak perlu memercayai penjelasan yang menyertai pola. Anda perlu kasus uji.

## Langkah 1: tulis aturan sebelum prompt

Luangkan satu menit untuk menulis formatnya dalam kalimat biasa. Untuk kode pesanan:

- Diawali huruf kapital `ORD`.
- Lalu tanda hubung, empat digit, tanda hubung, dan empat digit.
- Digit berarti hanya 0 sampai 9.
- Tidak boleh ada apa pun sebelum atau sesudahnya, termasuk spasi dan baris baru.

Lalu daftar contoh di kedua sisi. Penolakan paling penting, karena pola yang menerima segalanya lolos dari semua contoh positif.

| Masukan | Harus cocok | Aturan yang diuji |
| --- | --- | --- |
| `ORD-2026-0042` | Ya | Kasus normal |
| teks kosong | Tidak | Tidak ada yang diketik |
| `ORD-2026-42` | Tidak | Digit terlalu sedikit |
| `ORD-2026-00421` | Tidak | Digit terlalu banyak |
| `ord-2026-0042` | Tidak | Huruf kecil |
| `ORD-2026-0042` ditambah spasi | Tidak | Karakter di akhir |
| `ORD-2026-0042` ditambah baris baru | Tidak | Pemisah baris di akhir |
| Angka Arab-India | Tidak | "Digit" lebih luas dari 0-9 |

## Langkah 2: minta kepada AI

Sebutkan bahasa atau alat yang akan menjalankan pola, karena dialek regex berbeda-beda. Pola yang ditulis untuk JavaScript bisa berperilaku lain di Python, di basis data, atau di editor teks.

```text
Tulis ekspresi reguler untuk Python 3, dipakai dengan re.fullmatch.
Format: ORD, tanda hubung, 4 digit, tanda hubung, 4 digit. Digit hanya ASCII 0-9.
Harus cocok: ORD-2026-0042, ORD-1999-0000
TIDAK boleh cocok: ORD-2026-42, ord-2026-0042, "ORD-2026-0042 " (spasi di akhir)
Hindari pengulangan bersarang. Jelaskan setiap bagian dalam satu baris.
Lalu sebutkan lima masukan lain yang mungkin mematahkan pola Anda.
```

[Panduan prompting dari Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) menggambarkan contoh sebagai salah satu cara paling andal untuk mengarahkan keluaran, dan menyarankan meminta model memeriksa jawabannya terhadap kriteria uji. Itu membantu, tetapi model yang memeriksa dirinya sendiri bukanlah tes. Baris terakhir prompt hanyalah sumber ide kasus tambahan. Tentukan sendiri jawaban yang diharapkan untuk tiap kasus. Untuk cara menyusun permintaan lebih lanjut, lihat [cara menulis prompt yang lebih baik](@guide:prompts), atau buat drafnya di [Pembuat prompt AI](/id/apps/prompt-builder/).

Jangan tempelkan record pelanggan nyata sebagai contoh. Karang nilai dengan bentuk yang sama, seperti yang disarankan [daftar periksa penggunaan AI yang aman](@res:safety) untuk data pribadi secara umum.

## Langkah 3: jalankan tes

Dalam file di bawah, `DRAFT` adalah pola yang **ditulis tangan untuk menggambarkan jawaban pertama yang masuk akal**. Tidak ada model yang menghasilkannya, dan itu tidak menyatakan apa pun tentang produk mana pun. Ganti dengan apa pun yang dikembalikan asisten Anda. Simpan file sebagai `regex_test.py` dan jalankan `python3 regex_test.py`.

```python
import re
import subprocess
import sys

# DRAFT is a hand-written example of a plausible first answer, not real model output.
DRAFT = r"^ORD-\d{4}-\d{4}$"
FIXED = r"ORD-[0-9]{4}-[0-9]{4}"

# (text, should_match)
CASES = [
    ("ORD-2026-0042", True),
    ("ORD-1999-0000", True),
    ("", False),
    ("ORD-2026-42", False),
    ("ORD-2026-00421", False),
    ("ord-2026-0042", False),
    ("ORD-2026-0042 ", False),
    ("ORD-2026-0042\n", False),
    ("ORD-٢٠٢٦-0042", False),  # Arabic-Indic digits
    ("xORD-2026-0042", False),
]


def failures(pattern, whole=False):
    rx = re.compile(pattern)
    check = rx.fullmatch if whole else rx.match
    return [text for text, want in CASES if bool(check(text)) != want]


def finishes(pattern, text, seconds=2.0):
    """Run the match in a child process so a runaway pattern can be stopped."""
    child = "import re, sys; re.fullmatch(sys.argv[1], sys.argv[2])"
    try:
        subprocess.run([sys.executable, "-c", child, pattern, text],
                       check=True, timeout=seconds)
        return True
    except subprocess.TimeoutExpired:
        return False


print("draft fails on:", [ascii(t) for t in failures(DRAFT)])
print("fixed fails on:", [ascii(t) for t in failures(FIXED, whole=True)])

RISKY = r"(\w+\s?)+"
SAFER = r"\w+(?:\s\w+)*"
attack = "a" * 40 + "!"
print("risky finishes:", finishes(RISKY, attack))
print("safer finishes:", finishes(SAFER, attack))

assert len(failures(DRAFT)) == 2
assert failures(FIXED, whole=True) == []
assert not finishes(RISKY, attack)
assert finishes(SAFER, attack)
assert re.fullmatch(SAFER, "red blue green")
assert not re.fullmatch(SAFER, "red  blue")
assert not re.fullmatch(SAFER, "red ")
```

Hasil cetaknya:

```text
draft fails on: ["'ORD-2026-0042\\n'", "'ORD-\\u0662\\u0660\\u0662\\u0666-0042'"]
fixed fails on: []
risky finishes: False
safer finishes: True
```

Eksekusi memakan sekitar dua detik karena pola berisiko dihentikan oleh batas waktu.

## Langkah 4: baca dua kegagalan itu

**Baris baru.** [Dokumentasi Python](https://docs.python.org/3/library/re.html) menyebut bahwa `$` cocok di akhir string, atau tepat sebelum baris baru di akhir. Jadi `^...$` dengan `re.match` menerima kode yang membawa pemisah baris. `re.fullmatch` meminta seluruh string cocok, dan itulah yang dibutuhkan sebuah validator.

**Digit.** Dokumentasi yang sama menyebut bahwa untuk pola teks, `\d` cocok dengan digit desimal Unicode apa pun, bukan hanya 0 sampai 9. Tulis `[0-9]`, atau berikan flag `re.ASCII`, jika sistem hilir mengharapkan angka biasa.

Kedua kegagalan tidak terlihat jika Anda hanya mencoba kasus normal. Keduanya muncul karena daftar kasus disusun dari aturan, bukan dari pola.

Jika Anda memang menginginkan digit Unicode, ubah nilai yang diharapkan di daftar kasus. Tes mencatat keputusan Anda; ia tidak membuatkannya untuk Anda.

## Langkah 5: ukur waktu kasus terburuk

Ada pola yang benar tetapi tetap berbahaya. Banyak mesin regex bekerja dengan backtracking: saat pencocokan gagal, mereka mencoba cara lain untuk memecah teks. [Halaman OWASP tentang ReDoS](https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS) menjelaskan bahwa untuk pola tertentu, jumlah jalur tumbuh secara eksponensial seiring panjang masukan. Tanda bahayanya adalah grup berulang yang berisi pengulangan lain, atau alternatif yang tumpang tindih, seperti `(a+)+$`.

`(\w+\s?)+` berbentuk seperti itu. Spasinya opsional, sehingga deretan huruf bisa dibagi di antara putaran grup dengan jumlah cara yang sangat besar. Dengan 40 huruf diikuti `!`, pencocokan tidak selesai dalam dua detik yang diizinkan. Penulisan ulang `\w+(?:\s\w+)*` mewajibkan pemisah sebelum setiap kata baru, sehingga ambiguitasnya hilang.

Kedua pola itu tidak identik. Yang berisiko menerima spasi di akhir dan yang lebih aman tidak. Setiap kali mengganti pola demi kecepatan, jalankan ulang kasus cocok dan tolak untuk melihat apa lagi yang berubah.

Uji batas waktu adalah bukti tentang masukan yang Anda coba, bukan pembuktian. Coba deretan panjang dari setiap kelas karakter yang diulang pola Anda, masing-masing diakhiri karakter yang memaksa kegagalan.

## Minta perbaikan, bukan tebakan baru

Saat sebuah kasus gagal, kirim kembali pola, masukan yang gagal, apa yang terjadi, dan apa yang Anda harapkan:

```text
Pola: ^ORD-\d{4}-\d{4}$  dipakai dengan re.match
Masukan: "ORD-2026-0042\n"  hasil: cocok  diharapkan: tidak cocok
Perbaiki hanya ini, dan jelaskan bagian mana yang menyebabkannya.
```

Setelah diperbaiki, jalankan **semua** kasus lagi. Perbaikan untuk satu masukan bisa merusak yang lain. Ini kebiasaan yang sama dengan [menguji prompt sebelum mengubahnya](@guide:llm-eval), hanya lebih murah, karena penilaiannya eksak.

Simpan kasus uji di samping kode. Saat nanti seseorang menyunting pola, aturan lama tetap diperiksa. Jika Anda memakai asisten coding di dalam proyek, [panduan Claude Code untuk pemula](@guide:claude-code) menunjukkan cara membiarkannya menjalankan file seperti itu untuk Anda; baca perubahannya pada kasus uji secermat perubahannya pada pola.

## Kapan regex adalah alat yang salah

Gunakan parser atau pustaka jika masukannya bersarang atau punya tata bahasa yang dipublikasikan, seperti HTML, JSON, atau CSV dengan field bertanda kutip. Untuk tanggal, pola bisa memeriksa bentuknya, tetapi tidak bisa tahu bahwa 30 Februari tidak ada; urai nilainya dengan `datetime`. Untuk alamat email, pemeriksaan bentuk yang longgar ditambah pesan konfirmasi memberi tahu Anda lebih banyak daripada pola yang sangat panjang.

## Lebih dalam

**Escaping.** Tulis pola Python sebagai raw string, `r"..."`, agar backslash sampai ke mesin regex tanpa berubah. Jika Anda menyusun pola dari teks pengguna, lewatkan teks itu melalui `re.escape`.

**Batas panjang.** Periksa panjang masukan sebelum mencocokkan. Ini batas murah untuk seberapa buruk pola lambat bisa menjadi, meskipun pola eksponensial juga bisa macet pada masukan pendek, seperti ditunjukkan kasus 40 huruf.

**Masukan acak.** Selain kasus pilihan tangan, hasilkan banyak string dari karakter yang dipakai format Anda, dan bandingkan regex dengan pemeriksaan kedua yang lebih polos memakai `split` dan `isdigit`. Ingat bahwa `isdigit` juga menerima digit non-ASCII, jadi uji `isascii` juga.

**Mesin lain.** Harness ini hanya menguji perilaku Python. Jika pola akan berjalan di peramban atau basis data, jalankan kasus yang sama di sana.

## Poin penting

- Tulis aturan dan kasus tolak sebelum membaca pola dari AI.
- Validasi dengan `re.fullmatch`, dan pakai `[0-9]` jika maksud Anda digit ASCII.
- Anggap pengulangan bersarang atau tumpang tindih sebagai alasan untuk menjalankan uji batas waktu.
- Jalankan ulang setiap kasus setelah perubahan apa pun, sekecil apa pun.
- Simpan file tes di samping kode yang memakai pola tersebut.

## Pertanyaan yang sering diajukan

### Bisakah saya memercayai regex yang dijelaskan AI dengan jelas?

Tidak jika hanya berdasarkan penjelasannya. Penjelasan yang jelas bisa menggambarkan apa yang dimaksudkan penulisnya, bukan apa yang dilakukan mesin. Jalankan kasus uji.

### Berapa banyak kasus uji yang cukup?

Tidak ada angka tetap. Cakup setiap aturan dengan setidaknya satu masukan yang hanya melanggar aturan itu, ditambah masukan kosong, karakter berlebih di kedua ujung, dan string panjang yang hampir cocok.

### Apakah aman menempelkan data saya ke prompt?

Gunakan nilai karangan dengan bentuk yang sama. Baca ketentuan data layanan sebelum membagikan apa pun yang nyata, dan lihat bagaimana situs ini memakai AI di [halaman konten AI](@page:ai).

### Bagaimana jika saya tidak memakai Python?

Metodenya sama: daftar masukan dengan hasil yang diharapkan, dijalankan di mesin yang akan memakai pola.

Selanjutnya: berlatihlah pada satu format dari pekerjaan Anda sendiri. Anda selesai ketika bisa menyebutkan aturan mana yang dilindungi oleh setiap kasus tolak.
