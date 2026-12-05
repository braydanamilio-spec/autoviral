---
id: compress-video
title: Cara Kompres Video Tanpa Penurunan Kualitas yang Terlihat, Gratis
seo_title: Kompres Video Tanpa Penurunan Kualitas Terlihat
description: Perkecil video secara gratis dengan FFmpeg: pilih setelan kualitas, uji sampel pendek, bandingkan dengan mata dan SSIM, lalu simpan berkas asli.
order: 216
category: workflows
tags: kompresi video|FFmpeg|video
tagkeys: compression|ffmpeg|video
flow: Simpan yang asli>Uji sampel>Pilih kualitas>Encode>Bandingkan>Bagikan
glance: Biaya=gratis|Alat=FFmpeg dengan libx264|Aturan=nilai dengan mata sendiri
anchors: kompres video tanpa mengurangi kualitas|memperkecil ukuran video gratis|ffmpeg crf|cara mengecilkan video
sources: FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;FFmpeg codecs: libx264 options|https://ffmpeg.org/ffmpeg-codecs.html;;FFmpeg formats: mov/mp4 faststart|https://ffmpeg.org/ffmpeg-formats.html;;FFmpeg filters: libvmaf|https://ffmpeg.org/ffmpeg-filters.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, vertical-video, audio-loudness, denoise-audio
level: Pemula
value: Uji yang bisa diulang yang menunjukkan bagaimana grain mengubah ukuran berkas dan SSIM pada CRF yang sama, plus skrip stdlib untuk memenuhi batas ukuran.
format: head-to-head
opening: command-or-code
date: 2027-02-04
publish_at: 2027-02-04T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```bash
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4
```

Inilah jawaban singkatnya: simpan berkas asli Anda, encode ulang gambarnya dengan setelan kualitas konstan (CRF), salin suaranya, lalu tonton hasilnya. Angka CRF yang lebih tinggi memberi berkas lebih kecil dan kualitas lebih rendah. Tidak ada encode ulang lossy yang lossless secara matematis, jadi tujuan yang jujur adalah penurunan yang tidak bisa Anda lihat pada ukuran tontonan yang sebenarnya. Nilai 20 di sini adalah titik awal kami untuk pengujian, bukan jawaban universal.

## Sebelum mengompres: apakah memang perlu?

Kompresi selalu menukar sesuatu. Periksa hal-hal ini dulu:

- **Potong yang tidak diperlukan.** Menghapus bagian hening yang panjang di awal menghemat ruang tanpa menyentuh bagian lain.
- **Periksa resolusinya.** [Video Checker](/id/apps/video-checker/) menampilkan resolusi dan durasi di browser Anda, tanpa mengunggah berkas.
- **Tanyakan apa yang diterima tujuan Anda.** Sebuah platform mungkin tetap meng-encode ulang unggahan Anda, jadi mengirim berkas yang sangat kecil bisa berarti dua kali kehilangan kualitas.
- **Hanya mengganti container?** Gunakan stream copy. [Dokumentasi FFmpeg](https://ffmpeg.org/ffmpeg.html) menyatakan bahwa cara ini menyalin paket tanpa men-decode atau meng-encode-nya, sehingga tidak ada penurunan kualitas dan juga hampir tidak ada penghematan ukuran.

```bash
ffmpeg -i in.mov -c copy out.mp4
```

Perintah ini gagal jika container tujuan tidak bisa menampung codec di berkas Anda. Di antara alat browser kami sendiri tidak ada kompresor video: [Image Compressor](/id/apps/image-compressor/) hanya untuk gambar. Untuk video, panduan ini memakai FFmpeg di komputer.

## Tiga cara memperkecil berkas

| Pendekatan | Yang Anda kendalikan | Cocok bila | Kelemahan |
| --- | --- | --- | --- |
| Kualitas konstan (CRF) | Tingkat kualitas | Anda ingin hasilnya terlihat bagus | Ukuran akhir tidak diketahui di muka |
| Target bitrate | Perkiraan ukuran | Ada batas unggah yang ketat | Adegan sulit bisa terlihat lebih buruk |
| Resolusi lebih rendah | Jumlah piksel | Penonton memakai layar kecil | Detail halus dan teks kecil menjadi korban |

[Dokumentasi codec FFmpeg](https://ffmpeg.org/ffmpeg-codecs.html) menjelaskan bahwa `crf` mengatur kualitas untuk mode kualitas konstan, sedangkan `preset` dan `tune` mengatur preset dan penyetelan encoding. Preset yang lebih lambat menghabiskan lebih banyak waktu komputasi untuk mengompres. Jangan berasumsi seberapa besar penghematannya pada rekaman Anda: coba dua preset pada sampel yang sama.

## Perintahnya, opsi demi opsi

- `-c:v libx264` meng-encode H.264, pilihan yang didukung luas. [Halaman unggah YouTube](https://support.google.com/youtube/answer/1722171) merekomendasikan H.264 dalam MP4 dengan chroma 4:2:0, serta frame rate yang sama dengan rekaman.
- `-crf 20` adalah kenop kualitasnya.
- `-preset slow` menukar waktu dengan efisiensi.
- `-pix_fmt yuv420p` menghasilkan video 4:2:0.
- `-c:a copy` membiarkan audio persis seperti semula. Jika MP4 tidak bisa menampung codec audio Anda, gunakan `-c:a aac -b:a 192k`.
- `-movflags +faststart` memindahkan indeks ke awal berkas setelah encoding, sebagaimana dijelaskan [dokumentasi format](https://ffmpeg.org/ffmpeg-formats.html). Halaman YouTube juga memintanya.

Jangan menambahkan `-r` untuk mengubah frame rate kecuali memang itu yang Anda maksud.

## Uji dulu pada sampel pendek

Meng-encode video panjang hanya untuk mengetahui hasilnya jelek itu membuang waktu. Potong bagian 20 detik yang berisi materi paling sulit: gerakan cepat, area gelap, grain, dedaunan, konfeti, atau teks kecil.

```bash
ffmpeg -ss 60 -t 20 -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy sample20.mp4
```

Ulangi dengan beberapa angka, misalnya 18, 23, dan 28. Lalu tonton layar penuh, pada kecepatan normal, di layar yang dipakai audiens Anda. Jeda pada frame yang sama di masing-masing hasil. Ambil angka tertinggi yang hasilnya tidak bisa Anda bedakan dari aslinya.

## Apa yang terjadi saat kami menjalankannya

Kami membuat dua video sintetis 720p berdurasi 4 detik dengan FFmpeg 8.1.2: pola uji yang bersih, dan pola yang sama dengan tambahan grain acak. Simpan ini sebagai `c.sh` di folder kosong lalu jalankan `bash c.sh`. Skrip ini menimpa `clean.mp4`, `grainy.mp4`, dan `out.mp4`.

```bash
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -c:v libx264 -crf 10 -pix_fmt yuv420p clean.mp4
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -vf noise=alls=8:allf=t:all_seed=1 -c:v libx264 -crf 10 -pix_fmt yuv420p grainy.mp4
for src in clean grainy; do
  echo "$src source $(wc -c < $src.mp4)"
  for crf in 18 23 28; do
    ffmpeg -y -v error -i $src.mp4 -c:v libx264 -preset medium -crf $crf -pix_fmt yuv420p out.mp4
    ssim=$(ffmpeg -hide_banner -i out.mp4 -i $src.mp4 -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*')
    echo "$src crf=$crf bytes=$(wc -c < out.mp4) $ssim"
  done
done
```

Hasil cetak dari proses kami:

```text
clean source  3833059
clean crf=18 bytes= 2425385 All:0.998361
clean crf=23 bytes= 1568226 All:0.995498
clean crf=28 bytes=  762342 All:0.986832
grainy source  55343269
grainy crf=18 bytes= 24285740 All:0.937554
grainy crf=23 bytes= 3177509 All:0.796510
grainy crf=28 bytes=  831083 All:0.784016
```

Ukuran dalam byte. SSIM membandingkan keluaran dengan sumbernya; 1 berarti identik menurut ukuran tersebut. Angka Anda bisa berbeda pada build atau mesin lain.

Ada tiga hal yang bisa dipetik. Pertama, CRF yang sama menghasilkan ukuran yang sangat berbeda: pada 18, berkas bergrain kira-kira sepuluh kali berkas bersih. Kedua, berkas bergrain menyusut tajam antara 18 dan 23, dan SSIM-nya turun banyak pada langkah yang sama: sebagian besar yang dibuang adalah grain. Ketiga, ini rekaman buatan dengan noise buatan. Ia menunjukkan perilaku, bukan angka yang akan Anda peroleh.

SSIM adalah angka penyaringan, bukan vonis. Ia tidak tahu apa yang dipedulikan penonton Anda. FFmpeg juga punya [filter libvmaf](https://ffmpeg.org/ffmpeg-filters.html) untuk ukuran VMAF, jika build Anda menyertakannya; kami tidak memakainya di sini.

## Bila ada batas ukuran yang ketat

Jika formulir atau chat menolak berkas di atas ukuran tertentu, hitung mundur: ukuran dibagi durasi memberi total bitrate. Kurangi audio, dan sisanya untuk video. Skrip ini hanya memakai pustaka standar.

```python
def video_kbps(target_mb, seconds, audio_kbps=128, margin=0.03):
    """Video bitrate (kbit/s) that fits target_mb (1 MB = 1,000,000 bytes)."""
    if seconds <= 0:
        raise ValueError("duration must be positive")
    total = target_mb * 8000 * (1 - margin) / seconds
    video = total - audio_kbps
    if video <= 0:
        raise ValueError("audio alone does not fit")
    return int(video)

def size_mb(video, audio, seconds):
    return (video + audio) * seconds / 8000

def bits_per_pixel(kbps, width, height, fps):
    return kbps * 1000 / (width * height * fps)

if __name__ == "__main__":
    for minutes in (1, 5, 20):
        v = video_kbps(100, minutes * 60)
        bpp = bits_per_pixel(v, 1920, 1080, 30)
        print(f"{minutes:>2} min in 100 MB: video {v} kbit/s, "
              f"{bpp:.3f} bits per pixel at 1080p30")

    assert video_kbps(100, 60) == 12805
    assert size_mb(video_kbps(100, 300), 128, 300) <= 100
    assert abs(size_mb(8000, 0, 10) - 10) < 1e-9
    try:
        video_kbps(1, 3600)
    except ValueError:
        pass
    else:
        raise AssertionError("should not fit")
```

Jalankan `python3 budget.py`. Keluaran kami:

```text
 1 min in 100 MB: video 12805 kbit/s, 0.206 bits per pixel at 1080p30
 5 min in 100 MB: video 2458 kbit/s, 0.040 bits per pixel at 1080p30
20 min in 100 MB: video 518 kbit/s, 0.008 bits per pixel at 1080p30
```

100 MB hanyalah contoh; gunakan batas yang sebenarnya, dan periksa apakah satu megabyte dihitung 1.000.000 atau 1.048.576 byte. Skrip menyisakan margin 3% untuk overhead container, yang merupakan asumsi kami. Saat bit per piksel menurun, bersiaplah melihat kerusakan yang kasatmata dan pertimbangkan resolusi lebih rendah.

Lalu encode dalam dua pass, ganti 2458 dengan angka Anda (sintaks macOS dan Linux; di Windows tulis `NUL` sebagai ganti `/dev/null`):

```bash
ffmpeg -y -i in.mp4 -c:v libx264 -b:v 2458k -pass 1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -i in.mp4 -c:v libx264 -b:v 2458k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4
```

Periksa ukuran sebenarnya setelahnya; encoder membidik rata-rata dan tidak menjanjikannya.

Untuk sekaligus mengurangi resolusi, tambahkan `-vf "scale=-2:720"` pada kedua pass. Nilai `-2` mempertahankan rasio aspek dengan lebar genap.

## Kesalahan umum

- Berkali-kali mengompres ulang hasil ekspor yang sudah terkompresi. Kembalilah ke berkas asli.
- Menimpa berkas sumber.
- Menjalankan perintah ini pada rekaman HDR tanpa memeriksa. Perintah ini menulis video 8-bit dan tidak melakukan tone mapping HDR ke SDR, sehingga warna bisa terlihat salah. Uji sampel dulu.
- Menilai dari pratinjau seukuran ponsel padahal penonton memakai TV.
- Menaikkan bitrate dari sumber yang buruk dan berharap detailnya kembali.
- Mengompres sebelum mengedit. Edit dulu, kompres paling akhir.

Jika masalahnya ada pada suara, kompresi tidak akan memperbaikinya. Lihat [menghilangkan noise latar](@guide:denoise-audio) dan [menormalkan volume](@guide:audio-loudness). Untuk pembingkaian, lihat [video horizontal ke vertikal](@guide:vertical-video), dan untuk takarir, [membuat subtitle SRT](@guide:srt-subtitles). Panduan [tools AI video gratis](@guide:free-ai-video-tools), [AI untuk kreator YouTube](@guide:ai-for-youtube-creators), dan [checklist alur kerja gratis](@res:free-workflow) membahas sisa prosesnya.

## Lebih dalam

**Mengapa grain itu mahal.** Encoder video menghemat ruang dengan memakai ulang hal yang mirip antar-frame dan di dalam frame. Grain acak berbeda pada setiap frame, jadi hampir tidak ada yang bisa dipakai ulang. Denoise sebelum encoding menghasilkan berkas lebih kecil tetapi mengubah gambar, dan itu keputusan kreatif.

**Membandingkan secara adil.** Jalankan SSIM hanya pada berkas dengan resolusi dan penyelarasan frame yang sama. Jika keluaran Anda perkecil, perbesar kembali sebelum membandingkan, dan sebutkan bahwa Anda melakukannya.

**Codec yang lebih baru.** FFmpeg Anda mungkin menyertakan encoder H.265 atau AV1. Angka CRF-nya tidak bisa dipertukarkan dengan angka H.264, dan Anda sebaiknya memastikan video bisa diputar di perangkat tujuan. Kami tidak mengujinya di sini.

**Batas pengujian.** Empat detik, konten sintetis, satu preset, dan satu mesin. Kami tidak melakukan uji tonton formal.

## Pertanyaan yang sering diajukan

### Bisakah video dikompres tanpa kehilangan sama sekali?

Jarang dengan penghematan yang berarti. Stream copy tidak menghilangkan apa pun tetapi nyaris tidak mengubah ukuran. Encode ulang lossy menghemat ruang dan menghilangkan sesuatu.

### CRF berapa yang sebaiknya saya pakai?

Angka tertinggi yang masih terlihat sama menurut Anda pada sampel Anda sendiri. Rekaman terlalu beragam untuk satu jawaban.

### Mengapa berkas saya malah membesar?

Sumbernya mungkin sudah lebih terkompresi daripada yang diminta setelan Anda. Pertahankan sumbernya, atau coba CRF yang lebih tinggi.

### Apakah `-c:a copy` memengaruhi kualitas?

Tidak. Paket audio diteruskan tanpa diubah.

### Bolehkah memakai kompresor online gratis?

Boleh saja, tetapi Anda mengunggah berkas ke pihak lain. Baca dulu ketentuan privasinya. FFmpeg bekerja di komputer Anda sendiri.
