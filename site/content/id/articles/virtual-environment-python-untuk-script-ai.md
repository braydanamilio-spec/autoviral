---
id: python-venv
title: Virtual Environment Python untuk Menjalankan Skrip AI
description: Pakai virtual environment Python untuk menjalankan skrip AI tanpa menyentuh Python sistem: pohon keputusan, perintah, dan pemeriksa offline.
order: 230
category: workflows
tags: Coding|Pemula|Python
tagkeys: coding|beginners
flow: Putuskan>Buat venv>Aktifkan>Instal>Simpan daftarnya
glance: Buat=python3 -m venv .venv|Cek=sys.prefix != sys.base_prefix|Jika rusak=hapus dan buat ulang
anchors: virtual environment Python|python venv|externally managed environment|pip install skrip AI
sources: Python: venv, creation of virtual environments|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide: pip and virtual environments|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA: Externally managed environments|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip: pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;pipx documentation|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: Pemula
value: Pohon keputusan untuk memilih venv, pipx, atau tidak keduanya, plus skrip offline yang membuktikan interpreter mana yang terisolasi.
format: decision-tree
opening: mistake
date: 2027-02-24
publish_at: 2027-02-24T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Kesalahan umum adalah menjalankan `pip install` untuk skrip AI langsung ke Python yang sudah dipakai komputer Anda. Solusinya: **beri setiap proyek virtual environment sendiri**. Di folder proyek, buat dengan `python3 -m venv .venv`, aktifkan dengan `source .venv/bin/activate` (Windows: `.venv\Scripts\activate`), lalu instal dengan `python -m pip install`. Jika ada yang rusak, hapus `.venv` dan bangun lagi.

Virtual environment adalah folder dengan tempat sendiri untuk paket yang terpasang. [Dokumentasi venv Python](https://docs.python.org/3/library/venv.html) menyatakan secara bawaan ia terisolasi dari paket instalasi dasar. Jadi satu proyek bisa memakai versi library yang dibutuhkannya tanpa mengubah apa yang dilihat proyek lain.

Ini bukan sandbox keamanan. Skrip di dalamnya tetap bisa membaca file Anda dan memakai jaringan Anda dengan izin Anda. [Tinjau kode buatan AI](@guide:review-ai-code) sebelum menjalankannya.

## Tentukan apa yang Anda butuhkan

Telusuri pertanyaan dari atas dan berhenti pada "ya" pertama.

```text
1. Apakah Anda memasang aplikasi command line yang ingin dipakai di mana saja (bukan library)?
   ya -> pertimbangkan pipx
2. Apakah pip menolak dengan pesan "externally managed"?
   ya -> buat venv, jangan dipaksa
3. Apakah ini eksperimen sekali pakai?
   ya -> venv di folder sementara, hapus sesudahnya
4. Apakah skrip akan mengimpor sesuatu di luar pustaka standar?
   ya -> satu venv per proyek
5. Hanya pustaka standar?
   ya -> venv bersifat opsional
```

| Situasi Anda | Pilihan | Alasan |
| --- | --- | --- |
| Skrip yang memanggil layanan AI lewat library | venv di dalam proyek | Versinya tetap bersama proyek |
| Dua proyek butuh versi berbeda dari satu library | Dua venv | Satu environment menampung satu versi |
| Alat jadi seperti formatter | pipx | Ia membuat satu environment per aplikasi |
| Skrip pendek dengan pustaka standar | Tidak perlu, atau venv | Tidak ada yang perlu diinstal |

[pipx](https://pipx.pypa.io/stable/) ditujukan untuk aplikasi yang Anda jalankan sebagai perintah. Ia bukan pengganti environment proyek tempat kode Anda sendiri mengimpor library.

## Buat dan aktifkan environment

macOS dan Linux:

```bash
cd my-ai-project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

Windows PowerShell:

```powershell
cd my-ai-project
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
```

Di Command Prompt lama, jalankan `.venv\Scripts\activate.bat`. Dengan shell fish, pakai `source .venv/bin/activate.fish`. `requests` hanya contoh paket, dan menginstalnya butuh koneksi jaringan.

Jika PowerShell menolak menjalankan skrip aktivasi, dokumentasi Python mencatat Anda mungkin perlu mengizinkannya untuk pengguna Anda:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Itu mengubah pengaturan keamanan Windows untuk akun Anda. Di komputer kantor, tanyakan dulu kepada pengelolanya, atau lewati aktivasi seperti dijelaskan di bawah.

Setelah selesai, ketik `deactivate`. Lain kali Anda cukup mengaktifkan lagi; tidak perlu membuat atau menginstal ulang.

Menulis `python -m pip` alih-alih `pip` saja adalah kebiasaan yang berguna. Paket dipasang ke interpreter mana pun yang menjadi `python`, jadi cukup satu hal itu yang perlu Anda periksa.

## Lewati aktivasi jika mengganggu

Aktivasi hanyalah kemudahan untuk terminal Anda. Dokumentasi mengatakan Anda bisa memanggil interpreter environment lewat path lengkapnya:

```bash
.venv/bin/python my_script.py
```

Di Windows path-nya `.venv\Scripts\python.exe`. Ini berguna untuk tugas terjadwal dan tugas di editor, tempat tidak ada yang mengetik `activate`. Di editor, pilih interpreter di dalam `.venv` agar tombol Run memakai yang sama dengan terminal Anda.

## Periksa Python mana yang sebenarnya Anda pakai

Kebanyakan kebingungan "module not found" terjadi karena satu interpreter menginstal dan interpreter lain menjalankan. Tes yang terdokumentasi: di dalam virtual environment, `sys.prefix` berbeda dari `sys.base_prefix`.

Program di bawah hanya memakai pustaka standar dan bekerja offline. Ia melaporkan apakah interpreter saat ini berada di venv, membuat venv sementara tanpa pip, mengajukan pertanyaan yang sama ke interpreternya, lalu menghapusnya. Simpan sebagai `venv_check.py`.

```python
import json, os, subprocess, sys, tempfile, venv

PROBE = (
    "import json, sys; print(json.dumps({"
    "'in_venv': sys.prefix != sys.base_prefix, 'prefix': sys.prefix}))"
)

def interpreter(env_dir):
    """Path to the Python inside an environment, without activating it."""
    if os.name == "nt":
        return os.path.join(env_dir, "Scripts", "python.exe")
    return os.path.join(env_dir, "bin", "python")

def probe(python):
    done = subprocess.run([python, "-c", PROBE], capture_output=True, text=True, check=True)
    return json.loads(done.stdout)

def demo():
    print("current interpreter in a venv:", sys.prefix != sys.base_prefix)
    with tempfile.TemporaryDirectory() as tmp:
        env_dir = os.path.join(os.path.realpath(tmp), ".venv")
        venv.EnvBuilder(with_pip=False, symlinks=os.name != "nt").create(env_dir)
        info = probe(interpreter(env_dir))
        assert info["in_venv"]
        assert os.path.samefile(info["prefix"], env_dir)
        with open(os.path.join(env_dir, "pyvenv.cfg"), encoding="utf-8") as f:
            cfg = dict(line.split("=", 1) for line in f if "=" in line)
        cfg = {k.strip(): v.strip() for k, v in cfg.items()}
        print("new environment is a venv:", info["in_venv"])
        print("sees system packages:", cfg["include-system-site-packages"])
    print("temporary environment removed:", not os.path.exists(env_dir))

demo()
```

Jalankan `python3 venv_check.py`. Jika dimulai dari interpreter biasa yang tidak diaktifkan, keluarannya:

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

Baris pertama berbunyi `True` jika Anda menjalankannya di dalam environment. Baris ketiga menunjukkan paket tingkat sistem disembunyikan dari environment baru.

## Simpan dan bangun ulang dependensi Anda

Environment bisa dibuang. Dokumentasi mengatakan jangan memindahkan atau menyalinnya, dan jangan memasukkannya ke Git. Yang Anda simpan adalah daftar paket.

```bash
python -m pip freeze > requirements.txt
# later, or on another computer, inside a new venv
python -m pip install -r requirements.txt
```

[Referensi pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/) mengatakan keluarannya mendaftar paket terpasang dalam format requirements. Disebutkan juga bahwa ini bukan lockfile atau hasil dependency solver. Daftar yang dibuat di satu sistem mungkin perlu diubah di sistem lain.

Mulai Python 3.13, `venv` menulis `.gitignore` di dalam environment untuk Git. Pada versi lebih lama, tambahkan `.venv/` ke file ignore proyek Anda. Lihat [Git untuk coding AI](@guide:git-for-ai-coding) untuk checkpoint.

Skrip AI sering membutuhkan API key. Jangan tulis di dalam kode atau `requirements.txt`, dan jangan simpan di dalam `.venv`. Ikuti [cara menyimpan API key dengan aman](@guide:api-key-safety).

## Saat pip bilang sistemnya externally managed

Sebagian sistem operasi menandai Python-nya sehingga pip tidak akan menginstal ke dalamnya di luar virtual environment. [Spesifikasi packaging](https://packaging.python.org/en/latest/specifications/externally-managed-environments/) menjelaskan bahwa alat lain, biasanya manajer paket sistem, yang memiliki paket-paket itu.

Jangan buru-buru memakai `--break-system-packages`. Spesifikasi memperlakukan penimpaan itu sebagai berisiko dan memperingatkan bahwa mencampur alat bisa merusak sistem operasi dalam kasus terburuk. Buat venv saja. Untuk aplikasi command line, pakai pipx.

Hindari juga `sudo pip install` untuk melewati error izin. Perintah itu menaruh file di tempat yang diharapkan sistem berada di bawah kendalinya.

## Perbaiki masalah umum

| Gejala | Kemungkinan penyebab | Yang dilakukan |
| --- | --- | --- |
| `ModuleNotFoundError` setelah menginstal | Terpasang di interpreter lain | Jalankan pemeriksa, lalu instal ulang dengan `python -m pip` |
| Environment rusak setelah folder diganti nama | Environment tidak bisa dipindah | Hapus `.venv`, buat ulang, instal ulang dari daftar |
| Berhenti berfungsi setelah Python diperbarui | Ia menunjuk Python dasar lama | Buat ulang |
| `python` tidak ditemukan di macOS atau Linux | Perintahnya `python3` | Buat dengan `python3`; setelah aktivasi `python` berfungsi |
| Instalasi gagal saat membangun paket | Versi Python atau alat build | Baca baris error pertama dan persyaratan paket |

Saat meminta bantuan alat AI, berikan error persisnya dan keluaran `python --version`. Hapus dulu key dan path pribadi.

## Sebelum menjalankan skrip dari orang lain

Entah datang dari rekan, tutorial, atau asisten, perlakukan skrip baru dengan urutan ini.

Pertama, baca baris import di bagian atas. Apa pun yang bukan bagian dari pustaka standar harus diinstal, jadi ini memberi tahu apakah Anda perlu environment sama sekali. Perhatikan bahwa nama yang Anda instal bisa berbeda dari nama yang Anda impor. Ambil nama instalasi dari dokumentasi library itu sendiri, bukan dari tebakan.

Kedua, periksa setiap nama paket sebelum menginstal. Nama yang salah ketik atau dikarang mungkin tidak ada, atau mungkin milik orang yang tidak ingin Anda percayai. Virtual environment tidak melindungi Anda dari paket yang berbahaya.

Ketiga, buat environment, instal hanya yang dibutuhkan skrip, dan jalankan pada salinan data Anda. Jika berhasil, simpan daftar paket di samping kode, dengan catatan singkat versi Python yang Anda pakai. Orang berikutnya, termasuk Anda enam bulan lagi, tidak perlu menebak.

## Poin penting

- Satu proyek, satu folder `.venv`, dibuat sebelum instalasi pertama.
- Instal dengan `python -m pip` agar Anda tahu interpreter mana yang menerima paket.
- Simpan `requirements.txt`; anggap `.venv` bisa dibuang.
- Virtual environment memisahkan paket, bukan izin.
- Jangan memaksa instalasi ke Python yang dikelola sistem.

## Lebih dalam

**Dasar isolasinya.** Environment punya file `pyvenv.cfg`. Entri `include-system-site-packages` di dalamnya bernilai `false` kecuali Anda membuatnya dengan `--system-site-packages`.

**pip terbaru sejak awal.** `python3 -m venv --upgrade-deps .venv` memperbarui pip saat membuat environment. Ini butuh koneksi jaringan.

**Langkah berikutnya.** Jika skrip Anda memanggil model di layanan cloud, tambahkan [retry dengan backoff untuk error 429](@guide:rate-limit-429). Jika Anda lebih suka model di mesin sendiri, lihat [menjalankan model offline](@guide:local-llm). Untuk skrip data, coba [membersihkan CSV berantakan](@guide:clean-csv). Jika asisten menulis skrip bersama Anda, mulai dengan [sesi pertama Claude Code yang aman](@guide:claude-code).

## Pertanyaan yang sering diajukan

### Apakah saya butuh virtual environment baru untuk setiap skrip?

Tidak. Pakai satu per proyek. Beberapa skrip yang memakai library yang sama bisa berbagi satu environment.

### Bolehkah saya menghapus folder .venv?

Boleh, jika file milik Anda tidak ada di dalamnya. Simpan kode di luar `.venv` dan simpan daftar paket, lalu buat ulang kapan saja.

### Apakah venv memasang versi Python yang berbeda?

Tidak. Ia dibangun di atas Python yang sudah Anda punya. Untuk versi lain, instal dulu interpreter itu, lalu buat environment dengannya.

### Apakah virtual environment membuat skrip tak dikenal aman dijalankan?

Tidak. Ia hanya memisahkan paket. Skrip dan paket apa pun yang Anda instal berjalan dengan izin pengguna Anda.
