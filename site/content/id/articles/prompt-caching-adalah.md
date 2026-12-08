---
id: caching
title: Mini-Proyek Prompt Caching: Lihat Cache Hit dalam 45 Menit
description: Simulasikan prompt cache secara offline, temukan penyebab awalan rusak, hitung titik impas, lalu pastikan hit lewat kolom usage dari panggilan API asli.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Simulator tagihan cache awalan secara offline (masa berlaku 5 menit vs 1 jam, empat pola lalu lintas), tabel titik impas untuk berbagai pengali baca, dan alat diff awalan, semuanya kami jalankan.
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
verified: 2026-12-04
updated: 2026-12-08
code_test: run
format: mini-project
opening: quote-from-docs
---

Dokumentasi Anthropic menyatakan, kurang lebih (parafrasa kami), bahwa API dapat melanjutkan dari awalan prompt yang sudah tersimpan alih-alih memprosesnya lagi, dan laporan pemakaian menunjukkan berapa banyak yang ditulis dan berapa banyak yang dibaca. Membaca itu mudah dan gampang diiyakan. Pertanyaan yang lebih sulit adalah apakah lalu lintas *Anda* benar-benar untung, karena fitur yang sama bisa menurunkan tagihan sekaligus menaikkannya.

Karena itu mini-proyek ini dimulai secara offline. Dalam sekitar 45 menit Anda akan mensimulasikan cache, menghitung titik impas, membuat alat kecil yang menemukan penyebab hit gagal, dan baru setelah itu (opsional) mengeluarkan beberapa sen untuk memastikannya di API asli. Langkah 1 sampai 3 hanya butuh Python 3. Kalau Anda hanya memakai aplikasi chat, Anda tidak bisa mengatur caching sendiri, tetapi aturan tata letaknya tetap membantu menyusun prompt yang panjang.

## Model mental dalam satu paragraf

Model memproses inputnya di setiap permintaan. Kalau satu blok instruksi yang panjang, ribuan [token](@guide:tokens), identik di seribu pertanyaan per hari, pekerjaan itu diulang seribu kali. Prompt caching menyimpan **awalan** yang sudah diproses untuk waktu terbatas. Permintaan berikutnya yang dimulai dengan isi yang persis sama membacanya kembali dengan tarif lebih rendah. Menulis entri bisa lebih mahal daripada input biasa, jadi cache yang tidak pernah dibaca adalah kerugian. Jawabannya dihasilkan dengan cara yang sama; hanya pemrosesan dan penagihan yang berubah.

## Langkah 1: titik impas, sebelum kode apa pun di server

Anggap harga awalan pada tarif input dasar sebagai 1. Pengali yang dipublikasikan Anthropic (diperiksa 2026-12-04) adalah 1,25 untuk tulis 5 menit, 2 untuk tulis 1 jam, dan 0,1 untuk baca, dengan tarif baca yang lebih rendah pada beberapa model baru (0,05 dan 0,025). Hitung berapa permintaan yang dibutuhkan sebelum caching menjadi lebih murah, dengan asumsi setiap permintaan setelah yang pertama kena hit.

```python
def cached_cost(n, write, read):
    return write + read * (n - 1)

print("write  read    cheaper from request #   cost of 10 requests (no cache = 10)")
for write in (1.25, 2.0):
    for read in (0.1, 0.05, 0.025):
        first = next(n for n in range(1, 100) if cached_cost(n, write, read) < n)
        print(f"{write:<6} {read:<7} {first:<24} {cached_cost(10, write, read):.3f}")
```

```text
write  read    cheaper from request #   cost of 10 requests (no cache = 10)
1.25   0.1     2                        2.150
1.25   0.05    2                        1.700
1.25   0.025   2                        1.475
2.0    0.1     3                        2.900
2.0    0.05    3                        2.450
2.0    0.025   3                        2.225
```

Dengan tulis 5 menit, permintaan kedua sudah menutup biayanya. Dengan tulis 1 jam, Anda butuh permintaan ketiga. Ini hanya mencakup awalan yang di-cache, bukan bagian yang berubah atau outputnya.

## Langkah 2: simulasikan lalu lintas Anda

Titik impas mengasumsikan hit. Hit yang nyata bergantung pada jeda antar permintaan. **Simulasi** ini mengikuti aturan dari dokumentasi Anthropic: masa berlaku diperpanjang setiap kali entri dipakai dan dihitung dari awal permintaan. Asumsi: satu awalan yang stabil, permintaan diberikan dalam menit sejak awal, setiap permintaan mulai tepat pada waktu yang tercantum, dan tidak ada pengusiran entri karena alasan lain.

```python
def bill(arrivals, ttl, write, read=0.1):
    expires, cost, hits = -1, 0.0, 0
    for t in arrivals:
        if t <= expires:
            cost += read
            hits += 1
        else:
            cost += write
        expires = t + ttl           # refreshed on write and on read
    return hits, round(cost, 2)

traffic = {
    "burst: 20 requests, 1 min apart": [i * 1 for i in range(20)],
    "steady: every 4 min":             [i * 4 for i in range(20)],
    "slow: every 8 min":               [i * 8 for i in range(20)],
    "rare: every 90 min":              [i * 90 for i in range(20)],
}
print(f"{'traffic':<33}{'no cache':>9}{'5 min':>14}{'1 hour':>14}")
for name, a in traffic.items():
    h5, c5 = bill(a, 5, 1.25)
    h60, c60 = bill(a, 60, 2.0)
    print(f"{name:<33}{len(a):>9}{c5:>8} ({h5:>2}h){c60:>8} ({h60:>2}h)")
```

```text
traffic                           no cache         5 min        1 hour
burst: 20 requests, 1 min apart         20    3.15 (19h)     3.9 (19h)
steady: every 4 min                     20    3.15 (19h)     3.9 (19h)
slow: every 8 min                       20    25.0 ( 0h)     3.9 (19h)
rare: every 90 min                      20    25.0 ( 0h)    40.0 ( 0h)
```

Tabel ini adalah seluruh keputusannya. Dengan lalu lintas padat, kedua masa berlaku bekerja dan tulis yang lebih murah menang. Pada satu permintaan setiap 8 menit, cache 5 menit ditulis 20 kali dan **lebih mahal daripada tanpa cache**, sedangkan cache 1 jam jauh lebih murah. Pada satu permintaan setiap 90 menit, keduanya rugi. Ganti daftar itu dengan cap waktu dari log Anda sendiri.

## Langkah 3: temukan penyebab awalan rusak

Pencocokan berjalan dari awal sekali, dan Anthropic menyusun awalan dengan urutan tools, lalu system, lalu messages. Satu perbedaan di bagian awal merusak semua yang sesudahnya. Fungsi bantu ini membandingkan dua permintaan dan menunjukkan di mana keduanya berbeda.

```python
import json

def first_difference(a, b):
    x, y = (json.dumps(r, ensure_ascii=False) for r in (a, b))
    i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y)))
    return i, len(x), x[max(0, i - 20): i + 20]

policy = "Refunds are reviewed by the support team. " * 40
good_a = {"system": policy, "question": "Where is my order?"}
good_b = {"system": policy, "question": "Can I get a refund?"}
bad_a = {"system": "Time 09:00:01. " + policy, "question": "Where is my order?"}
bad_b = {"system": "Time 09:00:07. " + policy, "question": "Where is my order?"}

for label, a, b in (("stable first", good_a, good_b), ("timestamp first", bad_a, bad_b)):
    i, total, around = first_difference(a, b)
    print(f"{label:<16} shared {i:>5} of {total} characters; differs at: {around!r}")
```

```text
stable first     shared  1708 of 1728 characters; differs at: 'am. ", "question": "Where is my order?"}'
timestamp first  shared    24 of 1743 characters; differs at: 'stem": "Time 09:00:01. Refunds are revie'
```

Karakter hanyalah pengganti: penyedia mencocokkan token atau blok konten, bukan karakter. Yang penting adalah bentuk hasilnya. Pertahankan urutan ini di proyek nyata:

```
[ stable ]   tool definitions
[ stable ]   system instructions, reference documents, examples
[ changing ] timestamps, user data, the current question
```

## Langkah 4 (opsional): pastikan di API asli

Kami **tidak** menjalankan bagian ini (butuh API key Anda sendiri). Bagian ini mengikuti bentuk permintaan di dokumentasi Anthropic. Instal `anthropic`, atur `ANTHROPIC_API_KEY` di variabel lingkungan, ganti placeholder dengan nama model terbaru, lalu jalankan dua kali dalam lima menit.

```py
import anthropic

client = anthropic.Anthropic()
STABLE = "You are a support assistant. " + "Refunds are reviewed by the support team. " * 600
resp = client.messages.create(
    model="MODEL_ID_HERE",
    max_tokens=100,
    system=[{"type": "text", "text": STABLE, "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "Summarize the policy."}],
)
u = resp.usage
print(u.cache_creation_input_tokens, u.cache_read_input_tokens, u.input_tokens)
```

Harapkan angka pertama yang besar pada run pertama dan angka kedua yang besar pada run berikutnya. Menurut dokumentasi, `input_tokens` hanya menghitung bagian setelah breakpoint terakhir, jadi total input yang sebenarnya adalah jumlah ketiganya.

Kalau angka baca tetap nol:

1. Apakah awalan melebihi minimum model? Anthropic mencantumkan 512 sampai 4.096 token tergantung model, dan prompt yang lebih pendek diproses tanpa caching dan tanpa galat.
2. Jalankan diff dari langkah 3 pada dua permintaan nyata.
3. Apakah nama, deskripsi, atau parameter alat berubah? Itu membatalkan seluruh cache.
4. Apakah jeda antar panggilan melebihi masa berlaku?
5. Apakah Anda mengirim permintaan secara paralel? Entri baru tersedia setelah respons pertama mulai.
6. Apakah `cache_control` ada di blok terakhir yang tetap sama, bukan di blok yang berubah?

## Lebih dalam

**Batas yang mengejutkan.** Di Anthropic Anda dapat mengatur hingga 4 breakpoint, dan pencarian mundur paling banyak 20 blok dari masing-masing, sehingga percakapan yang bertambah lebih dari itu di antara dua penulisan bisa meleset. Cache tidak dibagi antar organisasi.

**Penyedia lain (diperiksa 2026-12-04).** [Panduan](https://developers.openai.com/api/docs/guides/prompt-caching) OpenAI menjelaskan minimum 1.024 token untuk GPT-5.6 dan yang lebih baru, tarif tulis 1,25x untuk masa berlaku bawaan 30 menit, baca 0,1x atau 0,05x tergantung model, dan `cached_tokens` di usage. [Dokumentasi Gemini](https://aistudio.google.com/docs/caching) dari Google menjelaskan implicit caching tanpa biaya tambahan tulis, minimum 4.096 token pada model Gemini 3 dan 4, dan menyatakan bahwa penyimpanan bersifat sebisanya (best-effort), tanpa jaminan penghematan.

**Posisi caching.** Caching hanyalah satu tuas. Prompt yang lebih pendek, [retrieval](@guide:rag) alih-alih dokumen utuh, dan riwayat yang diringkas sama-sama mengurangi yang Anda kirim. Token yang di-cache tetap menempati [jendela konteks](@guide:context). Tata letak yang umum adalah [system prompt](@guide:system-prompts) yang di-cache, diikuti materi yang berubah. Alat coding seperti [Claude Code](@guide:claude-code) juga bergantung pada awal yang stabil.

**Privasi.** Konten yang di-cache tetaplah data Anda. Baca ketentuan retensi, dan jangan pernah menaruh rahasia per pengguna dalam awalan yang dibagi bersama.

**Kapan ini tidak berlaku:** prompt di bawah minimum, permintaan sekali pakai, dan lalu lintas yang tersebar jauh. Kami tidak mengukur latensi, jadi kami tidak membuat klaim latensi sendiri.

Gunakan [daftar periksa prompt caching](@res:caching) gratis untuk mengaudit prompt sebelum Anda merilisnya.

**Sumber (diperiksa 2026-12-04)**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Pertanyaan yang sering diajukan

### Apakah prompt caching mengubah jawaban yang saya dapatkan?

Ia mengubah cara input diproses dan ditagih, bukan apa yang ditanyakan ke model.

### Berapa lama prompt yang di-cache bertahan?

Tergantung penyedia dan model: 5 menit atau 1 jam di Anthropic, dengan bawaan lain di tempat lain. Cek dokumentasi terbaru.

### Apakah caching sama dengan model mengingat saya?

Bukan. Ini optimasi sementara untuk konten yang identik, bukan ingatan tentang Anda.

### Apakah caching bisa membuat tagihan saya membengkak?

Bisa, jika penulisan berbiaya lebih dan entri kedaluwarsa sebelum ada yang membacanya, seperti yang ditunjukkan baris 8 menit di atas.
