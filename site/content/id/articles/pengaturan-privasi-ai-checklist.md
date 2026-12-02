---
id: ai-privacy-checklist
title: Pengaturan Privasi AI: Checklist 10 Menit
description: Checklist pengaturan privasi AI untuk ChatGPT, Claude, dan Gemini: kontrol data, riwayat, chat sementara, dan kebiasaan aman yang bisa kamu atur sekarang.
date: 2026-12-09
publish_at: 2026-12-09T03:00
order: 126
category: basics
tags: privasi AI|keamanan data|checklist
tagkeys: ai-privacy|data-security|checklist
flow: Cek akun>Matikan pelatihan>Atur riwayat>Bersihkan data>Biasakan aman
glance: Waktu=sekitar sepuluh menit|Yang diatur=data controls, riwayat, memori, koneksi|Hasil=jejak data lebih kecil dan terkendali
anchors: pengaturan privasi AI|privasi AI|checklist privasi AI|privasi data AI|keamanan data AI
sources: OpenAI Help Center, Data Controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq;;Anthropic, mengubah pengaturan privasi di Claude|https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-privacy-settings;;Google, aktivitas Aplikasi Gemini|https://support.google.com/gemini/answer/13278892;;OWASP Top 10 untuk aplikasi LLM|https://owasp.org/www-project-top-10-for-large-language-model-applications/
related: safety, hallucination, prompts
level: Pemula
verified: 2026-12-09
---

Sabtu pagi, Dimas membuka akun ChatGPT-nya untuk mencari ide menu sarapan. Di sidebar ia melihat daftar panjang percakapan lama: draf surat lamaran, rangkuman kontrak sewa, bahkan satu obrolan tentang cicilan. Ia sadar tidak pernah sekali pun membuka halaman pengaturan akunnya. Sepuluh menit kemudian ia sudah mematikan beberapa opsi, menghapus obrolan yang tidak perlu, dan merasa jauh lebih tenang.

Panduan ini adalah **checklist pengaturan privasi AI** yang bisa kamu kerjakan dengan cara yang sama. Kita akan melewati hal yang hampir selalu ada di asisten AI populer: kontrol data untuk pelatihan model, riwayat percakapan, obrolan sementara, memori, dan koneksi ke aplikasi lain. Nama menu bisa berubah dan berbeda antara akun pribadi dan akun kantor, jadi anggap ini peta umum, lalu cek halaman bantuan resmi untuk detail terbarunya.

## Mengapa privasi AI layak dicek sekarang

Setiap kali kamu mengetik ke asisten AI, pesanmu diproses di server penyedia layanan. Apa yang terjadi setelahnya bergantung pada kebijakan dan pengaturan akunmu: apakah percakapan disimpan, berapa lama, dan apakah boleh dipakai untuk meningkatkan model. Pengaturan bawaan tidak selalu sama di setiap layanan atau setiap jenis paket.

Risiko lain datang dari sisi kita sendiri: menempelkan data sensitif tanpa sadar, atau membiarkan akun dipakai di perangkat bersama. Panduan [memakai AI dengan aman](@guide:safety) membahas kebiasaan ini lebih luas. Di artikel ini fokusnya adalah pengaturan akun.

## Sebelum mulai: siapkan tiga hal

1. Buka akun AI yang kamu pakai: ChatGPT, Claude, Gemini, atau lainnya.
2. Siapkan kunci keamanan dasar: kata sandi unik dan verifikasi dua langkah di akun terkait.
3. Tentukan jenis data yang tidak boleh masuk ke AI sama sekali, misalnya nomor KTP, nomor rekening, kata sandi, dan dokumen rahasia perusahaan.

Poin ketiga penting karena pengaturan terbaik pun tidak bisa menarik kembali informasi yang sudah kamu kirim.

## Langkah 1: Kontrol penggunaan data untuk pelatihan model

Hampir semua layanan konsumen punya opsi apakah percakapanmu boleh dipakai untuk memperbaiki model.

- **ChatGPT:** menurut pusat bantuan OpenAI, opsi "Improve the model for everyone" ada di Settings, lalu Data controls. Mematikannya menghentikan pemakaian percakapan baru untuk pelatihan, tetapi tidak menghapus riwayatmu. OpenAI juga mencatat bahwa jika kamu mengirim umpan balik jempol atas atau bawah, percakapan terkait bisa dipakai meski opsi itu dimatikan.
- **Claude:** menurut pusat privasi Anthropic, pengaturan "Help improve Claude" ada di Settings, lalu Privacy. Anthropic menyebut masa penyimpanan data berbeda tergantung pilihan itu; baca keterangan terbarunya di halaman resmi.
- **Gemini:** pengaturannya bernama Gemini Apps Activity (atau Keep Activity). Google menjelaskan bahwa aktivitas bisa dimatikan lewat halaman Activity, dan meski dimatikan, percakapan masih disimpan sementara untuk menyediakan layanan dan memproses umpan balik.

Paket bisnis, kantor, dan pendidikan biasanya diatur berbeda dan sering dikendalikan administrator. Kalau kamu memakai akun kantor, tanyakan ke tim IT sebelum mengubah apa pun.

## Langkah 2: Atur riwayat dan obrolan sementara

Riwayat percakapan memudahkan, tetapi juga menumpuk data lama. Lakukan hal berikut:

1. Tinjau daftar percakapan dan hapus yang berisi informasi pribadi atau pekerjaan yang tidak lagi kamu perlukan.
2. Gunakan mode sementara untuk topik sensitif. ChatGPT punya Temporary Chat yang, menurut OpenAI, tidak dipakai untuk meningkatkan model dan tidak muncul di riwayat, tetapi bisa disimpan sampai batas waktu tertentu untuk keperluan keamanan. Claude punya mode Incognito yang menurut Anthropic tidak dipakai untuk meningkatkan Claude.
3. Ingat bahwa menghapus obrolan di tampilan tidak selalu berarti data langsung hilang dari semua sistem. Baca kebijakan retensi masing-masing layanan.

## Langkah 3: Periksa memori dan personalisasi

Beberapa asisten bisa "mengingat" detail tentangmu antarsesi. Ini nyaman, tetapi berarti ada ringkasan data pribadi yang tersimpan.

- Buka bagian memori atau personalisasi di pengaturan.
- Baca apa saja yang tersimpan, lalu hapus yang tidak kamu inginkan.
- Matikan fitur memori jika kamu lebih nyaman tanpa itu.
- Jangan menyimpan informasi finansial atau kesehatan di memori.

## Langkah 4: Audit koneksi ke aplikasi lain

Asisten modern bisa tersambung ke email, kalender, penyimpanan berkas, atau alat lain lewat konektor dan [MCP](@guide:mcp). Setiap koneksi memberi AI akses baru.

- Lihat daftar aplikasi yang terhubung dan cabut yang tidak dipakai.
- Pilih izin sempit, misalnya hanya-baca, bukan akses penuh.
- Perhatikan risiko penyuntikan prompt: teks berbahaya di halaman web atau email bisa mencoba mengarahkan AI. OWASP mencantumkan prompt injection dan pengungkapan informasi sensitif sebagai risiko utama aplikasi berbasis LLM.

Kalau kamu memakai alat yang bertindak sendiri, pahami dulu cara kerja [agen AI](@guide:agents) dan mengapa persetujuan manual sebaiknya tetap aktif.

## Langkah 5: Bersihkan perangkat dan akun

- Keluar dari akun di komputer bersama atau perangkat pinjaman.
- Aktifkan verifikasi dua langkah.
- Tinjau perangkat yang sedang login dan keluarkan yang tidak dikenal.
- Hindari memasang ekstensi peramban AI yang tidak jelas pembuatnya, karena ekstensi bisa membaca isi halaman yang kamu buka.

## Tabel ringkas: apa yang dicek di tiap layanan

| Hal yang dicek | ChatGPT | Claude | Gemini |
| --- | --- | --- | --- |
| Penggunaan untuk pelatihan | Data controls | Pengaturan Privacy | Gemini Apps Activity |
| Mode tanpa riwayat | Temporary Chat | Incognito | Obrolan sementara, cek menu aplikasi |
| Hapus riwayat | Dari daftar obrolan atau pengaturan | Dari daftar obrolan | Dari halaman Activity |
| Paket kantor | Diatur admin | Diatur admin | Diatur admin Workspace |

Nama menu bisa berubah. Jika tampilan di akunmu berbeda, cari kata kunci yang sama di pusat bantuan resmi.

## Contoh kasus: menyaring data sebelum menempel

Misalkan kamu ingin AI merapikan email berisi keluhan pelanggan. Sebelum menempel, ganti nama pelanggan dengan "Pelanggan A", hapus nomor telepon dan alamat, serta buang nomor pesanan yang asli. Hasil rapiannya tetap berguna, dan kamu tidak membawa data orang lain ke layanan pihak ketiga. Kebiasaan menyaring ini hanya butuh satu atau dua menit, tetapi menutup sebagian besar risiko yang tidak bisa dicegah oleh pengaturan akun mana pun.

## Kebiasaan harian yang lebih penting dari pengaturan apa pun

Pengaturan hanyalah lapisan pertama. Kebiasaan yang paling melindungi:

- Samarkan data sebelum menempel: ganti nama dan angka asli dengan placeholder.
- Jangan masukkan kata sandi, kode OTP, atau nomor identitas.
- Anggap jawaban AI sebagai draf. Periksa fakta penting, lihat juga cara kerja [halusinasi AI](@guide:hallucination).
- Pisahkan akun pribadi dan akun kerja.
- Tinjau pengaturan setiap beberapa bulan karena kebijakan dan menu bisa berubah.

Kalau kamu butuh versi cetak yang ringkas, kami menyiapkan daftar periksa gratis. Unduh [checklist keamanan AI](@res:safety) dan tandai satu per satu sambil membuka pengaturan akunmu. Pertanyaan lain bisa kamu kirim lewat halaman [kontak](@page:contact), dan baca juga [disclaimer](@page:disclaimer) kami tentang batas informasi di panduan ini.

## Poin penting

- Sepuluh menit cukup untuk meninjau kontrol data, riwayat, memori, dan koneksi akun AI.
- Mematikan penggunaan untuk pelatihan tidak sama dengan menghapus riwayat; keduanya diatur terpisah.
- Mode sementara atau incognito berguna untuk topik sensitif, tetapi baca syarat retensi tiap layanan.
- Cabut koneksi aplikasi yang tidak dipakai dan berikan izin seminimal mungkin.
- Kebiasaan tidak mengirim data rahasia lebih kuat daripada pengaturan apa pun.

## FAQ

### Apakah mematikan pelatihan model membuat percakapanku sepenuhnya privat?

Tidak sepenuhnya. Percakapan tetap diproses dan bisa disimpan sementara untuk menjalankan layanan, keamanan, atau umpan balik, tergantung kebijakan penyedia. Mematikan opsi itu hanya mengurangi penggunaan untuk meningkatkan model.

### Apakah menghapus riwayat obrolan menghapus datanya dari server?

Belum tentu langsung. Masing-masing layanan punya aturan retensi sendiri, dan ada pengecualian untuk keperluan keamanan atau hukum. Periksa halaman bantuan resmi layanan yang kamu pakai.

### Mana yang lebih aman: akun gratis atau berbayar?

Tidak ada jawaban umum. Yang lebih berpengaruh adalah jenis paketnya. Paket bisnis dan enterprise biasanya punya kebijakan data berbeda dari akun pribadi, tetapi cek ketentuan resmi dan tanyakan ke administrator.

### Bolehkah saya mengunggah dokumen pekerjaan ke AI?

Tergantung aturan kantormu dan jenis dokumennya. Dokumen rahasia atau berisi data pribadi orang lain sebaiknya tidak diunggah ke akun pribadi. Gunakan akun resmi yang disetujui perusahaan atau samarkan datanya.

### Seberapa sering saya perlu meninjau pengaturan ini?

Cukup beberapa bulan sekali, atau setiap ada pemberitahuan perubahan kebijakan. Fitur baru seperti memori atau konektor sering menambah pengaturan baru yang layak dicek.
