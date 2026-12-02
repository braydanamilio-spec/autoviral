---
id: ai-privacy-checklist
title: Yapay Zeka Gizlilik Ayarları Kontrol Listesi: 10 Dakika
description: Yapay zeka gizlilik ayarları kontrol listesi: ChatGPT, Claude ve Gemini'de eğitim, bellek ve geçmiş ayarlarını 10 dakikada gözden geçirin.
date: 2026-12-16
publish_at: 2026-12-16T06:00
order: 126
category: basics
tags: gizlilik|ayarlar|veri koruma
tagkeys: privacy|settings|data-protection
flow: Hesapları listele>Eğitim ayarına bak>Geçmişi ve belleği temizle>Bağlantıları denetle>Alışkanlık kur
glance: Süre=Yaklaşık 10 dakika|Kapsam=Eğitim, geçmiş, bellek, bağlantılar|Kural=Ayarlar değişir, resmî sayfaya bakın
anchors: yapay zeka gizlilik ayarları|gizlilik ayarları kontrol listesi|yapay zeka gizlilik|yapay zekada veri gizliliği|sohbet geçmişi ayarları
sources: OpenAI veri denetimleri SSS|https://help.openai.com/en/articles/7730893-data-controls-faq;;OpenAI bellek SSS|https://help.openai.com/en/articles/8590148-memory-faq;;Claude gizlilik ayarlarını değiştirme|https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-privacy-settings;;Gemini Uygulamaları etkinliği|https://support.google.com/gemini/answer/13594961;;Kişisel Verileri Koruma Kurumu|https://www.kvkk.gov.tr/
related: safety, hallucination, context, prompts
level: Başlangıç
verified: 2026-12-02
value: A data-sensitivity decision table plus a copy-paste account inventory, with provider retention periods (Gemini, OpenAI) checked against official pages and a list of settings people confuse (training vs deletion vs memory).
format: checklist
opening: myth
---

Yaygın bir yanlış inanış var: "Eğitimi kapattım, sohbetlerim artık özel." Model geliştirme ayarını kapatmak, gelecekteki konuşmaların nasıl kullanılabileceğini değiştirir. Kayıtlı sohbetleri silmez, onları her sistemden gizlemez ve hesabınıza giren başka birine karşı koruma sağlamaz. Bu **yapay zeka gizlilik ayarları kontrol listesi**, zaten sahip olduğunuz hesaplar için on dakikalık bir bakımdır ve işaretleyebilmeniz için gruplara ayrıldı. Menü adları ve varsayılanlar değişir; adımları arama terimi sayın ve her birini sağlayıcının güncel yardım sayfasında doğrulayın.

Hiçbir ayar hassas veri paylaşmayı risksiz yapmaz. En iyi gizlilik hamlesi, sızması göze alamayacağınız bir şeyi yapıştırmamaktır. Bu bakış açısı için [güvenli yapay zeka kullanımı rehberimize](@guide:safety) bakın.

## Kontrol listesi

Bir sayaç kurun ve kullandığınız her asistan için grupları sırayla geçin.

### Grup 1: Hesap

- [ ] Bunun kişisel, iş ya da okul hesabı olduğunu biliyorum. İş ve kurumsal planlar çoğunlukla ayrı şartlara bağlıdır ve bazı ayarları yönetici kontrol edebilir.
- [ ] Hesapta güçlü, benzersiz bir parola ve iki adımlı doğrulama var.
- [ ] Artık gerekmeyen paylaşım bağlantılarını kaldırdım.
- [ ] Bağlı uygulamaları, eklentileri ve tarayıcı uzantılarını gözden geçirdim; kullanmadıklarımı çıkardım.
- [ ] Kullanmadığım eski hesapları kapattım ya da geçmişini sildim.

### Grup 2: Eğitim ve bellek

- [ ] Eğitim ya da "modeli geliştir" ayarını buldum ve bilerek seçim yaptım.
- [ ] Bellek ayarını buldum; sohbetler arası kişiselleştirme isteyip istemediğime karar verdim.
- [ ] Bellekte sağlık, finans, aile ya da iş sırrı olup olmadığına baktım; yanlış ve eski kayıtları sildim.
- [ ] Geçici ya da gizli sohbet modunun nerede olduğunu biliyorum; tek seferlik hassas sorular için kullanıyorum.

### Grup 3: Geçmiş

- [ ] Sohbetlerin ne kadar kalacağına karar verdim; ürün sunuyorsa otomatik silmeyi kurdum.
- [ ] Kişisel bilgi içeren eski sohbetleri sildim.
- [ ] Bir sohbeti silmenin onu yalnızca görünümümden kaldırdığını, her yerden aynı anda silmeyi garanti etmediğini biliyorum.

### Grup 4: Alışkanlıklar

- [ ] Yapıştırmama listemi yazdım: parola, kart ve kimlik numarası, sağlık verisi ve korumakla yükümlü olduğum her şey.
- [ ] Yapıştırmadan önce isim, adres ve hesap numaralarını maskeliyorum (aşağıdaki betik).
- [ ] Tüm dosyayı değil, yalnızca önemli paragrafı yapıştırıyorum.
- [ ] Birkaç ay sonrasına tekrar için hatırlatıcı koydum.

## Ayarlar hangi asistanda nerede?

Adlar yazım anında sağlayıcıların yardım sayfalarından alındı; daha önce de yeniden adlandırıldılar. Kontrol tarihi 2026-12-02.

| Asistan | Nereye bakmalı | Yardım sayfası ne diyor | Kaynak |
| --- | --- | --- | --- |
| ChatGPT | Ayarlar, Veri denetimleri | "Modeli herkes için geliştir" ayarını kapatabilirsiniz; kapatmak kayıtlı sohbetleri silmez. Bellek ayrı bir kontroldür (Ayarlar, Kişiselleştirme, Bellek). Geçici sohbet geçmişte görünmez, bellek oluşturmaz, model geliştirmede kullanılmaz; güvenlik amacıyla en fazla 30 gün tutulabilir. | [OpenAI veri denetimleri](https://help.openai.com/en/articles/7730893-data-controls-faq), [bellek SSS](https://help.openai.com/en/articles/8590148-memory-faq) |
| Claude | Ayarlar, Gizlilik | "Help Improve our AI models" anahtarı istediğiniz zaman açılıp kapanır; kapatmak yeni sohbetlerin gelecekteki eğitimde kullanılmasını önler. Güvenlik sınıflandırıcılarının işaretlediği konuşmalar güvenlik çalışmaları için yine kullanılabilir. Tüketici (Free, Pro, Max) ve ticari planların şartları farklıdır. | [Anthropic](https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-privacy-settings) |
| Gemini | Gemini Uygulamaları etkinliği | Sohbetlerin kaydedilip kaydedilmeyeceğini ve hizmetleri geliştirmede kullanılıp kullanılamayacağını etkiler. Geçmiş kapalıyken de kayıtlar bir süre tutulabilir. | [Google](https://support.google.com/gemini/answer/13594961) |

## Her kontrol neyi yapar, neyi yapmaz?

| Kontrol | Genellikle ne yapar | Ne yapmaz |
| --- | --- | --- |
| Eğitimi kapatmak | Gelecekteki sohbetlerin modelleri geliştirmede kullanılmasını durdurur | Zaten kullanılmış ya da saklanmış veriyi kaldırmaz |
| Belleği kapatmak | Sohbetler arası kişiselleştirmeyi durdurur | Geçmiş sohbetleri kendiliğinden silmez |
| Geçici ya da gizli sohbet | Bellek ve eğitim kullanımını atlar | İçeriği her sistemden görünmez yapmaz |
| Sohbeti silmek | Görünümünüzden ve geçmişten kaldırır | Her yerde anında silinmesini garanti etmez |
| Güçlü hesap güvenliği | Sizin yerinize girmeye karşı korur | Sağlayıcının veriyle ne yaptığını kontrol etmez |

## Daha derine: önce sınıflandırın, sonra temizleyin

Ayarlar yalnızca neyi koruduğunuzu biliyorsanız işe yarar. Üç renkli bir kural kararı saniyelere indirir.

| Renk | Örnek | Kural |
| --- | --- | --- |
| Yeşil | Herkese açık metin, yayımlanmış kendi yazınız | Serbestçe yapıştırın |
| Sarı | İç notlar, isimler, taslaklar, müşteriyle ilgili her şey | Maskeleyin, geçici mod kullanın ya da onaylı iş hesabını kullanın |
| Kırmızı | Parola, kart ve kimlik numarası, sağlık verisi, düzenlemeye ya da sözleşmeye tabi veri | Bireysel sohbete asla yapıştırmayın |

Bu Python betiği, yapıştırmadan önce bariz kalıpları kendi bilgisayarınızda maskeler. `maskele.py` olarak kaydedin ve `python3 maskele.py < taslak.txt` ile çalıştırın.

```python
import re, sys

# Sıra önemli: önce daha özel desenler
PATTERNS = [
    ("EPOSTA", r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"),
    ("IBAN", r"\bTR\d{2}(?:\s?\d{4}){5}\s?\d{2}\b"),
    ("TCKN", r"\b[1-9]\d{10}\b"),
    ("TELEFON", r"(?:\+90|0)?\s?5\d{2}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}\b"),
]

metin = sys.stdin.read()
for etiket, desen in PATTERNS:
    metin = re.sub(desen, f"[{etiket}]", metin)
print(metin, end="")
```

İsimleri, adresleri ve serbest metindeki sırları yakalamaz; sonucu yapıştırmadan önce okuyun. Bir güvenlik ağıdır, garanti değildir.

Sağlayıcı sayfalarından, 2026-12-02'de kontrol edilen ve insanları şaşırtan ayrıntılar (şartlar değişir):

- **Saklama süreleri sağlayıcıya göre farklıdır.** Google'ın Gemini sayfasına göre geçmiş açıkken sohbetler varsayılan olarak 18 ay sonra silinir (3, 36 ay ya da süresiz olarak değiştirilebilir); geçmiş kapalıyken ve geçici sohbetlerde kayıtlar yaklaşık iki ay tutulur; insan incelemesine giren sohbetler hesabınızdan ayrılsa da 3 yıla kadar saklanabilir ve geçmişi silmek bunları kaldırmaz.
- **Geçici, sıfır saklama demek değildir.** OpenAI'ye göre geçici sohbetler eğitimde kullanılmasa da güvenlik amacıyla en fazla 30 gün tutulabilir; silinen kayıtlı belleklere ait günlükler de 30 güne kadar saklanabilir.
- **Geri bildirim düğmeleri bütün konuşmayı kopyalayabilir.** OpenAI'ye göre beğen ya da beğenme verdiğiniz konuşmanın tamamı eğitimde kullanılabilir. Anthropic'in [model eğitimi sayfası](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training) da geri bildirim verilen konuşmanın uzun süre saklanabildiğini belirtiyor; süreyi orada okuyun.
- **Geçici sohbeti kaydetmek durumunu değiştirir.** Kaydedilen geçici sohbet normal ayarlarınıza tabi olabilir.
- **Yapıştırdığınız içerik talimat taşıyabilir.** Belge ya da web sayfalarındaki gizli metin bir asistanı yönlendirebilir; buna istem enjeksiyonu denir. Yanıtları da doğrulayın: nasıl yapılacağı [halüsinasyon rehberimizde](@guide:hallucination), önceden yazdıklarınızın sohbet bağlamında kalması ise [bağlam penceresi rehberimizde](@guide:context) anlatılıyor. Daha az kişisel veriyle istem yazmak için [istem rehberine](@guide:prompts) bakın.

Türkiye'de yaşıyorsanız kişisel verilerin işlenmesiyle ilgili haklarınız ve yükümlülükleriniz için [Kişisel Verileri Koruma Kurumu](https://www.kvkk.gov.tr/) sayfalarına göz atabilirsiniz; bu yazı hukuki tavsiye değildir. Asistanları karşılaştırırken gizlilik varsayılanlarına da bakmak için [ChatGPT, Claude ve Gemini karşılaştırmasını](@guide:compare) kullanın. Risk düşüncesi için tarafsız bir kaynak olarak [NIST Yapay Zeka Risk Yönetimi Çerçevesi](https://www.nist.gov/itl/ai-risk-management-framework) de işe yarar.

**Bu öneri ne zaman geçerli değil?** Yönetilen bir iş ya da okul hesabında yöneticinizin politikası ve sözleşme kişisel anahtarların önüne geçer; önce onlara sorun. Ayrıca başka biri hesabınıza girebiliyorsa hiçbir ayar yardımcı olmaz, bu yüzden iki adımlı doğrulama her şeyden önce gelir.

## Bakımı şimdi yapın

[Güvenli yapay zeka kullanımı kontrol listesini](@res:safety) yazdırın ya da kaydedin, her asistanın ayarlarını açın ve sayaç çalışırken grupları işaretleyin.

## Önemli çıkarımlar

- Gizliliğin iki yarısı var: sağlayıcı ayarları ve neyi yapıştırdığınız.
- Her asistanda eğitim ayarını, belleği, geçmişi ve geçici sohbet modunu arayın.
- Eğitimi kapatmak gelecekteki kullanımı etkiler, her şeyi silmez.
- Hesap türü önemlidir: iş ve okul hesapları farklı kurallara tabidir.
- Yapıştırmadan önce kişisel bilgileri maskeleyin ve ayarlarınızı birkaç ayda bir gözden geçirin.

## Sık sorulan sorular

### ChatGPT'nin sohbetlerimle eğitim yapmasını nasıl durdururum?

ChatGPT'nin Veri denetimleri ayarlarında modeli herkes için geliştirme seçeneğini kapatın. Geçici sohbetlerin de eğitimde kullanılmadığı belirtiliyor. Menü adları değiştiği için OpenAI'nin güncel yardım sayfasına bakın.

### Eğitimi kapatmak geçmiş konuşmalarımı siler mi?

Hayır. Genellikle gelecekteki konuşmaların kullanımını etkiler; kayıtlı sohbetleriniz siz silene kadar durur. Silme ayrı bir adımdır.

### Gizli ya da geçici sohbet tamamen özel mi?

Hayır. Bu modlar genellikle bellek ve model geliştirme kullanımını atlar, ama sağlayıcı yanıt vermek için konuşmayı yine işleyebilir ve güvenlik incelemesi kuralları geçerli olabilir. Sır yapıştırmak için izin saymayın.

### İş ya da okul yapay zeka hesapları farklı mı?

Çoğu zaman evet. İş ve eğitim planlarında genellikle ayrı veri şartları vardır ve ayarları yöneticiler kontrol edebilir. BT ekibinize sorun ya da planın belgelerini okuyun.

### Bir yapay zeka sohbetine asla ne yapıştırmamalıyım?

Parola, banka hesap numarası, kimlik numarası, gizli müşteri verisi ve yasal ya da sözleşmesel olarak korumakla yükümlü olduğunuz her şey. Şüphedeyseniz maskeleyin ya da hiç eklemeyin.
