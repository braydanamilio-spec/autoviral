---
id: mcp-config-errors
title: Server MCP Tidak Terhubung: Perbaiki Config JSON
description: Server MCP tidak terhubung? Cek path file config, field JSON, dan log, lalu jalankan pengecek Python pustaka standar pada file config Anda.
order: 206
category: agents-tools
tags: MCP|pemecahan masalah|Claude Code
tagkeys: mcp|ai-agent
flow: Baca status>Temukan file yang benar>Cek JSON>Jalankan perintah>Baca log
glance: Cek pertama=claude mcp list|Jebakan klasik=url tanpa type|Setelah menyunting=mulai ulang klien
anchors: server MCP tidak terhubung|MCP failed to connect|mcp config json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: Menengah
value: Pengecek file config MCP dengan Python pustaka standar yang tidak pernah mencetak nilai Anda, dengan contoh rusak yang bisa dijalankan dan tabel gejala.
format: troubleshooting
opening: mistake
date: 2027-01-25
publish_at: 2027-01-25T03:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Jika server MCP Anda tidak terhubung, kesalahannya biasanya ada di salah satu dari empat tempat: **file config yang salah, JSON rusak atau field keliru, perintah peluncuran yang gagal, atau klien yang belum Anda mulai ulang**. Periksa dengan urutan itu. Di Claude Code, mulai dengan `claude mcp list`. Di Claude Desktop, buka config lewat Settings, Developer, Edit Config, lalu baca log.

Halaman ini hanya tentang perbaikan. Untuk konsepnya, baca [apa itu MCP](@guide:mcp). Untuk membangun server dari nol, ikuti [tutorial server MCP](@guide:mcp-server-tutorial).

## Cocokkan gejalanya dulu

| Yang Anda lihat | Kemungkinan penyebab | Tindakan pertama |
| --- | --- | --- |
| Claude Code tidak menampilkan server MCP | Folder, scope, atau file salah | Cek tabel file di bawah |
| `Failed to connect` | Perintah gagal atau URL tidak menjawab | `claude mcp get <name>`, lalu jalankan sendiri perintahnya |
| `Pending approval` | Server proyek belum disetujui | Jalankan `claude` dan setujui |
| `has a "url" but no "type"` | Entri jarak jauh tanpa type | Tambahkan `"type": "http"` (atau `sse`, `ws`) |
| Timeout saat startup | Jalan pertama lambat, misalnya mengunduh paket | Coba lagi, atau naikkan `MCP_TIMEOUT` |
| Terhubung, tetapi tidak ada tool | Sering kali variabel lingkungan hilang | Baca dokumentasi server, isi `env` |
| Server hilang di Claude Desktop | Sintaks JSON, path salah, belum mulai ulang penuh | Cek sintaks, keluar sepenuhnya, baca log |

Baris Claude Code mengikuti [panduan pemecahan masalah](https://code.claude.com/docs/en/mcp-quickstart)-nya. Status dan pesan berubah antarversi, jadi perbarui dulu jika tampilan Anda berbeda.

## Apakah Anda menyunting file yang benar?

| Klien dan scope | File |
| --- | --- |
| Claude Desktop, macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop, Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code, local (default) | `~/.claude.json`, di bawah entri proyek |
| Claude Code, project | `.mcp.json` di root proyek |
| Claude Code, user | `~/.claude.json`, `mcpServers` tingkat teratas |

Claude Desktop dan Claude Code tidak berbagi file-file ini. Dokumentasi Claude Code juga mencantumkan path yang **tidak** dibacanya, termasuk `~/.claude/mcp.json` dan `~/.claude/.mcp.json`. Server ber-scope local milik proyek tempat Anda menambahkannya, sehingga tampak hilang di folder lain. Tambahkan lagi di sana, atau gunakan `--scope user`.

Baru memakai alat ini? Lihat [sesi Claude Code pertama](@guide:claude-code). Perhatikan bahwa [CLAUDE.md](@guide:claude-md-project-setup) berisi instruksi, bukan definisi server.

## Seperti apa file yang benar

`.mcp.json` ini, diambil dari quickstart resmi, punya satu server jarak jauh dan satu lokal:

```json
{
  "mcpServers": {
    "claude-code-docs": {
      "type": "http",
      "url": "https://code.claude.com/docs/mcp"
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

Entri jarak jauh butuh `type` dan `url`. Entri lokal (stdio) butuh `command`, biasanya dengan `args`, dan opsional `env`. Claude Code membaca entri tanpa `type` sebagai stdio, itulah sebabnya `url` saja gagal. Panduan resmi Claude Desktop menampilkan entri lokal dengan `command` dan `args`, jadi jangan menganggap entri jarak jauh yang disalin dari Claude Code akan jalan di sana.

Kesalahan khas yang perlu dicari:

- Koma setelah item terakhir, atau komentar. JSON standar tidak mengizinkan keduanya.
- Backslash tunggal di path Windows. Tulis `C:\\Users\\name\\data` di dalam JSON.
- Seluruh baris perintah ditaruh di `command`. Taruh programnya di sana dan setiap argumen di `args`.
- Path relatif seperti `./data`. [Panduan debugging](https://modelcontextprotocol.io/docs/tools/debugging) memperingatkan bahwa direktori kerja bisa tidak terdefinisi, jadi gunakan path absolut.
- Key yang sama dua kali. Parser Python hanya menyimpan yang terakhir, dan parser lain bisa melakukan hal serupa tanpa pemberitahuan.

Tidak ingin mengetik JSON manual? [Generator config MCP](/id/apps/mcp-config-generator/) membuat blok untuk klien Anda.

## Jalankan skrip diagnostik

Simpan ini sebagai `mcp_check.py`. Skrip hanya memakai pustaka standar, berjalan di mesin Anda, tidak membuka koneksi jaringan, dan tidak menjalankan server apa pun. Ia melaporkan nama field, nama server, dan nomor baris, tidak pernah nilainya.

```python
import json, os, re, sys

TYPES = {"stdio", "http", "streamable-http", "sse", "ws"}
VAR = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)(:-[^}]*)?\}")

def check(text, client="code", env=None):
    """client: 'code' (.mcp.json) or 'desktop'. Never returns config values."""
    env = os.environ if env is None else env
    out, dups = [], []

    def pairs(items):
        seen = {}
        for key, value in items:
            if key in seen:
                dups.append(key)
            seen[key] = value
        return seen

    try:
        data = json.loads(text, object_pairs_hook=pairs)
    except json.JSONDecodeError as e:
        return [f"ERROR json: line {e.lineno} column {e.colno}: {e.msg}"]
    out += [f"ERROR duplicate key '{k}': only the last one survives" for k in dups]
    servers = data.get("mcpServers") if isinstance(data, dict) else None
    if not isinstance(servers, dict):
        return out + ["ERROR top level: no 'mcpServers' object"]
    for name, s in servers.items():
        def add(level, msg):
            out.append(f"{level} {name}: {msg}")
        if not isinstance(s, dict):
            add("ERROR", "entry is not an object")
            continue
        kind = s.get("type")
        if kind is not None and (not isinstance(kind, str) or kind not in TYPES):
            add("ERROR", "unknown 'type'")
        if "url" in s and kind in (None, "stdio"):
            add("ERROR", "has 'url' but 'type' is missing or stdio")
        elif kind in (None, "stdio"):
            cmd = s.get("command")
            if not isinstance(cmd, str) or not cmd.strip():
                add("ERROR", "stdio server needs a 'command' string")
            elif " " in cmd and not os.path.isabs(cmd):
                add("WARN", "'command' contains spaces: move arguments into 'args'")
        elif not isinstance(s.get("url"), str) or not s["url"].strip():
            add("ERROR", "remote server needs 'url'")
        args = s.get("args", [])
        if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
            add("ERROR", "'args' must be a list of strings")
            args = []
        envmap = s.get("env", {})
        if not isinstance(envmap, dict) or not all(isinstance(v, str) for v in envmap.values()):
            add("ERROR", "'env' must map names to strings")
            envmap = {}
        headers = s.get("headers", {})
        headers = headers if isinstance(headers, dict) else {}
        fields = [("command", s.get("command")), ("url", s.get("url"))]
        fields += [(f"args[{i}]", a) for i, a in enumerate(args)]
        fields += [(f"env.{k}", v) for k, v in envmap.items()]
        fields += [(f"headers.{k}", v) for k, v in headers.items()]
        for field, value in fields:
            if not isinstance(value, str):
                continue
            if value != value.strip():
                add("WARN", f"{field} has leading or trailing whitespace")
            if field.startswith(("command", "args")) and value.startswith(("./", "../", "~", ".\\")):
                add("WARN", f"{field} is not an absolute path")
            for var, default in VAR.findall(value):
                if client == "desktop":
                    add("WARN", f"{field} uses ${{{var}}}: expansion is documented for Claude Code")
                elif not default and var not in env:
                    add("WARN", f"{field}: variable {var} is not set and has no default")
    return out

SAMPLE = r"""{
  "mcpServers": {
    "files": {"command": "npx -y some-server", "args": "./data"},
    "remote": {"url": "https://example.com/mcp"},
    "db": {"type": "stdio", "command": "node", "args": ["./server.js"],
           "env": {"TOKEN": "${DEMO_TOKEN}"}}
  }
}"""

def selftest():
    found = check(SAMPLE, env={})
    for line in found:
        print(line)
    assert len(found) == 5, found
    assert sum(x.startswith("ERROR") for x in found) == 2
    assert check('{"mcpServers": {},}')[0].startswith("ERROR json: line 1")
    assert "duplicate" in check('{"mcpServers": {}, "mcpServers": {}}')[0]
    good = '{"mcpServers": {"a": {"type": "http", "url": "https://example.com/mcp"}}}'
    assert check(good) == []
    secret = '{"mcpServers": {"a": {"command": "x", "env": {"K": " s3cr3t "}}}}'
    assert "s3cr3t" not in " ".join(check(secret))
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            result = check(f.read(), sys.argv[2] if len(sys.argv) > 2 else "code")
        print("\n".join(result) or "No problems found by these checks")
        sys.exit(1 if any(x.startswith("ERROR") for x in result) else 0)
```

Jalankan `python3 mcp_check.py` tanpa argumen dulu. Ia menguji contoh yang sengaja dirusak yang tertanam di skrip dan harus berakhir dengan `self-test passed`. Berikut keluaran dari jalan tersebut:

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

Dua error dan tiga peringatan, dari tiga entri rusak. Lalu periksa file Anda sendiri:

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

Kode keluar bernilai 1 jika ada `ERROR`. Baris `WARN` adalah petunjuk yang bisa saja alarm palsu. Hasil bersih berarti bentuknya tampak benar, **bukan** bahwa servernya berfungsi. Skrip tidak membaca entri per proyek yang bersarang di dalam `~/.claude.json`; gunakan `claude mcp get <name>` untuk itu.

Jangan tempel config Anda ke obrolan atau issue publik untuk minta bantuan. Isinya bisa memuat token. Bagikan baris keluaran pengecek saja.

## Uji perintah peluncurannya sendiri

Salin `command` dan `args` ke terminal. [Panduan server lokal](https://modelcontextprotocol.io/docs/develop/connect-local-servers) menyarankan persis ini. Program yang mulai lalu menunggu masukan adalah pertanda baik. Error biasanya menyebut apa yang kurang, misalnya Node.js. Jalankan hanya paket yang Anda percaya, karena paket berjalan dengan izin Anda.

Jika berfungsi di terminal tetapi tidak di klien, bandingkan lingkungannya:

- Server stdio hanya mewarisi sebagian terbatas variabel lingkungan. Berikan yang dibutuhkan lewat `env`.
- Klien mungkin tidak menemukan programnya. Jalankan `which npx` (macOS, Linux) dan pakai path lengkap di `command`.
- Pastikan perintah yang ditampilkan `claude mcp get <name>` memang yang Anda maksud. Saat menambah dari CLI, `--` harus memisahkan opsi Claude dari perintah server.

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package` dan `YOUR_KEY` adalah placeholder. Untuk server jarak jauh, `curl -I` dengan URL-nya menunjukkan apakah ia menjawab: `401` atau `403` berarti Anda perlu autentikasi, sedangkan `404` atau `405` masih bisa berarti server hidup, karena banyak endpoint hanya menerima POST. Di PowerShell, gunakan `curl.exe`.

## Terapkan perubahan dan baca log

Claude Code membaca `.mcp.json` saat sesi dimulai, jadi keluar dan mulai lagi. Jika Anda pernah menolak server proyek, jalankan `claude mcp reset-project-choices`. Di Claude Desktop, keluar dari aplikasi sepenuhnya; menutup jendela saja tidak cukup.

Untuk start pertama yang lambat di Claude Code, naikkan batas startup (milidetik):

```bash
MCP_TIMEOUT=60000 claude
```

Claude Desktop menulis log MCP di sini:

```bash
# macOS
tail -n 20 -F ~/Library/Logs/Claude/mcp*.log
# Linux
tail -n 20 -F ~/.config/Claude/logs/mcp*.log
```

```powershell
# Windows
type "$env:AppData\Claude\logs\mcp*.log"
```

`mcp.log` menyimpan peristiwa dan kegagalan koneksi. `mcp-server-NAME.log` menyimpan stderr server tersebut, yang isinya tidak hanya error. Log bisa memuat data pribadi, jadi baca dulu sebelum membagikan.

## Lebih dalam

**stdout milik protokol.** Server stdio tidak boleh menulis log ke stdout; satu `print()` nyasar bisa mengganggu pesan. Tulis log ke stderr.

**Uji tanpa klien Anda.** [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) terhubung ke server secara langsung:

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

Saat kami cek, ia memerlukan Node.js 22.23.4+, 24.22.1+, atau 26.12.1+. Jika Inspector terhubung dan klien Anda tidak, lihat config, lingkungan, dan log klien. Jika keduanya gagal, lihat servernya. Dokumentasinya juga memperingatkan bahwa ia bisa menyimpan rahasia `env`, jadi baca catatan itu dulu.

**Variabel di `.mcp.json`.** Claude Code mengembangkan `${VAR}` dan `${VAR:-default}` di `command`, `args`, `env`, `url`, dan `headers`. Dengan ini tim bisa meng-commit file tanpa meng-commit token. Variabel yang tidak diset dan tanpa default tetap menjadi teks literal dan menghasilkan peringatan. Lihat [referensi MCP](https://code.claude.com/docs/en/mcp).

**Terhubung tidak sama dengan aman.** Hasil tool adalah teks yang dibaca model, jadi tinjau risiko [prompt injection](@guide:prompt-injection) dan kebiasaan dalam [memakai AI dengan aman](@guide:safety) sebelum memberi [agent](@guide:agents) akses tulis.

## Pertanyaan yang sering diajukan

### Mengapa server berfungsi di Claude Desktop tetapi tidak di Claude Code?

Keduanya membaca file berbeda. Tambahkan server ke Claude Code juga. Di macOS atau WSL, `claude mcp add-from-claude-desktop` bisa mengimpor entri.

### Mengapa suntingan saya tidak mengubah apa pun?

Cek path-nya, lalu mulai ulang klien. Di Claude Code, jalankan `claude mcp list` dan cari peringatan parse; entri yang cacat dilewati sementara yang lain tetap dimuat.

### Apakah lolos pengecekan berarti server akan terhubung?

Tidak. Skrip hanya membaca teks. Masalah kredensial, paket, jaringan, dan protokol perlu uji perintah, log, atau Inspector.

### Di mana saya harus menaruh API key?

Di `env` untuk file yang hanya bisa Anda baca, atau, di Claude Code, di balik referensi `${VAR}`, yang menjadi pilihan untuk `.mcp.json` bersama. Jangan pernah meng-commit key asli, dan cabut key apa pun yang tak sengaja Anda bagikan.
