---
id: is-chatgpt-safe
title: ChatGPT Güvenli mi? 30 Günlük Dipnot ve Cevaplar
description: ChatGPT güvenli mi? Şüpheci bir iş arkadaşının sorduğu gerçek sorulara kısa cevaplar: eğitim ayarı, geçici sohbet, bellek ve paylaşılmaması gerekenler.
date: 2026-12-31
publish_at: 2026-12-31T06:00
order: 109
category: basics
tags: ChatGPT|güvenlik|gizlilik
tagkeys: chatgpt|safety|privacy
flow: Mesajı yaz>Sunucuya gider>İşlenir ve saklanır>Ayarlara göre kullanılır>Yanıt döner
glance: Kısa cevap=Yeterince güvenli, ama sınırlı|Asıl risk=Ne paylaştığınız|Kontrol=Eğitim, geçmiş, bellek ayarları
anchors: chatgpt güvenli mi|ChatGPT güvenli mi|chatgpt güvenliği|chatgpt gizlilik|yapay zeka sohbetleri güvenli mi
sources: OpenAI veri denetimleri SSS|https://help.openai.com/en/articles/7730893-data-controls-faq;;OpenAI bellek SSS|https://help.openai.com/en/articles/8590148-memory-faq;;OpenAI gizlilik politikası|https://openai.com/policies/privacy-policy/;;Kişisel Verileri Koruma Kurumu|https://www.kvkk.gov.tr/
related: safety, hallucination, ai-writing-detectors, context, prompts
level: Başlangıç
verified: 2026-12-02
value: ChatGPT'ye yapıştırmadan önce Türkçe kimlik bilgileri (e-posta, IBAN, T.C. kimlik numarası biçimi, cep telefonu) için denenmiş, kopyalayıp çalıştırılabilir bir Python maskeleme betiği; ayrıca veri sınıfı karar tablosu ve doğrulanmış 30 günlük saklama uyarıları.
format: qa-interview
opening: number-from-a-source
---

**30 gün.** OpenAI'ın yardım sayfalarına göre geçici bir sohbet geçmişinizde hiç görünmese bile güvenlik amacıyla bir kopyası bu süre kadar tutulabiliyor ([Geçici Sohbet SSS](https://help.openai.com/en/articles/8914046-temporary-chat-faq), 2026-12-02'de kontrol edildi). "ChatGPT güvenli mi?" sorusunun tek kelimelik cevabı olmamasının iyi bir örneği bu: kontrol var, işe yarıyor ve yine de dipnotu var.

Aşağıda şüpheci bir iş arkadaşınızın soracağı sorulardan oluşan bir soru-cevap oturumu var. Cevaplar kısa ve doğrudan. Dayanakları sağlayıcının kendi yardım sayfaları; bunlar değişir, bu yüzden bir ayrıntıya güvenmeden önce güncel hâline bakın.

## Kısa cevap ve "güvenli" ne demek

**S: Peki güvenli mi, değil mi?**
C: Günlük, düşük riskli işlerde yaygın kullanılıyor ve sağlayıcı verileriniz için kontroller yayımlıyor. Ama "güvenli" evet ya da hayır diye cevaplanacak bir etiket değil. Dört ayrı soruya bölünür: gizlilik (yazdığınızı kim görür ve saklar), doğruluk (yanıta güvenebilir miyim), hesap güvenliği (hesap ya da bağlı araçlar kötüye kullanılabilir mi) ve davranış (kandırılabilir mi).

**S: Neden bölüyoruz?**
C: Bir araç birinde iyi, ötekinde zayıf olabilir. Yanlış cevap veren özel bir sohbet de sorundur, hiç paylaşmamanız gereken veriyle üretilmiş doğru bir cevap da.

## Gizlilik soruları

**S: Enter'a bastığımda mesajıma ne oluyor?**
C: Metniniz, varsa dosya ya da görselle birlikte sağlayıcının sunucularına gider. Model yanıtı, mesajınızdan ve önceki konuşmadan, yani [bağlam penceresinden](@guide:context) üretir. Normal sohbette konuşma hesabınızın geçmişine kaydedilir. Bellek açıksa bilgiler sohbetler arasında taşınabilir.

**S: Verilerim model eğitiminde kullanılıyor mu?**
C: OpenAI'ın yardım sayfalarına göre kişisel Free, Plus ve Pro hesaplarda "Modeli herkes için geliştir" ayarı varsayılan olarak açık (2026-12-02'de kontrol edildi); Ayarlar altındaki Veri denetimleri'nden kapatmadıkça içerik modelleri geliştirmek için kullanılabilir. Business, Enterprise ve Edu çalışma alanlarının varsayılan olarak eğitimde kullanılmadığı belirtiliyor. Ayrıntılar [Veri denetimleri SSS](https://help.openai.com/en/articles/7730893-data-controls-faq) sayfasında ve [verilerinizin model performansını iyileştirmek için nasıl kullanıldığını anlatan sayfada](https://openai.com/policies/how-your-data-is-used-to-improve-model-performance/).

**S: Eğitimi kapatırsam veriler silinir mi?**
C: Hayır. Kapatmak yalnızca eğitimde kullanımı durdurur; kayıtlı sohbetleri silmez. Sohbeti silmek onu görünümünüzden kaldırır; güvenlik ya da yasal nedenlerle kopyaların ne kadar tutulabileceğini sağlayıcının sayfaları anlatır.

**S: Geçici sohbet bu işi çözer mi?**
C: Kısmen. Geçmişte görünmez ve model eğitiminde kullanılmaz, ama yukarıdaki 30 günlük güvenlik kopyası yüzünden kasa değildir.

**S: Beklemediğim bir tuzak var mı?**
C: Beğen ve beğenme düğmeleri. OpenAI'ın yardım sayfalarına göre bir yanıta geri bildirim verirseniz, o geri bildirime bağlı konuşmanın tamamı, genel eğitimi kapatmış olsanız bile modelleri eğitmek için kullanılabilir. Hassas sohbetlerde bunlara basmayın.

**S: Bellek ne olacak?**
C: [Bellek SSS](https://help.openai.com/en/articles/8590148-memory-faq) sayfası belleği Ayarlar, Kişiselleştirme, Bellek yolundan görüntüleyip tek tek silebileceğinizi ya da kapatabileceğinizi anlatıyor. Bir anıyı silmek geldiği sohbeti silmez; ikisini ayrı temizlemeniz gerekebilir.

**S: Asla neyi yapıştırmamalıyım?**
C: Sohbet kutusunu kapalı zarf değil, açık kart gibi düşünün. Parola, tek kullanımlık kod, kurtarma ifadesi ve API anahtarı; kimlik numarası, banka ve kart bilgisi; başkalarının sağlık ya da hukuki bilgileri; kurumunuzun onaylamadığı araçta gizli şirket belgeleri; bir toplantıda sesli okunmasını istemeyeceğiniz her şey. Hassas bir metin için yardım istediğinizde adları, sayıları ve yerleri [MÜŞTERİ] ve [TUTAR] gibi yer tutucularla değiştirin, gerçek ayrıntıları sonra kendiniz geri koyun. Türkiye'deki çerçeve için [Kişisel Verileri Koruma Kurumu](https://www.kvkk.gov.tr/) sayfalarına bakabilirsiniz; bu yazı hukuki tavsiye değildir. Alışkanlığın tamamı için [güvenli kullanım rehberimize](@guide:safety) göz atın.

## Doğruluk soruları

**S: Söylediğine güvenebilir miyim?**
C: Körü körüne hayır. Akıcı ama yanlış metin üretebilir; buna halüsinasyon denir. ChatGPT'nin ürettiği kaynakçaları inceleyen ve [Scientific Reports](https://www.nature.com/articles/s41598-023-41032-5) dergisinde yayımlanan bir çalışma (Walters ve Wilder, 2023) kaynaklarda uydurma ve hata buldu; oranlar ve test edilen modeller için makalenin kendisine bakın. Önemli olan her şeyi, özellikle sağlık, hukuk, finans ve akademik iddiaları doğrulayın. Mekanizma için [halüsinasyon rehberimiz](@guide:hallucination) var.

**S: Hataları yakalamayı nasıl kolaylaştırırım?**
C: Kaynak, belirsizlik ve adım adım gerekçe isteyin; nasıl yapılacağı [istem yazma rehberimizde](@guide:prompts) var.

## Hesap ve araç güvenliği soruları

**S: Gerçekçi hesap riski ne?**
C: Çoğunu temel hesap hijyeni karşılar: güçlü ve benzersiz parola ile iki adımlı doğrulama; taklit "ücretsiz" sitelere ve girişinizi isteyen tarayıcı eklentilerine değil, resmî uygulama ve siteye güvenmek; bağlı uygulama ve eklentileri gözden geçirip kullanmadıklarınızı kaldırmak; ortak bilgisayarda çıkış yapmak.

**S: İstem enjeksiyonu nedir?**
C: Asistan güvenilmeyen web sayfaları ya da belgeler okuyor ve araçlara erişimi de varsa, gizli metin onu yönlendirmeye çalışabilir. Böyle bir asistana araç erişimi verirken dikkatli olun; bir yanıt sizden tıklamanızı, çalıştırmanızı ya da kurmanızı istiyorsa durun.

## Derine inin: veriyi kontrole eşleyin

"Güvenli mi?" sorusu, yapıştıracağınız şeyi sınıflandırınca cevaplanabilir hâle gelir. Tablo OpenAI'ın yardım sayfalarını 2026-12-02 itibarıyla yansıtır; planlar ve varsayılanlar değişir, yeniden okuyun.

| Veri sınıfı | Örnek | Önerilen davranış |
| --- | --- | --- |
| Herkese açık | Özetlemek istediğiniz yayımlanmış bir makale | Herhangi bir sohbet olur |
| Kişisel ama düşük riskli | Kendi ön yazı taslağınız | Eğitimi kapatın ya da geçici sohbet; iletişim bilgilerini çıkarın |
| Başkalarının kişisel verisi | Bir müşteri e-posta zinciri | Önce maskeleyin ya da yalnızca işverenin onayladığı aracı kullanın |
| Düzenlemeye tabi veya gizli | Sağlık kaydı, parola, açıklanmamış mali veri | Bireysel hesaba yapıştırmayın |

**Her kontrolün neyi yapmadığını bilin.** Eğitimi kapatmak silme değildir. Geçici sohbet geçmişten ve eğitimden uzak tutar ama bir kopya 30 güne kadar saklanabilir. Sohbeti silmek her yerde anında silindiği anlamına gelmez. İş, kurumsal ve eğitim çalışma alanları varsayılan olarak eğitimin dışındadır, ama bu işvereninizin kendi saklama ve erişim kurallarını ortadan kaldırmaz.

**Küçük bir maskeleme betiği.** Düzenli ifadeler, yapıştırmadan önce bariz kimlikleri yakalar. Biz kendi makinemizde örnek bir metinle denedik; desenler her biçimi yakalamaz. Betiği `maskele.py` olarak kaydedin:

```python
import re

# Sıra önemli: önce daha özel desenler
PATTERNS = [
    ("EPOSTA", r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"),
    ("IBAN", r"\bTR\d{2}(?:\s?\d{4}){5}\s?\d{2}\b"),
    ("TCKN", r"\b[1-9]\d{10}\b"),          # 11 haneli kimlik no biçimi
    ("TELEFON", r"(?:\+90|0)?\s?5\d{2}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}\b"),
]

def maskele(metin: str) -> str:
    for etiket, desen in PATTERNS:
        metin = re.sub(desen, f"[{etiket}]", metin)
    return metin

print(maskele(input("Metni yapıştırın: ")))
```

İsimleri, adresleri ve kişiyi tanıtan bağlamı yakalamaz; uzun sayıları da fazladan eşleyebilir. Sonucu yapıştırmadan önce okuyun.

**Pratikten tuzaklar:** özel sohbetlerde geri bildirim düğmelerinin zararsız olduğunu varsaymak, iş konularında belleği açık bırakmak, sayfalarınızı okuyan taklit tarayıcı eklentileri kurmak ve tek paragraf yeterken bütün yazışmayı yapıştırmak.

**Bu ne zaman geçerli değil?** Kurumunuz kendi sözleşmesi ve veri işleme şartlarıyla lisanslı bir asistan sunuyorsa, ne yapıştırabileceğinizi bu bireysel düzeydeki öneriler değil o şartlar belirler. Claude ya da Gemini gibi diğer asistanların varsayılanları farklıdır ve API kullanımı ayrı şartlara tabidir; karşılaştırma için [ChatGPT, Claude ve Gemini karşılaştırmamıza](@guide:compare) bakın.

## Son soru: ben ne yapacağım?

**S: Takip edebileceğim bir rutin verin.**
C: Enter'a basmadan önce şunu çalıştırın. (1) Birinin özel bilgisi var mı? Değiştirin. (2) Sır, anahtar ya da parola mı? Yapıştırmayın. (3) Sohbet hassas mı? Geçici sohbet kullanın ya da önce veri ayarlarına bakın. (4) İş yerinde miyim? Kurumun yapay zeka politikasına uyun. (5) Yanıta göre hareket edecek miyim? Doğrulayın. (6) Yanıt tıklamamı, çalıştırmamı ya da kurmamı istiyor mu? Durup kontrol edin. (7) Özel bir sohbette geri bildirim verdim mi? Belki vermeyin.

Yazdırılabilir bir sürüm için [güvenli yapay zeka kullanımı kontrol listesini](@res:safety) indirin; aileniz, öğrencileriniz ya da sohbet botlarına yeni başlayan ekibinizle paylaşmak kolay. Araç seçmeye hâlâ devam ediyorsanız [en iyi ücretsiz yapay zeka araçları](@guide:best-free-ai-tools) listesi bir başlangıç noktası sunar; [prompt mühendisliği rehberi](@guide:prompt-engineering-guide) ise onlardan fazla bilgi paylaşmadan daha çok verim almanıza yardım eder.

## Önemli çıkarımlar

- "ChatGPT güvenli mi?" aslında dört soru: gizlilik, doğruluk, hesap güvenliği ve davranış.
- Bireysel planlarda veri denetimini kapatmadıkça içerik modelleri geliştirmek için kullanılabilir; iş planlarında varsayılan olarak kullanılmadığı belirtiliyor.
- Geçici sohbet ve "Modeli herkes için geliştir" ayarı ayrı kontrollerdir; geri bildirim düğmelerinin kendi etkisi olabilir.
- Parola, anahtar, kimlik numarası ve başkalarının özel bilgisini yapıştırmayın.
- Önemli yanıtları doğrulayın; hesabınızı güçlü parola ve iki adımlı doğrulamayla koruyun.

## Sık sorulan sorular

### Kişisel sorular için ChatGPT kullanmak güvenli mi?

Genel sorular için yaygın kullanılıyor; Veri denetimlerinden eğitimi kapatarak ve hassas konularda geçici sohbet kullanarak riski azaltabilirsiniz. Kimlik numarası, parola ve başkalarının özel bilgisini yazmayın. Sağlık ya da hukuk gibi önemli konularda bir uzmanla doğrulayın.

### ChatGPT konuşmalarımı saklıyor mu?

Normal sohbetler, geri dönebilmeniz için hesap geçmişinize kaydedilir. Sohbeti silmek onu görünümünüzden kaldırır; bazı verilerin güvenlik ya da yasal nedenlerle ne kadar tutulabileceğini OpenAI'ın yardım sayfaları anlatır. Değişebileceği için güncel metni okuyun.

### ChatGPT dosyalarımı ve parolalarımı okuyabilir mi?

Yalnızca sohbete yüklediğiniz ya da yapıştırdığınız şeyle ve açmayı seçtiğiniz bağlantılarla çalışabilir. Cihazınızı ya da kayıtlı parolalarınızı kendiliğinden görmez; yine de sohbete asla parola ya da sır yapıştırmayın.

### Ücretli sürüm ücretsizden daha mı güvenli?

Ücretli bireysel planlar ile iş planları farklı şeylerdir. OpenAI, Business, Enterprise ve Edu çalışma alanlarını varsayılan olarak eğitimde kullanılmayan olarak tanımlıyor; bireysel planlarda ise veri ayarlarınız belirleyici. Ödeme yapmanın gizliliği değiştireceğini varsaymayın, plan sayfasını okuyun.

### İş belgeleri için ChatGPT kullanabilir miyim?

Yalnızca işvereniniz izin veriyorsa. Birçok kurumun onaylı araçları, planları ve gizli veri kuralları var. Emin değilseniz müşteri ya da şirket verisi yapıştırmadan önce BT veya veri koruma sorumlunuza sorun.
