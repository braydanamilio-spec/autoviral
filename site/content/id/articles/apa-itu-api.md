---
id: what-is-api
title: Apa Itu API? Panduan Sederhana untuk Pengguna Tools AI
description: API memungkinkan satu program meminta sesuatu ke program lain. Pahami request, key, kode status, dan biaya, plus demo Python offline.
order: 228
category: basics
tags: Dasar API|Protokol HTTP|Tools AI
tagkeys: api|http|ai-tools
flow: Programmu>Request berisi key>Server memeriksanya>Response dengan status>Kodemu membacanya
glance: API=kontrak antarprogram|Request=method, alamat, header, body|Key=perlakukan seperti kata sandi
anchors: apa itu API|API untuk pemula|API key AI|cara kerja API
sources: MDN: API (glossary)|https://developer.mozilla.org/en-US/docs/Glossary/API;;MDN: Overview of HTTP|https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview;;MDN: HTTP status codes|https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status;;Claude API overview|https://platform.claude.com/docs/en/api/overview;;Claude Help Center: why the API is billed separately|https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console
related: api-key-safety, tokens, n8n-pricing-api-community, function-calling, automation
level: Pemula
value: Menjelaskan API lewat pilihan yang dihadapi pengguna tools AI (aplikasi chat atau API, key, tagihan), dengan demo request dan response offline yang mencakup sembilan kasus gagal.
format: explainer-deep
opening: question
date: 2027-02-22
publish_at: 2027-02-22T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Mengapa sebuah tool memintamu menempelkan "API key", padahal kamu sudah punya akun chat yang berfungsi? Karena keduanya adalah dua pintu berbeda. **API** (application programming interface) adalah pintu untuk perangkat lunak: seperangkat aturan yang memungkinkan satu program meminta sesuatu ke program lain dan mendapat jawaban yang bisa diprediksi. Jendela chat adalah pintu untuk manusia. Key memberi tahu layanan akun mana yang sedang mengetuk pintu perangkat lunak itu.

Dalam praktik, memakai API AI berarti programmu mengirim **request** lewat web, layanan memeriksa key, mengerjakan tugasnya, lalu mengirim balik **response** berisi kode status dan data. Sisa panduan ini membongkar kalimat tersebut.

## Gagasannya, tanpa jargon

[Glosarium MDN](https://developer.mozilla.org/en-US/docs/Glossary/API) menggambarkan API sebagai fitur dan aturan di dalam sebuah program yang memungkinkan perangkat lunak lain berinteraksi dengannya, berbeda dengan orang yang memakai layar. Glosarium itu juga menyebutnya kontrak sederhana.

"Kontrak" adalah kata yang berguna. Penyedia menyatakan apa yang boleh kamu minta, dalam bentuk apa, dan apa yang akan dikembalikan. Kamu tidak perlu tahu bagaimana pekerjaan itu dilakukan di dalamnya. Selama kedua pihak menepati kontrak, penyedia bisa mengubah bagian dalamnya dan programmu tetap berjalan.

Istilah ini lebih luas daripada layanan web. Browser menawarkan API untuk kamera atau lokasimu. Ketika tools AI menyebut "API", biasanya yang dimaksud adalah **web API**: kontraknya dipakai dengan mengirim pesan lewat HTTP, protokol yang sama dengan yang dipakai browser untuk memuat halaman.

## Aplikasi chat atau API?

| Pertanyaan | Aplikasi chat | API |
| --- | --- | --- |
| Siapa yang mengoperasikan | Kamu, dengan mengetik | Programmu, atau tool yang bertindak untukmu |
| Apa yang kamu kirim | Sebuah pesan | Data terstruktur, biasanya JSON |
| Apa yang kembali | Teks di layar | Data yang bisa dibaca kodemu |
| Apa yang mengenalimu | Login | Key atau token akses |
| Cocok untuk | Berpikir, membuat draf, pertanyaan sekali jalan | Mengulang pekerjaan yang sama, menghubungkan sistem |

Jangan menganggap langganan chat sudah mencakup pemakaian API. Untuk Claude, [artikel bantuan Anthropic](https://support.claude.com/en/articles/9876003-i-have-a-paid-claude-subscription-pro-max-team-or-enterprise-plans-why-do-i-have-to-pay-separately-to-use-the-claude-api-and-console) menyatakan paket berbayar dan Console adalah produk terpisah dan API ditagih terpisah; artikel itu juga menyebut sebagian paket menyertakan kredit API bulanan. Penyedia lain menetapkan ketentuan sendiri, jadi baca halaman harga sebelum menghubungkan apa pun.

## Apa isi sebuah request

[Ikhtisar HTTP di MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) mendaftar bagian-bagiannya. Dalam bahasa sehari-hari:

- **Method:** jenis tindakan. `GET` biasanya membaca sesuatu; `POST` mengirim data untuk diproses.
- **Alamat (URL):** layanan mana dan fungsi mana. Alamat tiap fungsi sering disebut endpoint.
- **Header:** label di amplop, misalnya siapa kamu dan format isinya.
- **Body:** isinya sendiri, misalnya teksmu dan pengaturannya, ditulis sebagai JSON.

Contoh nyata dari kontrak itu: [ikhtisar Claude API](https://platform.claude.com/docs/en/api/overview) memberikan alamat dasar `api.anthropic.com`, mencantumkan `POST /v1/messages` untuk mengirim pesan, dan menyebut header yang dibutuhkan request HTTP langsung, termasuk sebuah kredensial, `anthropic-version`, dan `content-type`. Library klien resmi (SDK) menambahkan sebagian besarnya untukmu.

JSON hanyalah teks dengan kolom bernama, misalnya `{"text": "hello"}`. Kalau kamu ingin jawaban model itu sendiri mengikuti bentuk tetap, itu topik terpisah: lihat [JSON yang andal dari LLM](@guide:structured-output).

## Apa yang kembali

Response membawa **kode status**, header, dan biasanya body. Baca kodenya dulu. Arti berikut mengikuti [referensi kode status MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status):

| Kode | Arti | Langkah pertamamu |
| --- | --- | --- |
| 200 | Request berhasil | Baca body |
| 400 | Server tidak akan memproses request yang cacat | Periksa body dan kolomnya |
| 401 | Belum terautentikasi | Periksa bahwa key ada dan benar |
| 403 | Dikenali, tetapi tidak diizinkan | Periksa izin akun |
| 404 | Sumber daya tidak ditemukan | Periksa alamat |
| 429 | Terlalu banyak request dalam satu periode | Perlambat; lihat [menangani error 429](@guide:rate-limit-429) |
| 500 | Server mengalami masalah tak terduga | Tunggu, lalu coba lagi dalam jumlah terbatas |

Kode 200 berarti pertukarannya berhasil. Itu tidak berarti jawaban AI benar. Periksa klaim penting, karena model bisa [mengarang](@guide:hallucination).

## Coba secara offline (bisa dijalankan)

Skrip ini membutuhkan Python 3.9 atau lebih baru, tanpa jaringan dan tanpa key asli. Skrip membuat objek request sungguhan tetapi tidak pernah mengirimnya. Fungsi bernama `fake_server` berperan sebagai pihak seberang dan "merangkum" dengan mengembalikan kalimat pertama. Tidak ada AI yang terlibat: tujuannya adalah melihat kontraknya.

```python
import json
from urllib.parse import urlsplit
from urllib.request import Request

DEMO_KEY = "demo-key-not-real"
MAX_BODY = 10_000

def fake_server(request):
    """Plays the server: reads one request, returns (status, dict). No network."""
    url = urlsplit(request.full_url)
    if url.path != "/v1/summaries":
        return 404, {"error": "no such endpoint"}
    if request.get_method() != "POST":
        return 405, {"error": "use POST"}
    if request.get_header("Authorization") != "Bearer " + DEMO_KEY:
        return 401, {"error": "missing or wrong key"}
    raw = request.data or b""
    if len(raw) > MAX_BODY:
        return 413, {"error": "body too large"}
    try:
        body = json.loads(raw)
    except (ValueError, RecursionError):
        return 400, {"error": "body is not valid JSON"}
    text = body.get("text") if isinstance(body, dict) else None
    if not isinstance(text, str) or not text.strip():
        return 400, {"error": "field 'text' must be a non-empty string"}
    first = text.strip().split(".")[0]
    return 200, {"summary": first, "characters_in": len(text)}

def build(text, key=DEMO_KEY, path="/v1/summaries", method="POST", raw=None):
    data = raw if raw is not None else json.dumps({"text": text}).encode("utf-8")
    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
    return Request("https://api.example.com" + path, data=data, headers=headers, method=method)

request = build("An API is a contract. The rest is detail.")
print(request.get_method(), request.full_url)
status, reply = fake_server(request)
print(status, reply)
assert status == 200 and reply["summary"] == "An API is a contract"

cases = [
    ("wrong key", build("hi", key="oops"), 401),
    ("wrong path", build("hi", path="/v1/summary"), 404),
    ("wrong method", build("hi", method="GET"), 405),
    ("broken JSON", build("", raw=b'{"text": '), 400),
    ("not an object", build("", raw=b'["hi"]'), 400),
    ("empty text", build("   "), 400),
    ("number as text", build(42), 400),
    ("bad bytes", build("", raw=b"\xff\xfe\x00"), 400),
    ("too large", build("x" * 20_000), 413),
]
for name, bad_request, expected in cases:
    status, reply = fake_server(bad_request)
    assert status == expected, (name, status, reply)
    print(f"{name}: {status} {reply['error']}")
```

Simpan sebagai `try_api.py` lalu jalankan `python3 try_api.py`. Keluaran dari eksekusi kami pada 2026-12-05:

```text
POST https://api.example.com/v1/summaries
200 {'summary': 'An API is a contract', 'characters_in': 41}
wrong key: 401 missing or wrong key
wrong path: 404 no such endpoint
wrong method: 405 use POST
broken JSON: 400 body is not valid JSON
not an object: 400 field 'text' must be a non-empty string
empty text: 400 field 'text' must be a non-empty string
number as text: 400 field 'text' must be a non-empty string
bad bytes: 400 body is not valid JSON
too large: 413 body too large
```

Ubah satu hal setiap kali dan tebak kodenya sebelum menjalankan. Assertion akan menghentikan skrip jika suatu kasus tidak lagi berperilaku seperti yang dijelaskan. Perhatikan urutan pemeriksaannya: alamat, method, key, ukuran, lalu isi. Layanan nyata memilih urutan dan kodenya sendiri, jadi ikuti dokumentasi mereka.

## Key, biaya, dan batas

API key bekerja seperti kata sandi yang bisa membelanjakan uang. Jauhkan dari tangkapan layar, dokumen bersama, kode front-end, dan Git. Panduan kami tentang [menyimpan API key dengan aman](@guide:api-key-safety) membahas tempat menyimpannya dan apa yang harus dilakukan setelah bocor.

API AI umumnya ditagih berdasarkan jumlah teks yang diproses, dihitung dalam [token](@guide:tokens). [Lembar contekan token](@res:tokens) membantumu memperkirakan. Penyedia juga membatasi seberapa cepat kamu boleh memanggil dan, pada sebagian penyedia, berapa banyak yang boleh kamu belanjakan; ikhtisar Claude di atas menyebut kedua jenis batas itu.

Apa pun yang kamu masukkan ke dalam request meninggalkan komputermu. Sebelum mengirim data pelanggan atau data pribadi, baca ketentuan data penyedia dan telusuri [checklist penggunaan AI yang aman](@res:safety).

## Di mana kamu bertemu API tanpa menulis kode

Tools otomatisasi menghubungkan aplikasi lewat API-nya dan menyembunyikan request di balik formulir. Ketika tool seperti itu meminta key, ia akan memanggil layanan atas akunmu. Panduan pemula tentang otomatisasi AI menunjukkan bagaimana langkah-langkahnya saling tersambung.

Model AI juga bisa meminta programmu menjalankan sebuah fungsi, yang pada gilirannya mungkin memanggil API. Itulah [function calling](@guide:function-calling). Lalu [MCP](@guide:mcp) adalah protokol bersama untuk menghubungkan aplikasi AI ke tools dan data, sehingga setiap koneksi tidak perlu diciptakan dari nol.

Ada juga arah sebaliknya. Dengan API, programmu yang bertanya. Dengan webhook, layanan lain yang memanggilmu ketika sesuatu terjadi.

## Kapan kamu tidak membutuhkan API

Kalau kamu mengerjakan sebuah tugas beberapa kali sebulan dan membaca sendiri setiap jawabannya, aplikasi chat biasanya sudah cukup. API menambah key yang harus dilindungi, tagihan yang harus dipantau, dan error yang harus ditangani. API mulai terbayar ketika bentuk masukan yang sama datang berulang kali, atau hasilnya harus langsung masuk ke sistem lain.

## Lebih dalam

Banyak web API disebut REST atau RESTful, seperti Anthropic menyebut API-nya sendiri. Secara informal, artinya sumber daya punya alamat dan kamu bertindak atasnya dengan method HTTP. Itu gaya rancangan, bukan jaminan bahwa dua API akan tampak serupa.

Tiga detail menjadi penting begitu kodemu berjalan tanpa diawasi. **Timeout:** tentukan berapa lama akan menunggu. **Retry:** mengulang operasi baca biasanya tidak berbahaya, tetapi mengulang `POST` bisa mengerjakan tugasnya, dan menagihnya, dua kali. Periksa apakah penyedia mendokumentasikan cara menandai pengulangan. **Versi:** sebagian API memintamu menyebut versi, seperti header `anthropic-version`, agar perilakunya tidak berubah tanpa kamu sadari.

Hasil yang besar sering dibagi menjadi halaman. Ikhtisar Claude menjelaskan endpoint daftar yang mengembalikan satu halaman dan cursor untuk halaman berikutnya. Jika laporanmu tampak kehilangan baris, cari soal paginasi sebelum mencurigai datanya.

## Pertanyaan yang sering diajukan

### Apakah API sama dengan situs web?

Tidak. Situs web mengembalikan halaman untuk dibaca orang. Web API mengembalikan data untuk program. Satu perusahaan sering menawarkan keduanya, dengan aturan terpisah.

### Apakah saya harus bisa coding untuk memakai API?

Tidak selalu. Banyak tools hanya memintamu menempelkan key. Kemampuan membaca kode status dan tahu data apa yang kamu kirim tetap membantu ketika ada yang gagal.

### Apakah API key aman dibagikan ke rekan kerja?

Sebaiknya tidak. Beri tiap orang atau tool key sendiri jika penyedia mengizinkan, supaya kamu bisa mencabut satu tanpa mengganggu yang lain.

### Mengapa request saya berhasil kemarin dan gagal hari ini?

Baca kode status dan pesan errornya dulu. Tempat yang umum diperiksa adalah key yang kedaluwarsa atau dicabut, batas laju atau batas belanja, alamat atau nama model yang berubah, dan masalah di sisi penyedia.
