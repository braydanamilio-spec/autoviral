---
id: api-key-safety
title: API Anahtarları Güvenle Nasıl Saklanır ve Sızıntıda Ne Yapılır
seo_title: API Anahtarı Güvenli Saklama ve Sızıntı Müdahalesi
description: API anahtarlarını güvenle saklayın: ortam değişkeni, .env, Git kontrolü, anahtar yenileme ve sızıntı müdahalesi, çalıştırılabilir Python tarayıcısıyla.
order: 211
category: workflows
tags: API anahtarları|güvenlik|Git
tagkeys: api-keys|ai-security
flow: Anahtarı koddan uzak tutun>.env'i yok sayın>Dosyaları ve geçmişi tarayın>Anahtarı sınırlayın>Yenileyin veya iptal edin
glance: Sızan anahtar=önce iptal|.gitignore=yalnızca izlenmeyen dosyalar|Paylaşım=adlar, asla değerler
anchors: API anahtarı güvenli saklama|API anahtarı sızıntısı|.env dosyası git|API anahtarı yenileme
sources: OWASP Secrets Management Cheat Sheet|https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html;;GitHub: removing sensitive data|https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository;;GitHub: about secret scanning|https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning;;GitHub: about push protection|https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection;;Git: gitignore|https://git-scm.com/docs/gitignore;;Git: git log|https://git-scm.com/docs/git-log;;Python: os.environ|https://docs.python.org/3/library/os.html;;OpenAI Help: API key safety|https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety;;Claude Code: permissions|https://code.claude.com/docs/en/permissions
related: safety, claude-code, get-api-key, ai-on-phone, mcp-config-errors, claude-md-project-setup
level: Başlangıç
value: Eşleşen değerleri asla yazdırmayan standart kütüphaneli bir tarayıcı, izlenen bir .env için denenmiş bir Git sırası ve sızıntı müdahale adımları.
format: incident-runbook
opening: situation
date: 2027-01-29
publish_at: 2027-01-29T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Bir projeyi göndermek (push) üzeresiniz ve kodun içinde duran bir API anahtarı fark ediyorsunuz. API anahtarlarını güvenle saklamak için **onları kaynak koddan uzak tutun, ortamdan veya bir sır yöneticisinden okuyun, anahtarı barındıran dosyayı asla commit etmeyin ve her anahtara mümkün olan en az yetkiyi verin**. Anahtar bir commit'e, sohbete veya ekran görüntüsüne çoktan girdiyse önce onu iptal edin. Temizlik ikinci sırada gelir.

API anahtarı, bir programın parolası gibi çalışır. Onu elinde tutan, anahtarın yetkileri içinde sizin adınıza hareket edebilir. Bu, hesabınıza ücret yansıması veya verilerinize erişim anlamına gelebilir.

## Anahtarın duracağı yeri seçin

| Yer | Uygun olduğu durum | Ana zayıflığı |
| --- | --- | --- |
| Kaynak koda yazılmış | Hiçbir durum | Her kopya ve commit ile birlikte taşınır |
| Ortam değişkeni | Yerel betikler, basit servisler | Süreç ve alt süreçleri tarafından görülür |
| Git'in yok saydığı `.env` dosyası | Tek geliştiricinin makinesi | Diskte düz metin dosyası |
| Sır yöneticisi | Ekipler ve üretim ortamı | Daha fazla kurulum ve kendi erişim kuralları |

Ortam değişkenleri anahtarı koda gömmekten bir adım ileridir, ama bir kasa değildir. [OWASP özet kılavuzu](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), bunların süreç listeleri, alt süreçler, günlükler ve çökme dökümleri yoluyla açığa çıkabileceği konusunda uyarır. Üretim ortamında özel bir sır yöneticisi kullanmaya değer.

## Ortam değişkeni kullanın

bash veya zsh'de aşağıdaki komut, anahtarı göstermeden ve değerini komut geçmişinize yazmadan okur:

```bash
read -rs DEMO_API_KEY
export DEMO_API_KEY
```

İlk satırdan sonra anahtarı yapıştırıp Enter'a basın. Değişken o kabuk oturumu boyunca yaşar. PowerShell'de `$env:DEMO_API_KEY = "YOUR_KEY_HERE"` aynı işi görür, ancak geçmişiniz satırı saklayabilir.

Python'da değişkeni okuyun ve eksikse hemen durun:

```text
import os
key = os.environ.get("DEMO_API_KEY")
if not key:
    raise SystemExit("Set DEMO_API_KEY first")
```

[os belgelerinde](https://docs.python.org/3/library/os.html) açıklandığı gibi Python, `os.environ` içeriğini yorumlayıcı başlarken yakalar. Daha sonra başka bir pencerede ayarladığınız değişken, zaten çalışan bir programda görünmez.

Kontrol etmek için anahtarı ekrana yazdırmayın. Var olup olmadığını yazdırın.

## Commit etmeden .env dosyası kullanın

`.env` dosyası `AD=değer` biçiminde satırlardan oluşan bir listedir. Python'un standart kütüphanesi onu sizin yerinize yüklemez. POSIX kabuğunda basit bir dosyayı şöyle yükleyebilirsiniz:

```bash
set -a
. ./.env
set +a
```

Kabuk bu dosyayı kod olarak çalıştırır; bu yüzden yalnızca kendinizin yazdığı veya tamamen kontrol ettiği bir dosyayı yükleyin. Boşluk veya kabuk sembolü içeren değerleri tırnak içine alın.

Sonra ilk commit'inizden önce dosyayı koruyun:

```text
# .gitignore
.env
.env.*
!.env.example
```

Yalnızca adlar ve sahte değerler içeren bir `.env.example` dosyası commit edin, örneğin `DEMO_API_KEY=YOUR_KEY_HERE`. Ekip arkadaşlarınız hangi değişkenlere ihtiyaç duyduklarını öğrenir, hiçbir sır da yolculuk etmez.

### Tuzak: Git'in zaten izlediği dosya

[gitignore belgeleri](https://git-scm.com/docs/gitignore), halihazırda izlenen dosyaların etkilenmediğini söyler. `.env`'i sonradan `.gitignore`'a eklemek hiçbir şeyi değiştirmez. Şöyle kontrol edip düzeltin:

```bash
git check-ignore -v .env
git rm --cached .env
git check-ignore -v .env
git log --all --oneline -- .env
```

Bunu sahte bir anahtar içeren geçici bir depoda çalıştırdık. İlk kontrol hiçbir şey yazdırmadı, çünkü dosya izleniyordu. `git rm --cached` sonrasında ikinci kontrol eşleşen kuralı yazdırdı. Günlükte eski commit hâlâ görünüyordu. **Dosyayı izlemeden çıkarmak onu geçmişten silmez.** Kaldırma işlemini commit edin ve depo bir kez bile paylaşıldıysa o geçmişteki her anahtarı sızmış kabul edin. Ekip arkadaşlarınızı önceden uyarın: o commit'i çektiklerinde Git onların bilgisayarındaki `.env` dosyasını silebilir, bu yüzden yedek almalılar.

## Göndermeden önce dosyalarınızı tarayın

Bu betik yalnızca standart kütüphaneyi kullanır. Yaygın anahtar biçimlerini arar; dosyayı, satırı ve türü bildirir. Eşleşen metni asla yazdırmaz. Projenizin dışına `keyscan.py` adıyla kaydedin.

```python
import os, re, sys, tempfile

# Rough shapes only. Add the prefixes your own providers use.
PATTERNS = [
    ("prefixed key", re.compile(r"\b(?:sk|pk|ghp|rk)[-_][A-Za-z0-9_-]{16,}")),
    ("assigned secret", re.compile(
        r"(?i)(?:api[_-]?key|secret|token|password)\w*[\"']?\s*[=:]\s*[\"']?(?!YOUR|<|\$|os\.)[A-Za-z0-9_\-]{12,}")),
]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}

def scan_text(text):
    """Return (line number, kind). The matched value is never returned."""
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in PATTERNS:
            if pattern.search(line):
                hits.append((number, kind))
                break
    return hits

def scan_folder(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if name == ".env" or name.startswith(".env."):
                if name != ".env.example":
                    continue  # real secrets belong here; keep it out of Git instead
            path = os.path.join(folder, name)
            if not os.path.isfile(path) or os.path.getsize(path) > 1_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as f:
                for number, kind in scan_text(f.read()):
                    yield os.path.relpath(path, root), number, kind

def env_is_ignored(root):
    """Simple check of the top .gitignore; `git check-ignore -v .env` is the real test."""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8") as f:
            lines = {line.strip() for line in f}
    except FileNotFoundError:
        return False
    ignore = {".env", "/.env", ".env*", "*.env"}  # ".env.*" alone does not match ".env"
    undo = {"!.env", "!/.env", "!.env*", "!*.env"}
    return bool(lines & ignore) and not lines & undo

def require_key(name, env=None):
    env = os.environ if env is None else env
    value = env.get(name, "").strip()
    if not value:
        raise SystemExit(f"Set {name} first. It is not in this process's environment.")
    return value

def selftest():
    fake = "sk-FAKE-not-a-real-key-000000"  # obviously fake, for testing only
    with tempfile.TemporaryDirectory() as root:
        def write(name, text):
            with open(os.path.join(root, name), "w", encoding="utf-8") as f:
                f.write(text)
        write("app.py", f'import os\nAPI_KEY = "{fake}"\n')
        write("safe.py", 'import os\nAPI_KEY = os.environ["DEMO_API_KEY"]\n')
        write(".env", f"DEMO_API_KEY={fake}\n")
        write(".env.example", "DEMO_API_KEY=YOUR_KEY_HERE\n")
        found = list(scan_folder(root))
        assert found == [("app.py", 2, "prefixed key")], found
        assert fake not in str(found)
        assert not env_is_ignored(root)
        write(".gitignore", ".env\n")
        assert env_is_ignored(root)
        for path, number, kind in found:
            print(f"{path}:{number}: {kind}")
    assert require_key("DEMO_API_KEY", {"DEMO_API_KEY": fake}) == fake
    print("self-test passed")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        selftest()
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            sys.exit("Give a folder to scan.")
        results = list(scan_folder(root))
        for path, number, kind in results:
            print(f"{path}:{number}: {kind}")
        if not env_is_ignored(root):
            print("note: no simple .env rule in the top .gitignore")
        print(f"{len(results)} line(s) to review")
        sys.exit(1 if results else 0)
```

Argümansız çalıştırarak, açıkça sahte bir anahtar içeren geçici dosyalar üzerinde sınayın:

```bash
python3 keyscan.py
```

Bizim çalıştırmamızın çıktısı şu:

```text
app.py:2: prefixed key
self-test passed
```

Sonra bir projeye yöneltin:

```bash
python3 keyscan.py path/to/project
```

Çıkış kodu 1, incelenecek satırlar olduğu anlamına gelir. Hem yanlış alarm hem de kaçırılan durum bekleyin. Betik yalnızca birkaç biçim tanır, büyük dosyaları atlar ve gerçek `.env` dosyalarını bilerek geçer. Git geçmişini değil, çalışma klasörünü okur. Betiği taranan klasörün içine kaydederseniz kendi sahte test anahtarını işaretler.

Geçmişte belirli bir dizgiyi aramak için Git, o dizginin geçiş sayısını değiştiren commit'leri bulan `-S` seçeneğini sunar:

```bash
git log --all --oneline -S"sk-FAKE"
```

Kısa ve gizli olmayan bir ön ek arayın. Bir komuta gerçek anahtarın tamamını yazmak, onu kabuk geçmişinize kaydeder.

## Anahtar sızdıysa bu sırayı izleyin

- Sağlayıcının panelinden **anahtarı iptal edin veya yenileyin**. [GitHub'ın kılavuzu](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) bunu her türlü geçmiş temizliğinden önceye koyar.
- Yalnızca ihtiyaç duyduğunuz yetkilerle **yeni bir anahtar oluşturun** ve onu kullanan yerleri güncelleyin.
- Sizin yapmadığınız istekler için **kullanımı ve günlükleri kontrol edin**. Bulursanız sağlayıcıyla iletişime geçin.
- Sırrı güncel dosyalardan, günlüklerden, destek kayıtlarından ve sohbet mesajlarından **kaldırın**.
- **Geçmiş hakkında karar verin.** Geçmişi yeniden yazmak aksaklık yaratır ve eski anahtar öldükten sonra isteğe bağlıdır.
- Aynı yolun bir daha sızıntı yapmaması için **bir önlem ekleyin**.

Geçmişi yeniden yazmak için GitHub, ayrı bir araç olan `git-filter-repo`'yu belgeler. Çalıştırmadan önce sayfanın tamamını okuyun. Commit özetleri değişir ve eski bir klon veriyi geri gönderebilir. Kopyalar çatallarda (fork), klonlarda ve önbellekteki görünümlerde de kalabilir. Bu nedenle bir dosyayı veya commit'i silmek, anahtarı iptal etmenin yerini hiçbir zaman tutmaz.

## Anahtar yenilemeyi ihtiyaç doğmadan planlayın

Yenileme (rotation), bir anahtarı bilerek değiştirmektir. Sakin bir rutin şöyle işler: yeni anahtarı oluşturun, devreye alın, isteklerin başarılı olduğunu doğrulayın, sonra eskisini iptal edin. Sızıntıdan şüpheleniyorsanız örtüşme dönemini atlayın ve bir şeyler bozulsa bile hemen iptal edin.

Her anahtar için şunları yazın: adı, hangi servisin kullandığı, sahibi ve nerede saklandığı. Değeri asla yazmayın. Sonra riske uygun bir gözden geçirme tarihi belirleyin. OWASP, yenileme sıklığının anahtarın yetkisine ve maruziyetine göre ayarlanmasını önerir.

## Derine inin

**Etki alanını daraltın.** Her proje ve her kişi için ayrı anahtar kullanın. Sağlayıcı sunuyorsa harcama sınırı koyun ve sınırın istekleri engelliyor mu yoksa yalnızca uyarı mı gönderiyor, kontrol edin. [OpenAI'ın tavsiyeleri](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety) son kullanma tarihlerini ve IP izin listelerini de kapsar.

**Anahtarları istemciden uzak tutun.** Tarayıcıya veya mobil uygulamaya gönderilen her şey çıkarılabilir. Uygulama ile sağlayıcı arasına kendi sunucunuzu koyun.

**Platform da gözetlesin.** GitHub, [sır taramasının](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) herkese açık depoların tüm geçmişini ücretsiz kapsadığını söyler. [Push koruması](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection), desteklenen bir sır türü içeren gönderimi engelleyebilir. Her sırrı tanımaz ve engel aşılabilir.

**Yapay zeka araçlarına dikkat edin.** Bir kodlama asistanı projenizdeki dosyaları okuyabilir. [Claude Code](@guide:claude-code) içinde bir reddetme (deny) kuralı `.env` okunmasını engelleyebilir; ayrıca [CLAUDE.md proje kurulumu](@guide:claude-md-project-setup) rehberine ve [Claude Code özet sayfasına](@res:claude-code) bakın. Bir kural o aracın okumalarını sınırlar, çalışmasına izin verdiğiniz her programı değil. Araç sunucuları için [MCP yapılandırma hataları](@guide:mcp-config-errors) sayfamız, değerleri paylaşmadan yapılandırma paylaşmayı gösterir. Bir ajanın okuduğu içerik düşmanca talimatlar taşıyabilir; bu yüzden [prompt injection](@guide:prompt-injection) hakkında da okuyun.

## Bu tavsiyenin geçerli olmadığı durumlar

Bu sayfa bireyler ve küçük ekipler için uygundur. Düzenlemeye tabi veya büyük kuruluşların genellikle zorunlu sır saklama, yenileme ve olay bildirimi kuralları vardır. Onlara uyun ve bir sızıntıyı güvenlik ekibinize hızla bildirin. Tarayıcımız bir öğretim aracıdır, bakımı yapılan bir tarayıcının yerine geçmez. Daha geniş alışkanlıklar için [yapay zekayı güvenli kullanmak](@guide:safety) rehberine ve [güvenli yapay zeka kullanımı kontrol listesine](@res:safety) bakın.

## Sık sorulan sorular

### Özel (private) bir depo anahtar için güvenli bir yer mi?

Hayır. Ortak çalışanlar, entegrasyonlar ve yerel klonların her biri bir kopya alır. Depo ileride herkese açık da olabilir.

### Commit'i hemen sildim. Yine de anahtarı yenilemem gerekir mi?

Evet. Arada kimin kopyaladığını bilemezsiniz. Kopyayı işe yaramaz hale getiren adım iptaldir.

### .env dosyasını şifrelemek yeterli mi?

Kaybolan bir disk veya paylaşılan bir klasör için yardımcı olur. Programın yine de düz değere ihtiyacı vardır ve şifre çözme anahtarı da güvenli bir yer ister.

### Bir iş arkadaşıma sohbetten anahtar gönderebilir miyim?

Bundan kaçının. Her kişiye kendi anahtarını verin veya erişimi kaydeden bir sır yöneticisi üzerinden paylaşın.

### Günlükte ne görünmeli?

Değişkenin adı ve var olup olmadığı. Değeri asla; tam istek başlıkları konusunda da dikkatli olun.
