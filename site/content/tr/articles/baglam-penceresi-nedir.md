---
id: context
title: Bağlam Penceresi Sorunları: Yapay Zeka Neden Unutuyor?
description: Bağlam penceresi sorunlarını giderin: unutulan talimat, bozulan cevaplar, "çok uzun" hatası ve gözden kaçan bilgi için sıralı nedenler ve çözümler.
date: 2026-11-19
order: 2
resource: context
related: tokens, caching, claude-code
value: Birincil kaynaklara bağlı bir bağlam bütçesi formülü, uzun belgeler için istem şablonu, konum testi ve hata biçimleri listesi.
verified: 2026-12-06
sources: Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows;;Anthropic, Prompting best practices (long context)|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Liu et al., Lost in the Middle|https://arxiv.org/abs/2307.03172;;OpenAI Help, What are tokens and how to count them|https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them
format: troubleshooting
opening: mistake
---

Uzun yapay zeka sohbetlerinde en sık yapılan hata, suçu modele atmaktır. "Söylediğimi unuttu" cümlesi dikkatsizlik gibi geldiği için insanlar aynı şeyi daha yüksek sesle tekrarlar. Oysa çoğu durumda model hiçbir şeyi unutmamıştır; metin ya masasına hiç gelmemiştir ya da o kadar derine gömülmüştür ki neredeyse sayılmamıştır. Bu masanın adı **bağlam penceresi**dir: bir modelin aynı anda dikkate alabileceği en yüksek metin miktarı ve ölçü birimi [token](@guide:tokens). Model turlar arasında sizi hatırlamaz; her cevap, ona yeniden verilen metinden yazılır ve pencere, bu girdi artı yazılacak cevabın boyut sınırıdır.

Bu sayfa belirtiye göre düzenlendi. Kendi belirtinizi bulun, olası nedenleri sıralı okuyun, hızlı kontrolü yapın, sonra çözümü uygulayın.

## Belirti dizini

| Gördüğünüz | En olası neden | Bölüm |
| --- | --- | --- |
| İlk talimatımı unuttu | Eski mesajlar atıldı ya da gömüldü | Belirti 1 |
| Sohbet uzadıkça cevaplar bulanıklaşıyor | Dağınık pencerede dikkat dağılıyor | Belirti 2 |
| "Çok uzun" ya da 400 hatası | Girdi artı cevap pencereyi aşıyor | Belirti 3 |
| Yapıştırdığım bilgiyi görmedi | Bilgi çok uzun girdinin ortasında | Belirti 4 |
| Sohbet yavaş ve pahalı | Her turda her şey yeniden gönderiliyor | Belirti 5 |

## Belirti 1: "Başta söylediğimi unuttu"

**Olası nedenler, sıralı**

1. Pencere dolunca uygulama en eski mesajları sessizce attı. Ürünler dolu pencereyi üç yoldan biriyle ele alır: reddeder, eski mesajları atar ya da eski kısımları özetleyip özeti tutar.
2. Talimat duruyor ama sonraki birçok mesajın altında gömülü.
3. Bir "bellek" özelliği, onunla yarışan başka metin ekledi. Bellek seçilmiş bilgileri saklar ve sonraki sohbetlere yeniden ekler; yani her seferinde pencereden yer harcar.

**Nasıl doğrularsınız.** Şunu sorun: "İlk talimatımı sözcüğü sözcüğüne alıntıla." Alıntılayamıyorsa metin gitmiştir (neden 1). Alıntılıyor ama uymuyorsa neden 2'den şüphelenin.

**Çözüm.** Kilit kuralları yakın bir mesajda yeniden yazın, kuralları kısa tutun ve ürün izin veriyorsa kalıcı kuralları [sistem istemine](@guide:system-prompts) koyun. Uzun projelerde özetle yeni sohbet açın: "Kararlarımızı, açık sorularımızı ve kısıtlarımızı 200 sözcüğün altında özetle." Bu, elle yapılan bağlam sıkıştırmasıdır ve her uygulamada çalışır.

## Belirti 2: "Sohbet uzadıkça cevaplar kötüleşiyor"

**Olası nedenler, sıralı**

1. Dağınıklık. Eski ve yarı ilgili metin, güncel sorunuzla dikkat için yarışır. Anthropic'in belgeleri bunu "context rot" diye tanımlar: token sayısı arttıkça doğruluk ve hatırlama düşer.
2. Erken ve geç talimatlar arasındaki çelişkiler.
3. Sohbete yapıştırılıp hiç temizlenmeyen büyük araç ya da arama çıktıları.

**Nasıl doğrularsınız.** Son sorunuzu, yalnızca gereken bilgilerle yepyeni bir sohbete yapıştırın. Cevap belirgin biçimde iyiyse sorun dağınıklıktı.

**Çözüm.** Yeni görev, yeni sohbet. Yanınıza yalnızca kısa bir özet alın. Doldurabildiğiniz için pencereyi doldurmayın: büyük pencere daha fazla materyal eklemenize izin verir ama her turda daha yavaş ve pahalı olabilir.

## Belirti 3: "Mesaj çok uzun" ya da API 400 hatası

**Olası nedenler, sıralı**

1. Yalnızca girdi pencereyi aşıyor.
2. Girdi sığıyor ama girdi artı ayrılan cevap payı sığmıyor.
3. Saymadığınız gizli girdi: sistem istemi, araç tanımları, getirilen belgeler, görseller, düşünme token'ları.

**Nasıl doğrularsınız.** Tahmin yerine sağlayıcınızın aracıyla sayın. Kaba bir fikir için OpenAI'ın [token yardım makalesi](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them) 100 token'ı yaklaşık 75 İngilizce sözcük sayar; yani 100.000 token yaklaşık 75.000 sözcük mertebesindedir. Boyutlar modele ve plana göre değişir: Anthropic'in [bağlam penceresi belgeleri](https://platform.claude.com/docs/en/build-with-claude/context-windows) bazı modellerde 1 milyon, bazılarında 200.000 token'a kadar çıktığını söyler. Kullandığınız modelin kendi değerine bakın. Türkçe metinde İngilizceden daha fazla token çıkması beklenir; ölçün.

**Çözüm.** Tüm dosyayı değil ilgili dilimi gönderin: yalnızca 3. bölüm önemliyse 3. bölümü yapıştırın, kod için tüm depo yerine bir fonksiyonu ve doğrudan bağımlılıklarını verin. Büyük belge koleksiyonlarında [RAG](@guide:rag) ilgili pasajları sizin yerinize bulur. Pencereyi aşıran cevap payıysa istenen cevap uzunluğunu düşürün.

## Belirti 4: "Yapıştırdığım bilgiyi görmezden geldi"

**Olası nedenler, sıralı**

1. Konum. Liu ve ark.'nın ["Lost in the Middle"](https://arxiv.org/abs/2307.03172) çalışması, modellerin uzun girdinin ortasındaki bilgiyi başındaki ya da sonundakinden daha az güvenilir kullandığını bulmuştur.
2. Soru, atıfta bulunduğu materyalden uzakta duruyor.
3. Bilgi belirsizdi ya da sorudakinden farklı ifade edilmişti.

**Nasıl doğrularsınız.** Aşağıdaki "Derine inin" bölümündeki konum testini çalıştırın. Yaklaşık 10 dakika sürer ve kendi modeliniz için kanıt verir.

**Çözüm.** Uzun materyali başa, soruyu sona koyun, soruyu sonda yeniden yazın ve modelden dayandığı pasajı alıntılamasını isteyin. Şablon aşağıda.

## Belirti 5: "Sohbet yavaş ve pahalı"

**Olası nedenler, sıralı**

1. Her turda konuşmanın tamamı yeniden gönderiliyor; maliyet ve gecikme sohbet uzunluğuyla büyür.
2. Bir ajan döngüsünün her turunda büyük araç çıktıları yeniden gönderiliyor ([ajan rehberimize](@guide:agents) bakın).
3. Uzun ve değişmeyen bir önek her seferinde yeniden hesaplanıyor.

**Nasıl doğrularsınız.** API'nin döndürdüğü ya da uygulamanın gösterdiği kullanım rakamlarına bakın. Girdi token'ları her turda artıyorsa neden 1 doğrulanır.

**Çözüm.** Geçmişi özetleyin, araç sonuçlarını kırpın ve sağlayıcı destekliyorsa sabit metni [istem önbellekleme](@guide:caching) ile yeniden kullanın. Önbellek ne ödediğinizi değiştirir; metnin pencereye sayılıp sayılmadığını değil.

## Derine inin

**Bütçe formülü.** Kullanılabilir girdi = pencere - ayrılan çıktı payı - sistem istemi - araç tanımları. İstekteki her şey sayılır: araç sonuçları, görseller ve birçok modelde düşünme token'ları. Varsayımsal örnek: 200.000'lik pencere, cevap için ayrılan 8.000, sistem istemi 2.000, araçlar 3.000 token ise belgeler ve geçmiş için yaklaşık 187.000 token kalır. Önbelleğe alınmış önekler de pencerede yer kaplar.

**Sınır davranışı (Anthropic API, kendi belgelerine göre).** Yalnızca girdi pencereyi aşarsa API 400 hatası verir. Daha yeni modellerde girdi artı en yüksek çıktı pencereyi aşabilir ve üretim ayrı bir durdurma nedeniyle sona erer. Diğer sağlayıcılar farklıdır; deneyin.

**Uzun belgeler için şablon.** Materyal önce, soru en sonda:

```
<documents>
  <document><source>[dosya adı]</source><document_content>[metin]</document_content></document>
</documents>
<instructions>[kurallar, çıktı biçimi, "dayandığın pasajı alıntıla"]</instructions>
<question>[sorunuz, burada sonda yeniden yazılmış]</question>
```

Anthropic'in [istem yazma rehberi](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), 20.000 token ve üzeri girdiler için bu sırayı önerir ve kendi testlerinde sonda sorunun kaliteyi artırabildiğini bildirir. Bunu kendi işinizde doğrulayacağınız bir ipucu sayın.

**Konum testi (10 dakika).** Uzun bir belge ve içindeki bildiğiniz bir bilgiyi seçin. Aynı soruyu bilgi başta, ortada ve sonda olacak şekilde sorun; her birini üç kez çalıştırıp isabetleri yazın.

| Bilginin konumu | 1. deneme | 2. deneme | 3. deneme |
| --- | --- | --- | --- |
| Baş | | | |
| Orta | | | |
| Son | | | |

Bu, kendi modeliniz için kendi kanıtınızdır; yazımızda bir kıyaslama sonucu yayımlamıyoruz.

**Hata biçimleri:**

- Sohbet uygulamalarında sessiz kırpma yüzünden kuralların kaybolması.
- Bir ajanın her turunda dev araç çıktılarının yeniden gönderilmesi.
- Bellek özelliklerinin gizlice metin eklemesi.

**Bu ne zaman geçerli değil?** Kısa sohbetlerde ve küçük dosyalarda bunların hiçbiri önemli değildir. Sağlayıcınız eski turları sunucu tarafında özetliyorsa, kendi çözümünüzü kurmadan önce nasıl çalıştığına bakın. Kodlama oturumlarında proje dosyalarının ve oturumların pencereyi nasıl kullandığı [Claude Code rehberimizde](@guide:claude-code) anlatılıyor.

## Önemli çıkarımlar

- Bağlam penceresi, modelin aynı anda işleyebileceği en yüksek token sayısıdır; girdi ve çıktı birlikte sayılır.
- Talimatlar, geçmiş, dosyalar, araç sonuçları ve cevap aynı alanı paylaşır.
- Uzun sohbetler sınıra gelmeden de bozulabilir; odaklı tutun.
- Özetler, yeni sohbetler, hedefli alıntılar ve önbellekleme başlıca çözümlerdir.
- Pencere boyutları sık değişir; tam modelinizin belgelerine bakın.

Aşağıdaki ücretsiz [bağlam penceresi kontrol listesi](@res:context), büyük bir belge yapıştırmadan ya da uzun bir sohbeti sürdürmeden önce izleyeceğiniz kısa bir rutin verir. İstem yapısı için [istem alışkanlıklarımıza](@guide:prompts) bakabilirsiniz.

**Kaynaklar (kontrol: 2026-12-06)**

- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Anthropic: Prompting best practices (uzun bağlam)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Liu ve ark., Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)
- [OpenAI: What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)

## Sık sorulan sorular

### Bağlam penceresi, modelin belleğiyle aynı şey mi?

Kabaca, o anki cevap için modelin kısa süreli çalışma belleğidir; uzun süreli depolama değildir. Bazı uygulamalardaki bellek özellikleri, kaydedilmiş bilgileri pencereye yeniden ekleyen ayrı bir katmandır.

### Daha büyük bağlam penceresi her zaman daha iyi cevap verir mi?

Hayır. Büyük pencere daha fazla materyal eklemenize izin verir; ama çok uzun girdiler daha yavaş, daha pahalı olabilir ve bazen ortadaki ayrıntıları kullanmada daha az güvenilirdir. Odaklı bağlam genellikle kazanır.

### Yapay zeka ilk talimatımı neden unuttu?

Ya konuşma pencereyi aştı ve en eski mesajlar atıldı ya da talimat sonraki birçok mesajın arasında kayboldu. Önemli kuralları yeniden belirtin ve sohbetleri kısa tutun.

### Pencerenin ne kadarını kullandığımı nasıl görebilirim?

Bazı uygulamalar ve API'ler kullanımı gösterir. Göstermiyorsa token başına yaklaşık dört karakter kuralıyla tahmin edin ya da sağlayıcınızın token sayacını kullanın.

### Pencereyi büyütebilir miyim?

Kendi başınıza hayır; bu modelin ve bazen planınızın bir özelliğidir. Yapabileceğiniz şey onu daha verimli kullanmak ya da daha büyük pencereli bir model seçmektir.
