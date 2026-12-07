---
id: ai-translation
title: Terjemahkan Dokumen dengan AI, Istilah Konsisten
description: Tetapkan glosarium dulu, terjemahkan per bagian dengan glosarium terlampir, lalu cek istilah dan angka dengan kode. Ada pemeriksa offline.
order: 222
category: workflows
tags: terjemahan AI|glosarium|dokumen
tagkeys: ai-translation|glossary|documents
flow: Ekstrak teks>Sepakati glosarium>Terjemahkan per bagian>Cek dengan kode>Tinjauan manusia
glance: Alat inti=glosarium yang disetujui|Cek=istilah, angka, placeholder|Tetap perlu=pembaca bahasa sasaran
anchors: terjemahkan dokumen dengan AI|glosarium terjemahan AI|terjemahan istilah konsisten|penerjemahan dokumen AI
sources: DeepL API: glossaries|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation: glossaries|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: Pemula
value: Rutinitas yang mengutamakan glosarium dan pemeriksa stdlib teruji yang menangani istilah bertumpang tindih serta melaporkan istilah hilang, angka berubah, dan placeholder lenyap.
format: mistakes
opening: mistake
date: 2027-02-15
publish_at: 2027-02-15T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---
Kesalahan paling umum adalah menempelkan dokumen panjang ke jendela chat lalu minta terjemahan, tanpa daftar kata. Untuk **menerjemahkan dokumen dengan AI** dengan istilah yang konsisten, lakukan empat hal: sepakati glosarium sebelum mulai, kirim glosarium yang relevan bersama tiap bagian, cek istilah dan angka pada hasil dengan kode, dan minta orang yang membaca bahasa sasaran meninjaunya. Glosarium adalah bagian yang sering dilewati, padahal itulah yang mencegah satu fitur produk muncul dengan tiga nama.

## Kesalahan 1: mulai tanpa glosarium

Model memilih kata yang masuk akal setiap kali. Masuk akal tidak sama dengan identik, apalagi jika dokumen diterjemahkan dalam beberapa permintaan. Tulis istilah yang tidak boleh berubah-ubah:

- nama produk, fitur, dan menu, termasuk yang tetap dalam bahasa asli;
- jabatan dan peran, seperti "owner" versus "administrator";
- kata hukum, medis, atau teknis yang sudah punya padanan yang disepakati di organisasi Anda;
- kata bermakna ganda, beserta makna yang Anda maksud.

Dua kolom cukup: istilah sumber, istilah sasaran. Simpan sebagai CSV agar bisa dibaca orang dan program. Anda bisa meminta model mengusulkan kandidat istilah dari sumbernya, tetapi orang yang paham bidangnya harus menyetujui tiap baris. Entri glosarium yang salah akan diulang dengan setia di mana-mana.

| Istilah sumber | Bahasa Prancis yang disetujui | Catatan |
| --- | --- | --- |
| workspace | espace de travail | Area bersama, bukan meja |
| billing account | compte de facturation | Jangan disingkat jadi "compte" |
| workspace owner | propriétaire de l'espace de travail | Peran dengan hak tambahan |

## Kesalahan 2: mengirim satu permintaan raksasa, atau kalimat terpisah-pisah

Satu permintaan raksasa sulit dicek dan bisa mentok batas output; lihat [apa itu token](@guide:tokens) dan [cara kerja jendela konteks](@guide:context). Kalimat tunggal kehilangan konteks yang menentukan arti "it" atau "charge". Pecah menurut judul atau bagian, pertahankan jeda paragraf, dan beri nomor pada file.

Prompt yang bisa Anda sesuaikan:

```text
<glossary>
workspace => espace de travail
billing account => compte de facturation
</glossary>
<document>
[one section of the source]
</document>
Translate the document into French for business customers.
Use the glossary target for every source term, adjusting only grammar such as agreement.
Keep paragraph breaks, numbers, dates and text in {curly braces} unchanged in meaning.
If a sentence is ambiguous or a term is missing from the glossary, list it after the translation.
```

[Panduan prompting Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) menyarankan tag bergaya XML untuk memisahkan instruksi dari input, menaruh dokumen panjang di dekat bagian atas, dan menjelaskan alasan di balik instruksi. Selengkapnya di [menulis prompt yang lebih jelas](@guide:prompts). Jika memanggil model lewat API, taruh aturan tetapnya di [system prompt](@guide:system-prompts).

## Kesalahan 3: menganggap glosarium alat bekerja seperti yang Anda kira

Layanan terjemahan khusus punya fitur glosarium, dengan aturan yang layak dibaca dulu. Poin berikut ada di halaman resmi pada 2026-12-05.

| Layanan | Isi halamannya |
| --- | --- |
| [DeepL API](https://developers.deepl.com/api-reference/multilingual-glossaries) | Satu glosarium berisi kamus, satu per pasangan bahasa, dan dipilih dengan `glossary_id`. Terjemahan dokumen dengan glosarium mewajibkan `source_lang`. Ukuran maksimum 10 MiB; bahasa Thai tidak didukung untuk glosarium. |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | Pencocokan secara bawaan peka huruf besar-kecil, dan ini bisa dimatikan. Glosarium CSV atau TSV satu arah punya dua kolom tanpa baris header. Istilah lebih dari 1024 byte diabaikan, dan stopword tertentu diabaikan. |

Ini API untuk developer. Aplikasi atau situs konsumen dari perusahaan yang sama bisa punya fitur berbeda, jadi cek halaman bantuan produk yang benar-benar Anda pakai. Paket, harga, dan bahasa yang didukung bisa berubah.

## Kesalahan 4: mengecek hanya dengan membacanya

Terjemahan yang lancar masih bisa membuang kalimat, mengubah 30 hari jadi 60, atau menukar nama peran. Skrip tidak bisa menilai gaya, tetapi bisa membandingkan hal yang bisa dihitung. Skrip di bawah hanya butuh Python 3.9 atau lebih baru, tanpa jaringan dan tanpa key. Skrip ini:

1. memuat glosarium dua kolom dan menolak duplikat atau sel kosong;
2. menghitung istilah panjang lebih dulu, agar "workspace" di dalam "workspace owner" tidak terhitung dua kali;
3. membandingkan angka dan `{placeholders}`;
4. mengecek paragraf demi paragraf, setelah memastikan jumlah paragrafnya sama.

Teks dinormalisasi dulu, karena huruf beraksen bisa disimpan sebagai satu karakter atau sebagai huruf ditambah tanda; [halaman unicodedata Python](https://docs.python.org/3/library/unicodedata.html) menjelaskan bentuk NFC yang dipakai di sini.

```python
import csv, io, re, unicodedata
from collections import Counter

def norm(text):
    return unicodedata.normalize("NFC", text).casefold()

def load_glossary(csv_text):
    terms = {}
    for row in csv.reader(io.StringIO(csv_text.lstrip("\ufeff")), strict=True):
        if not row:
            continue
        if len(row) != 2 or not row[0].strip() or not row[1].strip():
            raise ValueError(f"bad glossary row: {row}")
        source, target = norm(row[0].strip()), row[1].strip()
        if source in terms:
            raise ValueError(f"term listed twice: {row[0]}")
        terms[source] = target
    return terms

def find(term, text):
    pattern = r"(?<!\w)" + re.escape(norm(term)) + r"(?!\w)"
    return [m.span() for m in re.finditer(pattern, text)]

def count_terms(terms, text):
    """Count longest terms first, so a short term inside a long one is not counted again."""
    text, counts = norm(text), {}
    for term in sorted(terms, key=lambda t: len(norm(t)), reverse=True):
        spans = find(term, text)
        counts[term] = len(spans)
        for start, end in reversed(spans):
            text = text[:start] + "|" * (end - start) + text[end:]
    return counts

def numbers(text):
    return Counter(re.sub(r"[.,]", "", n) for n in re.findall(r"[0-9]+(?:[.,][0-9]+)*", text))

def check(glossary, source, target):
    problems = []
    if not target.strip():
        return ["empty translation"]
    wanted = count_terms(glossary, source)
    found = count_terms({norm(v) for v in glossary.values()}, target)
    need = Counter()
    for term, n in wanted.items():
        need[norm(glossary[term])] += n
    for translated, n in need.items():
        if found[translated] < n:
            problems.append(f"term '{translated}': expected {n}, found {found[translated]}")
    if numbers(source) != numbers(target):
        problems.append("numbers differ")
    if Counter(re.findall(r"\{[^{}]*\}", source)) != Counter(re.findall(r"\{[^{}]*\}", target)):
        problems.append("placeholders differ")
    return problems

def check_document(glossary, source_doc, target_doc):
    split = lambda doc: [p.strip() for p in re.split(r"\n\s*\n", doc) if p.strip()]
    source, target = split(source_doc), split(target_doc)
    if not source:
        return ["empty source"]
    if len(source) != len(target):
        return [f"paragraph count: source {len(source)}, translation {len(target)}"]
    return [f"paragraph {i}: {p}" for i, (s, t) in enumerate(zip(source, target), 1) for p in check(glossary, s, t)]

GLOSSARY = """workspace,espace de travail
billing account,compte de facturation
workspace owner,propriétaire de l'espace de travail"""
SOURCE = """Each workspace has one billing account.

The workspace owner can export {count} invoices within 30 days."""
GOOD = """Chaque espace de travail dispose d'un compte de facturation.

Le propriétaire de l'espace de travail peut exporter {count} factures sous 30 jours."""
BAD = """Chaque espace de travail dispose d'un compte client.

L'administrateur peut exporter {count} factures sous 60 jours."""

terms = load_glossary(GLOSSARY)
print("good:", check_document(terms, SOURCE, GOOD))
for line in check_document(terms, SOURCE, BAD):
    print("bad:", line)
assert check_document(terms, SOURCE, GOOD) == []
assert len(check_document(terms, SOURCE, BAD)) == 3

```

Simpan sebagai `check_terms.py` lalu jalankan `python3 check_terms.py`. Output dari eksekusi pada 2026-12-05:

```text
good: []
bad: paragraph 1: term 'compte de facturation': expected 1, found 0
bad: paragraph 2: term 'propriétaire de l'espace de travail': expected 1, found 0
bad: paragraph 2: numbers differ
```

Untuk memakainya pada file Anda, ganti tiga string contoh dengan isi glosarium, bagian sumber, dan bagian terjemahan Anda, lalu hapus dua baris `assert` yang hanya menguji contoh.

### Yang tidak ditangkap skrip

Skrip mencocokkan bentuk kata persis. Bentuk jamak, akhiran kasus, dan infleksi lain akan dilaporkan hilang meski benar, jadi cantumkan bentuk yang Anda perkirakan atau anggap laporannya daftar yang perlu dicek. Skrip tidak bekerja untuk bahasa yang ditulis tanpa spasi antarkata, seperti Jepang, Mandarin, atau Thai. Perbandingan angka mengabaikan titik dan koma agar 1,000.5 dan 1.000,5 cocok, yang juga berarti 1.5 dan 15 terlihat sama. Angka yang ditulis dengan kata, satuan yang dikonversi, dan tanggal yang diformat ulang butuh manusia.

## Kesalahan 5: melewati tinjauan manusia dan soal privasi

Minta peninjau memeriksa tempat yang kesalahannya paling mahal: negasi, jumlah, tenggat, kewajiban ("may" versus "must"), nama, dan judul. Meminta model menerjemahkan balik hasilnya bisa memunculkan "tidak" yang hilang, tetapi terjemahan balik yang enak dibaca tidak membuktikan terjemahannya benar. Model juga bisa menambah atau memperhalus isi, masalah yang dijelaskan di [halusinasi AI](@guide:hallucination). [Checklist cek fakta](@res:hallucination) kami berguna untuk tahap ini.

Sebelum mengunggah apa pun, tanyakan apakah dokumen itu boleh keluar dari organisasi Anda. Kontrak, berkas HR, dan informasi pasien sering kali tidak boleh. Lihat [memakai AI dengan aman](@guide:safety) dan simpan [checklist penggunaan AI yang aman](@res:safety) di dekat Anda.

Jika sumber Anda hasil pindaian, [ubah gambarnya menjadi teks](@guide:ocr-text) dan koreksi teks itu dulu. Jika Anda hanya butuh intinya, bukan terjemahan, [merangkum dokumen](@guide:ai-summarize-documents) adalah tugas yang berbeda dan lebih kecil.

## Lebih dalam: menjaga konsistensi antarversi

Perlakukan glosarium seperti kode sumber. Beri versi, catat siapa yang menyetujui tiap perubahan, dan simpan versi mana yang dipakai untuk tiap file terjemahan. Saat dokumen sumber direvisi, terjemahkan hanya bagian yang berubah, tetapi jalankan pemeriksa pada seluruh dokumen agar bagian lama dibandingkan dengan glosarium baru.

Untuk banyak file, kirim hanya baris glosarium yang istilah sumbernya muncul di bagian saat itu. Permintaan jadi pendek dan peninjau lebih mudah melihat aturan mana yang berlaku. Simpan pasangan terjemahan yang disetujui untuk beberapa paragraf sulit dan jalankan ulang saat Anda mengganti model atau prompt, seperti dijelaskan di [menguji jawaban AI](@guide:llm-eval).

Kapan pendekatan ini tidak cukup: terjemahan bersertifikat, tersumpah, atau yang diatur regulasi punya persyaratan sendiri, dan draf AI saja tidak memenuhinya. Tanyakan apa yang diterima lembaga penerima.

## Pertanyaan yang sering diajukan

### Bisakah AI menerjemahkan seluruh PDF dan mempertahankan tata letaknya?

Sebagian layanan menerjemahkan file dokumen langsung, tetapi hasilnya bergantung pada format dan produk. Cek beberapa halaman berisi tabel, catatan kaki, dan header sebelum mengandalkannya, serta bandingkan angka dengan aslinya.

### Seberapa besar glosarium saya seharusnya?

Mulai dari istilah yang akan benar-benar membingungkan jika berubah-ubah. Daftar pendek yang disetujui dan dirawat lebih berguna daripada daftar panjang yang tak pernah dicek.

### Mengapa model mengabaikan istilah glosarium?

Glosarium mungkin tertimbun di prompt panjang, istilahnya muncul dalam bentuk tata bahasa lain, atau dua entri bertentangan. Kirim entri lebih sedikit yang relevan, nyatakan bahwa itu wajib, dan cek hasilnya dengan kode.

### Lebih baik chatbot umum atau layanan terjemahan?

Tergantung pasangan bahasa dan teksnya. Terjemahkan halaman representatif yang sama dengan keduanya, lalu minta pembaca bahasa sasaran membandingkan tanpa tahu mana yang mana.
