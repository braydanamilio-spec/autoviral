---
id: ai-crawlers
title: robots.txt ile yapay zeka botlarını engelleyin, yapay zeka aramasında kalın
description: Hangi yapay zeka botu eğitim, hangisi arama için? Kopyalanabilir robots.txt ve Python kontrolü; standart kütüphane sürüme göre farklı yanıt verebiliyor.
order: 201
category: workflows
tags: robots.txt|yapay zeka botları|SEO
tagkeys: robots-txt|ai-crawlers|seo
flow: Hedefi seçin>Bot adlarına bakın>robots.txt yazın>Kontrolü çalıştırın>Sunucu günlüklerini okuyun
glance: Eğitim=GPTBot, ClaudeBot|Arama=OAI-SearchBot, Claude-SearchBot|Ne değildir=güvenlik önlemi
anchors: yapay zeka botlarını engelleme|yapay zeka botları için robots.txt|GPTBot engelleme|llms.txt nedir
sources: OpenAI: Overview of crawlers|https://developers.openai.com/api/docs/bots;;Anthropic: web crawling and how to block it|https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler;;Google: common crawlers|https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers;;Perplexity: crawlers|https://docs.perplexity.ai/guides/bots;;RFC 9309: Robots Exclusion Protocol|https://www.rfc-editor.org/rfc/rfc9309;;Python: urllib.robotparser|https://docs.python.org/3/library/urllib.robotparser.html;;Google: AI features and your website|https://developers.google.com/search/docs/appearance/ai-features;;The llms.txt proposal|https://llmstxt.org/
related: safety, mcp, tokens
level: Başlangıç
value: Eğitim botlarını arama botlarından ayıran bir robots.txt, çalıştırılabilir bir RFC 9309 eşleştiricisi ve ölçülmüş sonuç: Python 3.9.6 ile 3.15.2 aynı dosyayı farklı okuyor.
format: mini-project
opening: question
date: 2026-12-07
publish_at: 2026-12-07T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Yazılarınızı yapay zeka eğitim verisinin dışında tutarken, insanlar ChatGPT ya da Claude'a soru sorduğunda yine de nasıl kaynak gösterilirsiniz? Kısa cevap: `robots.txt` içinde **eğitim botlarını engelleyin** (`GPTBot`, `ClaudeBot`, `Google-Extended` belirteci) ve **arama botlarına dokunmayın** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`). Bu dosyayı alan adınızın kök dizinine koyun:

```text
# Training crawlers: blocked
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
Disallow: /

# Everyone else, including AI search bots
User-agent: *
Disallow: /private/

Sitemap: https://example.com/sitemap.xml
```

`/private/` yolunu ve site haritası adresini kendinize göre değiştirin. Form tercih ederseniz [robots.txt ve llms.txt oluşturucumuzu](/tr/apps/llms-txt-robots-generator/) kullanın.

## Her bot ne yapıyor?

Bu tablo, 2026-12-05'te okunan şirket belgelerini özetler. Adlar ve politikalar değişir; canlı bir dosyayı düzenlemeden önce kaynağı açın.

| robots.txt adı | Şirket | Belgelenen amaç | Not |
| --- | --- | --- | --- |
| `GPTBot` | [OpenAI](https://developers.openai.com/api/docs/bots) | Eğitimde kullanılabilecek içerik | Arama botundan bağımsız ayarlanır |
| `OAI-SearchBot` | OpenAI | Sayfaları ChatGPT aramasında göstermek | Hariç tutulmayı seçerseniz arama yanıtlarında yer almazsınız; gezinme bağlantıları kalabilir |
| `ChatGPT-User` | OpenAI | Kullanıcının istediği getirmeler | robots.txt "may not apply" (uygulanmayabilir) |
| `ClaudeBot` | [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | Eğitime katkı sağlayabilecek içerik | `Crawl-delay` desteklenir |
| `Claude-SearchBot` | Anthropic | Arama sonuçlarını iyileştirmek | Engellemek görünürlüğü azaltabilir |
| `Claude-User` | Anthropic | Kullanıcıya yanıt için sayfa getirmek | Engellemek bu getirmeyi durdurur |
| `Google-Extended` | [Google](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) | Gelecekteki Gemini modellerinin eğitimi ve [Gemini ürünlerinde temellendirme](https://developers.google.com/crawling/docs/google-extended); Google Arama'ya etkisi yok | Ayrı bir HTTP user agent yok; engellemek sizi oradaki kaynaklardan çıkarabilir |
| `PerplexityBot` | [Perplexity](https://docs.perplexity.ai/guides/bots) | Perplexity arama sonuçları | Temel model eğitiminde kullanılmadığı belirtiliyor |
| `Perplexity-User` | Perplexity | Kullanıcının istediği getirmeler | robots.txt'yi genellikle yok saydığı belirtiliyor |

Kullanıcı tarafından başlatılan satırlar sınırı gösterir: robots.txt hiçbir makinenin sayfayı asla okumayacağını garanti etmez.

## robots.txt'nin yapamadığı üç şey

- **Güvenlik değildir.** [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309), bu kuralların bir erişim yetkilendirmesi biçimi olmadığını söyler. Özel içerik giriş ekranının arkasında durmalı.
- **Sayfaları Google'dan kaldırmaz.** [Google](https://developers.google.com/search/docs/crawling-indexing/robots/intro), engellenen bir URL'nin başkaları bağlantı verirse yine dizine eklenebileceğini söyler. Bunun için `noindex` ya da parola kullanın.
- **Toplanmış veriyi geri almaz.** Anthropic, `ClaudeBot` engelini **gelecekteki** materyalin eğitim veri kümelerinden çıkarılması için bir sinyal olarak tanımlar.

## Kural sırasındaki tuzak

RFC 9309'a göre **en uzun eşleşen kural** kazanır; bir `Allow` ile bir `Disallow` eşdeğerse `Allow` kullanılmalıdır. Birçok kişi ilk satırın kazandığını sanır.

Tek bir dosyayı [Python standart kütüphanesindeki](https://docs.python.org/3/library/urllib.robotparser.html) `urllib.robotparser` ile çalıştırdık. Dosyada `Disallow: /private/`, `Allow: /private/press/` satırından önce geliyor:

| Python | Arama botu `/private/press/a` okuyabilir mi? |
| --- | --- |
| 3.9.6 | Hayır (önceki kural kazanıyor) |
| 3.15.2 | Evet (en uzun eşleşme) |

Yalnızca bu iki sürümü macOS üzerinde denedik. Pratik sonuç: kuralları nasıl eşleştirdiğini bilmediğiniz bir denetleyiciye güvenmeyin. İki okumada da güvende olmak için dar `Allow` satırını geniş `Disallow` satırının **önüne** koyun.

## Dosyanızı beş dakikada kontrol edin

Aşağıdaki betik yalnızca standart kütüphaneyi kullanır. `ROBOTS` yerine kendi dosyanızı koyup `python3 check_robots.py` çalıştırın. `rfc` sütunu RFC 9309'a göre yazdığımız kısa eşleştiricidir (`*` ve `$` için yeterli). `stdlib` sütunu ise sizin Python'unuzun verdiği yanıttır.

```python
import re
from urllib import robotparser

ROBOTS = """\
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
User-agent: *
Disallow: /private/
Allow: /private/press/
"""

def groups(text):
    out, agents, rules = [], [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if ":" not in line:
            continue
        key, value = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if rules:
                out.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
    out.append((agents, rules))
    return out

def allowed(text, bot, path):
    g = groups(text)
    rules = [r for a, rs in g if bot.lower() in a for r in rs]
    if not any(bot.lower() in a for a, _ in g):
        rules = [r for a, rs in g if "*" in a for r in rs]
    best = (0, True)
    for kind, pattern in rules:
        if not pattern:
            continue
        regex = re.escape(pattern).replace(r"\*", ".*").replace(r"\$", "$")
        if re.match(regex, path):
            best = max(best, (len(pattern), kind == "allow"))
    return best[1]

def stdlib(text, bot, path):
    p = robotparser.RobotFileParser()
    p.parse(text.splitlines())
    return p.can_fetch(bot, "https://example.com" + path)

for bot in ["GPTBot", "OAI-SearchBot", "Claude-SearchBot", "ClaudeBot", "PerplexityBot"]:
    for path in ["/guide/", "/private/a", "/private/press/a"]:
        print(f"{bot:17} {path:17} rfc={allowed(ROBOTS, bot, path)!s:5} stdlib={stdlib(ROBOTS, bot, path)}")

```

Örnek dosyada bakmanız gerekenler (sizin değerleriniz kendi kurallarınıza bağlıdır): `GPTBot` her yol için `False`, `OAI-SearchBot` ise `/guide/` için `True` olmalı. İki sütun farklıysa dosyanız kimin okuduğuna bağlı demektir; satırların sırasını değiştirin.

Kolay yapılan bir hata: bir botun kendi grubu varsa **yalnızca** o grubu kullanır, `*` kurallarını eklemez. Yukarıdaki örnekte `GPTBot` her yerde engelli olduğu için bir şey kaybolmaz. Sırf `Crawl-delay` eklemek için grup açarsanız `Disallow` satırlarınızı içine kopyalayın.

## llms.txt gerekli mi?

[llms.txt](https://llmstxt.org/), Eylül 2024'te yayımlanan bir **öneridir**: genellikle site kökünde duran bir Markdown dosyası; zorunlu bir H1 başlık, ardından isteğe bağlı özet ve bağlantı listeleri içerir. Hiçbir şeyi engellemez.

Google Arama için [resmi belgeler](https://developers.google.com/search/docs/appearance/ai-features) bu dosyaların kullanılmadığını, sıralamaya ne yararı ne de zararı olduğunu söylüyor. Onu bir SEO hilesi değil, okumayı seçen araçlar için bir ek olarak görün.

## Derine inin

Yayına aldıktan sonra `https://example.com/robots.txt` adresini (kendi alan adınızla) açın ve sunucunun doğru metni döndürdüğünü doğrulayın. RFC 9309'a göre tarayıcılar, dosyaya ulaşılamaması dışında, önbellekteki kopyayı 24 saatten uzun kullanmamalıdır. OpenAI da arama değişikliklerinin yaklaşık 24 saat sürdüğünü belirtiyor.

Sonra sunucu günlüklerinizi okuyun. User-agent dizesi taklit edilebilir; güvenlik duvarında filtreliyorsanız şirketlerin yayımladığı IP listeleriyle karşılaştırın (OpenAI ve Perplexity yayımlıyor). Anthropic, IP engellemenin hariç tutulma tercihinizi güvenilir biçimde korumayabileceğini belirtiyor.

İlgili okumalar: [yapay zekayı güvenli kullanmak](@guide:safety), [token nedir](@guide:tokens), [MCP nedir](@guide:mcp), [yapay zeka gizlilik ayarları](@guide:ai-privacy-checklist) ve [yapay zeka halüsinasyonları](@guide:hallucination).

→ [Yapay Zeka Ajanı Gerekli mi? Karar Ağacı](@guide:agents)

## Sık sorulan sorular

### GPTBot'u engellemek ChatGPT trafiğimi azaltır mı?

OpenAI, `GPTBot` ile `OAI-SearchBot`'u bağımsız ayarlar olarak belgeliyor. İlkini engelleyip ikincisine izin vermek geçerli bir kurulumdur.

### Google-Extended'i engellemek Google sıralamasına zarar verir mi?

Google, `Google-Extended`'i Arama'ya hizmet eden `Googlebot`'tan ayrı bir kontrol belirteci olarak tanımlıyor. Google'da kalmak istiyorsanız `Googlebot`'u engellemeyin.

### Her yapay zeka botunu engellemek istersem ne yapmalıyım?

Tablo yalnızca OpenAI, Anthropic, Google ve Perplexity'yi kapsıyor. Bu adları ve günlüklerinizde bulduğunuz diğerlerini bir `Disallow: /` grubuna ekleyin; robots.txt her yapay zeka botunun engellendiğini garanti edemez. Karşılığında yapay zeka aramasındaki alıntılardan vazgeçersiniz ve kullanıcının başlattığı getirmeler yine de olabilir.

### Dosyayı ne sıklıkla gözden geçirmeliyim?

Birkaç ayda bir. Şirketler yeni bot adları ekleyebilir; listelemediğiniz bir ad `*` grubuna düşer.
