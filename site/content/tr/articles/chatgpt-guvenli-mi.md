---
id: is-chatgpt-safe
title: ChatGPT Güvenli mi? Mesajınıza Gerçekte Ne Olur?
description: ChatGPT güvenli mi? Enter'a bastığınızda mesajınıza ne olduğunu, eğitim ve bellek ayarlarını ve nelerin paylaşılmaması gerektiğini öğrenin.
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
related: safety, hallucination, context, prompts
level: Başlangıç
verified: 2026-12-02
value: A tested copy-paste Python masking script for Turkish identifiers (e-mail, IBAN, national ID format, mobile phone) before pasting into ChatGPT, plus a data-class decision table and the verified 30-day retention caveats.
---

Akşamın geç saati. Bir müşteriye yazacağınız e-postanın taslağını ChatGPT'ye yapıştırıp Enter'a basıyorsunuz. Yanıt birkaç saniyede geliyor ve gayet iyi. Ama o birkaç saniyede mesajınıza ne oldu? Nereye gitti, kim görebilir, ne kadar kalır, bir gün başka birinin yanıtında karşınıza çıkabilir mi?

**ChatGPT güvenli mi?** sorusunun tek kelimelik bir cevabı yok; çünkü "güvenli", neyi paylaştığınıza, hangi ayarları kullandığınıza ve hangi plana sahip olduğunuza bağlı. Bu rehberde mesajınızın yolculuğunu adım adım izliyor, gerçek riskleri abartmadan ve küçümsemeden anlatıyor, size uygulayabileceğiniz basit önlemler veriyoruz. Not: Politikalar ve arayüzler değişir; kesin ve güncel bilgi için her zaman OpenAI'nin resmî sayfalarına bakın.

## Enter'a bastığınızda ne olur?

Basitleştirilmiş hâliyle yolculuk şöyle:

1. **Mesajınız cihazınızdan ayrılır.** Metin (ve yüklediğiniz dosyalar) internet üzerinden sağlayıcının sunucularına gider. Yani işlem sizin bilgisayarınızda değil, uzaktaki sistemlerde yapılır.
2. **Model mesajı işler.** Mesajınız, önceki konuşma ve varsa bellek bilgileriyle birleştirilip modele verilir. Bu mantığı [bağlam penceresi rehberimizde](@guide:context) anlattık.
3. **Yanıt üretilir ve size döner.**
4. **Konuşma hesabınıza kaydedilebilir.** Sohbet geçmişi açıksa konuşma hesabınızda görünür.
5. **Ayarlarınıza göre başka kullanımlar olabilir.** Örneğin eğitim ayarı açıksa konuşmalar model geliştirmede kullanılabilir.

Bu zincirin her halkasında bir risk ve bir kontrol var. Aşağıda hepsine bakacağız.

## Gerçek riskler neler?

Korkutucu senaryolardan çok somut riskleri sıralamak daha faydalı.

- **Gereksiz paylaşım.** En yaygın risk, ChatGPT'nin kendisinden değil, sizin ona yapıştırdığınız şeyden gelir: parolalar, kimlik ve kart bilgileri, müşteri verileri, gizli sözleşmeler.
- **Hesap ele geçirilmesi.** Zayıf parola veya iki adımlı doğrulama olmaması durumunda biri hesabınıza girerse tüm geçmişinizi okuyabilir.
- **Saklanan veriler.** Silseniz bile bazı kayıtlar kısa süre tutulabilir. Örneğin OpenAI'ye göre geçici sohbetler güvenlik amacıyla en fazla 30 gün tutulabiliyor ve silinen kayıtlı bellekler için günlükler 30 güne kadar saklanabiliyor. Bu süreler değişebilir; güncel metne [veri denetimleri](https://help.openai.com/en/articles/7730893-data-controls-faq) ve [bellek SSS](https://help.openai.com/en/articles/8590148-memory-faq) sayfalarından bakın.
- **Yanlış bilgi.** Güvenlik yalnızca gizlilik değildir. Model akıcı ve kendinden emin biçimde yanlış yazabilir. Bunun nedeni ve savunması için [halüsinasyon rehberimize](@guide:hallucination) bakın.
- **Kötü niyetli içerik.** Başka kaynaktan aldığınız bir metin veya sayfa, modeli yönlendirmeye çalışan gizli talimatlar içerebilir. Dosya veya bağlantı işleyen özelliklerde bu risk artar.

## Ayarlarınız ne kadar fark yaratır?

OpenAI'nin [veri denetimleri sayfasına](https://help.openai.com/en/articles/7730893-data-controls-faq) göre Ayarlar altındaki Veri denetimleri bölümünden "Modeli herkes için geliştir" ayarını kapatabilirsiniz. Aynı sayfa üç şeyi özellikle vurguluyor:

- Eğitim ayarını kapatmak, kayıtlı sohbetlerinizi silmez. Silme ayrı bir adımdır.
- Bir yanıta beğen veya beğenme verirseniz, ilgili konuşmanın tamamı eğitim için kullanılabilir.
- Geçici sohbet geçmişte görünmez, bellek oluşturmaz ve model geliştirmede kullanılmaz, ama güvenlik amacıyla sınırlı süre tutulabilir.

Bellek özelliği için [OpenAI bellek SSS](https://help.openai.com/en/articles/8590148-memory-faq) sayfası, belleği Ayarlar, Kişiselleştirme, Bellek yolundan görüntüleyip tek tek silebileceğinizi veya tamamen kapatabileceğinizi anlatıyor. Bir anıyı silmek, geldiği sohbeti silmez; ikisini ayrı temizlemeniz gerekebilir.

Gizlilik ayarlarının tümünü sırayla gözden geçirmek için [güvenli kullanım rehberimize](@guide:safety) bakabilirsiniz.

## Plan türü farkı yaratır mı?

Evet, genellikle yaratır. Bireysel ücretsiz hesaplar ile iş, eğitim ve API planlarının veri koşulları farklı olabilir. Örneğin iş ve kurumsal planlarda verilerin yönetimi çoğunlukla yöneticilerin kontrolündedir ve sözleşmelerle düzenlenir. Hangi planda ne olduğunu varsaymayın; planınızın resmî belgelerine ve [OpenAI gizlilik politikasına](https://openai.com/policies/privacy-policy/) bakın. Çalışıyorsanız şirketinizin onayladığı aracı ve planı kullanın.

## Neleri paylaşmamalısınız?

Kural basit: ekran görüntüsü olarak herkese açık bir yerde görünse sorun olacak her şey, sohbete girmemeli veya önce anonimleştirilmeli.

- Parolalar, kurtarma kodları, API anahtarları.
- Kimlik numarası, banka ve kart bilgileri.
- Sağlık kayıtları ve başkalarının kişisel verileri.
- Gizlilik sözleşmesi kapsamındaki iş belgeleri ve henüz açıklanmamış planlar.
- Hukuki süreçlere veya soruşturmalara ilişkin belgeler.

Türkiye'de kişisel verilerin işlenmesiyle ilgili çerçeve için [Kişisel Verileri Koruma Kurumu](https://www.kvkk.gov.tr/) sayfalarına bakabilirsiniz; bu yazı hukuki tavsiye değildir.

## Güvenli kullanım için on dakikalık plan

Aşağıdaki sırayı bir kez uygulayın:

1. **İki adımlı doğrulamayı açın** ve benzersiz, uzun bir parola kullanın.
2. **Eğitim ayarına bakın** ve bilinçli bir seçim yapın.
3. **Belleği gözden geçirin;** gereksiz veya hassas kayıtları silin.
4. **Hassas konular için geçici sohbeti kullanın,** ama ne yaptığını resmî açıklamadan okuyun.
5. **Eski sohbetleri temizleyin** ve paylaşılan bağlantıları kaldırın.
6. **İstemleri anonimleştirmeyi alışkanlık yapın:** isimleri "Kişi A", tutarları yer tutucuyla değiştirin. İyi istem yazarak bunu verimli yapmak için [istem rehberimize](@guide:prompts) göz atabilirsiniz.

## ChatGPT ile rakipleri arasında fark var mı?

Gizlilik açısından hiçbir sohbet asistanı "sıfır risk" değildir. Sağlayıcılar eğitim, saklama ve bellek konularında farklı varsayılanlar ve farklı ayar adları kullanır; üstelik bunlar zamanla değişir. Bu yüzden "hangisi daha güvenli" sorusuna evrensel bir cevap vermek yerine, kullandığınız her aracın veri ayarlarını ayrı ayrı okumanızı öneririz. Araçları işlevleri açısından karşılaştırmak isterseniz [ChatGPT, Claude ve Gemini karşılaştırmamıza](@guide:compare) bakabilirsiniz. Hangi aracı seçerseniz seçin, aynı ilkeler geçerli: paylaşımı azaltın, ayarları bilin, hesabı koruyun ve çıktıyı doğrulayın.

Özellikle ebeveynler için bir not: çocukların yapay zeka sohbet araçlarını kullanırken kişisel bilgi (okul, adres, telefon) paylaşmaması gerektiğini konuşun. Yaş sınırları ve ebeveyn denetimleri araca göre değişir; kullanım koşullarını ve yaş şartlarını resmî sayfalardan kontrol edin.

## Daha derine: göndermeden önce maskelemek

Ayarlar mesaj gönderildikten sonra devreye girer; en güçlü kontrol ise göndermeden önce uygulayabileceğiniz maskelemedir. Aşağıdaki küçük Python betiği yaygın kişisel verileri yer tutucuyla değiştirir. Biz kendi makinemizde örnek bir metinle denedik; yine de desenler her biçimi yakalamaz, sonucu göndermeden gözle kontrol edin. İsimleri ve adresleri yakalamaz.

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

**Karar çerçevesi: hangi veriyle ne yapmalı?**

| Veri | Davranış |
| --- | --- |
| Parola, anahtar, kimlik, kart | Asla yapıştırmayın; maskeleme bile yeterli değildir |
| Müşteri ve çalışan bilgisi | Maskeleyin ya da kurumun onayladığı plan ve ayarları kullanın |
| Kendi taslağınız, genel sorular | Ayarları bilerek kullanın |

**Sık yapılan hatalar:** beğen/beğenme düğmesine basıp konuşmanın tamamını eğitime açmak; belleğe hassas bilgi kaydettirmek; ekran görüntüsündeki kişisel bilgiyi unutmak; geçici sohbeti "tamamen gizli" sanmak (OpenAI en fazla 30 gün güvenlik amaçlı saklama olabileceğini yazıyor, 2026-12-02'de kontrol edildi).

**Gönderme öncesi on saniyelik kontrol:** (1) metinde bir kişiyi tek başına tanımlayan bilgi var mı; (2) yüklediğim dosyanın üst bilgisinde ya da ekran görüntüsünde isim, adres veya müşteri kodu kalmış mı; (3) aynı sonucu uydurma bir örnekle alabilir miyim; (4) geçici sohbet bu iş için yeterli mi, yoksa hiç paylaşmamam mı gerekiyor?

**Bu öneriler ne zaman geçerli değil?** Kurumunuz kendi sözleşmeli ve yönetilen bir plan sunuyorsa kurallar o planın belgelerine göre belirlenir; kişisel hesap için yazdığımız ayar adımları orada farklı olabilir. Maskeleme ayrıca kişiyi tanımlayan bağlamı (nadir bir olay, benzersiz bir ünvan) gizlemez.

## Peki, sonuçta ChatGPT güvenli mi?

Dürüst cevap şu: günlük, düşük riskli işlerde (taslak, fikir, öğrenme, genel sorular) çoğu insan için makul ölçüde güvenli bir araçtır ve ayarları bilinçli kullanırsanız riskiniz daha da düşer. Ancak hiçbir çevrimiçi servis mutlak güvenli değildir. Hassas veriler, hukuki ve tıbbi kararlar veya kurumunuzun yasakladığı kullanımlar için "güvenli mi?" sorusunu ayarlardan önce **"paylaşmam gerekiyor mu?"** sorusuyla değiştirin.

## Yaygın efsaneler ve gerçekler

- **"Yazdığım her şey başkasına gösteriliyor."** Eğitimde kullanılan veri, başka bir kullanıcıya kelimesi kelimesine gösterilmek anlamına gelmez; yine de bu konuda kesin garanti veremeyiz ve verinizi gereksiz yere paylaşmamalısınız.
- **"Eğitimi kapattım, artık tamamen gizliyim."** Hayır. Kapatmak yalnızca bir kullanım türünü etkiler; kayıt, güvenlik ve yasal gerekçelerle işlem ayrı konulardır.
- **"Ücretli plan otomatik olarak daha gizlidir."** Her zaman değil. Plan koşullarını okumadan varsaymayın.
- **"Yanıt doğruysa güvenlidir."** Doğruluk ile gizlilik ayrı kavramlardır. Doğru bir yanıt için bile verinizi gereksiz paylaşmış olabilirsiniz.
- **"Yapay zeka asla yanlış bilmez."** Yanılır; resmî, hukuki veya sağlıkla ilgili kararlarda mutlaka başka bir kaynakla doğrulayın.

## Bir örnek: güvenli ve güvensiz istem

Güvensiz: "Müşterim Ahmet Kaya'nın 12 Mart tarihli sözleşmesini, TC kimlik numarası ve adresiyle birlikte özetle." Güvenli: "Bir hizmet sözleşmesinin aşağıdaki maddelerini sade bir dille özetle; kişi isimlerini ve kimlik bilgilerini bilerek çıkardım." İkincisinde modelin işi aynı, ama paylaşılan veri çok daha az. Bu küçük alışkanlık, araç ne kadar güvenli olursa olsun riskinizi ciddi biçimde azaltır. Aynı mantığı çocuklarınıza ve iş arkadaşlarınıza da öğretin.

Güvenli kullanım alışkanlıklarını tek yerde toplamak isterseniz [güvenli yapay zeka kullanımı kontrol listesini](@res:safety) indirip hesaplarınızda tek tek uygulayın.

## Önemli çıkarımlar

- Mesajınız sağlayıcının sunucularında işlenir; ne olacağı planınıza ve ayarlarınıza bağlıdır.
- En büyük risk çoğu zaman sizin ne paylaştığınızdır, aracın kendisi değil.
- Eğitim ayarını kapatmak sohbetleri silmez; silme ayrı bir adımdır.
- Geçici sohbet ve bellek ayarları işe yarar ama kısıtlı sürelerle kayıt tutulabilir.
- Hesabınızı iki adımlı doğrulamayla koruyun.
- Yanıtların doğruluğunu da kontrol edin; güvenlik gizlilikle sınırlı değildir.

## Sık sorulan sorular

### ChatGPT konuşmalarımı okuyor mu?

Konuşmalarınız sağlayıcının sistemlerinde işlenir ve ayarlarınıza göre kaydedilebilir veya model geliştirmede kullanılabilir. İnceleme ve kullanım koşulları planınıza ve ayarlarınıza göre değişir. Kesin bilgi için OpenAI'nin güncel gizlilik politikasını ve veri denetimleri sayfasını okuyun.

### Sohbetlerimi silersem tamamen yok olur mu?

Silme davranışı hizmete ve plana bağlıdır. Bazı kayıtlar güvenlik veya yasal gerekçelerle sınırlı süre tutulabilir. Ayrıca bir anıyı silmek, geldiği sohbeti silmez; ikisi için ayrı işlem gerekebilir.

### ChatGPT'ye parola veya kimlik numarası yazabilir miyim?

Hayır, yazmamalısınız. Yapay zekanın size yardım etmek için bu bilgilere ihtiyacı yoktur ve paylaşım gereksiz risk yaratır. Gerekirse değerleri yer tutucuyla değiştirin.

### Kişisel verileri korumak için en önemli ayar hangisi?

Tek bir ayar yoktur ama eğitim ayarı, geçmiş ve bellek yönetimi ile iki adımlı doğrulama birlikte güçlü bir temel oluşturur. Bunların hiçbiri hassas veri paylaşmama alışkanlığının yerini tutmaz.

### İş için ChatGPT kullanmak güvenli mi?

Kurumunuzun politikasına bağlıdır. Müşteri veya gizli verilerle çalışıyorsanız şirketinizin onayladığı plan ve ayarlarla kullanın, onaysız bireysel hesapları kullanmayın. Emin değilseniz BT veya veri koruma sorumlunuza danışın.
