---
id: agent-cost
title: Yapay zeka ajanı maliyeti: neden büyür, nasıl tahmin edilir
description: 2026-12-06 tarihli Claude API fiyatlarıyla bir ajan çalıştırmasını adım sayısına göre fiyatlayan formül ve Python betiği; istem önbelleği açık ve kapalı.
order: 202
category: agents-tools
tags: yapay zeka ajanı|API maliyeti|istem önbelleği
tagkeys: ai-agent|cost|prompt-caching
flow: Sabit token'ları sayın>Adım başına token'ları sayın>Adım sayısını seçin>Önbellekli ve önbelleksiz fiyatlayın>Sınır koyun
glance: Kök neden=geçmiş her adımda yeniden gönderilir|20 adım=595.000 girdi token'ı (varsayım)|İlk çözüm=adım sayısını sınırlamak
anchors: yapay zeka ajanı maliyeti|yapay zeka ajanı çalıştırma maliyeti|Claude API maliyet hesaplayıcı|istem önbelleği tasarrufu
sources: Claude API pricing|https://platform.claude.com/docs/en/about-claude/pricing;;Claude: prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;Claude: tool use overview|https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview;;Claude: token counting|https://platform.claude.com/docs/en/build-with-claude/token-counting
related: agents, caching, claude-api-errors-and-cost, context, tokens
level: Orta düzey
value: Adım sayısına göre çalıştırılabilir maliyet modeli, üç Claude modeli için önbellekli ve önbelleksiz tablo ve etkisine göre sıralanmış önlemler.
format: experiment
opening: number-from-a-source
date: 2026-12-08
publish_at: 2026-12-08T06:00
verified: 2026-12-06
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Claude Sonnet 5.5, milyon girdi token'ı başına 2 dolar, milyon çıktı token'ı başına 10 dolar tutuyor ([fiyat sayfası](https://platform.claude.com/docs/en/about-claude/pricing), 2026-12-06'da kontrol edildi). Ucuz görünüyor. Oysa aşağıdaki varsayımlarla 20 adımlık bir ajan çalıştırması **595.000 girdi token'ı** okuyor ve önbelleksiz yaklaşık **1,29 dolar**, önbellekli **0,29 dolar** tutuyor. Günde yüz çalıştırmada fark yaklaşık 100 dolar oluyor.

Bu, gerçek bir fatura değil, belirtilen varsayımlara dayanan bir hesap. Kendi sayılarınızı koyabilmeniz için formül aşağıda. Hızlı bir form için [ajan maliyeti tahmin aracını](/tr/apps/agent-cost-estimator/) kullanın.

## Fatura neden adım sayısından hızlı büyür?

API sizin yerinize hatırlamaz. Her adımda bir [ajan](@guide:agents) sistem talimatlarını, araç tanımlarını ve önceki tüm araç çağrılarıyla sonuçlarını yeniden gönderir. 20. adım, önceki 19 adımdaki her şeyin bedelini öder.

`S` sabit kısım, `H` her adımın geçmişe eklediği miktar, `n` ise adım sayısı olsun. Toplam girdi token'ı:

```text
n × S + H × n × (n − 1) / 2
```

İkinci terim kareyle büyür. `S` = 6.000 ve `H` = 2.500 iken 5 adım 55.000, 20 adım 595.000, 40 adım 2.190.000 token okur. Adımları 20'den 40'a çıkarmak girdiyi yaklaşık 3,7 katına çıkarır.

## Varsayımlar

| Ayar | Değer | Gerçek sayınızı nereden alırsınız |
| --- | --- | --- |
| Sistem istemi ve araçlar | 6.000 token | Göndermeden önce [token sayımı](https://platform.claude.com/docs/en/build-with-claude/token-counting) |
| Adım başına araç sonucu | 2.000 token | Token sayımı ya da adımlar arası toplam girdi artışından önceki çıktıyı çıkarmak |
| Adım başına çıktı | 500 token | `usage` alanı |
| Önbellek | 5 dakikalık yazma, her adım 5 dakika içinde | `usage` içindeki önbellek okuma ve yazma alanları |

Araç tanımları da girdi token'ıdır. Fiyat sayfası ayrıca API'nin eklediği bir araç kullanımı sistem istemini de listeliyor; örneğin Sonnet 5.5'te `auto` ile 286 token. Onu 6.000'in içinde sayıyoruz.

## Burada kullanılan fiyatlar

2026-12-06 tarihli [Anthropic fiyat sayfasına](https://platform.claude.com/docs/en/about-claude/pricing) göre milyon token başına USD:

| Model | Girdi | 5 dakikalık önbellek yazma | Önbellek okuma | Çıktı |
| --- | --- | --- | --- | --- |
| Claude Haiku 5.5 (100.000 token'a kadar istemler) | 0,10 | 0,125 | 0,01 | 0,50 |
| Claude Sonnet 5.5 | 2 | 2,50 | 0,10 | 10 |
| Claude Opus 5.5 | 4 | 5 | 0,20 | 20 |

Fiyat sayfasına göre önbellek okuma, Sonnet 5.5 ve Opus 5.5'te girdi fiyatının 0,05 katı, Haiku 5.5'te 0,1 katıdır. Haiku 5.5'te 100.000 token'ı aşan istemler için daha yüksek bir kademe var (girdi 0,50 dolar, çıktı 2,50 dolar). Uzun bir ajan çalıştırması bu sınırı kolayca geçebilir.

## Sayıları çalıştırın

`agent_cost.py` olarak kaydedin, `SYSTEM`, `PER_STEP`, `OUT` değerlerini ve `(5, 20, 40)` döngüsündeki adım sayılarını düzenleyin, sonra `python3 agent_cost.py` çalıştırın.

```python
PRICES = {  # USD per 1M tokens: input, 5-minute cache write, cache read, output
    "Claude Haiku 5.5": (0.10, 0.125, 0.01, 0.50),
    "Claude Sonnet 5.5": (2.00, 2.50, 0.10, 10.00),
    "Claude Opus 5.5": (4.00, 5.00, 0.20, 20.00),
}

SYSTEM, PER_STEP, OUT = 6000, 2000, 500

def run(model, steps, system=SYSTEM, per_step=PER_STEP, out=OUT, cache=False):
    price_in, price_write, price_read, price_out = PRICES[model]
    total = tokens_in = 0
    history = 0
    for step in range(steps):
        prompt = system + history
        tokens_in += prompt
        if not cache:
            total += prompt * price_in
        else:
            new = prompt if step == 0 else per_step + out
            total += new * price_write + (prompt - new) * price_read
        total += out * price_out
        history += out + per_step
    return total / 1_000_000, tokens_in

for model in PRICES:
    for steps in (5, 20, 40):
        plain, tokens = run(model, steps)
        cached, _ = run(model, steps, cache=True)
        if model == "Claude Haiku 5.5" and SYSTEM + (steps - 1) * (PER_STEP + OUT) > 100_000:
            print(f"{model:18} {steps:2} steps: prompt passes 100k tokens, higher Haiku tier applies")
            continue
        print(f"{model:18} {steps:2} steps: {tokens:>9,} input tokens  no cache ${plain:.4f}  cache ${cached:.4f}")
```

Bizim çıktımız, çalıştırma başına USD:

| Model | 5 adım | 20 adım | 40 adım |
| --- | --- | --- | --- |
| Haiku 5.5, önbelleksiz / önbellekli | 0,0067 / 0,0036 | 0,0645 / 0,0171 | 100.000 token üstü, başka kademe |
| Sonnet 5.5, önbelleksiz / önbellekli | 0,135 / 0,069 | 1,290 / 0,288 | 4,580 / 0,667 |
| Opus 5.5, önbelleksiz / önbellekli | 0,270 / 0,138 | 2,580 / 0,576 | 9,160 / 1,335 |

Sonnet 5.5'te 40 adımda önbellek neredeyse 7 kat ucuz. 5 adımda yalnızca yaklaşık 2 kat, çünkü geri okunacak az şey var.

## Önlemler, sırasıyla

1. **Adım sayısını sınırlayın.** Döngünüze `max_steps` koyun. Takılan ajanı durdurur.
2. **[İstem önbelleğini](@guide:caching) açın.** İstemin başını değiştirmeyin: talimatların tepesindeki bir zaman damgası bile onu bozmaya yeter. En kısa uzunluk ve ömür için [belgelere](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) bakın.
3. **Araç sonuçlarını kırpın.** Dosyanın tamamını değil, ilgili 20 satırı döndürün. `H` kareli terimin içinde.
4. [Bağlam penceresi](@guide:context) dolunca **eski geçmişi özetleyin** ve önbelleğin sonrasında yeniden yazılacağını kabul edin.
5. **Modeli göreve göre seçin.** Sınıflandırma ya da bilgi çıkarma, kaliteyi ölçtükten sonra daha ucuz bir modele verilebilir. Bkz. [yapay zeka modeli seçimi](@guide:choosing-an-ai-model).

3. önlemin formülle hızlı kontrolü: 20 adımda araç sonuçlarını 2.000'den 500 token'a indirmek girdiyi 595.000'den 310.000'e düşürür, neredeyse yarıya.

## Güvenmeden önce ölçün

Her API yanıtında bir `usage` alanı vardır. Her çalıştırma için adım sayısını, girdi token'larını, önbellek yazmalarını, önbellek okumalarını ve çıktı token'larını kaydedin. İkinci adımdan itibaren önbellek okumaları sıfırsa önbellek çalışmıyor demektir.

20 ila 50 gerçek çalıştırmadan sonra tahmini günlüklerinizle karşılaştırın. Dağılım ortalamadan daha önemlidir: 60 adımlık birkaç çalıştırma faturanın büyük kısmını oluşturabilir.

## Derine inin

Model bazı şeyleri dışarıda bırakıyor: 1 saatlik önbellek yazmaları daha pahalıdır, sunucu tarafı araçlar ücret ekler (fiyat sayfası web aramasını 1.000 arama başına 10 dolar artı token olarak listeliyor), hatalardan sonraki yeniden denemeler ve [düşünme token'ları](https://platform.claude.com/docs/en/build-with-claude/thinking). Bunlar bu üç modelde varsayılan olarak açıktır ve çıktı olarak faturalanır (adım başına 500 çıktı token'ı bunları da içermelidir). Adımlar arası boşluk önbellek ömrünü aşarsa yazma bedelini yeniden ödersiniz.

İlgili okumalar: [token nedir](@guide:tokens), [ajana ihtiyacınız var mı](@guide:agents) ve [istem önbelleği hesaplayıcı](/tr/apps/prompt-caching-calculator/).

## Sık sorulan sorular

### Abonelik uygulamasındaki ajanlar da aynı şekilde mi ücretlenir?

Hayır. Bu yazı token başına ödenen API'yi fiyatlıyor. Abonelik planlarının kendi sınırları ve kuralları vardır.

### Hangisi daha önemli, girdi mi çıktı mı?

Yukarıdaki modellerde çıktı token başına 5 kat pahalı, ama çok adımlı bir ajan çok şey okur. Önbelleksiz 20 adımlık Sonnet çalıştırmasında girdi 1,19 dolar, çıktı 0,10 dolar.

### Önbellek yanıtları kötüleştirir mi?

Önbellek, işlenmiş istem metnini yeniden kullanır ve gönderdiğiniz şeyi değiştirmez. İş, ön eki birebir aynı tutmaktır.

### Sürpriz faturadan nasıl kaçınırım?

Kodda adım ve token sınırı koyun, API konsolunda harcama limiti belirleyin ve bir çalıştırma seçtiğiniz eşiği aşınca uyarı alın.
