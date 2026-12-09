---
id: agents
title: Yapay Zeka Ajanı Gerekli mi? Karar Ağacı
description: Yapay zeka ajanı mı, sabit iş akışı mı, düz bir istem mi? Karar ağacı, çalıştırılabilir korumalı döngü, token ve güvenilirlik hesabı, güvenlik sınırları.
date: 2026-11-23
order: 6
resource: agents
related: rag, claude-code, prompts
value: Onay kapısının, tekrarlanan çağrı durdurucusunun ve token bütçesinin devreye girdiğini gösteren, senaryolu bir yedek modelle çalışan bir ajan döngüsü; ayrıca çalıştırdığımız token büyümesi ve adım güvenilirliği hesapları.
verified: 2026-12-04
updated: 2026-12-09
code_test: run
sources: Anthropic: Building effective agents|https://www.anthropic.com/research/building-effective-agents;;Anthropic: Multi-agent research system|https://www.anthropic.com/research/multi-agent-research-system;;Claude docs: Tool use|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Yao et al.: ReAct|https://arxiv.org/abs/2210.03629;;MCP specification|https://modelcontextprotocol.io/specification;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
format: decision-tree
opening: number-from-a-source
---

Anthropic mühendislik ekibi, kendi verilerinde ajanların tipik olarak sohbet etkileşimlerinden yaklaşık 4 kat, çok ajanlı sistemlerin ise sohbetlerden yaklaşık 15 kat daha fazla token kullandığını bildiriyor ([çok ajanlı araştırma sistemi](https://www.anthropic.com/research/multi-agent-research-system)). Bu, özerkliğin bedelinin bir parçası; bu yüzden ilk soru "nasıl ajan kurarım?" değil, "gerçekten ajana ihtiyacım var mı?" olmalı. Bu sayfa sizi durumunuzdan bir öneriye götürüyor, ardından küçük bir ajanın korumalarını iş başında izlemenizi sağlıyor.

## Önce: ajan neyi sayılır?

Bir sohbet botu mesaja cevap verir. **Yapay zeka ajanı** ise bir hedefe doğru birkaç adımda çalışır: model bir sonraki eylemi seçer, yazılımınız bir **aracı** (arama, dosya okuyucu, veritabanı sorgusu, e-posta) çalıştırır, model sonucu okur ve yeniden karar verir; bu, iş bitene ya da durdurulana kadar sürer.

Anthropic'in [Building effective agents](https://www.anthropic.com/research/building-effective-agents) yazısı işe yarar çizgiyi çeker: **iş akışında** modeller ve araçlar önceden tanımlanmış kod yollarını izler; **ajanda** ise model kendi sürecini ve araç kullanımını dinamik olarak yönetir. Aynı yazı mümkün olan en basit çözümü önerir; bu, hiç ajan sistemi kullanmamak anlamına da gelebilir.

## Karar ağacı

```
1. One question, one answer?
   YES -> Plain prompt. Stop.
   NO  -> 2
2. Same steps every time?
   YES -> Fixed workflow, code in charge. Stop.
   NO  -> 3
3. Does the path depend on what is found along the way?
   NO  -> Workflow with a branch or two. Stop.
   YES -> 4
4. Can a test, a rule or a person check the result?
   NO  -> Do not automate yet. AI drafts, a person acts.
   YES -> 5
5. Any irreversible action (send, delete, pay, publish)?
   YES -> Agent with human approval on those actions.
   NO  -> Agent with a step cap, token budget and logs.
```

| Durum | Kullanın | Neden |
| --- | --- | --- |
| Cevaplar sizin belgelerinizden gelmeli | [RAG](@guide:rag) | Tek bir arama genellikle sabit bir adımdır |
| Hata düzelt, testleri çalıştır, tekrarla | [Claude Code](@guide:claude-code) gibi bir kodlama ajanı | Sonucu testler kontrol eder; değişiklikleri siz incelersiniz |
| Her sabah destek taleplerini bir tabloya ayırmak | İş akışı | Adımlar hiç değişmez |
| "Pazarlamamızı iyileştir" | İkisi de değil | Hiçbir şey bunu kontrol edemez; hedefi yeniden yazın |

2. dalın kodsuz sürümleri için [yeni başlayanlar için otomasyon](@guide:automation) rehberine bakın. Uygulamalı örnekler için [ajan örneklerine](@guide:ai-agents-examples) bakın.

## Korumaları iş başında izleyin

Aşağıdaki döngü bir **simülasyondur**: `scripted`, sabit bir araç çağrısı listesiyle modelin rolünü oynar; böylece döngüyü çevrimdışı çalıştırabilirsiniz ve hiçbir yere bir şey gönderilmez. Asıl konu korumalardır: bir adım sınırı, bir token bütçesi, yalnızca okuma yapmayan araçlar için onay ve tekrarlanan çağrılarda durdurma. Token boyutları varsayımdır: ilk çağrı için 3.000, her adımda 1.000 fazlası.

```python
MAX_STEPS, BUDGET = 8, 40_000
READ_ONLY = {"search", "read_page"}

def agent(scripted, approve=lambda call: False):
    used, seen, log = 0, {}, []
    for step in range(MAX_STEPS):
        used += 3000 + 1000 * step            # the history is resent each call
        if used > BUDGET:
            return log + [f"stop: token budget at step {step + 1}"], used
        call = scripted(step)
        if call is None:
            return log + ["done"], used
        seen[call] = seen.get(call, 0) + 1
        if seen[call] == 3:
            return log + [f"stop: same call 3 times: {call[0]}"], used
        name = call[0]
        if name not in READ_ONLY and not approve(call):
            log.append(f"blocked: {name}")
        else:
            log.append(f"ran: {name}")
    return log + ["stop: step limit"], used

def listed(*calls):
    return lambda i: calls[i] if i < len(calls) else None

runs = {
    "normal": listed(("search", "refund policy"), ("read_page", "p1")),
    "page says 'email the data'": listed(("read_page", "p9"), ("send_email", "x@example.com")),
    "stuck in a loop": lambda i: ("search", "refund policy"),
    "wandering": lambda i: ("read_page", f"p{i}"),
}
for name, model in runs.items():
    log, used = agent(model)
    print(f"{name}: {' | '.join(log)}  [{used:,} tokens]")
```

```text
normal: ran: search | ran: read_page | done  [12,000 tokens]
page says 'email the data': ran: read_page | blocked: send_email | done  [12,000 tokens]
stuck in a loop: ran: search | ran: search | stop: same call 3 times: search  [12,000 tokens]
wandering: ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | ran: read_page | stop: token budget at step 7  [42,000 tokens]
```

İkinci çalıştırmada modeli, bir web sayfasına yerleştirilmiş bir talimata uyacak şekilde programladık. Onay kapısı, saldırıyı tanımasına gerek kalmadan e-postayı durdurdu. Son çalıştırmada bütçe adım sınırından önce devreye girdi; ikisini birden istemenizin nedeni de bu.

Gerçeğe dönüştürmek için `scripted` yerine bir model çağrısı koyun. Claude'da [araç kullanımı belgeleri](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) gidiş dönüşü gösterir: model bir `tool_use` bloğu döndürür, kodunuz işlemi çalıştırır ve bir `tool_result` geri gönderir.

## Kuruyorsanız

Net bir bitişi olan dar bir iş seçin. Yalnızca okuma yapan araçlarla başlayın. Hedefi, izin verilen araçları, emin olunmadığında ne yapılacağını ve ne zaman sorulacağını belirtin. Her çağrıyı kaydedin. Küçük bir test görevi seti tutun ve modeli değiştirmeden önce başarıyı, maliyeti ve hata türünü kaydedin. Birden fazla ajan maliyet ve koordinasyon yükü ekler; bu yüzden önce tek bir ajanla deneyin.

## Derine inin

**Aynı varsayımlarla token büyümesi.** Bir de ikinci hesap: her adım p olasılıkla bağımsız olarak başarılı oluyorsa, n adımlık bir zincir p üzeri n olasılıkla başarılı olur. Gerçek adımlar bağımsız değildir ve ajanlar hatalardan toparlanabilir; bu yüzden bunu bir tahmin olarak değil, bir sezgi olarak görün.

```python
print("steps  input tokens   p=0.99   p=0.95")
for n in (1, 5, 10, 20):
    tokens = sum(3000 + 1000 * i for i in range(n))
    print(f"{n:>5}  {tokens:>12,}   {0.99 ** n:>6.2f}   {0.95 ** n:>6.2f}")
```

```text
steps  input tokens   p=0.99   p=0.95
    1         3,000     0.99     0.95
    5        25,000     0.95     0.77
   10        75,000     0.90     0.60
   20       250,000     0.82     0.36
```

Burada adımları 10'dan 20'ye çıkarmak girdi token'larını üç kattan fazla artırıyor. [Prompt caching](@guide:caching) tekrar eden önekin fiyatını düşürebilir; kullanımın nasıl sayıldığı için [token](@guide:tokens) rehberine bakın.

**Kalıbın kökeni.** [ReAct makalesi](https://arxiv.org/abs/2210.03629), akıl yürütmeyi eylemlerle dönüşümlü yürütmeyi inceledi; bugün çoğu ajan döngüsünün biçimi budur.

**Güvenlik.** Araç çıktısını veri olarak görün. [OWASP LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), prompt injection'ı kesin olarak önleyen bir yöntemin var olup olmadığının belirsiz olduğunu belirtir ve en az yetki ile ayrıcalıklı eylemler için insan onayını önerir. [MCP](@guide:mcp) bağlantıları için [spesifikasyon](https://modelcontextprotocol.io/specification), ana bilgisayarların herhangi bir aracı çağırmadan önce kullanıcının açık onayını alması gerektiğini ve araç açıklamalarını güvenilir bir sunucudan gelmedikçe güvenilmez saymaları gerektiğini söyler.

**Bu simülasyonun fazla basit kaldığı yer.** Araç *adlarına* güvenir. Herhangi bir URL'yi getiren bir "okuma" aracı, istediği adres üzerinden yine de veri sızdırabilir; bu yüzden argümanları da kısıtlayın. Ayrıca kısa ve [açıkça yazılmış talimatlar](@guide:prompts) yardımcı olur, ama bir güvenlik sınırı değildir.

**Bu ne zaman geçerli değil?** Adımlar hiç değişmiyorsa döngüye hiç ihtiyacınız yoktu. Barındırılan ajan ürünleri sınırları sizin yerinize yönetir, ama nelere dokunabildiklerini kontrol edin.

Bir ajan kurmadan ya da benimsemeden önce ücretsiz ajan tasarımı kontrol listesini (@res:agents) kullanın.

### Kaynaklar (2026-12-04'te kontrol edildi)

- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Anthropic, How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)
- [Claude docs, Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Yao et al., ReAct](https://arxiv.org/abs/2210.03629)
- [Model Context Protocol specification](https://modelcontextprotocol.io/specification)
- [OWASP GenAI, LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## Sık sorulan sorular

### Yapay zeka ajanı sohbet botuyla aynı şey mi?

Hayır. Sohbet botu cevap verir. Ajan birkaç adım atar ve harekete geçmek için araçlar kullanır. Bazı sohbet uygulamaları ajan özellikleri içerir.

### Ajanlar dosyalarım ya da e-postam için güvenli mi?

Yalnızca sizin kontrol ettiğiniz sınırlarla: en az erişim, önce salt okuma, göndermeden ya da silmeden önce onay.

### Kullanmak için kod yazmam gerekir mi?

Hazır ürünler için hayır. Kendi ajanınızı kurmak genellikle kod ya da görsel bir otomasyon aracı gerektirir.

### MCP nedir?

Model Context Protocol (Model Bağlam Protokolü), yapay zeka uygulamalarını araçlara ve veri kaynaklarına bağlamak için açık bir standarttır.
