---
id: screen-recording
title: Cara Merekam Layar dengan Suara Secara Gratis
seo_title: Cara Merekam Layar dengan Suara Secara Gratis
description: Rekam layar beserta suara Anda secara gratis, lalu atasi masalah umum: tanpa suara, tanpa audio sistem, izin diblokir, frame hilang, format aneh.
order: 227
category: workflows
tags: video|audio
tagkeys: video|audio
flow: Pilih sumber>Izinkan mikrofon>Tes singkat>Rekam>Periksa suara>Unduh
glance: Biaya=gratis, bawaan sistem atau peramban|Butuh=peramban yang bisa menangkap layar|Wajib=tes singkat sebelum rekaman sebenarnya
anchors: rekam layar dengan suara gratis|rekam layar tidak ada suara|perekam layar gratis dengan mikrofon|rekam layar dan audio
sources: MDN: getDisplayMedia|https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia;;MDN: MediaRecorder.isTypeSupported|https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static;;Apple Support: merekam layar di Mac|https://support.apple.com/en-us/102618;;Apple Support: izin rekam layar dan audio sistem|https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac;;Apple Support: merekam layar di iPhone|https://support.apple.com/en-us/102653;;Microsoft Support: Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Bantuan Chrome: izin kamera dan mikrofon|https://support.google.com/chrome/answer/2693767;;Matroska: ID codec|https://www.matroska.org/technical/codec_specs.html;;MP4 Registration Authority: handlers|https://mp4ra.org/registered-types/handlers;;FFmpeg: dokumentasi ffprobe|https://ffmpeg.org/ffprobe.html
related: compress-video, audio-loudness, denoise-audio, ai-for-youtube-creators
level: Pemula
value: Daftar perbaikan gejala demi gejala untuk rekaman layar yang senyap atau gagal, plus skrip stdlib teruji yang mencari track audio di dalam file.
format: troubleshooting
opening: situation
date: 2027-02-19
publish_at: 2027-02-19T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Anda punya pelajaran untuk dijelaskan atau bug untuk ditunjukkan, lalu menekan rekam. Kemudian videonya diputar tanpa suara. Untuk merekam layar beserta suara secara gratis di peramban, buka [Perekam Layar](/id/apps/screen-recorder/), biarkan **Rekam mikrofon** tercentang, tekan **Mulai merekam**, pilih layar, jendela, atau tab, dan izinkan mikrofon. Rekam sepuluh detik, tekan **Berhenti**, dan putar sebelum rekaman sebenarnya.

## Pilih perekam

| Posisi Anda | Opsi gratis | Suara |
| --- | --- | --- |
| Peramban desktop | [Perekam Layar](/id/apps/screen-recorder/) | Kotak mikrofon, tercentang secara default |
| Mac | [Toolbar Screenshot](https://support.apple.com/en-us/102618), Shift-Command-5 | Pilih mikrofon di bawah Options |
| Windows | [Snipping Tool](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b), tombol Windows + Shift + R | Halaman bantuan yang kami baca tidak menjelaskan pengaturan audio, jadi tes dulu |
| iPhone | [Screen Recording di Control Center](https://support.apple.com/en-us/102653) | Tekan dan tahan Record, aktifkan Microphone |

Menu berbeda antar versi sistem. Ikuti halaman tertaut jika tampilan Anda berbeda. Alat web tidak bisa menangkap layar di iPhone atau iPad, karena peramban tersebut tidak menawarkan tangkapan layar kepada halaman web.

## Rekam dengan alat peramban

1. Atur **Yang direkam** ke layar, jendela, atau tab.
2. Biarkan **Rekam mikrofon** tercentang untuk suara Anda.
3. **Rekam audio layar atau tab** juga tercentang. Hilangkan centangnya jika Anda hanya ingin suara Anda.
4. Centang **Webcam tumpang** jika ingin wajah Anda muncul di sudut, lalu pilih sudut, ukuran, dan bentuk.
5. Pertahankan hitung mundur tiga detik atau pilih yang lain.
6. Tekan **Mulai merekam**, pilih apa yang akan dibagikan, dan setujui permintaan izin.
7. Tekan **Berhenti**, putar hasilnya, dan tekan **Unduh**.

Menghentikan berbagi lewat kontrol bawaan peramban juga mengakhiri rekaman. Unduh sebelum menutup halaman, karena rekaman disimpan di memori. **Coba contoh** membuat rekaman singkat berisi animasi dan nada, tanpa permintaan izin. Ini memberi tahu apakah peramban Anda bisa merekam sama sekali.

## Perbaikan: tidak ada suara Anda

- Pastikan **Rekam mikrofon** tercentang sebelum Anda menekan **Mulai merekam**. Kotaknya terkunci selama merekam.
- Periksa izin situs di peramban. Di Chrome, [jalur yang terdokumentasi](https://support.google.com/chrome/answer/2693767) adalah Settings, Privacy and security, Site settings, lalu Microphone.
- Pastikan sistem memakai mikrofon yang sedang Anda bicarai. Headset yang baru dicolokkan atau mikrofon webcam bisa saja yang terpilih.
- Tutup aplikasi panggilan yang mungkin sedang memegang perangkat, lalu coba lagi.
- Jika halaman menyatakan akses diblokir, izinkan lalu tekan **Mulai merekam** lagi. Jika dikatakan tidak ada mikrofon ditemukan, sambungkan satu.

Alat meminta mikrofon dengan echo cancellation dan noise suppression diaktifkan. Ini adalah permintaan kepada peramban, yang memutuskan apa yang bisa diterapkan.

## Perbaikan: tidak ada suara komputer

Suara Anda dan suara dari komputer adalah dua sumber terpisah. Peramban yang memutuskan apakah bisa menawarkan sumber kedua. [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia) menjelaskan bahwa track audio disertakan hanya jika audio didukung dan tersedia untuk apa yang Anda pilih untuk dibagikan.

Jadi cari sakelar berbagi audio di jendela berbagi. Coba bagikan sebuah tab peramban alih-alih seluruh layar, jika suaranya berasal dari halaman web. Jika audio bersama tidak masuk, alat menampilkan peringatan bahwa rekaman tidak akan menyertakannya. Baca peringatan itu sebelum Anda berbicara dua puluh menit.

Jika peramban tidak bisa mencampur dua sumber, alat hanya merekam mikrofon dan memberitahukannya. Jika bisa, keduanya dicampur menjadi satu track. Anda tidak bisa menyeimbangkannya ulang sesudahnya, jadi atur volume suara lain cukup rendah agar suara Anda tetap jelas.

## Perbaikan: tidak mau mulai

| Gejala | Kemungkinan penyebab | Yang bisa dicoba |
| --- | --- | --- |
| Pesan "Berbagi layar dibatalkan atau diblokir" | Anda menutup jendela berbagi, atau sistem memblokirnya | Tekan **Mulai merekam** lagi; periksa izin sistem |
| Tidak ada yang bisa dipilih di Mac | Peramban tidak punya izin layar | Menu Apple, System Settings, Privacy & Security, [Screen & System Audio Recording](https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac) |
| Tombol **Mulai merekam** abu-abu | Peramban tidak punya fitur yang dibutuhkan | Baca pemberitahuan di atas kontrol; coba peramban terkini lain |
| Webcam tumpang ditolak | Perekaman canvas atau kamera tidak tersedia | Hilangkan centang webcam tumpang dan rekam layar saja |
| "Kamera atau mikrofon tidak ditemukan" | Perangkat tidak ada | Sambungkan atau hilangkan centang opsi itu |

Berbagi layar harus dimulai dari sebuah klik dan Anda harus memberi izin setiap kali. Memang begitu rancangan antarmuka peramban, bukan kerusakan.

## Perbaikan: video patah-patah atau aneh

Dengan webcam overlay, alat menggambar kedua gambar ke canvas sekitar 30 kali per detik. Tab yang tersembunyi atau diminimalkan bisa kehilangan frame, jadi buat tes singkat dengan jendela Anda yang sebenarnya. Tanpa overlay tidak ada langkah canvas. Dengan overlay, gambar gabungan juga dibatasi 1920 piksel pada sisi terpanjangnya.

File bisa berupa WebM atau MP4. Alat mencoba format dalam urutan tetap, WebM lebih dulu, dan memakai yang pertama dilaporkan didukung oleh peramban. [Jawaban "didukung" bukanlah jaminan](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static) bahwa perekaman akan berhasil. Sebagian pemutar tidak bisa melompat (seek) pada file yang baru direkam. Jika editor menolaknya, mengonversi atau [mengompres video](@guide:compress-video) mungkin membantu; simpan file aslinya.

## Periksa apakah file punya track audio

Senyap punya dua arti berbeda. File mungkin sama sekali tidak punya track audio, atau punya track yang tidak merekam apa pun. Skrip pustaka standar ini mencari penanda track di file WebM dan MP4. Ia memakai [ID codec Matroska](https://www.matroska.org/technical/codec_specs.html) dan [kode handler MP4](https://mp4ra.org/registered-types/handlers) `vide` dan `soun`.

```python
VIDEO_IDS = (b"V_VP8", b"V_VP9", b"V_AV1", b"V_MPEG4/ISO/AVC")
AUDIO_IDS = (b"A_OPUS", b"A_VORBIS", b"A_AAC")

def tracks(data):
    """Return (container, set of track kinds) found in the bytes of a recording."""
    kinds = set()
    if data[:4] == b"\x1a\x45\xdf\xa3":
        if any(x in data for x in VIDEO_IDS):
            kinds.add("video")
        if any(x in data for x in AUDIO_IDS):
            kinds.add("audio")
        return "webm/mkv", kinds
    if data[4:8] == b"ftyp":
        i = data.find(b"hdlr")
        while i != -1:
            handler = data[i + 12:i + 16]
            if handler == b"vide":
                kinds.add("video")
            elif handler == b"soun":
                kinds.add("audio")
            i = data.find(b"hdlr", i + 4)
        return "mp4/mov", kinds
    return "unknown", kinds

def report(data):
    kind, found = tracks(data)
    return f"{kind}: " + (" + ".join(sorted(found)) or "no tracks recognised")

# Tiny made-up byte strings that imitate the markers; they are not playable files.
webm = b"\x1a\x45\xdf\xa3....V_VP9....A_OPUS...."
silent = b"\x1a\x45\xdf\xa3....V_VP8...."
box = b"hdlr" + bytes(8)
mp4 = bytes(4) + b"ftypisom...." + box + b"vide...." + box + b"soun"

for sample in (webm, silent, mp4, b"hello"):
    print(report(sample))

assert tracks(webm) == ("webm/mkv", {"video", "audio"})
assert tracks(silent) == ("webm/mkv", {"video"})
assert tracks(mp4) == ("mp4/mov", {"video", "audio"})
assert tracks(b"hello") == ("unknown", set())
```

Simpan sebagai `tracks.py` dan jalankan `python3 tracks.py`. Saat kami menjalankan blok ini, hasil cetaknya:

```text
webm/mkv: audio + video
webm/mkv: video
mp4/mov: audio + video
unknown: no tracks recognised
```

Untuk file Anda sendiri, ganti semua mulai dari komentar sampel ke bawah dengan `print(report(open("recording.webm", "rb").read()))`. Skrip membaca seluruh file ke memori. Ini pencarian cepat penanda, bukan parser lengkap, jadi bisa melewatkan codec lain atau cocok dengan byte secara kebetulan. Untuk jawaban yang menyeluruh, [ffprobe dengan `-show_streams`](https://ffmpeg.org/ffprobe.html) mendaftar setiap stream.

Tidak ada track audio berarti sumbernya tidak pernah ditangkap: kembali ke izin dan kotak centang. Track yang senyap mengarah ke mikrofon yang salah atau yang dibisukan.

## Sebelum rekaman sebenarnya

Tutup notifikasi dan apa pun yang bersifat pribadi. Rekaman seluruh layar menangkap apa saja yang muncul, jadi utamakan satu jendela atau tab. Jangan tampilkan kata sandi atau kunci. Beri tahu orang jika suara atau wajah mereka akan direkam. [Kebijakan privasi](@page:privacy) kami mencakup situs ini, dan [daftar periksa penggunaan AI yang aman](@res:safety) membantu jika nanti Anda mengirim file ke layanan AI.

Sesudahnya, Anda mungkin ingin [meratakan volume](@guide:audio-loudness), [mengurangi noise latar](@guide:denoise-audio), atau [mengubah rekaman menjadi teks](@guide:transcribe-audio). Untuk publikasi, lihat [AI untuk kreator YouTube](@guide:ai-for-youtube-creators) dan [daftar periksa alur kerja gratis](@res:free-workflow).

## Lebih dalam

**Mengapa timer tetap berjalan.** Alat menggerakkan timer dan gambar overlay dari background worker, karena timer halaman diperlambat di tab tersembunyi. Ini membantu tetapi tidak menjanjikan frame rate penuh.

**Memori.** Perekam mengumpulkan data setiap detik dan menyusun satu file di akhir. Rekaman panjang butuh lebih banyak memori. Rekam dalam beberapa bagian untuk apa pun yang penting.

**Apa yang diingat.** Alat menyimpan pilihan kotak centang dan menu Anda di perangkat. Ia tidak menyimpan rekaman di sana.

## Pertanyaan yang sering diajukan

### Apakah rekaman layar saya diunggah?

Tidak. Rekaman tetap di memori halaman sampai Anda mengunduhnya.

### Bisakah saya merekam suara saja?

Bisa. Atur **Yang direkam** ke mikrofon saja.

### Bisakah saya menjeda?

Bisa, jika perekam di peramban mendukungnya. Gunakan **Jeda** lalu **Lanjutkan**.

### Bisakah saya merekam layar ponsel dengan halaman ini?

Tidak di iPhone atau iPad, dan banyak peramban seluler lain juga tidak menawarkan tangkapan layar. Gunakan perekam bawaan ponsel.
