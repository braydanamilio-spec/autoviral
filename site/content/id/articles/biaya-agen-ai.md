---
id: agent-cost
title: Biaya Agen AI: Mengapa Membengkak dan Cara Memperkirakannya
description: Rumus dan skrip Python untuk menghitung biaya satu eksekusi agen per jumlah langkah, dengan harga Claude API 2026-12-06, dengan dan tanpa prompt caching.
order: 202
category: agents-tools
tags: Agen|biaya API|prompt caching
tagkeys: ai-agent|cost|prompt-caching
flow: Hitung token tetap>Hitung token per langkah>Pilih jumlah langkah>Hitung biaya dengan dan tanpa cache>Tetapkan batas
glance: Akar masalah=riwayat dikirim ulang tiap langkah|20 langkah=595.000 token input (asumsi)|Perbaikan pertama=batasi jumlah langkah
anchors: biaya agen AI|biaya menjalankan agen AI|kalkulator biaya Claude API|penghematan prompt caching
sources: Harga Claude API|https://platform.claude.com/docs/en/about-claude/pricing;;Claude: prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Claude: ikhtisar penggunaan alat|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: penghitungan token|https://platform.claude.com/docs/en/build-with-claude/token-counting
related: agents, caching, claude-api-errors-and-cost, context, tokens
level: Menengah
value: Model biaya per jumlah langkah yang bisa dijalankan, tabel tiga model Claude dengan dan tanpa caching, serta tuas penghematan yang diurutkan menurut dampak.
format: experiment
opening: number-from-a-source
date: 2026-12-07
publish_at: 2026-12-07T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Claude Sonnet 5.5 berharga 2 dolar AS per sejuta token input dan 10 dolar AS per sejuta token output ([halaman harga](https://platform.claude.com/docs/en/about-claude/pricing), dicek 2026-12-06). Kedengarannya murah. Namun satu eksekusi agen 20 langkah dengan asumsi di bawah membaca **595.000 token input** dan berbiaya sekitar **1,29 dolar AS** tanpa caching, atau **0,29 dolar AS** dengan caching. Pada seratus eksekusi per hari, selisihnya sekitar 100 dolar AS.

Ini perhitungan dari asumsi yang dinyatakan, bukan tagihan nyata. Rumusnya ada di bawah agar Anda bisa memasukkan angka sendiri. Untuk formulir cepat, pakai [estimator biaya agen](/id/apps/agent-cost-estimator/).

## Mengapa tagihan tumbuh lebih cepat daripada jumlah langkah

API tidak mengingat apa pun untuk Anda. Di setiap langkah, [agen](@guide:agents) mengirim ulang system prompt, definisi alat, serta semua panggilan alat dan hasil sebelumnya. Langkah ke-20 membayar semua dari 19 langkah sebelumnya.

Misalkan `S` bagian tetap, `H` tambahan riwayat tiap langkah, dan `n` jumlah langkah. Total token input:

```text
n × S + H × n × (n − 1) / 2
```

Suku kedua tumbuh secara kuadrat. Dengan `S` = 6.000 dan `H` = 2.500: 5 langkah membaca 55.000 token, 20 langkah membaca 595.000, 40 langkah membaca 2.190.000. Menggandakan langkah dari 20 ke 40 mengalikan input sekitar 3,7.

## Asumsinya

| Pengaturan | Nilai | Asal angka nyata Anda |
| --- | --- | --- |
| System prompt dan alat | 6.000 token | [Penghitungan token](https://platform.claude.com/docs/en/build-with-claude/token-counting) sebelum mengirim |
| Hasil alat per langkah | 2.000 token | Penghitungan token, atau pertambahan total input antar langkah dikurangi output sebelumnya |
| Output per langkah | 500 token | Kolom `usage` |
| Cache | tulis 5 menit, setiap langkah dalam 5 menit | Kolom cache read dan write di `usage` |

Definisi alat juga dihitung sebagai token input. Halaman harga juga mencantumkan system prompt tool-use yang ditambahkan API, misalnya 286 token pada Sonnet 5.5 dengan `auto`. Kami menghitungnya di dalam 6.000.

## Harga yang dipakai

USD per sejuta token, dari [halaman harga Anthropic](https://platform.claude.com/docs/en/about-claude/pricing) per 2026-12-06:

| Model | Input | Tulis cache 5 menit | Baca cache | Output |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5 (prompt hingga 100.000 token) | 0,10 | 0,125 | 0,01 | 0,50 |
| Claude Sonnet 5.5 | 2 | 2,50 | 0,10 | 10 |
| Claude Opus 5.5 | 4 | 5 | 0,20 | 20 |

Biaya baca cache adalah 0,05 kali harga input pada Sonnet 5.5 dan Opus 5.5, serta 0,1 kali pada Haiku 5.5, sesuai halaman harga. Haiku 5.5 punya tingkat harga lebih tinggi untuk prompt di atas 100.000 token (0,50 USD input, 2,50 USD output). Eksekusi agen yang panjang mudah melewatinya.

## Jalankan angkanya

Simpan sebagai `agent_cost.py`, ubah `SYSTEM`, `PER_STEP`, `OUT`, dan jumlah langkah di loop `(5, 20, 40)`, lalu jalankan `python3 agent_cost.py`.

```python
PRICES = {  # USD per 1M tokens: input, 5-minute cache write, cache read, output
    "Claude Haiku 5.5": (0.10, 0.125, 0.01, 0.50),
    "Claude Sonnet 5.5": (2.00, 2.50, 0.10, 10.00),
    "Claude Opus 5.5": (4.00, 5.00, 0.20, 20.00),
}

SYSTEM, PER_STEP, OUT = 6000, 2000, 500

def run(model, steps, system=SYSTEM, per_step=PER_STEP, out=OUT, cache=False):
    price_in, price_write, price_read, price_out = PRICES[model]
    total = tokens_in = 0
    history = 0
    for step in range(steps):
        prompt = system + history
        tokens_in += prompt
        if not cache:
            total += prompt * price_in
        else:
            new = prompt if step == 0 else per_step + out
            total += new * price_write + (prompt - new) * price_read
        total += out * price_out
        history += out + per_step
    return total / 1_000_000, tokens_in

for model in PRICES:
    for steps in (5, 20, 40):
        plain, tokens = run(model, steps)
        cached, _ = run(model, steps, cache=True)
        if model == "Claude Haiku 5.5" and SYSTEM + (steps - 1) * (PER_STEP + OUT) > 100_000:
            print(f"{model:18} {steps:2} steps: prompt passes 100k tokens, higher Haiku tier applies")
            continue
        print(f"{model:18} {steps:2} steps: {tokens:>9,} input tokens  no cache ${plain:.4f}  cache ${cached:.4f}")
```

Hasil keluaran skrip kami, dalam USD per eksekusi:

| Model | 5 langkah | 20 langkah | 40 langkah |
| --- | --- | --- | --- |
| Haiku 5.5, tanpa cache / cache | 0,0067 / 0,0036 | 0,0645 / 0,0171 | di atas 100.000 token, tingkat lain |
| Sonnet 5.5, tanpa cache / cache | 0,135 / 0,069 | 1,290 / 0,288 | 4,580 / 0,667 |
| Opus 5.5, tanpa cache / cache | 0,270 / 0,138 | 2,580 / 0,576 | 9,160 / 1,335 |

Pada Sonnet 5.5 dengan 40 langkah, caching hampir 7 kali lebih murah. Pada 5 langkah hanya sekitar 2 kali, karena sedikit yang bisa dibaca ulang.

## Tuas penghematan, sesuai urutan

1. **Batasi langkah.** Pasang `max_steps` di loop Anda. Ini menghentikan agen yang macet.
2. **Aktifkan [prompt caching](@guide:caching).** Jaga awal prompt tidak berubah: timestamp di bagian atas instruksi sudah cukup untuk merusaknya. Lihat [dokumentasi](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) untuk panjang minimum dan masa berlaku.
3. **Pangkas hasil alat.** Kembalikan 20 baris yang relevan, bukan seluruh berkas. `H` ada di suku kuadrat.
4. **Rangkum riwayat lama** saat [jendela konteks](@guide:context) penuh, dan terima bahwa cache akan ditulis lagi sesudahnya.
5. **Sesuaikan model dengan tugas.** Klasifikasi atau ekstraksi mungkin cukup dengan model yang lebih murah, setelah Anda mengukur kualitasnya. Lihat [memilih model AI](@guide:choosing-an-ai-model).

Cek cepat tuas 3 dengan rumus: memangkas hasil alat dari 2.000 ke 500 token pada 20 langkah menurunkan input dari 595.000 ke 310.000, hampir separuh.

## Ukur sebelum percaya

Setiap respons API punya kolom `usage`. Catat per eksekusi: langkah, token input, tulis cache, baca cache, token output. Jika baca cache nol sejak langkah kedua, caching tidak bekerja.

Bandingkan estimasi dengan log setelah 20 sampai 50 eksekusi nyata. Sebarannya lebih penting daripada rata-rata: beberapa eksekusi 60 langkah bisa menjadi sebagian besar tagihan.

## Lebih dalam

Model ini mengabaikan beberapa hal: tulis cache 1 jam lebih mahal, alat sisi server menambah biaya (halaman harga mencantumkan web search 10 dolar AS per 1.000 pencarian, ditambah token), retry setelah error, dan [token thinking](https://platform.claude.com/docs/en/build-with-claude/thinking), yang aktif secara bawaan pada ketiga model ini dan ditagih sebagai output (500 token output per langkah harus sudah mencakupnya). Jika jeda antar langkah melebihi masa berlaku cache, Anda membayar untuk menulis lagi.

Bacaan terkait: [apa itu token](@guide:tokens), [apakah Anda perlu agen](@guide:agents), dan [kalkulator prompt caching](/id/apps/prompt-caching-calculator/).

## Pertanyaan yang sering diajukan

### Apakah agen di dalam aplikasi berlangganan dikenai biaya dengan cara yang sama?

Tidak. Artikel ini menghitung API bayar per token. Paket berlangganan punya batas dan aturan sendiri.

### Mana yang lebih penting, input atau output?

Output 5 kali lebih mahal per token pada model di atas, tetapi agen multi-langkah membaca sangat banyak. Pada eksekusi Sonnet 20 langkah tanpa cache, input 1,19 dolar AS dan output 0,10 dolar AS.

### Apakah caching membuat jawaban lebih buruk?

Caching memakai ulang teks prompt yang sudah diproses dan tidak mengubah apa yang Anda kirim. Tugas Anda menjaga prefix tetap identik.

### Bagaimana menghindari tagihan kejutan?

Tetapkan batas langkah dan token di kode, pasang batas belanja di konsol API, dan buat peringatan saat satu eksekusi melewati ambang pilihan Anda.
