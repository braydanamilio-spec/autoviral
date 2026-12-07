---
id: ai-meeting-notes
title: Yapay Zeka Toplantı Notları: Tembel İstemin İncelemesi
description: Yapay zeka toplantı notları neden yanlış karar üretir? Örnek bir transkripti satır satır inceleyip kanıt alıntılı daha güvenilir bir istem kuruyoruz.
date: 2026-12-26
publish_at: 2026-12-26T06:00
order: 105
category: workflows
tags: toplantı notları|verimlilik|ücretsiz araçlar
tagkeys: meeting-notes|productivity|free-tools
flow: Toplantıyı kaydet>Transkript al>Yapay zekaya işlet>Kararları doğrula>Paylaş
glance: Çıktı=Karar, sorumlu, tarih|Risk=Yanlış atama ve eksik bağlam|Kural=Önce katılımcılardan izin al
anchors: yapay zeka ile toplantı notları|toplantı notu alma|yapay zeka toplantı özeti|toplantı notları|toplantı özeti
sources: Google Meet notları yardım sayfası|https://support.google.com/meet/answer/14754931;;Teams'te Copilot ile toplantılara yetişme|https://support.microsoft.com/en-us/copilot-teams;;OpenAI veri denetimleri SSS|https://help.openai.com/en/articles/7730893-data-controls-faq;;Kişisel Verileri Koruma Kurumu|https://www.kvkk.gov.tr/
related: safety, prompts, prompt-templates-for-work, free-workflow, hallucination
level: Başlangıç
verified: 2026-12-02
value: Doğrulama için zorunlu transkript alıntıları içeren, parçalara bölünmüş iki aşamalı bir çıkarma istemi ve Google Meet'in not alma özelliğinin Türkçeyi desteklenen diller arasında saymadığına dair Türkçeye özgü bir kontrol (2026-12-02'de kontrol edildi).
format: teardown
opening: mistake
---

Yapay zeka toplantı notlarında en sık yapılan hata, aynı zamanda en ucuz olanı: transkripti yapıştırmak, "bunu özetle" yazmak ve sonucu okumadan iletmek. Özet kendinden emin göründüğü için kimse kontrol etmez ve "bir ara fiyat sayfasına bakmamız lazım" gibi bir çekimser cümle sessizce "kararlaştırıldı" olur. Bu rehber gerçekçi bir örneği satır satır ayırıp neyin ters gittiğini ve daha iyi bir istemin bunu nasıl düzelttiğini gösteriyor.

Aşağıda "örnek" diye etiketlenen her şeyi öğretmek için biz kurguladık. Gerçek bir aracın çıktısı değildir ve gerçek araçlar farklı ifadeler kullanır; kişi adları da kurgudur.

## Kayıt ve özet birbirine nasıl bağlanır?

Çoğu kurulum iki aşamalıdır. **Kayıt**, konuşmayı metne çevirir: görüntülü görüşme aracının transkripti, yüklenen bir ses kaydı ya da yerleşik not özelliği. **Özet** ise bu metni okuyan bir dil modelidir. Birinci aşamadaki hatalar doğrudan ikinci aşamaya geçer.

Bazı ürünler ikisini de toplantı uygulamasının içinde yapar. Google'ın [Meet yardım sayfasına](https://support.google.com/meet/answer/14754931) göre "Benim için not al" özelliği uygun bir Google Workspace sürümü veya Google yapay zeka planı gerektiriyor, yönetici tarafından kapatılabiliyor, katılımcı onayı istenebiliyor ve özetler eksik ya da hatalı olabiliyor. Microsoft tarafında Teams'te Copilot ile toplantılara yetişme özellikleri için [Microsoft destek sayfasına](https://support.microsoft.com/en-us/copilot-teams) bakın. Daha hafif yol, paylaşma iznine sahip olduğunuz bir transkripti genel bir asistana yapıştırmaktır; seçim için [ücretsiz yapay zeka iş akışı rehberimiz](@guide:free-workflow) yardımcı olur.

## İncelenecek parça: bir transkript ve tembel bir istem

Örnek transkript parçası (uydurma):

```text
[00:12:40] Ayşe:  Lansman için cuma olabilir, QA biterse.
[00:12:52] Burak: QA büyük ölçüde bitti. Onu ben alıyorum.
[00:13:05] Ayşe:  Güzel. Bir de fiyat sayfasına bir ara bakmamız lazım herhalde.
[00:13:20] Can:    Burak mı, hangi Burak? Davette iki Burak var.
[00:13:28] Ayşe:  QA'daki Burak. Tamam. Fiyatı haftaya konuşalım.
```

Örnek tembel istem ve üretmeye eğilimli olduğu çıktı:

```text
İSTEM:  Bu toplantıyı özetle.

ÇIKTI (örnek):
Ekip cuma günü lansman yapmaya karar verdi. Burak QA'yı bitirecek. Fiyat sayfası gözden geçirilecek.
```

## Satır satır inceleme

| Çıktı satırı | Transkriptte gerçekte ne var | Sorun |
| --- | --- | --- |
| "Ekip cuma günü lansman yapmaya karar verdi." | "Cuma olabilir, QA biterse." | Koşullu bir ihtimal karara dönüştü. |
| "Burak QA'yı bitirecek." | "Onu ben alıyorum"; davette iki Burak var. | Sorumlu belirsiz; "onu" hiç tanımlanmadı. |
| "Fiyat sayfası gözden geçirilecek." | "Bir ara bakmamız lazım herhalde." | Belirsiz bir dilek taahhüde döndü. Sorumlu yok, tarih yok. |
| (eksik) | "Fiyatı haftaya konuşalım." | Gerçek bir takip maddesi düştü. |

Her satırdaki örüntü aynı: model belirsizliği kesinliğe düzleştiriyor. Bu tek bir ürünün hatası değil; özet, siz yasaklamadıkça böyle davranır. [Halüsinasyon rehberimizde](@guide:hallucination) anlattığımız sorun ailesinin parçası.

## Yeniden yazım: yapı, "belirtilmedi" ve kanıt

Çözüm; bölümleri adlandıran, eksik bilgiyle ne yapılacağını söyleyen ve kanıt isteyen bir istemdir. Bunu transkriptin önüne yapıştırın:

```text
Aşağıdaki transkriptten yalnızca şu biçimde geçerli bir JSON döndür:
{
  "ozet": "en fazla üç cümle",
  "kararlar": [{"metin": "", "karar_veren": "belirtilmedi", "kanit_alinti": ""}],
  "gorevler": [{"sorumlu": "belirtilmedi", "gorev": "", "tarih": "belirtilmedi", "kanit_alinti": ""}],
  "acik_sorular": [""]
}
Kurallar: yalnızca transkriptteki bilgiyi kullan. Her karar ve görev için transkriptten
birebir bir alıntı ver. Alıntı yoksa maddeyi hiç ekleme.
```

Her parçanın size kazandırdığı şey:

- `"karar_veren": "belirtilmedi"` modelin sorumlu tahmin etmesini engeller.
- `kanit_alinti` kontrolü aramaya çevirir: alıntıyı transkriptte bulup o kişinin gerçekten söylediğini doğrularsınız.
- "Maddeyi hiç ekleme" dolgu üretimini önler.
- `acik_sorular`, "hangi Burak?" ve fiyat takibinin yeridir.

Düzeltilmiş çıktı örneği (uydurma):

```json
{"kararlar": [],
 "gorevler": [{"sorumlu": "Burak (QA, teyit edin)", "gorev": "QA'yı bitir", "tarih": "belirtilmedi",
               "kanit_alinti": "QA büyük ölçüde bitti. Onu ben alıyorum."}],
 "acik_sorular": ["QA kayarsa lansman yine cuma mı?", "Fiyat sayfası: kimde, ne zamana kadar?"]}
```

Karar listesinin boş olduğuna dikkat edin. Bu parça için doğru cevap budur; çünkü henüz kimse bir şeye karar vermedi. [OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering) ve [Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) istem rehberleri burada kullanılan ilkeler üzerinde uzlaşıyor: net talimat, yapılandırılmış çıktı ve örnek. Daha fazla kalıp için [istem yazma rehberimize](@guide:prompts) bakın.

## Toplantıdan önce ve sonra

İnceleme, istem kalitesinin işin yalnızca yarısı olduğunu gösteriyor. Öbür yarısı görüşmenin çevresinde olur.

1. **Önce:** katılımcılara notların ya da transkriptin yapay zekayla oluşturulacağını söyleyin, itiraz eden olup olmadığını sorun ve hassas bir bölümü kayıt dışı bırakmayı önerin. Kurallar ülkeye ve işyerine göre değişir; kurumunuzun politikasına uyun, emin değilseniz hukuk ya da insan kaynaklarına sorun. Türkiye'de kişisel veri yükümlülükleri için [Kişisel Verileri Koruma Kurumu](https://www.kvkk.gov.tr/) sayfaları bir kaynaktır; bu yazı hukuki tavsiye değildir. Genel alışkanlıklar için [güvenli kullanım rehberimize](@guide:safety) göz atın.
2. **Sırasında:** kararları ve sorumluları tam adla sesli söyleyin: "Karar: cuma yayına çıkıyoruz. Sorumlu: QA'daki Burak." En ucuz doğruluk hilesi budur.
3. **Sonra:** şablonu çalıştırın, çıktıyı kendi notlarınızla karşılaştırın, belirsiz her şeyi ilgili kişiye teyit ettirin ve bir gün içinde gönderin.

## Daha derine: Türkçe ve uzun transkript için sağlamlaştırma

**Önce dil kontrolü.** Google Meet'in yardım sayfasına göre (2026-12-02'de kontrol edildi) "Benim için not al" özelliğinin desteklediği konuşma dilleri arasında Türkçe yok; liste İngilizce, Fransızca, Almanca, İtalyanca, Japonca, Korece, Portekizce ve İspanyolca ile sınırlı ve toplantı başına tek dil destekleniyor. Türkçe toplantılarda bu yüzden kaydı ve transkripti başka bir araçla almak ya da kendi transkriptinizi işletmek gerekebilir. Liste değişebilir; önce kısa bir deneme yapın.

**Uzun transkript için iki aşamalı yöntem.** Modelin bir seferde işleyebileceği metin sınırlıdır ve uzun metinde ayrıntı kaybolur; nedenini [bağlam penceresi rehberimiz](@guide:context) anlatıyor. Transkripti 15-20 dakikalık bölümlere ayırın ve her bölüme şunu verin (köşeli parantezler sizin):

```
Aşağıdaki toplantı bölümünden yalnızca şunları çıkar:
KARAR: [metinde açıkça verilen kararlar]
GÖREV: ne | kim | ne zamana kadar (yoksa "belirtilmedi")
AÇIK SORU: [cevaplanmamış sorular]
Her madde için transkriptten kısa bir alıntı ver. Metinde olmayanı ekleme.
Bölüm: [metin]
```

Sonra bütün bölüm çıktılarını tek mesajda birleştirip "Çelişen veya tekrarlanan maddeleri birleştir, alıntıları koru" deyin. Özetlerin özetini çıkarmak birikimli sapma yaratır; şüphede transkripte geri dönün.

**Doğrulama kuralı:** her görev satırını alıntısıyla toplantıdaki konuşmaya karşı kontrol edin. Sorumlu ya da tarih alanında "belirtilmedi" görürseniz boşluğu kendiniz doldurmayın; kişiye sorun.

**Araç seçimi tablosu**

| Durum | Tercih | Ödünleşim |
| --- | --- | --- |
| Hassas konu (İK, hukuk, finans) | Elle not ya da yalnızca kurumun onayladığı araç | Yavaş ama en güvenilir |
| Rutin ekip toplantısı, desteklenen dil | Platformun yerleşik özelliği | Plan, yönetici ve dil sınırları geçerli |
| Türkçe, platform desteklemiyor | Kendi transkriptiniz, isimler çıkarılmış | Gizliliği siz yönetirsiniz; sağlayıcının veri ayarlarına bakın, bkz. [OpenAI veri denetimleri](https://help.openai.com/en/articles/7730893-data-controls-faq) |

Diğer hata biçimleri: isimlerin, aksanların ve üst üste konuşmaların yanlış yazılması; konuşmacı karışıklığı; Türkçe ve İngilizcenin aynı toplantıda karışmasıyla kalitenin düşmesi; unutulan transkriptler (davete bir silme tarihi koyun; 30 gün bir örnektir, kararı politikanız verir).

**Bu ne zaman geçerli değil?** Hukuki, insan kaynakları, tıbbi ya da diğer hassas görüşmelerde, kurumunuz belirli bir aracı onaylamadıkça yapay zeka notu kullanmayın. Paylaşılan bir kontrol listesinin yettiği küçük ayaküstü toplantılarda da gerek yok. Kayıt iznini alamıyorsanız ya da kurum kaydı yasaklıyorsa yöntemi hiç uygulamayın.

Bunu bir rutine çevirmeye hazırsanız transkript, özet ve görev takibini ücretsiz araçlarla zincirlemek için [ücretsiz yapay zeka iş akışı kontrol listesini](@res:free-workflow) kullanın.

## Önemli çıkarımlar

- Yapay zeka toplantı notları iki adımdır, kayıt ve özet; ikisi de hata sokabilir.
- Kayıt ya da transkriptten önce izin alın; yerel kurallara ve işyeri politikasına uyun.
- Kararları, sorumluları, tarihleri ve açık soruları ayıran sabit bir şablon kullanın.
- Modele eksik ayrıntıyı tahmin etmek yerine "belirtilmedi" yazmasını söyleyin.
- Göndermeden önce her özeti, özellikle isimleri, tarihleri ve taahhütleri kontrol edin.

## Sık sorulan sorular

### Toplantı notları için en iyi yapay zeka aracı hangisi?

Tek bir en iyi seçenek yok. Toplantı uygulamanızdaki yerleşik özellikler kullanışlıdır; transkript yapıştırdığınız genel bir asistan ise esnektir. Gerçek bir kayıtla birkaçını karşılaştırın ve her sağlayıcının güncel plan ve dil desteğine bakın.

### Toplantıyı yapay zekayla kaydetmek yasal mı?

Kurallar ülkeye ve işyerine göre değişir; bazı yerlerde tüm katılımcıların onayı gerekir. İnsanları önceden bilgilendirin, onaylarını alın ve şüphede hukuk ya da insan kaynaklarınıza danışın. Bu yazı genel bilgidir, hukuki tavsiye değildir.

### Yapay zeka toplantı özetleri ne kadar doğru?

Yardımcı olabilir ama her zaman doğru değildir. Yazım hataları, belirsiz konuşmacılar ve uydurma ayrıntılar sızabilir. Özeti taslak sayın; paylaşmadan önce kararları, sorumluları ve tarihleri doğrulayın.

### Türkçe toplantılarda yapay zeka iyi çalışır mı?

Araca göre değişir. Google Meet'in not alma özelliğinin desteklediği diller arasında 2026-12-02 itibarıyla Türkçe görünmüyor; başka araçlarda Türkçe desteği olabilir ama kalite ses koşullarına bağlıdır. Güncel dil listesini kontrol edin ve önce kısa bir deneme yapın.

### Ücretsiz araçlarla toplantı notu çıkarabilir miyim?

Çoğu zaman evet, ücretsiz planın mesaj, dosya boyutu ve özellik sınırları içinde. Güncel sınırlar için sağlayıcının fiyat sayfasına bakın ve incelemediğiniz araçlara gizli içerik yapıştırmayın.
