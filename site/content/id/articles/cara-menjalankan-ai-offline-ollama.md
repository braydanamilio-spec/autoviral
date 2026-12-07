---
id: local-llm
title: Menjalankan Model AI Offline di Komputer dengan Ollama
description: Jalankan model AI offline dengan Ollama: pasang, tarik model, matikan fitur cloud, cek pemakaian memori, dan panggil API lokal dari Python.
order: 210
category: basics
tags: Ollama|local LLM|AI offline
tagkeys: local-llm|beginners
flow: Pasang Ollama>Tarik model>Matikan cloud>Putus jaringan dan uji>Panggil API lokal
glance: Alamat lokal=127.0.0.1:11434|Butuh internet=untuk mengunduh|Cek memori=ollama ps
anchors: menjalankan AI offline|local LLM|Ollama|menjalankan model AI di komputer
sources: Ollama quickstart|https://docs.ollama.com/quickstart;;Ollama FAQ|https://docs.ollama.com/faq;;Ollama CLI reference|https://docs.ollama.com/cli;;Ollama API: generate|https://docs.ollama.com/api/generate;;Ollama API: list models|https://docs.ollama.com/api/tags;;Ollama API: authentication|https://docs.ollama.com/api/authentication;;Ollama: context length|https://docs.ollama.com/context-length;;Ollama on GitHub|https://github.com/ollama/ollama
related: llm-explained, choosing-an-ai-model, ai-glossary, context, safety
level: Pemula
value: Klien Python stdlib yang menolak model jarak jauh dan mengukur kecepatan, plus perkiraan memori dan uji pembuktian offline.
format: mini-project
opening: direct-answer
date: 2027-01-28
publish_at: 2027-01-28T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Untuk menjalankan model AI secara offline, **pasang Ollama, unduh satu model saat Anda online, matikan fitur cloud-nya, lalu mengobrol dengan model itu di komputer sendiri**. Pengunduhan butuh internet. Menjalankan model lokal yang sudah diunduh tidak mengirim prompt Anda ke Ollama, menurut [FAQ](https://docs.ollama.com/faq) mereka. Sisa halaman ini menunjukkan langkahnya, cara membuktikan ia bekerja offline, dan di mana model lokal akan mengecewakan Anda.

Baru mengenal konsep model? Baca dulu [apa itu model bahasa besar (LLM)](@guide:llm-explained). Di sana dijelaskan mengapa satu berkas di disk bisa menjawab pertanyaan.

## Kapan model lokal adalah pilihan tepat

Model lokal adalah pertukaran. Anda mendapat kendali atas ke mana teks pergi. Anda melepas kemudahan, dan sering juga kualitas jawaban.

| Situasi Anda | Model lokal | Asisten hosted |
| --- | --- | --- |
| Koneksi tidak andal | Bekerja setelah disiapkan | Tidak bekerja |
| Teks harus tetap di mesin | Cocok, jika fitur cloud mati | Butuh perjanjian yang disetujui |
| Butuh jawaban terkuat | Sering lebih lemah | Biasanya pilihan lebih baik |
| Komputer lama atau kecil | Bisa lambat atau gagal dimuat | Berjalan lancar |
| Ingin berita terkini | Tidak tahu hal baru dengan sendirinya | Tergantung produknya |

Pekerjaan awal yang bagus adalah menulis ulang paragraf, merangkum catatan pendek, menyusun pesan commit, atau menjelaskan potongan kode. Ini tugas yang hasilnya bisa Anda periksa sendiri. Untuk perbandingan lebih luas, lihat [model AI mana yang dipakai](@guide:choosing-an-ai-model).

## Pasang Ollama dan unduh satu model

1. Unduh aplikasi untuk macOS, Windows, atau Linux dengan mengikuti [quickstart](https://docs.ollama.com/quickstart). [Repositori GitHub](https://github.com/ollama/ollama) juga mencantumkan perintah instalasi lewat terminal. Baca setiap skrip instalasi sebelum Anda pipe ke shell.
2. Buka aplikasinya, atau jalankan dari terminal.
3. Pilih model di pustaka Ollama. Mulai dari yang kecil.
4. Unduh dan jalankan. Ganti `MODEL_NAME` dengan nama persis dari pustaka.

```bash
ollama pull MODEL_NAME
ollama run MODEL_NAME
```

Ketik `/bye` untuk keluar dari obrolan. Perintah berikut membantu mengelola yang Anda punya:

```bash
ollama ls
ollama ps
ollama stop MODEL_NAME
ollama rm MODEL_NAME
```

`ls` menampilkan model terpasang. `ps` menampilkan model yang sedang dimuat di memori. `stop` melepas satu model, dan `rm` menghapusnya dari disk. Daftar lengkapnya ada di [referensi CLI](https://docs.ollama.com/cli).

Setiap model punya lisensinya sendiri. Ollama yang open source tidak menentukan apa yang boleh Anda lakukan dengan output model. Baca lisensi model sebelum dipakai untuk pekerjaan.

## Apakah muat di komputer Anda?

Perkiraan kasar butuh dua angka: berapa parameter yang dimiliki model, dan berapa bit untuk menyimpan tiap parameter. Bobotnya memakan sekitar `parameter × bit ÷ 8` byte.

Sebagai contoh hitungan, ambil 7 miliar parameter yang disimpan 4 bit masing-masing. Itu 7.000.000.000 × 4 ÷ 8, atau sekitar 3,5 GB. Pada 8 bit, model yang sama butuh sekitar 7 GB. Ini aritmetika, bukan pengukuran. Pemakaian nyata lebih tinggi, karena program yang berjalan dan percakapan juga butuh memori.

Jumlah bit yang lebih rendah disebut kuantisasi (quantization). Berkasnya mengecil, dan bisa mengorbankan sedikit akurasi. Bandingkan jawaban pada tugas Anda sendiri sebelum memilih.

Setelah memuat model, jalankan `ollama ps` dan baca kolom processor. FAQ menjelaskannya: semua GPU berarti model sepenuhnya di memori grafis, semua CPU berarti di memori sistem, dan terbagi berarti keduanya. Eksekusi terbagi atau CPU biasanya lebih lambat.

## Matikan fitur cloud, lalu buktikan

Ollama juga bisa menjalankan model cloud. Itu bukan offline, dan prompt Anda keluar dari komputer. Untuk mode lokal saja, FAQ memberi dua pilihan. Set `OLLAMA_NO_CLOUD=1`, atau masukkan ini ke `~/.ollama/server.json`:

```json
{
  "disable_ollama_cloud": true
}
```

Jika berkasnya sudah berisi pengaturan, tambahkan key ini ke sana, jangan mengganti seluruh berkas. Setelah itu restart Ollama. Anda kehilangan model cloud dan pencarian web.

Menyetel variabel di satu terminal tidak selalu sampai ke aplikasi yang dijalankan dari menu atau sebagai layanan. Ikuti petunjuk FAQ untuk sistem operasi Anda.

Sekarang uji sendiri klaimnya:

- Tarik model saat online, dan jalankan sekali.
- Tutup Ollama sepenuhnya, lalu matikan Wi-Fi dan cabut kabel jaringan.
- Jalankan Ollama lagi dan ketik `ollama ls`. Model Anda harus terdaftar.
- Ajukan pertanyaan dengan `ollama run`. Jika dijawab, susunan ini bekerja tanpa jaringan.
- Sambungkan kembali hanya setelah Anda memeriksa setiap fitur yang akan dipakai.

Lokal tidak berarti rahasia. Perangkat lunak lain di komputer, cadangan, dan riwayat shell masih bisa menyimpan teks Anda. Kebiasaan di [cara menggunakan AI dengan aman](@guide:safety) dan [Checklist Pemakaian AI yang Aman](@res:safety) tetap berlaku.

## Panggil model lokal dari Python

Ollama menyediakan API HTTP di mesin Anda. Secara default ia terikat ke `127.0.0.1` port `11434`. Skrip di bawah hanya memakai pustaka standar. Ia mendaftar model lokal, melewati entri yang menunjuk ke host jarak jauh, mengajukan satu pertanyaan, dan melaporkan kecepatan.

Simpan sebagai `local_llm.py`.

```python
import json, sys, urllib.error, urllib.request

BASE = "http://127.0.0.1:11434"  # this computer only

def http(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    # An empty ProxyHandler keeps the request away from any system proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=600) as r:
        return json.load(r)

def local_models(call=http):
    """Installed models that run here: entries pointing at a remote host are skipped."""
    found = call("/api/tags").get("models", [])
    return [(m["name"], m.get("size", 0)) for m in found
            if not m.get("remote_host") and not m.get("remote_model")]

def ask(model, prompt, call=http):
    names = [name for name, _ in local_models(call)]
    if model not in names and model + ":latest" in names:
        model += ":latest"  # a name typed without a tag means ":latest"
    if model not in names:
        raise ValueError("not an installed local model: " + model)
    r = call("/api/generate", {"model": model, "prompt": prompt, "stream": False})
    seconds = r.get("eval_duration", 0) / 1e9  # the API reports nanoseconds
    speed = r.get("eval_count", 0) / seconds if seconds else 0.0
    return r.get("response", ""), speed

def fake(path, payload=None):
    """Made-up replies, so the logic can be tested with no Ollama and no network."""
    if path == "/api/tags":
        return {"models": [{"name": "demo:small", "size": 2_000_000_000},
                           {"name": "demo:remote", "size": 400, "remote_host": "https://example.com"}]}
    return {"response": "Hello from the fake model.", "eval_count": 50, "eval_duration": 2_000_000_000}

def selftest():
    assert local_models(fake) == [("demo:small", 2_000_000_000)]
    text, speed = ask("demo:small", "hi", fake)
    assert speed == 25.0 and text.startswith("Hello")
    try:
        ask("demo:remote", "hi", fake)
    except ValueError as e:
        print("blocked:", e)
    else:
        raise AssertionError("a remote model was accepted")
    print(f"fake run: {speed:.1f} tokens per second")
    print("self-test passed")

def main(argv):
    if not argv:
        return selftest()
    try:
        if argv[0] == "list":
            for name, size in local_models():
                print(f"{name}  {size / 1e9:.1f} GB on disk")
        elif argv[0] == "ask" and len(argv) == 3:
            text, speed = ask(argv[1], argv[2])
            print(text)
            print(f"\n[{speed:.1f} tokens per second]")
        else:
            sys.exit('usage: local_llm.py [list | ask MODEL "question"]')
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama answered with HTTP {e.code}. Check the model name.")
    except OSError:  # refused, reset or timed out
        sys.exit("No answer on 127.0.0.1:11434. Is Ollama installed and running?")
    except ValueError as e:
        sys.exit(str(e))

if __name__ == "__main__":
    main(sys.argv[1:])
```

Jalankan dulu tanpa argumen. Mode ini memakai balasan buatan, sehingga bekerja tanpa Ollama dan tanpa jaringan:

```bash
python3 local_llm.py
```

Ini keluaran dari eksekusi kami:

```text
blocked: not an installed local model: demo:remote
fake run: 25.0 tokens per second
self-test passed
```

Angka 25 berasal dari angka palsu di skrip. Itu tidak menunjukkan apa pun tentang perangkat keras Anda. Dengan Ollama berjalan, pakai perintah sungguhan:

```bash
python3 local_llm.py list
python3 local_llm.py ask MODEL_NAME "Rewrite this politely: send me the file now."
```

Kecepatan adalah `eval_count` dibagi `eval_duration`. [API generate](https://docs.ollama.com/api/generate) melaporkan durasi dalam nanodetik, jadi skrip membaginya dengan satu miliar. API melakukan streaming secara default. Skrip menyetel `stream` ke false untuk mendapat satu balasan JSON. Pemeriksaan jarak jauh bergantung pada field `remote_host` dan `remote_model` dari [daftar model](https://docs.ollama.com/api/tags). Itu jaring pengaman, bukan pengganti mode lokal saja.

## Lebih dalam

**Panjang konteks.** Ini jumlah teks yang bisa dipertimbangkan model sekaligus, dihitung dalam [token](@guide:tokens). [Halaman panjang konteks](https://docs.ollama.com/context-length) Ollama menyebut nilai default bergantung pada memori grafis yang tersedia, dan jendela lebih besar butuh lebih banyak memori. Jika dokumen panjang tampak diabaikan, ini kemungkinan penyebabnya. Periksa default terkini di sana, karena bisa berubah. Panduan kami tentang [masalah jendela konteks](@guide:context) menjelaskan gejalanya.

Anda bisa menyetelnya saat menjalankan server:

```bash
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

**Memori setelah balasan.** FAQ menyebut model tetap dimuat beberapa menit secara default. Pengaturan `keep_alive` mengubahnya, dan `ollama stop` melepasnya seketika.

**Siapa yang bisa mengakses API.** [Halaman autentikasi](https://docs.ollama.com/api/authentication) menyatakan API lokal tidak butuh autentikasi. Alamat default hanya menerima koneksi dari komputer Anda sendiri. Mengubah `OLLAMA_HOST` ke `0.0.0.0` membukanya ke jaringan Anda. Jangan lakukan kecuali sudah memasang kontrol akses di depannya.

**Ruang disk.** Model berukuran besar. FAQ mencantumkan folder default tiap sistem dan variabel `OLLAMA_MODELS` untuk memindahkannya.

**Nilai kualitas dengan kasus Anda sendiri.** Tulis sepuluh input nyata dan seperti apa jawaban yang baik. Jalankan pada dua model. Panduan [evaluasi LLM](@guide:llm-eval) kami menunjukkan cara menjaganya adil.

## Pemecahan masalah

- **Tidak ada jawaban di port 11434.** Ollama tidak berjalan. Buka aplikasinya atau jalankan `ollama serve`.
- **Model tidak ditemukan.** Jalankan `ollama ls` dan salin namanya persis, termasuk bagian setelah titik dua.
- **Balasan sangat lambat.** Periksa `ollama ps`. Coba model lebih kecil atau konteks lebih pendek.
- **Unduhan gagal di balik jaringan kantor.** Anda mungkin butuh proxy. Lihat FAQ, dan tanya tim IT dulu.
- **Jawaban yakin tetapi salah.** Model kecil bisa mengarang fakta. Periksa hal penting ke sumber primer.

## Kapan saran ini tidak berlaku

Halaman ini untuk satu orang di satu komputer. Server tim bersama butuh autentikasi, pencatatan log, pembaruan, dan penanggung jawab. Tempat kerja yang diatur ketat bisa melarang perangkat lunak tanpa persetujuan, meskipun berjalan offline. Kami hanya menguji mode offline skripnya. Kami tidak melakukan benchmark model atau perangkat keras untuk halaman ini, jadi kami tidak mengklaim soal kecepatan.

## Pertanyaan yang sering diajukan

### Apakah perlu internet untuk memakai Ollama?

Perlu untuk mengunduh Ollama dan modelnya. Setelah itu, model lokal berjalan di mesin Anda. Uji dengan jaringan mati, seperti di atas.

### Apakah perlu kartu grafis?

Tidak. FAQ menjelaskan model yang berjalan sepenuhnya di CPU. Perkirakan itu lebih lambat daripada GPU.

### Apakah perlu akun atau API key?

Tidak untuk API lokal. Masuk akun diperlukan untuk model cloud dan sebagian fitur publikasi atau unduhan.

### Bisakah model lokal membaca berkas saya?

Tidak dengan sendirinya. Model hanya melihat teks yang Anda kirim. Alat atau agen yang Anda hubungkan bisa membaca berkas, jadi periksa izinnya.

### Bagaimana cara memperbarui atau menghapusnya?

FAQ menyebut aplikasi macOS dan Windows mengunduh pembaruan otomatis, dan pengguna Linux menjalankan ulang skrip instalasi. Hapus model dengan `ollama rm`.
