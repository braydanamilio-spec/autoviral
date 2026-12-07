---
id: ai-interview-practice
title: Yapay zeka ile iş görüşmesi provası: bir mini proje
seo_title: Yapay Zeka ile İş Görüşmesi Provası: Mini Proje
description: Yapay zekayla mülakata hazırlanın: hikaye bankası kurun, tek soruluk deneme yapın ve yanıtlarınızı küçük bir çevrimdışı betikle denetleyin.
order: 233
category: workflows
tags: deneme mülakatı|yapay zeka mülakat provası|iş arama
tagkeys: interview-practice|mock-interview|job-search
flow: İş ilanını okuyun>Gerçek hikayeler yazın>Deneme yapın>Yanıtları denetleyin>Sesli tekrarlayın
glance: Süre=Yaklaşık bir akşam|Gerekenler=Bir iş ilanı ve 4 gerçek hikaye|Risk=Ezberlenmiş veya uydurulmuş yanıtlar
anchors: yapay zeka ile mülakat provası|yapay zeka deneme mülakatı|mülakat provası istemi|STAR yöntemi pratiği
sources: National Careers Service: the STAR method|https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method;;MIT CAPD: STAR method for behavioral interviews|https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;OpenAI Help: data controls FAQ|https://help.openai.com/en/articles/7730893-data-controls-faq
related: ai-resume-builder, prompts, hallucination, ai-privacy-checklist
level: Başlangıç
value: Kopyalanabilir bir deneme mülakatçısı istemi ve eksik STAR parçalarını, İngilizce "we" ağırlıklı yanıtları ve kanıtlayamayacağınız sayıları işaretleyen çalıştırılabilir bir çevrimdışı denetleyici.
format: mini-project
opening: generic-you-situation
date: 2027-03-03
publish_at: 2027-03-03T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Birkaç gün sonra görüşmeniz var, prova yapacak müsait kimse yok ve yanıtlarınızın yanlış sırayla çıkacağı kaygısı içinizde. **Yapay zeka ile iş görüşmesi provasını** şöyle yapabilirsiniz: ona iş ilanını verin, mülakatçı rolüne girip her seferinde tek soru sormasını isteyin, sesli yanıtlayın ve ancak ondan sonra geri bildirim isteyin. Yalnızca gerçek hikayeler kullanın. Yapay zeka bir antrenman partneridir, işe alınıp alınmayacağınızın hakimi değil.

Bu mini proje yaklaşık bir akşam sürer. Sonunda küçük bir hikaye bankanız, bir deneme mülakatının dökümü ve yazılı yanıtlarınızı denetleyen bir betiğiniz olur.

## Ne kuracaksınız

| Parça | Nedir | Ne zaman tamam |
| --- | --- | --- |
| Soru listesi | İş ilanından çıkarılan sorular | Her biri bir gereksinime bağlandığında |
| Hikaye bankası | Hayatınızdan dört gerçek örnek | Her birinde dört kısa parça olduğunda |
| Deneme oturumu | Her seferinde tek soru soran bir sohbet | Beşini sesli yanıtladığınızda |
| Denetleyici | Çevrimdışı bir Python betiği | Her uyarı giderildiğinde veya açıklandığında |

CV'niz ayrı bir iştir. Hâlâ üzerinde çalışılması gerekiyorsa önce [dürüst yapay zeka CV düzenleme](@guide:ai-resume-builder) rehberiyle bunu yapın. Burada yalnızca zaten doğru olanı anlatma alıştırması yapıyoruz.

## 1. adım: iş ilanını sorulara dönüştürün

İş ilanını şu istekle yeni bir sohbete kopyalayın:

```text
İşte bir iş ilanı. En açık biçimde istediği beş beceriyi listele.
Her biri için ilandaki sözleri alıntıla, sonra o beceriyi sınayacak
bir mülakat sorusu ver. Gereksinim uydurma.
```

Alıntıları ilanla kendiniz karşılaştırın. Model, kulağa tipik gelen ama ilanda olmayan bir gereksinim ekleyebilir; bu da bir tür [yapay zeka halüsinasyonudur](@guide:hallucination). Sade soruları da ekleyin: neden bu pozisyon, neden ayrılıyorsunuz veya boştasınız ve onlara ne sormak istersiniz.

## 2. adım: sohbetten önce bir hikaye bankası yazın

Birçok mülakat sorusu örnek ister. Yaygın bir yapı STAR'dır. [National Careers Service](https://nationalcareers.service.gov.uk/careers-advice/interview-advice/the-star-method) bunu şöyle tanımlar:

- **Durum (Situation):** karşılaştığınız bağlam.
- **Görev (Task):** neyden sorumlu olduğunuz.
- **Eylem (Action):** attığınız somut adımlar.
- **Sonuç (Result):** ne olduğu ve ne öğrendiğiniz.

Aynı sayfa, örnekleri iş tanımıyla eşleştirmeyi ve iş, ev veya gönüllülük deneyimlerinden yararlanmayı önerir. [MIT'nin kariyer ofisi](https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews) uyarlanabilir üç ila beş hikaye hazırlamayı önerir. Ayrıca yanıtın çoğunu (kaba bir ölçüt olarak yüzde 60 kadarını) kendi eylemlerinize ayırmanızı ve kendi payınız için "ben" demenizi önerir.

Her hikayeyi metin olarak değil, dört kısa not olarak yazın. Ücretli işiniz yoksa bir ders projesi, bir kulüp veya ailevi bir sorumluluk kullanın. Bir sonucun sayısı yoksa neyin değiştiğini sözle anlatın. Asla sayı uydurmayın.

## 3. adım: deneme mülakatını yapın

Bunu yeni bir sohbete yapıştırın, sonra iş ilanını ve notlarınızı ekleyin:

```text
Aşağıdaki iş ilanı için bir mülakatçı gibi davran.
Kurallar:
1. TEK soru sor, sonra dur ve yanıtımı bekle.
2. Yanıtımdan sonra zayıf bir noktayı kurcalayan tek bir takip sorusu sor.
3. Ben FEEDBACK yazana kadar övme, yeniden yazma veya puanlama.
4. Deneyimime asla olgu ekleme.
5. Beş sorudan sonra geri bildirim ver: sözlerimi alıntıla,
   neyin belirsiz olduğunu söyle ve neyin eksik olduğunu sor.
İş ilanı: [yapıştırın]
Hikaye notlarım: [adlar çıkarılmış olarak yapıştırın]
```

Bir rol ve açık, belirli talimatlar vermek [Anthropic'in istem tavsiyesini](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) izler ve bu fikir diğer asistanlara da taşınır. Herhangi bir sohbet asistanı bunu deneyebilir. Hâlâ bir seferde üç soru soruyorsa 1. kuralı yineleyin. İfadenin davranışı neden değiştirdiğini anlamak için [daha iyi istem nasıl yazılır](@guide:prompts) yazısına bakın.

Süre tutarak sesli yanıtlayın, sonra söylediklerinizi kabaca yazın veya dikte edin. Ekrandan cilalanmış bir yanıt okumak yanlış beceriyi çalıştırır. Aracınızda varsa sesli mod yardımcı olur, ama gizlilik ayarlarını ayrıca kontrol edin.

## 4. adım: yanıtlarınızı çevrimdışı denetleyin

Bir betik, bir hikayenin ikna edici olup olmadığını söyleyemez. Hiçbir yere bir şey göndermeden mekanik boşlukları yakalayabilir. Bunu `interview_check.py` olarak kaydedip `python3 interview_check.py` çalıştırın. Örnek hikaye **kodu göstermek için uydurulmuştur**. Kendinizinkiyle değiştirin. Betiğin `[a-z0-9']` kalıbı ve yalnızca İngilizce "I"/"we" sözcüklerine bakan denetimi, Türkçe harflerde sözcükleri böldüğü ve "ben"/"biz" sözcüklerini tanımadığı için Türkçe yanıtlarda süre, eylem payı ve "we" uyarılarına güvenmeyin.

```python
import re

PARTS = ("situation", "task", "action", "result")


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def check(story, facts, max_seconds=120, words_per_minute=130):
    """Return a list of things to look at. An empty list is not a pass mark."""
    flags = []
    for part in PARTS:
        if not story.get(part, "").strip():
            flags.append("missing " + part)
    text = " ".join(story.get(p, "") for p in PARTS)
    total = len(words(text))
    seconds = round(total * 60 / words_per_minute)
    if seconds > max_seconds:
        flags.append(f"too long: about {seconds} s")
    if total and len(words(story.get("action", ""))) / total < 0.4:
        flags.append("action part is thin")
    # "I'm" and "we've" count as "i" and "we", with straight or curly apostrophes
    action = [w.split("'")[0] for w in words(story.get("action", "").replace("\u2019", "'"))]
    if action.count("we") > action.count("i"):
        flags.append("more 'we' than 'I' in action")
    for number in re.findall(r"\d+(?:[.,]\d+)?", text):
        if number not in facts:
            flags.append("unconfirmed number: " + number)
    return flags


draft = {
    "situation": "Our club's sign-up sheet was on paper and names got lost before events.",
    "task": "I was asked to sort out sign-ups.",
    "action": "We made a form. We told people.",
    "result": "Complaints fell by 90 percent.",
}
revised = {
    "situation": "Our club's sign-up sheet was on paper and names got lost.",
    "task": "I had to fix sign-ups before the next event.",
    "action": ("I asked two organisers what information they needed. I built an online form, "
               "tested it with three members, removed a confusing question, and I wrote "
               "a short note explaining how to use it."),
    "result": "At the next event the organisers had one list. I learned to test before announcing.",
}
confirmed = set()  # numbers you can prove, as strings

for name, story in (("draft", draft), ("revised", revised)):
    print(name, check(story, confirmed))

assert "unconfirmed number: 90" in check(draft, confirmed)
assert "action part is thin" in check(draft, confirmed)
assert check(revised, confirmed) == []
assert check({}, set())[:4] == ["missing " + p for p in PARTS]
```

Şunu yazdırır:

```text
draft ['action part is thin', "more 'we' than 'I' in action", 'unconfirmed number: 90']
revised []
```

Dakikada 130 sözcüklük konuşma hızı ve iki dakikalık sınır bu alıştırma için varsayımlardır, standart değil. Bir kez kendinizi ölçün ve değiştirin. Yüzde 40 çizgisi MIT'nin ölçütünden bilerek daha gevşektir; bu yüzden yalnızca belirgin biçimde zayıf eylem parçalarını işaretler.

## 5. adım: işinize yarayacak geri bildirim isteyin

FEEDBACK yazın, sonra ayrıntı için üsteleyin:

```text
Yanıtlarımın her biri için: belirsiz olan bir cümleyi alıntıla,
sorunun hangi kısmını yanıtlamadığımı söyle ve yanıtı güçlendirecek
bir soru sor.
Örnek yanıt yazma.
```

Örnek yanıt yerine soru istemek, sözcüklerin sizin kalmasını sağlar. Asistan yine de yeniden yazarsa satır satır karşılaştırın ve ona vermediğiniz her iddiayı silin.

Ton veya özgüven hakkındaki yorumlara temkinli yaklaşın. Metin sohbeti sesinizi duymamıştır. Telefonunuzla kendinizi kaydedin ve hız, dolgu sözcükleri ve sönüp giden cümle sonları için bir kez dinleyin.

## 6. adım: daha zor bir biçimde tekrarlayın

Değişikliklerle ikinci bir tur yapın:

1. Notlarınızı gözünüzün önünden kaldırın.
2. Yapay zekadan soru sırasını karıştırmasını isteyin.
3. Yaptığınız bir hata hakkında bir soru isteyin.
4. Yanıtlayamayacağınız bir soru isteyin ve bunu dürüstçe söyleme alıştırması yapın.
5. Pozisyonla ilgili kendi iki sorunuzu sorarak bitirin.

"Bilmiyorum" için sade bir kalıp iş görür: neyi bilmediğinizi, ona yakın olan neyi bildiğinizi ve nasıl öğreneceğinizi söyleyin.

## Gizliliğinizi koruyun

Yapıştırmadan önce adresinizi, telefon numaranızı, kimlik numaralarınızı ve başkalarının adlarını çıkarın. Şimdiki veya eski işvereninizin gizli sayacağı her şeyi dışarıda bırakın. ChatGPT'de [OpenAI'nin veri kontrolleri sayfası](https://help.openai.com/en/articles/7730893-data-controls-faq), yeni sohbetlerin eğitim için kullanılmasını durduran bir ayarı ve geçici sohbet seçeneğini anlatır. Diğer araçlar farklıdır, her birini kontrol edin. [Gizlilik ayarları kontrol listesi](@guide:ai-privacy-checklist) ve [güvenli yapay zeka kullanımı kontrol listesi](@res:safety) geri kalanını kapsar.

## Derine inin

**Kuşkucu bir mülakatçı isteyin.** Dostça davranan bir model muğlak yanıtları kabul edebilir. Bir eylem belirsiz olduğunda "tam olarak ne yaptınız?" diye sormasını söyleyin.

**İki oturumu karşılaştırın.** Aynı beş soruyu bir gün arayla kullanın. Hangi takip sorularının sizi hâlâ yakaladığını yazın.

**Mülakatın dilinde çalışın.** İkinci bir dilde olacaksa o dilde yanıtlayın ve düzeltmeleri tur sırasında değil, turdan sonra isteyin.

**Sınırları bilin.** Yapay zeka bu işverenin puanlamasını bilmez ve bir şirket hakkında söylediği kamuya açık bilgiler eski veya yanlış olabilir. Şirketin kendi sayfalarından doğrulayın. Bir arkadaş, mentor veya kariyer danışmanı, sohbetin fark edemeyeceği şeyleri fark edebilir.

## Önemli çıkarımlar

- Önce gerçek hikayeler yazın, sonra yapay zekanın onları sorgulamasına izin verin.
- Her seferinde tek soru, sesli yanıt, geri bildirim sonra.
- Kanıtlayamayacağınız sayıları çıkarın.
- Yanıtlarınız ezber gibi duyulmaya başlamadan önce durun.

Deneme bir beceri açığı ortaya çıkardıysa [30 günlük öğrenme yol haritasıyla](@guide:ai-learning-roadmap) planlayın. Yeniden kullanılabilir daha fazla istem kalıbı için [istem şablonu kopya kağıdına](@res:prompts) bakın.

## Sık sorulan sorular

### Yapay zeka mülakatı geçip geçmeyeceğimi söyleyebilir mi?

Hayır. Diğer adayları ve işverenin nasıl karar verdiğini bilmez. Onu belirsiz yanıtları bulmak için kullanın.

### Yapay zeka ile prova yapmak hile mi?

Önceden prova yapmak hazırlıktır. Canlı görüşme sırasında gizli yardım kullanmak farklıdır; işverenin kurallarına uyun.

### En iyi yanıtı ezberlemeli miyim?

Hayır. National Careers Service doğal konuşmayı, MIT ise ezber metinlerden kaçınmayı önerir. Cümleleri değil, ana noktaları aklınızda tutun.

### Çok az iş deneyimim varsa ne yapmalıyım?

Eğitimden, gönüllülükten veya evden gerçek örnekler kullanın ve nereden geldiklerini açıkça söyleyin.
