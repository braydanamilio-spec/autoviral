---
id: audio-loudness
title: Volume Audio Video (LUFS) dan Cara Menormalkannya Gratis
seo_title: Normalisasi Volume Audio Video (LUFS) Gratis
description: Arti LUFS, target mana yang benar-benar dipublikasikan, serta cara mengukur dan menormalkan suara video Anda secara gratis dengan FFmpeg atau Audacity.
order: 212
category: workflows
tags: LUFS|audio|video
tagkeys: loudness|audio|video
flow: Ukur>Pilih target>Periksa puncak>Normalkan>Ukur lagi
glance: Biaya=alat gratis|Satuan=LUFS (integrated)|Awasi=true peak dan sample rate
anchors: normalisasi volume audio|apa itu LUFS|ffmpeg loudnorm dua tahap|suara video terlalu pelan
sources: ITU-R BS.1770 recommendation|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: audio requirements|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: loudness normalization|https://support.spotify.com/us/artists/article/loudness-normalization/;;FFmpeg filters: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: Pemula
value: Pengukur loudness dan perencana gain tanpa pustaka tambahan yang sudah diuji, plus proses FFmpeg dua tahap yang kami ukur, termasuk kasus saat ia diam-diam mengganti mode atau sample rate.
format: experiment
opening: number-from-a-source
date: 2027-02-01
publish_at: 2027-02-01T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Spotify menyatakan memutar lagu pada [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/); Apple menyarankan podcaster menjaga [sekitar -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements). Untuk menormalkan video Anda sendiri secara gratis: ukur integrated loudness-nya, pilih target yang benar-benar dipublikasikan oleh tujuan unggahan Anda, jalankan filter `loudnorm` FFmpeg dua kali (atau Loudness Normalization di Audacity), biarkan gambarnya tidak tersentuh, lalu ukur lagi hasilnya.

## LUFS dalam bahasa sederhana

LUFS berarti "loudness units relative to full scale" (satuan kenyaringan relatif terhadap skala penuh). Ini angka untuk seberapa nyaring sebuah program **terdengar** secara keseluruhan, bukan seberapa tinggi bentuk gelombangnya. Semua nilainya negatif pada file normal, dan makin dekat ke nol makin nyaring: -14 lebih nyaring daripada -23. LKFS adalah satuan yang sama dengan nama lain.

Pengukurannya didefinisikan dalam [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770); versi yang berstatus berlaku saat kami memeriksa adalah BS.1770-5. Singkatnya, sinyal difilter agar menyerupai cara kita mendengar, dirata-ratakan dalam blok-blok pendek, dan blok yang sangat pelan diabaikan agar jeda tidak menarik angkanya turun.

Tiga angka mudah tertukar:

- **Integrated loudness (LUFS):** seluruh file dalam satu nilai. Inilah yang dimaksud oleh target.
- **True peak (dBTP):** level tertinggi dari gelombang yang direkonstruksi, termasuk yang terjadi di antara sampel.
- **Sample peak (dBFS):** sampel tersimpan yang tertinggi. Nilainya bisa lebih rendah daripada true peak.

## Target mana yang sebaiknya dipakai?

Gunakan angka yang dipublikasikan oleh pihak penerima file. Berikut yang bisa kami konfirmasi di halaman resmi pada 2026-12-05:

| Diterbitkan oleh | Berlaku untuk | Loudness | Puncak |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | Program siaran | -23,0 LUFS | -1 dBTP dalam produksi |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | Audio podcast | sekitar -16 LKFS, ±1 dB | true peak tidak di atas -1 dB FS |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | Master musik dan pemutaran | -14 LUFS | true peak di bawah -1 dB; -2 jika lebih nyaring dari -14 |

**Bagaimana dengan YouTube, TikTok, atau Reels?** Kami tidak memberi angka. [Halaman encoding unggahan YouTube](https://support.google.com/youtube/answer/1722171) yang kami periksa mencantumkan codec audio, kanal, sample rate, dan bitrate, tetapi tidak mencantumkan target loudness. Angka yang berulang di blog untuk platform-platform ini bukan sesuatu yang bisa kami verifikasi. Jika klien atau platform memberi Anda target tertulis, pakai itu. Jika tidak ada, pilih satu nilai, pakai untuk semua video Anda, dan dengarkan berdampingan dengan video yang Anda anggap nyaman. Itu gaya internal, bukan aturan.

## Ukur sebelum mengubah apa pun

Cara tercepat tidak memerlukan instalasi. [Video Checker](/id/apps/video-checker/) kami membaca file video atau audio di browser Anda, tanpa mengunggahnya, dan menampilkan integrated loudness serta sample peak. Kenali batasnya:

- ia hanya mengukur; tidak mengubah file Anda;
- kotak target dimulai di -14 sebagai acuan umum, bukan aturan, jadi ketik target Anda sendiri;
- ia melaporkan **sample peak**, bukan true peak;
- ia hanya mengukur audio hingga 15 menit dan 500 MB, setelah browser melakukan resampling ke 48 kHz.

Jika FFmpeg sudah terpasang, perintah ini mencetak angka yang dibutuhkan untuk langkah berikutnya dan tidak menulis file:

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

Di sini -16 hanya contoh target. Ganti dengan target Anda. Di akhir log Anda mendapat `input_i`, `input_tp`, `input_lra`, `input_thresh`, dan `target_offset`.

## Normalkan dengan FFmpeg dalam dua tahap

[Dokumentasi loudnorm](https://ffmpeg.org/ffmpeg-filters.html) menjelaskan pemakaian satu tahap dan dua tahap. Untuk file yang sudah jadi, pakai dua: masukkan kembali nilai hasil pengukuran.

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

Gunakan angka hasil pengukuran **Anda**, bukan angka ini. `-c:v copy` [menyalin aliran video](https://ffmpeg.org/ffmpeg.html) tanpa encoding ulang, sehingga hanya suaranya yang diproses. `TP=-1.5` menyisakan ruang sedikit lebih besar daripada -1; margin itu pilihan kami. Jika Anda mengetiknya di zsh dengan variabel shell, tulis `${VAR}` di dalam tanda kutip, karena `$VAR:l` punya arti khusus di sana.

### Apa yang terjadi saat kami menjalankannya

Kami membuat video uji 40 detik dengan nada sintetis 997 Hz yang levelnya berubah setiap 10 detik, dan memakai FFmpeg 8.1.2. Perintah ini membuatnya, jadi Anda bisa mengulang ujinya:

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

Ini nada, bukan ucapan, jadi anggap hasilnya sebagai peragaan perilaku. Kami mengukur setiap file dengan perintah pengukuran di atas (`input_i` dan `input_tp`) dan menjalankan tahap kedua sekali per target, hanya mengubah `I=`. Versi FFmpeg lain mungkin memberi angka yang sedikit berbeda.

| Proses | Mode yang dilaporkan | Loudness setelah diukur ulang | True peak setelah diukur ulang |
| --- | --- | --- | --- |
| Sebelum | tidak ada | -21,57 LUFS | -17,88 dBTP |
| Target -16 | Linear | -15,97 LUFS | -12,31 dBTP |
| Target -5 (sengaja ekstrem) | Dynamic | -5,24 LUFS | -1,50 dBTP |

Dua pelajaran. Pertama, baca baris "Normalization Type". Dokumentasi menyatakan mode linear memerlukan keempat nilai hasil pengukuran, target loudness range yang tidak lebih rendah daripada milik sumber, dan gain yang tidak mendorong true peak melewati batas Anda; jika tidak, ia kembali ke mode **dynamic**, yang mengubah level seiring waktu. Kedua, mode dynamic tidak tepat mencapai target ekstrem: keluarannya terukur -5,24 LUFS untuk target -5, dengan true peak di batas -1,5. Selalu ukur file keluaran.

Kami juga menjalankan satu tahap pada -16 tanpa `-ar 48000`: audio keluarannya menjadi **96.000 Hz**. Dokumentasi menjelaskan bahwa mode dynamic melakukan upsampling ke 192 kHz untuk mendeteksi true peak dan meminta Anda menetapkan sample rate keluaran secara eksplisit.

## Normalkan dengan Audacity sebagai alternatif

Jika Anda lebih suka tombol dan bekerja dengan file audio, [manual Audacity](https://manual.audacityteam.org/man/loudness_normalization.html) menempatkannya di **Effect > Volume and Compression > Loudness Normalization**. Pilih perceived loudness dan ketik target Anda; nilai bawaannya -23 LUFS. Perhatikan opsi "dual mono": opsi ini aktif secara bawaan dan mengubah cara trek mono diukur, sehingga pengukur lain bisa berbeda sekitar 3 LU. Kami tidak menjalankan Audacity untuk panduan ini; paragraf ini mengikuti manualnya. Masukkan kembali audio hasil ekspor ke video Anda dengan editor Anda.

## Periksa hitungannya dengan Python

Skrip ini hanya memerlukan pustaka standar dan tidak memerlukan FFmpeg. Ia menerapkan pengukuran 48 kHz, lalu bertanya: jika saya sekadar menaikkan volume sampai target, apakah puncaknya masih muat?

```python
import array, json, math, wave

RATE = 48000
# ITU-R BS.1770 K-weighting for 48 kHz: (b0, b1, b2, a1, a2)
SHELF = (1.53512485958697, -2.69169618940638, 1.19839281085285,
         -1.69065929318241, 0.73248077421585)
HIGHPASS = (1.0, -2.0, 1.0, -1.99004745483398, 0.99007225036621)

def biquad(x, c):
    b0, b1, b2, a1, a2 = c
    x1 = x2 = y1 = y2 = 0.0
    out = []
    for v in x:
        y = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, y
        out.append(y)
    return out

def lk(power):
    return -0.691 + 10 * math.log10(power)

def lufs(channels):
    """Integrated loudness of 1 or 2 channels of floats at 48 kHz."""
    weighted = [biquad(biquad(c, SHELF), HIGHPASS) for c in channels]
    block, hop = int(0.4 * RATE), int(0.1 * RATE)
    powers = []
    for i in range(0, len(channels[0]) - block + 1, hop):
        p = sum(sum(v * v for v in c[i:i + block]) / block for c in weighted)
        if p > 0 and lk(p) > -70:          # absolute gate
            powers.append(p)
    if not powers:
        return None
    gate = lk(sum(powers) / len(powers)) - 10   # relative gate
    kept = [p for p in powers if lk(p) > gate]
    return lk(sum(kept) / len(kept))

def peak_db(channels):
    """Sample peak in dBFS (not true peak)."""
    top = max(abs(v) for c in channels for v in c)
    return 20 * math.log10(top) if top else float("-inf")  # pure silence

def plan(measured, peak, target, ceiling):
    """Plain gain needed, and whether peaks stay under the ceiling."""
    gain = target - measured
    return gain, peak + gain, peak + gain <= ceiling

def read_wav(path):
    with wave.open(path, "rb") as w:
        n = w.getnchannels()
        if w.getframerate() != RATE or w.getsampwidth() != 2 or n > 2:
            raise ValueError("need 48 kHz, 16-bit, mono or stereo WAV")
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [[v / 32768 for v in data[c::n]] for c in range(n)]

def tone(seconds, amp, freq=997):
    return [amp * math.sin(2 * math.pi * freq * i / RATE)
            for i in range(int(seconds * RATE))]

if __name__ == "__main__":
    quiet = tone(4, 0.05)
    clicky = list(quiet)
    clicky[1000] = 0.9                      # one loud click
    for name, ch in (("quiet tone", [quiet]), ("same + click", [clicky])):
        i, p = lufs([ch[0], ch[0]]), peak_db(ch)
        gain, new_peak, ok = plan(i, p, target=-16, ceiling=-1)
        print(f"{name}: {i:.1f} LUFS, peak {p:.1f} dBFS, gain {gain:+.1f} dB,"
              f" new peak {new_peak:.1f} dBFS, {'ok' if ok else 'TOO HIGH'}")

    assert abs(lufs([tone(4, 1.0)]) + 3.01) < 0.05
    a = lufs([quiet])
    assert abs(lufs([[v * 2 for v in quiet]]) - a - 6.02) < 0.05
    assert abs(lufs([quiet, quiet]) - a - 3.01) < 0.05
    assert abs(lufs([quiet + [0.0] * RATE * 4]) - a) < 0.2   # silence is gated
```

Simpan sebagai `loudness.py` dan jalankan `python3 loudness.py`. Uji kami mencetak:

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

Kedua sinyal sama nyaringnya, tetapi salah satunya tidak bisa sekadar dinaikkan: satu klik saja sudah berada dekat skala penuh. Gain adalah pengurangan (target dikurangi hasil ukur), dan setiap puncak bergeser sebesar nilai yang sama. Jika tidak muat, Anda harus memperbaiki klik itu, membatasi puncak, atau menerima target yang lebih rendah.

Untuk mengukur file Anda sendiri, ekspor WAV 48 kHz 16-bit (`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`), lalu panggil `lufs(read_wav("a.wav"))`. Pada file uji di atas, skrip ini menghasilkan -21,44 LUFS dan filter `ebur128` FFmpeg melaporkan -21,4 untuk file AAC asli. File senyap membuat `lufs` mengembalikan `None`. Python murni lambat pada file panjang.

## Perbaiki masalah yang tidak bisa diatasi normalisasi

- **Musik menenggelamkan suara bicara.** Satu nilai gain menggeser keduanya bersamaan. Turunkan musik di editor Anda lebih dulu.
- **Satu pembicara jauh lebih pelan.** Sesuaikan bagian atau trek itu sebelum menormalkan keseluruhan.
- **Derau ikut naik.** Menaikkan rekaman yang pelan menaikkan desisnya sebesar nilai yang sama.
- **Rekaman terpotong (clipping).** Distorsi yang sudah ada di file akan tetap ada.

## Di mana alat kami yang lain berperan

[Script to Video Studio](/id/apps/script-to-video-studio/) meratakan narasi AI yang dihasilkannya berdasarkan **RMS** (target -16 dBFS, puncak dijaga pada atau di bawah -1 dBFS). RMS bukan LUFS, jadi ukur video hasil ekspor jika Anda punya persyaratan loudness. [Vertical Clipper](/id/apps/vertical-clipper/) tidak punya pengatur volume; atur dulu level sumber Anda, lalu lihat [mengubah video horizontal menjadi vertikal](@guide:vertical-video).

Untuk sisa alur kerjanya, baca [alat AI video gratis](@guide:free-ai-video-tools), [AI untuk kreator YouTube](@guide:ai-for-youtube-creators), [membuat subtitle SRT](@guide:srt-subtitles), dan [daftar periksa alur kerja AI gratis](@res:free-workflow) kami. Jika suara AI menjadi bagian video Anda, lihat [pengungkapan konten AI kami](@page:ai) untuk cara kami memberi label pada konten kami sendiri.

## Lebih dalam

**Gating.** Pengukur memakai blok 400 ms dengan tumpang tindih 75%. Blok pada atau di bawah -70 LKFS dibuang, lalu blok yang lebih dari 10 LU di bawah rata-rata sisanya. Itu sebabnya pemeriksaan terakhir di skrip, yang menambahkan keheningan, hampir tidak menggeser hasil.

**Kanal.** Sinyal mono yang sama pada dua kanal terukur sekitar 3 LU lebih tinggi daripada pada satu kanal. Tentukan mana yang Anda ukur sebelum membandingkan alat.

**Loudness range.** LRA menggambarkan seberapa besar loudness bervariasi. Dalam uji kami, nada konstan dengan LRA terukur 0,00 tetap berada di mode dynamic bahkan pada target -16, dengan semua nilai ukur diberikan dan `linear=true`. Kami membuatnya dengan `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav`. Jika Anda melihat hal itu, jangan berasumsi mode linear: baca ringkasannya.

**Normalisasi saat pemutaran bukan normalisasi Anda.** Spotify menyatakan menerapkan gain saat pemutaran dan mungkin membatasi seberapa jauh ia menaikkan lagu pelan karena headroom. Layanan lain bisa berperilaku berbeda, dan kami tidak membuat klaim tentang layanan yang belum kami periksa.

**Batas skrip.** Ia menangani satu atau dua kanal, hanya koefisien 48 kHz, hanya sample peak, dan belum disertifikasi terhadap sinyal uji resmi di luar assertion yang ditampilkan.

## Pertanyaan yang sering diajukan

### Apakah lebih nyaring selalu lebih baik?

Tidak. Jika sebuah layanan menurunkan file yang nyaring, kenyaringan ekstra tidak memberi keuntungan apa pun dan limiting yang berat bisa mengorbankan kualitas.

### Apakah normalisasi puncak sama saja?

Tidak. Normalisasi puncak menskalakan ke puncak tertinggi. Dua file dengan puncak sama bisa terdengar sangat berbeda kenyaringannya.

### Apakah normalisasi menurunkan kualitas video?

Dengan `-c:v copy` videonya tidak di-encode ulang. Audionya di-encode ulang ke AAC dalam perintah kami, jadi simpan file asli Anda.

### Bisakah saya melakukannya di ponsel?

Anda bisa mengukur dengan Video Checker di browser seluler jika ia dapat mendekode file Anda. Cara FFmpeg di atas ditujukan untuk komputer.

### Mengapa dua pengukur berbeda hasilnya?

Periksa file mana yang dibaca masing-masing, true peak versus sample peak, resampling, dan penanganan mono.
