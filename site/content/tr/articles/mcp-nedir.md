---
id: mcp
title: MCP Nedir? Model Context Protocol'ü Derinlemesine Anlamak
description: MCP, yapay zeka uygulamalarını araçlara ve verilere bağlayan açık bir standarttır. İstemci, sunucu, araç, kaynak, istem ve güvenlik temelleri.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
value: Kopyalayıp yapıştırabileceğiniz asgari bir MCP sunucusu, spesifikasyonun kendi güvenlik ilkelerine dayanan bir tehdit-önlem tablosu ve üçüncü taraf sunucular için kurulum öncesi kontrol listesi.
verified: 2026-12-02
format: explainer-deep
opening: mistake
sources: Introducing the Model Context Protocol (Anthropic, 25 Kasım 2024)|https://www.anthropic.com/news/model-context-protocol;;MCP spesifikasyonu|https://modelcontextprotocol.io/specification/latest;;Build an MCP server (resmi hızlı başlangıç)|https://modelcontextprotocol.io/docs/develop/build-server;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/
---

MCP ile yapılan en yaygın ilk hata şöyle işler: bir dosya sunucusu bulursunuz, onu tüm kullanıcı klasörünüze yöneltirsiniz, "tıklama kazanmak için" onay isteklerini kapatırsınız ve asistana "ortalığı topla" dersiniz. Protokolde sizi durduran hiçbir şey yoktur, çünkü MCP bir tesisattır, güvenlik sistemi değil. Bu hatadan kaçınmak için MCP'nin ne olduğunu ve her parçanın nerede durduğunu net görmeniz gerekir. Bu rehber tam olarak bunu kuruyor: tek bir benzetmeyle başlayıp tel seviyesindeki ayrıntılarda bitiyor.

**MCP**, **Model Context Protocol** (Model Bağlam Protokolü) anlamına gelir. Anthropic'in [25 Kasım 2024'te duyurduğu](https://www.anthropic.com/news/model-context-protocol), yapay zeka uygulamalarının araçlara ve verilere bağlanması için ortak bir yol sunan açık bir standarttır. O günden bu yana pek çok başka şirket ve açık kaynak proje bu standarda destek geliştirdi.

## Tek bir benzetme: evrensel priz

Ortak bir standarttan önce her yapay zeka uygulamasının her araç için özel bir entegrasyona ihtiyacı vardı. Beş uygulama ve on araçla, kurulup bakımı yapılacak elli kadar ayrı bağlantı çıkabilirdi. Her cihaz için ayrı bir soketi olan bir dizüstü bilgisayar düşünün. MCP ise tek bir ortak giriştir: bir aracı bir kez MCP sunucusu olarak sararsınız ve MCP konuşan her uygulama ona bağlanabilir. [Spesifikasyon](https://modelcontextprotocol.io/specification/latest), mesajların JSON-RPC 2.0 olduğunu ve tasarımın Language Server Protocol'den ilham aldığını söyler.

Benzetmenin hatırlanması gereken bir sınırı var: priz yalnızca veri taşır. Öbür uçtaki cihazın güvenilir olup olmadığına karar vermez.

## Resmin sözle çizimi

```
  SİZ
   |  isteyin, onaylayın ya da reddedin
   v
+--------------------------+        +-------------------+
| HOST (yapay zeka uyg.)   |        | MODEL             |
|  +--------------------+  | <----> | bir aracı         |
|  | MCP İSTEMCİSİ      |  |        | kullanıp           |
|  +---------+----------+  |        | kullanmayacağına  |
+------------|-------------+        | karar verir       |
             |                      +-------------------+
             |  JSON-RPC 2.0 mesajları
             |  (yerel: stdio  |  uzak: ağ)
             v
+--------------------------+
| MCP SUNUCUSU             |   sunar: araçlar / kaynaklar / istemler
|  dosya sistemi, veri     |
|  tabanı, takvim sarar... |
+--------------------------+
```

Akış beş adımdır. Sunucuyu yapay zeka uygulamanızda yapılandırırsınız. Uygulama sunucuya neler sunduğunu sorar. Siz bir istekte bulunduğunuzda model bir yeteneği çağırmayı seçebilir. Uygulama bu çağrıyı sunucuya iletir ve sonucu modele döndürür. Model sonucu size cevap vermek için kullanır. Birçok uygulama çağrı çalışmadan önce onay ister: sunucuyu tam anlamadan önce bunu açık tutun.

## Kutunun içi: sunucunun sunduğu üç şey

| Kavram | Nedir? | Kim kontrol eder? | Basit örnek |
| --- | --- | --- | --- |
| **Araçlar (tools)** | Modelin çalıştırılmasını isteyebileceği eylemler | Model önerir, siz onaylarsınız | "Takvim etkinliği oluştur", "veri tabanı sorgusu çalıştır" |
| **Kaynaklar (resources)** | Uygulamanın bağlam olarak okuyabileceği veri | Uygulama ya da kullanıcı seçer | Bir dosya, belge, veri tabanı kaydı |
| **İstemler (prompts)** | Yeniden kullanılabilir istem şablonları | Kullanıcı birini seçer | "Bu raporu standart biçimde özetle" |

Pratik kural: **araçlar iş yapar, kaynaklar bilgi sağlar, istemler başlangıç noktası sunar.** Bir sunucu birini ya da üçünü birden sunabilir; her uygulama her kavramı desteklemez, bu yüzden kullandığınız uygulamanın belgelerine bakın.

Sunucular ayrıca iki yerde çalışır. **Yerel sunucular** kendi bilgisayarınızda çalışır, çoğu zaman uygulamanızca başlatılır ve kullanıcı hesabınızın erişebildiği her yere erişebilir. **Uzak sunucular** internette çalışır, genelde bir sağlayıcı tarafından işletilir; yani isteklerinizi ve verilerinizi o sağlayıcıya emanet edersiniz. Hiçbiri kendiliğinden daha güvenli değildir. Asıl soru şu: bu sunucuyu kim yazdı, neye erişebilir, verilerimle ne yapıyor? Pratikte MCP, bir [yapay zeka ajanının](@guide:agents) el ve gözlerini edinme yollarından biridir; [Claude Code](@guide:claude-code) gibi araçlar yeteneklerini genişletmek için sunucular kullanabilir ve bir sunucu, asistanın veri getirdiği köprü olarak [RAG](@guide:rag) yaklaşımını tamamlayabilir.

## Asgari bir sunucu (Python, stdio)

[Resmi hızlı başlangıç](https://modelcontextprotocol.io/docs/develop/build-server) `mcp[cli]` paketini `uv` ile kurar, Python 3.10 veya üstünü gerektirir ve Python SDK 2.0.0 veya üstünün kullanılmasını söyler. SDK sınıf adları sürümler arasında değiştiği için kopyalamadan önce **güncel belgeyi kontrol edin**.

```python
# Resmi hızlı başlangıca dayanan taslak. Tırnak içindeki adlar yer tutucudur.
from mcp.server import MCPServer

mcp = MCPServer("notes-demo")          # istemcide görünen sunucu adı

@mcp.tool()
async def word_count(text: str) -> str:
    """Bir metindeki kelimeleri say."""   # modelin okuduğu açıklama bu
    return str(len(text.split()))

if __name__ == "__main__":
    mcp.run(transport="stdio")          # yapay zeka uygulamasının başlattığı yerel sunucu
```

İki ayrıntı parçaların nasıl birleştiğini gösterir. Docstring, modelin okuduğu araç açıklamasına dönüşür; spesifikasyonun açıklamaları güvenilmeyen sunuculardan gelen güvenilmeyen girdi saymasının nedeni budur. Hızlı başlangıç ayrıca bir stdio sunucusunun asla stdout'a yazmaması gerektiğini (yani `print()` olmaz) uyarır, çünkü bu JSON-RPC mesajlarını bozar; bunun yerine stderr'e günlük yazın. Bu açıklamalar modelin [bağlam penceresine](@guide:context) da girer, yani çok sayıda araç bağlamak bağlamı da doldurur.

## Benzetmenin bozulduğu yer: güvenlik iç yüzü

Spesifikasyonun [güvenlik ilkeleri](https://modelcontextprotocol.io/specification/latest), kullanıcıların veri paylaşılmadan ya da herhangi bir araç çağrılmadan önce onay vermesi gerektiğini, araçların keyfi kod çalıştırmayı temsil ettiğini ve sunucuya güvenilmedikçe araç açıklamalarının güvenilmeyen sayılması gerektiğini söyler. Protokol bunu zorlayamaz; host ve siz zorlamalısınız. Genel alışkanlıkları [güvenli kullanım rehberimizde](@guide:safety) bulabilirsiniz.

| Risk | Örnek | Önlem |
| --- | --- | --- |
| Fazla geniş kapsam | Tüm diskinize yöneltilmiş dosya sunucusu | Tek klasör, salt okunur |
| Güvenilmeyen araç metni | Gizli talimat içeren açıklama ya da sonuç | Yalnızca güvenilir kaynaklar, onayları açık tutun |
| İçerik yoluyla prompt injection | Asistanın okuduğu bir web sayfası | Güvenilmeyen girdi, özel veri ve dışarı gönderen araçları bir arada kullanmayın |
| Aşırı yetki | Silebilen ya da ödeme yapabilen araç | Okuma ve yazma araçlarını ayırın, onay isteyin |
| Sızan sırlar | Paylaştığınız yapılandırmada token | Ortam değişkenleri, kısa ömürlü ve dar kapsamlı token'lar |

**Prompt injection (istem enjeksiyonu)**, modelin okuduğu bir web sayfası, e-posta ya da belgedeki metnin, istemediğiniz bir şeyi yaptırmaya çalışan talimatlar içermesidir. Bu riskler [OWASP LLM Uygulamaları İlk 10](https://genai.owasp.org/llm-top-10/) listesindeki Prompt Injection ve Excessive Agency gibi maddelere denk düşer.

Üçüncü taraf bir sunucu kurmadan önce beş soruyu cevaplayın: onu kim sürdürüyor ve kaynağı okuyabiliyor musunuz; tam olarak hangi izinleri ya da kapsamları istiyor; kullanıcı haklarınızla yerelde mi, yoksa verileriniz makineden çıkarak uzakta mı çalışıyor; tek kullanımlık bir hesap ve salt okunur erişimle başlayabilir misiniz; onu nasıl kaldıracağınızı ve token'ını nasıl iptal edeceğinizi biliyor musunuz? Sonra küçük başlayın: hassas olmayan notlardan oluşan bir klasör gibi tek bir düşük riskli kullanım, salt okunur erişim, elle onay açık, zararsız test verisi; adım adım genişletin.

**Bu öneriler ne zaman geçerli değil?** Yalnızca barındırılan bir uygulamanın yerleşik bağlayıcılarını yönetici denetimli bir politikayla kullanıyorsanız bunların çoğu sizin yerinize halledilir; yine de en az yetki fikri geçerlidir. Tek seferlik bir iş için düz bir betik ya da API çağrısı MCP'den daha basit olabilir.

Bir asistana araç vermeyi mi planlıyorsunuz? Herhangi bir şeyi bağlamadan önce hedef, araçlar, sınırlar ve gözden geçirme noktalarını gözden geçirmek için ücretsiz [ajan tasarım kontrol listemizi](@res:agents) edinin.

## Önemli çıkarımlar

- MCP, Anthropic'in Kasım 2024'te duyurduğu, yapay zeka uygulamalarını (istemciler) araçlara ve verilere (sunucular) bağlayan açık bir standarttır.
- Pek çok özel entegrasyonun yerine tek bir ortak bağlanma yolu koyar.
- Sunucular araçlar (eylemler), kaynaklar (veri) ve istemler (şablonlar) sunabilir.
- Yerel sunucular makinenizde, uzak sunucular çevrimiçi çalışır. Hiçbiri kendiliğinden güvenli değildir.
- En az yetki ilkesini uygulayın, yalnızca güvendiğiniz sunuculara güvenin, prompt injection'a dikkat edin ve onayları açık tutun.

## Kaynaklar

**Son doğrulama: 2026-12-02.**

- [Introducing the Model Context Protocol, Anthropic, 25 Kasım 2024](https://www.anthropic.com/news/model-context-protocol)
- [MCP spesifikasyonu](https://modelcontextprotocol.io/specification/latest)
- [Build an MCP server, resmi hızlı başlangıç](https://modelcontextprotocol.io/docs/develop/build-server)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

## Sık sorulan sorular

### MCP yalnızca Claude için mi?

Hayır. Onu Anthropic tanıttı, ama açık bir standarttır ve diğer yapay zeka uygulamaları ve araçları da destekleyebilir. Neyi desteklediğini görmek için her uygulamanın belgelerine bakın.

### MCP kullanmak için kod yazmam gerekir mi?

Her zaman değil. Birçok uygulama hazır sunucuları ayarlardan eklemenize izin verir. Kendi sunucunuzu yazmak ise programlama becerisi ister.

### MCP ile API arasındaki fark nedir?

API, tek bir hizmetin kendine özgü arayüzüdür. MCP ise yapay zeka uygulamalarının birçok sunucudaki yetenekleri tutarlı biçimde keşfedip kullanmasını sağlayan ortak bir protokoldür; bir sunucu çoğu zaman altta bir API'yi sarar.

### MCP güvenli mi?

Protokol bir şeyleri bağlama yoludur; güvenlik, seçtiğiniz sunuculara, verdiğiniz izinlere ve ayarlarınıza bağlıdır. En az yetkiyi uygulayın ve onayları açık tutun.

### Prompt injection nedir?

Yapay zekanın okuduğu bir web sayfası ya da e-posta gibi metnin, yapay zekaya istemediğiniz bir şeyi yaptırmaya çalışan talimatlar içermesidir. Güçlü araçlar ve güvenilmeyen içerik konusunda dikkatli olmak için iyi bir nedendir.
