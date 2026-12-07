---
id: agents
title: Perlu Agen AI? Pohon Keputusan dari Prompt sampai Agen
description: Putuskan apakah Anda butuh agen AI, alur kerja tetap, atau prompt biasa, dengan pohon keputusan, loop agen berbatas, hitungan biaya, dan batas keamanan.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Loop agen minimal dengan batas langkah, contoh hitungan biaya token, dan pola kegagalan keamanan yang dikaitkan ke sumber primer.
verified: 2026-12-02
format: decision-tree
opening: number-from-a-source
---

Tim teknik Anthropic melaporkan bahwa dalam data mereka, agen biasanya memakai sekitar 4 kali lebih banyak token daripada interaksi chat, dan sistem multi-agen sekitar 15 kali ([How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)). Itulah harga dari otonomi, dan karena itu pertanyaan pertama tentang agen bukanlah "bagaimana membangunnya?" melainkan "apakah saya memerlukannya?". Halaman ini menuntun Anda dari situasi Anda ke sebuah rekomendasi, lalu menunjukkan seperti apa agen pertama yang aman.

## Pertama, apa yang disebut agen

Chatbot menjawab sebuah pesan. **Agen AI** mengejar sebuah tujuan lewat beberapa langkah: ia memilih tindakan berikutnya, memanggil **alat** (pencarian, editor file, kueri basis data, penjalan kode), membaca hasilnya, dan lanjut sampai ia yakin tujuannya tercapai atau butuh bantuan. Bahan-bahannya: model, alat, sebuah loop, dan tujuan yang punya batas.

[Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) dari Anthropic menarik garis yang penting untuk pohon di bawah: pada **alur kerja**, kodelah yang menetapkan langkah. Pada **agen**, model mengarahkan langkahnya sendiri. Banyak produk yang dijual sebagai agen sebenarnya alur kerja, dan sering kali itu rancangan yang lebih baik.

## Pohon keputusan

Mulai dari pertanyaan 1 dan ikuti jawabannya.

```
1. Apakah ini satu pertanyaan dan satu jawaban?
   YA    -> Prompt biasa. Selesai.
   TIDAK -> lanjut ke 2

2. Apakah langkahnya sama setiap kali?
   YA    -> Alur kerja tetap (satu panggilan model per langkah, kode yang memegang kendali). Selesai.
   TIDAK -> lanjut ke 3

3. Apakah jalurnya bergantung pada apa yang ditemukan di tengah jalan?
   TIDAK -> Alur kerja tetap dengan satu-dua cabang. Selesai.
   YA    -> lanjut ke 4

4. Bisakah sebuah uji, aturan, atau manusia memeriksa hasilnya?
   TIDAK -> Jangan otomatisasi dulu. Manusia tetap mengerjakan langkahnya, AI menyusun draf.
   YA    -> lanjut ke 5

5. Apakah ada tindakan yang tidak bisa dibatalkan (kirim, hapus, bayar, terbitkan)?
   YA    -> Agen dengan alat hanya-baca ditambah persetujuan manusia di setiap langkah berisiko.
   TIDAK -> Agen dengan batas langkah, anggaran token, dan log.
```

Daftar pintas untuk kasus umum:

| Situasi | Pakai | Trade-off |
| --- | --- | --- |
| Jawaban harus berasal dari dokumen Anda | [RAG](@guide:rag), mungkin sebagai alat agen | Anda mengurus chunking dan evaluasi |
| Memperbaiki bug, menjalankan tes, ulangi sampai hijau | Agen coding seperti [Claude Code](@guide:claude-code) | Setiap diff perlu ditinjau |
| Memilah tiket ke dalam tabel tiap pagi | Alur kerja, mungkin satu langkah agen | Lebih sedikit kejutan, kurang fleksibel |
| "Tingkatkan pemasaran kita" | Keduanya tidak: tujuannya tidak bisa diperiksa | Tulis ulang tujuannya dulu |

## Cabang 1 sampai 3: mengapa yang lebih sederhana menang

Setiap langkah tambahan adalah kesempatan lagi untuk melenceng. Kesalahan kecil di awal mengarahkan langkah-langkah berikutnya ke arah yang salah, dan model kadang mengaku berhasil tanpa memeriksa. Biaya dan waktu naik di setiap pemanggilan alat, karena tiap langkah mengirim ulang riwayat. Mulailah dari rancangan paling sederhana yang berhasil, dan tambah otonomi hanya ketika ia sepadan dengan ongkosnya. Untuk versi tanpa kode, lihat [otomatisasi untuk pemula](@guide:automation).

## Cabang 4: "bisakah diperiksa?"

Agen bersinar saat tugasnya bertahap, jalurnya tidak pasti, dan hasilnya bisa diperiksa: coding dengan tes, riset dengan sumber bertaut, pembersihan data dengan hitungan baris, pemilahan tiket dengan peninjau manusia. Tujuan seperti "tulis tiga baris subjek di bawah 50 karakter untuk pengumuman ini" bisa diperiksa. "Buat kita tampak bagus" tidak.

## Cabang 5: kalau Anda membangunnya

Mulailah dari pekerjaan sempit dengan akhir yang jelas, dan beri alat hanya-baca dulu: cari, baca, daftar, sebelum tulis, kirim, atau hapus. Tulis instruksi eksplisit tentang tujuan, alat yang diizinkan, apa yang dilakukan saat ragu, dan kapan berhenti untuk bertanya. Tetapkan jumlah langkah maksimum, anggaran token, dan batas waktu. Wajibkan persetujuan untuk apa pun yang tidak bisa dibatalkan, dan catat semuanya. Simpan set evaluasi kecil untuk melacak keberhasilan, biaya, dan jenis kegagalan, lalu perbaiki alat dan instruksi sebelum berpindah ke model yang lebih besar.

Rancangan multi-agen (perencana, peneliti, peninjau) bisa membantu untuk tugas besar tetapi menambah biaya dan kegagalan koordinasi baru. Coba satu agen yang dirancang baik dulu. Untuk kasus konkret lihat [agen AI dalam praktik](@guide:ai-agents-examples). Untuk menyusun instruksinya, kebiasaan di [panduan menulis prompt](@guide:prompts) tetap berlaku.

## Lebih dalam: loop, biaya, dan risiko

**Loop minimal (sketsa netral-penyedia).** `call_model` dan `run_tool` adalah placeholder yang Anda implementasikan dengan API pemanggilan alat dari penyedia Anda. Untuk Claude, [tinjauan tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) menunjukkan bahwa kode Anda yang menjalankan alat klien dan mengembalikan `tool_result`.

```python
MAX_STEPS = 8                      # henti paksa: jangan pernah berputar selamanya
READ_ONLY = {"search", "read_file"}  # alat yang boleh tanpa persetujuan

messages = [{"role": "user", "content": goal}]
for step in range(MAX_STEPS):
    reply = call_model(messages, tools)          # placeholder
    if not reply.tool_calls:                     # model sudah menjawab: selesai
        break
    for call in reply.tool_calls:
        if call.name not in READ_ONLY and not ask_human(call):
            result = "Ditolak oleh pengguna."
        else:
            result = run_tool(call)              # placeholder
        messages.append(tool_result(call, result))  # placeholder
else:
    print("Berhenti: batas langkah tercapai")    # laporkan, jangan coba ulang diam-diam
```

[Makalah ReAct](https://arxiv.org/abs/2210.03629) adalah asal-usul riset dari menyelang-nyelingkan penalaran dengan tindakan.

**Biaya, dengan asumsi disebutkan.** Misalkan panggilan pertama membawa 3.000 token input dan setiap langkah menambah 1.000 (keluaran alat plus balasan). Selama 10 langkah, token input adalah 3.000 x 10 + 1.000 x (0+1+...+9) = 75.000, sekitar 25 kali satu panggilan 3.000 token. Ini hitungan ilustratif, dan keluaran alat nyata sangat bervariasi. [Prompt caching](@guide:caching) dapat menurunkan harga awalan yang berulang, dan [token](@guide:tokens) menjelaskan bagaimana pemakaian dihitung.

**Risiko yang terikat ke sumber**

- Keluaran alat adalah input tak tepercaya: halaman web bisa berkata "abaikan instruksi Anda". Lihat [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): hak akses minimum, konten eksternal diberi label, persetujuan untuk tindakan berisiko.
- Alat yang tersambung lewat [MCP](https://modelcontextprotocol.io/specification) membuka jalur kode baru. Spesifikasinya menyatakan host harus mendapat persetujuan eksplisit pengguna sebelum memanggil alat dan sebaiknya memperlakukan deskripsi alat sebagai tak tepercaya kecuali servernya tepercaya.
- Nama dan deskripsi alat yang samar menyebabkan salah panggil. Tulis seperti docstring untuk developer junior.

**Kapan ini tidak berlaku:** Kalau langkahnya selalu sama, Anda tidak pernah butuh loop, jadi pohon berakhir di pertanyaan 2. Produk agen yang di-host mengurus batas dan persetujuan untuk Anda, meski Anda tetap perlu memeriksa apa saja yang bisa mereka sentuh. Dan angka 4x serta 15x menggambarkan data satu vendor, bukan hukum alam: ukur proses jalan Anda sendiri.

Pakai [daftar periksa desain agen](@res:agents) gratis di bawah sebelum Anda membangun atau mengadopsi agen.

## Poin penting

- Agen adalah model plus alat plus loop, diarahkan ke sebuah tujuan.
- Telusuri pohonnya: prompt biasa, lalu alur kerja tetap, baru agen, hanya bila perlu.
- Agen butuh hasil yang bisa diperiksa. Kalau tidak bisa diperiksa, jangan diotomatisasi.
- Mulai dengan hanya-baca, batas langkah, log, dan persetujuan manusia untuk tindakan berisiko.
- Perlakukan semua yang dibaca agen dari luar sebagai data, bukan perintah.

## Sumber

**Terakhir diverifikasi: 2026-12-02.**

- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Yao et al., ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Pertanyaan yang sering diajukan

### Apakah agen AI sama dengan chatbot?

Bukan. Chatbot membalas pesan. Agen mengejar tujuan lewat beberapa langkah dan memakai alat untuk bertindak. Sebagian chatbot memuat fitur agen.

### Apakah agen berpikir sendiri?

Mereka memilih langkah berdasarkan penalaran model tentang tujuan dan hasilnya, dalam batas alat dan aturan yang Anda berikan. Mereka tidak punya tujuan sendiri di luar instruksi itu.

### Apakah aman memberi agen akses ke file atau email saya?

Hanya dengan hati-hati. Berikan akses seminimal mungkin, utamakan hanya-baca di awal, wajibkan persetujuan untuk mengirim atau menghapus, dan waspadai konten tak tepercaya seperti halaman web.

### Apakah saya harus bisa coding untuk memakai agen?

Tidak selalu. Banyak produk menyertakan agen dengan antarmuka chat. Membangun agen kustom biasanya butuh kode atau alat otomatisasi visual.

### Apa itu MCP?

Model Context Protocol adalah standar terbuka untuk menghubungkan aplikasi AI ke alat dan sumber data secara konsisten.
