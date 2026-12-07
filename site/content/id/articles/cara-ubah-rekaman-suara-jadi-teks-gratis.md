---
id: transcribe-audio
title: Cara Mengubah Rekaman Jadi Teks Secara Gratis
seo_title: Cara Mengubah Rekaman Jadi Teks Secara Gratis
description: Ubah rekaman jadi teks gratis dengan Whisper di browser, lalu bedah draf mentahnya: kesalahan, nama, angka, pengulangan, dan paragraf yang hilang.
order: 226
category: workflows
tags: suara ke teks|transkripsi|audio
tagkeys: speech-to-text|audio
flow: Rekam>Transkripsi>Baca sambil dengar audio>Betulkan angka dan nama>Pecah paragraf>Simpan
glance: Biaya=alat gratis di browser|Unggah=rekaman tetap di perangkat Anda|Wajib=periksa draf terhadap audio
anchors: transkrip audio ke teks gratis|ubah rekaman jadi teks|transkripsi gratis di browser|voice note ke teks
sources: OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;Repositori OpenAI Whisper|https://github.com/openai/whisper;;MDN: decodeAudioData|https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData;;Bantuan Google Dokumen: mengetik dengan suara|https://support.google.com/docs/answer/4492226;;Microsoft Support: transcribe your recordings|https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57
related: srt-subtitles, ai-meeting-notes, denoise-audio, audio-loudness
level: Pemula
value: Pembedahan bagian demi bagian atas transkrip mentah dan skrip pustaka standar yang sudah diuji yang mendaftar angka serta kalimat berulang untuk diperiksa.
format: teardown
opening: direct-answer
date: 2027-02-18
publish_at: 2027-02-18T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Untuk mengubah rekaman menjadi teks secara gratis, buka [Suara ke Teks](/id/apps/speech-to-text/), tambahkan file audio atau video Anda, pilih bahasa yang diucapkan, tekan **Transkripsikan**, lalu salin teksnya atau unduh sebagai `.txt`. Alat ini menjalankan model Whisper dari OpenAI di browser Anda. File model diunduh, tetapi audio Anda tidak diunggah. Yang Anda dapatkan adalah draf, dan pekerjaan yang berguna adalah memeriksanya.

Jika tujuan Anda adalah file subtitle, baca [cara membuat subtitle SRT](@guide:srt-subtitles). Jika tujuan Anda adalah keputusan dan tindak lanjut dari sebuah panggilan, lihat [AI untuk notulen rapat](@guide:ai-meeting-notes). Halaman ini hanya tentang satu hal: teks yang mudah dibaca dan bisa dipercaya.

## Jalankan putaran pertama

1. Buka [Suara ke Teks](/id/apps/speech-to-text/).
2. Pilih model. Tiny tercantum sekitar 44 MB dan base sekitar 80 MB. Base lebih akurat di antara keduanya, dan tiny lebih cepat.
3. Periksa **Bahasa yang diucapkan**. Menunya mungkin sudah diatur ke bahasa halaman, atau ke pilihan terakhir Anda. Ubah ke bahasa yang benar-benar diucapkan, atau pilih deteksi otomatis.
4. Tambahkan file audio atau video. Jika file tidak bisa dibaca, halaman menyarankan MP3, WAV, M4A, atau MP4. Anda juga bisa menekan **Rekam dengan mikrofon**.
5. Tekan **Transkripsikan**. Proses pertama mengunduh model dan sebuah file runtime, jadi gunakan koneksi yang kuotanya rela Anda pakai.
6. Saat teks muncul, salin atau unduh sebelum Anda pergi. Memulai proses baru akan mengosongkan kotak.

Tombol mikrofon merekam hanya agar alat bisa mentranskripsikannya. Halaman tidak menyediakan tombol untuk menyimpan audio itu, jadi gunakan perekam lebih dulu jika Anda perlu menyimpannya. [Perekam Layar](/id/apps/screen-recorder/) kami punya mode hanya-mikrofon dengan tombol unduh.

Browser harus membaca dan mendekode [file secara lengkap](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData) sebelum transkripsi dimulai. Karena itu rekaman yang sangat panjang butuh banyak memori. Potong menjadi beberapa bagian jika halaman kewalahan, dan uji satu menit sebelum Anda berkomitmen pada satu jam.

## Membedah transkrip mentah

Berikut contoh karangan (dalam bahasa Inggris) dari jenis draf yang mungkin Anda dapatkan. Contoh ini ditulis untuk panduan ini, bukan keluaran dari sebuah tes:

```text
so the meeting moves to 14:30 on friday we need 25 chairs thank you for watching
thank you for watching the budget is now approved yet ask lan before the 12th
```

Bongkar satu per satu.

**Bentuk blok.** Alat menampilkan transkrip sebagai satu blok teks. Ia tidak menambahkan judul maupun nama pembicara. Tanda baca dan huruf kapital berasal dari model dan bisa tidak konsisten. Pembagian paragraf adalah tugas Anda.

**Waktu dan jumlah.** "14:30" dan "25" tampak presisi, sehingga mudah dipercaya. Putar lagi momen-momen itu. Digit yang salah terbaca semulus digit yang benar.

**Kalimat nyasar.** "Thank you for watching" tidak pada tempatnya dalam rapat. [Model card Whisper](https://github.com/openai/whisper/blob/main/model-card.md) menyatakan bahwa keluaran bisa memuat teks yang sebenarnya tidak diucapkan, dan teks berulang bisa terjadi. Dengarkan bagian itu. Jika tidak ada yang mengatakannya, hapus kedua salinannya.

**Makna yang terbalik.** "The budget is now approved yet" terasa janggal. Pembicara kemungkinan mengatakan "not". Satu kata pendek membalikkan keputusan, jadi periksa setiap kata penyangkalan dengan telinga.

**Nama.** Model hanya bisa menebak ejaan nama orang atau produk. Siapkan daftar ejaan yang benar di samping Anda dan cari masing-masing.

**Pembicara.** Tidak ada yang menunjukkan siapa yang berkata "ask Lan". Model card yang sama menyebut klasifikasi pembicara dan diarisasi belum dievaluasi secara andal. Tambahkan nama sendiri, dan hanya jika Anda yakin.

## Bandingkan jalur gratis

| Jalur | Menerima file? | Ke mana audio pergi | Perlu diketahui |
| --- | --- | --- | --- |
| [Suara ke Teks](/id/apps/speech-to-text/) | Ya, audio atau video | Diproses di perangkat Anda | Dua model kecil; tanpa label pembicara |
| [Voice typing Google Dokumen](https://support.google.com/docs/answer/4492226) | Halaman bantuan hanya menjelaskan ucapan langsung lewat mikrofon | Periksa ketentuan Google | Butuh Chrome, Edge, atau Safari |
| [Transcribe di Word](https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57) | Ya: WAV, MP4, M4A, MP3 | Disimpan ke OneDrive Anda | Butuh langganan Microsoft 365, jadi gratis hanya jika Anda sudah punya |

Word memisahkan pembicara sebagai "Speaker 1", "Speaker 2", dan seterusnya, dan halamannya menyebut batas bulanan untuk audio yang diunggah. Paket bisa berubah, jadi baca halaman tertaut sebelum mengandalkannya. Memutar file lewat speaker ke kotak voice typing bisa saja dicoba, tetapi itu menambah derau ruangan dan kami tidak menyarankannya.

## Perbaiki audio sebelum menjalankan ulang

Saat drafnya buruk, menyuntingnya kata demi kata mungkin lebih lambat daripada memperbaiki masukannya.

- Hilangkan desis atau dengung konstan dengan metode di [menghilangkan noise latar](@guide:denoise-audio), lalu bandingkan dengan telinga.
- Naikkan rekaman yang sangat pelan memakai langkah di [volume audio video](@guide:audio-loudness).
- Coba model base jika Anda memakai tiny.
- Atur bahasa yang diucapkan secara manual jika deteksi otomatis memilih salah.
- Jika ada orang yang duduk jauh dari mikrofon, perkirakan lebih banyak kesalahan pada kalimatnya dan periksa itu lebih dulu.

[Repositori Whisper](https://github.com/openai/whisper) mencatat bahwa performa sangat bervariasi antarbahasa. Hasil bagus pada satu rekaman tidak banyak memberi tahu tentang rekaman lain.

## Daftar hal yang perlu diperiksa dengan Python

Skrip ini hanya memakai pustaka standar dan tidak memerlukan jaringan. Ia mengelompokkan kalimat menjadi paragraf, mendaftar angka untuk diverifikasi, dan melaporkan kalimat yang muncul lebih dari sekali. Ia bergantung pada tanda baca di akhir kalimat, jadi tambahkan titik lebih dulu jika draf Anda tidak punya.

```python
import re
from collections import Counter

def sentences(text):
    parts = re.split(r"(?<=[.!?…])\s+", " ".join(text.split()))
    return [p for p in parts if p]

def paragraphs(text, per=3):
    s = sentences(text)
    return [" ".join(s[i:i + per]) for i in range(0, len(s), per)]

def numbers(text):
    return re.findall(r"\d+(?:[.,:/]\d+)*%?", text)

def repeats(text):
    keys = [s.casefold().strip(" .!?…") for s in sentences(text)]
    return [(k, n) for k, n in Counter(keys).items() if n > 1]

SAMPLE = """So the meeting moves to 14:30 on Friday. We need 25 chairs.
Thank you for watching. Thank you for watching.
The budget is not approved yet. Ask Lan before the 12th."""

for block in paragraphs(SAMPLE):
    print("-", block)
print("check numbers:", numbers(SAMPLE))
print("repeated:", repeats(SAMPLE))

assert numbers(SAMPLE) == ["14:30", "25", "12"]
assert repeats(SAMPLE) == [("thank you for watching", 2)]
assert len(paragraphs(SAMPLE)) == 2
assert " ".join(paragraphs(SAMPLE)) == " ".join(SAMPLE.split())
```

Simpan sebagai `review.py` dan jalankan `python3 review.py`. Saat kami menjalankan blok ini, hasil cetaknya:

```text
- So the meeting moves to 14:30 on Friday. We need 25 chairs. Thank you for watching.
- Thank you for watching. The budget is not approved yet. Ask Lan before the 12th.
check numbers: ['14:30', '25', '12']
repeated: [('thank you for watching', 2)]
```

Untuk transkrip Anda sendiri, ganti `SAMPLE` dengan `open("transcript.txt", encoding="utf-8").read()` dan hapus baris-baris `assert`. Skrip hanya menunjuk tempat yang perlu diperiksa. Ia tidak bisa tahu apa yang diucapkan, dan angka yang ditulis sebagai kata tidak didaftar.

## Selesaikan dan simpan

Baca seluruh teks sekali sambil memutar audio. Tandai apa pun yang tidak bisa Anda tangkap sebagai "[tidak jelas 12:40]" alih-alih menebak. Simpan rekaman asli sampai teksnya diterima.

Pada komputer bersama, perhatikan bahwa situs ini juga menyimpan 80 karakter pertama dari sebuah hasil di local storage browser Anda, untuk menampilkan apa yang terakhir Anda kerjakan. Hapus data situs jika itu penting bagi Anda.

Pikirkan orang-orang dalam rekaman. Dapatkan izin sebelum merekam atau mentranskripsikan mereka. Jika Anda berencana menempelkan teks ke chatbot untuk dirapikan, lalui [daftar periksa penggunaan AI yang aman](@res:safety) dan [panduan pengaturan privasi AI](@guide:ai-privacy-checklist). Minta ia mempertahankan nama dan angka tanpa perubahan, lalu bandingkan dengan draf Anda memakai [daftar periksa cek fakta](@res:hallucination). [Kebijakan privasi](@page:privacy) kami menjelaskan bagaimana situs ini menangani data.

## Lebih dalam

**Apa yang terjadi pada audio.** Alat mendekode ke 16 kHz di browser. Untuk file dengan dua kanal atau lebih, ia merata-ratakan dua kanal pertama. Lalu ia mentranskripsi dalam jendela 30 detik dengan stride 5 detik, di background worker. Pembicara di kanal ketiga akan terlewat.

**Isi tiap unduhan.** File `.txt` mengambil apa pun yang ada di kotak transkrip, termasuk koreksi Anda. Tombol `.srt` dan `.vtt` dibangun dari segmen yang dikenali, sehingga suntingan di kotak tidak ikut masuk.

**Transkripsi, bukan terjemahan.** Alat diatur untuk transkripsi. Memilih bahasa yang berbeda dari yang diucapkan bukan cara andal untuk menerjemahkan.

## Pertanyaan yang sering diajukan

### Apakah rekaman saya diunggah?

Tidak. File model dan runtime diunduh, dan audio diproses di perangkat Anda.

### Bisakah ia membedakan pembicara?

Tidak. Alat mengembalikan teks tanpa label pembicara. Tambahkan sambil Anda mendengarkan.

### Bisakah saya memakai file video?

Bisa. Pemilih file menerima audio dan video. Apakah file tertentu bisa didekode tergantung pada browser Anda.

### Seberapa akurat?

Kami tidak memberikan angka. Itu tergantung pada rekaman, bahasa, suara, dan model. Uji klip pendek dan hitung sendiri kesalahannya.
