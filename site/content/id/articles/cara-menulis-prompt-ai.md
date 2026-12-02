---
id: prompts
title: Cara Menulis Prompt AI yang Benar: 7 Kebiasaan Efektif
description: Cara menulis prompt AI yang benar lewat tujuh kebiasaan praktis, contoh sebelum-sesudah, template, dan cara memperbaiki jawaban lemah.
date: 2026-11-21
order: 4
resource: prompts
related: tokens, agents, free-workflow
---

Prompt adalah teks yang kamu berikan kepada model AI untuk menyampaikan apa yang kamu inginkan. Prompt yang bagus bukan mantra ajaib atau frasa rahasia. Prompt yang bagus adalah **instruksi yang jelas dengan konteks yang cukup**, hal yang sama yang akan kamu berikan kepada rekan kerja baru yang cakap tetapi belum tahu apa-apa soal situasimu. Panduan ini membahas **cara menulis prompt AI yang benar** lewat tujuh kebiasaan yang meningkatkan hasil di asisten besar mana pun, sebuah template yang bisa kamu pakai ulang, dan cara sederhana untuk memperbaiki jawaban yang mengecewakan.

## Mengapa prompt penting

Model memprediksi balasan yang berguna dari teks yang ia terima. Kalau permintaanmu kabur, model harus menebak audiens, panjang, format, dan tujuannya, dan tebakannya sering berbeda dari yang ada di kepalamu. Solusinya jarang berupa "kata-kata yang lebih cerdik". Biasanya solusinya adalah **informasi yang lebih spesifik**.

## Kebiasaan 1: Sebutkan tujuan dan audiens

Lemah: "Jelaskan token."

Lebih baik: "Jelaskan apa itu token kepada pemilik usaha kecil yang belum pernah memakai API AI. Ia ingin mengerti mengapa tagihannya naik."

Menyebut pembaca memberi tahu model apa yang perlu disertakan, apa yang dilewatkan, dan nada apa yang dipakai. Menyebut tujuan memberi tahu seperti apa jawaban yang baik.

## Kebiasaan 2: Berikan konteks yang tidak mungkin diketahui model

Model tidak tahu perusahaanmu, file-filemu, batasan-batasanmu, atau apa yang kamu coba kemarin. Tambahkan fakta yang penting:

- siapa kamu dan untuk apa tugas ini
- latar belakang yang relevan, ditempel atau diringkas
- batasan seperti anggaran, tenggat, alat, atau jumlah kata
- apa yang sudah kamu coba

Namun jangan menempelkan semuanya. Teks berlebih memakan [token](@guide:tokens) dan bisa mengalihkan perhatian. Sertakan apa yang dibutuhkan oleh orang luar yang cerdas.

## Kebiasaan 3: Katakan persis seperti apa output yang diinginkan

Jelaskan formatnya: tabel, lima poin, email 150 kata, JSON dengan field bernama, rencana bernomor. Kalau kamu ingin urutan atau judul tertentu, sebutkan daftarnya.

Lemah: "Beri saya ide untuk newsletter."

Lebih baik: "Beri saya 8 ide topik newsletter untuk fotografer pemula. Tampilkan dalam tabel dengan tiga kolom: judul, sudut pandang satu kalimat, dan alasan pembaca akan membukanya."

## Kebiasaan 4: Tunjukkan contoh

Satu atau dua contoh gaya atau struktur yang kamu inginkan sering kali mengalahkan berparagraf-paragraf deskripsi. Teknik ini disebut **few-shot prompting**.

```
Tulis ulang nama produk dengan gaya ini:
Input: "Blender Super Mega 3000"
Output: "Blender 3000 - senyap, teko 1,5 L"
Input: "Penyedot Debu Ultra Bersih X"
Output:
```

Pastikan contohmu sesuai dengan yang benar-benar kamu inginkan, karena model akan menyalin polanya, termasuk pola yang tidak disengaja.

## Kebiasaan 5: Pecah tugas besar menjadi langkah-langkah

Permintaan besar yang kusut menghasilkan jawaban yang kacau. Bagi pekerjaannya:

1. Minta kerangka.
2. Tinjau dan koreksi.
3. Minta setiap bagian satu per satu.
4. Minta penyuntingan akhir berdasarkan checklist.

Kamu juga bisa meminta model merencanakan dulu: "Sebelum menulis, daftar langkah yang akan kamu ambil dan informasi apa saja yang masih kurang." Membiarkan model bertanya sering menghemat beberapa putaran revisi.

## Kebiasaan 6: Tentukan arti "bagus"

Beri model kriteria yang bisa ia periksa: "Gunakan hanya fakta dalam teks di bawah", "Jaga agar kalimat kurang dari 20 kata", "Sebutkan nomor paragraf untuk setiap klaim", "Kalau kamu tidak yakin, katakan saja, jangan menebak."

Instruksi terakhir itu penting. Model bahasa bisa menghasilkan teks yang meyakinkan tetapi salah. Meminta mereka memisahkan fakta dari asumsi, dan memverifikasi sendiri klaim yang penting, adalah bagian dari memakai AI secara bertanggung jawab.

## Kebiasaan 7: Iterasi seperti seorang editor

Prompt pertamamu adalah draf. Baca jawabannya, temukan celahnya, dan balas dengan perbaikan yang tepat sasaran:

- "Lebih pendek, dan hilangkan istilah teknisnya."
- "Pertahankan bagian 1 dan 3, tulis ulang bagian 2 untuk pemula."
- "Kamu mengasumsikan audiens Amerika. Pembacanya ada di Indonesia."

Umpan balik yang spesifik mengalahkan "coba lagi". Kalau percakapan jadi panjang dan berantakan, mulai chat baru dengan ringkasan singkat tentang apa yang sudah kamu pelajari. Lihat panduan kami tentang [jendela konteks](@guide:context) untuk mengetahui mengapa cara ini membantu.

## Template prompt yang bisa dipakai ulang

Salin ini dan isi bagian dalam kurung siku:

```
Peran: Kamu adalah [peran] yang membantu [audiens].
Tujuan: [untuk apa hasil ini].
Konteks: [fakta, materi yang ditempel, batasan].
Tugas: [hal spesifik yang harus dikerjakan].
Format: [struktur, panjang, nada].
Standar kualitas: [aturan yang harus diikuti; katakan jika tidak yakin].
```

Kamu tidak perlu semua baris setiap kali. Permintaan singkat dengan tujuan dan format yang jelas pun sudah mengalahkan sebagian besar prompt satu baris.

## Contoh: dari prompt lemah ke prompt kuat

Prompt lemah: "Tulis email untuk pelanggan."

Prompt yang diperbaiki dengan kebiasaan di atas: "Kamu membantu tim layanan pelanggan toko online kecil. Tulis email 120 kata kepada pelanggan yang paketnya terlambat tiga hari. Nada: ramah dan jujur. Sertakan permintaan maaf, penyebab keterlambatan yang disebut secara umum, dan satu langkah berikutnya yang jelas. Jangan menjanjikan tanggal yang belum pasti. Kalau ada informasi yang kurang, ajukan pertanyaan dulu."

Prompt kedua menyebut tujuan, audiens, batasan, format, dan standar kualitas, sehingga model tidak perlu menebak. Perhatikan bahwa prompt itu tidak memakai kata-kata ajaib, hanya informasi yang spesifik.

## Memperbaiki jawaban yang lemah: diagnosis cepat

| Gejala | Kemungkinan penyebab | Perbaikan |
| --- | --- | --- |
| Terlalu umum | Audiens atau konteks kurang | Tambahkan untuk siapa dan skenario yang konkret |
| Format salah | Format tidak disebutkan | Tentukan struktur dan panjang |
| Terlalu panjang | Tanpa batas panjang | Tetapkan jumlah kata atau jumlah butir |
| Fakta karangan | Model menebak | Berikan teks sumber, minta jawab "tidak tahu" jika ragu |
| Aturan diabaikan | Aturan terkubur di prompt yang panjang | Pindahkan ke akhir, buat singkat dan eksplisit |
| Tidak konsisten antarproses | Instruksi kabur | Tambahkan contoh dan checklist |

## Apakah kata-kata ajaib membantu?

Frasa seperti "tarik napas dalam-dalam" atau "kamu adalah ahli terbaik di dunia" sebagian besar hanyalah cerita rakyat. Instruksi peran memang bisa membantu model memilih kosakata dan tingkat bahasa, tetapi tugas yang konkret, konteks, dan format jauh lebih berpengaruh. Uji perubahan pada tugasmu sendiri, jangan percaya begitu saja pada tips viral.

## Dasar keamanan dan privasi

Jangan menempelkan kata sandi, data pelanggan yang bersifat pribadi, atau dokumen rahasia ke sebuah alat kecuali kamu memahami dan menerima kebijakan datanya. Periksa pengaturan aplikasi yang kamu pakai tentang apakah percakapan boleh dipakai untuk meningkatkan model.

## Poin-poin penting

- Spesifik mengalahkan cerdik: tujuan, audiens, konteks, format, dan standar kualitas.
- Contoh mengajarkan gaya lebih cepat daripada deskripsi.
- Pecah pekerjaan besar menjadi langkah-langkah dan iterasi dengan umpan balik yang tepat sasaran.
- Minta model menandai ketidakpastian, dan verifikasi sendiri fakta yang penting.
- Simpan prompt yang berhasil sebagai template.

Unduh template prompt dan lembar contekan diagnosis gratis di bawah agar kebiasaan-kebiasaan ini selalu ada di tanganmu.

## Tanya Jawab (FAQ)

### Seberapa panjang sebaiknya sebuah prompt?

Sepanjang yang diperlukan untuk memuat tujuan, konteks esensial, dan format, dan tidak lebih. Prompt yang singkat dan tepat mengalahkan prompt yang panjang tapi kabur.

### Haruskah saya bersikap sopan kepada AI?

Kesopanan tidak wajib demi hasil. Instruksi yang jelas lebih penting. Pakai nada apa pun yang membuatmu konsisten dan timmu nyaman.

### Apakah prompt bekerja sama di semua model?

Kebiasaannya berlaku luas, tetapi model berbeda dalam gaya dan kekuatannya. Kalau sebuah prompt hasilnya kurang baik, uji perubahan kecil pada model spesifik yang kamu pakai.

### Apa beda system prompt dan user prompt?

System prompt menetapkan aturan tetap dan peran untuk seluruh percakapan, biasanya dipasang oleh aplikasi atau developer. User prompt adalah permintaanmu saat itu. Keduanya dihitung dalam jendela konteks.

### Bisakah AI menulis prompt saya?

Bisa. Kamu dapat meminta model mengubah ide kasar menjadi prompt terstruktur atau mengajukan pertanyaan klarifikasi lebih dulu. Tinjau hasilnya dan ujilah sebelum mengandalkannya.
