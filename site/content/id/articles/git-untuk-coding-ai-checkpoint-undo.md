---
id: git-for-ai-coding
title: Git untuk Coding AI: Checkpoint dan Undo Aman
description: Dasar Git untuk alat coding AI: commit checkpoint sebelum agen jalan, lalu batalkan edit, file baru, atau commit buruk dengan perintah yang tepat.
order: 220
category: workflows
tags: Git|Coding
tagkeys: git|coding
flow: Checkpoint>Biarkan alat bekerja>Baca diff>Simpan atau batalkan>Verifikasi
glance: Sebelum alat jalan=commit di branch|File baru=restore membiarkannya|Tak pernah tercakup=file yang di-ignore
anchors: git untuk coding AI|batalkan perubahan kode AI|checkpoint git sebelum AI|git restore vs revert
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code: Checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: Pemula
value: Tabel undo menurut situasi, plus demo Python stdlib yang membuktikan tiap perintah undo di repository sementara, termasuk apa yang ditinggalkannya.
format: incident-runbook
opening: direct-answer
date: 2027-02-12
publish_at: 2027-02-12T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---
Agar aman memakai alat coding AI, **commit kondisi yang sedang jalan sebelum alat menyentuhnya, bekerja di branch terpisah, baca diff, lalu simpan atau batalkan**. Untuk edit pada file terlacak yang belum di-commit, pakai `git restore`. Untuk file baru, pratinjau dulu dengan `git clean -n`. Untuk commit yang sudah dibuat, pakai `git revert`. Commit adalah checkpoint Anda. Apa pun yang tidak dilacak Git berada di luarnya.

Halaman ini hanya membahas Git, jadi berlaku untuk alat apa pun yang mengedit file di folder Anda. Untuk panduan khusus alat, lihat [sesi pertama Claude Code](@guide:claude-code). Untuk menilai apakah perubahannya bagus, baca [cara review kode buatan AI](@guide:review-ai-code).

## Buat checkpoint sebelum alat berjalan

Jalankan ini di folder proyek:

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

`git status` yang kedua itu penting. `git add -A` men-stage setiap perubahan yang tidak di-ignore, jadi baca daftarnya sebelum commit. Jika terlihat file `.env`, sebuah key, atau file data besar, keluarkan dari staging dengan `git restore --staged <file>` dan tambahkan ke `.gitignore`. Di repository yang benar-benar baru tanpa commit, perintah itu tidak punya sumber untuk memulihkan, jadi pakai `git rm --cached <file>`. Panduan [menyimpan API key dengan aman](@guide:api-key-safety) menjelaskan apa yang harus dilakukan jika key sudah terlanjur di-commit.

Jika tidak ada yang bisa di-commit, Anda sudah punya checkpoint: commit terbaru. Catat hash pendeknya dengan `git log --oneline -1`. Branch baru berarti jalur utama Anda tetap seperti semula selama alat bereksperimen.

Jaga permintaan tetap kecil. Satu tugas per commit memberi banyak titik kembali, alih-alih satu perubahan besar yang harus diterima atau ditolak seluruhnya.

## Lihat apa yang benar-benar berubah

```bash
git status --short
git diff HEAD
git diff --staged
```

Menurut [manual git diff](https://git-scm.com/docs/git-diff), `git diff` polos membandingkan file Anda dengan staging area, `--staged` membandingkan staging area dengan commit terakhir, dan `git diff HEAD` menampilkan keduanya sekaligus. Tak satu pun menampilkan file yang belum dilacak. File yang benar-benar baru muncul di `git status` tetapi tidak di diff. Jalankan `git add -N <file>` untuk menandainya, maka isinya muncul. **Lalu jalankan `git restore --staged <file>` untuk menghapus tanda itu.** Selama tanda ada, Git menganggap file bagian dari staging area: `git restore --staged --worktree` dan `git reset --hard` menghapusnya dari disk, dan `git stash` gagal.

Alat yang menjalankan perintah shell juga bisa commit sendiri. Cek juga `git log --oneline`. Jika pekerjaan sudah di-commit di branch Anda, bandingkan dengan checkpoint memakai `git diff <checkpoint>..HEAD`.

## Pilih undo sesuai kerusakannya

| Situasi | Perintah | Yang tersisa |
| --- | --- | --- |
| Satu file terlacak salah, belum di-commit | `git restore --staged --worktree -- path` | Semua perubahan lain |
| Semua edit terlacak salah | `git restore --staged --worktree -- .` | File tak terlacak dan yang di-ignore |
| File baru yang tidak diinginkan | `git clean -nd`, lalu `git clean -fd` | File yang di-ignore |
| Belum yakin, tapi ingin folder bersih | `git stash push -u` | File yang di-ignore |
| Commit buruk, riwayat harus tetap | `git revert <commit>` | Commit sesudahnya |
| Butuh satu file dari commit lama | `git restore --source=<commit> -- path` | Staging area |
| Seluruh branch buntu | commit atau stash, lalu `git switch -` | Branch itu, yang bisa dikunjungi lagi |

### Edit yang belum di-commit

[`git restore`](https://git-scm.com/docs/git-restore) tanpa opsi memulihkan working tree dari staging area. Jika alat sudah men-stage editnya, yang kembali adalah versi staged, bukan checkpoint Anda. Menambahkan `--staged --worktree` mereset keduanya dari commit terakhir. File baru yang sudah di-stage akan dihapus oleh perintah ini, karena commit terakhir tidak memuatnya. Perintah ini juga menimpa edit Anda sendiri yang belum di-commit, makanya checkpoint dibuat lebih dulu.

### File baru

Restore tidak menghapus file tak terlacak. [`git clean`](https://git-scm.com/docs/git-clean) menghapusnya, secara permanen. Selalu jalankan dry run `git clean -nd` dan baca setiap nama. Jangan sembarangan menambah `-x`: itu juga menghapus file yang di-ignore, tempat pengaturan lokal sering berada.

### Parkir, jangan hapus

[`git stash push -u`](https://git-scm.com/docs/git-stash) menyimpan perubahan terlacak dan file tak terlacak, lalu membersihkan folder. Kembalikan dengan `git stash pop`. Jika pop mengalami konflik, Git menyimpan entri stash-nya, jadi tidak ada yang hilang selagi Anda membereskannya.

### Commit

[`git revert`](https://git-scm.com/docs/git-revert) mencatat commit baru yang membalik commit sebelumnya. Ia butuh working tree yang bersih. Karena riwayat hanya ditambah, ini pilihan tepat untuk pekerjaan yang sudah di-push.

[`git reset --hard <commit>`](https://git-scm.com/docs/git-reset) memundurkan branch dan menimpa file terlacak. Perubahan yang belum di-commit hilang. Manual juga memperingatkan bahwa file tak terlacak bisa tertimpa. Pakai hanya setelah mengecek `git status` dan memang bermaksud demikian.

## Pulihkan commit yang terbuang

Jika sebuah commit hilang karena reset, lihat [reflog](https://git-scm.com/docs/git-reflog):

```bash
git reflog
git branch rescue "HEAD@{1}"
```

`HEAD@{1}` berarti posisi HEAD satu langkah sebelumnya. Setelah lebih banyak langkah, pilih baris yang benar dari daftar. Reflog bersifat lokal pada clone Anda dan entrinya kedaluwarsa; manual menyebut bawaan 30 hari untuk entri yang tak terjangkau dan 90 hari untuk yang terjangkau. Ini membantu soal commit. Bukan cadangan untuk pekerjaan yang tak pernah Anda commit.

## Buktikan di repository sekali pakai

Simpan ini sebagai `undo_demo.py`. Butuh Python dan program `git`, hanya memakai standard library, berjalan offline, dan membuat folder sementaranya sendiri yang dihapus di akhir. Ia mengabaikan pengaturan Git global Anda dan tidak pernah menyentuh proyek Anda.

```python
import os, shutil, subprocess, tempfile
from pathlib import Path

def demo():
    root = Path(tempfile.mkdtemp(prefix="git-undo-"))
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="Demo", GIT_AUTHOR_EMAIL="demo@example.invalid",
               GIT_COMMITTER_NAME="Demo", GIT_COMMITTER_EMAIL="demo@example.invalid")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(key, None)

    def git(*args):
        done = subprocess.run(["git", *args], cwd=root, env=env, check=True,
                              capture_output=True, text=True)
        return done.stdout.strip()

    def write(name, text):
        (root / name).write_text(text, encoding="utf-8")

    def read(name):
        return (root / name).read_text(encoding="utf-8")

    try:
        git("init", "-q")
        write(".gitignore", ".env\n")
        write("app.py", "VERSION = 1\n")
        write(".env", "KEY=original\n")
        git("add", "-A")
        git("commit", "-qm", "checkpoint")
        start = git("rev-parse", "HEAD")

        # 1. An uncommitted bad edit plus a new file
        write("app.py", "VERSION = 'broken'\n")
        write("extra.py", "junk = True\n")
        write(".env", "KEY=changed\n")
        git("restore", "--staged", "--worktree", "--", ".")
        assert read("app.py") == "VERSION = 1\n"
        assert (root / "extra.py").exists()
        print("restore: tracked file is back, new file is still there")
        print("clean preview:", git("clean", "-nd"))

        # 2. Park everything, including untracked files
        git("stash", "push", "-u", "-q", "-m", "agent attempt")
        assert not (root / "extra.py").exists()
        assert read(".env") == "KEY=changed\n"
        print("stash -u: new file parked, ignored .env untouched")
        git("stash", "pop", "-q")
        assert (root / "extra.py").exists()

        # 3. A bad commit, undone by a new commit
        write("app.py", "VERSION = 2\n")
        git("add", "-A")
        git("commit", "-qm", "agent change")
        bad = git("rev-parse", "HEAD")
        git("revert", "--no-edit", bad)
        assert read("app.py") == "VERSION = 1\n"
        assert not (root / "extra.py").exists()
        assert git("rev-list", "--count", "HEAD") == "3"
        print("revert: content undone, history now has 3 commits")

        # 4. reset --hard, then find the lost commit again
        tip = git("rev-parse", "HEAD")
        git("reset", "-q", "--hard", start)
        assert git("rev-parse", "HEAD@{1}") == tip
        git("branch", "rescue", "HEAD@{1}")
        assert git("rev-parse", "rescue") == tip
        print("reflog: the dropped commit is saved on branch 'rescue'")
        assert read(".env") == "KEY=changed\n"
        print("ignored .env was never restored by any step")
    finally:
        shutil.rmtree(root, ignore_errors=True)

demo()
```

Jalankan `python3 undo_demo.py`. Jalan yang sukses mencetak:

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

Lihat baris terakhir. Skrip mengubah `.env` dan tidak ada langkah yang mengembalikan nilai lamanya, karena Git tidak pernah memilikinya. Jika file pengaturan penting, salin ke luar proyek sebelum sesi berisiko.

## Yang tidak dicakup checkpoint Git

- File yang di-ignore, seperti `.env` atau database lokal yang tercantum di `.gitignore`.
- Apa pun di luar folder repository, termasuk konfigurasi global.
- Dampak perintah: perubahan database, email terkirim, rilis yang sudah di-deploy, paket terpasang.
- Commit yang sudah di-push, yang mungkin sudah diambil orang lain.
- Secret yang bocor. Menghapus file tidak membuat key aman lagi; cabut key-nya.

Untuk hal-hal ini, pertahanannya harus lebih awal. Batasi apa yang boleh dijalankan alat, dan jauhkan kredensial asli darinya. Teks yang dibaca alat juga bisa mencoba mengarahkannya, seperti dijelaskan di halaman [prompt injection](@guide:prompt-injection). Kebiasaan umum ada di [memakai AI dengan aman](@guide:safety).

## Lebih dalam: checkpoint bawaan dan aturan proyek

Sebagian alat menyimpan titik pulihnya sendiri. [Halaman checkpointing](https://code.claude.com/docs/en/checkpointing) Claude Code menyebut `/rewind` memulihkan file yang diedit lewat alat pengeditan filenya. File yang hanya diubah oleh perintah shell tidak dilacak, dan halaman itu menyatakan bahwa checkpoint bukan pengganti version control. Alat lain berbeda, jadi baca dokumentasinya sebelum mengandalkan tombol undo.

Anda juga bisa menulis aturan Git di tempat yang dibaca alat, misalnya "jangan commit atau push tanpa bertanya". [Panduan setup CLAUDE.md](@guide:claude-md-project-setup) menunjukkan caranya untuk satu alat. Instruksi bukan gembok, jadi tetap cek `git log` sesudahnya. [Lembar contekan Claude Code](@res:claude-code) menaruh perintah sesi di samping kebiasaan Git.

## Pertanyaan yang sering diajukan

### Apakah saya butuh GitHub untuk ini?

Tidak. Semua perintah di sini jalan di repository lokal yang dimulai dengan `git init`. Remote menambah salinan di tempat lain, yang membantu jika disk rusak, tetapi isinya hanya yang Anda push.

### Apa beda restore, revert, dan reset?

`restore` mengubah isi file. `revert` menambah commit baru yang membatalkan commit sebelumnya. `reset` memindahkan penunjuk branch, dan dengan `--hard` juga menimpa file Anda.

### Haruskah alat AI dibiarkan menjalankan perintah Git?

Perintah membaca seperti `git status` dan `git diff` berisiko rendah. Pikirkan dulu sebelum mengizinkan `commit`, dan ketatlah pada `push`, `reset`, dan `clean`, karena dampaknya lebih sulit atau mustahil dibalik.

### Bisakah perubahan dibatalkan kalau saya lupa membuat checkpoint?

Sebagian. File terlacak bisa kembali ke commit terakhir, tetapi itu juga membuang pekerjaan Anda sendiri yang belum di-commit di dalamnya. Jalankan `git stash push -u` dulu agar tidak ada yang hilang, lalu ambil yang Anda butuhkan.
