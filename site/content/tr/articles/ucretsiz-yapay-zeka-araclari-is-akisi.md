---
id: free-workflow
title: Ücretsiz Yapay Zeka Araçları: İş Akışı Kontrol Listesi
description: Planlama, araştırma, taslak ve görsel için ücretsiz yapay zeka araçlarını zincirleyen kontrol listesi: limit günlüğü ve ödeme kuralı dahil.
date: 2026-11-25
order: 8
resource: free-workflow
related: prompts, tokens, rag
value: Bir limit günlüğü şablonu ve "öde ya da döndür" kuralı; ikisi de satıcıların kendi güncel limit ve veri kontrolü sayfalarına dayanır.
verified: 2026-12-06
sources: Gemini Notebook (NotebookLM) usage limits|https://support.google.com/notebooklm/answer/17670842;;Gemini Notebook (NotebookLM) plans|https://support.google.com/notebooklm/answer/16213268;;OpenAI, Data controls in ChatGPT|https://help.openai.com/en/articles/7730893-data-controls-faq;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
format: checklist
opening: command-or-code
---

```
Araç | Aşama | Limit türü | Sıfırlanma | Verilerimle eğitiyor mu? | Ticari kullanım uygun mu? | Kaynak URL | Kontrol tarihi
```

Bu tek satır, rehberin en işe yarar alışkanlığıdır: **limit günlüğü**, yani her ücretsiz araç için bir satır. Ücretsiz planlar sık değişir; kalıcı beceri sayıları ezberlemek değil, onları hızla kontrol edebilmektir. Aşağıda tüm iş akışı, her projede baştan sona işaretleyebileceğiniz bir kontrol listesi olarak duruyor: planlama, araştırma, taslak, düzenleme, görseller, yayın. Kesin limit rakamlarını bilerek yazmıyoruz; her satıcının sayfasını açıp bugün ne yazdığını günlüğünüze not edin.

## Kurulum: her projeden önce

- [ ] Limit günlüğünü (yukarıdaki satır) kendi kontrol ettiğiniz düz bir metin dosyasında oluşturun; notlar araçlar arasında taşınabilsin.
- [ ] Kullanacağınız her aracın satırını bir blogdan değil, resmi sayfadan doldurun.
- [ ] Bir aydan eski her satırı, ona güvenmeden önce yeniden kontrol edin.
- [ ] Araç izin veriyorsa eğitim ya da geçmiş kaydını kapatın (aşağıdaki gizlilik grubuna bakın).
- [ ] Hangi aracın hangi aşama için olduğuna önceden karar verin; en güçlü modeli zor adıma saklayın.

## 1. ve 2. aşama: planlama ve araştırma

- [ ] Kendi cümlelerinizle dört satır yazın: hedef, okur kitlesi, biçim ve kısıtlar (uzunluk, teslim tarihi, ton).
- [ ] Bunları genel amaçlı bir asistana yapıştırın ve bir taslak ile cevaplamanız gereken soruları isteyin. [İstem rehberimizdeki](@guide:prompts) alışkanlıkları kullanın: net hedef, bağlam, biçim.
- [ ] Güvenilir kaynaklarınızı Google'ın NotebookLM'i gibi belge tabanlı bir araştırma aracına yükleyin. Bu, [RAG](@guide:rag) fikrinin ürün hâline getirilmiş biçimidir.
- [ ] Özet, karşılaştırma ve alıntıları **yerleriyle birlikte** isteyin, sonra o yerleri açıp bakın.
- [ ] Birincil kaynakları tercih edin: resmi belgeler, makaleler, şirket duyuruları.
- [ ] Kaynağı olmayan her istatistiği doğrulanmamış sayın ve yayımlamayın. Yapay zeka riskini düşünmek için [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) iyi bir birincil kaynaktır.
- [ ] Hızlı değişen her bilginin kontrol tarihini not edin.

## 3. ve 4. aşama: taslak ve düzenleme

- [ ] Asistana taslağı, notlarınızı ve okur kitlesini verin; bir seferde tek bölüm isteyin. Kısa ve net istekler daha az [token](@guide:tokens) harcar.
- [ ] Kendi yazınızdan kısa bir örnek yapıştırıp tonu eşleştirmesini isteyin.
- [ ] Bir limite takılırsanız sonraki bölüm için başka bir araca geçin ya da sıfırlanmayı bekleyin.
- [ ] Düzenlemede rolleri değiştirin: asistan yazar değil editör olsun. Kaynak gereken iddiaları listelemesini, 25 kelimeyi aşan cümleleri bulmasını, jargonu işaretlemesini, isim, tarih ve sayıları kontrol etmesini isteyin.
- [ ] Metni kendiniz yüksek sesle okuyun ve kulağa yanlış gelen yeri düzeltin.
- [ ] Sade bir yazım ve dil bilgisi denetimi çalıştırın.

## 5. ve 6. aşama: görseller ve yayın

- [ ] Üretilen ya da hazır şablon görsellerin ticari kullanım lisansını ve koşullarını kontrol edin.
- [ ] Önemli görsellere alternatif metin (alt text) ekleyin.
- [ ] Gerçek kişilerin yanıltıcı görsellerini üretmeyin.
- [ ] Platform gerektiriyorsa ya da okurlar bilmek isteyecekse yapay zekayla üretilen medyayı belirtin.
- [ ] Gerçekleri ve sayıları kaynaklara karşı doğrulayın; özel ya da gizli bilgi kalmadığından emin olun.
- [ ] Her bağlantıya tıklayın; yapay zeka desteği ve satış ortaklığı gibi açıklamaların yerinde olduğunu doğrulayın.
- [ ] Mümkünse yalnızca yazarın değil, başka bir insanın da okumasını sağlayın.
- [ ] Yayından sonra okurların neyi sorduğunu ya da yanlış anladığını not edin ve bir sonraki planınıza taşıyın.

## Ücretsiz limitleri uzatmak

- [ ] İşi görecek en küçük aracı kullanın.
- [ ] Yeni görevlerde yeni sohbet açın ki eski bağlam birikmesin ([bağlam penceresi rehberine](@guide:context) bakın).
- [ ] Soruları iyi yapılandırılmış tek bir mesajda toplayın.
- [ ] Çıktıyı sınırlayın: "beş madde" ya da "150 kelimeyi geçmesin".
- [ ] Zaten işe yarayan şablonlardan bir istem kütüphanesi tutun.
- [ ] Ağır işleri kota sıfırlanmalarına göre planlayın.

## Gizlilik grubu

- [ ] Her ücretsiz aracın gizlilik ayarlarını okuyun. Ücretsiz hizmetler verileri ücretli ya da kurumsal planlardan farklı işleyebilir.
- [ ] Parolaları, müşteri listelerini, yayımlanmamış mali verileri ya da başka gizli materyalleri incelemediğiniz bir araca yapıştırmayın.
- [ ] Verinin hangi araca girebileceğine dair genel kurallar için [güvenli kullanım rehberimize](@guide:safety) bakın.

## Derinlemesine: birincil kaynaklar ne diyor, ne zaman ödemeli?

**Kontrol: 2026-12-06.** Google'ın yardım sayfaları NotebookLM'i artık "Gemini Notebook" başlığıyla yayımlıyor. [Kullanım limitleri sayfası](https://support.google.com/notebooklm/answer/17670842) ücretsiz "standart" plan için sabit bir sayı vermiyor, kotanın haftalık bir sınıra kadar her 5 saatte yenilendiğini söylüyor ve limitlerin değişebileceği uyarısını yapıyor. [Planlar sayfası](https://support.google.com/notebooklm/answer/16213268) plan olmadan kullanıcı başına 100 not defteri ve not defteri başına 50 kaynak listeliyor. OpenAI'ın [veri kontrolleri sayfası](https://help.openai.com/en/articles/7730893-data-controls-faq), "Improve the model for everyone" ayarının kişisel hesaplarda varsayılan olarak açık olduğunu ve geçmişi koruyarak kapatılabildiğini belirtiyor; veri paylaşımının kişisel ChatGPT Free, Plus ve Pro çalışma alanlarında varsayılan olarak açık olduğunu da anlatıyor. Ürün ürün karşılaştırma için [en iyi ücretsiz yapay zeka araçları](@guide:best-free-ai-tools) yazısına bakın.

**Karar kuralı: ne zaman ödemeli?** Yalnızca üçü de geçerliyse ödeyin: aynı limit sizi en az haftada bir engelliyor, görev size kazanç sağlıyor ya da para tasarrufu getiriyor ve o aşamayı karşılayan ücretsiz bir alternatif yok. Aksi hâlde araçları aşamaya göre döndürün. Ödünleşim: döndürmek kopyala-yapıştır zamanına mal olur ve notlarınızın kendi kontrol ettiğiniz düz bir dosyada durmasını gerektirir.

**Tuzaklar**

- Bir blogda alıntılanan limite güvenmek. Sayılar haftalar içinde eskir; satıcının sayfasını açın.
- Bazı hizmetlerde geri bildirim düğmeleri neyin eğitime uygun sayılacağını değiştirebilir. Yalnızca düğmenin adına değil, ayar sayfasına bakın.
- Müşteri ya da iş ortağı materyalini ücretsiz bir tüketici hesabına karıştırmak.
- Asistanın ürettiği bir sayıyı kaynağını açmadan yayımlamak.

**Bu öneriler ne zaman geçerli değil?** İşveren ya da okul hesabıyla çalışıyorsanız yukarıdaki tüketici kuralları yerine kurumun koşulları ve veri kontrolleri geçerlidir; yöneticinize sorun. Denetim izi ya da garantili limit isteyen ekipler iş planlarına bakmalıdır.

Her proje için yeniden kullanabileceğiniz hazır liste için aşağıdaki ücretsiz [iş akışı kontrol listesini](@res:free-workflow) indirin.

## Önemli çıkarımlar

- Araçları aşamaya göre zincirleyin: planlama, araştırma, taslak, düzenleme, görseller, yayın.
- Resmî sayfalardan doldurduğunuz bir limit günlüğü tutun ve ayda bir yeniden kontrol edin.
- Yapay zekayı taslak ve düzenleme yardımcısı sayın, doğruluk kaynağı değil.
- Her aracı değil, kanıtlanmış tek bir darboğazı ödeyin.
- Gizliliği koruyun ve uygun yerlerde yapay zeka desteğini belirtin.

### Kaynaklar

**Son doğrulama: 2026-12-06.**

- [Gemini Notebook (NotebookLM) kullanım limitleri](https://support.google.com/notebooklm/answer/17670842)
- [Gemini Notebook (NotebookLM) planları](https://support.google.com/notebooklm/answer/16213268)
- [OpenAI, ChatGPT'de veri kontrolleri](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

## Sık sorulan sorular

### En iyi ücretsiz yapay zeka aracı hangisi?

Tek bir en iyi araç yok. Farklı asistanlar farklı görevlerde güçlüdür ve ücretsiz planları ile modelleri sık değişir. Kendi görevlerinizde iki veya üçünü deneyin, size uyanları tutun.

### Yapay zekayla üretilen içeriği ticari olarak kullanabilir miyim?

Çoğu zaman evet, ancak bu her aracın koşullarına, yerel mevzuata ve yayımladığınız platforma bağlıdır. Lisans şartlarını okuyun ve gerektiğinde yapay zeka kullanımını belirtin.

### Yanlış bilgiden nasıl kaçınırım?

Kaynak isteyin, kaynakları açın, birincil belgelerle çapraz kontrol yapın ve doğrulanmamış istatistikleri asla yayımlamayın. Modeller yanlışken bile kendinden emin görünebilir.

### Ücretsiz planlar verilerimi korur mu?

Zorunlu değil. Koşullar değişiklik gösterir. Gizlilik ayarlarını kontrol edin ve gizli materyal yapıştırmaktan kaçının.

### Proje ortasında ücretsiz kullanımım biterse ne yapmalıyım?

Notlarınızı düz bir dosyaya kaydedin, sonraki adım için başka bir araca geçin veya sıfırlanmayı bekleyin. Aşamalı planlama bunu kolaylaştırır.
