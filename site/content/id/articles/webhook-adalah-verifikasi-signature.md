---
id: webhook
title: Apa Itu Webhook? Verifikasi Signature-nya dengan Aman
description: Webhook adalah layanan yang memanggil URL Anda saat sesuatu terjadi. Bangun penerima aman di Python: signature HMAC, raw body, cek replay dan duplikat.
order: 229
category: workflows
tags: webhook|tanda tangan HMAC|keamanan
tagkeys: webhook|hmac|security
flow: Peristiwa terjadi>Pengirim menandatangani body>Anda verifikasi byte mentah>Cek umur dan ID event>Antrekan, lalu balas 2xx
glance: Verifikasi dulu=sebelum parsing atau bertindak|Bandingkan dengan=hmac.compare_digest|Tangani juga=replay dan duplikat
anchors: webhook adalah|verifikasi signature webhook|webhook HMAC Python|serangan replay webhook
sources: GitHub: validating webhook deliveries|https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries;;GitHub: best practices for webhooks|https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks;;Stripe: receive events in your webhook endpoint|https://docs.stripe.com/webhooks;;Python: hmac module|https://docs.python.org/3/library/hmac.html;;Python: http.server module|https://docs.python.org/3/library/http.server.html
related: api-key-safety, automation, n8n-pricing-api-community, rate-limit-429, prompt-injection
level: Menengah
value: Penerima berbasis pustaka standar yang sudah diuji: memeriksa vektor uji terbitan GitHub lalu menguji pengubahan data, replay, duplikat, header rusak, dan rotasi kunci secara offline.
format: mini-project
opening: situation
date: 2027-03-02
publish_at: 2027-03-02T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Sistem pesanan toko Anda perlu tahu saat pembayaran lunas, jadi Anda memberi layanan pembayaran sebuah URL di server Anda. Sejak saat itu, siapa pun yang mengetahui URL tersebut juga bisa mengirim pesan yang berbunyi "sudah dibayar". Itulah seluruh persoalan webhook dalam satu adegan.

**Webhook** adalah permintaan HTTP, biasanya `POST`, yang dikirim sebuah layanan ke URL Anda saat sesuatu terjadi. Untuk menerimanya dengan aman: hitung HMAC dari **body permintaan mentah** dengan secret yang Anda bagi bersama pengirim, bandingkan dalam waktu konstan dengan header signature, tolak kiriman lama atau berulang, dan baru setelah itu bertindak. Dalam proyek mini ini Anda membangun pemeriksaan tersebut dan menyerangnya sendiri.

## Webhook atau polling?

Dengan panggilan [API](@guide:what-is-api) biasa, program Anda bertanya dan layanan menjawab. Untuk mengetahui peristiwa baru dengan cara itu Anda harus terus bertanya, yang disebut polling. Webhook membalik arahnya.

| | Polling API | Menerima webhook |
| --- | --- | --- |
| Siapa yang memulai | Anda | Pengirim |
| Anda butuh | Penjadwal | Alamat HTTPS publik |
| Risiko utama | Panggilan sia-sia, [rate limit](@guide:rate-limit-429) | Kiriman palsu, berulang, atau terlewat |
| Cara mengejar ketertinggalan | Polling berikutnya | Pengiriman ulang oleh pengirim atau alat redelivery, jika ada |

Di alat tanpa kode, webhook sering menjadi pemicu yang memulai alur kerja. Jika itu kasus Anda, mulailah dari [dasar-dasar otomatisasi AI](@guide:automation) dan [perencana otomatisasi pertama](@res:automation), lalu periksa pengecekan signature apa yang dilakukan alat Anda.

## Cara kerja signature

Anda dan pengirim berbagi sebuah secret. Pengirim memproses body dengan HMAC SHA-256, memakai secret itu sebagai kunci, dan meletakkan hasilnya di header. Anda mengulang perhitungan yang sama. Jika cocok, berarti pengirim mengetahui secret dan byte yang ditandatangani tidak diubah. Ini tidak menyembunyikan isi; itu tugas HTTPS.

Setiap penyedia berbeda, jadi salin resep persisnya dari halaman penyedia Anda:

| Penyedia | Header | Yang ditandatangani |
| --- | --- | --- |
| [GitHub](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries) | `X-Hub-Signature-256`, nilainya diawali `sha256=` | Payload |
| [Stripe](https://docs.stripe.com/webhooks) | `Stripe-Signature`, dengan entri `t=` dan `v1=` | Timestamp, sebuah titik, lalu raw body |

Jika penyedia menyediakan pustaka resmi, utamakan itu. Stripe menyarankan pustakanya sendiri daripada pemeriksaan manual. Meski begitu, menulis pemeriksaannya sekali dengan tangan tetap cara tercepat memahami apa yang bisa salah.

## Proyek: apa yang akan Anda bangun

Demo kami memakai header sendiri, `t=<seconds>,v1=<hex>`, mirip gagasan Stripe. Ini **bukan** verifier siap pakai untuk penyedia mana pun. Langkahnya berurutan:

1. Tolak secret yang kosong dan body yang terlalu besar.
2. Parsing header secara ketat: satu timestamp, minimal satu signature.
3. Hitung HMAC atas byte persis seperti yang diterima.
4. Bandingkan dengan `hmac.compare_digest`.
5. Periksa timestamp masih dalam lima menit.
6. Baru sekarang parsing JSON dan baca ID event.
7. Antrekan event baru satu kali, dan jawab dengan cepat.

## Kodenya (bisa dijalankan)

Python 3.9 atau lebih baru, hanya pustaka standar, tanpa jaringan. Jam diberikan sebagai angka sehingga setiap eksekusi berperilaku sama. Pemeriksaan pertama mereproduksi secret uji, payload, dan signature yang diterbitkan GitHub.

```python
import hashlib
import hmac
import json
import re

TOLERANCE = 300          # seconds
MAX_BODY = 100_000       # bytes
SECRET = b"test-secret-only-for-this-demo"

def sign(secret, timestamp, body):
    message = str(timestamp).encode("ascii") + b"." + body
    return hmac.new(secret, message, hashlib.sha256).hexdigest()

def verify(secret, header, body, now):
    """Return None if the signature and age are fine, else the reason."""
    if not secret:
        return "server has no secret"
    if len(body) > MAX_BODY:
        return "body too large"
    stamps, signatures = [], []
    for part in (header or "")[:1000].split(","):
        name, _, value = part.strip().partition("=")
        if name == "t":
            stamps.append(value)
        elif name == "v1":
            signatures.append(value)
    if len(stamps) != 1 or not re.fullmatch(r"[0-9]{1,12}", stamps[0]) or not signatures:
        return "malformed header"
    expected = sign(secret, stamps[0], body).encode("ascii")
    if not any(hmac.compare_digest(expected, s.encode("utf-8", "replace")) for s in signatures):
        return "bad signature"
    if abs(now - int(stamps[0])) > TOLERANCE:
        return "timestamp outside tolerance"
    return None

def receive(header, body, now, seen, queue):
    """Return an HTTP status code. Slow work happens later, from the queue."""
    problem = verify(SECRET, header, body, now)
    if problem:
        print("  rejected:", problem)
        return 413 if problem == "body too large" else 401
    try:
        event = json.loads(body)
        event_id = event["id"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return 400
    if not isinstance(event_id, str) or not event_id:
        return 400
    if event_id in seen:
        return 200               # already accepted: say OK, do nothing
    queue.append(event)
    seen.add(event_id)
    return 200

# Check the HMAC itself against the test values GitHub publishes.
github = hmac.new(b"It's a Secret to Everybody", b"Hello, World!", hashlib.sha256).hexdigest()
assert github == "757107ea0eb2509fc211221cce984b8a37570b6d7586c22c46f4379c8b043e17"
print("GitHub test vector: ok")

NOW = 1_800_000_000          # a fixed clock, so every run is the same
body = b'{"id": "evt_1", "type": "order.paid", "amount": 25}'
header = f"t={NOW},v1={sign(SECRET, NOW, body)}"
seen, queue = set(), []

def check(label, expected, head, data, now=NOW):
    status = receive(head, data, now, seen, queue)
    print(label, status)
    assert status == expected, label

def signed(data, stamp=NOW):
    return f"t={stamp},v1={sign(SECRET, stamp, data)}"

check("valid delivery", 200, header, body)
check("same delivery again", 200, header, body)
check("body changed", 401, header, body.replace(b"25", b"2500"))
check("re-serialised JSON", 401, header, json.dumps(json.loads(body), indent=2).encode())
check("old delivery replayed", 401, header, body, now=NOW + 301)
check("no header", 401, None, body)
check("non-ASCII signature", 401, f"t={NOW},v1=chữ-ký", body)
check("timestamp not a number", 401, "t=abc,v1=00", body)
check("two timestamps", 401, "t=1," + header, body)
check("old key plus new key", 200, f"t={NOW},v1=00,v1={sign(SECRET, NOW, body)}", body)
check("signed but not JSON", 400, signed(b"hello"), b"hello")
check("signed but no id", 400, signed(b"[1]"), b"[1]")
check("body too large", 413, header, b"x" * 100_001)
assert verify(b"", header, body, NOW) == "server has no secret"
assert len(queue) == 1
print("events queued:", len(queue))
```

Simpan sebagai `hook.py` dan jalankan `python3 hook.py`. Keluaran dari eksekusi kami pada 2026-12-05:

```text
GitHub test vector: ok
valid delivery 200
same delivery again 200
  rejected: bad signature
body changed 401
  rejected: bad signature
re-serialised JSON 401
  rejected: timestamp outside tolerance
old delivery replayed 401
  rejected: malformed header
no header 401
  rejected: bad signature
non-ASCII signature 401
  rejected: malformed header
timestamp not a number 401
  rejected: malformed header
two timestamps 401
old key plus new key 200
signed but not JSON 400
signed but no id 400
  rejected: body too large
body too large 413
events queued: 1
```

## Membaca hasilnya

**Body changed.** Mengubah jumlah uang merusak signature.

**Re-serialised JSON.** Datanya identik, tetapi spasinya berbeda, sehingga byte-nya berbeda. Inilah kesalahan yang harus diwaspadai di framework web: framework mem-parsing body untuk Anda, lalu Anda menandatangani versi tulisan ulang Anda sendiri. Halaman Stripe dengan jelas mengatakan ia butuh raw body. Baca byte dulu, verifikasi, baru parsing.

**Non-ASCII signature.** Menurut [dokumentasi hmac](https://docs.python.org/3/library/hmac.html), `compare_digest` menerima teks hanya jika berupa ASCII. Meng-encode kedua sisi menjadi byte membuat header aneh ditolak, bukan memunculkan error. Jangan gunakan `==`, yang bisa membocorkan informasi waktu.

**Old key plus new key.** Header bisa membawa beberapa signature, dan satu kecocokan sudah cukup. Stripe menjelaskan ini terjadi saat rotasi secret.

**Same delivery again.** Ia mengembalikan 200 tetapi tidak mengantrekan apa pun. Duplikat bukan serangan dengan sendirinya; menjawab dengan error mungkin hanya mengundang lebih banyak percobaan ulang.

## Replay dan duplikat

Pesan yang disadap dengan signature valid akan tetap valid kecuali Anda membatasinya. Dua alat membantu. **Timestamp bertanda tangan** memungkinkan Anda menolak pesan lama; pustaka Stripe memakai toleransi bawaan lima menit, dan percobaan ulang mendapat timestamp baru. **Catatan ID yang sudah diproses** mencegah event yang sama bertindak dua kali.

Skema GitHub menandatangani payload tanpa timestamp. [Praktik terbaiknya](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) menunjuk ke header `X-GitHub-Delivery`, yang tetap sama pada pengiriman ulang. Kesimpulan kami: karena signature mencakup payload dan bukan header itu, perlakukan header tersebut sebagai bantuan melawan duplikat, dan buat juga aksinya aman diulang, misalnya dengan memeriksa apakah pesanan sudah ditandai lunas.

## Memasangnya di server sungguhan

`receive` hanya memahami header demo di atas. Untuk GitHub, Stripe, atau pengirim sungguhan lain, ganti `verify` dengan resep atau pustaka resmi penyedia itu, atau semua kiriman asli akan ditolak. Berikan string header dan byte body yang tidak disentuh, dengan waktu sekarang dari `int(time.time())`. Lalu:

- Layani hanya lewat HTTPS, dan biarkan pemeriksaan sertifikat aktif di pihak pengirim.
- Muat secret dari environment atau penyimpanan secret, jangan pernah dari kode. Lihat [menyimpan API key dengan aman](@guide:api-key-safety).
- Batasi ukuran body saat membaca, bukan setelah semuanya dimuat ke memori.
- Ganti set dan list dalam memori dengan database dan antrean sungguhan. Buat "catat ID" dan "antrekan" berhasil atau gagal bersama, dengan unique constraint pada ID.
- Jawab dengan cepat. GitHub mengharapkan respons 2xx dalam 10 detik; Stripe memintanya sebelum pekerjaan yang lambat.
- Jangan bangun penerima publik di atas `http.server`; [dokumentasinya](https://docs.python.org/3/library/http.server.html) menyatakan tidak disarankan untuk produksi.
- Catat penolakan beserta alasannya, tetapi bukan secret atau payload lengkap.

Sebagian framework memblokir permintaan `POST` dari luar dengan perlindungan cross-site request forgery. Stripe mencatat Anda mungkin perlu mengecualikan route webhook. Lakukan itu hanya untuk route ini, dan hanya jika pemeriksaan signature sudah terpasang.

## Yang tidak dibuktikan signature valid

Signature tidak membuat isinya tidak berbahaya. Catatan pelanggan di dalam event asli tetaplah teks yang ditulis orang asing. Jika Anda meneruskannya ke model, baca tentang [prompt injection](@guide:prompt-injection) dan letakkan aksi berisiko di balik pemeriksaan manusia. [Checklist penggunaan AI yang aman](@res:safety) berguna sebagai pemeriksaan kedua. Jika datanya data pribadi, putuskan berapa lama Anda menyimpannya dan sebutkan dalam pemberitahuan privasi.

Jika Anda menemukan kesalahan dalam panduan ini, silakan [beri tahu kami](@page:contact).

## Lebih dalam

**Urutan tidak dijamin.** Stripe menyatakan event bisa tiba tidak sesuai urutan pembuatannya. Jangan biarkan event "created" yang terlambat menimpa status "paid" yang lebih baru. Jika ragu, ambil objek terkini dari API.

**Kiriman bisa terlewat.** Perilaku percobaan ulang bervariasi. Stripe mendokumentasikan percobaan ulang otomatis dengan exponential backoff hingga tiga hari dalam mode live; halaman GitHub meminta Anda mengirim ulang webhook yang terlewat setelah gangguan. Jangan berasumsi penyedia Anda melakukan percobaan ulang sama sekali sebelum membaca halamannya. Tugas rekonsiliasi berkala yang membandingkan catatan Anda dengan catatan penyedia adalah pengaman yang masuk akal.

**Mengapa HMAC, bukan hash biasa?** Siapa pun bisa membuat hash dari sebuah body. Hanya pemegang secret yang bisa menghasilkan HMAC yang cocok. Itu juga berarti Anda sendiri bisa menghasilkannya, jadi ia membuktikan asal di antara dua pihak, bukan kepada pihak luar.

## Pertanyaan yang sering diajukan

### Apakah token rahasia di URL sudah cukup?

Itu lebih lemah. URL cenderung masuk ke log dan tangkapan layar, dan token tidak memberi tahu apakah body diubah. Gunakan signature jika pengirim menyediakannya.

### Bagaimana jika penyedia saya tidak menandatangani webhook?

Perlakukan panggilan itu hanya sebagai petunjuk. Ambil objek aslinya dari API penyedia dengan kredensial Anda sendiri sebelum bertindak, dan batasi akses dengan cara lain apa pun yang didokumentasikan penyedia.

### Mengapa verifikasi gagal padahal secret-nya benar?

Pastikan Anda menandatangani byte mentah, memakai secret untuk endpoint dan mode ini persis, menyertakan timestamp atau prefiks sesuai penjelasan penyedia, dan membandingkan hex dengan hex.

### Bisakah saya menguji tanpa URL publik?

Bisa. Skrip di atas tidak membutuhkannya. Untuk event nyata, sebagian penyedia menawarkan alat penerusan, seperti Stripe CLI, dan layanan tunneling bisa membuka port lokal untuk pengujian sementara.
