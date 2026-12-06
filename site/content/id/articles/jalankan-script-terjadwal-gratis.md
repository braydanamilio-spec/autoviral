---
id: schedule-scripts
title: Menjalankan Script Terjadwal Gratis: Sebuah Runbook
seo_title: Menjalankan Script Terjadwal Gratis: Sebuah Runbook
description: Jadwalkan script dengan cron, launchd, Task Scheduler, atau GitHub Actions, tambahkan log dan heartbeat, lalu ikuti runbook saat job diam-diam berhenti.
order: 232
category: workflows
tags: tugas cron|penjadwalan tugas|pembuatan skrip
tagkeys: cron|task-scheduling|scripting
flow: Jalankan manual>Bungkus dengan log dan lock>Pilih penjadwal>Uji sekarang>Pantau heartbeat
glance: Biaya=Gratis di komputer sendiri|Risiko utama=Gagal tanpa suara|Cek dulu=Apakah mesinnya menyala
anchors: menjalankan script terjadwal|cron job untuk pemula|jadwalkan script Python|launchd vs cron
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: Pemula
value: Pembungkus job berbasis pustaka standar yang bisa dijalankan, dengan lock, log, dan pemeriksaan kedaluwarsa, plus runbook per gejala untuk job yang tidak berjalan.
format: incident-runbook
opening: question
date: 2027-02-26
publish_at: 2027-02-26T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Bagaimana menjalankan script setiap pagi tanpa membayar server? Pakai penjadwal yang sudah ada di sistem Anda: **cron** di Linux, **launchd** di Mac, **Task Scheduler** di Windows. Jika komputer Anda sering mati, workflow GitHub Actions terjadwal adalah alternatif gratis yang patut dilihat. Dalam semua kasus, panggil script dengan path lengkap, tulis log, dan catat kapan terakhir berhasil agar Anda tahu saat ia berhenti.

Kami menjalankan pembungkus Python di bawah. Potongan cron, launchd, Task Scheduler, dan GitHub Actions mengikuti dokumentasi dan halaman manual yang ditautkan, tetapi tidak kami jalankan sebagai job terjadwal, jadi ujilah masing-masing di sistem Anda sendiri.

Halaman ini adalah runbook. Pertama, siapkan job sehingga kegagalan terlihat. Lalu, saat ada yang salah, bergeraklah dari gejala ke penyebab.

## Pilih tempat job berjalan

| Opsi | Cocok untuk | Kelemahan utama |
| --- | --- | --- |
| cron | Mesin Linux yang terus menyala | Jadwal yang terlewat saat tidur dilompati |
| launchd | macOS | Berkas property list lebih panjang |
| Task Scheduler | Windows | Pengaturan akun dan logon berpengaruh |
| GitHub Actions | Job yang tidak butuh berkas lokal | Eksekusi bisa terlambat atau dibatalkan |

Jika job membaca berkas di laptop Anda, biarkan di laptop. Jika hanya memanggil layanan web publik, runner yang di-hosting bisa dipakai. Untuk alur yang menghubungkan aplikasi tanpa kode, baca cara kerja otomatisasi AI sebelum menulis script sama sekali. Perencana otomatisasi pertama membantu Anda mencatat pemicu, langkah, dan rencana kegagalan.

## Sebelum menjadwalkan: buat job aman berjalan tanpa pengawasan

Penjadwal menjalankan script Anda tanpa ada yang menonton. Periksa poin-poin ini dulu:

- Bisa dijalankan dari folder mana pun, karena path dibangun dari lokasinya sendiri.
- Tidak pernah menunggu input keyboard.
- Keluar dengan kode bukan nol saat gagal.
- Tidak merugikan jika berjalan dua kali pada hari yang sama.
- Membaca rahasia dari tempat terlindung, bukan dari baris perintah. Lihat [cara menyimpan API key dengan aman](@guide:api-key-safety).

Pembungkus di bawah menangani bagian yang sering dilewati orang. Ia mengambil lock sehingga dua salinan tidak bisa tumpang tindih. Ia menulis log dengan rotasi, sehingga berkas tidak membesar selamanya. Ia mencatat keberhasilan terakhir, dan bisa memberi tahu Anda saat catatan itu sudah terlalu lama. Simpan sebagai `job.py` lalu jalankan `python3 job.py`. Ia hanya memakai pustaka standar dan tidak butuh jaringan.

```python
import logging
import os
import tempfile
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path


def make_logger(folder):
    log = logging.getLogger(str(folder))
    log.setLevel(logging.INFO)
    handler = RotatingFileHandler(folder / "job.log", maxBytes=200_000, backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(handler)
    return log


def run_job(task, folder, stale_lock_after=3600):
    """Return 0 on success, 1 on failure, 2 if another copy is running."""
    folder = Path(folder)
    log = make_logger(folder)
    lock = folder / "job.lock"
    if lock.exists() and time.time() - lock.stat().st_mtime > stale_lock_after:
        log.warning("removing old lock")
        lock.unlink(missing_ok=True)
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        log.warning("skipped: another run holds the lock")
        return 2
    try:
        log.info("start")
        log.info("done: %s", task())
        (folder / "last_success").write_text(str(time.time()))
        return 0
    except Exception:
        log.exception("failed")
        return 1
    finally:
        lock.unlink(missing_ok=True)
        for handler in list(log.handlers):
            handler.close()
            log.removeHandler(handler)


def is_stale(folder, max_age_hours, now=None):
    mark = Path(folder) / "last_success"
    try:
        last = float(mark.read_text())
    except (OSError, ValueError):
        return True
    now = time.time() if now is None else now
    return now - last > max_age_hours * 3600


def broken_task():
    raise RuntimeError("source file is missing")


with tempfile.TemporaryDirectory() as demo:
    print("before first run, stale:", is_stale(demo, 26))
    print("good run exit:", run_job(lambda: "3 files checked", demo))
    print("after success, stale:", is_stale(demo, 26))
    print("two days later, stale:", is_stale(demo, 26, now=time.time() + 48 * 3600))
    print("bad run exit:", run_job(broken_task, demo))
    (Path(demo) / "job.lock").write_text("")
    code = run_job(lambda: "never called", demo)
    print("overlap exit:", code)
    assert code == 2
    assert "source file is missing" in (Path(demo) / "job.log").read_text(encoding="utf-8")
```

Hasil cetaknya:

```text
before first run, stale: True
good run exit: 0
after success, stale: False
two days later, stale: True
bad run exit: 1
overlap exit: 2
```

Untuk pemakaian nyata, ganti blok demo dengan tugas Anda sendiri. Gunakan folder tetap seperti `Path(__file__).resolve().parent`, dan akhiri dengan `raise SystemExit(run_job(my_task, folder))`. Job harian bisa diperiksa dengan batas 26 jam, yang memberi sedikit kelonggaran. [Dokumentasi RotatingFileHandler](https://docs.python.org/3/library/logging.handlers.html) menjelaskan dua pengaturan ukurannya.

## Siapkan cron di Linux

Buka tabel Anda dengan `crontab -e`. Setiap baris berisi lima kolom waktu lalu perintahnya: menit, jam, tanggal, bulan, hari dalam minggu. Baris ini berjalan pukul 06:17 setiap hari:

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

[Manual crontab](https://man7.org/linux/man-pages/man5/crontab.5.html) mencantumkan jebakan yang perlu diketahui. Tanda `%` yang tidak di-escape dalam perintah menjadi baris baru, jadi tulis `\%`. Baris terakhir harus diakhiri baris baru. Jika Anda membatasi tanggal sekaligus hari dalam minggu, job berjalan saat salah satunya cocok. Cron juga mengatur `SHELL` ke `/bin/sh`, bukan ke shell tempat Anda mengetik. Jangan mengandalkan `PATH` terminal Anda: gunakan path lengkap, yang bisa dicari dengan `which python3`.

## Siapkan launchd di Mac

[Panduan Apple (arsip) tentang job berwaktu](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) lebih memilih launchd dan menyebut cron sudah usang (deprecated). Simpan ini sebagai `~/Library/LaunchAgents/local.daily-job.plist`, dengan path Anda sendiri:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0">
<dict>
  <key>Label</key><string>local.daily-job</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/you/jobs/job.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key><integer>6</integer>
    <key>Minute</key><integer>17</integer>
  </dict>
  <key>StandardErrorPath</key><string>/Users/you/jobs/launchd.err</string>
</dict>
</plist>
```

Muat dengan `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist`. Jalankan segera dengan `launchctl kickstart gui/$(id -u)/local.daily-job`. Periksa dengan `launchctl print` dan target yang sama. `launchctl bootout` dengan target itu menghapusnya.

macOS dapat menghalangi job latar belakang membaca folder Desktop, Documents, atau Downloads Anda, jadi simpan script dan berkasnya di tempat lain, misalnya `~/jobs`.

Menurut manual `launchd.plist` di macOS, job kalender yang terlewat saat tidur akan dimulai ketika Mac bangun. Job `StartInterval` melewatkan pemicuan itu. Keduanya tidak berjalan saat Mac dimatikan.

## Siapkan Task Scheduler di Windows

Dari command prompt, ini membuat tugas harian:

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

Ganti path Python dengan yang ditampilkan `where python`. Untuk percobaan pertama, pakai path tanpa spasi agar terhindar dari tanda kutip bersarang. Referensi `schtasks create` di Microsoft Learn mencatat bahwa `schtasks` tidak memverifikasi lokasi berkas atau kata sandi, sehingga tugas bisa dibuat tetapi tetap tidak pernah berfungsi. Pada keluaran `/v`, periksa **Logon Mode**: `Interactive only` (yang diatur oleh `/it`) berarti tugas hanya berjalan selama pengguna itu masuk (logged on). Di laptop, buka juga aplikasi Task Scheduler dan periksa tab **Conditions** milik tugas (pengaturan daya AC) serta tab **Settings** (menjalankan tugas setelah jadwal terlewat), atau eksekusi saat memakai baterai atau saat tidur bisa saja tidak terjadi.

## Gunakan GitHub Actions saat komputer Anda mati

Letakkan berkas workflow di `.github/workflows/`:

```yaml
name: daily-job
on:
  schedule:
    - cron: "17 6 * * *"
  workflow_dispatch:
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: python3 job.py
```

[Dokumentasi event schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) menyatakan waktunya UTC kecuali Anda mengatur zona waktu, dan interval terpendek adalah lima menit. Eksekusi terjadwal hanya memakai branch default. Ia bisa tertunda saat beban tinggi, terutama di awal jam, dan sebagian mungkin dibatalkan. Pada repositori publik, jadwal dinonaktifkan setelah 60 hari tanpa aktivitas.

Soal biaya, [halaman penagihan GitHub](https://docs.github.com/en/billing/concepts/product-billing/github-actions) menyatakan runner standar yang di-hosting gratis untuk repositori publik. Repositori privat pada paket gratis mendapat jatah bulanan terbatas. Periksa halamannya sebelum mengandalkannya. Jangan berharap berkas yang ditulis satu eksekusi masih ada di eksekusi berikutnya, jadi simpan hasil di tempat yang permanen. Baru mengenal repositori? Mulai dari [dasar-dasar Git](@guide:git-for-ai-coding).

## Runbook: job tidak berjalan

Kerjakan berurutan dan berhenti pada jawaban pertama.

1. **Jalankan manual** dengan perintah persis yang dipakai penjadwal. Jika gagal di sini, masalahnya ada pada script.
2. **Lihat log.** Tidak ada baris baru sama sekali berarti script tidak pernah dimulai. Baris "skipped" berarti lock sedang dipegang. Baris "failed" disertai errornya. "start" tanpa "done" maupun "failed" berarti masih berjalan, macet, atau dimatikan paksa.
3. **Periksa mesin.** Apakah menyala dan tidak tidur pada waktu itu?
4. **Periksa jadwal.** Pastikan zona waktu dan kelima kolomnya.
5. **Periksa lingkungan.** Bandingkan path lengkap, folder kerja, akun pengguna, dan izin.
6. **Picu sekarang** dengan perintah run milik penjadwal, lalu baca log lagi.

## Runbook: berjalan tetapi hasilnya salah

| Gejala | Kemungkinan penyebab | Tindakan pertama |
| --- | --- | --- |
| "command not found" | `PATH` pendek di penjadwal | Gunakan path lengkap |
| "file not found" | Folder kerja berbeda | Bangun path dari `__file__` |
| Selalu "skipped" | Lock tertinggal dari proses yang dimatikan | Pastikan tidak ada yang berjalan, hapus lock |
| Hanya berhasil jika manual | Variabel atau izin kurang | Catat pengguna dan nama variabel ke log, jangan pernah nilainya |
| Panggilan web gagal beruntun | Rate limit | Tambahkan [retry dengan backoff](@guide:rate-limit-429) |
| Keluaran ganda | Dua penjadwal memegang job yang sama | Hapus salah satunya |

Setelah setiap perbaikan, picu satu eksekusi dan baca log. Tulis satu baris tentang apa yang rusak dan apa yang Anda ubah.

## Lebih dalam

Berkas heartbeat hanya berguna jika ada yang membacanya. Job terjadwal kedua yang lebih sederhana bisa memanggil `is_stale` dan memberi tahu Anda. Jika keduanya berada di satu komputer, keduanya berhenti saat komputer itu berhenti. Untuk hal penting, letakkan pemeriksaan di mesin atau layanan lain.

Lock di sini sengaja dibuat sederhana. Ia menganggap lock yang lebih tua dari satu jam sudah ditinggalkan, jadi naikkan batas itu jika job Anda bisa berjalan lebih lama. Dua proses juga bisa berebut menghapus lock lama. Jika tumpang tindih akan merusak data, gunakan transaksi database atau lock sistem operasi.

Perubahan waktu musim panas (daylight saving) bisa membuat suatu waktu lokal terjadi dua kali atau tidak sama sekali. Menjadwalkan di luar jam pergantian, atau memakai UTC, menghindari persoalan ini.

## Poin utama

- Jalankan dulu script secara manual dengan perintah persis milik penjadwal.
- Catat awal, hasil, dan keberhasilan terakhir.
- Anggap mesin bisa saja tidur, dan putuskan apakah jadwal yang terlewat itu penting.
- Tinjau setiap script buatan AI sebelum membiarkannya tanpa pengawasan, dengan [rutinitas review kode](@guide:review-ai-code) ini.

## Pertanyaan yang sering diajukan

### Apakah cron job berjalan jika komputer saya tidur?

Cron biasa melewatinya dan menunggu jadwal berikutnya, menurut panduan Apple. Di macOS, job kalender launchd berjalan setelah bangun. Keduanya tidak berjalan saat mesin mati.

### Mana yang lebih baik di Mac, cron atau launchd?

Apple menyarankan launchd. Cron masih cocok untuk percobaan pribadi singkat, tetapi launchd menangani mode tidur lebih baik untuk job kalender.

### Bisakah saya menjadwalkan script Python gratis tanpa server?

Bisa. Gunakan penjadwal komputer Anda sendiri, atau workflow GitHub Actions terjadwal dalam batas yang dijelaskan di atas.

### Bagaimana saya tahu job terjadwal diam-diam berhenti?

Catat waktu setiap keberhasilan dan periksa usianya dari tempat lain. Kotak masuk tanpa pesan error tidak membuktikan job berjalan.

→ [Cara Menyimpan API Key dengan Aman dan Menangani Kebocoran](@guide:api-key-safety) · [Git untuk Coding AI: Checkpoint dan Undo Aman](@guide:git-for-ai-coding) · [Checklist Penggunaan AI yang Aman (siap cetak)](@res:safety)
