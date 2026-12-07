---
id: rate-limit-429
title: API 429 Rate Limit: Retry dengan Backoff di Python
description: Tunggu sesuai Retry-After, jika tidak ada lakukan backoff dengan jitter acak, dan berhenti pada error kuota. Fungsi retry teruji untuk API LLM.
order: 209
category: agents-tools
tags: rate limit|HTTP 429|retry
tagkeys: rate-limit|http-429|retry
flow: Baca status dan body>Bisa diulang?>Pakai Retry-After>Jika tidak, backoff dengan jitter>Berhenti di batas
glance: Pilihan pertama=patuhi Retry-After|Cadangan=exponential backoff dengan jitter|Jangan pernah retry=error belanja atau kuota
anchors: 429 rate limit|429 Too Many Requests API|exponential backoff Python|retry dengan backoff API LLM
sources: Claude: rate limits|https://platform.claude.com/docs/en/api/rate-limits;;Claude: errors and retries|https://platform.claude.com/docs/en/api/errors;;OpenAI: rate limits|https://developers.openai.com/api/docs/guides/rate-limits;;Gemini API: rate limits|https://aistudio.google.com/docs/rate-limits;;RFC 6585: status 429|https://www.rfc-editor.org/rfc/rfc6585#section-4;;RFC 9110: Retry-After|https://www.rfc-editor.org/rfc/rfc9110.html;;Python: urllib.error|https://docs.python.org/3/library/urllib.error.html
related: function-calling, caching, llm-tokens-per-second, agent-skills, tokens, agent-cost
level: Menengah
value: Fungsi retry teruji dengan parsing Retry-After, jitter, batas waktu, dan deteksi batas belanja, plus tabel yang memisahkan jenis-jenis 429.
format: decision-tree
opening: question
date: 2027-01-27
publish_at: 2027-01-27T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Mendapat `429 Too Many Requests` dari sebuah API? **Tunggu, lalu coba lagi dengan jumlah terbatas.** Jika respons punya header `Retry-After`, tunggu minimal selama itu. Jika tidak, gandakan jeda dasar setelah tiap kegagalan, tambahkan keacakan, dan beri batas atas. Namun baca dulu body error-nya: sebagian 429 berarti batas belanja atau kuota, dan retry sebanyak apa pun tidak akan memperbaikinya.

## Arti sebenarnya kode ini

[RFC 6585](https://www.rfc-editor.org/rfc/rfc6585#section-4) mendefinisikan 429 sebagai pengguna mengirim terlalu banyak permintaan dalam suatu waktu. Respons boleh menyertakan `Retry-After`. Standar tidak mengatur bagaimana server menghitung permintaan atau mengenali Anda, jadi tiap API punya aturannya sendiri.

Pada API model bahasa, "terlalu banyak" sering kali bukan soal jumlah permintaan. [Claude API](https://platform.claude.com/docs/en/api/rate-limits) mengukur permintaan, token input, dan token output per menit. [OpenAI](https://developers.openai.com/api/docs/guides/rate-limits) mencantumkan antara lain permintaan dan token per menit serta per hari. [Gemini](https://aistudio.google.com/docs/rate-limits) biasanya mengukur permintaan per menit, token input per menit, dan permintaan per hari, diterapkan per proyek, bukan per API key. Batas mana pun yang tercapai lebih dulu akan menghentikan Anda.

Jadi sepuluh permintaan yang sangat panjang bisa dibatasi, sementara seratus permintaan pendek lolos. [Apa itu token](@guide:tokens) menjelaskan satuannya, dan [penghitung token AI](/id/apps/ai-token-counter/) membantu memperkirakan ukuran prompt.

## Putuskan sebelum retry

Telusuri daftar ini dan berhenti pada kecocokan pertama.

1. **Body menyebut batas belanja, kuota, atau penagihan?** Berhenti dan beri tahu seseorang.
2. **Respons berisi `Retry-After`?** Tunggu minimal selama itu.
3. **Errornya sementara (429, 500, 502, 503, 504, atau 529 milik Claude)?** Backoff dengan jitter.
4. **Selain itu, misalnya 400, 401, atau 403?** Perbaiki permintaan atau key. Retry hanya mengulang kesalahan.
5. **Percobaan atau waktu habis?** Menyerah dengan rapi dan simpan pekerjaannya untuk nanti.

| Yang Anda lihat | Artinya | Tindakan |
| --- | --- | --- |
| 429 dengan `Retry-After` | Rate limit sementara | Tunggu, lalu retry |
| Claude `enforced_spend_limit_reached` | Batas belanja bulanan tier | Berhenti; `retry-after` tidak dikirim |
| OpenAI `insufficient_quota` atau `billing_hard_limit_reached` | Kuota atau penagihan | Seseorang harus bertindak |
| Claude `ramp_limit_exceeded` | Pemakaian naik terlalu tajam | Tunggu, lalu naikkan bertahap |
| OpenAI `slow_down` | Kecepatan permintaan naik terlalu cepat | Kurangi trafik, naikkan perlahan |
| Claude 529 `overloaded_error` | Layanan kelebihan beban | Backoff; ini bukan kuota Anda |

Nama-nama ini berasal dari halaman resmi seperti yang dibaca pada 2026-12-05. Perhatikan bahwa batas belanja Claude dan rate limit biasanya berbagi tipe error `rate_limit_error`; di Messages API, `error.details.error_code` yang membedakannya.

## Fungsi retry yang bisa Anda jalankan

Hanya pustaka standar. Tiruan untuk pengujian melempar objek `urllib.error.HTTPError` yang asli, dan waktunya dipalsukan, sehingga berjalan offline dan seketika.

```python
import io
import json
import random
import time
import urllib.error
from datetime import timezone
from email.message import Message
from email.utils import parsedate_to_datetime

RETRY_STATUS = {429, 500, 502, 503, 504, 529}
HARD_CODES = {"enforced_spend_limit_reached", "insufficient_quota", "billing_hard_limit_reached"}

def retry_after(headers, now):
    value = (headers.get("Retry-After") or "").strip()
    if value.isascii() and value.isdigit():
        return float(value)
    try:
        when = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    return max(0.0, when.timestamp() - now)

def error_codes(error):
    try:
        info = json.loads(error.read())["error"]
        return {info.get("code"), info.get("type"), (info.get("details") or {}).get("error_code")}
    except (ValueError, KeyError, TypeError, AttributeError):
        return set()

def call_with_retry(send, max_attempts=5, budget=60.0, base=1.0, cap=20.0,
                    sleep=time.sleep, clock=time.time, rand=random.uniform):
    start = clock()
    for attempt in range(1, max_attempts + 1):
        try:
            return send()
        except urllib.error.HTTPError as error:
            hint = error.headers.get("x-should-retry")
            retryable = hint == "true" or (hint != "false" and error.code in RETRY_STATUS)
            if not retryable or error_codes(error) & HARD_CODES or attempt == max_attempts:
                raise
            wait = rand(0, min(cap, base * 2 ** (attempt - 1)))
            server = retry_after(error.headers, clock())
            if server is not None:
                wait = server + rand(0, 1)
            if clock() - start + wait > budget:
                raise
            print(f"attempt {attempt}: HTTP {error.code}, waiting {wait:.1f}s")
            sleep(wait)

# Offline test doubles: no network, no real waiting.
def failure(status, headers=None, body=None):
    head = Message()
    for key, value in (headers or {}).items():
        head[key] = value
    data = io.BytesIO(json.dumps(body or {}).encode())
    return urllib.error.HTTPError("https://api.example.test", status, "error", head, data)

def server(*outcomes):
    queue = list(outcomes)
    def send():
        item = queue.pop(0)
        if isinstance(item, Exception):
            raise item
        return item
    return send

now = [0.0]
def run(send, **options):
    now[0] = 0.0
    def sleep(seconds):
        now[0] += seconds
    return call_with_retry(send, sleep=sleep, clock=lambda: now[0],
                           rand=lambda low, high: high, **options)

print(run(server(failure(429, {"Retry-After": "7"}), failure(529), "ok")))

spent = failure(429, body={"error": {"type": "rate_limit_error",
                "details": {"error_code": "enforced_spend_limit_reached"}}})
for name, send, options in [
    ("spend limit", server(spent, "ok"), {}),
    ("bad request", server(failure(400), "ok"), {}),
    ("server says no", server(failure(500, {"x-should-retry": "false"}), "ok"), {}),
    ("wait too long", server(failure(429, {"Retry-After": "3600"}), "ok"), {}),
    ("attempts used up", server(*[failure(429)] * 3), {"max_attempts": 3}),
]:
    try:
        run(send, **options)
    except urllib.error.HTTPError as error:
        print(f"{name}: gave up with HTTP {error.code}")
    else:
        raise AssertionError(name)

assert retry_after({"Retry-After": "Thu, 01 Jan 1970 00:00:30 GMT"}, 10) == 20
assert retry_after({"Retry-After": "soon"}, 0) is None
```

Simpan sebagai `retry429.py` dan jalankan `python3 retry429.py`. Saat kami menjalankannya pada 2026-12-05, hasilnya:

```text
attempt 1: HTTP 429, waiting 8.0s
attempt 2: HTTP 529, waiting 2.0s
ok
spend limit: gave up with HTTP 429
bad request: gave up with HTTP 400
server says no: gave up with HTTP 500
wait too long: gave up with HTTP 429
attempt 1: HTTP 429, waiting 1.0s
attempt 2: HTTP 429, waiting 2.0s
attempts used up: gave up with HTTP 429
```

Untuk pengujian, fungsi acak selalu mengembalikan batas atas, sehingga angkanya berulang sama. Dalam pemakaian nyata tiap jeda berbeda.

Untuk memanggil API sungguhan, buat `send` sebagai fungsi yang melakukan satu panggilan `urllib.request.urlopen` dengan `timeout` dan mengembalikan body yang sudah di-parse. Python melempar [`HTTPError`](https://docs.python.org/3/library/urllib.error.html) dengan `code` dan `headers`, dan itulah yang dibaca fungsi ini. Kegagalan jaringan dan timeout melempar exception lain yang tidak ditangkap contoh ini; putuskan sendiri apakah aman mengulanginya.

## Alasan tiap baris ada

- **`Retry-After` punya dua bentuk.** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) mengizinkan jumlah detik atau tanggal HTTP. Parser menangani keduanya dan mengabaikan nilai sampah.
- **Petunjuk server mengalahkan rumus Anda.** Contoh ini menunggu selama waktu yang diberikan ditambah sedikit jitter, tidak pernah kurang.
- **Jitter menyebarkan klien.** Jika banyak worker gagal bersamaan dan semuanya tidur tepat dua detik, mereka bertabrakan lagi bersamaan.
- **Dua batas, bukan satu.** Jumlah percobaan maksimum dan anggaran waktu total. Jika server meminta satu jam, permintaan web tidak boleh menggantung satu jam.
- **Error terakhir dilempar ulang.** Pemanggil melihat status asli, bukan "gagal" yang samar. Body-nya sudah dibaca saat itu, jadi simpan di dalam `error_codes` jika ingin mencatatnya.

## Periksa SDK sebelum menambah loop

Banyak SDK sudah melakukan retry. Anthropic mendokumentasikan bahwa SDK-nya retry dua kali secara default. Cakupannya error koneksi, timeout, 408, 409, 429, dan 500 ke atas, serta mengikuti `retry-after` dan `x-should-retry`. Jika Anda membungkusnya dengan loop lima kali sendiri, satu permintaan logis bisa menjadi lima belas. Panduan OpenAI menyatakan hal yang sama secara umum: matikan retry SDK atau hitung dalam batas Anda.

Retry juga menumpuk antar lapisan. Antrean job yang mengulang worker yang mengulang SDK akan mengalikan ketiganya. Pilih satu lapisan sebagai pemilik retry.

## Berhenti menabrak batas

Backoff adalah pemulihan, bukan perencanaan kapasitas.

- **Atur kecepatan kirim permintaan.** Halaman Claude menyebut batas per menit bisa ditegakkan pada interval lebih pendek, jadi lonjakan bisa gagal. Sebarkan pekerjaannya.
- **Batasi konkurensi.** Pakai jumlah worker kecil dan tetap, serta bagikan satu pandangan tentang masa jeda.
- **Baca header sisa kapasitas.** Claude mengirim header `anthropic-ratelimit-*`; OpenAI mengirim `x-ratelimit-*`. Pelankan sebelum mencapai nol.
- **Kirim lebih sedikit token.** Pangkas riwayat dan dokumen tak terpakai. Di Claude API, token yang dibaca dari cache tidak dihitung dalam batas token input untuk batas default-nya; lihat [prompt caching](@guide:caching) dan [daftar periksa caching](@res:caching).
- **Pindahkan pekerjaan massal dari jalur langsung.** Batch API punya batasnya sendiri.
- **Minta batas lebih tinggi** setelah trafiknya nyata dan stabil.

Ingat bahwa permintaan gagal bukan kapasitas gratis: OpenAI menyatakan permintaan yang tidak berhasil tetap dihitung dalam batas per menit, jadi menggempur endpoint memperburuk keadaan.

## Retry dan efek samping

Mengulang operasi baca tidak berbahaya. Mengulang aksi mungkin berbahaya. RFC 9110 mencantumkan PUT, DELETE, dan metode safe sebagai idempoten; POST tidak termasuk. 429 biasanya berarti permintaan ditolak, tetapi timeout membuat Anda tidak yakin apakah pekerjaannya sudah terjadi.

Ini penting dalam loop agen. Jika [agen yang memakai alat](@guide:function-calling) sudah mengirim email dan permintaan model berikutnya mengembalikan 429, ulangi hanya permintaan model. Jangan memulai ulang seluruh loop lalu mengirim email lagi. Catat apa yang sudah dilakukan, dengan idempotency key jika layanan tujuan mendukungnya.

## Kapan ini tidak berlaku

Jika ada orang menunggu di layar, tidur panjang adalah layanan yang buruk. Tunjukkan bahwa layanan sedang sibuk dan tawarkan coba lagi. Jika Anda menjalankan job tanpa pengawasan, misalnya dalam [alur otomatisasi](@guide:automation) pertama Anda, masukkan item gagal ke antrean dan beri peringatan seseorang saat terus gagal.

## Lebih dalam

Dokumentasi Claude menyebut API-nya memakai **token bucket**: kapasitas terisi ulang terus-menerus sampai maksimum, bukan direset pada waktu tetap. Model isi ulang menghargai trafik stabil dan menghukum lonjakan.

Claude juga menjelaskan **ramp limit**, yang bisa mengembalikan 429 saat Anda masih di bawah batas per menit, karena pemakaian tumbuh tajam. Sarannya adalah bertahan di tingkat yang berhasil lalu menaikkannya selangkah demi selangkah.

Untuk token output, halaman yang sama menyebut `max_tokens` tidak dihitung dalam batas output Claude; hanya token yang benar-benar dihasilkan. Jangan berasumsi penyedia lain menghitungnya dengan cara sama.

Terakhir, catat setiap 429 beserta waktu, model, kode error, jeda yang dipilih, dan request id bila ada. Hitung per jam. Yang sesekali itu normal; aliran yang terus-menerus berarti desainnya butuh pengaturan laju, bukan lebih banyak retry. Proses agen yang panjang membuat ini lebih mungkin karena riwayat membesar, seperti ditunjukkan di [biaya agen AI](@guide:agent-cost).

## Pertanyaan yang sering diajukan

### Berapa lama harus menunggu setelah 429?

Pakai `Retry-After` jika ada. Tanpa itu, mulai sekitar satu detik, gandakan tiap kali, tambahkan jitter acak, dan batasi jeda tunggal maupun total. Angka di contoh hanyalah contoh, bukan aturan penyedia.

### Mengapa kena 429 padahal permintaan saya sedikit?

Anda mungkin mencapai batas token atau harian, batas lonjakan singkat, ramp limit, atau batas belanja atau kuota. Body error dan header biasanya menyebutkan yang mana.

### Apakah membuat API key baru membantu?

Tidak, bila batas berlaku pada organisasi atau proyek. Claude menetapkannya di tingkat organisasi, Gemini per proyek, dan OpenAI per organisasi dan proyek.

### Apakah harus retry selamanya?

Tidak. Batasi percobaan dan waktu total, lalu simpan pekerjaannya dan laporkan kegagalannya.

### Apakah 429 sama dengan 503 atau 529?

Tidak. 429 soal pemakaian Anda. 503 dan 529 milik Claude menunjukkan layanan yang sementara tidak mampu atau kelebihan beban. Keduanya bisa di-retry dengan backoff.
