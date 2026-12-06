---
id: privacy
title: Kebijakan Privasi
short: Privasi
description: Cara AI Step Guide menangani data pribadi: data yang sedikit kami kumpulkan, tujuan, penerima, masa simpan, dan hak Anda.
effective: 2026-12-02
updated: 2026-12-02
---

Kebijakan Privasi ini menjelaskan cara {{operator}} ("kami") menangani data pribadi ketika Anda mengunjungi AI Step Guide ("Situs"). Situs ini adalah situs edukasi statis yang juga berfungsi sebagai pusat bagi kanal YouTube dan Facebook kami. Kami merancangnya agar mengumpulkan data pribadi seminimal mungkin, dan kebijakan ini menjelaskan dengan bahasa sederhana apa artinya dalam praktik.

Singkatnya: kami tidak menyediakan akun pengguna, komentar, iklan, atau pelacakan iklan, kami tidak memakai cookie pelacakan, dan kami tidak menjual atau membagikan informasi pribadi Anda. Satu-satunya data yang kami tangani adalah data teknis yang diperlukan untuk menyajikan Situs, preferensi bahasa kecil yang disimpan di browser Anda sendiri, dan pesan yang Anda putuskan untuk dikirim kepada kami. Kami mengukur kunjungan hanya dengan Cloudflare Web Analytics yang ramah privasi (tanpa cookie, tanpa pelacakan lintas situs).

## 1. Siapa kami

Situs ini dioperasikan oleh {{operator}}, yang berbasis di {{country}}. Menurut Peraturan Perlindungan Data Umum Uni Eropa ("GDPR"), UK GDPR, dan undang-undang serupa, {{operator}} adalah "pengendali" (di Brasil menurut LGPD disebut "controlador"; di Indonesia menurut Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi ("UU PDP") disebut "Pengendali Data Pribadi"; dalam CCPA/CPRA California disebut "business") untuk data pribadi terbatas yang diuraikan di bawah.

Anda dapat menghubungi kami mengenai apa pun dalam kebijakan ini melalui: {{contact}}.

## 2. Data yang kami kumpulkan

Kami sengaja membuat daftar ini singkat. Kami hanya menangani kategori data berikut.

### 2.1 Log server dan CDN

Saat Anda memuat sebuah halaman, browser Anda mengirim permintaan ke penyedia hosting kami. Seperti hampir semua situs web, infrastruktur hosting secara otomatis mencatat informasi teknis tentang permintaan tersebut, biasanya:

- alamat IP Anda;
- jenis browser dan perangkat Anda ("user agent");
- URL halaman atau berkas yang diminta;
- tanggal dan waktu permintaan, serta status respons.

Situs ini di-hosting di Firebase Hosting, layanan milik Google. Log ini dibuat dan diproses oleh penyedia hosting agar Situs dapat disajikan, diamankan, dan dilindungi dari penyalahgunaan. Kami tidak membuat profil pengunjung dari log tersebut.

### 2.2 Korespondensi

Jika Anda menghubungi kami, misalnya melalui email atau formulir kontak, kami menerima isi pesan Anda dan keterangan yang Anda pilih untuk disertakan. Formulir kontak di halaman [Kontak](@page:contact) dan [Bekerja sama dengan kami](@page:partnerships) mengumpulkan nama, alamat email, topik, subjek, pesan, dan bahasa antarmuka halaman Anda. Kami memakai data ini hanya untuk membalas Anda: bukan untuk pemasaran atau buletin, bukan untuk pembuatan profil, dan kami tidak menjual atau membagikannya. Untuk melindungi formulir dari bot dan penyalahgunaan, alamat IP Anda diproses secara teknis (tidak kami simpan) oleh Cloudflare Turnstile (perlindungan bot, tanpa cookie iklan) dan oleh Cloudflare Worker yang menerapkan pembatasan laju (rate limiting). Pesan Anda dikirim melalui email ke kotak surat operator situs (Google mail) lewat Cloudflare Email Routing. Kami tidak memiliki basis data dan tidak menyimpan salinan pesan di server kami sendiri. Cloudflare dan Google bertindak sebagai pemroses atau penerima (lihat bagian 7).

### 2.3 Area administrasi khusus pemilik

Ada area khusus pemilik yang dipakai oleh operator. Area ini memakai login Google dan hanya ada untuk operator. Area ini tidak ditujukan bagi pengunjung, tidak ada yang perlu Anda masuki, dan kami tidak membuat akun untuk pengunjung.

### 2.4 Apa yang terjadi di browser Anda (preferensi bahasa)

Beberapa hal hanya terjadi di dalam browser Anda dan tidak pernah dikirim kepada kami atau ke server mana pun:

- **Pilihan bahasa:** jika Anda memilih bahasa secara manual melalui pengalih bahasa, Situs menyimpan satu item fungsional di localStorage browser Anda dengan kunci `lang` (bernilai salah satu dari: en, vi, pt, de, fr, es, id, hi, ja, ko, ru, tr, it, ar, th) agar pilihan Anda diingat pada kunjungan berikutnya. Jika Anda menutup banner saran bahasa, Situs menyimpan `langbar` dengan nilai 1 agar banner tidak muncul lagi. Item ini bukan cookie, tidak dipakai untuk pelacakan, tidak pernah meninggalkan browser Anda, dan dapat Anda hapus kapan saja melalui pengaturan browser. Tidak ada yang disimpan kecuali Anda membuat pilihan tersebut.
- **Saran bahasa:** pada kunjungan pertama ke beranda dan halaman panduan versi bahasa Inggris, Situs membaca pengaturan bahasa browser Anda (navigator.languages) dan zona waktu Anda secara lokal di browser untuk menyarankan, atau membuka, bahasa yang sesuai. Hal ini tidak dikirim ke server mana pun, dan tidak ada layanan geolokasi IP yang dipakai.
- **Pencarian dan estimator token:** halaman pencarian dan estimator token berjalan di browser Anda. Apa yang Anda ketik di dalamnya diproses di perangkat Anda dan tidak dikirim kepada kami.
- **Alat gratis dan pembuat video:** alat gratis di situs ini, termasuk pembuat video, berjalan sepenuhnya di browser Anda. Teks, pengaturan, dan video yang Anda buat tidak diunggah ke server kami. Jika suatu saat kami mengaktifkan asisten naskah AI opsional, topik yang Anda ketik akan dikirim ke server kami dan ke penyedia AI pihak ketiga untuk membuat draf, dan kami akan memperbarui kebijakan ini terlebih dahulu.

Karena data ini tetap berada di perangkat Anda, kami tidak menerimanya dan tidak dapat mengaksesnya.

### 2.5 Tidak ada yang lain

Kami tidak mengumpulkan data pribadi lain dari pengunjung. Lihat khususnya bagian 3.

## 3. Data yang tidak kami kumpulkan

Agar tidak ada keraguan, pada tanggal kebijakan ini Situs:

- **tidak memiliki akun pengguna**, pendaftaran, atau login bagi pengunjung;
- **tidak memiliki komentar**, forum, atau konten buatan pengguna;
- **tidak memiliki formulir** yang mengumpulkan data pribadi selain formulir kontak yang diuraikan di bagian 2.2;
- **tidak memiliki iklan** serta tidak memakai cookie atau pengenal iklan;
- hanya memakai Cloudflare Web Analytics yang ramah privasi (tanpa cookie, tanpa pelacakan lintas situs) dan tidak memakai cookie atau piksel pelacakan lain;
- **tidak memakai fingerprinting** atau pelacakan lintas situs;
- **tidak memakai layanan geolokasi IP**;
- **tidak dengan sengaja mengumpulkan data pribadi sensitif** (seperti data kesehatan, biometrik, atau keuangan) atau data tentang anak.

Jika suatu saat kami menambahkan analitik, iklan, komentar, atau fitur lain yang memproses data pribadi, kami akan memperbarui kebijakan ini sebelum fitur tersebut diaktifkan. Jika kami menambahkan analitik gratis, kami akan menyebutkan nama alatnya, menjelaskan data yang dikumpulkannya, dan, jika hukum mengharuskan, meminta persetujuan Anda terlebih dahulu.

## 4. Dasar hukum pemrosesan

Jika GDPR, UK GDPR, atau undang-undang serupa berlaku, kami harus memiliki dasar hukum untuk setiap penggunaan data pribadi. Dasar hukum kami adalah:

- **Kepentingan yang sah** (GDPR pasal 6(1)(f)): untuk log server, keamanan, pencegahan penyalahgunaan, serta menjaga Situs tetap tersedia dan berfungsi. Kami menimbang kepentingan ini terhadap hak Anda dan menjaga data tetap minimal.
- **Persetujuan**: jika kami mengandalkannya, misalnya untuk analitik atau cookie opsional yang mungkin kami tambahkan di masa depan. Anda dapat menarik persetujuan kapan saja, dan penarikan itu tidak memengaruhi pemrosesan yang dilakukan sebelumnya.
- **Kewajiban hukum**: jika kami wajib menyimpan atau mengungkapkan informasi untuk mematuhi hukum, perintah pengadilan, atau permintaan sah dari otoritas.
- **Mengambil langkah atas permintaan Anda / kepentingan yang sah**: ketika Anda menulis kepada kami dan kami perlu membaca serta menjawab pesan Anda.

Preferensi bahasa yang disimpan di browser Anda bersifat fungsional dan hanya diatur atas permintaan Anda sendiri ketika Anda memilih bahasa. Menurut LGPD Brasil, kami mengandalkan dasar yang setara (kepentingan yang sah, persetujuan, dan pemenuhan kewajiban hukum). Menurut hukum Vietnam, kami memproses data berdasarkan persetujuan atau dasar lain yang diizinkan oleh Dekrit 13/2023/ND-CP dan Undang-Undang Perlindungan Data Pribadi, sebagaimana berlaku.

Jika UU PDP Indonesia berlaku bagi pemrosesan tersebut, dasar pemrosesan yang kami andalkan adalah yang diakui UU PDP, yaitu persetujuan yang sah secara eksplisit, pemenuhan kewajiban perjanjian atau permintaan Anda, pemenuhan kewajiban hukum, dan pemenuhan kepentingan yang sah lainnya dengan memperhatikan tujuan, kebutuhan, dan keseimbangan dengan hak Anda.

## 5. Mengapa kami memakai data

Kami memakai data terbatas yang diuraikan di atas hanya untuk:

1. menyajikan Situs ke browser Anda serta menjaganya tetap andal dan aman;
2. mengingat pilihan bahasa Anda dan menawarkan bahasa yang relevan;
3. mendeteksi, mencegah, dan menyelidiki penyalahgunaan, serangan, dan masalah teknis;
4. membaca dan menanggapi pesan yang Anda kirim kepada kami;
5. menyimpan catatan jika hukum mewajibkannya;
6. melindungi hak kami, membela diri dari tuntutan hukum, dan menegakkan [Syarat Penggunaan](@page:terms) kami.

Kami tidak memakai data Anda untuk iklan, pembuatan profil, atau pengambilan keputusan otomatis, dan kami tidak menjualnya.

## 6. Cookie dan teknologi serupa

Saat ini Situs tidak menetapkan cookie sendiri dan tidak memakai teknologi pelacakan. Situs memakai item localStorage browser yang diuraikan di bagian 2.4 hanya untuk preferensi bahasa Anda. Rincian lengkap, termasuk apa yang terjadi ketika Anda mengikuti tautan ke situs pihak ketiga, ada di [Kebijakan Cookie](@page:cookies) kami. Pada halaman yang memuat formulir kontak, Cloudflare Turnstile dimuat untuk perlindungan bot; layanan ini tidak menetapkan cookie iklan atau pelacakan (lihat [Kebijakan Cookie](@page:cookies)).

## 7. Siapa yang menerima data (pemroses dan penerima)

Kami tidak menjual atau menyewakan data pribadi. Data dapat ditangani oleh pihak-pihak berikut:

- **Google (Firebase Hosting dan infrastruktur terkait):** meng-hosting Situs dan memproses log server dan CDN sebagai penyedia layanan kami. Login Google yang dipakai untuk area admin khusus pemilik juga disediakan oleh Google. Google menangani data sesuai ketentuan dan kebijakan privasinya sendiri.
- **Cloudflare:** menyediakan Turnstile (perlindungan bot pada formulir kontak), Worker yang menangani formulir dan menerapkan pembatasan laju, serta Email Routing yang meneruskan pesan Anda. Cloudflare memproses alamat IP dan isi pesan Anda atas nama kami, sebagai pemroses kami.
- **Google (mail):** menerima pesan Anda di kotak surat operator situs sebagai penyedia layanan email dan penerima kami.
- **YouTube (Google) dan Meta (Facebook):** Situs memuat tautan ke kanal kami. Ketika Anda mengeklik tautan dan meninggalkan Situs, YouTube atau Meta menerima data Anda sesuai kebijakan mereka sendiri dan dapat menetapkan cookie (lihat bagian 11). Saat ini kami tidak menyematkan pemutar atau widget mereka di Situs.
- **Situs web lain yang ditautkan:** artikel dan sumber daya dapat menautkan ke situs eksternal seperti penyedia alat AI. Setelah Anda meninggalkan Situs, praktik privasi situs tersebut yang berlaku.
- **Penasihat profesional dan otoritas:** jika diperlukan untuk mematuhi hukum, melindungi hak kami, atau menanggapi permintaan yang sah.
- **Penerus:** jika Situs dialihkan ke operator lain, data akan ikut dialihkan dengan tunduk pada kebijakan ini.

## 8. Transfer internasional

Penyedia hosting kami mengoperasikan infrastruktur global, sehingga log tentang kunjungan Anda dapat diproses di negara selain negara Anda, termasuk Amerika Serikat. Jika GDPR, UK GDPR, atau undang-undang serupa berlaku, transfer tersebut bergantung pada perlindungan yang ditetapkan oleh penyedia, seperti keputusan kecukupan (adequacy), Klausul Kontrak Standar Komisi Eropa (beserta addendum Inggris atau IDTA jika relevan), atau mekanisme transfer sah lainnya. Anda dapat meminta informasi tentang perlindungan ini kepada kami melalui kontak di atas. Formulir kontak memakai Cloudflare dan Google mail, yang juga beroperasi secara global, sehingga apa yang Anda kirim melalui formulir dapat diproses di Amerika Serikat atau negara lain. Jika GDPR, UK GDPR, atau undang-undang serupa berlaku, jenis perlindungan yang sama seperti di atas diandalkan untuk penyedia ini.

Jika UU PDP Indonesia berlaku, transfer data pribadi ke luar wilayah hukum Republik Indonesia dilakukan dengan memperhatikan ketentuan UU PDP, yaitu memastikan negara penerima memiliki tingkat pelindungan yang setara atau lebih tinggi, atau adanya pelindungan yang memadai dan mengikat, atau persetujuan Anda, sebagaimana berlaku.

## 9. Berapa lama kami menyimpan data

- **Log server:** disimpan oleh penyedia hosting selama jangka waktu yang ditetapkan dalam kebijakannya sendiri. Kami tidak mengendalikan atau memperpanjang jangka waktu tersebut.
- **Preferensi bahasa:** tetap berada di browser Anda sampai Anda menghapusnya; kami tidak dapat melihat atau menghapusnya untuk Anda.
- **Korespondensi:** disimpan hanya selama diperlukan untuk menangani permintaan Anda dan tindak lanjutnya, lalu dihapus. Pesan dari formulir kontak tidak disimpan dalam basis data atau disalin di server kami; pesan hanya ada di kotak surat operator. Anda dapat meminta kami menghapus pesan Anda kapan saja dengan menulis ke {{contact}}. Kami dapat menyimpannya lebih lama jika hukum mewajibkan atau jika diperlukan untuk membela diri dari tuntutan hukum.
- **Data teknis formulir kontak:** alamat IP Anda diproses oleh Cloudflare (Turnstile dan Worker pembatas laju) hanya untuk menjalankan pemeriksaan, dan tidak kami simpan; aturan retensi Cloudflare sendiri yang berlaku.
- **Lainnya:** kami tidak menyimpan data pribadi pengunjung lain.

## 10. Keamanan

Kami mengandalkan langkah keamanan penyedia hosting (termasuk pengiriman HTTPS terenkripsi) dan menjaga Situs tetap sederhana: statis, tanpa basis data pengunjung, dan tanpa akun pengunjung, sehingga risikonya berkurang. Area administrasi dibatasi hanya untuk operator melalui login Google. Tidak ada sistem yang benar-benar aman, dan kami tidak dapat menjamin keamanan mutlak. Jika terjadi pelanggaran data pribadi yang memengaruhi Anda dan hukum mengharuskannya, kami akan memberi tahu Anda dan otoritas terkait sebagaimana diwajibkan, termasuk, jika UU PDP berlaku, dalam jangka waktu yang ditentukan olehnya.

## 11. Tautan dan platform pihak ketiga

Situs memuat tautan ke YouTube, Facebook, dan situs eksternal lain. Kami tidak mengendalikan situs-situs itu, konten, cookie, maupun praktik datanya. Mengeklik tautan, menonton video di YouTube, atau mengikuti halaman Facebook kami tunduk pada kebijakan platform tersebut. Kami menganjurkan Anda membacanya. Hubungan afiliasi apa pun, jika suatu saat dipakai, akan diberi label dan dijelaskan dalam [Pengungkapan Afiliasi](@page:affiliate) kami.

## 12. Hak Anda

Tergantung tempat Anda tinggal, Anda mungkin memiliki sebagian atau semua hak berikut. Kami menghormatinya bagi semua pengunjung sejauh yang wajar dapat kami lakukan, bahkan jika hukum tidak mewajibkannya secara ketat.

### 12.1 Uni Eropa dan Inggris (GDPR dan UK GDPR)

Anda berhak mengakses data pribadi Anda, memperbaikinya (rektifikasi), menghapusnya ("hak untuk dilupakan"), atau membatasinya; menerimanya dalam format yang dapat dipindahkan; menolak pemrosesan berdasarkan kepentingan yang sah; dan menarik persetujuan kapan saja jika pemrosesan didasarkan pada persetujuan. Anda juga berhak mengajukan pengaduan ke otoritas pengawas, seperti otoritas perlindungan data setempat di Uni Eropa atau Information Commissioner's Office (ICO) di Inggris.

### 12.2 California (CCPA/CPRA)

Penduduk California berhak mengetahui informasi pribadi apa yang dikumpulkan, dipakai, dan diungkapkan; meminta penghapusan; meminta koreksi atas informasi yang tidak akurat; memilih keluar dari "penjualan" atau "pembagian" informasi pribadi; dan bebas dari diskriminasi karena menjalankan hak-hak ini. **Kami tidak menjual atau membagikan informasi pribadi** sebagaimana istilah tersebut didefinisikan dalam hukum California, dan kami tidak memakainya untuk iklan perilaku lintas konteks.

### 12.3 Brasil (LGPD)

Menurut pasal 18 LGPD, Anda dapat meminta konfirmasi bahwa kami memproses data Anda; akses terhadapnya; koreksi data yang tidak lengkap, tidak akurat, atau kedaluwarsa; anonimisasi, pemblokiran, atau penghapusan data yang tidak perlu atau berlebihan; portabilitas; informasi tentang pihak-pihak dengan siapa kami membagikan data; informasi tentang kemungkinan menolak memberikan persetujuan beserta konsekuensinya; dan pencabutan persetujuan. Anda juga dapat mengajukan pengaduan ke Otoritas Perlindungan Data Nasional Brasil (ANPD).

### 12.4 Vietnam

Menurut Dekrit 13/2023/ND-CP tentang pelindungan data pribadi dan Undang-Undang Perlindungan Data Pribadi, Anda memiliki hak antara lain untuk diberi tahu, memberikan atau menarik persetujuan, mengakses, mengoreksi, dan menghapus data Anda, membatasi atau menolak pemrosesan, meminta penyediaan data, dan mengajukan pengaduan. Pemrosesan berdasarkan persetujuan memerlukan persetujuan yang jelas, sukarela, dan spesifik, dan persetujuan atas data anak di bawah 16 tahun memerlukan persetujuan orang tua atau wali.

### 12.5 Indonesia (UU PDP)

Jika UU Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi berlaku bagi pemrosesan data Anda, Anda berhak antara lain: mendapatkan informasi tentang kejelasan identitas, dasar kepentingan hukum, tujuan, dan akuntabilitas pihak yang meminta data pribadi Anda; melengkapi, memperbarui, dan memperbaiki data pribadi Anda; mengakses dan memperoleh salinan data pribadi Anda; mengakhiri pemrosesan, menghapus, dan/atau memusnahkan data pribadi Anda; menarik kembali persetujuan; mengajukan keberatan atas keputusan yang semata-mata didasarkan pada pemrosesan otomatis; menunda atau membatasi pemrosesan secara proporsional; menggugat dan menerima ganti rugi atas pelanggaran pemrosesan data pribadi; serta, jika memungkinkan, memperoleh dan menggunakan data pribadi Anda dalam bentuk yang sesuai dengan struktur dan/atau format yang lazim digunakan atau dapat dibaca oleh sistem elektronik (portabilitas). Anda juga dapat mengajukan pengaduan kepada lembaga atau otoritas pelindungan data pribadi yang berwenang di Indonesia, termasuk Kementerian Komunikasi dan Digital (Komdigi), sebagaimana berlaku. Selain itu, ketentuan UU Nomor 11 Tahun 2008 tentang Informasi dan Transaksi Elektronik (UU ITE) beserta perubahannya, jika berlaku, juga dapat melindungi Anda.

### 12.6 Di tempat lain

Jika hukum setempat memberi Anda hak lain, kami akan menghormatinya sejauh hak itu berlaku.

## 13. Cara menggunakan hak Anda

Kirim permintaan Anda melalui kontak berikut: {{contact}}. Agar kami dapat menanggapi, sebutkan hak mana yang ingin Anda gunakan dan hukum negara mana yang berlaku, serta berikan rincian yang cukup agar kami dapat menemukan informasi Anda. Karena data yang kami miliki sangat sedikit (terutama korespondensi), kami mungkin perlu meminta Anda mengonfirmasi identitas sebelum menindaklanjuti permintaan, dan kami tidak akan meminta informasi lebih dari yang diperlukan.

Kami berupaya menanggapi dalam waktu satu bulan (atau jangka waktu yang ditetapkan hukum yang berlaku, seperti 45 hari menurut CCPA) dan akan memberi tahu Anda jika kami memerlukan waktu lebih lama. Kami tidak memungut biaya kecuali permintaan jelas tidak berdasar atau berlebihan. Perlu dicatat bahwa kami tidak dapat mengakses atau menghapus log server yang disimpan penyedia hosting, tetapi Anda mungkin dapat mengajukan permintaan langsung kepada mereka. Penduduk California dapat memakai agen resmi untuk mengajukan permintaan atas nama mereka. Jika Anda tidak puas dengan tanggapan kami, Anda dapat mengadu kepada otoritas perlindungan data Anda.

## 14. Anak-anak

Situs ini ditujukan untuk khalayak umum dan tidak diarahkan kepada anak-anak. Kami tidak dengan sengaja mengumpulkan data pribadi dari anak di bawah 13 tahun (COPPA di Amerika Serikat), atau di bawah usia persetujuan digital di negara Anda (antara 13 dan 16 tahun menurut GDPR, tergantung negara anggota), atau di bawah 16 tahun di Vietnam tanpa persetujuan orang tua. Jika UU PDP Indonesia berlaku, pemrosesan data pribadi anak memerlukan persetujuan orang tua atau wali anak sesuai ketentuannya. Jika Anda yakin seorang anak telah mengirimkan data pribadi kepada kami, silakan hubungi kami dan kami akan menghapusnya.

## 15. Keputusan otomatis dan pembuatan profil

Kami tidak melakukan pengambilan keputusan otomatis atau pembuatan profil yang menimbulkan akibat hukum atau akibat signifikan serupa terhadap Anda. Situs tidak mempersonalisasi konten berdasarkan perilaku Anda; satu-satunya penyesuaian adalah saran bahasa yang diuraikan di bagian 2.4, yang berjalan secara lokal di browser Anda.

## 16. Konten yang dibuat dengan AI

Sebagian konten kami disusun dengan bantuan AI dan diperiksa oleh AI serta pengujian otomatis, dan narasi video kami dihasilkan oleh AI. Hal ini tidak melibatkan pemrosesan data pribadi pengunjung. Lihat [Pengungkapan Konten AI](@page:ai) kami untuk keterangan lebih lanjut.

## 17. Perubahan pada kebijakan ini

Kami dapat memperbarui kebijakan ini dari waktu ke waktu, misalnya jika kami menambahkan fitur yang memproses data pribadi. Kami akan mengubah tanggal "diperbarui" di bagian atas halaman dan, untuk perubahan material, menampilkan perubahan itu di Situs sebelum atau saat perubahan berlaku. Mohon tinjau secara berkala.

## 18. Kontak

Untuk pertanyaan tentang kebijakan ini atau untuk menggunakan hak Anda, hubungi {{operator}} melalui: {{contact}}.

Halaman terkait: [Kebijakan Cookie](@page:cookies), [Syarat Penggunaan](@page:terms), [Penafian](@page:disclaimer), [Informasi Penerbit](@page:imprint), [Kontak](@page:contact).
