---
id: srt-subtitles
title: Cara Membuat Subtitle SRT Gratis dan Memperbaikinya
seo_title: Cara Membuat Subtitle SRT Gratis dan Memperbaikinya
description: Buat subtitle SRT gratis dengan speech-to-text di browser, lalu perbaiki kata salah, baris panjang, dan waktu, dengan pemeriksa Python.
order: 205
category: workflows
tags: subtitle SRT|suara ke teks|video
tagkeys: subtitles|speech-to-text|video
flow: Transkripsi>Perbaiki kata>Perbaiki panjang baris>Perbaiki waktu>Periksa>Unggah
glance: Biaya=gratis, berjalan di browser|Berkas=.srt UTF-8 polos|Wajib=baca sendiri setiap baris
anchors: cara membuat subtitle SRT|pembuat SRT gratis|memperbaiki waktu subtitle|subtitle dari suara
sources: YouTube Help: supported subtitle files|https://support.google.com/youtube/answer/2734698;;Netflix: Timed Text general requirements|https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements;;Netflix: English (USA) timed text style guide|https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide;;OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;MDN: WebVTT format|https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format;;YouTube Help: add subtitles|https://support.google.com/youtube/answer/2734796
related: free-ai-video-tools, ai-for-youtube-creators, youtube-subtitles-fix, free-workflow, ai-meeting-notes
level: Pemula
value: Skrip pustaka standar yang sudah diuji untuk menemukan cue yang tumpang tindih dan sulit dibaca serta menggeser waktu, ditambah tabel perbaikan per gejala.
format: troubleshooting-walkthrough
opening: direct-answer
date: 2026-12-30
publish_at: 2026-12-30T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Untuk membuat subtitle SRT gratis, buka [Studio Takarir](/id/apps/subtitle-studio/), tambahkan video atau audio Anda di bagian "Takarir otomatis dari audio atau video", pilih bahasa yang diucapkan, tekan **Buat takarir**, koreksi teks di kotak masukan, lalu unduh berkas `.srt`. Pengenalan suara (Whisper) berjalan di browser Anda: modelnya diunduh, rekaman Anda tidak diunggah. Drafnya tetap perlu dibaca manusia.

## Isi berkas SRT

Berkas SRT adalah teks polos. Setiap subtitle (sebuah "cue") punya nomor, rentang waktu, satu atau beberapa baris teks, lalu baris kosong:

```text
1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,600 --> 00:00:06,000
Today we make subtitles.
```

Waktunya berupa jam, menit, detik, lalu **koma** dan milidetik. [Halaman bantuan YouTube](https://support.google.com/youtube/answer/2734698) memasukkan SubRip (.srt) ke format dasarnya, menyatakan berkas harus UTF-8 polos, dan markup gaya tidak dikenali. WebVTT adalah kerabat dekat, tetapi diawali baris `WEBVTT` dan memakai [titik sebelum milidetik](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format). Karena itu, mengganti nama `.vtt` menjadi `.srt` tidak mengonversinya.

## Membuat draf pertama

Dua alat gratis kami bisa menghasilkan SRT. Pilih menurut langkah Anda berikutnya.

| | [Suara ke Teks](/id/apps/speech-to-text/) | [Studio Takarir](/id/apps/subtitle-studio/) |
| --- | --- | --- |
| Masukan | Berkas audio, video, atau mikrofon | Berkas audio atau video, atau .srt, .vtt, .ass yang sudah ada |
| Sumber waktu | Timestamp segmen Whisper | Timestamp kata Whisper, dikelompokkan jadi cue |
| Model | tiny (sekitar 44 MB), base (sekitar 80 MB) | tiny (sekitar 41 MB), base (sekitar 77 MB) |
| Unduhan | .txt, .srt, .vtt | SRT, WebVTT, ASS |
| Kendali panjang baris | Tidak ada | 32, 37, 42 karakter atau mati; 1 atau 2 baris |
| Paling cocok | Transkrip dengan berkas subtitle cepat | Subtitle yang ingin Anda perbaiki |

Langkah di Studio Takarir:

1. Gulir ke bagian takarir otomatis dan tambahkan berkas Anda.
2. Pilih model. Coba base dulu jika perangkat kuat, dan tiny jika terlalu lambat.
3. Jika tahu bahasa yang diucapkan, pilih bahasanya alih-alih deteksi otomatis.
4. Tekan **Buat takarir** dan tunggu. Proses pertama mengunduh modelnya.
5. Cue muncul di kotak masukan. Kotak keluaran di bawahnya mengikuti suntingan Anda.
6. Tekan **Unduh**.

Satu jebakan di Suara ke Teks: tombol `.srt` dan `.vtt` menyusun berkas dari segmen yang dikenali, **bukan** dari kotak transkrip. Kata yang Anda koreksi di kotak itu masuk ke teks salinan dan berkas `.txt`, tetapi tidak ke berkas subtitle. Untuk mengoreksi subtitle, unduh SRT, buka di Studio Takarir, dan sunting di sana.

## Memperbaiki kata

[Kartu model Whisper](https://github.com/openai/whisper/blob/main/model-card.md) memperingatkan bahwa model bisa menulis teks yang tidak pernah diucapkan, bisa mengulang-ulang, dan kurang akurat untuk beberapa bahasa, aksen, dan dialek (lihat [halusinasi AI](@guide:hallucination)). Jadi putar videonya dan ikuti sambil membaca. Perhatikan terutama:

- nama orang, nama produk, dan istilah teknis;
- angka, harga, tanggal, dan negasi ("bisa" lawan "tidak bisa");
- kalimat yang muncul saat hening atau saat musik;
- frasa yang sama diulang beberapa kali.

Jika ingin chatbot membantu tanda baca, minta ia membiarkan nomor dan rentang waktu tidak berubah, lalu jalankan pemeriksa di bawah. Jangan tempel rekaman pribadi ke layanan yang belum Anda periksa. Lihat [memakai AI dengan aman](@guide:safety).

## Memperbaiki panjang baris dan kecepatan baca

Netflix menerbitkan aturan penyerahan untuk produksinya sendiri. Itu tolok ukur yang berguna, bukan aturan wajib untuk kanal Anda. [Persyaratan umum](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) mengizinkan paling banyak dua baris dan cue berdurasi dari lima perenam detik sampai 7 detik. [Panduan gaya bahasa Inggris](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) menetapkan 42 karakter per baris dan sampai 20 karakter per detik untuk program dewasa.

Studio Takarir secara bawaan memakai 42 karakter dan 2 baris. Cue yang tidak muat dipecah menjadi beberapa cue, dan waktunya dibagi sebanding jumlah karakter jika timestamp kata tidak tersedia. Cek titik potong baru dengan telinga. Alat ini tidak memperbaiki cue yang terlalu cepat dibaca: pendekkan kalimatnya atau panjangkan cue-nya.

## Memperbaiki waktu

| Gejala | Kemungkinan penyebab | Perbaikan |
| --- | --- | --- |
| Semua baris terlambat sama besar | Selisih tetap, misalnya intro baru dibuang | Angka negatif di **Geser** |
| Semua baris terlalu cepat sama besar | Ada tambahan di awal | Angka positif di **Geser** |
| Awalnya pas, makin lama makin melenceng | Frame rate atau kecepatan putar berbeda | Regangkan semua waktu dengan satu faktor |
| Satu bagian meleset setelah potongan | Video disunting | Atur ulang waktu mulai dari potongan, atau transkripsi lagi |
| Dua cue tampil bersamaan | Waktu tumpang tindih | Akhiri yang pertama sebelum berikutnya mulai |
| Karakter aneh | Encoding teks salah | Simpan sebagai UTF-8 |

**Geser** dalam hitungan detik. Plus membuat subtitle muncul lebih lambat, minus lebih cepat, dan waktu tidak pernah di bawah nol.

Menu frame rate mengalikan semua waktu dengan rasio tetap. Entri berlabel "23.976 → 25" mengalikan sekitar 1,0427, sehingga waktu jadi lebih lambat. "25 → 23.976" mengalikan sekitar 0,959. Jangan hanya mengandalkan label: setelah memilih, uji satu baris dekat **akhir** video. Jika melencengnya jadi dua kali lipat, pakai entri sebaliknya.

## Memeriksa berkas dengan Python

Alat di atas tidak melaporkan tumpang tindih atau kecepatan baca. Skrip ini hanya memakai pustaka standar, tidak butuh jaringan, dan juga bisa menggeser atau meregangkan waktu.

```python
import re

TIME = re.compile(r"(\d\d):([0-5]\d):([0-5]\d),(\d{3})")

def to_ms(text):
    m = TIME.fullmatch(text.strip())
    if not m:
        raise ValueError("bad time: " + text)
    h, mi, s, ms = map(int, m.groups())
    return (h * 3600 + mi * 60 + s) * 1000 + ms

def to_text(ms):
    h, ms = divmod(max(0, ms), 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def parse(srt):
    srt = srt.lstrip("﻿").replace("\r\n", "\n").strip()
    cues = []
    for block in re.split(r"\n(?:[ \t]*\n)+", srt):
        lines = block.split("\n")
        if len(lines) < 3 or "-->" not in lines[1]:
            raise ValueError("bad block: " + lines[0])
        start, end = lines[1].split("-->")
        cues.append((to_ms(start), to_ms(end), lines[2:]))
    return cues

def check(cues):
    problems, last_end = [], 0
    for n, (start, end, lines) in enumerate(cues, 1):
        length = end - start
        chars = sum(len(x) for x in lines)
        if length <= 0:
            problems.append((n, "end is not after start"))
        else:
            if length < 833 or length > 7000:
                problems.append((n, "duration outside 5/6 to 7 s"))
            if chars * 1000 / length > 20:
                problems.append((n, "over 20 characters per second"))
        if start < last_end:
            problems.append((n, "overlaps an earlier cue"))
        if len(lines) > 2 or any(len(x) > 42 for x in lines):
            problems.append((n, "over 2 lines or 42 characters"))
        last_end = max(last_end, end)
    return problems

def retime(cues, shift_ms=0, factor=1.0):
    def f(t):
        return max(0, round(t * factor) + shift_ms)
    return [(f(a), f(b), lines) for a, b, lines in cues]

def write(cues):
    blocks = []
    for n, (a, b, lines) in enumerate(cues, 1):
        head = f"{n}\n{to_text(a)} --> {to_text(b)}\n"
        blocks.append(head + "\n".join(lines))
    return "\n\n".join(blocks) + "\n"

SAMPLE = """1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,200 --> 00:00:03,700
Today we make subtitles.

3
00:00:05,000 --> 00:00:08,000
This single line is far too long to be read comfortably on a phone.
"""

cues = parse(SAMPLE)
for number, problem in check(cues):
    print(f"cue {number}: {problem}")
later = retime(cues, shift_ms=1500)
print(write(later[:1]), end="")

assert check(cues) == [
    (2, "duration outside 5/6 to 7 s"),
    (2, "over 20 characters per second"),
    (2, "overlaps an earlier cue"),
    (3, "over 20 characters per second"),
    (3, "over 2 lines or 42 characters"),
]
assert to_text(later[0][0]) == "00:00:02,500"
assert retime(cues, shift_ms=-2000)[0][0] == 0
assert parse(write(cues)) == cues
assert to_text(retime(cues, factor=25 / 23.976)[2][0]) == "00:00:05,214"
```

Simpan sebagai `srtcheck.py` dan jalankan `python3 srtcheck.py`. Saat kami menjalankan blok ini, keluarannya:

```text
cue 2: duration outside 5/6 to 7 s
cue 2: over 20 characters per second
cue 2: overlaps an earlier cue
cue 3: over 20 characters per second
cue 3: over 2 lines or 42 characters
1
00:00:02,500 --> 00:00:05,000
Hello and welcome.
```

Untuk memakainya pada berkas Anda, ganti `SAMPLE` dengan `open("video.srt", encoding="utf-8-sig").read()`, hapus baris `assert` (baris itu menggambarkan contoh), dan simpan hasilnya ke berkas baru dengan `open("fixed.srt", "w", encoding="utf-8").write(write(retime(cues, shift_ms=1500)))`. Tanpa `encoding`, sebagian sistem (sering Windows) gagal pada teks beraksen atau menyimpannya dengan encoding salah. Simpan berkas aslinya.

Parser ini sengaja ketat: ia berhenti jika baris kosong hilang atau titik dipakai alih-alih koma. Pembaca yang longgar bisa melewati cue seperti itu diam-diam, jadi galat yang jelas terlihat lebih berguna di sini. Nomor cue di laporannya dihitung dari awal berkas.

## Mengunggah ke YouTube

Di YouTube Studio, [langkah yang terdokumentasi](https://support.google.com/youtube/answer/2734796) adalah: buka **Subtitles**, pilih video, tambahkan bahasa, tekan **Add**, pilih **Upload file**, ambil **With timing**, tekan **Continue**, pilih berkas, dan simpan. Lalu tonton videonya dengan takarir aktif.

Jika Anda juga menyunting videonya, lihat [alat AI video gratis](@guide:free-ai-video-tools), [AI untuk kreator YouTube](@guide:ai-for-youtube-creators), dan [alur kerja alat AI gratis](@guide:free-workflow). Untuk rekaman panggilan, [notulen rapat dengan AI](@guide:ai-meeting-notes) membahas sisi ringkasannya, dan [apa itu token](@guide:tokens) menjelaskan cara model memotong teks menjadi bagian.

## Lebih dalam

**Asal timestamp.** Kedua alat mendekode audio ke 16 kHz di browser dan mentranskripsinya dalam jendela 30 detik yang saling tumpang tindih. Suara ke Teks meminta timestamp segmen dari Whisper. Studio Takarir meminta timestamp kata, lalu memulai cue baru saat ada jeda, setelah tanda baca akhir, saat melewati durasi maksimum, atau saat teks tidak muat lagi. Ini perkiraan model, jadi cue bisa mulai sedikit sebelum atau sesudah suaranya.

**Waktu per kata tidak disimpan di SRT.** SRT hanya menyimpan rentang cue. Setelah takarir otomatis, studio bekerja dari teks SRT di kotak masukan, jadi ASS karaoke yang dibuat darinya perlu dicek kata demi kata.

**Berkas stereo.** Alat merata-ratakan dua kanal pertama. Jika satu pembicara ada di kanal yang sangat pelan, perbaiki campuran audionya sebelum transkripsi.

**Pilihan model.** [Repositori Whisper](https://github.com/openai/whisper) mencantumkan model lebih besar daripada tiny dan base serta menyebut kinerjanya sangat bervariasi menurut bahasa. Alat di browser hanya menawarkan dua yang kecil. Jika drafnya buruk, menjalankan model lebih besar secara lokal adalah opsi, dengan ongkos pemasangan dan memori.

**Batas pemeriksa.** Ia tidak bisa tahu apakah katanya benar atau apakah cue cocok dengan suara. Ia menghitung karakter sebagai code point Python, jadi normalkan dulu (NFC) teks beraksen yang terurai.

## Pertanyaan yang sering diajukan

### Bisakah saya membuat subtitle tanpa mengunggah video?

Bisa. Di kedua alat, rekaman diproses di perangkat Anda. Yang diunduh hanya berkas model dan runtime.

### Apakah subtitle ditanam ke gambar?

Tidak. Anda mendapat berkas terpisah. Studio Takarir tidak bisa menanam subtitle ke video; impor berkasnya ke editor video jika perlu.

### SRT atau VTT?

Pakai yang diminta tempat tujuan. YouTube menerima keduanya. Halaman web yang memakai elemen HTML `track` menggunakan WebVTT.

### Bisakah ia menerjemahkan subtitle?

Alat ini mentranskripsi bahasa yang diucapkan; disetel untuk transkripsi, bukan terjemahan. Terjemahkan teksnya terpisah, pertahankan waktunya, dan minta orang yang menguasai bahasanya membacanya.

### Berapa lama prosesnya?

Tergantung panjang rekaman, model, dan perangkat Anda. Kami tidak memberi angka; uji dulu klip satu menit.
