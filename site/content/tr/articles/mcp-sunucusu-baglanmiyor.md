---
id: mcp-config-errors
title: MCP Sunucusu Bağlanmıyor: Config JSON'unuzu Düzeltin
description: MCP sunucusu bağlanmıyor mu? Config dosyasının yolunu, JSON alanlarını ve günlükleri kontrol edin, sonra Python denetleyicisini çalıştırın.
order: 206
category: agents-tools
tags: MCP|AI ajanı|sorun giderme
tagkeys: mcp|ai-agent
flow: Durumu okuyun>Doğru dosyayı bulun>JSON'u kontrol edin>Komutu çalıştırın>Günlükleri okuyun
glance: İlk kontrol=claude mcp list|Klasik tuzak=type olmadan url|Düzenledikten sonra=istemciyi yeniden başlatın
anchors: MCP sunucusu bağlanmıyor|MCP bağlantı hatası|mcp config json|claude_desktop_config.json
sources: MCP: Connect to local servers|https://modelcontextprotocol.io/docs/develop/connect-local-servers;;MCP: Debugging|https://modelcontextprotocol.io/docs/tools/debugging;;MCP Inspector|https://modelcontextprotocol.io/docs/tools/inspector;;Claude Code: MCP quickstart and troubleshooting|https://code.claude.com/docs/en/mcp-quickstart;;Claude Code: MCP reference|https://code.claude.com/docs/en/mcp
related: mcp, mcp-server-tutorial, claude-code, prompt-injection
level: Orta düzey
value: MCP yapılandırma dosyaları için değerlerinizi asla yazdırmayan, çalıştırılabilir bozuk örnek ve belirti tablosu içeren bir standart kütüphane Python denetleyicisi.
format: troubleshooting
opening: mistake
date: 2027-01-25
publish_at: 2027-01-25T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

MCP sunucunuz bağlanmıyorsa hata genellikle dört yerden birindedir: **yanlış yapılandırma dosyası, bozuk JSON ya da yanlış bir alan, başarısız olan bir başlatma komutu veya yeniden başlatmadığınız bir istemci**. Bunları bu sırayla kontrol edin. Claude Code'da `claude mcp list` ile başlayın. Claude Desktop'ta yapılandırmayı Settings, Developer, Edit Config yolundan açın, sonra günlükleri okuyun.

Bu sayfa yalnızca onarımla ilgilidir. Kavram için [MCP nedir](@guide:mcp) yazısını okuyun. Sıfırdan sunucu kurmak için [MCP server eğitimini](@guide:mcp-server-tutorial) izleyin.

## Önce belirtiyi eşleştirin

| Gördüğünüz | Olası neden | İlk adım |
| --- | --- | --- |
| Claude Code hiç MCP sunucusu göstermiyor | Yanlış klasör, kapsam ya da dosya | Aşağıdaki dosya tablosuna bakın |
| `Failed to connect` | Komut başarısız ya da URL yanıt vermiyor | `claude mcp get <name>`, sonra komutu kendiniz çalıştırın |
| `Pending approval` | Proje sunucusu henüz onaylanmamış | `claude` çalıştırıp onaylayın |
| `has a "url" but no "type"` | `type` içermeyen uzak giriş | `"type": "http"` (ya da `sse`, `ws`) ekleyin |
| Başlangıçta zaman aşımı | Yavaş ilk çalıştırma, ör. paket indirme | Yeniden deneyin ya da `MCP_TIMEOUT` değerini artırın |
| Bağlı ama araç yok | Çoğu zaman eksik bir ortam değişkeni | Sunucunun belgelerini okuyun, `env` alanını doldurun |
| Claude Desktop'ta sunucu yok | JSON sözdizimi, hatalı yol, tam yeniden başlatma yok | Sözdizimini kontrol edin, tamamen çıkın, günlükleri okuyun |

Claude Code satırları onun [sorun giderme rehberini](https://code.claude.com/docs/en/mcp-quickstart) izler. Durumlar ve iletiler sürümler arasında değişir; sizinkiler farklı görünüyorsa önce güncelleyin.

## Doğru dosyayı mı düzenliyorsunuz?

| İstemci ve kapsam | Dosya |
| --- | --- |
| Claude Desktop, macOS | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop, Windows | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Desktop, Linux | `~/.config/Claude/claude_desktop_config.json` |
| Claude Code, local (varsayılan) | `~/.claude.json`, projenin girişi altında |
| Claude Code, project | Proje kökündeki `.mcp.json` |
| Claude Code, user | `~/.claude.json`, en üst düzey `mcpServers` |

Claude Desktop ve Claude Code bu dosyaları paylaşmaz. Claude Code belgeleri, `~/.claude/mcp.json` ve `~/.claude/.mcp.json` dahil **okumadığı** yolları da listeler. Local kapsamlı bir sunucu, eklediğiniz projeye aittir; bu yüzden başka bir klasörde kaybolmuş gibi görünür. Orada yeniden ekleyin ya da `--scope user` kullanın.

Araçta yeni misiniz? [İlk Claude Code oturumuna](@guide:claude-code) bakın. [CLAUDE.md](@guide:claude-md-project-setup) dosyasının sunucu tanımları değil talimatlar içerdiğini unutmayın.

## Doğru bir dosya neye benzer

Resmi hızlı başlangıçtan alınan bu `.mcp.json`, bir uzak ve bir yerel sunucu içerir:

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

Uzak girişlerin `type` ve `url` alanlarına ihtiyacı vardır. Yerel (stdio) girişlerin `command` alanına, genellikle `args` ile, isteğe bağlı olarak da `env` alanına ihtiyacı vardır. Claude Code, `type` içermeyen bir girişi stdio olarak okur; yalın bir `url` bu yüzden başarısız olur. Resmi Claude Desktop rehberi yerel girişleri `command` ve `args` ile gösterir; bu yüzden Claude Code'dan kopyalanan bir uzak girişin orada çalışacağını varsaymayın.

Aranacak tipik hatalar:

- Son öğeden sonra bir virgül ya da yorumlar. Standart JSON ikisine de izin vermez.
- Windows yollarında tek ters eğik çizgi. JSON içinde `C:\\Users\\name\\data` yazın.
- Komut satırının tamamının `command` alanında olması. Programı oraya, her argümanı `args` içine koyun.
- `./data` gibi göreli yollar. [Hata ayıklama rehberi](https://modelcontextprotocol.io/docs/tools/debugging) çalışma dizininin tanımsız olabileceği konusunda uyarır; mutlak yollar kullanın.
- Aynı anahtarın iki kez geçmesi. Python'un ayrıştırıcısı yalnızca sonuncuyu tutar, diğer ayrıştırıcılar da aynısını sessizce yapabilir.

JSON'u elle yazmak istemiyor musunuz? [MCP yapılandırma üreticisi](/tr/apps/mcp-config-generator/) bloğu istemciniz için oluşturur.

## Tanılama betiğini çalıştırın

Bunu `mcp_check.py` olarak kaydedin. Yalnızca standart kütüphaneyi kullanır, makinenizde çalışır, ağ bağlantısı açmaz ve sunucu başlatmaz. Alan adlarını, sunucu adlarını ve satır numaralarını bildirir, değerleri asla bildirmez.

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

Önce `python3 mcp_check.py` komutunu argümansız çalıştırın. Betiğin içine bilerek bozuk yerleştirilmiş bir örneği test eder ve `self-test passed` ile bitmelidir. O çalıştırmanın çıktısı şudur:

```text
WARN files: 'command' contains spaces: move arguments into 'args'
ERROR files: 'args' must be a list of strings
ERROR remote: has 'url' but 'type' is missing or stdio
WARN db: args[0] is not an absolute path
WARN db: env.TOKEN: variable DEMO_TOKEN is not set and has no default
self-test passed
```

Üç bozuk girişten iki hata ve üç uyarı. Ardından kendi dosyanızı kontrol edin:

```bash
python3 mcp_check.py .mcp.json code
python3 mcp_check.py "$HOME/Library/Application Support/Claude/claude_desktop_config.json" desktop
```

`ERROR` varsa çıkış kodu 1 olur. `WARN` satırları yanlış alarm olabilecek ipuçlarıdır. Temiz sonuç, biçimin doğru göründüğü anlamına gelir; sunucunun çalıştığı anlamına **değil**. Betik, `~/.claude.json` içine yerleşik proje bazlı girişleri okumaz; onlar için `claude mcp get <name>` kullanın.

Yardım almak için yapılandırmanızı bir sohbete ya da herkese açık bir issue'ya yapıştırmayın. İçinde token olabilir. Bunun yerine denetleyicinin satırlarını paylaşın.

## Başlatma komutunun kendisini test edin

`command` ve `args` değerlerini bir terminale kopyalayın. [Yerel sunucu rehberi](https://modelcontextprotocol.io/docs/develop/connect-local-servers) tam olarak bunu önerir. Başlayıp girdi bekleyen bir program iyiye işarettir. Bir hata genellikle neyin eksik olduğunu söyler, örneğin Node.js. Yalnızca güvendiğiniz paketleri çalıştırın, çünkü sizin izinlerinizle çalışırlar.

Terminalde çalışıyor ama istemcide çalışmıyorsa ortamı karşılaştırın:

- Bir stdio sunucusu ortam değişkenlerinin yalnızca sınırlı bir kümesini devralır. İhtiyaç duyduklarını `env` ile geçirin.
- İstemci programı bulamıyor olabilir. `which npx` (macOS, Linux) çalıştırın ve `command` alanında tam yolu kullanın.
- `claude mcp get <name>` ile gösterilen komutun istediğiniz komut olduğunu kontrol edin. CLI'dan eklerken `--`, Claude'un seçeneklerini sunucu komutundan ayırmalıdır.

```bash
claude mcp add --env API_KEY=YOUR_KEY --transport stdio myserver -- npx -y your-server-package
```

`your-server-package` ve `YOUR_KEY` yer tutucudur. Uzak bir sunucu için URL'siyle `curl -I`, yanıt verip vermediğini gösterir: `401` veya `403` kimlik doğrulamanız gerektiği anlamına gelir; `404` veya `405` ise yine de sunucunun ayakta olduğu anlamına gelebilir, çünkü birçok uç nokta yalnızca POST kabul eder. PowerShell'de `curl.exe` kullanın.

## Değişikliği uygulayın ve günlükleri okuyun

Claude Code `.mcp.json` dosyasını oturum başlangıcında okur; çıkıp yeniden başlatın. Daha önce bir proje sunucusunu reddettiyseniz `claude mcp reset-project-choices` çalıştırın. Claude Desktop'ta uygulamadan tamamen çıkın; pencereyi kapatmak yetmez.

Claude Code'da yavaş bir ilk başlatma için başlangıç sınırını artırın (milisaniye):

```bash
MCP_TIMEOUT=60000 claude
```

Claude Desktop MCP günlüklerini buraya yazar:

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

`mcp.log` bağlantı olaylarını ve hatalarını tutar. `mcp-server-NAME.log` o sunucunun stderr çıktısını tutar; bu yalnızca hatalardan ibaret değildir. Günlükler özel veri içerebilir, paylaşmadan önce okuyun.

## Derine inin

**stdout protokole aittir.** Bir stdio sunucusu stdout'a günlük yazmamalıdır; gözden kaçan tek bir `print()` iletileri bozabilir. Günlüğü stderr'e yazın.

**İstemciniz olmadan test edin.** [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) bir sunucuya doğrudan bağlanır:

```bash
npx @modelcontextprotocol/inspector node /absolute/path/to/server.js
```

Kontrol ettiğimizde Node.js 22.23.4+, 24.22.1+ veya 26.12.1+ gerektiriyordu. Inspector bağlanıyor ama istemciniz bağlanmıyorsa yapılandırmaya, ortama ve istemci günlüklerine bakın. İkisi de başarısızsa sunucuya bakın. Belgeleri ayrıca `env` sırlarını saklayabileceği konusunda uyarır; önce o notu okuyun.

**`.mcp.json` içindeki değişkenler.** Claude Code, `command`, `args`, `env`, `url` ve `headers` içinde `${VAR}` ve `${VAR:-default}` ifadelerini genişletir. Böylece bir ekip, dosyayı token'ları işlemeden commit edebilir. Varsayılanı olmayan, ayarlanmamış bir değişken düz metin olarak kalır ve uyarı üretir. [MCP başvurusuna](https://code.claude.com/docs/en/mcp) bakın.

**Bağlı olmak güvenli olmak demek değildir.** Araç sonuçları modelin okuduğu metindir; bu yüzden [ajanlara](@guide:agents) yazma erişimi vermeden önce [prompt injection](@guide:prompt-injection) risklerini ve [yapay zekayı güvenli kullanma](@guide:safety) alışkanlıklarını gözden geçirin.

## Sık sorulan sorular

### Sunucu neden Claude Desktop'ta çalışıyor da Claude Code'da çalışmıyor?

Farklı dosyalar okurlar. Sunucuyu Claude Code'a da ekleyin. macOS ya da WSL'de `claude mcp add-from-claude-desktop` girişleri içe aktarabilir.

### Düzenlemelerim neden hiçbir şeyi değiştirmiyor?

Yolu kontrol edin, sonra istemciyi yeniden başlatın. Claude Code'da `claude mcp list` çalıştırıp ayrıştırma uyarısı arayın; hatalı girişler atlanır, diğerleri yine yüklenir.

### Kontrolün geçmesi sunucunun bağlanacağı anlamına mı gelir?

Hayır. Betik metni okur. Kimlik bilgisi, paket, ağ ve protokol sorunları için komut testi, günlükler ya da Inspector gerekir.

### API anahtarlarını nereye koymalıyım?

Yalnızca sizin okuyabileceğiniz bir dosya için `env` içine ya da Claude Code'da bir `${VAR}` referansının arkasına; paylaşılan bir `.mcp.json` için tercih budur. Gerçek bir anahtarı asla commit etmeyin ve yanlışlıkla paylaştığınız her anahtarı iptal edin.
