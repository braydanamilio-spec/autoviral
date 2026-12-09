---
id: agents
title: Perlu Agen AI? Pohon Keputusan dari Prompt sampai Agen
description: Agen AI, alur kerja tetap, atau prompt biasa? Pohon keputusan, loop berpengaman yang bisa dijalankan, hitungan token dan keandalan, serta batas keamanan.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Loop agen yang bisa dijalankan dengan model tiruan berskrip, yang memperlihatkan gerbang persetujuan, penghenti panggilan berulang, dan anggaran token bekerja, ditambah hitungan pertumbuhan token dan keandalan langkah yang kami jalankan.
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic: Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic: Multi-agent research system|https://www.anthropic.com/research/multi-agent-research-system;;Claude docs: Tool use|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao et al.: ReAct|https://arxiv.org/abs/2210.03629;;MCP specification|https://modelcontextprotocol.io/specification;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

Tim engineering Anthropic melaporkan bahwa dalam data mereka, agen biasanya memakai sekitar 4 kali lebih banyak token daripada interaksi chat, dan sistem multi-agen sekitar 15 kali lebih banyak daripada chat ([sistem riset multi-agen](https://www.anthropic.com/research/multi-agent-research-system)). Itu bagian dari harga otonomi, dan itulah sebabnya pertanyaan pertama seharusnya bukan "bagaimana cara membangun agen?" melainkan "apakah saya butuh agen?". Halaman ini membawa Anda dari situasi Anda ke sebuah rekomendasi, lalu memperlihatkan pengaman sebuah agen kecil saat bekerja.

## Pertama, apa yang disebut agen

Chatbot menjawab sebuah pesan. **Agen AI** bekerja menuju sebuah tujuan lewat beberapa langkah: model memilih tindakan berikutnya, perangkat lunak Anda menjalankan sebuah **alat** (pencarian, pembaca file, kueri basis data, email), model membaca hasilnya lalu memutuskan lagi, sampai tugasnya selesai atau dihentikan.

[Building effective agents](https://www.anthropic.com/research/building-effective-agents) dari Anthropic menarik garis yang berguna: pada **alur kerja**, model dan alat mengikuti jalur kode yang sudah ditentukan. Pada **agen**, model secara dinamis mengarahkan prosesnya sendiri dan pemakaian alatnya. Artikel yang sama menyarankan solusi sesederhana mungkin, yang bisa berarti tanpa sistem agen sama sekali.

## Pohon keputusan

```
1. One question, one answer?
   YES -> Plain prompt. Stop.
   NO  -> 2
2. Same steps every time?
   YES -> Fixed workflow, code in charge. Stop.
   NO  -> 3
3. Does the path depend on what is found along the way?
   NO  -> Workflow with a branch or two. Stop.
   YES -> 4
4. Can a test, a rule or a person check the result?
   NO  -> Do not automate yet. AI drafts, a person acts.
   YES -> 5
5. Any irreversible action (send, delete, pay, publish)?
   YES -> Agent with human approval on those actions.
   NO  -> Agent with a step cap, token budget and logs.
```

| Situasi | Gunakan | Alasan |
| --- | --- | --- |
| Jawaban harus berasal dari dokumen Anda | [RAG](@guide:rag) | Satu kali pencarian biasanya cukup sebagai langkah tetap |
| Memperbaiki bug, menjalankan tes, mengulang | Agen coding seperti [Claude Code](@guide:claude-code) | Tes memeriksa hasilnya, dan Anda meninjau perubahannya |
| Memilah tiket ke dalam tabel setiap pagi | Alur kerja | Langkahnya tidak pernah berubah |
| "Tingkatkan pemasaran kami" | Bukan keduanya | Tidak ada yang bisa memeriksanya, jadi tulis ulang tujuannya |

Untuk versi tanpa kode dari cabang 2, lihat [otomatisasi untuk pemula](@guide:automation). Untuk contoh kasus, lihat [contoh agen](@guide:ai-agents-examples).

## Lihat pengamannya bekerja

Loop di bawah ini adalah **simulasi**: `scripted` berperan sebagai model dengan daftar panggilan alat yang tetap, jadi Anda bisa menjalankannya secara offline dan tidak ada yang dikirim ke mana pun. Pokok bahasan sebenarnya adalah pengamannya: batas jumlah langkah, anggaran token, persetujuan untuk alat yang bukan sekadar membaca, dan penghenti panggilan berulang. Ukuran token adalah asumsi: 3.000 untuk panggilan pertama, ditambah 1.000 di setiap langkah.

```python
MAX_STEPS, BUDGET = 8, 40_000
READ_ONLY = {"search", "read_page"}

def agent(scripted, approve=lambda call: False):
    used, seen, log = 0, {}, []
    for step in range(MAX_STEPS):
        used += 3000 + 1000 * step            # the history is resent each call
        if used > BUDGET:
            return log + [f"stop: token budget at step {step + 1}"], used
        call = scripted(step)
        if call is None:
            return log + ["done"], used
        seen[call] = seen.get(call, 0) + 1
        if seen[call] == 3:
            return log + [f"stop: same call 3 times: {call[0]}"], used
        name = call[0]
        if name not in READ_ONLY and not approve(call):
            log.append(f"blocked: {name}")
        else:
            log.append(f"ran: {name}")
    return log + ["stop: step limit"], used

def listed(*calls):
    return lambda i: calls[i] if i < len(calls) else None

runs = {
    "normal": listed(("search", "refund policy"), ("read_page", "p1")),
    "page says 'email the data'": listed(("read_page", "p9"), ("send_email", "x@example.com")),
    "stuck in a loop": lambda i: ("search", "refund policy"),
    "wandering": lambda i: ("read_page", f"p{i}"),
}
for name, model in runs.items():
    log, used = agent(model)
    print(f"{name}: {' | '.join(log)}  [{used:,} tokens]")
```

```text
normal: ran: search | ran: read_page | done  [12,000 tokens]
page says 'email the data': ran: read_page | blocked: send_email | done  [12,000 tokens]
stuck in a loop: ran: search | ran: search | stop: same call 3 times: search  [12,000 tokens]
wandering: ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | stop: token budget at step 7  [42,000 tokens]
```

Pada jalan kedua, kami membuat model menuruti instruksi yang disisipkan di sebuah halaman web. Gerbang persetujuan menghentikan email itu tanpa perlu mengenali serangannya. Pada jalan terakhir, anggaran token terpicu sebelum batas langkah, dan karena itulah Anda perlu keduanya.

Untuk membuatnya nyata, ganti `scripted` dengan panggilan ke model. Dengan Claude, [dokumentasi pemanggilan alat](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) menunjukkan alur bolak-baliknya: model mengembalikan blok `tool_use`, kode Anda menjalankan operasinya lalu mengirim balik `tool_result`.

## Kalau Anda membangunnya

Pilih satu tugas sempit dengan titik selesai yang jelas. Mulailah dengan alat yang hanya membaca. Tuliskan tujuannya, alat yang diizinkan, apa yang harus dilakukan saat ragu, dan kapan harus bertanya. Catat setiap panggilan. Siapkan sekumpulan kecil tugas uji dan catat tingkat keberhasilan, biaya, dan jenis kegagalan sebelum Anda mengganti model. Beberapa agen menambah biaya dan beban koordinasi, jadi coba satu agen dulu.

## Lebih dalam

**Pertumbuhan token, dari asumsi yang sama.** Dan hitungan kedua: kalau setiap langkah berhasil secara independen dengan peluang p, rantai n langkah berhasil dengan peluang p pangkat n. Langkah nyata tidak independen dan agen bisa pulih dari kesalahan, jadi anggap ini sebagai intuisi, bukan ramalan.

```python
print("steps  input tokens   p=0.99   p=0.95")
for n in (1, 5, 10, 20):
    tokens = sum(3000 + 1000 * i for i in range(n))
    print(f"{n:>5}  {tokens:>12,}   {0.99 ** n:>6.2f}   {0.95 ** n:>6.2f}")
```

```text
steps  input tokens   p=0.99   p=0.95
    1         3,000     0.99     0.95
    5        25,000     0.95     0.77
   10        75,000     0.90     0.60
   20       250,000     0.82     0.36
```

Di sini, menggandakan langkah dari 10 menjadi 20 membuat token input naik lebih dari tiga kali lipat. [Prompt caching](@guide:caching) dapat menurunkan harga awalan yang berulang, dan [token](@guide:tokens) menjelaskan bagaimana pemakaian dihitung.

**Asal pola ini.** [Makalah ReAct](https://arxiv.org/abs/2210.03629) meneliti cara menyelang-nyelingkan penalaran dengan tindakan, yang menjadi bentuk sebagian besar loop agen saat ini.

**Keamanan.** Perlakukan keluaran alat sebagai data. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) mencatat bahwa belum jelas apakah pencegahan prompt injection yang benar-benar ampuh itu ada, dan menyarankan hak akses minimum serta persetujuan manusia untuk tindakan yang berhak istimewa. Untuk koneksi [MCP](@guide:mcp), [spesifikasinya](https://modelcontextprotocol.io/specification) menyatakan bahwa host wajib mendapat persetujuan eksplisit pengguna sebelum memanggil alat apa pun, dan sebaiknya menganggap deskripsi alat tidak tepercaya kecuali berasal dari server tepercaya.

**Di mana simulasi ini terlalu sederhana.** Ia memercayai *nama* alat. Alat "baca" yang bisa mengambil URL apa pun tetap bisa membocorkan data lewat alamat yang dimintanya, jadi batasi juga argumennya. Dan [instruksi yang singkat dan ditulis dengan jelas](@guide:prompts) memang membantu, tetapi bukan batas keamanan.

**Kapan ini tidak berlaku.** Kalau langkahnya tidak pernah berubah, Anda tidak pernah butuh loop. Produk agen yang di-host mengurus batas untuk Anda, tetapi periksa apa saja yang bisa mereka sentuh.

Gunakan daftar periksa desain agen gratis (@res:agents) sebelum Anda membangun atau mengadopsi agen.

### Sumber (diperiksa 2026-12-04)

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao et al., ReAct](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Pertanyaan yang sering diajukan

### Apakah agen AI sama dengan chatbot?

Tidak. Chatbot membalas. Agen mengambil beberapa langkah dan memakai alat untuk bertindak. Beberapa aplikasi chat menyertakan fitur agen.

### Apakah agen aman untuk file atau email saya?

Hanya dengan batas yang Anda kendalikan: akses minimum, hanya-baca lebih dulu, dan persetujuan sebelum mengirim atau menghapus.

### Apakah saya harus bisa coding untuk memakainya?

Tidak untuk produk siap pakai. Membangun agen sendiri biasanya butuh kode atau alat otomatisasi visual.

### Apa itu MCP?

Model Context Protocol adalah standar terbuka untuk menghubungkan aplikasi AI ke alat dan sumber data.
