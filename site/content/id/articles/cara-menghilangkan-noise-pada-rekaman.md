---
id: denoise-audio
title: Cara Menghilangkan Noise Latar dari Rekaman, Gratis
seo_title: Hilangkan Noise Latar dari Rekaman, Gratis
description: Hilangkan desis, dengung, dan noise ruangan gratis dengan Audacity atau FFmpeg, ukur perubahannya, dan kenali noise yang tak bisa dibersihkan.
order: 217
category: workflows
tags: pengurangan noise|audio|FFmpeg
tagkeys: noise-reduction|audio|ffmpeg
flow: Simpan yang asli>Kenali noisenya>Ambil sampel>Kurangi perlahan>Dengarkan>Ekspor
glance: Biaya=gratis|Alat=Audacity atau FFmpeg|Waspadai=suara berair dan kosong
anchors: menghilangkan noise pada audio|pengurangan noise gratis|ffmpeg afftdn|noise profile audacity
sources: FFmpeg filters: afftdn, arnndn, anlmdn, highpass|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Noise Reduction|https://manual.audacityteam.org/man/noise_reduction.html;;MDN: noiseSuppression constraint|https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
related: audio-loudness, srt-subtitles, sharpen-photo, ai-meeting-notes, free-ai-video-tools, compress-video
level: Pemula
value: Tabel gejala, hasil uji afftdn terukur yang menunjukkan pentingnya pengaturan noise floor, dan pengukur noise floor berbasis stdlib.
format: troubleshooting
opening: definition-contrast
date: 2027-02-08
publish_at: 2027-02-08T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Pengurangan noise menurunkan suara tak diinginkan yang berada **di belakang** suara yang Anda inginkan; ini tidak sama dengan memperbaiki suara yang terdistorsi, clipping, atau jauh dari mikrofon. Untuk menghilangkan noise yang stabil secara gratis: di Audacity, pilih bagian yang hanya berisi noise, ambil profilnya, lalu terapkan Noise Reduction ke seluruh track; atau jalankan filter `afftdn` dari FFmpeg. Mulailah dengan lembut, dengarkan, dan simpan berkas aslinya.

## Kenali dulu jenis noisenya

| Yang Anda dengar | Jenis | Yang bisa dicoba | Hasil realistis |
| --- | --- | --- | --- |
| Desis atau kipas yang konstan | Stabil, broadband | Audacity Noise Reduction atau `afftdn` | Sering kali jelas lebih baik |
| Gemuruh rendah, benturan meja lewat dudukan | Frekuensi rendah | Filter high-pass | Membantu gemuruh di bawah suara |
| Dengung listrik atau siulan | Nada sempit | Notch filter dulu | Tergantung harmoniknya |
| Lalu lintas, kerumunan, keyboard, klik | Berubah-ubah | Edit manual, atau rekam ulang | Buruk dengan metode profil |
| Ruangan bergema | Reverberasi | Mendekat, redam ruangannya | Pengurangan noise bukan alatnya |
| Distorsi berderak | Clipping | Turunkan level masukan dan rekam ulang | Bukan masalah noise |

[Manual Audacity](https://manual.audacityteam.org/man/noise_reduction.html) menyatakan efeknya tidak cocok untuk klik, pop, atau noise tak teratur seperti lalu lintas atau penonton. Manual itu juga memperingatkan bahwa hasilnya bisa mengecewakan bila noise keras atau berubah-ubah, atau bila ucapan tidak jauh lebih keras daripada noisenya.

## Jalur 1: Audacity

Mengikuti manual (kami tidak menjalankan Audacity untuk panduan ini):

1. Buka salinan rekaman Anda.
2. Pilih bagian yang **hanya berisi noise**, misalnya jeda sebelum Anda bicara. Manual meminta minimal 2.048 sampel; lebih panjang lebih baik.
3. Buka **Effect > Noise Removal and Repair > Noise Reduction** dan tekan **Get Noise Profile**.
4. Pilih audio yang akan dibersihkan lalu buka efeknya lagi.
5. Sesuaikan, **Preview**, lalu terapkan.
6. Ekspor sebagai berkas baru.

Manual mencantumkan tiga kontrol: noise reduction dalam dB, sensitivity, dan frequency smoothing. Disarankan memakai nilai terendah yang memberi hasil yang dapat diterima. Opsi **Residue** memutar apa yang akan dibuang. Jika Anda mendengar kata-kata di dalamnya, berarti Anda memotong suara ucapan.

## Jalur 2: FFmpeg

Untuk rekaman atau berkas video:

```bash
ffmpeg -i in.mp4 -c:v copy -af "highpass=f=80,afftdn=nr=12:nf=-40" -c:a aac -b:a 192k -ar 48000 out.mp4
```

`-c:v copy` membiarkan gambar tidak tersentuh, karena [stream copy](https://ffmpeg.org/ffmpeg.html) tidak men-decode atau meng-encode-nya. Untuk berkas audio, gunakan `ffmpeg -i in.wav -af "afftdn=nr=12:nf=-40" out.wav`.

[Dokumentasi filter](https://ffmpeg.org/ffmpeg-filters.html) memberikan ini untuk `afftdn`:

- `nr`: besar pengurangan dalam dB, bawaan 12, dari 0,01 sampai 97.
- `nf`: perkiraan noise floor, bawaan -50, dari -80 sampai -20.
- `tn`: melacak noise floor yang berubah, bawaan nonaktif.
- `om`: mode keluaran; `om=n` hanya mengeluarkan noise yang dibuang, berguna sebagai pemeriksaan dengar.

Filter `highpass` membuang konten di bawah frekuensi cutoff. Nilai bawaan yang terdokumentasi adalah 3.000 Hz, yang akan merusak ucapan, jadi selalu atur `f` sendiri. Nilai 80 Hz yang dipakai di sini adalah titik awal hati-hati dari kami; dengarkan suara yang berat.

FFmpeg juga punya `anlmdn`, untuk noise broadband dengan metode non-local means, dan `arnndn`, denoiser ucapan berbasis jaringan saraf. `arnndn` membutuhkan berkas model yang harus Anda sediakan sendiri; pakai hanya yang berasal dari sumber tepercaya. Kami tidak menguji keduanya.

## Apa yang terjadi saat kami menjalankannya

Kami membuat berkas sintetis dengan FFmpeg 8.1.2: dua detik white noise saja, lalu nada 300 Hz dengan noise yang sama. Nada itu mewakili suara manusia; ia bukan ucapan. Simpan ini sebagai `n.sh` di folder kosong lalu jalankan `bash n.sh`.

```bash
ffmpeg -y -v error -f lavfi -i sine=frequency=300:sample_rate=48000:duration=8 -f lavfi -i anoisesrc=color=white:amplitude=0.02:seed=7:sample_rate=48000:duration=8 -filter_complex "[0]volume=0:enable='lt(t,2)'[s];[s][1]amix=inputs=2:normalize=0" -c:a pcm_s16le noisy.wav
rms() { ffmpeg -hide_banner -i "$1" -af "atrim=$2:$3,astats=measure_perchannel=none:measure_overall=RMS_level" -f null - 2>&1 | grep -o 'RMS level dB: .*' | awk '{print $4}'; }
for f in highpass=f=80 afftdn=nr=12 afftdn=nr=12:nf=-40 afftdn=nr=24:nf=-40; do
  ffmpeg -y -v error -i noisy.wav -af "$f" -c:a pcm_s16le out.wav
  echo "$f noise=$(rms out.wav 0.5 1.5) tone=$(rms out.wav 4 6)"
done
echo "before noise=$(rms noisy.wav 0.5 1.5) tone=$(rms noisy.wav 4 6)"
```

Keluaran dari proses kami:

```text
highpass=f=80 noise=-38.767793 tone=-21.026134
afftdn=nr=12 noise=-39.819677 tone=-21.019050
afftdn=nr=12:nf=-40 noise=-47.397804 tone=-21.064975
afftdn=nr=24:nf=-40 noise=-50.580902 tone=-21.069955
before noise=-38.740530 tone=-21.002609
```

Nilainya adalah level RMS dalam dBFS; semakin negatif semakin pelan.

| Pengaturan | Bagian noise saja menjadi lebih pelan | Bagian nada berubah |
| --- | --- | --- |
| High-pass pada 80 Hz | hampir tidak ada | hampir tidak ada |
| `afftdn`, floor bawaan | sekitar 1 dB | hampir tidak ada |
| `nf=-40`, `nr=12` | sekitar 9 dB | di bawah 0,1 dB |
| `nf=-40`, `nr=24` | sekitar 12 dB | di bawah 0,1 dB |

Pelajarannya: dengan floor bawaan -50, filter nyaris tidak berbuat apa-apa, karena noise kami berada di sekitar -39. Memberi tahu letak floor ternyata jauh lebih penting daripada hal lain. Selain itu, menggandakan `nr` tidak menggandakan manfaatnya. Nada murni jauh lebih mudah dipertahankan daripada suara manusia, jadi ini tidak mengatakan apa pun tentang seberapa alami ucapan akan terdengar.

## Ukur noise floor Anda sendiri

Skrip pustaka standar ini mencari setengah detik paling pelan dan paling keras dari berkas WAV 16-bit lalu menyarankan nilai awal `nf`.

```python
import array, math, random, wave

def read_mono(path):
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2:
            raise ValueError("need 16-bit PCM WAV")
        n, rate = w.getnchannels(), w.getframerate()
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [v / 32768 for v in data[::n]], rate   # first channel only

def db(block):
    power = sum(v * v for v in block) / len(block)
    return 10 * math.log10(power) if power else -120.0

def report(samples, rate, window=0.5):
    """Quietest and loudest window levels in dBFS."""
    size = int(rate * window)
    levels = sorted(db(samples[i:i + size])
                    for i in range(0, len(samples) - size + 1, size))
    if not levels:
        raise ValueError("recording shorter than one window")
    return levels[0], levels[-1]

def suggest_nf(floor):
    """Starting noise_floor for afftdn, kept inside its -80..-20 range."""
    return max(-80, min(-20, round(floor)))

if __name__ == "__main__":
    random.seed(1)
    rate = 8000
    hiss = [random.gauss(0, 0.01) for _ in range(rate * 4)]
    voice = [0.2 * math.sin(2 * math.pi * 300 * i / rate) if i >= rate * 2 else 0.0
             for i in range(rate * 4)]
    mix = [a + b for a, b in zip(hiss, voice)]
    floor, loud = report(mix, rate)
    print(f"floor {floor:.1f} dBFS, loudest {loud:.1f} dBFS, "
          f"gap {loud - floor:.1f} dB, try nf={suggest_nf(floor)}")

    assert abs(floor - (-40)) < 0.5
    assert abs(loud - (-17)) < 0.5
    assert suggest_nf(-100) == -80 and suggest_nf(-3) == -20
    assert db([0.0] * 10) == -120.0
```

Jalankan `python3 floor.py`. Skrip membuat sinyal ujinya sendiri dan mencetak:

```text
floor -40.1 dBFS, loudest -17.0 dBFS, gap 23.2 dB, try nf=-40
```

Untuk rekaman Anda, konversikan dengan `ffmpeg -i in.mp4 -vn -ac 1 -c:a pcm_s16le a.wav`, lalu jalankan:

```bash
python3 -c "from floor import *; f, l = report(*read_mono('a.wav')); print(f, l, suggest_nf(f))"
```

Skrip mengasumsikan berkas Anda punya minimal setengah detik tanpa ucapan. Jika tidak, "floor" itu sebenarnya ucapan pelan dan sarannya terlalu tinggi. Berkas dengan keheningan digital akan melaporkan floor yang rendah secara tidak realistis. Anggap angkanya sebagai tebakan pertama.

## Dengarkan seperti kritikus

Gunakan headphone dan bandingkan sepuluh detik yang sama sebelum dan sesudah. Tanda Anda sudah berlebihan:

- suara terdengar berair atau metalik;
- ujung kata atau konsonan lembut hilang;
- latar belakang naik-turun di antara kata-kata;
- keheningannya begitu mati sehingga sambungan potongan menjadi kentara.

Jika Anda mendengar hal ini, turunkan pengurangannya. Sedikit desis yang stabil biasanya lebih nyaman didengar daripada suara yang rusak. Itu preferensi editorial kami.

## Cegah untuk lain kali

Dekatkan mikrofon ke mulut, matikan kipas bila aman, tutup jendela, tambahkan perabot empuk, dan rekam beberapa detik suara ruangan di awal. Saat merekam dengan mikrofon di [Screen Recorder](/id/apps/screen-recorder/) kami, alat itu meminta browser melakukan pembatalan gema dan peredaman noise. Ini hanya permintaan: [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression) menyatakan nilai `true` biasa adalah preferensi, dan dukungannya terbatas. Fitur itu tidak membersihkan berkas yang sudah Anda miliki, dan tak satu pun alat browser kami melakukannya.

## Letak pengurangan noise dalam urutan kerja

Bersihkan noise dulu, baru atur level, karena menaikkan volume rekaman juga menaikkan noisenya. Lihat [menormalkan volume](@guide:audio-loudness). Setelah itu [buat subtitle](@guide:srt-subtitles), dan baru di akhir [kompres videonya](@guide:compress-video). Untuk panggilan, lihat [AI untuk notulen rapat](@guide:ai-meeting-notes); untuk perangkat yang lebih luas, [alat AI video gratis](@guide:free-ai-video-tools) dan [Checklist alur kerja gratis](@res:free-workflow). [Video Checker](/id/apps/video-checker/) bisa mengukur volume hasilnya, meski tidak mengukur noise.

## Lebih dalam

**Mengapa sampel noise membantu.** Metode profil memperkirakan seperti apa noise di berbagai frekuensi, lalu menurunkan bagian yang menyerupainya. Ketika suara dan noise berbagi frekuensi, menurunkan yang satu memengaruhi yang lain.

**Pengambilan sampel di dalam FFmpeg.** `afftdn` punya perintah `sample_noise` untuk memulai dan menghentikan pembelajaran profil dari masukan; dokumentasi menunjukkannya bersama `asendcmd`. Kami tidak memakainya di sini.

**Stereo.** Jika tiap kanal punya noise berbeda, periksa keduanya. Skrip hanya membaca kanal pertama.

## Pertanyaan yang sering diajukan

### Bisakah noise dihilangkan sepenuhnya?

Biasanya tidak tanpa merusak suara yang ingin Anda pertahankan. Targetkan agar tidak mengganggu.

### Perlukah denoise sebelum transkripsi?

Coba keduanya dan bandingkan teksnya. Kami belum mengukur apakah itu membantu.

### Bisakah saya menghilangkan musik di belakang suara?

Itu pemisahan sumber (source separation), tugas yang berbeda dari metode di sini.

### Apakah ini menurunkan kualitas video?

Tidak jika memakai `-c:v copy`. Audionya di-encode ulang, jadi simpan berkas asli Anda.

### Amankah mengunggah rekaman ke pembersih online?

Periksa siapa yang memprosesnya dan apa yang mereka simpan, dan mintalah persetujuan orang yang direkam. Dua jalur di atas berjalan di komputer Anda.
