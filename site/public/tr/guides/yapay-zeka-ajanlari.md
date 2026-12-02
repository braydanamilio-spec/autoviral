# Yapay Zeka Ajanları Nedir? Nasıl Çalışır?

> Yapay zeka ajanları nedir? Araç kullanım döngüsünü, ajanların işe yaradığı ve zorlandığı yerleri, güvenli bir ilk ajanın nasıl kurulacağını öğrenin.

"Yapay zeka ajanı", teknolojide şu anda en çok kötüye kullanılan terimlerden biri. Satıcılar bu adı, süslü bir isim verilmiş sohbet botundan web'de gezinebilen, dosya düzenleyen ve program çalıştıran yazılımlara kadar her şeye uyguluyor. Bu rehber gürültüyü ayıklıyor: pratik bir tanım, ajanların nasıl çalıştığına dair net bir resim, sınırlarına dürüst bir bakış ve güvenli bir başlangıç yolu sunuyor. Kısacası **yapay zeka ajanları** hakkında bilmeniz gerekenler.

## Pratik bir tanım

Bir sohbet botu mesaja cevap verir. Bir **yapay zeka ajanı** ise birden çok adımda bir hedefin peşinden gider. Sonraki adımda ne yapacağına karar verir, dünya üzerinde işlem yapmak için **araçlar** kullanır, sonuçlara bakar ve hedefe ulaştığına inanana ya da yardıma ihtiyaç duyana kadar devam eder.

Temel bileşenler:

1. Akıl yürüten ve karar veren bir **model**, örneğin büyük bir dil modeli.
2. Modelin çağırabileceği **araçlar**: web araması, hesap makinesi, veritabanı sorgusu, dosya düzenleyici, kod çalıştırıcı, e-posta taslağı oluşturma işlevi.
3. Araç sonuçlarını modele geri besleyen ve sonraki adımı seçmesini sağlayan bir **döngü**.
4. Başarının neye benzediğini ve nelerin yasak olduğunu tanımlayan bir **hedef ve talimatlar**.

Burada gizemli bir şey olmuyor. Anthropic'in bu konudaki geniş çevrede okunan mühendislik rehberi ([Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)), adımların kodla sabitlendiği **iş akışları (workflow)** ile modelin kendi adımlarını yönettiği **ajanlar** arasında yararlı bir çizgi çeker. Gerçek ürünlerin çoğu iş akışıdır ve çoğu zaman daha iyi seçim de odur.

## Ajan döngüsü

```
hedef -> model düşünür -> araç seçer -> araç çalışır -> sonuç döner
           ^                                               |
           +---------- bitene kadar tekrarla --------------+
```

Somut bir örnek: bir ajana "X modeliyle uyumlu en ucuz üç yazıcı kartuşunu bul ve bir elektronik tabloya koy" diyorsunuz.

1. Model web'de arama yapmaya karar verir.
2. Sonuçları okur ve bir uyumluluk sayfasına ihtiyacı olduğunu anlar.
3. Sayfayı açar, parça numaralarını çıkarır, fiyatları arar.
4. Satırları yazmak için bir tablo aracı çağırır.
5. Çalışmasını kontrol eder ve kaynaklarla birlikte rapor verir.

Her adımda model tüm geçmişi görür; ajanların çok fazla [token](https://aistepguide.com/tr/guides/yapay-zeka-token-nedir/) tüketmesi ve dikkatli [bağlam yönetimi](https://aistepguide.com/tr/guides/baglam-penceresi-nedir/) gerektirmesi bu yüzdendir.

## Araçlar nasıl çalışır?

Araç, modelin talep edebildiği bir işlevdir. Onu bir adla, kısa bir açıklamayla ve kabul ettiği girdilerle tanımlarsınız. Model aracı kendisi çalıştırmaz. Yapılandırılmış bir istek üretir, sizin yazılımınız aracı çalıştırır ve sonuç metin olarak modele geri gider. İyi araç tasarımı ajan kalitesinin büyük bir parçasıdır: net adlar, net açıklamalar, küçük ve odaklı eylemler ve yardımcı hata mesajları.

Birçok araç, yapay zeka uygulamalarının harici araçlar ve veri kaynaklarıyla konuşması için ortak bir yöntem tanımlayan [**Model Context Protocol (MCP)**](https://modelcontextprotocol.io/specification) gibi açık standartlar üzerinden bağlanabilir. Bunu destekleyen araçlardan yararlanmak için ayrıntıları bilmeniz gerekmez; yine de merak ediyorsanız [MCP rehberimize](https://aistepguide.com/tr/guides/mcp-nedir/) bakabilirsiniz.

## Ajanlar nerede işe yarar?

Ajanlar, bir görev **çok adımlı, yolu belirsiz ve doğrulanabilir** olduğunda parlar:

- Kodlama görevleri: bir kod tabanını okumak, değişiklik yapmak, testleri çalıştırmak, hataları düzeltmek.
- Araştırma: kaynak toplamak, karşılaştırmak, bağlantılı bir özet taslağı hazırlamak.
- Veri işleri: dosyaları temizlemek, tabloları birleştirmek, rapor üretmek.
- Operasyonlar: destek taleplerini ayıklamak, insan onayı için yanıt taslakları hazırlamak.

Sonucun testler, kurallar ya da bir insan gözden geçirici tarafından doğrulanabildiği durumlarda en iyi çalışırlar.

## Ajanlar nerede zorlanır?

- **Birikerek büyüyen hatalar.** Başta yapılan küçük bir hata sonraki adımları yanlış yöne çevirebilir. Zincir uzadıkça sapma ihtimali artar.
- **Maliyet ve süre.** Çok sayıda adım ve araç çağrısı, çok sayıda token ve tek bir cevaptan daha yavaş sonuçlar demektir.
- **Aşırı özgüven.** Modeller gerektiği gibi doğrulamadan başardıklarını iddia edebilir.
- **Belirsiz hedefler.** "Pazarlamamızı iyileştir" bir ajanın bitirebileceği bir görev değildir. "Bu duyuru için 50 karakterin altında üç e-posta konusu yaz" ise öyledir.
- **Riskli eylemler.** Veri silmek, mesaj göndermek veya para harcamak onaysız yapılmamalıdır.
- **Prompt injection.** Bir ajan web sayfalarını ya da e-postaları okuyorsa, içlerindeki gizli metin ona yeni talimatlar vermeye çalışabilir. Dışarıdan gelen içeriği komut değil veri olarak görün ve ajanın yapmasına izin verilenleri sınırlayın.

## İş akışı mı, ajan mı? Basit bir karar rehberi

| Durum | Kullanılacak |
| --- | --- |
| Adımlar her zaman aynı | Sabit bir iş akışı; belki adım başına bir model çağrısı |
| Adımlar yol boyunca bulunanlara bağlı | Bir ajan |
| Tek soru, tek cevap | Düz bir istem, ajan yok |
| Cevaplar belgelerinizden gelmeli | [RAG](https://aistepguide.com/tr/guides/rag-nedir/); gerekirse bir ajan aracı olarak |
| Yüksek riskli eylemler | Her riskli adımda insan onayı |

İşe yarayan en basit tasarımla başlayın. Özerkliği yalnızca maliyetini karşıladığında ekleyin.

## Güvenli bir ilk ajan tasarlamak

1. **Net bir sonu olan dar bir iş seçin**: "yeni destek taleplerini her sabah bir tabloya özetle."
2. **Önce salt okunur araçlar verin.** Yazma, gönderme ya da silmeden önce arama, okuma ve listeleme.
3. **Açık talimatlar yazın**: hedef, izin verilen araçlar, emin olmadığında ne yapılacağı ve ne zaman durup bir insana sorulacağı.
4. **Sınırlar koyun**: en fazla adım sayısı, token bütçesi ve zaman aşımı.
5. **Geri alınamayan her şey için onay isteyin.**
6. **Her şeyi kaydedin**; böylece ajanın ne yaptığını ve nedenini inceleyebilirsiniz.
7. **Gerçek örneklerle test edin** ve küçük bir değerlendirme seti tutun. Başarıyı, maliyeti ve hata türlerini izleyin.
8. **Daha büyük bir modele uzanmadan önce araçları ve talimatları iyileştirin.**

## Bir ajanın başarısını nasıl ölçersiniz?

Bir ajanı "iyi görünüyor" diye değil, ölçerek değerlendirin. Gerçek örneklerden oluşan küçük bir set hazırlayın ve her biri için beklenen sonucu yazın. Her çalıştırmada görevin tamamlanıp tamamlanmadığını, kaç adım ve token harcandığını ve hatanın nerede çıktığını kaydedin: yanlış araç seçimi mi, eksik bilgi mi, yoksa belirsiz bir talimat mı. Bu kayıtlar, modeli değiştirmeden önce hangi araç açıklamasının ya da talimatın iyileştirilmesi gerektiğini gösterir.

## Çok ajanlı sistemler

Bazı sistemler birkaç ajan kullanır; örneğin biri planlar, biri araştırır, biri gözden geçirir. Bu, büyük görevlerde yardımcı olabilir; ama maliyeti ve karmaşıklığı artırır, koordinasyon hataları da yeni arıza noktaları olur. Önce iyi tasarlanmış tek bir ajanı deneyin.

## Zaten kullanıyor olabileceğiniz günlük örnekler

Dosya düzenleyen ve test çalıştıran kodlama asistanları, web'de gezinip rapor derleyen sohbet uygulamalarındaki araştırma modları ve otomasyonların içinde model çağıran iş akışı araçlarının hepsi ajana benzer. Uygulamalı olarak bir kodlama ajanını denemek isterseniz [Claude Code başlangıç rehberimize](https://aistepguide.com/tr/guides/claude-code-baslangic-rehberi/) bakın.

## Derinlemesine: döngü, maliyet ve güvenlik

Bu rehber kavram haritasıdır; bu bölüm somut bir iskelet, maliyet hesabı ve güvenlik riskleri içindir.

**Asgari bir döngü (sağlayıcıdan bağımsız taslak).** `call_model` ve `run_tool` sizin sağlayıcınızın araç kullanım API'siyle yazacağınız yer tutuculardır (güncel dokümantasyona bakın; Claude için [araç kullanımına genel bakış](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview), istemci araçlarını sizin kodunuzun çalıştırdığını ve bir `tool_result` döndürdüğünü gösterir).

```python
MAX_STEPS = 8                      # kesin durak: asla sonsuza kadar dönme
READ_ONLY = {"search", "read_file"}  # onaysız izin verilen araçlar

messages = [{"role": "user", "content": goal}]
for step in range(MAX_STEPS):
    reply = call_model(messages, tools)          # yer tutucu
    if not reply.tool_calls:                     # model cevap verdi: bitti
        break
    for call in reply.tool_calls:
        if call.name not in READ_ONLY and not ask_human(call):
            result = "Kullanıcı tarafından reddedildi."
        else:
            result = run_tool(call)              # yer tutucu
        messages.append(tool_result(call, result))  # yer tutucu
else:
    print("Durdu: adım sınırına ulaşıldı")        # bildirin, sessizce yeniden denemeyin
```

Anthropic'in [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) yazısı önce en basit çözümü, en fazla yineleme sayısı gibi durdurma sınırlarını ve insan kontrol noktalarını öneriyor. Muhakemeyi eylemlerle iç içe geçirme fikrinin araştırma kökeni [ReAct makalesidir](https://arxiv.org/abs/2210.03629).

**Maliyet (varsayımlar açık).** Her adım geçmişi yeniden gönderir. İlk çağrının 3.000 girdi token'ı taşıdığını ve her adımın 1.000 token (araç çıktısı artı cevap) eklediğini varsayalım. 10 adımda girdi token'ları 3.000 x 10 + 1.000 x (0+1+...+9) = 75.000 eder; bu, 3.000 token'lık tek bir çağrının yaklaşık 25 katıdır. Yalnızca örnek hesaptır; gerçek araç çıktıları çok değişir. [Prompt caching](https://aistepguide.com/tr/guides/prompt-caching-nedir/) tekrarlanan önekin fiyatını düşürebilir.

**Hata biçimleri**

- Araç çıktısı güvenilmeyen girdidir: bir web sayfası "talimatlarını yok say" diyebilir. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) maddesine bakın: en az ayrıcalık, dış içeriği etiketleme, riskli eylemler için onay.
- [MCP](https://modelcontextprotocol.io/specification) üzerinden bağlanan araçlar rastgele kod yollarını çalıştırabilir. Spesifikasyon, ana uygulamaların bir aracı çağırmadan önce açık kullanıcı onayı almasını şart koşar ve sunucuya güvenilmedikçe araç açıklamalarını güvenilmeyen sayar.
- Belirsiz araç adları ve açıklamaları yanlış çağrılara yol açar. Onları genç bir geliştirici için docstring yazar gibi yazın.

**Bu öneriler ne zaman geçerli değil?** Adımlar her zaman aynıysa sabit bir iş akışı döngüye ya da modelin seçtiği adımlara ihtiyaç duymaz. Barındırılan ajan ürünleri sınırları ve onayları sizin yerinize halleder; yine de nelere dokunabildiklerini kontrol edin.

## Önemli çıkarımlar

- Ajan; bir model, araçlar ve bir hedefe yönelik döngüdür.
- Sabit iş akışları, açık uçlu ajanlardan çoğu zaman daha basit ve daha güvenilirdir.
- Ajanlar, çok adımlı ve doğrulanabilir görevlerde en iyisidir.
- Riskler: birikerek büyüyen hatalar, maliyet, riskli eylemler ve prompt injection.
- Dar kapsamla, salt okunur olarak; kayıtlar, sınırlar ve insan onayıyla başlayın.

Bir ajan kurmadan ya da benimsemeden önce aşağıdaki ücretsiz [ajan tasarım kontrol listesini](https://aistepguide.com/tr/resources/yapay-zeka-ajani-tasarim-kontrol-listesi/) kullanın.

**Kaynaklar (kontrol: 2026-12-02)**

- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Yao ve ark., ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol spesifikasyonu](https://modelcontextprotocol.io/specification)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Sık sorulan sorular

### Yapay zeka ajanı ile sohbet botu aynı şey mi?

Hayır. Sohbet botu mesajlara cevap verir. Ajan ise birden çok adımda bir hedefin peşinden gider ve işlem yapmak için araçlar kullanır. Bazı sohbet botları ajan özellikleri içerir.

### Ajanlar kendi başlarına mı düşünür?

Sağladığınız araçlar ve kurallar çerçevesinde, modelin hedef ve sonuçlar hakkındaki muhakemesine göre adımları seçerler. Bu talimatların ötesinde kendi hedefleri yoktur.

### Ajanlara dosyalarıma veya e-postama erişim vermek güvenli mi?

Yalnızca dikkatle. Gereken en az erişimi verin, başlangıçta salt okunur tercih edin, göndermek ya da silmek için onay isteyin ve web sayfaları gibi güvenilmeyen içeriğe karşı temkinli olun.

### Ajan kullanmak için kod yazmam gerekir mi?

Her zaman değil. Birçok ürün, sohbet arayüzüyle gelen ajanlar içerir. Özel bir ajan kurmak genellikle kod ya da görsel bir otomasyon aracı gerektirir.

### MCP nedir?

Model Context Protocol, yapay zeka uygulamalarını araçlara ve veri kaynaklarına tutarlı bir biçimde bağlamak için açık bir standarttır.

---
AI Step Guide · https://aistepguide.com/tr/guides/yapay-zeka-ajanlari/
