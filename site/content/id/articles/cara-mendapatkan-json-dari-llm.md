---
id: structured-output
title: Cara Mendapatkan JSON yang Andal dari LLM
description: Gunakan structured output berbatas skema, lalu validasi di kode. Validator Python yang bisa dijalankan dengan retry, dan kasus gagalnya.
order: 204
category: prompting
tags: structured output|JSON|prompting
tagkeys: structured-output|json|prompting
flow: Definisikan skema>Pakai structured output>Cek stop reason>Validasi di kode>Coba lagi dengan errornya
glance: Opsi terbaik=skema yang ditegakkan API|Tetap perlu=pemeriksaan di kode Anda|Awasi=penolakan dan jawaban terpotong
anchors: LLM structured output|mendapatkan JSON dari LLM|JSON schema LLM|AI mengembalikan JSON
sources: Claude: structured outputs|https://platform.claude.com/docs/en/build-with-claude/structured-outputs;;OpenAI: structured outputs|https://developers.openai.com/api/docs/guides/structured-outputs;;Gemini API: structured output|https://aistudio.google.com/docs/structured-output;;Python: json module|https://docs.python.org/3/library/json.html
related: prompts, system-prompts, system-vs-user-prompt, ai-regex, agents, prompt-injection
level: Menengah
value: Validator stdlib dan loop retry yang sudah diuji, yang menolak masukan yang secara bawaan diterima Python, plus tabel gejala ke perbaikan.
format: troubleshooting
opening: answer-first
date: 2027-01-08
publish_at: 2027-01-08T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Untuk mendapatkan JSON yang andal dari LLM, lakukan tiga hal. Pertama, gunakan fitur **structured output** dari penyedia Anda dengan JSON Schema, bukan hanya kalimat "balas dalam JSON". Kedua, periksa mengapa jawaban berhenti. Ketiga, **validasi hasilnya di kode Anda sendiri** dan coba lagi dalam jumlah terbatas, dengan mengirim balik error yang persis. Skema menentukan bentuk jawaban. Skema tidak membuktikan nilainya benar.

## Mengapa "tolong kembalikan JSON" gagal

Prompt adalah permintaan, bukan batasan. Jawabannya bisa tampak baik di jendela chat dan tetap merobohkan parser Anda. Gejala umum dan perbaikannya:

| Gejala | Penyebab mungkin | Perbaikan |
| --- | --- | --- |
| Ada teks sebelum JSON | Model sedang bergaya ngobrol | Structured output; kalau tidak, tolak dan coba lagi |
| JSON dibungkus code fence | Kebiasaan format chat | Kupas satu fence terluar, tidak lebih |
| Berakhir di tengah | Batas token keluaran | Periksa stop reason, naikkan batas |
| Angka datang sebagai string | Tipe tidak pernah ditentukan | Tulis tipe di skema, periksa |
| Kategori karangan | Field terbuka | Gunakan `enum` |
| Bentuk sah, nilai salah | Model menebak | Pemeriksaan bisnis, tinjauan manusia |

Baris-baris awal adalah masalah format. Baris terakhir adalah masalah [halusinasi](@guide:hallucination), dan tidak ada parser yang bisa menyelesaikannya.

## Tiga tingkat kendali

**Tingkat 1: hanya prompt.** Jelaskan field, beri satu contoh, dan minta hanya objeknya yang dikembalikan. Ini bekerja di mana saja, termasuk aplikasi chat, tetapi tidak menjamin apa pun. [Menulis prompt yang lebih jelas](@guide:prompts) membantu, dan [Prompt Builder](/id/apps/prompt-builder/) adalah tempat untuk menyusun instruksinya.

**Tingkat 2: JSON mode.** Sebagian API menawarkan mode yang menghasilkan JSON sah tanpa menegakkan skema Anda. [Panduan OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) menarik garis ini: JSON mode maupun Structured Outputs sama-sama menghasilkan JSON sah, tetapi hanya yang kedua mengikuti skema Anda, dan ia menyarankan Structured Outputs bila memungkinkan.

**Tingkat 3: keluaran berbatas skema.** Anda mengirim JSON Schema bersama permintaan. Inilah pilihan bawaan yang sebaiknya dipakai.

## Istilah di tiap penyedia

Nama di bawah dibaca dari halaman resmi pada 2026-12-05. Nama berubah, jadi buka halamannya sebelum menyalin.

| Penyedia | Tempat skema | Patut diketahui |
| --- | --- | --- |
| [Claude API](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `output_config.format`, type `json_schema` | Objek butuh `additionalProperties: false`; batas numerik dan panjang string tidak didukung dalam skema mentah |
| [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) | `text.format`, type `json_schema`, `strict: true` | Penolakan dan jawaban tidak lengkap harus ditangani terpisah |
| [Gemini API](https://aistudio.google.com/docs/structured-output) | `response_format` dengan `mime_type: application/json` dan `schema` | Hanya subset JSON Schema; sebagian kata kunci tidak ditegakkan |

Masing-masing mendukung **subset** JSON Schema, dan subsetnya berbeda. Untuk Claude API, helper SDK dapat menghapus batasan yang tidak didukung dari yang dikirim dan tetap memvalidasi yang asli; dengan skema mentah, fitur yang tidak didukung menghasilkan error 400.

Bila model seharusnya memanggil fungsi Anda alih-alih menjawab Anda, gunakan pemanggilan alat. Itulah kasus umum dalam pengaturan [agen AI](@guide:agents) dan [MCP](@guide:mcp).

## Rancang skema yang bisa diisi model

- Beri nama field sesuai artinya: `delivery_date`, bukan `d1`.
- Gunakan `enum` untuk pilihan tertutup. Tambahkan nilai `other` atau `unknown` agar model tidak dipaksa berbohong.
- Izinkan `null` untuk informasi yang bisa saja tidak ada di masukan.
- Jaga kedalaman bersarang tetap dangkal. Halaman Gemini memperingatkan bahwa skema yang sangat besar atau bersarang dalam bisa ditolak.
- Tambahkan teks `description` bila field ambigu.

Taruh aturan tugas di [system prompt](@guide:system-prompts) dan bentuknya di skema. Jangan memelihara dua deskripsi berbeda untuk field yang sama.

## Validasi dan coba lagi (bisa dijalankan)

Skrip ini hanya butuh Python 3.9 atau lebih baru. Tanpa jaringan dan tanpa kunci. Model palsu mengembalikan tiga jawaban tetap: satu dengan basa-basi, satu dengan tipe salah, satu dibungkus code fence tetapi benar.

```python
import json

SCHEMA = {"name": str, "priority": ("low", "medium", "high"), "quantity": int, "price": float}

def no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)

def no_constants(name):
    raise ValueError("not valid JSON: " + name)

def parse(text):
    text = text.strip()
    fence = "`" * 3
    if text.startswith(fence) and text.endswith(fence):
        text = text[3:-3].removeprefix("json").strip()
    try:
        data = json.loads(text, object_pairs_hook=no_duplicates, parse_constant=no_constants)
    except RecursionError:
        raise ValueError("nested too deeply")
    if not isinstance(data, dict):
        raise ValueError("top level must be an object")
    if set(data) != set(SCHEMA):
        raise ValueError("missing or extra keys: " + ", ".join(sorted(set(data) ^ set(SCHEMA))))
    if not isinstance(data["name"], str) or not data["name"].strip():
        raise ValueError("name must be a non-empty string")
    if data["priority"] not in SCHEMA["priority"]:
        raise ValueError("priority must be low, medium or high")
    if type(data["quantity"]) is not int or data["quantity"] < 1:
        raise ValueError("quantity must be an integer >= 1")
    price = data["price"]
    if type(price) not in (int, float) or not 0 <= price <= 1e9:
        raise ValueError("price must be a number from 0 to 1e9")
    return data

def get_json(ask, prompt, max_tries=3):
    message = prompt
    for attempt in range(1, max_tries + 1):
        reply, stop = ask(message)
        if stop == "refusal":
            raise RuntimeError("model refused")
        try:
            if stop == "max_tokens":
                raise ValueError("reply was cut off")
            return parse(reply), attempt
        except ValueError as error:
            print(f"attempt {attempt} rejected: {error}")
            message = f"{prompt}\nYour last reply was rejected: {error}. Return only the JSON object."
    raise RuntimeError("no valid JSON after retries")

# A fake model with fixed replies, so the run is repeatable and offline.
good = '{"name": "keyboard", "priority": "high", "quantity": 2, "price": 19.5}'
fence = "`" * 3
replies = iter([
    ("Sure! Here is your JSON: " + good, "end_turn"),
    (good.replace("2,", '"2",'), "end_turn"),
    (fence + "json\n" + good + "\n" + fence, "end_turn"),
])
data, attempts = get_json(lambda message: next(replies), "Extract the order as JSON.")
print("accepted on attempt", attempts, data)

assert attempts == 3 and data["quantity"] == 2
bad = [
    good[:-10],
    good.replace("19.5", "NaN"),
    good.replace("19.5", "1e999"),
    good.replace("19.5", "1" + "0" * 400),
    "[" * 100000,
    good.replace('"quantity": 2', '"quantity": true'),
    good.replace('"name"', '"price": 1, "name"'),
    good.replace("high", "urgent"),
    "[" + good + "]",
]
for text in bad:
    try:
        parse(text)
    except ValueError:
        continue
    raise AssertionError("should have been rejected: " + text)
print("all", len(bad), "bad inputs rejected")
```

Simpan sebagai `check_json.py` dan jalankan `python3 check_json.py`. Keluaran dari eksekusi kami pada 2026-12-05:

```text
attempt 1 rejected: Expecting value: line 1 column 1 (char 0)
attempt 2 rejected: quantity must be an integer >= 1
accepted on attempt 3 {'name': 'keyboard', 'priority': 'high', 'quantity': 2, 'price': 19.5}
all 9 bad inputs rejected
```

Ini menguji validator dan loop, bukan model apa pun. Untuk pemakaian nyata, ganti lambda dengan fungsi yang memanggil penyedia Anda dan mengembalikan `(text, stop_reason)`. String alasan `refusal` dan `max_tokens` adalah yang dipakai Claude; petakan nilai penyedia lain ke sana.

Pada jawaban terpotong, mencoba lagi dengan batas yang sama kemungkinan gagal lagi. Naikkan batas keluaran di dalam fungsi `ask` Anda. Lihat [apa itu token](@guide:tokens) untuk cara batas dihitung.

## Jebakan yang lolos dari skema

**Penolakan dan pemotongan.** [Halaman Anthropic](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) menyebut penolakan mengembalikan status 200 dengan `stop_reason: "refusal"`, dan teksnya mungkin tidak cocok dengan skema. Berhenti karena `max_tokens` bisa membuatnya tidak lengkap. OpenAI menjelaskan field `refusal` dan status `incomplete`.

**Kapitalisasi enum.** Halaman Claude yang sama menyebut kapitalisasi string `enum` dan `const` tidak dijamin. Di situ, bandingkan tanpa peduli huruf besar-kecil, lalu petakan ke nilai baku Anda. Contoh di atas sengaja ketat.

**Python itu longgar.** Menurut [dokumentasi modul json](https://docs.python.org/3/library/json.html), `json.loads` menerima `NaN` dan `Infinity`, dan hanya menyimpan nilai terakhir dari key yang berulang. Dua hook dalam skrip menolak keduanya. Literal raksasa seperti `1e999` tetap ter-parse menjadi tak hingga, dan bilangan bulat 400 digit diterima tetapi terlalu besar untuk diubah ke float, karena itu ada batas atas pada `price` (tetapkan sendiri).

**`True` adalah bilangan bulat di Python.** `isinstance(True, int)` bernilai benar, jadi skrip memakai `type(...) is int`.

**Masukan tidak tepercaya.** JSON sah yang diekstrak dari email tetap bisa membawa nilai dari penyerang. Baca [pertahanan prompt injection](@guide:prompt-injection) sebelum menindaklanjutinya secara otomatis.

## Kapan saran ini tidak cocok

Bila manusia yang membaca jawaban, teks biasa umumnya lebih baik. Bila keluarannya prosa panjang, memasukkan semuanya ke satu string JSON menambah risiko escaping dan sedikit nilai. Dan bila aturan atau regular expression bisa mengekstrak field dengan tepat, Anda mungkin tidak butuh model sama sekali.

## Lebih dalam

Constrained decoding membatasi token mana yang boleh dihasilkan model agar keluarannya sesuai dengan tata bahasa yang dibangun dari skema Anda. Anthropic mendokumentasikan konsekuensi yang patut diantisipasi: pemakaian pertama suatu skema menambah latensi kompilasi, tata bahasa hasil kompilasi di-cache 24 jam sejak pemakaian terakhir, dan skema rumit bisa ditolak dengan error 400. Field opsional dan tipe union menambah kerumitan.

Urutan juga bisa berpengaruh. Pada Claude API, properti wajib dikeluarkan dulu, lalu yang opsional. Jangan bergantung pada urutan key di parser Anda.

JSON Schema itu sendiri bisa di-cache terpisah dari pesan Anda, jadi jangan taruh data pribadi atau rahasia pada nama properti atau nilai enum.

Terakhir, ukur pada data Anda sendiri. Simpan berkas berisi masukan nyata dengan keluaran yang diharapkan, jalankan setelah setiap perubahan prompt, skema, atau model, dan hitung dua angka secara terpisah: jawaban yang gagal validasi, dan jawaban yang lolos tetapi salah.

## Pertanyaan yang sering diajukan

### Apakah structured output menjamin jawaban benar?

Tidak. Ia membatasi bentuk. Dokumentasi Gemini juga menyarankan selalu memvalidasi nilai di aplikasi Anda.

### Bisakah mendapat JSON dari aplikasi chat tanpa API?

Anda bisa memintanya dengan daftar field dan contoh. Anggap hasilnya belum diverifikasi dan lewatkan ke parser sebelum dipakai.

### Haruskah kode saya memperbaiki JSON rusak secara otomatis?

Hati-hati. Mengupas satu code fence terluar berisiko rendah. Menebak kurung yang hilang bisa mengubah jawaban terpotong menjadi data salah yang tampak lengkap. Lebih baik coba lagi.

### Berapa kali percobaan ulang yang diizinkan?

Pilih angka tetap yang kecil; contoh memakai tiga. Bila terus gagal, catat masukannya dan kirim ke manusia, karena skema atau prompt kemungkinan perlu dikerjakan.
