---
id: mcp
title: MCP Nedir? Model Context Protocol'e Giriş Rehberi
description: MCP, yapay zeka uygulamalarını araçlara ve verilere bağlayan açık bir standarttır. İstemci, sunucu, araç, kaynak, istem ve güvenlik temelleri.
date: 2026-11-29
order: 12
related: agents, claude-code, rag
value: A copy-paste minimal MCP server, a threat-to-mitigation table based on the spec's own security principles and a pre-install checklist for third-party servers.
verified: 2026-12-02
sources: Introducing the Model Context Protocol (Anthropic, 25 Kasım 2024)|https://www.anthropic.com/news/model-context-protocol;;MCP spesifikasyonu|https://modelcontextprotocol.io/specification/latest;;Build an MCP server (resmî hızlı başlangıç)|https://modelcontextprotocol.io/docs/develop/build-server;;OWASP Top 10 for LLM Applications|https://genai.owasp.org/llm-top-10/
---

Yapay zeka haberlerini takip ediyorsanız "bağlayıcılar", "entegrasyonlar" ve "ajanlar" gibi kelimelerin yanında **MCP** harflerini görmüşsünüzdür. MCP, **Model Context Protocol** (Model Bağlam Protokolü) anlamına gelir. Anthropic'in [25 Kasım 2024'te duyurduğu](https://www.anthropic.com/news/model-context-protocol), yapay zeka uygulamalarının araçlara ve verilere bağlanması için ortak bir yol sunan açık bir standarttır. O günden bu yana pek çok başka şirket ve açık kaynak proje bu standarda destek geliştirdi.

Bu rehber, **MCP nedir** sorusunu jargonsuz yanıtlıyor: hangi sorunu çözdüğünü, parçaların nasıl bir araya geldiğini, üç temel kavramı, yerel ve uzak sunucular arasındaki farkı ve herhangi bir şeyi bağlamadan önce edinmeniz gereken güvenlik alışkanlıklarını.

## MCP'nin çözdüğü sorun

Bir dil modeli tek başına yalnızca sizin verdiğiniz metinle çalışabilir. Gerçek işte işe yaraması için çoğu zaman dışarıya uzanması gerekir: bir dosyayı okumak, veritabanında arama yapmak, takvime bakmak, bir iş kaydı açmak. Ortak bir standart olmadan her yapay zeka uygulamasının her araç için özel bir entegrasyona ihtiyacı vardı. Beş uygulamanız ve on aracınız varsa bu, kurulması ve bakımı yapılması gereken elliye kadar ayrı bağlantı demek olabilir.

MCP ortak bir "fiş şekli" sunar. Bir araç bir kez MCP **sunucusu** olarak sarmalanır ve MCP konuşan her yapay zeka uygulaması onu kullanabilir. [Spesifikasyon](https://modelcontextprotocol.io/specification/latest), ana uygulamalar, istemciler ve sunucular arasında JSON-RPC 2.0 mesajlarını tanımlar ve Language Server Protocol'den esinlenmiştir. Sık kullanılan benzetme evrensel bir porttur: her cihaz için ayrı kablo yerine tek bir standart konektör.

Bu yaklaşımın bir yararı da şudur: araç sağlayıcıları her yapay zeka uygulaması için ayrı ayrı çalışmak zorunda kalmaz, uygulama geliştiricileri de her araç için yeniden entegrasyon yazmaz. Standart, iki tarafın yükünü azaltır ve kullanıcıya daha fazla seçenek sunar.

## Temel mimari

MCP'nin üç rolü vardır:

- **Ana uygulama (host) veya istemci**: kullandığınız yapay zeka uygulaması; örneğin bir sohbet asistanı, bir kodlama aracı veya bir ajan çerçevesi. Sunucularla konuşan bir MCP **istemcisi** içerir.
- **Sunucu**: bir dosya sistemi, veritabanı, takvim veya proje takip aracı gibi bir araç ya da veri kaynağının yeteneklerini sunan küçük bir program.
- **Model**: isteğinize bakarak sunucuların sunduklarını kullanıp kullanmayacağına karar verir.

Akış şöyle işler:

1. Yapay zeka uygulamanızda bir sunucuyu bağlarsınız (yapılandırırsınız).
2. Uygulama sunucuya neler sunduğunu sorar.
3. Bir istekte bulunduğunuzda model bir yeteneği çağırmayı seçebilir.
4. Uygulama bu çağrıyı sunucuya iletir ve sonucu modele geri verir.
5. Model sonucu kullanarak size yanıt verir.

Birçok uygulama bir çağrı çalışmadan önce sizden onay ister. Bir sunucunun ne yaptığını tam anlayana kadar bu onay adımını açık tutun.

## Üç temel kavram

MCP sunucuları üç tür şey sunabilir:

| Kavram | Nedir? | Basit örnek |
| --- | --- | --- |
| **Araçlar (tools)** | Modelin çalıştırılmasını isteyebileceği eylemler | "Takvim etkinliği oluştur", "veritabanı sorgusu çalıştır" |
| **Kaynaklar (resources)** | Uygulamanın bağlam olarak okuyabileceği veriler | Bir dosya, bir belge, bir veritabanı kaydı |
| **İstemler (prompts)** | Kullanıcının seçebileceği yeniden kullanılabilir istem şablonları | "Bu raporu standart biçimde özetle" |

Pratik kural: **araçlar iş yapar, kaynaklar bilgi sağlar, istemler başlangıç noktası sunar.** Tek bir sunucu bunlardan yalnızca birini ya da üçünü de sunabilir. Her yapay zeka uygulaması her kavramı desteklemez; kullandığınız uygulamanın belgelerine bakın.

## Yerel ve uzak sunucular

Sunucular iki yerde çalışabilir:

- **Yerel sunucular** kendi bilgisayarınızda çalışır; çoğu zaman yapay zeka uygulamanız tarafından başlatılır. Dosyalarınızla veya yerel araçlarla çalışmak için kullanışlıdır. Kullanıcı hesabınızın ulaşabildiği her şeye erişebilirler; bu yüzden neye dokunmalarına izin verdiğinize dikkat edin.
- **Uzak sunucular** internette, genellikle bir hizmet sağlayıcının işlettiği yerde çalışır. Ağ üzerinden, çoğu zaman bir giriş veya izin ekranıyla bağlanırsınız. Çevrimiçi hizmetler için kolaydır, ancak isteklerinizi ve verilerinizi o sağlayıcıya emanet etmiş olursunuz.

Yerel sunucular verilerinizin makinenizde kalmasını sağlayabilir, ancak bilgisayarınızdaki dosyalara ve komutlara erişebildikleri için yanlış bir sunucu daha fazla zarar verebilir. Uzak sunucularda ise kurulum kolaydır, fakat verilerinizin sağlayıcının sistemlerinden geçtiğini bilmelisiniz.

Hiçbiri kendiliğinden daha güvenli değildir. Doğru soru şudur: bu sunucuyu kim yazdı, neye erişebiliyor ve verilerimle ne yapıyor?

## MCP ile neler yapılabilir?

MCP destekli bir asistanın, bağladığınız sunuculara bağlı olarak yapabileceği bazı günlük örnekler:

- seçtiğiniz bir klasördeki dosyaları okumak ve özetlemek
- bir dokümantasyon sitesinde bilgi aramak
- bir veritabanını salt okunur modda sorgulamak
- bir proje aracında görev oluşturmak veya güncellemek
- bir kodlama asistanının bir depoyu incelemesine yardım etmek

MCP, bir [yapay zeka ajanının](@guide:agents) ellerini ve gözlerini edinme yollarından biridir. [Claude Code](@guide:claude-code) gibi araçlar yeteneklerini genişletmek için MCP sunucularını kullanabilir. Ayrıca [RAG](@guide:rag) ile birbirini tamamlar: bir sunucu, asistanın ilgili veriyi getirdiği köprü olabilir.

## Güvenlik: atlanmaması gereken kısım

Yapay zekaya araçlara erişim vermek, ona harekete geçme gücü vermek demektir. Hesaplarınıza erişimi olan herhangi bir yazılıma gösterdiğiniz dikkati burada da gösterin (genel alışkanlıklar için [yapay zekayı güvenli kullanma rehberimize](@guide:safety) bakın).

### En az yetki ilkesini uygulayın

Her sunucuya ihtiyaç duyduğu en küçük erişimi verin. Mümkünse salt okunur erişimi tercih edin. Bir dosya sunucusunu tüm diskiniz yerine tek bir klasörle sınırlayın. Dar yetkili hesaplar veya token'lar kullanın, ana yönetici hesabınızı bağlamaktan kaçının.

### Yalnızca güvendiğiniz sunuculara güvenin

Sunucu, makinenizde çalışabilen veya verilerinizi işleyebilen koddur. Sunucuları yalnızca tanıdığınız kaynaklardan kurun, istedikleri izinleri okuyun ve projenin güncel belgelerine bakın. Gösterişli isimli bilinmeyen paketlere karşı temkinli olun.

### İstem enjeksiyonuna (prompt injection) dikkat edin

Modelin okuduğu metin gizli talimatlar içerebilir; örneğin bir web sayfasında, e-postada veya belgede. Buna **istem enjeksiyonu** denir. Bir asistan güvenilmeyen içeriği okuyorsa ve aynı zamanda güçlü araçlara sahipse, bir saldırgan onu bu araçları kötüye kullanması için kandırmaya çalışabilir. Riski şunlarla azaltın:

- hassas eylemlerde onay isteklerini açık tutmak
- güvenilmeyen içeriği; özel veriye erişim ve onu dışarı gönderebilme yeteneğiyle birleştirmemek
- izin vermeden önce asistanın ne yapmayı planladığını gözden geçirmek

### Sırları koruyun

Anahtarları ve token'ları istemlerin ve paylaşılan belgelerin dışında tutun. Uygulamanın veya sunucunun sağladığı güvenli yapılandırma seçeneklerini kullanın ve artık kullanmadığınız erişimleri iptal edin.

### Düzenli tutun

Kullanmadığınız sunucuları devre dışı bırakın, bağlı listenizi ara sıra gözden geçirin ve güncellemeler ile güvenlik duyuruları için sağlayıcının güncel belgelerine bakın.

Bu kuralların ortak noktası şudur: yapay zekaya vereceğiniz her yetkiyi, bir çalışana veya yeni bir uygulamaya verecekmiş gibi tartın. Gerekmeyen hiçbir yetkiyi vermeyin ve verdiklerinizi zaman zaman gözden geçirin.

## Güvenli bir başlangıç yolu

1. Düşük riskli tek bir kullanım senaryosu seçin; örneğin hassas olmayan notların bulunduğu bir klasörü okumak.
2. Tanıdığınız bir kaynaktan bir sunucu seçin ve belgelerini okuyun.
3. Salt okunur ve dar kapsamlı erişim verin.
4. Elle onayı açık tutun.
5. Zararsız verilerle test edin ve asistanın ne yapmak istediğini izleyin.
6. Yalnızca rahat hissediyorsanız adım adım genişletin.

Kısacası MCP, yapay zeka dünyasında "herkes için aynı fiş" fikrini hayata geçirmeye çalışan bir standarttır. Yeni sunucular ve uygulamalar hızla ortaya çıktığı için ayrıntılar değişebilir; ama temel mantığı, yani istemci, sunucu, araç, kaynak ve istem ayrımını bilmek, karşınıza çıkan yeni ürünleri anlamanıza yardımcı olur.

## Derinlemesine: asgari bir sunucu, tehdit modeli ve kontrol listesi

MCP tesisat işidir; [yapay zeka ajanları](@guide:agents) ise onu kullananlardır. İşte en kısa yararlı biçim.

### Asgari bir sunucu (Python, stdio)

[Resmî hızlı başlangıç](https://modelcontextprotocol.io/docs/develop/build-server), `mcp[cli]` paketini `uv` ile kuruyor, Python 3.10 ya da üstünü gerektiriyor ve Python SDK 2.0.0 veya üstünü kullanmanızı söylüyor. SDK sınıf adları sürümler arasında değiştiği için kopyalamadan önce **güncel dokümantasyona bakın**.

```python
# Resmî hızlı başlangıca dayanan taslak. Tırnak içindeki adlar yer tutucudur.
from mcp.server import MCPServer

mcp = MCPServer("notes-demo")          # istemcide görünen sunucu adı

@mcp.tool()
async def word_count(text: str) -> str:
    """Bir metindeki sözcükleri say."""   # model bu açıklamayı okur
    return str(len(text.split()))

if __name__ == "__main__":
    mcp.run(transport="stdio")          # yapay zeka uygulamasının başlattığı yerel sunucu
```

Hızlı başlangıç, bir stdio sunucusunun stdout'a asla yazmaması gerektiği konusunda uyarıyor (yani `print()` yok), çünkü bu JSON-RPC mesajlarını bozar. Bunun yerine stderr'e log yazın.

### Tehditler ve önlemler

Spesifikasyonun [güvenlik ilkeleri](https://modelcontextprotocol.io/specification/latest), veri paylaşılmadan ya da herhangi bir araç çağrılmadan önce kullanıcının onay vermesi gerektiğini, araçların rastgele kod çalıştırma anlamına geldiğini ve sunucuya güvenilmedikçe araç açıklamalarının güvenilmeyen sayılması gerektiğini söyler. Protokol bunu zorlayamaz; ana uygulama ve siz zorlamalısınız.

| Risk | Örnek | Önlem |
| --- | --- | --- |
| Fazla geniş kapsam | Tüm diskinize bakan dosya sunucusu | Tek klasör, salt okunur |
| Güvenilmeyen araç metni | Gizli talimat içeren bir açıklama ya da sonuç | Yalnızca güvenilir kaynaklar, onayları açık tutun |
| İçerik yoluyla istem enjeksiyonu | Asistanın okuduğu bir web sayfası | Güvenilmeyen girdiyi, özel veriyi ve dışarı gönderen araçları birleştirmeyin |
| Aşırı yetki | Silebilen ya da ödeme yapabilen araç | Okuma ve yazma araçlarını ayırın, onay isteyin |
| Sızan sırlar | Paylaştığınız yapılandırmada token | Ortam değişkenleri, kısa ömürlü dar token'lar |

Bunlar [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) içindeki Prompt Injection ve Excessive Agency gibi maddelere karşılık gelir.

### Kurulum öncesi kontrol listesi

1. Kim bakımını yapıyor ve kaynak kodu okuyabiliyor musunuz?
2. Tam olarak hangi izinleri ya da kapsamları istiyor?
3. Kullanıcı haklarınızla yerelde mi çalışıyor, yoksa verileriniz makineden çıkıp uzakta mı işleniyor?
4. Atılabilir bir hesap ve salt okunur erişimle başlayabilir misiniz?
5. Onu nasıl kaldıracağınızı ve token'ını nasıl iptal edeceğinizi biliyor musunuz?

**Bu öneriler ne zaman geçerli değil?** Yalnızca barındırılan bir uygulamanın yönetici denetimli yerleşik bağlayıcılarını kullanıyorsanız bunların büyük kısmı sizin yerinize halledilir; yine de en az yetki fikri geçerlidir. Tek seferlik bir iş için düz bir betik ya da API çağrısı MCP'den daha basit olabilir.

## Önemli çıkarımlar

- MCP, yapay zeka uygulamalarını (istemciler) araçlara ve verilere (sunucular) bağlamak için Anthropic'in Kasım 2024'te tanıttığı açık bir standarttır.
- Birçok özel entegrasyonun yerine ortak bir bağlantı yöntemi koyar.
- Sunucular araçlar (eylemler), kaynaklar (veri) ve istemler (şablonlar) sunabilir.
- Yerel sunucular makinenizde, uzak sunucular çevrimiçi çalışır. Hiçbiri kendiliğinden güvenli değildir.
- En az yetki kullanın, yalnızca güvendiğiniz sunuculara güvenin, istem enjeksiyonuna dikkat edin ve onayları açık tutun.

**Kaynaklar (kontrol: 2026-12-02)**

- [Introducing the Model Context Protocol, Anthropic, 25 Kasım 2024](https://www.anthropic.com/news/model-context-protocol)
- [MCP spesifikasyonu](https://modelcontextprotocol.io/specification/latest)
- [Build an MCP server, resmî hızlı başlangıç](https://modelcontextprotocol.io/docs/develop/build-server)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

## Sık sorulan sorular

### MCP yalnızca Claude için mi?

Hayır. Anthropic tanıttı, ancak açık bir standarttır ve diğer yapay zeka uygulamaları ile araçlar da destekleyebilir. Neyi desteklediğini görmek için her uygulamanın belgelerine bakın.

### MCP kullanmak için kod yazmam gerekir mi?

Her zaman değil. Birçok uygulama, hazır sunucuları ayarlar üzerinden eklemenize izin verir. Kendi sunucunuzu geliştirmek ise programlama bilgisi gerektirir.

### MCP ile API arasındaki fark nedir?

API, tek bir hizmetin belirli arayüzüdür. MCP ise yapay zeka uygulamalarının birçok sunucudan yetenekleri tutarlı biçimde keşfedip kullanmasını sağlayan ortak bir protokoldür; bir sunucu çoğu zaman altta bir API'yi sarmalar.

### MCP güvenli mi?

Protokol, şeyleri birbirine bağlama yöntemidir; güvenlik seçtiğiniz sunuculara, verdiğiniz izinlere ve ayarlarınıza bağlıdır. En az yetki ilkesini uygulayın ve onayları açık tutun.

### İstem enjeksiyonu nedir?

Yapay zekanın okuduğu metnin (bir web sayfası veya e-posta gibi) yapay zekayı sizin istemediğiniz bir şeyi yapmaya yönlendirmeye çalışan talimatlar içermesidir. Güçlü araçlarla güvenilmeyen içerik bir araya geldiğinde dikkatli olmak için iyi bir neden budur.
