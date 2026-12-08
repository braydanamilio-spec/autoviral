---
id: caching
title: Prompt Caching Mini Projesi: 45 Dakikada Önbellek İsabeti
description: Prompt caching'in çalıştığını kanıtlayan küçük bir betik yazın: önbelleği oluşturun, okuyun, bilerek bozun ve kendi başa baş noktanızı hesaplayın.
date: 2026-11-20
order: 3
resource: caching
related: tokens, context, claude-code
value: Yayımlanmış fiyat çarpanlarından başa baş hesabı, doğru bir cache_control örneği ve isabet oranı için hata ayıklama sırası.
verified: 2026-12-06
sources: Anthropic, Prompt caching|https://platform.claude.com/docs/en/build-with-claude/prompt-caching;;OpenAI, Prompt caching|https://developers.openai.com/api/docs/guides/prompt-caching;;Google Gemini API, Context caching|https://aistudio.google.com/docs/caching;;Anthropic, Context windows|https://platform.claude.com/docs/en/build-with-claude/context-windows
format: mini-project
opening: quote-from-docs
---

Anthropic'in prompt caching belgeleri, kendi cümlelerimizle özetlersek, sağlayıcının isteminizin saklanmış bir önekini yeniden işlemek yerine yeniden kullanabildiğini ve kullanım raporunun ne kadarının yazıldığını, ne kadarının okunduğunu gösterdiğini söylüyor. OpenAI ve Google'ın rehberleri aynı fikri kendi ayrıntılarıyla anlatıyor. Bunu okuyup onaylamak kolay; ama rakamların kendi ekranınızda değiştiğini görmek çok daha iyi.

Bu mini projede küçük bir Python betiği yazacak, dört kez çalıştıracak ve önbelleğin yazılmasını, isabet almasını, bozulmasını ve toparlanmasını izleyeceksiniz. 30 ile 45 dakika ve birkaç kuruşluk API kullanımı yeterli. Ortamda bir Anthropic API anahtarı ve Python 3 gerekir. Yalnızca sohbet uygulamaları kullanıyorsanız önbelleği kendiniz yönetemezsiniz (kullandığınız araçlar arka planda yapıyor olabilir); yine de aşağıdaki zihinsel model uzun istemlerinizi kurgulamanıza yardım eder.

## Neden uğraşmalı? Sorun tek paragrafta

Bir dil modeli her istekte girdinin tamamını okur. 6.000 token'lık talimatı ve 50 token'lık bir müşteri sorusu olan bir destek botu düşünün. Önbellek yoksa günde bin sorunun her biri için model yaklaşık 6.050 token işler ve bunun yüzde 99'u aynıdır. Girdi [token](@guide:tokens) başına faturalanır, uzun girdi ayrıca daha geç işlenir. Önbellekle sağlayıcı, isteminizin **başlangıcının** işlenmiş durumunu sınırlı bir süre saklar. Sonraki istek birebir aynı metinle başlıyorsa o durumu yükler ve yalnızca yeni kısmı işler. Cevap aynı türden cevaptır; önbellek girdinin nasıl işlendiğini ve faturalandığını değiştirir, modelin davranışını değil.

## Altı adımda proje

### Adım 0: Kurulum (5 dakika)

```
pip install anthropic
export ANTHROPIC_API_KEY="anahtarınız"   # koda ya da sohbete asla yapıştırmayın
```

Anthropic'in model listesinden güncel bir model adı seçin ve yanınızda tutun. Model adları değiştiği için aşağıda bilerek yer tutucu kullandık.

**Beklenen sonuç:** `python -c "import anthropic"` hiçbir şey yazmadan temiz biçimde biter.

### Adım 1: Yeterince uzun bir önek kurun (5 dakika)

Sağlayıcılar, önbelleğin devreye girmesi için asgari bir istem uzunluğu ister. Anthropic modele göre 512 ile 4.096 token arasında asgari değerler listeler; daha kısa istemler önbelleksiz ve hatasız işlenir. Bu yüzden sabit kısmı belirgin biçimde uzun yapın. Şunu `cache_test.py` olarak kaydedin:

```python
import sys, time
import anthropic

client = anthropic.Anthropic()  # ANTHROPIC_API_KEY'i ortamdan okur
MODEL = "MODEL_ID_HERE"         # yer tutucu: güncel bir model seçin

SENTENCE = "İadeler, dördüncü bölümde açıklanan politika süresi içinde destek ekibi tarafından incelenir. "
STABLE = "Sen bir destek asistanısın. Bu politikaya uy.\n" + SENTENCE * 400   # uzun, hiç değişmez

def ask(question, prefix=STABLE):
    resp = client.messages.create(
        model=MODEL,
        max_tokens=100,
        system=[{
            "type": "text",
            "text": prefix,
            "cache_control": {"type": "ephemeral"},   # bu bloktan sonra kesme noktası
        }],
        messages=[{"role": "user", "content": question}],
    )
    u = resp.usage
    print("olusturulan:", u.cache_creation_input_tokens or 0,
          "| okunan:", u.cache_read_input_tokens or 0,
          "| onbelleksiz:", u.input_tokens)

mode = sys.argv[1]
if mode == "a":
    ask("Politikayı tek cümleyle özetle.")
elif mode == "b":
    ask("İnceleme süresine ne ad verilir?")
elif mode == "c":   # öneki bilerek bozar
    ask("Politikayı tek cümleyle özetle.", prefix=f"Saat: {time.time()}\n" + STABLE)
```

**Beklenen sonuç:** dosya sözdizimi hatası vermeden çalışır. Sonraki adımdan önce `MODEL_ID_HERE` yerine gerçek bir model adı yazın.

### Adım 2: Önbelleği yazın (5 dakika)

`python cache_test.py a` çalıştırın.

**Beklenen sonuç:** `olusturulan` büyük bir sayıdır (önekinizin boyutu), `okunan` 0'dır, `onbelleksiz` küçüktür (yalnızca sorunuz). Belgelere göre toplam girdi okunan, oluşturulan ve önbelleksiz token'ların toplamıdır. Yazma normal girdiden biraz pahalı olabilir; giriş bileti budur.

### Adım 3: Önbellekten okuyun (5 dakika)

Beş dakika içinde `python cache_test.py b` çalıştırın. Soru farklı ama önek aynı.

**Beklenen sonuç:** `okunan` artık önceki `olusturulan` ile hemen hemen aynı boyuttadır, `olusturulan` 0, `onbelleksiz` küçüktür. Bu bir önbellek isabetidir: uzun kısım için düşük okuma fiyatını ödediniz.

### Adım 4: Bilerek bozun (5 dakika)

`python cache_test.py c` çalıştırın. Bu, en başa değişen bir zaman damgası koyar.

**Beklenen sonuç:** `okunan` yeniden 0'a düşer, `olusturulan` yine büyük olur. Başlangıçtaki küçük bir değişiklik, sonrasındaki her şeyi geçersiz kıldı; çünkü eşleşme başlangıçta olmalı ve karakter karakter aynı olmalıdır (önek eşleşmesi).

Sıra önemlidir; gerçek projelerde şu düzeni koruyun:

```
[ sabit ] sistem talimatları
[ sabit ] başvuru belgeleri
[ sabit ] örnekler
[ değişen ] kullanıcının o anki sorusu
```

Diğer yaygın bozucular: üst kısma konan kullanıcı adı ya da rastgele kimlik, istekler arasında örneklerin ya da araçların yeniden sıralanması, talimatlardaki küçük düzeltmeler ve ortada değişen bir öğe (ilk farktan sonraki her şey yeniden hesaplanır).

### Adım 5: Kendi başa baş noktanızı hesaplayın (5 ile 10 dakika)

Anthropic'in 2026-12-06'da kontrol ettiğimiz yayımlı çarpanlarıyla (varsayılan 5 dakikalık ömür için yazma 1,25x, 1 saatlik seçenek için 2x, çoğu modelde okuma 0,1x; belgeler bazı yeni modeller için daha düşük okuma çarpanları listeler, Opus 5.5 ve Sonnet 5.5 için 0,05x, bu yüzden kendi modelinizin satırını kullanın), maliyet "önek boyutu x temel girdi fiyatı" birimiyle şöyledir:

| Önbellek ömrü içindeki istek sayısı (N) | Önbelleksiz | Önbellekli |
| --- | --- | --- |
| 1 | 1 | 1,25 |
| 2 | 2 | 1,35 |
| 10 | 10 | 2,15 |

Formül `1,25 + 0,1 x (N - 1)`; her isteğin isabet aldığını varsayar. Tek seferlik istemlerde önbellek kaybettirir. İstekler 5 dakikadan seyrek gelirse her biri yeniden yazma bedelini öder; bu durumda 1 saatlik seçenek daha uygun olabilir. Hesabı sağlayıcınızın güncel fiyat listesiyle yenileyin. Diğer sağlayıcılar farklıdır: OpenAI'ın [prompt caching rehberi](https://developers.openai.com/api/docs/guides/prompt-caching), desteklenen modellerde önbelleğin varsayılan olarak açık olduğunu ve önbellekli girdide modele göre yüzde 95'e varan indirim uygulandığını söyler; Google'ın [Gemini önbellek belgeleri](https://aistudio.google.com/docs/caching) ise örtük önbelleği (yazma ek ücreti yok) ve sizin yönettiğiniz açık önbelleği anlatır.

**Beklenen sonuç:** kendi trafiğiniz için önbelleğin kazanmaya başladığı N değeri.

## Çalışmadı mı? Hata ayıklama sırası

Beklediğiniz hâlde `okunan` 0 kalıyorsa şu sırayla gidin:

1. Önek modelin asgari uzunluğunun üstünde mi? Kısa istemler sessizce önbelleğe alınmaz. Daha fazla tekrar cümlesi ekleyip yeniden deneyin.
2. İki isteğin ilk 500 karakterini karşılaştırın. Zaman damgaları ve kimlikler olağan şüphelidir.
3. Araç tanımları ya da sıraları çağrılar arasında değişiyor mu?
4. Çağrılar arasında önbellek ömründen fazla zaman geçti mi? a ve b'yi art arda çalıştırın.
5. `cache_control` bloğu son sabit blokta mı ve iki çağrıda model adı aynı mı?
6. OpenAI'da kullanım ayrıntılarındaki `cached_tokens` değerine bakın ve sabit bir `prompt_cache_key` düşünün; anahtarlar yönlendirmeyi etkiler ama isabeti garanti etmez.

## Derine inin

**Önbellek nereye oturur?** Önbellek, birkaç maliyet kolundan biridir. Kısa istemler her türden token'ı azaltır, küçük modeller token başı fiyatı düşürür, [RAG](@guide:rag) belgenin tamamını göndermeyi önler, geçmişi özetlemek uzun sohbetleri kısaltır. Yaygın bir tasarım; önbellekli sabit bir [sistem istemi](@guide:system-prompts), ilgili belgeler için getirme ve önceki turların kısa özetini birleştirir ([istem alışkanlıkları](@guide:prompts) de burada işe yarar). Önbellekteki token'lar yine de pencerede yer kaplar: önbellek ne ödediğinizi değiştirir, sayılıp sayılmadığını değil. [Bağlam penceresi rehberimize](@guide:context) bakın.

**Ömür ve sınırlar.** Saklanan durum geçicidir, çoğu zaman dakikalarla ölçülür ve yeniden kullanıldıkça tazelenir. Sağlayıcılar işaretleyebileceğiniz önbellek noktası sayısını da sınırlar. Süreler ve asgari değerler sık değişir; modeliniz için güncel belgelere bakın.

**Zaten kullandığınız önbellek.** Birçok kodlama asistanı uzun oturumlar ucuz kalsın diye arka planda önbellek kullanır. Bağlamın başında sabit bir proje tanımı tutmak yeniden kullanımı kolaylaştırır. Proje dosyalarının ve oturumların nasıl işlediğini [Claude Code rehberimizde](@guide:claude-code) bulabilirsiniz.

**Güvenlik ve gizlilik.** Önbellekteki içerik de sizin verinizdir. Sağlayıcının veri saklama koşullarını okuyun ve paylaşılan bir öneke asla kullanıcıya özel sırlar koymayın.

**Bu ne zaman geçerli değil?** Düşük hacimli uygulamalar, asgari uzunluğun altındaki istemler ve trafiği saatlere yayılmış sistemler az fayda görür. Sohbet uygulaması kullanıcıları bunların hiçbirini kontrol edemez. Ayrıca rakamlarımız yayımlı çarpanlardan ve tek bir örnek betikten geliyor; gecikme kıyaslaması yapmadık, kendi ölçümünüzü yapın.

## Önemli çıkarımlar

- Prompt caching, birebir aynı istem önekinin işlenmiş hâlini yeniden kullanır.
- Tekrar eden içerikte maliyeti ve gecikmeyi düşürür; tek seferlik istemde düşürmez.
- Sabit içeriği başa, değişeni sona koyun.
- Bir yazıdaki kesin fiyatlara ya da sürelere güvenmeyin; sağlayıcının güncel belgelerine bakın.
- İsabetlerin gerçekten olduğunu 2 ile 4. adımlardaki gibi kullanım rakamlarından doğrulayın.

Aşağıdaki ücretsiz [prompt caching kontrol listesi](@res:caching) ile istemlerinizi yayına almadan önce denetleyebilirsiniz.

## Kaynaklar

**Son doğrulama: 2026-12-06.**

- [Anthropic: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Google Gemini API: Context caching](https://aistudio.google.com/docs/caching)
- [Anthropic: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

## Sık sorulan sorular

### Prompt caching aldığım cevapları değiştirir mi?

Hayır. Girdinin nasıl işlendiğini ve faturalandığını değiştirir, modele sorulan şeyi değil. Çıktı kalitesinin etkilenmemesi hedeflenir.

### Önbelleğe alınmış bir istem ne kadar kalır?

Sağlayıcıya ve ayarlara göre değişir. Birçok önbellek birkaç dakika kalır ve her kullanımda tazelenir; bazı sağlayıcılar daha uzun seçenekler sunar. Kesin rakamlar için belgelere bakın.

### Kullanmak için geliştirici olmam gerekir mi?

Doğrudan kontrol API erişimi gerektirir. Geliştirici olmayanlar dolaylı yoldan yararlanır; çünkü birçok yapay zeka ürünü önbelleği kendi içinde kullanır.

### Önbellek, modelin beni hatırlaması mıdır?

Hayır. Önbellek, birebir aynı metin üzerinde geçici bir performans iyileştirmesidir; sizin ya da geçmiş sohbetlerinizin belleği değildir.

### Önbellek isabetini ne bozar?

Önekteki her değişiklik: farklı ifade, yeniden sıralanmış içerik, yeni bir zaman damgası, farklı bir model ya da araç listesi. İstemin başını sabit tutun.
