---
id: ai-privacy-checklist
title: Daftar Periksa Pengaturan Privasi AI: Penyetelan 10 Menit
description: Daftar periksa pengaturan privasi AI untuk ChatGPT, Claude, dan Gemini. Tinjau pelatihan, memori, riwayat, dan berbagi dalam sekitar sepuluh menit.
date: 2026-12-09
publish_at: 2026-12-09T03:00
order: 126
category: basics
tags: privasi|pengaturan|keamanan
tagkeys: ai-privacy|data-security|checklist
flow: Buka pengaturan>Cek pelatihan>Tinjau memori>Bersihkan riwayat>Atur kebiasaan
glance: Waktu=Sekitar sepuluh menit|Mencakup=ChatGPT, Claude, Gemini|Gagasan kunci=Pengaturan plus kebiasaan
anchors: daftar periksa pengaturan privasi AI|pengaturan privasi AI|pengaturan privasi ChatGPT|daftar periksa privasi AI
sources: OpenAI Help: Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt;;Claude Privacy Center: Is my data used for model training?|https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training;;Google Gemini Help: Gemini Apps Activity|https://support.google.com/gemini/answer/13278892;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: safety, hallucination, prompts
level: Pemula
value: Skrip penyamaran lokal siap salin dan tabel klasifikasi data hijau/kuning/merah, dibangun di atas rincian pengaturan yang kami verifikasi ulang pada halaman bantuan penyedia pada 2026-12-02.
verified: 2026-12-02
format: checklist
opening: myth
---

Mitosnya begini: "Saya sudah mematikan pelatihan, jadi chat saya privat." Mematikan peningkatan model hanya mengubah cara percakapan berikutnya boleh dipakai. Ia tidak menghapus chat yang sudah tersimpan, tidak menyembunyikannya dari semua sistem, dan tidak melindungi akun yang bisa dimasuki orang lain. **Daftar periksa pengaturan privasi AI** ini adalah penyetelan sepuluh menit untuk akun yang sudah Anda punya, dikelompokkan supaya bisa dicentang satu per satu. Nama menu dan pengaturan bawaan sering berubah, jadi anggap langkah-langkahnya sebagai kata kunci pencarian dan konfirmasi di halaman bantuan resmi yang terbaru.

Tidak ada pengaturan yang membuat berbagi data sensitif bebas risiko. Langkah privasi terbaik tetap tidak menempelkan sesuatu yang bocornya tak sanggup Anda tanggung. Panduan [memakai AI dengan aman](@guide:safety) dan artikel [apakah ChatGPT aman](@guide:is-chatgpt-safe) membahas pola pikir itu.

## Daftar periksanya

Nyalakan pengatur waktu dan kerjakan setiap kelompok untuk tiap asisten yang Anda pakai.

### Kelompok 1: Akun

- [ ] Saya tahu ini akun pribadi, kantor, atau sekolah. Paket bisnis dan enterprise sering diatur ketentuan terpisah, dan administrator bisa mengendalikan sebagian pengaturan.
- [ ] Akun memakai kata sandi kuat dan unik serta verifikasi dua langkah.
- [ ] Saya menghapus tautan berbagi yang tidak lagi diperlukan.
- [ ] Saya meninjau aplikasi, plugin, dan ekstensi browser yang tersambung, lalu mencabut yang tidak dipakai.

### Kelompok 2: Pelatihan dan memori

- [ ] Saya menemukan pengaturan pelatihan atau "improve the model" dan memilihnya dengan sadar.
- [ ] Saya menemukan pengaturan memori dan memutuskan apakah ingin personalisasi antarchat.
- [ ] Saya tahu mana mode chat sementara atau incognito, dan memakainya untuk pertanyaan sensitif sekali pakai.

### Kelompok 3: Riwayat

- [ ] Saya menentukan berapa lama chat boleh tersimpan, dan mengatur hapus otomatis bila tersedia.
- [ ] Saya menghapus chat lama yang berisi data pribadi.
- [ ] Saya paham menghapus chat berarti hilang dari tampilan saya, belum tentu langsung hilang di mana-mana.

### Kelompok 4: Kebiasaan

- [ ] Saya menulis daftar larangan tempel: kata sandi, nomor kartu dan KTP, data kesehatan, dan apa pun yang wajib saya lindungi.
- [ ] Saya menyamarkan nama, alamat, dan nomor rekening sebelum menempel (skrip di bawah).
- [ ] Saya hanya menempel paragraf yang relevan, bukan seluruh berkas.
- [ ] Saya memasang pengingat untuk mengulang ini beberapa bulan lagi.

## Letak pengaturan di tiap asisten

Nama di bawah berasal dari halaman bantuan penyedia saat artikel ini ditulis, tetapi pernah berganti nama sebelumnya.

| Asisten | Cari di | Kata halaman bantuan | Sumber |
| --- | --- | --- | --- |
| ChatGPT | Settings, Data controls | Pada workspace pribadi Free, Plus, dan Pro, berbagi untuk peningkatan model aktif secara bawaan; matikan "Improve the model for everyone" dan riwayat tetap ada. Memori adalah kontrol terpisah. Chat sementara melewati riwayat, memori, dan peningkatan model, tetapi bisa disimpan hingga 30 hari untuk keamanan. | [OpenAI](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) |
| Claude | Pengaturan Privacy | Pada paket konsumen (Free, Pro, Max) Anda memilih apakah chat dan sesi coding boleh meningkatkan Claude (disebut Model Improvement). Chat Incognito tidak dipakai walau opsinya aktif. Percakapan yang ditandai tetap bisa dipakai untuk keamanan. Claude for Work dan API punya ketentuan terpisah. | [Anthropic](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) |
| Gemini | Gemini Apps Activity (Keep Activity) | Mengatur apakah percakapan disimpan di akun Google Anda. Bawaan bergantung akun dan wilayah. Saat dimatikan, percakapan masih bisa disimpan untuk jangka terbatas. Ada hapus otomatis dan "matikan lalu hapus". Akun kantor atau sekolah mungkin tidak bisa mengubahnya. | [Google](https://support.google.com/gemini/answer/13278892) |

## Apa yang dilakukan dan tidak dilakukan tiap kontrol

| Kontrol | Biasanya melakukan | Tidak melakukan |
| --- | --- | --- |
| Menolak pelatihan | Menghentikan chat berikutnya dipakai untuk meningkatkan model | Menghapus data yang sudah dipakai atau tersimpan |
| Memori dimatikan | Menghentikan personalisasi antarchat | Menghapus chat lama dengan sendirinya |
| Chat sementara atau incognito | Melewati memori dan pemakaian pelatihan | Membuat isinya tak terlihat oleh semua sistem |
| Menghapus chat | Menghilangkannya dari tampilan dan riwayat | Menjamin terhapus seketika di mana-mana |
| Keamanan akun yang kuat | Melindungi dari orang yang masuk sebagai Anda | Mengatur apa yang penyedia lakukan dengan data |

## Lebih dalam: golongkan dulu, lalu samarkan

Pengaturan hanya berguna bila Anda tahu apa yang dilindungi. Aturan tiga warna memutuskannya dalam hitungan detik.

| Warna | Contoh | Aturan |
| --- | --- | --- |
| Hijau | Teks publik, tulisan Anda sendiri yang sudah terbit | Tempel bebas |
| Kuning | Catatan internal, nama, draf, apa pun tentang pelanggan | Samarkan, pakai mode sementara, atau pakai akun kerja yang disetujui |
| Merah | Kata sandi, nomor kartu dan KTP, data kesehatan, data yang diatur hukum atau kontrak | Jangan pernah tempel ke chat konsumen |

Skrip Python ini menyamarkan pola yang jelas di komputer Anda sendiri sebelum Anda menempel. Simpan sebagai `scrub.py` lalu jalankan `python3 scrub.py < draf.txt`.

```python
import re, sys

# Urutan penting: nomor kartu dulu agar pola telepon tidak memakannya.
PATTERNS = [
    ("EMAIL", r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    ("KARTU", r"\b(?:\d[ -]?){13,19}\b"),
    ("IBAN", r"\b[A-Z]{2}\d{2}[A-Z0-9]{11,30}\b"),
    ("TELEPON", r"\+?\d[\d\s().-]{7,}\d"),
]

text = sys.stdin.read()
for label, pattern in PATTERNS:
    text = re.sub(pattern, f"[{label}]", text)
print(text, end="")
```

Skrip ini tidak menangkap nama, alamat jalan, atau rahasia dalam teks bebas, jadi baca hasilnya sebelum menempel. Ia jaring pengaman, bukan jaminan.

Hal yang sering mengejutkan, dari halaman penyedia di atas, dicek 2026-12-02 (ketentuan berubah):

- **Sementara tidak berarti nol penyimpanan.** OpenAI menyebut chat sementara bisa disimpan hingga 30 hari untuk keperluan keamanan, walau tidak dipakai meningkatkan model.
- **Tombol umpan balik bisa menyalin seluruh percakapan.** Halaman Anthropic menyebut jempol naik atau turun menyimpan percakapan terkait hingga lima tahun.
- **Menyimpan chat sementara mengubah statusnya.** OpenAI mencatat chat sementara yang disimpan mengikuti pengaturan biasa Anda.
- **Konten tempelan bisa membawa instruksi.** Teks tersembunyi di dokumen atau halaman web dapat mengarahkan asisten, risiko yang disebut prompt injection. Periksa juga jawabannya; [panduan halusinasi](@guide:hallucination) menunjukkan caranya, dan apa yang Anda tulis sebelumnya tetap ada di konteks percakapan ([panduan jendela konteks](@guide:context)).

Bila memakai AI di kantor, ikuti kebijakan kantor lebih dulu. Untuk prompt yang menghindari data pribadi sejak awal, lihat [panduan prompt](@guide:prompts) dan [panduan prompt engineering](@guide:prompt-engineering-guide). [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) adalah rujukan netral untuk berpikir tentang risiko.

**Kapan ini tidak berlaku:** Pada akun kantor atau sekolah yang dikelola, kebijakan dan kontrak administrator mengalahkan sakelar pribadi, jadi tanyakan mereka dulu. Dan tidak ada pengaturan yang menolong bila orang lain masuk ke akun Anda, jadi verifikasi dua langkah didahulukan.

## Jalankan penyetelan sekarang

Cetak atau simpan [daftar periksa keamanan AI](@res:safety) gratis, buka pengaturan tiap asisten, dan centang kelompok-kelompoknya selagi pengatur waktu berjalan.

## Poin penting

- Privasi punya dua sisi: pengaturan penyedia dan apa yang Anda pilih untuk ditempel.
- Cari pengaturan pelatihan, memori, riwayat, dan mode chat sementara di tiap asisten.
- Menolak pelatihan memengaruhi pemakaian berikutnya dan tidak menghapus semuanya.
- Jenis akun penting: akun kantor dan sekolah mengikuti aturan berbeda.
- Samarkan data pribadi sebelum menempel, dan tinjau pengaturan beberapa bulan sekali.

## Pertanyaan yang sering diajukan

### Bagaimana menghentikan ChatGPT melatih diri dari chat saya?

Di pengaturan Data controls ChatGPT, matikan opsi untuk meningkatkan model bagi semua orang. Temporary Chat juga dijelaskan tidak dipakai untuk pelatihan. Cek halaman bantuan OpenAI yang terbaru karena nama menu berubah.

### Apakah mematikan pelatihan menghapus percakapan lama saya?

Tidak. Umumnya itu memengaruhi pemakaian percakapan berikutnya, dan chat tersimpan tetap ada sampai Anda menghapusnya. Menghapus adalah langkah terpisah.

### Apakah mode incognito atau sementara sepenuhnya privat?

Tidak. Mode ini biasanya melewati memori dan pemakaian peningkatan model, tetapi penyedia tetap bisa memproses percakapan untuk menjawab, dan aturan tinjauan keamanan bisa berlaku. Jangan anggap itu izin menempel rahasia.

### Apakah akun AI kantor atau sekolah berbeda?

Sering ya. Paket bisnis dan pendidikan biasanya punya ketentuan data terpisah, dan administrator bisa mengatur pengaturannya. Tanya tim IT atau baca dokumentasi paketnya.

### Apa yang tidak boleh ditempel ke chat AI?

Kata sandi, nomor rekening keuangan, nomor identitas resmi seperti KTP, data rahasia klien, dan apa pun yang wajib Anda lindungi secara hukum atau kontrak. Bila ragu, samarkan atau jangan ikut sertakan.
