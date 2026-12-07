---
id: spot-ai-images
title: Cara Mengetahui Apakah Gambar Dibuat AI (dan Batasannya)
seo_title: Cara Mengetahui Gambar Buatan AI
description: Periksa apakah gambar buatan AI: sumber, Content Credentials, label IPTC, detektor watermark, petunjuk visual, dan batas arti hasil negatif.
order: 218
category: workflows
tags: gambar AI|asal-usul konten|verifikasi
tagkeys: ai-images|content-provenance|verification
flow: Cari sumber>Baca asal-usul>Periksa watermark>Amati piksel>Putuskan
glance: Langkah awal terbaik=cari sumbernya|Hasil nihil membuktikan=sangat sedikit|Ragu=jangan dibagikan
anchors: cara mengetahui gambar buatan AI|mengenali gambar AI|apakah foto ini AI|cek Content Credentials
sources: C2PA: explainer|https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html;;C2PA: FAQ|https://c2pa.org/faqs/;;Google: verify AI-generated content in Gemini|https://support.google.com/gemini/answer/16722517;;IPTC: photo metadata user guide|https://www.iptc.org/std/photometadata/documentation/userguide/;;FBI IC3: generative AI and fraud|https://www.ic3.gov/PSA/2024/PSA241203
related: safety, hallucination, ai-crawlers, free-ai-image-generators, ai-privacy-checklist, voice-clone-scams
level: Pemula
value: Tabel arti temuan dan nihil untuk tiap pemeriksaan serta skrip offline yang mencari penanda asal-usul, dengan batasannya dijelaskan terang.
format: checklist
opening: direct-answer
date: 2027-02-09
publish_at: 2027-02-09T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Anda tidak bisa mengetahui secara andal apakah sebuah gambar dibuat AI hanya dengan melihatnya. Pendekatan paling berguna adalah menggabungkan empat pemeriksaan, dengan urutan ini: **cari dari mana gambar itu berasal**, **baca data asal-usul (provenance) di dalam berkas**, **tanyakan pada detektor watermark yang mencakup alat yang kemungkinan dipakai**, dan baru setelah itu **cari cacat visual**. Hasil positif dari sinyal yang tepercaya bisa memberi tahu sesuatu. Hasil negatif hampir tidak pernah membuktikan gambarnya asli.

Jadi jawaban jujur untuk "apakah ini AI?" sering kali "saya tidak bisa memastikan". Itu tetap berguna: jika sebuah gambar dimaksudkan agar Anda membayar, membagikan, atau panik, ketidakmampuan mengonfirmasinya sudah cukup menjadi alasan untuk menunggu.

## Apa yang bisa dan tidak bisa diberitahukan tiap pemeriksaan

| Pemeriksaan | Temuan berarti | Nihil berarti |
| --- | --- | --- |
| Sumber asli | Pihak yang bertanggung jawab menerbitkannya, dengan konteks | Anda belum menemukannya |
| Content Credentials | Ada catatan bertanda tangan tentang asal dan penyuntingan | Tidak berarti apa-apa: sifatnya opsional dan bisa dihapus |
| Label sumber IPTC | Berkas menyatakan sumber AI | Tidak berarti apa-apa: label bisa tidak ada atau dihapus |
| Detektor watermark | Watermark yang dikenalnya ditemukan | Hanya bahwa watermark itu tidak terdeteksi |
| Pemeriksaan visual | Ada alasan untuk ragu | Tidak berarti apa-apa: gambar yang bersih tetap bisa hasil generator |

Baca kolom paling kanan dua kali. Di situlah sebagian besar kesalahan terjadi.

## Langkah 1: cari sumbernya sebelum memperbesar

Tanyakan siapa yang pertama mengunggahnya, kapan, dan apa yang mereka katakan ditampilkan gambar itu. Lakukan pencarian gambar terbalik di mesin pencari yang biasa Anda pakai. Cari salinan yang lebih awal, versi yang lebih besar, atau organisasi berita atau akun resmi yang bertanggung jawab atasnya.

Langkah ini juga menangkap masalah yang tidak akan ditangkap detektor AI mana pun: **foto asli dengan keterangan palsu**. Foto banjir lama yang disajikan sebagai banjir hari ini sama sekali bukan sintetis, tetapi tetap menyesatkan.

Jika klaimnya penting, terapkan kebiasaan yang sama seperti untuk jawaban teks. [Checklist cek fakta AI](@res:hallucination) adalah daftar singkat untuk itu.

## Langkah 2: baca data asal-usul

Sebagian kamera, editor, dan generator melampirkan **Content Credentials**, berdasarkan standar C2PA. [Penjelasan C2PA](https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html) menggambarkannya sebagai catatan asal-usul sebuah aset yang terikat secara kriptografis. Perubahan yang memutus kaitan antara catatan dan berkas dapat dideteksi.

Dokumen yang sama terang soal batasannya:

- Asal-usul saja tidak bisa memberi tahu apakah kontennya benar atau akurat.
- Riwayatnya bisa tidak lengkap, misalnya setelah disunting di alat yang tidak mencatatnya.
- Credentials bersifat opsional, jadi ketiadaannya tidak membuat gambar tidak dapat dipercaya.

[FAQ C2PA](https://c2pa.org/faqs/) juga menyatakan data itu bisa terpisah dari berkas. Watermark tak kasatmata atau sidik jari dapat membantu memulihkannya, tetapi jangan mengandalkannya untuk setiap gambar.

Sinyal kedua yang lebih sederhana adalah bidang metadata bernama Digital Source Type. [Panduan metadata foto IPTC](https://www.iptc.org/std/photometadata/documentation/userguide/) menyatakan media buatan AI sebaiknya memakai nilai `trainedAlgorithmicMedia`. Itu pernyataan yang ditulis ke dalam berkas, bukan temuan forensik.

## Pemeriksaan lokal cepat dengan Python

Skrip ini mencari beberapa penanda teks tersebut di dalam berkas. Ia berjalan offline, hanya memakai pustaka standar, dan tidak mengunggah apa pun. Itu penting bila gambarnya bersifat pribadi.

```python
import sys
from pathlib import Path

# Byte strings worth noticing (compared in lower case).
MARKERS = {
    b"c2pa": "mentions c2pa",
    b"trainedalgorithmicmedia": "AI source label",
    b"compositewithtrainedalgorithmicmedia": "AI-composite label",
    b"compositesynthetic": "synthetic composite label",
}


def scan(data):
    low = data.lower()
    return [label for marker, label in MARKERS.items() if marker in low]


def report(name, data):
    found = scan(data)
    print(f"{name}: " + ("; ".join(found) if found else "no marker found (this proves nothing)"))
    return found


if len(sys.argv) > 1:
    for arg in sys.argv[1:]:
        report(arg, Path(arg).read_bytes())
else:
    # Self-test on made-up bytes. These are not real image files.
    a = report("demo-labelled", b"....Iptc4xmpExt:DigitalSourceType=trainedAlgorithmicMedia....")
    b = report("demo-credentials", b"....jumb....c2pa....")
    c = report("demo-stripped", b"....pixels only....")
    assert a == ["AI source label"] and b == ["mentions c2pa"] and c == []
```

Simpan sebagai `scan_marks.py`. Jalankan `python3 scan_marks.py photo.jpg` pada berkas Anda, atau jalankan tanpa argumen untuk uji mandiri, yang mencetak:

```text
demo-labelled: AI source label
demo-credentials: mentions c2pa
demo-stripped: no marker found (this proves nothing)
```

Pahami dengan tepat arti sebuah temuan. Skrip ini **tidak memverifikasi tanda tangan apa pun**. Ia hanya melihat bahwa huruf-huruf tertentu muncul di suatu tempat dalam berkas. Siapa pun bisa mengetik huruf itu ke dalam berkas, dan data yang terkompresi atau disimpan di tempat lain akan terlewat. Anggap temuan sebagai alasan untuk memeriksa credentials dengan verifikator yang semestinya.

Bekerjalah pada berkas asli bila bisa. Tangkapan layar adalah gambar baru dari layar, jadi jangan berharap ia membawa metadata berkas asli. Mintalah berkasnya langsung dari pengirim.

## Langkah 3: pakai detektor watermark, dengan tahu cakupannya

Google menanamkan watermark tak kasatmata bernama SynthID ke dalam konten dari model AI-nya, dan aplikasi Gemini bisa memeriksanya. Menurut [halaman bantuan Google](https://support.google.com/gemini/answer/16722517):

- Pemeriksaan watermark hanya mengenali konten yang dibuat dengan alat AI Google.
- Jika SynthID tidak terdeteksi, sistem AI lain tetap mungkin membuat gambar itu.
- Hasilnya bisa tidak konklusif, misalnya bila detail terlalu sedikit untuk membawa watermark atau suntingannya sangat kecil.
- Gemini juga bisa membaca Content Credentials versi 2.2 ke atas dari produk yang terdaftar; metadata yang disimpan jarak jauh tidak didukung.
- Ada batas ukuran berkas dan kuota harian.

Jadi "Gemini tidak menemukan SynthID" adalah pernyataan yang sempit, bukan surat bersih. Mengunggah juga berarti mengirim berkas ke pihak ketiga. Jangan mengunggah KTP, citra medis, atau foto pribadi orang lain tanpa berpikir; lihat [checklist pengaturan privasi AI](@guide:ai-privacy-checklist).

Situs yang menjanjikan satu skor "probabilitas AI" patut disikapi hati-hati. Tanyakan pada generator mana mereka diuji, apa yang mereka lakukan pada berkas yang diubah ukuran atau dikompres ulang, dan di mana buktinya diterbitkan. Jika Anda tidak bisa mengetahuinya, jangan anggap skor itu sebagai bukti.

## Langkah 4: amati gambarnya, sebagai langkah terakhir

[Pengumuman publik FBI tentang penipuan dengan AI generatif](https://www.ic3.gov/PSA/2024/PSA241203) menyarankan mencari ketidaksempurnaan seperti tangan atau kaki yang terdistorsi, gigi atau mata yang tidak realistis, wajah aneh, aksesori yang tidak realistis, bayangan yang tidak akurat, watermark, dan gerakan janggal dalam video.

Urutan praktis untuk gambar diam:

1. Tangan, telinga, gigi, dan mata.
2. Teks pada papan, lencana, dan kemasan.
3. Bayangan dan pantulan: apakah sepakat tentang posisi cahaya?
4. Tepian tempat rambut, kacamata, atau perhiasan bertemu latar.
5. Detail yang berulang atau meleleh pada kerumunan dan pola.

Ini petunjuk, bukan tes. Foto asli bisa terlihat aneh karena motion blur, filter, kompresi, atau pengaturan kecantikan. Generator terus berubah, jadi cacat yang dulu umum mungkin tidak muncul pada gambar berikutnya yang Anda lihat. Jika ingin memahami bagaimana gambar semacam ini dihasilkan, baca panduan [generator gambar AI gratis](@guide:free-ai-image-generators).

## Contoh pengambilan keputusan

Bayangkan sebuah foto terusan tentang jembatan runtuh di kota Anda, disertai permintaan untuk membagikannya sekarang.

- Anda mencari dan tidak menemukan otoritas setempat atau media berita yang melaporkannya.
- Berkasnya tidak punya credentials, yang tidak memberi tahu apa-apa.
- Pemeriksaan watermark tidak melaporkan apa pun, yang hanya menyingkirkan apa yang bisa dilihat pemeriksaan itu.
- Satu pagar tampak bengkok dengan cara aneh, yang bisa jadi kerusakan, kompresi, atau hasil generator.

Kesimpulan yang benar adalah **belum terverifikasi**. Jangan bagikan. Anda tidak perlu membuktikan gambar itu palsu untuk menolak meneruskannya.

## Ketika menyangkut uang atau keselamatan

Gambar palsu sering menjadi bagian dari penipuan: "kerabat" di rumah sakit, "paket" dengan foto kerusakan, profil orang yang belum pernah Anda temui. Dalam kasus seperti itu, berhentilah menganalisis piksel dan verifikasi orangnya lewat saluran yang sudah Anda percayai. Panduan [panggilan penipuan dengan suara AI dan deepfake](@guide:voice-clone-scams) menjelaskan cara menyiapkannya bersama keluarga.

Untuk kebiasaan sehari-hari seputar alat AI, [panduan memakai AI dengan aman](@guide:safety) dan [Checklist Pemakaian AI yang Aman](@res:safety) yang bisa dicetak adalah pendamping yang baik. Jika Anda sendiri menerbitkan gambar, sebutkan bila AI membuat atau mengubahnya; [pengungkapan konten AI](@page:ai) kami menunjukkan salah satu cara menyatakannya.

## Lebih dalam: pemeriksaan tanda tangan versus tebakan

Dua jenis alat mudah tertukar. **Verifikator asal-usul** memeriksa tanda tangan: apakah catatan ini ditandatangani, dan apakah masih cocok dengan berkasnya? **Detektor** memperkirakan sesuatu dari konten atau mencari tanda tersembunyi. Yang pertama bisa tegas tentang catatannya, tetapi tidak berkata apa pun tentang berkas yang tidak memilikinya. Yang kedua bisa mencakup berkas tanpa metadata, tetapi hanya sejauh jangkauan metodenya.

Bahkan tanda tangan yang valid masih menyisakan pertanyaan: apakah Anda memercayai penandatangannya, dan apa tepatnya yang mereka nyatakan? Penjelasan C2PA hanya mengatribusikan kepada penandatangan pernyataan tertentu yang tercantum, dan menyatakan bahwa identitas tidak dicakup oleh spesifikasi inti dengan sendirinya. Baca apa isi catatannya, jangan berhenti pada lencananya.

## Poin penting

- Mulai dari sumber, bukan piksel.
- Temuan bisa memberi informasi; hasil nihil membuktikan sangat sedikit.
- Ketahui generator mana yang dicakup sebuah detektor.
- Ketika seseorang menginginkan uang atau tindakan mendesak, verifikasi orangnya, bukan gambarnya.

## Pertanyaan yang sering diajukan

### Adakah alat yang bisa memastikan sebuah foto asli?

Tidak dari ketiadaan sinyal. Asal-usul yang valid dari penandatangan yang Anda percayai bisa mendukung dari mana sebuah berkas berasal. Itu tetap tidak membuktikan bahwa adegannya berarti seperti yang diklaim keterangannya.

### Apakah penghapusan metadata berarti ada yang disembunyikan?

Belum tentu. Metadata bisa hilang lewat penyalinan biasa, tangkapan layar, atau pemrosesan. Data yang hilang hanyalah data yang hilang.

### Bisakah saya memercayai mata sendiri untuk wajah?

Gunakan untuk memunculkan keraguan, bukan untuk memutuskan. Verifikasi sumbernya, dan untuk permintaan dari orang yang Anda kenal, telepon mereka di nomor yang sudah tersimpan.

### Apa yang sebaiknya saya tulis jika tidak bisa memutuskan?

Katakan "Saya tidak bisa memverifikasi gambar ini" dan cantumkan apa saja yang sudah Anda periksa. Itu lebih berguna daripada tebakan yang percaya diri.
