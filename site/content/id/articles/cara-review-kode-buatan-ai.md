---
id: review-ai-code
title: Cara Review Kode Buatan AI Sebelum Percaya
description: Review kode buatan AI dengan urutan tetap: cakupan, tes, dependensi, baris berisiko, lalu jalankan sendiri. Termasuk pemindai diff Python.
order: 221
category: workflows
tags: review kode|Coding
tagkeys: code-review|coding
flow: Cek cakupan>Cek tes>Cek paket>Baca baris>Jalankan
glance: Baca dulu=daftar file yang berubah|Tanda bahaya=tes dihapus|Bukti=Anda menjalankannya
anchors: review kode buatan AI|cara review kode AI|bisakah percaya kode AI|daftar periksa review kode AI
sources: Google: What to look for in a code review|https://google.github.io/eng-practices/review/reviewer/looking-for.html;;GitHub Docs: Review AI-generated code|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;Claude Code: Best practices|https://code.claude.com/docs/en/best-practices;;git-diff|https://git-scm.com/docs/git-diff
related: git-for-ai-coding, claude-code, chatgpt-vs-claude-coding, prompt-injection
level: Menengah
value: Urutan review dengan syarat berhenti dan pemindai Python berpustaka standar yang menunjuk baris diff yang perlu dibaca lebih dulu.
format: checklist
opening: situation
date: 2027-02-11
publish_at: 2027-02-11T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---
Alat AI Anda baru saja mengubah beberapa file dan melaporkan semuanya berjalan. Sebelum memercayainya, **periksa lima hal secara berurutan: cakupan perubahan, tes, dependensi baru, baris berisiko, dan perilakunya saat Anda jalankan sendiri**. Berhenti dan kembalikan begitu ada satu yang gagal. Jangan terima kode yang tidak bisa Anda jelaskan.

Halaman ini tentang menilai sebuah perubahan. Tidak bergantung pada alat mana yang menulisnya. Jika Anda perlu jalur undo dulu, siapkan [checkpoint Git](@guide:git-for-ai-coding).

## Daftar periksa review

- File yang berubah sesuai tugas, tanpa tambahan yang tak bisa dijelaskan.
- Tidak ada tes yang dihapus, dilewati, atau dilemahkan.
- Setiap dependensi baru benar-benar ada, memang yang Anda maksud, dan diperlukan.
- Tidak ada secret, pemeriksaan keamanan yang dimatikan, atau error yang ditelan diam-diam.
- Anda bisa menjelaskan tiap baris yang berubah dengan kata sendiri.
- Anda sudah menjalankan tes dan mencoba fiturnya, termasuk dengan input buruk.

Urutannya disengaja. Pemeriksaan awal cepat dan bisa menolak perubahan sebelum Anda menghabiskan waktu membacanya dengan teliti.

## 1. Cek cakupan

```bash
git status --short
git diff HEAD --stat
```

File yang belum dilacak terlihat di `git status` tetapi tidak ada di `git diff`, sebagaimana tersirat di [manual git diff](https://git-scm.com/docs/git-diff) karena ia hanya membandingkan commit, staging area, dan file terlacak. Jalankan `git add -N .` agar file baru terlihat di diff, dan `git reset -q` setelah selesai membaca. Reset itu membatalkan semua staging dan tidak mengubah file Anda. Jangan dilewati: selama file baru hanya ditandai seperti ini, `git restore --staged --worktree` dan `git reset --hard` menghapusnya, dan `git stash` gagal. Jika alat sudah melakukan commit, pakai `git diff <checkpoint>..HEAD --stat`.

Tanyakan untuk tiap file: mengapa ini perlu berubah? Perbaikan bug yang juga menulis ulang konfigurasi, memformat ulang satu folder, atau mengubah skrip build patut dipertanyakan. Perubahan besar yang campur aduk sulit di-review. Minta bagian yang tak terkait dihapus, atau dipecah menjadi commit terpisah.

## 2. Cek tes sebelum kodenya

Buka perubahan tes lebih dulu. [Panduan GitHub untuk review kode buatan AI](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) secara khusus memperingatkan tes yang dihapus atau dilewati agar build lolos. Waspadai juga nilai harapan yang diubah agar cocok dengan output yang salah, dan mock yang menggantikan hal yang justru sedang diuji.

[Panduan reviewer Google](https://google.github.io/eng-practices/review/reviewer/looking-for.html) menanyakan apakah tes benar-benar akan gagal jika kodenya rusak. Anda bisa mengeceknya langsung: batalkan perbaikannya, pertahankan tes baru, lalu jalankan. Tes yang masih lolos tidak membuktikan apa pun tentang perbaikan itu.

Tes yang lolos hanya menunjukkan bahwa kasus yang diuji lolos. Jika alat yang sama menulis kode dan tesnya, keduanya bisa berbagi salah paham yang sama. Tambahkan minimal satu kasus Anda sendiri, diambil dari kebutuhan, bukan dari kodenya.

## 3. Cek setiap dependensi baru

Lihat `requirements.txt`, `pyproject.toml`, `package.json` atau padanannya, serta baris import baru. Kode hasil generate bisa menyebut paket atau fungsi yang tidak ada. Panduan GitHub juga menyebut slopsquatting, yang disebutnya serangan teoretis memakai paket palsu atau berbahaya. Kekhawatirannya, seseorang menerbitkan paket dengan nama yang cenderung dikarang model.

Sebelum memasang, cari paketnya di registry resmi. Pastikan ejaan, tautan sumber proyek, pemeliharaan, dan lisensinya. Sekadar ada belum cukup, karena paket berbahaya juga ada. Tanyakan apakah pustaka standar atau paket yang sudah Anda pakai bisa melakukannya.

## 4. Pindai, lalu baca baris berisiko

Skrip di bawah membaca diff dan menunjuk baris yang pantas diperhatikan dulu. Ia hanya memakai pustaka standar, berjalan offline, dan tidak mengeksekusi kode Anda.

```python
import re

RULES = [
    ("test-removed", "-", re.compile(r"^\s*(def test_|it\(|test\(|assert\b|expect\()")),
    ("test-skipped", "+", re.compile(r"pytest\.mark\.skip|unittest\.skip|\b(it|test|describe)\.skip\(")),
    ("error-swallowed", "+", re.compile(r"^\s*except\s*((Base)?Exception(\s+as\s+\w+)?\s*)?:|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("tls-off", "+", re.compile(r"verify\s*=\s*False|rejectUnauthorized:\s*false")),
    ("shell-or-eval", "+", re.compile(r"shell\s*=\s*True|\beval\(|\bexec\(")),
    ("possible-secret", "+", re.compile(r"(?i)(api_?key|secret|token|password)\w*\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("new-import", "+", re.compile(r"^\s*(import\s+\w|from\s+[\w.]+\s+import\b)")),
]
DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "package.json")

def scan(diff):
    """Return (rule, file, line_number) for each suspicious line of a unified diff."""
    found, path, old, new, in_hunk = [], "?", 0, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path, in_hunk = line.split(" b/", 1)[-1], False
            if path.rsplit("/", 1)[-1] in DEPENDENCY_FILES:
                found.append(("dependency-file", path, 0))
            continue
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", line)
        if hunk:
            old, new, in_hunk = int(hunk[1]), int(hunk[2]), True
            continue
        if not in_hunk or line.startswith("\\"):
            continue
        sign, text = line[:1], line[1:]
        number = old if sign == "-" else new
        for rule, wanted, pattern in RULES:
            if sign == wanted and pattern.search(text):
                found.append((rule, path, number))
        old += sign != "+"
        new += sign != "-"
    return found

SAMPLE = """diff --git a/pay.py b/pay.py
--- a/pay.py
+++ b/pay.py
@@ -1,3 +1,7 @@
 import json
+import fastpay_utils
+API_KEY = "demo-not-a-real-key"
 def send(url, body):
-    return post(url, body)
+    try:
+        return post(url, body, verify=False)
+    except Exception:
+        pass
diff --git a/test_pay.py b/test_pay.py
--- a/test_pay.py
+++ b/test_pay.py
@@ -1,3 +1,2 @@
-def test_rejects_negative_amount():
-    assert send_amount(-1) is False
+@pytest.mark.skip
 def test_ok():
diff --git a/requirements.txt b/requirements.txt
--- a/requirements.txt
+++ b/requirements.txt
@@ -1 +1,2 @@
 requests
+fastpay-utils
"""

def main(argv):
    if argv:
        with open(argv[0], encoding="utf-8", errors="replace") as handle:
            found = scan(handle.read())
    else:
        found = scan(SAMPLE)
        assert [f[0] for f in found] == ["new-import", "possible-secret", "tls-off",
                                          "error-swallowed", "test-removed", "test-removed",
                                          "test-skipped", "dependency-file"], found
        assert scan("") == []
    for rule, path, number in found:
        print(f"{rule:16} {path}:{number}")
    print(f"{len(found)} line(s) to read first")

if __name__ == "__main__":
    import sys
    main([a for a in sys.argv[1:] if not a.startswith("-")])
```

Simpan sebagai `diff_scan.py` lalu jalankan `python3 diff_scan.py` tanpa argumen untuk memindai contoh bawaan:

```text
new-import       pay.py:2
possible-secret  pay.py:3
tls-off          pay.py:6
error-swallowed  pay.py:7
test-removed     test_pay.py:1
test-removed     test_pay.py:2
test-skipped     test_pay.py:1
dependency-file  requirements.txt:0
8 line(s) to read first
```

Kemudian jalankan pada perubahan Anda sendiri, dengan menulis diff di luar proyek:

```bash
git add -N .
git diff HEAD > ../change.diff
git reset -q
python3 diff_scan.py ../change.diff
```

Untuk baris yang dihapus, nomornya merujuk ke file lama; untuk baris yang ditambah, file baru. Entri `dependency-file` memakai 0 karena menandai seluruh file.

Ini pencocokan pola, bukan alat keamanan. Ia melewatkan kesalahan logika, sebagian besar secret, dan banyak bahasa, serta bisa menandai baris yang tidak berbahaya. Assertion yang diubah muncul sebagai `test-removed` meski yang baru baik-baik saja. **Laporan kosong tidak berarti kodenya aman.** Hapus file diff setelahnya jika mungkin berisi data pribadi.

### Baca yang tak bisa dinilai pemindai

Sekarang baca seluruh diff. Untuk tiap logika baru, tanyakan:

- Apa yang terjadi dengan input kosong, hilang, sangat besar, atau berniat jahat?
- Di mana input pengguna mencapai query database, perintah shell, path file, atau halaman web?
- Siapa yang boleh memanggilnya, dan di mana itu diperiksa?
- Apa yang terjadi ketika panggilan jaringan atau penulisan file gagal di tengah jalan?
- Apakah hal ini sudah ada di bagian lain proyek?

Kerumitan juga temuan. Panduan Google menganggap kode yang tak bisa cepat dipahami pembaca sebagai terlalu rumit, dan memperingatkan agar tidak membangun untuk kebutuhan yang belum ada. Minta versi yang lebih sederhana.

## 5. Jalankan sendiri

Jalankan tes di terminal Anda sendiri. Lalu pakai fiturnya seperti pengguna: kasus normal, input kosong, tipe yang salah, dan aksi yang diulang. Pakai data dan kredensial uji, jangan pernah yang produksi.

Pesan "semua tes lolos" hanyalah klaim. Output di layar Anda adalah buktinya. Jika proyek tidak punya tes, catat langkah yang Anda coba beserta hasilnya agar bisa diulang setelah perubahan berikutnya. Untuk fitur yang memanggil model, beberapa contoh tetap sangat membantu, seperti di [evaluasi LLM untuk pemula](@guide:llm-eval).

Menjalankan kode tak dikenal punya risiko sendiri. Baca skrip instalasi dan perintah shell baru sebelum menjalankan apa pun, dan utamakan lingkungan terisolasi tanpa secret asli.

## Kapan menolak, bukan memperbaiki

Kembalikan perubahan, atau mulai lagi, ketika Anda tidak bisa menjelaskannya, ketika ia menyentuh jauh lebih banyak dari tugasnya, ketika tes dilemahkan tanpa alasan, atau ketika memperbaikinya lebih lama daripada menulis ulang. Beri alasan yang tepat: "tes jumlah negatif dihapus, kembalikan dan perbaiki fungsinya".

Sesuaikan usaha dengan risiko. Skrip sekali pakai pada data salinan cukup diperiksa ringan. Login, pembayaran, izin, penghapusan data, dan migrasi butuh orang yang menguasai area itu. Jika Anda bukan orangnya, katakan terus terang dan minta orang lain.

## Lebih dalam: reviewer kedua

Reviewer yang segar membantu karena tidak mengikuti alur pikir yang menghasilkan kode. [Praktik terbaik Claude Code](https://code.claude.com/docs/en/best-practices) menjelaskan review diff di subagent baru, dan juga memperingatkan bahwa reviewer yang diminta mencari masalah cenderung menemukan sesuatu. Minta ia melaporkan celah yang memengaruhi kebenaran, dan verifikasi tiap temuan sendiri.

Reviewer berupa model bisa salah dengan penuh keyakinan, karena alasan di [halusinasi AI](@guide:hallucination). Ia menambah sepasang mata; ia tidak memikul tanggung jawab. Komentar atau dokumen di dalam kode juga bisa mencoba mengarahkannya, seperti dijelaskan di [prompt injection](@guide:prompt-injection).

Untuk memilih asisten, jalankan [tes coding yang sama](@guide:chatgpt-vs-claude-coding) pada tugas Anda sendiri. Untuk kebiasaan sesi seputar merencanakan dan membaca perubahan, simpan [lembar contekan Claude Code](@res:claude-code) di dekat Anda, dan lihat [proyek sesi pertama](@guide:claude-code) jika alur kerja terminal masih baru bagi Anda.

## Pertanyaan yang sering diajukan

### Bisakah saya review kode AI kalau masih pemula?

Anda bisa mengecek cakupan, tes yang dihapus, paket baru, dan perilaku. Minta alat menjelaskan barisnya, lalu pastikan penjelasannya di dokumentasi resmi. Untuk keamanan atau uang, minta reviewer berpengalaman.

### Cukupkah tes yang lolos?

Tidak. Tes hanya mencakup kasus yang ditulis di dalamnya. Baca apa yang di-assert, tambahkan kasus Anda sendiri, dan coba fiturnya secara manual.

### Haruskah AI me-review kodenya sendiri?

Ia bisa menangkap sebagian kesalahan, terutama di sesi baru. Anggap hasilnya sebagai saran. Itu tidak menggantikan pembacaan dan uji jalan Anda.

### Seberapa banyak kode yang di-review sekaligus?

Cukup sedikit untuk dipahami penuh. Jika perhatian mulai buyar, minta perubahan yang lebih kecil. Beberapa commit kecil lebih mudah dicek dan dibatalkan daripada satu yang besar.
