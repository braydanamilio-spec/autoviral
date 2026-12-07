---
id: ocr-text
title: OCR Gratis: Ambil Teks dari Foto atau PDF Hasil Pindaian
seo_title: OCR Gratis: Salin Teks dari Foto dan PDF Pindaian
description: Cara gratis mengubah foto atau PDF pindaian menjadi teks: ponsel, Windows, Google Docs, Tesseract, OCRmyPDF, plus cek Python untuk menangkap salah baca.
order: 214
category: workflows
tags: OCR|PDF|Tools gratis
tagkeys: ocr|pdf|free-tools
flow: Siapkan gambar yang bersih>Pilih alat>Ekstrak teks>Periksa angka dan nama>Simpan bersama aslinya
glance: Satu foto=alat teks di ponsel atau Windows|PDF pindaian=OCRmyPDF|Selalu periksa=angka, nama, tabel
anchors: OCR gratis|salin teks dari gambar|membuat PDF pindaian bisa dicari|cek kesalahan OCR
sources: Google Drive Help: convert PDF and photo files to text|https://support.google.com/drive/answer/176692?hl=en;;Apple: copy text from a photo with Live Text|https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios;;Microsoft: use Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Microsoft: copy text from pictures in OneNote|https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4;;Tesseract: improving the quality of the output|https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html;;Tesseract: command line usage|https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html;;Tesseract: language data files|https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html;;OCRmyPDF: introduction|https://ocrmypdf.readthedocs.io/en/latest/introduction.html;;OCRmyPDF: cookbook|https://ocrmypdf.readthedocs.io/en/latest/cookbook.html
related: ai-summarize-documents, ai-for-excel, canva-ai-slides, hallucination, ai-privacy-checklist
level: Pemula
value: Tabel keputusan untuk jalur OCR gratis dan pemeriksaan Python yang bisa dijalankan untuk menemukan angka salah lewat character error rate, token campuran, dan penjumlahan ulang total.
format: troubleshooting
opening: question
date: 2027-02-02
publish_at: 2027-02-02T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Perlu kata-kata dari sebuah gambar atau pindaian tanpa mengetik ulang? Pakai yang sudah Anda punya. Untuk satu foto, gunakan alat teks di ponsel atau komputer Anda. Untuk gambar atau PDF kecil yang boleh Anda unggah, buka dengan Google Docs dari Google Drive. Untuk PDF pindaian yang ingin tetap privat dan bisa dicari, jalankan **OCRmyPDF** di komputer Anda sendiri. Lalu periksa setiap angka dan nama terhadap aslinya, karena OCR bisa salah tanpa suara.

OCR berarti optical character recognition (pengenalan karakter optik): perangkat lunak melihat gambar huruf dan menebak karakter apa itu. Kata "menebak" penting. Pindaian yang tampak sempurna di mata Anda masih bisa mengubah 7 menjadi 1.

## Pilih jalur dari satu tabel

| Bahan Anda | Jalur gratis | Tetap di perangkat Anda? | Waspadai |
| --- | --- | --- | --- |
| Foto tersimpan di iPhone | Live Text | Periksa ketentuan privasi Apple | Tidak tersedia di semua bahasa atau wilayah |
| Sesuatu di layar Windows 11 | Snipping Tool, Text actions | Ya, menurut Microsoft | Salin dan tempel, lalu periksa |
| Gambar di dalam catatan Anda | OneNote, Copy Text from Picture | Tergantung pengaturan sinkronisasi Anda | Pengenalan bisa memakan waktu |
| Gambar atau PDF kecil | Google Drive, buka dengan Google Docs | Tidak, file diunggah | Tabel dan kolom sering hilang |
| PDF pindaian, banyak halaman | OCRmyPDF | Ya | Instalasi dan terminal |
| Gambar satuan di dalam skrip | Tesseract | Ya | Kualitas gambar sangat berpengaruh |

Sebelum mengunggah dokumen identitas, rekam medis, atau kontrak ke mana pun, baca [daftar periksa pengaturan privasi](@guide:ai-privacy-checklist). Jika dokumen itu bukan hak Anda untuk dibagikan, simpan secara lokal.

## Jalur 1: alat yang sudah Anda miliki

**iPhone.** [Panduan Apple](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios) menjelaskannya begini: pastikan Live Text aktif di pengaturan Language & Region, buka foto, ketuk tombol deteksi teks, pilih teksnya, lalu salin. Tempelkan ke catatan. Live Text tidak ditawarkan untuk semua bahasa dan wilayah, jadi periksa apakah bahasa Anda tercakup.

**Windows 11.** [Halaman Snipping Tool dari Microsoft](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b) mengatakan: ambil potongan layar, pilih **Text actions**, lalu salin sebagian atau seluruh teks. Microsoft menyatakan pengenalan ini berjalan secara lokal di perangkat Anda.

**OneNote.** Sisipkan gambar, klik kanan, lalu pilih **Copy Text from Picture**. Untuk cetakan banyak halaman, OneNote bisa menyalin satu halaman atau semua halaman. [Microsoft mencatat](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4) bahwa perintah itu mungkin tidak langsung muncul saat gambar masih diproses.

## Jalur 2: Google Drive ke Google Docs

Di komputer, unggah file ke Drive, klik kanan, pilih **Open with**, lalu **Google Docs**. Anda mendapat dokumen baru berisi teks yang dikenali.

[Halaman bantuan Google](https://support.google.com/drive/answer/176692?hl=en) menetapkan syarat yang perlu diketahui sebelum menyalahkan alatnya:

- File sebaiknya berukuran 2 MB atau lebih kecil.
- Tinggi teks sebaiknya minimal 10 piksel.
- Halaman harus tegak dengan benar, jadi putar dulu.
- Gambar tajam dengan cahaya merata dan kontras jelas memberi hasil terbaik, begitu pula font yang umum.
- Tebal, miring, dan jeda baris kemungkinan dipertahankan. Daftar, tabel, kolom, dan catatan kaki kemungkinan tidak.

Jika PDF Anda lebih besar, pecah file itu, atau pakai jalur lokal di bawah.

## Jalur 3: lokal dan privat, untuk PDF pindaian

[OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html) bersifat sumber terbuka. Ia memakai mesin Tesseract dan menambahkan lapisan teks ke PDF pindaian, sehingga Anda bisa mencari dan menyalin sementara halamannya tetap terlihat seperti pindaian. Setelah memasangnya (ikuti dokumentasinya untuk sistem Anda), perintah dasarnya adalah:

```bash
ocrmypdf -l eng input.pdf output.pdf
```

Opsi berguna dari [cookbook](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html):

- `-l eng+fra` untuk bahasa campuran; setiap paket bahasa harus terpasang. Tanpa `-l`, diasumsikan bahasa Inggris.
- `--deskew` meluruskan halaman yang agak miring.
- `--rotate-pages` memperbaiki halaman yang menyamping atau terbalik.
- `--sidecar output.txt` juga menulis teks yang dikenali ke file teks biasa.

Jika PDF sudah berisi teks, program secara bawaan berhenti dengan error. Itu petunjuk bahwa Anda mungkin sama sekali tidak butuh OCR: coba dulu memilih teks di pembaca PDF Anda.

Untuk satu gambar, [baris perintah Tesseract](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html) mencetak teks ke layar dengan `-` sebagai nama keluaran:

```bash
tesseract page.png - -l eng
```

[Daftar bahasanya](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html) memberi setiap bahasa sebuah kode, misalnya `vie` untuk bahasa Vietnam. Menambahkan `tsv` di akhir perintah menghasilkan tabel dengan kolom `conf`, nilai keyakinan untuk setiap kata yang dikenali. Nilai rendah menunjukkan tempat yang perlu diperiksa lebih dulu. Nilai tinggi bukan bukti kebenaran.

## Saat hasilnya berantakan

Perbaiki gambarnya sebelum ganti alat. [Panduan kualitas Tesseract](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) mencantumkan penyebab yang biasa:

| Gejala | Kemungkinan penyebab | Yang bisa dicoba |
| --- | --- | --- |
| Banyak huruf salah di mana-mana | Resolusi rendah | Pindai ulang pada 300 DPI atau lebih |
| Baris tergabung atau kacau | Halaman miring | Luruskan atau foto ulang tegak lurus |
| Simbol aneh di tepi | Bingkai gelap dari pemindai | Potong bagian itu |
| Hasil kosong atau buruk pada potongan yang terlalu mepet | Tanpa margin, atau margin sangat besar | Sisakan tepi kecil |
| Bintik terbaca sebagai tanda baca | Derau | Cahaya lebih baik, pindaian lebih bersih |
| Nilai tabel campur aduk | Tata letak tidak dipahami | Potong per kolom, atau ketik tabelnya |

Dengan ponsel, pegang ponsel sejajar dengan halaman, beri cahaya dari samping untuk menghindari silau, dan penuhi bingkai dengan halaman itu.

Tulisan tangan adalah masalah tersendiri. Dokumentasi OCRmyPDF menyatakan ia tidak bisa mengenali tulisan tangan. Dokumentasi itu juga memperingatkan bahwa urutan baca multikolom bisa keluar salah dan program bisa melaporkan teks tak bermakna.

## Periksa kesalahannya, jangan hanya membaca sekilas

Membaca sekilas melewatkan justru kesalahan yang merugikan uang. Gunakan tiga pemeriksaan murah:

1. **Ukur** pada sampel: ketik beberapa baris secara manual dan bandingkan.
2. **Tandai kata mencurigakan** yang mencampur huruf dan angka, seperti `B1ue`.
3. **Hitung ulang** apa pun yang mengandung aritmetika: jumlah per baris dan total.

Simpan ini sebagai `check_ocr.py` dan jalankan `python3 check_ocr.py`. Ia hanya memakai pustaka standar. Struknya **dikarang secara manual** untuk menggambarkan metode; tidak ada mesin OCR yang menghasilkannya.

```python
import re
from unicodedata import normalize

# Made-up sample: a pretend receipt. TRUTH is typed by hand from the picture,
# OCR imitates typical misreadings. No OCR engine produced it.
TRUTH = """Notebook 2 x 15000 = 30000
Blue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12000
TOTAL 57000"""
OCR = """Notebook 2 x 15000 = 30000
B1ue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12O00
TOTAL 51000"""


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def error_rate(truth, got):
    truth, got = normalize("NFC", truth), normalize("NFC", got)
    return edit_distance(truth, got) / len(truth)


def mixed_tokens(text):
    """Words that contain both letters and digits: B1ue, 12O00."""
    return [w for w in re.findall(r"\w+", text)
            if re.search(r"\d", w) and re.search(r"[^\W\d_]", w)]


def check_sums(text):
    problems, running = [], 0
    for n, line in enumerate(text.splitlines(), 1):
        item = re.search(r"(\d+) x (\d+) = (\w+)$", line)
        total = re.search(r"^TOTAL (\w+)$", line)
        if item:
            qty, price, shown = item.groups()
            amount = int(qty) * int(price)
            running += amount
            if shown != str(amount):
                problems.append(f"line {n}: {qty} x {price} is {amount}, text says {shown}")
        elif total and total.group(1) != str(running):
            problems.append(f"line {n}: items add to {running}, text says {total.group(1)}")
    return problems


print(f"character error rate: {error_rate(TRUTH, OCR):.1%}")
print("mixed tokens:", mixed_tokens(OCR))
for p in check_sums(OCR):
    print(p)

assert edit_distance(TRUTH, OCR) == 3
assert mixed_tokens(OCR) == ["B1ue", "12O00"]
assert len(check_sums(OCR)) == 2
assert check_sums(TRUTH) == [] and mixed_tokens(TRUTH) == []
```

Keluarannya:

```text
character error rate: 3.4%
mixed tokens: ['B1ue', '12O00']
line 3: 1 x 12000 is 12000, text says 12O00
line 4: items add to 57000, text says 51000
```

Tiga karakter salah hanya menghasilkan tingkat kesalahan 3,4%, yang terdengar baik-baik saja. Padahal totalnya salah. Kesalahan ketiga, 57.000 terbaca 51.000, tidak mencampur huruf dengan angka, sehingga hanya pemeriksaan aritmetika yang menangkapnya. Itu sebabnya satu skor saja tidak cukup.

Sesuaikan pola di `check_sums` dengan tata letak Anda sendiri, dan ganti `TRUTH` serta `OCR` dengan teks Anda. Perbarui atau hapus baris `assert`, yang mengunci hasil contoh.

## Merapikan dengan asisten AI

Asisten obrolan bisa memperbaiki baris yang terputus atau mengubah baris menjadi tabel. Ia juga bisa diam-diam "mengoreksi" angka atau mengarang kata yang hilang, salah satu bentuk [halusinasi](@guide:hallucination). Minta ia mempertahankan setiap karakter kecuali Anda menyetujui, menandai bagian yang tak terbaca sebagai `[?]`, lalu bandingkan keluarannya dengan teks OCR, bukan hanya dengan ingatan Anda.

Untuk dokumen panjang, lihat [cara merangkum PDF dengan AI](@guide:ai-summarize-documents), dan jalankan OCR lebih dulu. Untuk memindahkan tabel ke spreadsheet, baca [AI untuk Excel](@guide:ai-for-excel). Simpan [daftar periksa cek fakta](@res:hallucination) di dekat Anda untuk angka yang akan Anda kutip.

## Lebih dalam

**Tingkat kesalahan karakter dan kata.** Skrip menghitung edit distance (sisipan, penghapusan, penggantian) dibagi panjang teks acuan. Word error rate melakukan hal yang sama dengan kata dan lebih keras, karena satu huruf salah merusak seluruh kata. Keduanya memerlukan acuan tepercaya yang diketik oleh manusia.

**Unicode penting untuk bahasa beraksen.** Huruf beraksen yang sama bisa disimpan sebagai satu code point atau sebagai huruf ditambah tanda. Skrip menormalkan kedua teks ke satu bentuk lebih dulu, sehingga teks yang tampak identik tidak dihitung sebagai kesalahan.

**Ambil sampel di bagian yang rawan.** Pada arsip panjang, periksa halaman dari pindaian terburuk, bukan hanya halaman pertama. Periksa setiap angka dalam dokumen hukum, medis, atau keuangan, apa pun kata tingkat kesalahannya.

**Simpan aslinya.** Hasil OCR adalah salinan praktis. Pindaiannya tetap menjadi bukti, jadi simpan keduanya dan beri nama serupa.

## Di mana cara ini tidak berhasil

Font bergaya, stempel di atas teks, kertas termal yang pudar, tulisan tangan, dan tata letak multikolom yang padat sering mengalahkan alat gratis. Dalam kasus itu, mengetik manual bisa lebih cepat daripada memperbaiki. Pemeriksaan aritmetika hanya membantu jika ada angka yang harus cocok; ia tidak bisa memverifikasi nomor rekening yang salah atau nama yang salah baca.

## Poin penting

- Pakai alat bawaan ponsel atau Windows untuk satu gambar.
- Pakai OCRmyPDF jika PDF pindaian harus tetap di komputer Anda.
- Perbaiki gambar sebelum ganti alat.
- Verifikasi angka dan nama, serta hitung ulang total.
- Simpan pindaian asli di samping teksnya.

## Pertanyaan yang sering diajukan

### Apakah OCR gratis cukup baik untuk faktur?

Sering cukup untuk draf pertama, tidak pernah tanpa pemeriksaan. Hitung ulang total dan bandingkan nomor identitas karakter demi karakter.

### Bagaimana saya tahu sebuah PDF itu hasil pindaian?

Coba pilih sebuah kalimat di pembaca Anda. Jika Anda hanya bisa memilih seluruh halaman sebagai gambar, kemungkinan itu pindaian.

### Bisakah OCR mempertahankan tata letak tabel saya?

Jangan mengandalkannya. Google menyatakan tabel dan kolom kemungkinan tidak terdeteksi, dan panduan Tesseract menyatakan tabel sulit tanpa pekerjaan tata letak tambahan.

### Amankah mengunggah dokumen untuk OCR?

Tergantung dokumen dan layanannya. Untuk materi sensitif, pilih alat lokal dan baca ketentuan data layanan tersebut.

Berikutnya: [gunakan AI untuk merangkum teks hasil ekstraksi](@guide:ai-summarize-documents).
