---
title: Dükkan İçin İnsana Devreden Basit Bir SSS Sohbet Botu
seo_title: SSS Sohbet Botu: Dükkanınız İçin Basit Bir Bot
description: Dükkan veya web sitesi için sade Python ile basit bir SSS sohbet botu kurun: onaylı yanıtlar, insana net devir, testler ve dürüstçe anlatılan sınırlar.
tags: sohbet botu|küçük işletme|Python
tagkeys: chatbot|small-business|python
flow: Soruları toplayın>Devri belirleyin>Kodu çalıştırın>Bozmayı deneyin>Yayımlayın
glance: Gereken=Python standart kütüphanesi|Yanıtlar=yalnızca onaylı metin|Emin değilse=sorun veya devredin
anchors: SSS sohbet botu|web sitesi için basit sohbet botu|küçük dükkan için müşteri hizmetleri botu|sohbet botu insana devir
level: Başlangıç
value: Beraberlik ve devir durumlarını da içeren testli, çalıştırılabilir bir eşleştirici ve anahtar sözcük eşleştirmenin nerede başarısız olduğunun dürüst anlatımı.
order: 241
category: workflows
sources: Python: unicodedata|https://docs.python.org/3/library/unicodedata.html;;EU AI Act Service Desk: Article 50|https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50;;Claude: reduce hallucinations|https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations;;OWASP: LLM01 Prompt Injection|https://genai.owasp.org/llmrisk/llm01-prompt-injection/
related: ai-for-small-business, hallucination, clean-csv, ai-music-rights, llm-eval, prompt-injection
format: mini-project
opening: situation
date: 2027-03-16
publish_at: 2027-03-16T06:00
verified: 2026-12-05
code_test: run
id: faq-chatbot
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Bir müşteri gece yazıp kargo yapıp yapmadığınızı soruyor ve sabaha kadar kimse yanıt vermiyor. Küçük bir dükkan için bunu basit bir **SSS sohbet botu** karşılayabilir: kısa bir onaylı yanıt listesi tutar, soruyu bunlardan biriyle eşleştirir ve geri kalan her şeyi bir insana devreder. Dil modeline ihtiyaç duymaz ve yalnızca sizin yazdığınız metni tekrarladığı için bir iade politikası uyduramaz.

Aşağıda sade Python ile bir tane kuruyor, test ediyor ve müşterilerin önüne nasıl koyacağınıza karar veriyorsunuz.

## Bot türünü seçin

| Tür | Nasıl yanıtlar | Ana risk |
| --- | --- | --- |
| Menü düğmeleri | Müşteri bir seçeneğe dokunur | Serbest metni işleyemez |
| Anahtar sözcük eşleştirici (bu proje) | En yakın onaylı yanıtı bulur | Alışılmadık ifadeleri yanlış okur |
| Belgeleriniz üzerinde dil modeli | Yeni bir cümle yazar | Doğru olmayan şeyler söyleyebilir |

Sık sorularınızı karşılayan en basit olanla başlayın. Sonradan model ekleyecekseniz önce [yapay zekanın neden uydurduğunu](@guide:hallucination) okuyun.

## 1. adım: gerçek soruları toplayın

Kullanmanıza izin verilen mesajlara bakıp gruplayın. Adları, telefon numaralarını ve adresleri silin. Çalışma saatleri, teslimat, iade ve ödeme tipik gruplardır, ama kendi müşterilerinizin sorduklarını kullanın.

Her grup için dükkan sahibinin onayladığı tek bir yanıt yazın. Kısa tutun ve bilgileri içine koyun. Stok veya sipariş durumu gibi sık değişen şeyler sabit yanıt olmamalıdır.

## 2. adım: neyin insana gideceğine karar verin

Bu listeyi koddan önce yazın:

- para anlaşmazlıkları ve geri ödemeler;
- hasarlı veya kayıp ürünler;
- öfke veya şikâyetler;
- sağlık, güvenlik veya hukukla ilgili her şey;
- insanla görüşmek isteyen müşteri;
- botun net biçimde eşleştiremediği her soru.

Devir mutlaka birine ulaşmalı. Yanıtın ne zaman beklenebileceğini söyleyin ve kuyruğu kontrol edin.

## 3. adım: kodu çalıştırın

Bunu `faq_bot.py` olarak kaydedip `python3 faq_bot.py` komutunu çalıştırın. Yalnızca standart kütüphaneyi kullanır. Dükkan ve politikaları uydurmadır.

Not: Koddaki sözcük ayırıcı yalnızca a-z harflerini ve 0-9 rakamlarını tanır; örneğin "ı" harfi bir sözcüğü ikiye böler. Bu yüzden örnek verileri İngilizce bırakın ya da Türkçe veri kullanacaksanız ayırıcıyı buna göre uyarlayın.

```python
import re
import unicodedata

# Made-up shop data. Replace with your real, approved answers.
FAQ = {
    "hours": ("opening hours open close time",
              "We are open 9:00 to 18:00, Monday to Saturday."),
    "shipping": ("shipping delivery ship long arrive parcel",
                 "Delivery usually takes 2 to 4 working days."),
    "returns": ("return exchange send back size wrong",
                "You can return unused items within 14 days with the receipt."),
    "payment": ("pay payment card cash transfer",
                "We accept bank transfer, card and cash on delivery."),
}
HUMAN = {"refund", "complaint", "broken", "damaged", "angry", "human", "staff"}
HANDOFF = "I will pass this to our staff. Please leave your order number."
UNSURE = "I am not sure I understood. Ask about hours, delivery, returns or payment, or type 'staff'."


def words(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return set(re.findall(r"[a-z0-9]+", text))


def reply(message):
    asked = words(message)
    if asked & HUMAN:
        return "handoff", HANDOFF
    scores = {key: len(asked & words(keys)) for key, (keys, _) in FAQ.items()}
    best = max(scores.values())
    winners = [key for key, score in scores.items() if score == best]
    if best == 0 or len(winners) > 1:
        return "unsure", UNSURE
    return winners[0], FAQ[winners[0]][1]


TESTS = [
    ("What time do you open?", "hours"),
    ("How long does delivery take?", "shipping"),
    ("Can I exchange the wrong size?", "returns"),
    ("Can I pay by card?", "payment"),
    ("My parcel arrived broken", "handoff"),
    ("I want a refund", "handoff"),
    ("Do you sell gift wrapping?", "unsure"),
    ("Can I pay for shipping?", "unsure"),
]

for message, expected in TESTS:
    intent, text = reply(message)
    assert intent == expected, (message, intent, expected)
    print(f"{message!r} -> {intent}")
print("all", len(TESTS), "tests passed")
```

`words` işlevi mesajı küçük harfe çevirir ve Python'un [`unicodedata`](https://docs.python.org/3/library/unicodedata.html) modülüyle aksan işaretlerini kaldırır. `reply` önce devir sözcüklerine bakar. Yoksa ortak anahtar sözcükleri sayar ve yalnızca tek bir konu öne geçtiğinde yanıt verir. Beraberlik veya sıfır eşleşme "unsure" (emin değil) sonucunu verir. Bu betikte "unsure" yalnızca bir mesaj gönderir; gerçek sürümünüz o konuşmayı personel kuyruğuna da eklemelidir. Devir sözcükleri birebir eşleşir: siz ekleyene kadar "refunds", "refund" ile eşleşmez.

## 4. adım: bilerek bozmaya çalışın

Sekiz test yalnızca bu sekiz mesajın beklendiği gibi davrandığını gösterir. Botun gerçek müşterilerle ne sıklıkta doğru yanıt verdiği hakkında hiçbir şey söylemez. Yazım hataları, tek mesajda iki soru, argo ve "I do not want to return it" (iade etmek istemiyorum) gibi olumsuzlamalar deneyin. Sözcük saymak anlamı yok saydığı için sonuncusu yine iade yanıtını alır.

Her ıskayı bulduğunuzda mesajı `TESTS` listesine ekleyin, sonra tüm testler yeniden geçene kadar anahtar sözcükleri değiştirin. Bu, [küçük bir değerlendirme setindeki](@guide:llm-eval) alışkanlığın aynısıdır. Eşleşmeyen mesajları düzenli inceleyin: hangi yanıtların eksik olduğunu gösterirler.

"the" veya "you" gibi çok yaygın sözcükleri anahtar sözcük olarak eklemekten kaçının. Yanlış konunun puanını yükseltirler.

## 5. adım: müşterilerin önüne koyun

Betiğin sohbet penceresi yoktur. Yaygın yollar, müşterilerin size zaten yazdığı platformun otomatik yanıt özellikleri, bir sohbet bileşeni hizmeti veya `reply` işlevini çağıran kendi küçük web servisinizdir. Bir şey bağlamadan önce platformunuzun neye izin verdiğini ve kurallarını kontrol edin. Kendiniz bağlayacaksanız sırada [API'nin ne olduğu](@guide:what-is-api) ve [webhook doğrulama](@guide:webhook) var.

Hangi yolu seçerseniz seçin:

- en başta bunun otomatik bir asistan olduğunu söyleyin;
- bir insana ulaşmanın görünür bir yolunu sunun;
- sohbette parola, kart numarası veya kimlik belgesi istemeyin;
- yalnızca gereken mesajları saklayın ve kimlerin okuyabileceğini sınırlayın.

Bildirim konusunda [AB Yapay Zeka Yasası'nın 50. maddesi](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50), sağlayıcıların insanlarla doğrudan etkileşen yapay zeka sistemlerini, durum açıkça belli değilse, insanlar bir yapay zeka sistemiyle karşı karşıya olduklarını bilecek şekilde tasarlaması gerektiğini söyler. Kural tabanlı bir eşleştiricinin yapay zeka sistemi sayılıp sayılmayacağı ve satış yaptığınız yerde hangi kuralların geçerli olduğu bu rehberin yanıtlamadığı sorulardır. Yine de müşterilere bunun otomatik olduğunu söylemek mantıklı bir varsayılandır ve bu hukuki danışmanlık değildir.

## Sonradan dil modeli eklerseniz

Model farklı ifadeleri daha iyi karşılar ama yeni hata biçimleri getirir. Anthropic'in [halüsinasyonları azaltma](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) rehberi, modele bilmediğini söylemesine açıkça izin vermeyi önerir. OWASP, girdinin modelin davranışını istenmeyen biçimde değiştirdiği [prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) riskini anlatır ve kusursuz bir önlemin var olup olmadığının belirsiz olduğunu söyler. Önlemleri arasında modelin yetkilerini sınırlamak ve yüksek riskli eylemler için insan onayı istemek vardır.

Temkinli bir tasarım, onaylı yanıtlarınızı tek kaynak olarak tutar, modelin serbestçe yazmak yerine aralarından seçmesine izin verir ve asla geri ödeme yapmasına veya sipariş değiştirmesine izin vermez. Daha fazlası için [prompt injection'ı sınırlama](@guide:prompt-injection) yazısına bakın.

## Derine inin

Tam sözcükler yerine anlama göre eşleştirme [embedding'lerle](@guide:embeddings) mümkündür. Daha uzun belgelerden yanıt vermek ise [adım adım RAG kurulumu](@guide:rag-hands-on-tutorial) konusuna götürür. İkisinden de önce basit sürümün gerçekten yetersiz kaldığını kontrol edin: eşleşmeyen mesaj günlüğü bunu söyler. Yapay zekanın bir dükkana yardım edebileceği başka alanlar için [küçük işletmeler için yapay zeka](@guide:ai-for-small-business) yazısına bakın.

## Doğru kalmasını sağlayın

Yanıtların sorumluluğunu bir kişiye verin. Bir fiyat kuralı, kargo firması veya tatil takvimi değiştiğinde botu aynı gün güncelleyip testleri yeniden çalıştırın. Yanlış bir otomatik yanıt, gecikmiş bir yanıttan daha pahalıya patlayabilir. Botu kapatmanın kolay bir yolunu hazır tutun.

## Sık sorulan sorular

### Bir yapay zeka modeli için ödeme yapmam gerekir mi?

Bu sürüm için hayır. Eşleştirici model veya ağ olmadan çalışır. Barındırma ve sohbet platformlarının kendi koşulları vardır.

### Sipariş durumunu kontrol edebilir mi?

Bu haliyle hayır. Bunun için sipariş sisteminize bağlantı ve soranın kim olduğunu doğrulama yolu gerekir; başlangıçta bir insana devredin.

### Kaç yanıtla başlamalı?

Yalnızca sık aldığınız ve her seferinde aynı şekilde yanıtlayabildiğiniz sorular. Kısa ve doğru bir listeyi sürdürmek daha kolaydır.

### İki konu eşleşirse ne olur?

Kod emin olmadığını söyler ve konuları listeler. İki yanıt arasında tahmin yürütmek yeniden sormaktan kötüdür.
