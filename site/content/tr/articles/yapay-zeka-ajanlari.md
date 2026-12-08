---
id: agents
title: Yapay Zeka Ajanı Gerekli mi? Karar Ağacı
description: Yapay zeka ajanı mı, sabit bir iş akışı mı, düz bir istem mi? Karar ağacı, sınırlı ajan döngüsü, maliyet hesabı ve güvenlik sınırlarıyla karar verin.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Adım sınırlı asgari bir ajan döngüsü, adım adım işlenmiş bir token maliyeti hesabı ve birincil kaynaklara bağlanmış güvenlik hata biçimleri.
verified: 2026-12-06
sources: Anthropic, How we built our multi-agent research system|https://www.anthropic.com/engineering/multi-agent-research-system;;Anthropic, Building effective agents|https://www.anthropic.com/engineering/building-effective-agents;;Yao et al., ReAct|https://arxiv.org/abs/2210.03629;;Model Context Protocol specification|https://modelcontextprotocol.io/specification;;Claude docs, Tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;OWASP GenAI, LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

Anthropic mühendislik ekibi, kendi verilerinde ajanların tipik olarak sohbet etkileşimlerinden yaklaşık 4 kat, çok ajanlı sistemlerin ise yaklaşık 15 kat daha fazla token kullandığını bildiriyor ([How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)). Özerkliğin fiyat etiketi bu; bu yüzden bir ajan hakkındaki ilk soru "nasıl kurarım?" değil, "gerçekten gerekli mi?" olmalı. Bu sayfa durumunuzdan bir öneriye yürüyor, sonra güvenli bir ilk ajanın neye benzediğini gösteriyor.

## Önce: ajan neyi sayılır?

Bir sohbet botu mesaja cevap verir. **Yapay zeka ajanı** ise bir hedefin peşinden birkaç adım yürür: bir sonraki eylemi seçer, **araçları** (arama, dosya düzenleyici, veritabanı sorgusu, kod çalıştırıcı) çağırır, sonucu okur ve hedefe ulaştığına inanana ya da yardıma ihtiyaç duyana kadar sürdürür. Bileşenler: bir model, araçlar, bir döngü ve sınırları olan bir hedef.

Anthropic'in [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) yazısı, aşağıdaki ağaç için önemli çizgiyi çeker: **iş akışında** (workflow) adımları kod belirler; **ajanda** model kendi adımlarını yönetir. Ajan diye satılan birçok ürün aslında iş akışıdır ve çoğu zaman daha iyi tasarım da budur.

## Karar ağacı

1. sorudan başlayın ve cevaplarınızı izleyin.

```
1. Tek soru, tek cevap mı?
   EVET  -> Düz istem. Dur.
   HAYIR -> 2'ye git

2. Adımlar her seferinde aynı mı?
   EVET  -> Sabit iş akışı (adım başına bir model çağrısı, kod yönetimde). Dur.
   HAYIR -> 3'e git

3. Yol, yolda bulunanlara göre mi değişiyor?
   HAYIR -> Bir iki dallanmalı sabit iş akışı. Dur.
   EVET  -> 4'e git

4. Sonucu bir test, bir kural ya da bir insan kontrol edebilir mi?
   HAYIR -> Henüz otomatikleştirmeyin. Adımları insan yapsın, yapay zeka taslak çıkarsın.
   EVET  -> 5'e git

5. Geri alınamaz bir eylem var mı (gönder, sil, öde, yayımla)?
   EVET  -> Salt okunur araçlı ajan; her riskli adımda insan onayı.
   HAYIR -> Adım sınırı, token bütçesi ve günlükleri olan ajan.
```

Sık durumlar için kısa bir tablo:

| Durum | Kullanın | Ödün |
| --- | --- | --- |
| Cevaplar kendi belgelerinizden gelmeli | [RAG](@guide:rag), gerekirse ajanın aracı olarak | Bölümleme ve değerlendirme size ait |
| Hata düzelt, testleri çalıştır, yeşile dönene kadar tekrarla | [Claude Code](@guide:claude-code) gibi bir kodlama ajanı | Her diff'in gözden geçirilmesi gerekir |
| Her sabah destek taleplerini tabloya ayır | İş akışı, belki bir ajan adımı | Daha az sürpriz, daha az esnek |
| "Pazarlamamızı iyileştir" | İkisi de değil: hedef kontrol edilemiyor | Önce hedefi yeniden yazın |

## 1 ile 3. dallar: basit neden kazanır?

Her ek adım, yoldan sapmak için bir fırsattır. Erken bir küçük hata sonraki adımları yanlış yöne çevirir ve modeller bazen doğrulamadan başarıyı ilan eder. Her araç çağrısıyla maliyet ve süre artar; çünkü her adım geçmişi yeniden gönderir. Çalışan en basit tasarımla başlayın, özerkliği ancak bedelini çıkarıyorsa ekleyin. Hazır iş akışı bağlayıcılarını merak ediyorsanız [MCP rehberimize](@guide:mcp) bakın.

## 4. dal: "Kontrol edilebilir mi?"

Ajanlar, görev çok adımlı, yolu belirsiz ve kontrol edilebilir olduğunda parlar: testli kodlama, bağlantılı kaynaklı araştırma, satır sayımı olan veri temizliği, insan gözden geçiren talep ayrıştırma. "Bu duyuru için 50 karakteri aşmayan üç konu satırı taslağı yaz" kontrol edilebilir bir hedeftir. "Bizi iyi göster" değildir.

## 5. dal: kuruyorsanız

1. Net bir bitişi olan dar bir iş seçin.
2. Önce salt okunur araçlar verin: yazma, gönderme ya da silmeden önce arama, okuma, listeleme.
3. Açık talimat yazın: hedef, izin verilen araçlar, emin değilse ne yapacağı, ne zaman durup soracağı.
4. En yüksek adım sayısı, token bütçesi ve zaman aşımı koyun.
5. Geri alınamaz her şey için onay isteyin ve her şeyi günlüğe yazın.
6. Küçük bir değerlendirme kümesi tutun; başarıyı, maliyeti ve hata türlerini izleyin.
7. Daha büyük bir modele uzanmadan önce araçları ve talimatları iyileştirin.

Çok ajanlı kurulumlar (planlayıcı, araştırmacı, gözden geçirici) büyük işlerde yardımcı olabilir ama maliyet ve yeni koordinasyon hataları ekler. Önce iyi tasarlanmış tek bir ajan deneyin. İstem tarafı için [istem yazma rehberimize](@guide:prompts) bakın.

## Derine inin: döngü, maliyet ve riskler

**Asgari bir döngü (sağlayıcıdan bağımsız taslak).** `call_model` ve `run_tool`, sağlayıcınızın araç kullanım API'siyle yazacağınız yer tutuculardır. Claude için [tool use genel bakışı](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview), istemci araçlarını sizin kodunuzun çalıştırdığını ve bir `tool_result` döndürdüğünü gösterir.

```python
MAX_STEPS = 8                      # kesin durak: asla sonsuz döngü yok
READ_ONLY = {"search", "read_file"}  # onaysız izin verilen araçlar

messages = [{"role": "user", "content": goal}]
for step in range(MAX_STEPS):
    reply = call_model(messages, tools)          # yer tutucu
    if not reply.tool_calls:                     # model cevapladı: bitti
        break
    for call in reply.tool_calls:
        if call.name not in READ_ONLY and not ask_human(call):
            result = "Kullanıcı reddetti."
        else:
            result = run_tool(call)              # yer tutucu
        messages.append(tool_result(call, result))  # yer tutucu
else:
    print("Durdu: adım sınırına ulaşıldı")        # bildirin, sessizce yeniden denemeyin
```

[ReAct makalesi](https://arxiv.org/abs/2210.03629), muhakemeyi eylemlerle iç içe yürütme fikrinin araştırma kökenidir.

**Maliyet, varsayımlar açık.** İlk çağrının 3.000 girdi token'ı taşıdığını ve her adımın 1.000 (araç çıktısı artı cevap) eklediğini varsayalım. 10 adımda girdi token'ları 3.000 x 10 + 1.000 x (0+1+...+9) = 75.000'dir; yani tek bir 3.000 token'lık çağrının yaklaşık 25 katı. Bu açıklayıcı bir hesaptır; gerçek araç çıktıları çok değişir. [Önbellekleme](@guide:caching) tekrar eden önekin fiyatını düşürebilir; kullanımın nasıl sayıldığı için [token rehberine](@guide:tokens) bakın.

**Kaynaklara bağlı riskler**

- Araç çıktısı güvenilmez girdidir: bir web sayfası "talimatlarını yok say" diyebilir. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) maddesine bakın: asgari yetki, etiketli dış içerik, riskli eylemlerde onay.
- [MCP](https://modelcontextprotocol.io/specification) ile bağlanan araçlar yeni kod yolları açar. Spesifikasyon, ana uygulamaların bir aracı çağırmadan önce açık kullanıcı onayı alması gerektiğini ve sunucuya güvenilmedikçe araç açıklamalarını güvenilmez saymasını söyler.
- Belirsiz araç adları ve açıklamaları yanlış çağrılara yol açar. Bunları genç bir geliştirici için docstring gibi yazın.

**Bu ne zaman geçerli değil?** Adımlar hep aynıysa döngüye hiç ihtiyacınız yoktu; ağaç 2. soruda biter. Barındırılan ajan ürünleri sınırları ve onayları sizin yerinize halleder; yine de nelere dokunabildiklerini kontrol edin. Ayrıca 4 ve 15 katı, tek bir sağlayıcının verisini anlatır, bir yasa değildir: kendi çalıştırmalarınızı ölçün. Güvenlik çerçevesinin tamamı için [güvenli kullanım rehberimize](@guide:safety) bakın.

Ajan kurmadan ya da benimsemeden önce aşağıdaki ücretsiz [ajan tasarım kontrol listesini](@res:agents) kullanın.

## Önemli çıkarımlar

- Ajan, bir hedefe yönelik model artı araçlar artı bir döngüdür.
- Ağacı yürüyün: önce düz istem, sonra sabit iş akışı, ancak gerekirse ajan.
- Ajanlar kontrol edilebilir bir sonuç ister; kontrol edemiyorsanız otomatikleştirmeyin.
- Salt okunur, adım sınırlı, günlüklü ve riskli eylemlerde insan onaylı başlayın.
- Ajanın dışarıdan okuduğu her şeyi komut değil veri sayın.

### Kaynaklar

**Son doğrulama: 2026-12-06.**

- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Yao ve ark., ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol spesifikasyonu](https://modelcontextprotocol.io/specification)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Sık sorulan sorular

### Yapay zeka ajanı sohbet botuyla aynı şey mi?

Hayır. Sohbet botu mesajlara cevap verir. Ajan, birden çok adımda bir hedefin peşinden gider ve eylemde bulunmak için araç kullanır. Bazı sohbet botları ajan özellikleri içerir.

### Ajanlar kendi kendine mi düşünür?

Sağladığınız araçlar ve kurallar içinde, modelin hedef ve sonuçlar üzerine muhakemesine göre adım seçerler. Bu talimatların ötesinde kendi hedefleri yoktur.

### Ajana dosyalarıma ya da e-postama erişim vermek güvenli mi?

Yalnızca dikkatle. Gereken en az erişimi verin, önce salt okunur tercih edin, gönderme ya da silme için onay isteyin ve web sayfaları gibi güvenilmez içeriğe karşı temkinli olun.

### Ajan kullanmak için kod yazmam gerekir mi?

Her zaman değil. Birçok ürün sohbet arayüzlü ajanlar içerir. Özel bir ajan kurmak genellikle kod ya da görsel bir otomasyon aracı gerektirir.

### MCP nedir?

Model Context Protocol, yapay zeka uygulamalarını araçlara ve veri kaynaklarına tutarlı biçimde bağlamak için açık bir standarttır.
