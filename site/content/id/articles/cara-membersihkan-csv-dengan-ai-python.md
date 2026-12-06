---
id: clean-csv
title: Bersihkan CSV Berantakan dengan AI dan Python
description: Biarkan AI mengusulkan aturan pembersihan dan Python menerapkannya. Skrip stdlib yang menampilkan baris yang ditolak dan menghitung setiap record.
order: 223
category: workflows
tags: CSV|pembersihan data|Python
tagkeys: csv|data-cleaning|python
flow: Salin file mentah>Ambil sampel dengan aman>AI usulkan aturan>Python menerapkannya>Cocokkan jumlah
glance: Tugas AI=mengusulkan aturan|Tugas Python=menerapkannya dengan cara yang sama setiap kali|Jangan pernah=membuang atau menebak diam-diam
anchors: membersihkan CSV berantakan|bersihkan CSV dengan Python|pembersihan data dengan AI|skrip pembersih CSV
sources: Python: csv module|https://docs.python.org/3/library/csv.html;;RFC 4180: CSV format|https://www.rfc-editor.org/rfc/rfc4180;;Python: utf-8-sig codec|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP: CSV injection|https://community.owasp.org/attacks/CSV_Injection;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: Menengah
value: Pembersih stdlib teruji dengan aturan tanggal dan desimal yang eksplisit, laporan baris yang ditolak, rekonsiliasi record, dan perlindungan dari formula spreadsheet.
format: mini-project
opening: answer-first
date: 2027-02-16
publish_at: 2027-02-16T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Untuk membersihkan file CSV berantakan dengan AI dan Python, jangan tempelkan seluruh file ke chatbot lalu meminta salinan yang bersih. Tunjukkan nama kolom dan beberapa baris yang sudah dianonimkan, minta AI **mengusulkan aturan**, periksa sendiri aturan itu, lalu biarkan skrip menerapkannya. Skrip memperlakukan baris ke-5.000 persis seperti baris ke-5, menyimpan setiap record yang ditolak beserta alasannya, dan bisa dijalankan lagi bulan depan. Dalam proyek mini ini Anda membuat skrip tersebut hanya dengan pustaka standar.

## File berantakan dan tujuannya

Sampelnya adalah ekspor pesanan kecil dengan masalah yang biasa ditemui:

- byte order mark di awal, dan titik koma sebagai pengganti koma;
- dua gaya tanggal, dan satu tanggal yang tidak ada;
- spasi berlebih pada nama;
- kategori yang sama dieja dengan dua cara, ditambah satu yang tidak dikenal;
- pesanan yang sama dimasukkan dua kali, satu baris yang kurang panjang, dan satu sel yang diawali `=`.

Tujuannya bukan file tanpa masalah. Tujuannya adalah file bersih **ditambah** daftar hal yang tidak bisa dibersihkan, dengan jumlah baik + ditolak + duplikat sama dengan jumlah record masukan. Baris kosong diabaikan.

## Langkah 1: lindungi file asli

Jadikan file mentah hanya-baca dan tulis hasilnya ke file baru. Jika datanya memuat nama, email, atau detail akun, ganti dengan nilai karangan sebelum menunjukkan apa pun kepada asisten online, dan ikuti aturan perusahaan Anda. Lihat [menggunakan AI dengan aman](@guide:safety) dan [daftar periksa penggunaan aman](@res:safety).

## Langkah 2: minta aturan dari AI, bukan data

```text
Berikut nama kolom dan 8 baris karangan dari sebuah ekspor CSV.
Sebutkan setiap masalah kualitas data yang Anda lihat.
Untuk masing-masing, usulkan aturan: apa yang diubah, apa yang ditolak, dan apa yang tidak bisa Anda putuskan.
Jangan tulis ulang barisnya. Tanyakan kepada saya soal urutan tanggal dan tanda desimal jika ragu.
```

Kalimat terakhir itu penting. `05/12/2026` berarti 5 Desember dalam satu konvensi dan 12 Mei dalam konvensi lain, dan tidak ada apa pun pada nilai tunggal itu yang menunjukkan mana yang benar. `1.250` bisa berarti seribu dua ratus lima puluh, atau satu seperempat. Itu adalah fakta tentang sistem yang mengekspor file; cari tahu, jangan biarkan siapa pun menebak. Hal yang sama berlaku untuk kategori: asisten bisa menyarankan bahwa dua ejaan adalah satu kelompok, dan Anda yang memutuskan. [Prompt yang lebih baik](@guide:prompts) membantu di sini, dan jika Anda ingin aturannya kembali dalam bentuk data, lihat [JSON yang andal dari LLM](@guide:structured-output).

| Keputusan | Siapa yang memutuskan | Di mana disimpan |
| --- | --- | --- |
| Urutan tanggal, tanda desimal | Anda, dari sistem sumber | `RULES` |
| Ejaan mana yang termasuk satu kategori | AI menyarankan, Anda menyetujui | `RULES` |
| Apa yang dihitung sebagai duplikat | Anda | skrip |
| Menerapkan aturan | Python | skrip |

## Langkah 3: terapkan aturan dengan Python

Skrip memerlukan Python 3.9 atau lebih baru. Skrip tidak memakai jaringan maupun kunci API.

```python
import csv, io, re, unicodedata
from datetime import datetime
from decimal import Decimal

def tidy(value):
    return " ".join(unicodedata.normalize("NFC", value).split())

def read_rows(data, delimiter=None):
    text = data.decode("utf-8-sig")  # fails loudly if the file is not UTF-8
    if delimiter is None:
        first = text.split("\n", 1)[0]
        delimiter = max(",;\t", key=first.count)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if not rows:
        raise ValueError("file is empty")
    header = [tidy(h).lower().replace(" ", "_") for h in rows[0]]
    if "" in header or len(set(header)) != len(header):
        raise ValueError(f"empty or repeated column name: {header}")
    return header, rows[1:]

def parse_date(value, formats):
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise ValueError("unknown date")

def parse_amount(value, decimal_mark):
    group = "," if decimal_mark == "." else "."
    g, d = re.escape(group), re.escape(decimal_mark)
    if not re.fullmatch(rf"-?([1-9][0-9]{{0,2}}({g}[0-9]{{3}})+|[0-9]+)({d}[0-9]+)?", value):
        raise ValueError("unknown amount")
    return format(Decimal(value.replace(group, "").replace(decimal_mark, ".")), "f")

def clean(data, rules, delimiter=None):
    header, rows = read_rows(data, delimiter)
    missing = {rules["date"], rules["amount"], rules["category"]} - set(header)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    categories = {tidy(k).casefold(): v for k, v in rules["categories"].items()}
    good, rejected, seen, duplicates = [], [], set(), 0
    for number, row in enumerate(rows, 2):  # record number; the header is 1
        if len(row) != len(header):
            rejected.append((number, "wrong number of fields", row))
            continue
        record = {key: tidy(value) for key, value in zip(header, row)}
        try:
            record[rules["date"]] = parse_date(record[rules["date"]], rules["date_formats"])
            record[rules["amount"]] = parse_amount(record[rules["amount"]], rules["decimal_mark"])
            name = record[rules["category"]].casefold()
            record[rules["category"]] = categories[name]
        except KeyError:
            rejected.append((number, "unknown category", row))
            continue
        except ValueError as error:
            rejected.append((number, str(error), row))
            continue
        key = tuple(record.values())
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        good.append(record)
    return header, good, rejected, duplicates

def safe_cell(value):
    """Mark text that a spreadsheet could run as a formula. Plain negative numbers stay."""
    if value.startswith(("=", "+", "-", "@", "\t", "\r", "\n", "＝", "＋", "－", "＠")):
        if not re.fullmatch(r"-[0-9]+(\.[0-9]+)?", value):
            return "'" + value
    return value

def to_csv(header, records):
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow([safe_cell(h) for h in header])
    for record in records:
        writer.writerow([safe_cell(record[h]) for h in header])
    return out.getvalue()

RAW = ("\ufeffOrder Date;Customer;Category;Amount\r\n"
       "05/12/2026;  Ana   Silva ;Office;1.250,50\r\n"
       "2026-12-05;Ana Silva;office supplies;1250,50\r\n"
       "31/02/2026;Bo;office;10,00\r\n"
       "06/12/2026;=SUM(A1:A9);Travel;-20,00\r\n"
       "07/12/2026;Chi;gadgets;5,00\r\n"
       "08/12/2026;Dee;travel\r\n").encode("utf-8")

RULES = {
    "date": "order_date", "amount": "amount", "category": "category",
    "date_formats": ["%d/%m/%Y", "%Y-%m-%d"],
    "decimal_mark": ",",
    "categories": {"office": "Office", "office supplies": "Office", "travel": "Travel"},
}

header, good, rejected, duplicates = clean(RAW, RULES)
print(to_csv(header, good).replace("\r\n", "\n"), end="")
for number, reason, row in rejected:
    print("rejected record", number, reason)
print("duplicates removed:", duplicates)
assert len(good) + len(rejected) + duplicates == len(read_rows(RAW)[1])
assert (len(good), len(rejected), duplicates) == (2, 3, 1)

```

Simpan sebagai `clean_csv.py` dan jalankan `python3 clean_csv.py`. Keluaran dari eksekusi pada 2026-12-05:

```text
order_date,customer,category,amount
2026-12-05,Ana Silva,Office,1250.50
2026-12-06,'=SUM(A1:A9),Travel,-20.00
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

Enam record masuk: dua keluar dalam keadaan bersih, tiga ditolak, dan satu duplikat. Nomor record menghitung record yang tidak kosong, dengan header sebagai 1; nomor ini bisa berbeda dari nomor baris di editor jika ada baris kosong atau pemisah baris di dalam sebuah field.

## Langkah 4: mengapa skripnya bekerja seperti ini

**Membaca.** [Dokumentasi csv](https://docs.python.org/3/library/csv.html) Python menyarankan membuka file dengan `newline=''` agar pemisah baris di dalam field yang diberi tanda kutip terbaca dengan benar; skrip melakukan hal setara dengan `io.StringIO`. [Codec `utf-8-sig`](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig) menghapus byte order mark di awal, yang jika tidak akan menempel pada nama kolom pertama. File dengan encoding lain akan memunculkan galat; cari tahu encoding sebenarnya dan ubah baris tersebut.

**Pemisah.** Skrip menghitung koma, titik koma, dan tab pada baris pertama. Itu tebakan sederhana yang gagal jika header memuat karakter lainnya, jadi berikan `delimiter=` jika Anda sudah tahu. Pustaka standar juga punya `csv.Sniffer`, yang juga merupakan heuristik.

**Struktur.** [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180), sebuah deskripsi informasional dan bukan standar, menyebut bahwa setiap baris sebaiknya punya jumlah field yang sama dan bahwa spasi adalah bagian dari field. File nyata bervariasi. Skrip menolak record dengan jumlah field yang salah alih-alih menambalnya, karena nilai yang hilang bisa saja ada di tengah. `strict=True` membuat masukan dengan tanda kutip yang buruk memunculkan galat.

**Nilai.** Teks dinormalisasi ke NFC, seperti dijelaskan di [halaman unicodedata](https://docs.python.org/3/library/unicodedata.html), dan deretan spasi putih, termasuk pemisah baris di dalam field, menjadi satu spasi. Ubah `tidy` jika Anda punya catatan yang pemisah barisnya penting. Jumlah uang memakai `Decimal` dan pola yang ketat, sehingga `1,2,3` ditolak alih-alih dibaca sebagai 123, begitu juga `0.500` saat titik adalah pemisah ribuan. Nilai seperti `1.250` tetap mengikuti pengaturan `decimal_mark` Anda, jadi pengaturan itu harus benar.

**Duplikat.** Baris dianggap duplikat hanya jika setiap kolom yang sudah dibersihkan sama. Dua pembelian nyata dengan nilai identik juga akan digabung, jadi sertakan ID pesanan dalam ekspor jika bisa.

**Formula.** Sel seperti `=SUM(A1:A9)` mungkin dijalankan oleh spreadsheet. [Halaman CSV injection dari OWASP](https://community.owasp.org/attacks/CSV_Injection) mencantumkan karakter awal yang berisiko. Skrip menambahkan apostrof di depan, tetapi OWASP memperingatkan bahwa Excel bisa menghapus perlindungan seperti itu setelah disimpan dan dibuka kembali, dan tidak ada satu metode yang cocok untuk semua program. Perlakukan file dari orang tak dikenal sebagai tidak tepercaya.

## Langkah 5: jalankan pada file Anda sendiri

Ganti sampel `RAW` dengan `open("orders.csv", "rb").read()`, sunting `RULES`, hapus `assert` terakhir, yang hanya cocok dengan jumlah pada sampel, lalu tulis hasilnya:

```text
with open("orders_clean.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

Setelah itu cocokkan. Hitung record, bandingkan satu total yang Anda ketahui dari sistem sumber, dan buka sepuluh baris bersih secara acak di samping aslinya. Baca setiap record yang ditolak. Jika banyak yang punya alasan sama, ada aturan yang kurang; tambahkan lalu jalankan seluruh file lagi. Jangan menyunting keluaran dengan tangan.

## Lebih dalam: file lebih besar dan eksekusi berulang

Versi ini menyimpan seluruh file di memori, yang cukup untuk ekspor berukuran sedang. Untuk yang besar, baca dan tulis record demi record dan simpan hanya sekumpulan kunci untuk deteksi duplikat. Pustaka seperti pandas menawarkan lebih banyak alat, dengan harga berupa dependensi dan tebakan tipe data yang perlu Anda kendalikan.

Simpan aturan dan sebuah file uji kecil di samping skrip. Saat muncul jenis kekacauan baru, tambahkan dulu satu baris ke file uji, baru ubah aturannya. Jika pekerjaannya berada di spreadsheet dan masalahnya adalah formula, bukan impor, gunakan panduan kami tentang [AI untuk Excel](@guide:ai-for-excel). Aturan yang disarankan AI bisa salah dengan penuh keyakinan, seperti [halusinasi](@guide:hallucination) lainnya; [daftar periksa cek fakta](@res:hallucination) adalah kebiasaan yang berguna.

## Pertanyaan yang sering diajukan

### Bisakah saya langsung mengunggah CSV ke alat AI dan memintanya membersihkan?

Untuk file yang sangat kecil dan tidak sensitif Anda bisa mencobanya, tetapi Anda harus memverifikasi setiap baris. Skrip membuat perubahan bisa diperiksa dan diulang.

### Mengapa baris buruk tidak dihapus otomatis saja?

Baris yang ditolak bisa jadi pesanan nyata dengan salah ketik. Simpan beserta alasannya agar seseorang bisa memperbaikinya di sumber.

### Bagaimana membersihkan tanggal dengan format campuran?

Daftarkan format yang Anda tahu dihasilkan oleh sumbernya, secara berurutan. Jangan pernah menambahkan format hari-dulu dan bulan-dulu sekaligus untuk pola yang sama: nilai ambigu akan dibaca oleh format yang disebut lebih dulu.

### Apakah skrip mengubah file asli saya?

Tidak. Sampelnya membaca byte dari sebuah string, dan versi file hanya membaca masukan. Tulis ke nama file yang berbeda.
