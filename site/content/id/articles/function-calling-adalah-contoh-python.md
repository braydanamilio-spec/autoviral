---
id: function-calling
title: Function Calling (Tool Use) Dijelaskan dengan Python
description: Model tidak menjalankan fungsi Anda. Ia meminta, kode Anda menjalankannya dan mengirim hasilnya. Loop alat stdlib dengan pemeriksaan keamanan.
order: 208
category: agents-tools
tags: function calling|tool use|AI agent
tagkeys: function-calling|tool-use|ai-agent
flow: Jelaskan alat>Model minta panggilan>Periksa permintaan>Jalankan kode Anda>Kembalikan hasil
glance: Siapa menjalankan kode=aplikasi Anda|Penghubung panggilan dan hasil=call id|Wajib ada=pemeriksaan dan batas giliran
anchors: function calling adalah|LLM tool use|cara kerja function calling|AI memanggil fungsi
sources: Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: define tools|https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools;;Claude: handle tool calls|https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls;;OpenAI: function calling|https://developers.openai.com/api/docs/guides/function-calling;;Gemini API: function calling|https://aistudio.google.com/docs/function-calling
related: agents, structured-output, mcp-config-errors, mcp, prompt-injection
level: Menengah
value: Loop alat offline teruji yang menangani panggilan paralel, alat tak dikenal, pencarian gagal, dan penolakan aksi tulis, plus peta nama field di tiga API.
format: explainer-deep
opening: definition-contrast
date: 2027-01-26
publish_at: 2027-01-26T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Function calling, disebut juga pemanggilan alat, membuat model bahasa bisa **meminta** program Anda menjalankan sebuah fungsi. Model tidak menjalankannya sendiri. Anda mendeskripsikan fungsi, model membalas dengan nama dan argumen, kode Anda memutuskan apakah dieksekusi, lalu Anda mengirim hasilnya agar model bisa menyelesaikan jawabannya.

Perbedaan itu penting. Model mengusulkan; aplikasi Anda yang bertindak, dan aplikasi Anda yang bertanggung jawab atas apa yang terjadi.

## Satu putaran dengan bahasa sederhana

Bayangkan pelanggan bertanya kepada bot dukungan di mana pesanan A100. Model tidak pernah melihat database Anda. Pertukarannya begini:

1. Aplikasi Anda mengirim pertanyaan beserta deskripsi alat `get_order`.
2. Model pada intinya membalas, "panggil `get_order` dengan `order_id` A100".
3. Kode Anda mencari pesanan itu.
4. Aplikasi Anda mengirim permintaan baru berisi pesan sebelumnya dan hasilnya.
5. Model menulis jawaban, atau meminta alat lain.

Langkah 2 sampai 4 bisa berulang. Loop yang terus berjalan sampai model berhenti meminta adalah inti sebagian besar [agen AI](@guide:agents).

Ini berbeda dari [output JSON terstruktur](@guide:structured-output). Output terstruktur membentuk **jawaban** yang Anda terima. Function calling adalah **permintaan untuk bertindak** di tengah percakapan.

## Isi definisi alat

Sebuah definisi punya tiga bagian: nama, deskripsi, dan schema parameter. Di Claude API namanya `name`, `description`, dan `input_schema`, dan [dokumentasinya](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) menyebut deskripsi yang rinci sebagai faktor yang jauh paling penting bagi kinerja alat.

Deskripsi yang lemah berbunyi "Mengambil pesanan." Deskripsi yang berguna menyebut apa yang dikembalikan, kapan dipakai, kapan tidak, dan seperti apa tiap argumennya. Contohnya:

```text
get_order: Cari satu pesanan berdasarkan id (satu huruf diikuti angka).
Mengembalikan status dan kota tujuan. Pakai saat pengguna menanyakan
pesanan tertentu. Tidak bisa mencari berdasarkan nama pelanggan dan tidak mengubah apa pun.
```

Letakkan aturan perilaku untuk seluruh asisten di [system prompt](@guide:system-prompts), dan aturan tentang satu fungsi di deskripsi fungsi tersebut.

## Ide sama, tiga set nama

Nama-nama ini dibaca dari halaman resmi pada 2026-12-05. Periksa halamannya sebelum menyalin.

| | [Claude API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) | [OpenAI Responses](https://developers.openai.com/api/docs/guides/function-calling) | [Gemini API](https://aistudio.google.com/docs/function-calling) |
| --- | --- | --- | --- |
| Model meminta | blok `tool_use` | item `function_call` | step `function_call` |
| Argumen | objek `input` | `arguments`, string JSON yang harus di-parse | `arguments` |
| Pengenal panggilan | `id` | `call_id` | `id` |
| Anda membalas | `tool_result` dengan `tool_use_id` | `function_call_output` dengan `call_id` | `function_result` dengan `call_id` |

Di Claude API, respons yang menginginkan alat klien memiliki `stop_reason: "tool_use"`. Hasilnya masuk ke pesan `user` yang datang tepat setelah pesan assistant, satu hasil untuk setiap panggilan, dan blok hasil diletakkan sebelum teks apa pun.

Claude juga menawarkan **server tools**, seperti pencarian web, yang berjalan di sisi Anthropic. Artikel ini membahas alat yang berjalan di kode Anda.

## Loop alat yang bisa Anda jalankan

Skrip ini hanya memakai pustaka standar Python, tanpa key dan tanpa jaringan. Pengganti berskrip berperan sebagai model dan memakai blok gaya Claude. Ia meminta dua pencarian sekaligus, lalu pembatalan, lalu alat yang tidak ada.

```python
import json

ORDERS = {"A100": {"status": "shipped", "city": "Da Nang"}}
sent = []

def get_order(order_id):
    if order_id not in ORDERS:
        raise LookupError("no order with id " + order_id)
    return ORDERS[order_id]

def cancel_order(order_id):
    sent.append(order_id)
    return {"cancelled": order_id}

# name: (function, required string arguments, changes data?)
TOOLS = {
    "get_order": (get_order, ("order_id",), False),
    "cancel_order": (cancel_order, ("order_id",), True),
}

def run_tool(call, approve):
    def result(content, error=False):
        return {"type": "tool_result", "tool_use_id": call["id"],
                "content": content, "is_error": error}
    if call["name"] not in TOOLS:
        return result("unknown tool: " + call["name"], True)
    function, required, writes = TOOLS[call["name"]]
    args = call["input"]
    if (not isinstance(args, dict) or set(args) != set(required)
            or not all(isinstance(args[k], str) for k in required)):
        return result("expected string arguments: " + ", ".join(required), True)
    if writes and not approve(call["name"], args):
        return result("the user did not approve this action", True)
    try:
        return result(json.dumps(function(**args)))
    except LookupError as error:
        return result(str(error), True)

def agent(model, question, approve, max_turns=5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_turns):
        reply = model(messages)
        messages.append({"role": "assistant", "content": reply["content"]})
        if reply["stop_reason"] != "tool_use":
            return reply["content"][0]["text"], messages
        results = [run_tool(block, approve)
                   for block in reply["content"] if block["type"] == "tool_use"]
        messages.append({"role": "user", "content": results})
    raise RuntimeError("too many tool turns")

def use(call_id, name, **args):
    return {"type": "tool_use", "id": call_id, "name": name, "input": args}

# A scripted stand-in for the model, so the run is offline and repeatable.
script = iter([
    {"stop_reason": "tool_use", "content": [use("t1", "get_order", order_id="A100"),
                                            use("t2", "get_order", order_id="Z999")]},
    {"stop_reason": "tool_use", "content": [use("t3", "cancel_order", order_id="A100")]},
    {"stop_reason": "tool_use", "content": [use("t4", "delete_everything")]},
    {"stop_reason": "end_turn", "content": [
        {"type": "text", "text": "A100 has shipped. I did not cancel it."}]},
])

answer, history = agent(lambda messages: next(script), "Where is A100? And Z999?",
                        approve=lambda name, args: False)
for message in history:
    if message["role"] == "user" and isinstance(message["content"], list):
        for item in message["content"]:
            print(item["tool_use_id"], "error" if item["is_error"] else "ok", item["content"])
print(answer)
assert sent == []
```

Simpan sebagai `tool_loop.py` dan jalankan `python3 tool_loop.py`. Saat kami menjalankannya pada 2026-12-05, hasilnya:

```text
t1 ok {"status": "shipped", "city": "Da Nang"}
t2 error no order with id Z999
t3 error the user did not approve this action
t4 error unknown tool: delete_everything
A100 has shipped. I did not cancel it.
```

Baca output baris demi baris:

- `t1` berhasil, jadi datanya kembali sebagai hasil biasa.
- `t2` gagal. Loop tidak crash; ia mengembalikan alasannya dengan `is_error`, sehingga model bisa memperbaiki diri atau memberi tahu pengguna.
- `t3` akan mengubah data, dan fungsi `approve` menolak. Tidak ada yang dibatalkan, dan `assert` terakhir memeriksanya.
- `t4` tidak ada di daftar. Hanya nama yang Anda daftarkan yang bisa berjalan.

Ini menguji loop dan pengamannya, bukan penilaian model mana pun. Untuk memakai API sungguhan, ganti `lambda` dengan fungsi yang mengirim `messages` dan definisi alat Anda, lalu mengembalikan `content` dan `stop_reason` dari balasan. Contoh ini membaca blok pertama sebagai teks akhir dan hanya menangani `LookupError`. Kode nyata harus mencari blok teks, menangani stop reason lain, dan menangkap error yang benar-benar bisa dilempar fungsi Anda.

## Aturan sebelum membiarkannya menyentuh hal nyata

Schema memberi tahu model apa yang harus dikirim. Kode Anda tetap harus memeriksanya.

- **Pakai allowlist nama.** Cari fungsi di dictionary. Jangan pernah memberikan string pilihan model ke `eval`, `getattr` pada modul, atau shell.
- **Validasi argumen.** Periksa tipe, rentang, dan kepemilikan. Order id yang bentuknya benar bisa saja milik pelanggan lain.
- **Ambil identitas dari sesi, bukan dari model.** User id harus berasal dari sistem login Anda, tidak pernah dari argumen alat.
- **Jaga aksi tulis.** Menghapus, membayar, dan mengirim butuh konfirmasi manusia atau aturan tegas di kode.
- **Batasi giliran.** Contoh ini berhenti setelah lima. Tanpa batas, loop yang bingung terus menghabiskan biaya.
- **Jaga hasil tetap kecil.** Kembalikan field yang dibutuhkan model, bukan seluruh baris database.

Hasil alat sering membawa teks dari luar, seperti email atau halaman web. Panduan Anthropic adalah memperlakukan konten itu sebagai tidak tepercaya, karena bisa berisi instruksi yang ditujukan ke model. Baca [pertahanan prompt injection](@guide:prompt-injection) sebelum menghubungkan alat yang membaca teks orang lain dengan alat yang bisa bertindak.

Untuk versi cetak pertanyaan desainnya, lihat [daftar periksa desain agen](@res:agents).

## Kapan sebaiknya tidak dipakai

Jika program Anda sudah tahu fungsi mana yang harus dipanggil, panggil saja. Langkah tetap seperti "ambil pesanan, lalu rangkum" tidak butuh keputusan model: jalankan sendiri pencariannya dan taruh hasilnya di prompt. Lebih murah diuji dan lebih sedikit cara gagalnya.

Pemanggilan alat layak dipakai saat pilihannya bergantung pada apa yang ditulis orang. Jika Anda ingin berbagi alat yang sama ke beberapa aplikasi AI, lihat [MCP](@guide:mcp), protokol untuk menyediakannya.

## Lebih dalam

**Definisi memakan token.** Nama, deskripsi, dan schema dikirim sebagai input, begitu pula blok panggilan dan hasil. Lihat [apa itu token](@guide:tokens), dan pakai [Penghitung Biaya Agen AI](/id/apps/agent-cost-estimator/) untuk melihat bagaimana loop yang mengirim ulang riwayat membengkak.

**Terlalu banyak alat mengganggu pemilihan.** OpenAI menyarankan, sebagai pedoman lunak, kurang dari 20 fungsi tersedia di awal giliran. Halaman Gemini menyebut akurasi pemilihan turun saat kandidat bertambah. Gabungkan yang hampir sama dan muat alat yang jarang dipakai hanya saat perlu.

**Schema ketat.** Claude dan OpenAI sama-sama menawarkan `strict: true`. Di OpenAI, strict mode mewajibkan `additionalProperties: false` pada setiap objek dan semua properti tercantum di `required`; nilai opsional dinyatakan dengan mengizinkan `null`. Strict mode membatasi bentuk, bukan apakah nilainya masuk akal. Jika argumen datang sebagai string rusak saat Anda debugging manual, [alat Perbaikan & Validator JSON LLM](/id/apps/llm-json-fixer/) bisa membantu melihat penyebabnya.

**Mengendalikan pilihan.** Tiap API punya pengaturan `tool_choice`: otomatis, dipaksa, atau tidak ada, dengan ejaan berbeda. Anthropic mendokumentasikan bahwa sebagian model menolak pemakaian alat yang dipaksa, jadi periksa sebelum mengandalkannya.

**Panggilan paralel.** Satu balasan bisa berisi beberapa panggilan. Tangani semuanya. Operasi baca boleh dijalankan bersamaan, tetapi pikirkan urutannya sebelum menjalankan operasi tulis secara paralel.

**Retry.** API model bisa menolak permintaan di tengah loop. Ulangi permintaan API-nya, bukan alat yang sudah berjalan, dan lihat [menangani rate limit 429](@guide:rate-limit-429). Untuk alat tulis, catat call id yang sudah dieksekusi agar restart tidak mengulanginya.

**Ukur.** Simpan daftar pertanyaan beserta alat dan argumen yang diharapkan, termasuk pertanyaan yang tidak boleh memanggil alat. Jalankan ulang setelah setiap perubahan deskripsi atau model, seperti di [evaluasi LLM untuk pemula](@guide:llm-eval).

## Pertanyaan yang sering diajukan

### Apakah model menjalankan kode saya?

Tidak, untuk alat yang Anda definisikan. Model mengembalikan permintaan, dan aplikasi Anda yang menjalankannya. Server tools dari vendor adalah pengecualian: berjalan di infrastruktur vendor.

### Apakah function calling sama dengan agen?

Tidak. Satu panggilan dan satu balasan adalah function calling. Agen biasanya mengulang loop, memilih langkah berikutnya dari hasil sebelumnya sampai tujuan atau batas tercapai.

### Apa yang harus dikembalikan saat alat gagal?

Kembalikan error singkat dan spesifik, misalnya id mana yang tidak ditemukan. Di Claude API, set `is_error` ke true. Jangan sertakan stack trace atau rahasia.

### Mengapa API menolak hasil alat saya?

Di Claude API, penyebab umumnya adalah hasil yang hilang untuk salah satu panggilan, pesan lain yang terselip antara panggilan dan hasil, atau teks yang diletakkan sebelum blok hasil.

### Bisakah model mengarang nilai argumen?

Bisa. Anthropic mencatat bahwa saat nilai wajib tidak ada dalam permintaan, model mungkin menyimpulkannya sendiri. Validasi, dan tanyakan ke pengguna bila itu penting.
