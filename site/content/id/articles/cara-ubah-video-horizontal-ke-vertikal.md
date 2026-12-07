---
id: vertical-video
title: Ubah Video Horizontal Menjadi Vertikal 9:16 Secara Gratis
seo_title: Video Horizontal ke Vertikal 9:16, Gratis
description: Ubah video 16:9 menjadi 9:16 untuk Shorts, Reels, atau TikTok secara gratis: pilih crop, latar blur, atau bilah, lewat browser atau FFmpeg.
order: 213
category: workflows
tags: video vertikal|9:16|Shorts
tagkeys: vertical-video|shorts|video
flow: Pilih pembingkaian>Potong klip>Bingkai ulang>Tambah takarir>Tonton di ponsel
glance: Biaya=gratis|Keluaran umum=1080 x 1920|Konsekuensi=crop menyisakan sekitar sepertiga lebar
anchors: video horizontal ke vertikal|16:9 ke 9:16|membuat Shorts dari video panjang|ffmpeg crop 9:16
sources: YouTube Help: three-minute Shorts|https://support.google.com/youtube/answer/15424877;;YouTube Help: get started with Shorts|https://support.google.com/youtube/answer/10059070;;TikTok Ads: auction in-feed ad specifications|https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads;;Instagram Platform: IG User Media (Reels specifications)|https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media;;FFmpeg filters: crop, scale, pad, overlay, boxblur|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, srt-subtitles, audio-loudness
level: Pemula
value: Tabel keputusan untuk crop, blur, atau tata letak, perintah FFmpeg yang sudah diuji, dan skrip pustaka standar yang menghitung jendela crop serta berapa banyak gambar yang hilang.
format: decision-tree
opening: generic-you-situation
date: 2027-02-05
publish_at: 2027-02-05T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Anda punya video layar lebar yang bagus dan ingin menampilkannya di ponsel, dalam posisi tegak. Cara gratisnya: **crop** ke jendela 9:16 jika subjek tetap berada di satu area, atau **paskan** seluruh gambar di atas latar blur jika bagian tepinya penting. [Vertical Clipper](/id/apps/vertical-clipper/) melakukan keduanya di browser Anda tanpa mengunggah berkas; FFmpeg melakukan keduanya dari command line. Ukuran keluaran yang umum adalah 1080 x 1920.

## Tentukan pembingkaian lebih dulu

Mengubah bentuk layar menjadi tegak bukan sekadar mengubah ukuran. Mempertahankan tinggi penuh frame 16:9 lalu memotongnya menjadi 9:16 hanya menyisakan sekitar 31,6% dari lebarnya. Putuskan apa yang rela Anda korbankan.

| Rekaman Anda | Gunakan | Alasan |
| --- | --- | --- |
| Satu orang, relatif diam | Crop | Wajah memenuhi layar |
| Pembicara yang berpindah di antara dua titik | Crop, dipecah menjadi beberapa klip | Setiap klip punya posisinya sendiri |
| Rekaman layar, slide, grafik | Pas dengan latar blur | Memotong akan menghilangkan kata-kata |
| Dua orang yang berjauhan | Pas, atau klip terpisah per pembicara | Satu jendela sempit tidak bisa memuat keduanya |
| Teks kecil yang harus terbaca | Rekam ulang atau susun ulang secara vertikal | Teks yang menyusut bisa tidak terbaca di ponsel |

Jalur keputusan cepat:

1. Jeda di beberapa momen. Gambar (atau bayangkan) jendela sempit selebar sepertiga lebar frame.
2. Apakah semua yang penting tetap berada di dalam satu posisi jendela? Crop.
3. Apakah muat hanya jika jendela melompat pada waktu tertentu? Pecah video pada waktu-waktu itu.
4. Selain itu, paskan seluruh gambar, dan gunakan ruang kosongnya untuk judul atau takarir.

## Apa kata platform

Diperiksa pada 2026-12-05, dan halaman platform bisa berubah:

- **YouTube:** [halaman bantuan Shorts](https://support.google.com/youtube/answer/15424877) menyatakan bahwa video yang diunggah setelah tanggal yang disebutkan dengan rasio aspek **persegi atau vertikal**, berdurasi hingga **tiga menit**, dikategorikan sebagai Shorts. [Halaman bantuan](https://support.google.com/youtube/answer/10059070) lain menyebut resolusi maksimum Shorts 1080p.
- **Iklan TikTok:** [spesifikasi iklan lelang in-feed](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads) merekomendasikan vertikal 9:16, minimal 540 x 960 untuk iklan non-Spark. Ini spesifikasi periklanan, bukan aturan untuk unggahan biasa.
- **Instagram Reels melalui API:** [referensi publikasi](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media) merekomendasikan 9:16 untuk menghindari pemotongan atau ruang kosong, dengan 23 hingga 60 FPS. Mengunggah lewat aplikasi mungkin mengikuti batasan lain.

Kami tidak menerbitkan angka piksel "zona aman". Tombol dan takarir menutupi bagian layar secara berbeda di tiap aplikasi dan format, jadi pratinjau di ponsel sungguhan.

## Opsi 1: di browser dengan Vertical Clipper

1. Buka [Vertical Clipper](/id/apps/vertical-clipper/) dan pilih berkas video dari perangkat Anda. Tautan ke YouTube atau unggahan media sosial tidak diterima.
2. Atur **Awal (detik)** dan **Akhir (detik)** untuk klip. Awalnya berisi 30 detik pertama; Anda bisa membuat hingga 20 klip.
3. Di bawah **Pembingkaian** pilih **Crop sampai penuh** lalu geser posisi horizontal, posisi vertikal, dan zoom (hingga 4 kali), atau pilih **Gambar utuh dengan latar buram**.
4. Bila perlu, lampirkan berkas SRT atau WebVTT. Waktu cue dihitung dari awal klip, jadi gunakan offset jika berkas Anda disesuaikan dengan video penuh.
5. Pilih ukuran keluaran, 720 x 1280 (bawaan) atau 1080 x 1920, lalu tekan **Ekspor klip ini** atau **Ekspor semua**.
6. Unduh dan tonton setiap berkas.

Ketahui sebelum mulai:

- ekspor berjalan **waktu nyata**: klip satu menit butuh sekitar satu menit, dan tab harus tetap terlihat;
- posisi crop tetap untuk tiap klip; tidak mengikuti wajah;
- video di-encode ulang, sehingga sebagian kualitas hilang;
- hasilnya MP4 atau WebM tergantung browser Anda; pastikan tujuan Anda menerimanya;
- kotak area aman bergaris putus-putus hanyalah panduan kasar dari alat ini, bukan spesifikasi platform, dan tidak ikut diekspor.

## Opsi 2: dengan FFmpeg

Tiga perintah berikut dijalankan pada FFmpeg 8.1.2 dengan video uji sintetis 1920 x 1080, dan masing-masing menghasilkan berkas 1080 x 1920. [Dokumentasi filter](https://ffmpeg.org/ffmpeg-filters.html) menjelaskan setiap filter yang dipakai.

**Crop tengah:**

```bash
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" -c:v libx264 -c:a copy crop.mp4
```

**Seluruh gambar dengan bilah hitam:**

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:v libx264 -c:a copy bars.mp4
```

**Seluruh gambar di atas salinan yang diblur:**

```bash
ffmpeg -i in.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" -c:v libx264 -c:a copy blur.mp4
```

Gambar harus di-encode ulang; `-c:a copy` mempertahankan [stream audio apa adanya](https://ffmpeg.org/ffmpeg.html). Jika format audio Anda tidak bisa masuk MP4, ganti dengan `-c:a aac`. Tambahkan `-ss 60 -t 30` sebelum nama keluaran untuk mengekspor 30 detik mulai dari tanda menit ke-1 (1:00).

## Hitung crop untuk subjek yang tidak di tengah

Jika pembicara berdiri di kiri tengah, berikan posisinya sebagai angka dari 0 (tepi kiri) sampai 1 (tepi kanan). Skrip pustaka standar ini menghitung jendelanya dan mencetak perintahnya. Skrip ini tidak memerlukan FFmpeg untuk dijalankan dan tidak membuka video apa pun.

```python
def even(x):
    return int(x // 2) * 2

def crop_window(sw, sh, centre=0.5, tw=1080, th=1920):
    """Largest 9:16 window; centre = subject position, 0 left .. 1 right."""
    if sw * th >= sh * tw:          # source is wider than the target
        w, h = even(sh * tw / th), even(sh)
    else:
        w, h = even(sw), even(sw * th / tw)
    x = even(min(max(centre * sw - w / 2, 0), sw - w))
    return w, h, x, (sh - h) // 2

def report(sw, sh, centre=0.5):
    w, h, x, y = crop_window(sw, sh, centre)
    kept = 100 * w * h / (sw * sh)
    return w, h, x, y, round(kept, 1), round(1080 / w, 2)

def fitted(sw, sh, tw=1080, th=1920):
    """Size of the whole picture placed inside the vertical frame."""
    k = min(tw / sw, th / sh)
    w, h = even(sw * k), even(sh * k)
    return w, h, round(100 * w * h / (tw * th), 1)

def command(src, sw, sh, centre, out="vertical.mp4"):
    w, h, x, y = crop_window(sw, sh, centre)
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1"
    return ["ffmpeg", "-i", src, "-vf", vf, "-c:v", "libx264",
            "-c:a", "copy", out]

if __name__ == "__main__":
    for sw, sh in ((1280, 720), (1920, 1080), (3840, 2160)):
        w, h, x, y, kept, up = report(sw, sh)
        print(f"{sw}x{sh}: crop {w}x{h} at x={x}, keeps {kept}%, scale x{up}")
    print("fit 1920x1080:", fitted(1920, 1080))
    print(" ".join(command("in.mp4", 1920, 1080, 0.3)))

    assert crop_window(1920, 1080) == (606, 1080, 656, 0)
    assert crop_window(1920, 1080, 0.0)[2] == 0
    assert crop_window(1920, 1080, 1.0)[2] == 1920 - 606
    assert fitted(1920, 1080)[:2] == (1080, 606)
    assert crop_window(1080, 1920)[:2] == (1080, 1920)
```

Simpan sebagai `vertical.py` dan jalankan `python3 vertical.py`. Hasil cetak dari proses kami:

```text
1280x720: crop 404x720 at x=438, keeps 31.6%, scale x2.67
1920x1080: crop 606x1080 at x=656, keeps 31.6%, scale x1.78
3840x2160: crop 1214x2160 at x=1312, keeps 31.6%, scale x0.89
fit 1920x1080: (1080, 606, 31.6)
ffmpeg -i in.mp4 -vf crop=606:1080:272:0,scale=1080:1920,setsar=1 -c:v libx264 -c:a copy vertical.mp4
```

Baca angka-angka itu sebagai peringatan kualitas. Crop dari 720p diperbesar 2,67 kali, dari 1080p 1,78 kali, sedangkan 4K diperkecil. Pembesaran tidak menambah detail. Dengan mode pas, seluruh gambar hanya menempati 31,6% frame vertikal, sehingga teksnya menjadi kecil.

## Jebakan yang perlu diperiksa

- **Subtitle yang sudah tertanam** di sumber bisa terpotong oleh crop. Mulai dari master yang bersih dan tambahkan takarir setelah membingkai ulang. Lihat [cara membuat subtitle SRT](@guide:srt-subtitles).
- **Logo dan lower third** di tepi akan hilang atau terpotong separuh.
- **Gerakan cepat** bisa keluar dari frame. Tonton seluruh klip, bukan hanya thumbnail.
- **Suara** tidak menjadi lebih baik karena pembingkaian ulang. Periksa dengan [panduan volume kami](@guide:audio-loudness).
- **Hak.** Gunakan ulang hanya rekaman dan musik yang Anda miliki atau diizinkan untuk dipakai.

Klip yang bagus juga butuh pembukaan yang masuk akal jika berdiri sendiri. Untuk perencanaan, baca [AI untuk kreator YouTube](@guide:ai-for-youtube-creators), [alat AI video gratis](@guide:free-ai-video-tools), dan [daftar periksa alur kerja AI gratis](@res:free-workflow). Sebelum menerbitkan apa pun dengan suara atau gambar sintetis, lihat cara kami menangani [pengungkapan konten AI](@page:ai).

## Lebih dalam

**Mengapa angka genap.** Skrip membulatkan ukuran dan offset ke bawah menjadi nilai genap, pilihan aman untuk format piksel 4:2:0 yang umum. Akibatnya jendela menjadi 606 piksel, bukan tepat 607,5, sehingga ada sedikit sekali peregangan saat diskalakan ke 1080 x 1920.

**Rasio aspek sampel.** `setsar=1` menandai piksel sebagai persegi, sehingga pemutar tidak meregangkan hasilnya. Dalam uji crop kami, probe melaporkan rasio tampilan 9:16.

**Cara alat browser merekam.** Alat ini memutar berkas Anda, menggambar setiap frame pada canvas, dan merekam canvas tersebut beserta audionya dengan MediaRecorder, dengan nilai yang diminta 8 Mbps untuk 1080p dan 5 Mbps untuk 720p. Browser yang menentukan encoding sebenarnya.

**Subjek bergerak.** Tak satu pun metode di sini melacak wajah. Memecah menjadi beberapa klip adalah pengganti manualnya. Untuk gerakan yang terus-menerus, gunakan editor video dengan keyframe.

**Batas pengujian kami.** Kami memeriksa dimensi keluaran pada rekaman sintetis. Kami tidak membandingkan kualitas gambar, tidak menguji berkas ponsel yang dirotasi atau sumber HDR, dan tidak mengunggah hasilnya ke platform mana pun.

## Pertanyaan yang sering diajukan

### Apakah persegi 1:1 cukup untuk Shorts?

Halaman YouTube menghitung video persegi atau vertikal hingga tiga menit. Persegi tidak memenuhi layar ponsel yang tinggi.

### Sebaiknya ekspor 720 x 1280 atau 1080 x 1920?

Gunakan 1080 x 1920 jika sumber Anda cukup detail dan perangkat Anda bisa merekamnya dengan lancar; jika tidak, coba 720 x 1280.

### Apakah video saya diunggah oleh Vertical Clipper?

Tidak. Video dibaca, diputar, dan direkam di dalam tab browser.

### Bisakah videonya saya putar 90 derajat saja?

Itu membuat penonton melihat semuanya miring. Putar hanya jika rekaman diambil tegak tetapi tersimpan miring.

### Bisakah saya mendapat takarir tanpa mengetik?

[Studio Takarir](/id/apps/subtitle-studio/) bisa membuat draf dari ucapan di browser Anda. Baca dulu sebelum menanamkannya ke video.
