---
id: ai-for-small-business
title: Küçük İşletmeler İçin Yapay Zeka: Başlangıç Planı
description: Küçük işletmeler için yapay zeka aracı seçme planı: daha hızlı müşteri yanıtı, daha az evrak işi, net sınırlar ve kendi sesinizi korumak.
date: 2027-01-05
publish_at: 2027-01-05T06:00
order: 116
category: workflows
tags: küçük işletme|müşteri hizmetleri|verimlilik
tagkeys: small-business|customer-service|productivity
flow: İşleri listeleyin>Tek araç seçin>Ses kurallarınızı yazın>Gerçek örneklerle deneyin>Haftalık gözden geçirin
glance: En uygun=Tek kişilik ve çok küçük ekipler|Başlangıç=Yanıt taslakları ve SSS|Ana kural=İnsan gönderir, yapay zeka taslak yazar
anchors: küçük işletmeler için yapay zeka araçları|küçük işletmede yapay zeka|esnaf için yapay zeka|küçük dükkan için yapay zeka
sources: FTC: Crackdown on deceptive AI claims (Sept 2024)|https://www.ftc.gov/news-events/news/press-releases/2024/09/ftc-announces-crackdown-deceptive-ai-claims-schemes;;Gemini Apps Help|https://support.google.com/gemini/answer/13275745;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework;;Building effective agents (Anthropic)|https://www.anthropic.com/research/building-effective-agents
related: automation, safety, faq-chatbot, best-free-ai-tools, prompts
level: Başlangıç
verified: 2026-12-02
value: Bilgi sayfası korumalı kopyalanabilir bir müşteri yanıtı istemi, taslak ile otomatik gönderim karar tablosu ve varsayımları belirtilmiş bir zaman tasarrufu hesabı.
format: decision-tree
opening: definition-contrast
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

**Küçük işletmeler için yapay zeka araçları**, şirketinizi yöneten bir robot değildir. Zaten yaptığınız işlerin daha hızlı bir ilk taslağıdır: yazacağınız yanıt, gireceğiniz ürün açıklaması, derleyeceğiniz notlar. Aşağıdaki her şeyi bu fark belirler; çünkü taslak müşteriye ulaşmadan kontrol edilebilir, özerk bir eylem ise geri gönderilemez.

Bu yüzden bu rehber bir araç listesi değil, bir karar ağacıdır. Durumunuzdan başlayın, evet ya da hayır deyin ve bedelleriyle birlikte bir öneriye varın. Ürün adları, planlar ve fiyatlar sık değişir; bir şeye ödeme yapmadan önce her satıcının güncel sayfalarına bakın.

## Adım 1: iş nedir?

Sırayla cevaplayın. İlk "evet"te durun.

- **Neredeyse aynı mesajı tekrar tekrar mı yazıyorsunuz (yanıtlar, ilanlar, gönderi metinleri)?**
  - Evet: A koluna, yanıt taslaklarına gidin.
- **Bilgiyi uygulamalar arasında elle mi taşıyorsunuz (mesajları tabloya, siparişleri klasöre)?**
  - Evet: B koluna, otomasyona gidin.
- **Yalnızca birkaç bilgi bulmak için uzun belgeler mi okuyorsunuz (tedarikçi şartları, raporlar)?**
  - Evet: C koluna, özetlere gidin.
- **İş hukuk, finans, sağlık ya da güvenlik iddiasıyla mı ilgili (sözleşme, vergi, alerji)?**
  - Evet: D koluna gidin, işi nitelikli bir insanda tutun.
- **Hiçbiri değil mi?**
  - En çok saat yiyen işi seçip üç soruyu tekrar sorun. Hiçbir şey tekrarlı değilse henüz bir araca ihtiyacınız yok.

### A kolu: yanıt taslakları

1. **Haftada bir avuçtan fazla benzer mesaj alıyor musunuz?**
   - Hayır: e-postanızdaki bir hazır yanıt klasörü daha basit ve ücretsizdir. Burada durun.
   - Evet: devam edin.
2. **Tek sayfalık bir bilgi sayfası yazabilir misiniz (kargo, iade, malzemeler, saatler, SSS)?**
   - Hayır: önce onu yazın. Onsuz asistan bilgi uydurur. Nedenini [yapay zeka halüsinasyonları](@guide:hallucination) rehberimiz açıklar.
   - Evet: devam edin.
3. **Yanlış bir cevap pahalıya mı patlar (iade, fiyat, söz, güvenlik)?**
   - Evet: yalnız taslak, gönderen sizsiniz.
   - Hayır: ilk birkaç hafta taslakla çalışın; otomatik gönderimi yalnızca temiz bir dönemden sonra, kargo takip bağlantısı yanıtları için düşünün.

Kurulum altı adımdır: geçmişteki en iyi yanıtlarınızdan on ila yirmi tane toplayın, beş ses kuralı yazın, bilgi sayfasını yazın, hepsini yeniden kullanılabilir tek istemde birleştirin, eski mesajlarda deneyin ve taslak kipinde yayına alın. İstem aşağıdaki "Derine inin" bölümünde.

### B kolu: otomasyon

1. **Bu adım sıralama, etiketleme ya da kayıt tutma mı?** İyi bir otomasyon hedefidir. Yeni başlayanlar için yapay zeka otomasyonu girişimiz ve n8n başlangıç eğitimimiz uygulamaları görsel olarak bağlamayı gösterir.
2. **Bu adım bir şey gönderiyor, iade ediyor, fiyat değiştiriyor ya da tarih sözü veriyor mu?** Önüne bir insan onayı adımı koyun. Anthropic'in [etkili ajanlar kurma](https://www.anthropic.com/research/building-effective-agents) yazısı basit başlamayı ve özerkliği yalnızca açıkça karşılığını verdiğinde eklemeyi önerir; bu, her müşterinin önemli olduğu bir işe uygundur.

### C kolu: özetler

Bilgileri bulmak için bir asistan kullanın (örneğin Google'ın [Gemini Uygulamaları Yardımı](https://support.google.com/gemini/answer/13275745) sayfasında karmaşık konuları özetleyebildiğini anlattığı Gemini), sonra önemli olanları asıl belgeden doğrulayın. Her bilginin geldiği bölümü belirtmesini ve bir şey eksikse "belirtilmemiş" yazmasını isteyin.

### D kolu: hukuki, mali ya da güvenlik ağırlığı

Kararı nitelikli bir kişide bırakın. Yapay zeka en fazla ona soracağınız soruları hazırlamanıza yardım eder. Doğru önerinin "otomatikleştirmeyin" olduğu tek kol budur.

## Adım 2: hangi araç kategorisi?

| Cevabınız | Kategori | Bedeli |
| --- | --- | --- |
| Taslak, yeniden yazma, özetleme | Genel yapay zeka asistanı | Esnek, ama bilgileri siz verip çıktıyı kontrol edersiniz |
| Uygulamalar arası veri taşıma | Otomasyon kurucu | Tıklama kazandırır, kurulum ve bozulabilecek yeni bir parça ekler |
| Yapay zekası yerleşik e-posta, belge ya da mağaza platformu zaten kullanıyorsunuz | Yerleşik özellikler | En az kurulum, ifade üzerinde en az denetim |
| Gönderi metni, düzen, görsel fikri | Yazı ve tasarım yardımcıları | Hızlı fikir, sıradan sonuç riski |

[Ücretsiz yapay zeka araçları derlememiz](@guide:best-free-ai-tools) para ödemeden birkaçını denemek için mantıklı bir yerdir; [ChatGPT, Claude ve Gemini karşılaştırması](@guide:compare) de başlıca asistanların üslup farklarını gösterir. Seçmeden önce ikisini aynı gerçek görevde deneyin.

## Derine inin: yanıt istemi, gönderme kuralı ve başa baş hesabı

Bunu herhangi bir asistana yapıştırın, açılı ayraçlı yerleri değiştirin ve bilgi sayfasını kısa ve güncel tutun.

```text
<SHOP NAME> için e-posta yanıtı taslakları yazıyorsun.
SES: <5 madde: selamlama, sevilen sözcükler, kaçınılacak sözcükler, en fazla uzunluk, imza>
BİLGİLER (kullanabileceğin tek kaynak):
<kargo süreleri, iade, malzemeler, saatler, SSS cevapları>
KURALLAR:
- Yalnızca BİLGİLER'i kullan. Cevap orada yoksa şunu yaz: "[CHECK: <eksik olan>]".
- Asla teslim tarihi, para iadesi ya da indirim sözü verme.
- Alerji, güvenlik ya da hukuki iddialardan asla söz etme; "[OWNER: safety question]" yaz.
- <120> kelimenin altında tut.
MÜŞTERİ MESAJI:
<adı ve adresi çıkarılmış mesajı yapıştır>
```

Bir taslak siz olmadan ne zaman çıkabilir?

| Mesaj türü | Yalnız taslak | Otomatik gönderim olur mu? |
| --- | --- | --- |
| Takip bağlantılı sipariş durumu | Başlangıçta evet | Belki, haftalarca temiz taslaktan sonra |
| İade, fiyat, özel sipariş | Evet | Hayır |
| Güvenlik, alerji, hukuk, şikayet | Evet, ve elle yeniden yazın | Hayır |
| Yeni ya da kızgın müşteri | Evet | Hayır |

Yerine kendi sayılarınızı koymanız gereken varsayımlarla bir başa baş hesabı: günde 20 mesaj yanıtlıyorsanız ve taslak, düzenlemeden sonra mesaj başına 2 dakika kazandırıyorsa, günde yaklaşık 40 dakika eder. Kendi saat ücretinizi koyun, plan fiyatını ve bilgi sayfasını güncellemeye haftada harcadığınız 15 dakikayı çıkarın. Bir ay sonunda sonuç açıkça olumlu değilse ücretsiz planı kullanın ya da bırakın. Bu sayılar bir örnektir, bizim yaptığımız bir ölçüm değil.

İzlemeye değer hata biçimleri:

- **Bayat bilgi sayfası.** Asistan geçen sezonun iade politikasını seve seve alıntılar. Sayfaya tarih koyun ve ayda bir gözden geçirin.
- **Tüm yazışma zincirini yapıştırmak.** Eski mesajlarda adres ve sipariş ayrıntıları olabilir. Önce kırpın.
- **Ses kayması.** Çok düzenlemeden sonra istem çelişkili hale gelir. Ayda bir yeniden okuyun.
- **İlanlarda abartı.** Taslak ürün metni, destekleyemeyeceğiniz faydalar ekleyebilir. Her iddiayı kontrol edin.

Sesinizi korumak için her mesaja yalnızca sizin bileceğiniz bir ayrıntı ekleyin, istemde sürekli güncellenen bir "asla deme" listesi tutun ve her taslağı bir kez sesli okuyun.

**Bu ne zaman geçerli değil?** Sağlık ya da finans kayıtları gibi düzenlemeye tabi veriler işliyorsanız veya yanlış bilginin birine zarar verebileceği ürünler satıyorsanız, herhangi bir yapay zeka adımından önce profesyonel destek alın. Haftada yalnızca bir avuç mesaj alıyorsanız hazır yanıtlar daha basittir.

## Gizlilik, dürüstlük ve kurallar

Bir araca bir şey yapıştırmadan önce, veri işleme şartlarını kontrol etmediyseniz adları, adresleri ve ödeme bilgilerini çıkarın. Gizlilik ayarlarını okuyun (sohbetlerin ürünü geliştirmek için kullanılıp kullanılmadığı dahil) ve asla parola ya da kart numarası yapıştırmayın. Pazarlama için, ABD Federal Ticaret Komisyonu [aldatıcı yapay zeka iddialarına karşı işlem başlatmıştır](https://www.ftc.gov/news-events/news/press-releases/2024/09/ftc-announces-crackdown-deceptive-ai-claims-schemes). Genel ilke şudur: cümleyi yapay zeka yazsa da yazmasa da, ürün ya da hizmetinizin yapabileceklerine dair iddialar doğru olmalıdır. Kurallar ülkeye ve sektöre göre değişir. [Yapay zekayı güvenli kullanma](@guide:safety) rehberimiz günlük alışkanlıkları ele alır; [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) ise riske daha resmi bakış için ücretsiz bir başvuru kaynağıdır. Daha keskin talimatlar için [istem yazma rehberine](@guide:prompts) ve prompt mühendisliği rehberine bakın.

## İşe yaradığını nasıl anlarsınız

Bir ay boyunca iki sayıyı izleyin: ilk yanıta kadar geçen süre ve her taslağı düzenlemeye harcanan saniye. Taslaklar ağır yeniden yazım istiyorsa aracı suçlamadan önce bilgi sayfasını ve ses kurallarını düzeltin. Kazanılan zaman küçükse başka bir iş deneyin. Her seferinde tek bir şeyi değiştirin.

Uygulamaya hazır mısınız? Ücretsiz [yapay zeka iş akışı kontrol listemizi](@res:free-workflow) indirin; ilk işinizi, aracınızı ve inceleme adımınızı tek oturuşta haritalandırın.

## Önemli çıkarımlar

- Araç listesinden değil, tekrarlı, metin ağırlıklı, düşük riskli işlerden başlayın.
- Asistana bir bilgi sayfası ve ses kuralları verin; bilmediğini işaretlemesini söyleyin.
- Yapay zekayı taslak ve sıralama için kullanın; gönderme, iade ve sözleri insanda tutun.
- Müşteri verisini koruyun ve yayımladığınız her iddiada dürüst olun.
- Gerçek sonucu görmek için ilk yanıt süresini ve düzenleme emeğini izleyin.
- Araçlar sık değiştiği için güncel fiyat ve özellikleri kontrol edin.

## Sık sorulan sorular

### Küçük işletme için en iyi yapay zeka araçları hangileri?

Tek bir en iyi seçenek yoktur. Genel asistanlar taslak ve özet için güçlüdür, otomasyon kurucular uygulamalarınızı bağlar, yerleşik yapay zeka özellikleri kurulum zamanı kazandırır. Ücretsiz deneyebileceğiniz bir asistanla başlayın ve onu kendi gerçek görevlerinizde değerlendirin.

### Yapay zeka müşterilerime otomatik yanıt verebilir mi?

Verebilir, ama çoğu küçük işletme için önce taslak, sonra onay yaklaşımı daha güvenlidir. Otomatik yanıtlar yanlış bilgi verebilir ya da tutamayacağınız sözler verebilir. Asistan bilgi sayfanızdan taslak hazırlasın, bir insan göndersin.

### Müşteri bilgilerini yapay zeka araçlarına girmek güvenli mi?

Ancak aracın gizlilik şartlarını ve ayarlarını kontrol ettikten ve tam ad, adres, ödeme bilgisi gibi gereksiz her şeyi çıkardıktan sonra. Asla parola ya da kart numarası yapıştırmayın. Şüphedeyseniz metni önce anonimleştirin.

### Küçük işletmede yapay zeka kullanmak ne kadara mal olur?

Pek çok asistan ücretsiz plan sunar; ücretli planlar daha yüksek sınırlar ve ek özellikler getirir. Fiyatlar ve sınırlar sık değişir; her satıcının güncel fiyat sayfasına bakın. Ücretsiz başlayın, kazanılan zamanı ölçün ve yalnızca açıkça karşılığını veriyorsa yükseltin.

### Yapay zeka işletmemin sesini sıradanlaştırır mı?

İlk taslağı olduğu gibi kabul ederseniz evet. Asistana ses kurallarınızı ve gerçek örnekler verin, her mesaja kişisel bir ayrıntı ekleyin ve göndermeden önce düzenleyin. Böyle kullanıldığında kişiliğinizin yerini almadan yazmanızı hızlandırır.
