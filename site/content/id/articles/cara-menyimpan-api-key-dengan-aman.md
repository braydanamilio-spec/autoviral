---
id: api-key-safety
title: Cara Menyimpan API Key dengan Aman dan Menangani Kebocoran
description: Simpan API key dengan aman: variabel lingkungan, file .env, pemeriksaan Git, rotasi, dan penanganan kebocoran, plus pemindai Python yang bisa dijalankan.
order: 211
category: workflows
tags: API key|keamanan AI
tagkeys: api-keys|ai-security
flow: Jauhkan key dari kode>Abaikan .env>Pindai file dan riwayat>Batasi key>Rotasi atau cabut
glance: Key bocor=cabut dulu|.gitignore=hanya file yang belum dilacak|Berbagi=nama, jangan pernah nilainya
anchors: cara menyimpan API key|API key bocor|file env git|rotasi API key
sources: OWASP Secrets Management Cheat Sheet|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub: removing sensitive data|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub: about secret scanning|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub: about push protection|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git: gitignore|https://git-scm.com/docs/gitignore;;Git: git log|https://git-scm.com/docs/git-log;;Python: os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help: API key safety|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code: permissions|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: Pemula
value: Pemindai tanpa pustaka tambahan yang tidak pernah mencetak nilai yang cocok, urutan perintah Git yang sudah diuji untuk .env yang terlacak, dan panduan langkah saat bocor.
format: incident-runbook
opening: situation
date: 2027-01-29
publish_at: 2027-01-29T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Anda hampir mendorong (push) sebuah proyek, lalu melihat sebuah API key tertulis di dalam kode. Untuk menyimpan API key dengan aman, **jauhkan dari kode sumber, baca dari lingkungan atau pengelola rahasia (secrets manager), jangan pernah meng-commit file yang menyimpannya, dan beri setiap key wewenang sesedikit mungkin**. Jika sebuah key sudah masuk ke commit, obrolan, atau tangkapan layar, cabut dulu. Bersih-bersih menyusul kemudian.

API key bekerja seperti kata sandi untuk program. Siapa pun yang memegangnya bisa bertindak atas nama Anda, sebatas izin key tersebut. Itu bisa berarti tagihan di akun Anda atau akses ke data Anda.

## Pilih tempat menyimpan key

| Tempat | Wajar untuk | Kelemahan utama |
| --- | --- | --- |
| Diketik di kode sumber | Tidak ada | Ikut terbawa di setiap salinan dan commit |
| Variabel lingkungan | Skrip lokal, layanan sederhana | Terlihat oleh proses dan proses turunannya |
| File `.env` yang diabaikan Git | Komputer satu pengembang | File teks biasa di disk |
| Pengelola rahasia | Tim dan produksi | Penyiapan lebih banyak dan punya aturan akses sendiri |

Variabel lingkungan lebih baik daripada menulis langsung di kode, tetapi bukan brankas. [Lembar contekan OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) memperingatkan bahwa isinya bisa terekspos lewat daftar proses, proses turunan, log, dan crash dump. Untuk produksi, sebaiknya gunakan pengelola rahasia khusus.

## Gunakan variabel lingkungan

Di bash atau zsh, perintah ini membaca key tanpa menampilkannya dan tanpa menaruh nilainya di riwayat perintah:

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

Tempel key setelah baris pertama, lalu tekan Enter. Variabel itu bertahan selama sesi shell tersebut. Di PowerShell, `$env:DEMO_API_KEY = "YOUR_KEY_HERE"` melakukan hal yang sama, tetapi riwayat Anda mungkin menyimpan baris itu.

Di Python, baca nilainya dan berhenti lebih awal jika tidak ada:

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

Python menangkap `os.environ` saat interpreter mulai berjalan, sebagaimana dijelaskan [dokumentasi os](https://docs.python.org/3/library/os.html). Variabel yang Anda setel belakangan di jendela lain tidak akan muncul di program yang sudah berjalan.

Jangan mencetak key untuk memeriksanya. Cetak apakah key itu ada.

## Gunakan file .env tanpa meng-commit-nya

File `.env` adalah daftar baris `NAME=value`. Pustaka standar Python tidak memuatnya untuk Anda. Di shell POSIX, Anda bisa memuat file sederhana seperti ini:

```bash
set -a
. ./.env
set +a
```

Shell menjalankan file itu sebagai kode, jadi muat hanya file yang Anda tulis sendiri atau sudah Anda periksa seluruhnya. Beri tanda kutip pada nilai yang mengandung spasi atau simbol shell.

Lalu lindungi file itu sebelum commit pertama:

```text
# .gitignore
.env
.env.*
!.env.example
```

Commit hanya sebuah `.env.example` berisi nama dan nilai palsu, misalnya `DEMO_API_KEY=YOUR_KEY_HERE`. Rekan tim tahu variabel apa yang mereka perlukan, dan tidak ada rahasia yang ikut terkirim.

### Jebakannya: file yang sudah dilacak Git

[Dokumentasi gitignore](https://git-scm.com/docs/gitignore) menyatakan bahwa file yang sudah dilacak tidak terpengaruh. Menambahkan `.env` ke `.gitignore` setelahnya tidak mengubah apa pun. Periksa dan perbaiki seperti ini:

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

Kami menjalankannya di repositori percobaan dengan key palsu. Pemeriksaan pertama tidak mencetak apa pun, karena file tersebut dilacak. Setelah `git rm --cached`, pemeriksaan kedua mencetak aturan yang cocok. Log masih menampilkan commit lama. **Menghapus file dari pelacakan tidak menghapusnya dari riwayat.** Commit penghapusan itu, dan anggap setiap key dalam riwayat tersebut sudah bocor jika repositori pernah dibagikan. Beri tahu rekan tim lebih dulu: saat mereka menarik (pull) commit itu, Git bisa menghapus salinan `.env` milik mereka, jadi mereka sebaiknya membuat cadangan.

## Pindai file Anda sebelum push

Skrip ini hanya memakai pustaka standar. Ia mencari bentuk key yang umum dan melaporkan file, baris, serta jenisnya. Ia tidak pernah mencetak teks yang cocok. Simpan di luar proyek Anda sebagai `keyscan.py`.

```python
import os, re, sys, tempfile

# Rough shapes only. Add the prefixes your own providers use.
PATTERNS = [
    ("prefixed key", re.compile(r"\b(?:sk|pk|ghp|rk)[-_][A-Za-z0-9_-]{16,}")),
    ("assigned secret", re.compile(
        r"(?i)(?:api[_-]?key|secret|token|password)\w*[\"']?\s*[=:]\s*[\"']?(?!YOUR|<|\$|os\.)[A-Za-z0-9_\-]{12,}")),
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

def scan_text(text):
    """Return (line number, kind). The matched value is never returned."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                hits.append((number, kind))
                break
    return hits

def scan_folder(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if name == ".env" or name.startswith(".env."):
                if name != ".env.example":
                    continue  # real secrets belong here; keep it out of Git instead
            path = os.path.join(folder, name)
            if not os.path.isfile(path) or os.path.getsize(path) > 1_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, kind in scan_text(f.read()):
                    yield os.path.relpath(path, root), number, kind

def env_is_ignored(root):
    """Simple check of the top .gitignore; `git check-ignore -v .env` is the real test."""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8") as f:
            lines = {line.strip() for line in f}
    except FileNotFoundError:
        return False
    ignore = {".env", "/.env", ".env*", "*.env"}  # ".env.*" alone does not match ".env"
    undo = {"!.env", "!/.env", "!.env*", "!*.env"}
    return bool(lines & ignore) and not lines & undo

def require_key(name, env=None):
    env = os.environ if env is None else env
    value = env.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} first. It is not in this process's environment.")
    return value

def selftest():
    fake = "sk-FAKE-not-a-real-key-000000"  # obviously fake, for testing only
    with tempfile.TemporaryDirectory() as root:
        def write(name, text):
            with open(os.path.join(root, name), "w", encoding="utf-8") as f:
                f.write(text)
        write("app.py", f'import os\nAPI_KEY = "{fake}"\n')
        write("safe.py", 'import os\nAPI_KEY = os.environ["DEMO_API_KEY"]\n')
        write(".env", f"DEMO_API_KEY={fake}\n")
        write(".env.example", "DEMO_API_KEY=YOUR_KEY_HERE\n")
        found = list(scan_folder(root))
        assert found == [("app.py", 2, "prefixed key")], found
        assert fake not in str(found)
        assert not env_is_ignored(root)
        write(".gitignore", ".env\n")
        assert env_is_ignored(root)
        for path, number, kind in found:
            print(f"{path}:{number}: {kind}")
    assert require_key("DEMO_API_KEY", {"DEMO_API_KEY": fake}) == fake
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            sys.exit("Give a folder to scan.")
        results = list(scan_folder(root))
        for path, number, kind in results:
            print(f"{path}:{number}: {kind}")
        if not env_is_ignored(root):
            print("note: no simple .env rule in the top .gitignore")
        print(f"{len(results)} line(s) to review")
        sys.exit(1 if results else 0)
```

Jalankan tanpa argumen untuk mengujinya pada file sementara dengan key yang jelas-jelas palsu:

```bash
python3 keyscan.py
```

Ini keluaran dari uji kami:

```text
app.py:2: prefixed key
self-test passed
```

Lalu arahkan ke sebuah proyek:

```bash
python3 keyscan.py path/to/project
```

Kode keluar 1 berarti ada baris yang perlu ditinjau. Perkirakan akan ada alarm palsu maupun yang terlewat. Skrip ini hanya mengenal beberapa bentuk, melewati file besar, dan sengaja melewati file `.env` asli. Ia membaca folder kerja, bukan riwayat Git. Jika skrip disimpan di dalam folder yang dipindai, ia akan menandai key uji palsunya sendiri.

Untuk mencari string tertentu di riwayat, Git menyediakan `-S`, yang menemukan commit yang mengubah jumlah kemunculan string tersebut:

```bash
git log --all --oneline -S"sk-FAKE"
```

Cari awalan pendek yang bukan rahasia. Mengetik key asli secara utuh ke dalam perintah akan menyimpannya di riwayat shell Anda.

## Jika key bocor, ikuti urutan ini

- **Cabut atau rotasi** di dasbor penyedia. [Panduan GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) menempatkan langkah ini sebelum pembersihan riwayat apa pun.
- **Buat key baru** dengan hanya izin yang Anda perlukan, lalu perbarui tempat-tempat yang memakainya.
- **Periksa pemakaian dan log** untuk permintaan yang tidak Anda buat. Hubungi penyedia jika menemukannya.
- **Hapus rahasia** dari file saat ini, log, tiket, dan pesan obrolan.
- **Putuskan soal riwayat.** Menulis ulang riwayat itu mengganggu dan bersifat opsional setelah key lama mati.
- **Pasang pengaman** agar jalur yang sama tidak bisa bocor lagi.

Untuk menulis ulang riwayat, GitHub mendokumentasikan alat terpisah `git-filter-repo`. Baca seluruh halamannya sebelum menjalankannya. Hash commit berubah, dan klon lama bisa mendorong data itu kembali. Salinan juga bisa bertahan di fork, klon, dan tampilan cache. Karena itu, menghapus file atau commit tidak pernah bisa menggantikan pencabutan key.

## Rencanakan rotasi sebelum dibutuhkan

Rotasi berarti mengganti key secara sengaja. Rutinitas yang tenang seperti ini: buat key baru, pasang, pastikan permintaan berhasil, lalu cabut yang lama. Jika Anda curiga ada kebocoran, lewati masa tumpang tindih dan cabut segera, meskipun ada yang rusak.

Catat untuk setiap key: namanya, layanan mana yang memakainya, siapa pemiliknya, dan di mana disimpan. Jangan pernah mencatat nilainya. Lalu pilih tanggal peninjauan yang sesuai dengan risikonya. OWASP menyarankan frekuensi rotasi disesuaikan dengan hak akses dan tingkat paparan key.

## Lebih dalam

**Persempit dampak kerusakan.** Pakai satu key per proyek dan per orang. Tetapkan batas pengeluaran jika penyedia menawarkannya, dan periksa apakah batas itu memblokir permintaan atau hanya mengirim peringatan. [Saran OpenAI](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) juga mencakup tanggal kedaluwarsa dan daftar IP yang diizinkan.

**Jauhkan key dari sisi klien.** Apa pun yang dikirim ke peramban atau aplikasi seluler bisa diekstrak. Tempatkan server Anda sendiri di antara aplikasi dan penyedia.

**Biarkan platform ikut mengawasi.** GitHub menyatakan [secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) mencakup seluruh riwayat repositori publik tanpa biaya. [Push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) dapat memblokir push yang berisi jenis rahasia yang didukung. Fitur ini tidak mengenali semua rahasia, dan pemblokirannya bisa dilewati.

**Waspadai alat AI.** Asisten pemrograman bisa membaca file di proyek Anda. Di [Claude Code](@guide:claude-code), aturan deny dapat memblokir pembacaan `.env`; lihat juga [setup CLAUDE.md di proyek](@guide:claude-md-project-setup) dan [lembar contekan Claude Code](@res:claude-code). Aturan itu membatasi pembacaan oleh alat tersebut, bukan oleh setiap program yang Anda izinkan berjalan. Untuk server alat, halaman kami tentang [error konfigurasi MCP](@guide:mcp-config-errors) menunjukkan cara berbagi konfigurasi tanpa membagikan nilainya. Konten yang dibaca agen bisa membawa instruksi jahat, jadi baca juga tentang [prompt injection](@guide:prompt-injection).

## Kapan saran ini tidak berlaku

Halaman ini cocok untuk perorangan dan tim kecil. Organisasi besar atau yang diatur regulasi biasanya punya aturan wajib soal penyimpanan rahasia, rotasi, dan pelaporan insiden. Ikuti aturan itu, dan segera beri tahu tim keamanan Anda tentang kebocoran. Pemindai kami adalah alat belajar, bukan pengganti pemindai yang dipelihara secara aktif. Untuk kebiasaan yang lebih luas, lihat [cara menggunakan AI dengan aman](@guide:safety) dan [daftar periksa penggunaan AI yang aman](@res:safety).

## Pertanyaan yang sering diajukan

### Apakah repositori privat tempat yang aman untuk key?

Tidak. Kolaborator, integrasi, dan klon lokal semuanya mendapat salinan. Repositori juga bisa menjadi publik di kemudian hari.

### Saya langsung menghapus commit-nya. Apakah masih perlu rotasi?

Ya. Anda tidak bisa tahu siapa yang menyalinnya di sela waktu itu. Pencabutan adalah langkah yang membuat salinan tersebut tak berguna.

### Apakah mengenkripsi file .env sudah cukup?

Itu membantu jika disk hilang atau folder dibagikan. Program tetap memerlukan nilai aslinya, dan kunci dekripsinya juga butuh tempat yang aman.

### Bolehkah saya mengirim key ke rekan lewat obrolan?

Hindari. Beri setiap orang key sendiri, atau bagikan lewat pengelola rahasia yang mencatat akses.

### Apa yang sebaiknya ditampilkan log?

Nama variabel dan apakah variabel itu ada. Jangan pernah nilainya, dan berhati-hatilah dengan header permintaan lengkap.
