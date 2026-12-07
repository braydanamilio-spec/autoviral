---
id: ai-glossary
title: Yapay Zeka Sözlüğü: Sık Geçen Terimler Sade Anlatımla
description: Sık duyulan yapay zeka terimleri sade Türkçeyle ve ne yaptığınıza göre gruplanmış bir sözlükte; kulağınıza çalınan jargon artık engel olmasın.
date: 2027-01-14
publish_at: 2027-01-14T06:00
order: 123
category: basics
tags: sözlük|jargon|yeni başlayanlar
tagkeys: glossary|jargon|beginners
flow: Bir terim duyun>Grubunu bulun>Sade anlamını okuyun>Bir kez deneyin>Tekrar kullanın
glance: Kapsanan terim=Yaklaşık 30 temel sözcük|Gruplama=Ne yaptığınıza göre|En uygun=Yeni başlayanlar ve toplantıya girenler
anchors: yapay zeka sözlüğü|yapay zeka terimleri|yapay zeka jargonu|yeni başlayanlar için yapay zeka terimleri
sources: Google Machine Learning Glossary|https://developers.google.com/machine-learning/glossary;;Anthropic Docs: Glossary|https://platform.claude.com/docs/en/about-claude/glossary;;OpenAI Docs: Prompt engineering|https://developers.openai.com/api/docs/guides/prompt-engineering;;NIST AI Risk Management Framework|https://www.nist.gov/itl/ai-risk-management-framework
related: tokens, context, ai-translation, local-llm, agents, hallucination
level: Başlangıç
verified: 2026-12-02
value: Göreve göre gruplanmış sade bir yapay zeka sözlüğü; RAG, ince ayar ve istem yazma arasında karar tablosu ve gerçek paraya mal olan jargon tuzakları listesi.
format: glossary
opening: number-from-a-source
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

NIST, Yapay Zeka Risk Yönetimi Çerçevesi'nin 1.0 sürümünü 26 Ocak 2023'te NIST AI 100-1 belgesi olarak yayımladı. Bir buçuk yıl sonra, 26 Temmuz 2024'te ayrı bir Üretken Yapay Zeka Profili, NIST-AI-600-1'i ekledi ([NIST AI RMF sayfası](https://www.nist.gov/itl/ai-risk-management-framework)). Hükümetler bile kurallarda anlaşmadan önce ortak bir söz dağarcığına ihtiyaç duydu. Bu **yapay zeka sözlüğü** size aynı şeyi küçük ölçekte veriyor: yaklaşık 30 gündelik terim, alfabetik sırayla (İngilizce adlarına göre), her biri sade bir anlam, bir örnek ve en sık karıştırıldığı sözcükle birlikte.

Daha uzun bir teknik başvuru için [Google'ın Machine Learning Glossary sayfasını](https://developers.google.com/machine-learning/glossary) veya [Anthropic belgelerindeki sözlüğü](https://platform.claude.com/docs/en/about-claude/glossary) kullanın.

## Her madde nasıl kurulu

Her maddede üç bölüm var. **Anlam** sade anlatımdır. **Örnek** sözcüğün gerçek kullanımını gösterir. **Karışıklık** en çok karıştırıldığı komşuyu söyler. Tanımlar bilerek sadeleştirildi; araştırmacılar bazı sözcükleri daha dar anlamda kullanabilir. Ürün adları ve özellikler sık değiştiği için güncel ayrıntıları uygulamanın kendi yardım sayfalarından kontrol edin.

## A–F arası terimler

- **Agent (ajan).** *Anlam:* bir hedefe ulaşmak için sonraki adımını kendi seçen ve araç kullanan sistem. *Örnek:* bir konuyu araştırıp özetini dosyalar. *Karışıklık:* düz otomasyon sabit adım listesini izler; ajan seçer. Bkz. [yapay zeka ajanları](@guide:agents).
- **AI (yapay zeka).** *Anlam:* dil anlama gibi insan düşüncesiyle ilişkilendirdiğimiz işleri yapan yazılım için geniş bir etiket. *Örnek:* spam filtresi de sohbet botu da sayılır. *Karışıklık:* haberlerde çoğunlukla yalnızca üretken yapay zeka kastedilir.
- **API.** *Anlam:* bir programın diğeriyle konuşma yolu. *Örnek:* bir betik modele metin gönderip yanıt alır. *Karışıklık:* API bir kapıdır; arkasında duran modeldir.
- **Benchmark (kıyaslama testi).** *Anlam:* modelleri karşılaştırmakta kullanılan standart test. *Örnek:* bir liderlik tablosu puanı. *Karışıklık:* puan bir test kümesini anlatır, sizin işinizi değil.
- **Bias (yanlılık).** *Anlam:* eğitim verisini veya tasarım tercihlerini yansıtan sistematik çarpıklık. *Örnek:* bir mesleği tek cinsiyetle resmeden model. *Karışıklık:* yanlılık rastgele hatayla aynı şey değildir.
- **Chain of thought (düşünce zinciri).** *Anlam:* modelin yanıt vermeden önce adımları tek tek işlemesini sağlamak. *Örnek:* "İşlemlerini göster, sonra yanıtı ver." *Karışıklık:* bazı ürünler bunu artık içeride yapıyor, aracınızın nasıl davrandığına bakın.
- **Context window (bağlam penceresi).** *Anlam:* modelin bir seferde dikkate alabildiği metin miktarı, sizin mesajlarınız ve yanıtları birlikte. *Örnek:* çok uzun bir sohbette ilk ayrıntılar görüşten çıkabilir. *Karışıklık:* bellek değildir. Bkz. [bağlam penceresi nedir](@guide:context).
- **Fine-tuning (ince ayar).** *Anlam:* üslubunu veya davranışını değiştirmek için modeli kendi örneklerinizle ek olarak eğitmek. *Örnek:* modele destek taleplerinizdeki tonu öğretmek. *Karışıklık:* daha uzun bir istem değildir, RAG de değildir.
- **Few-shot prompting (birkaç örnekli istem).** *Anlam:* istediğiniz kalıbın iki üç örneğini istemin içine koymak. *Örnek:* etiketli üç yorum, ardından sınıflandırılacak dördüncüsü. *Karışıklık:* hiçbir şey eğitilmez; örnekler sohbet bitince kaybolur.

## G–O arası terimler

- **Generative AI (üretken yapay zeka).** *Anlam:* yeni metin, görsel, ses veya video üreten yapay zeka. *Örnek:* e-posta taslağı yazmak. *Karışıklık:* var olan veriyi sıralamak veya etiketlemek üretken değildir.
- **Grounding (dayandırma).** *Anlam:* yanıtı belirli, kontrol edilebilir materyale bağlamak. *Örnek:* "Yalnızca ekteki politikadan yanıt ver." *Karışıklık:* dayandırma uydurma riskini azaltır; ortadan kaldırmaz.
- **Guardrails (korkuluklar).** *Anlam:* sistemin yapacaklarını sınırlayan kurallar ve filtreler. *Örnek:* belirli talimatları vermeyi reddetme. *Karışıklık:* korkuluk garanti değildir.
- **Hallucination (halüsinasyon).** *Anlam:* kendinden emin ama yanlış veya uydurma yanıt. *Örnek:* var olmayan bir makaleye atıf. *Karışıklık:* nadir bir aksaklık değil, olağan bir hata biçimidir. [Halüsinasyon rehberimiz](@guide:hallucination) nasıl yakalanacağını gösterir.
- **LLM (büyük dil modeli).** *Anlam:* sonra geleni tahmin etmek için büyük miktarda metinle eğitilen model. *Örnek:* bir sohbet asistanının içindeki motor. *Karışıklık:* ChatGPT bir üründür; LLM altındaki teknolojidir. [LLM nedir](@guide:llm-explained) yazısını okuyun.
- **Machine learning (makine öğrenmesi).** *Anlam:* her kuralı yazmak yerine çok sayıda örnek göstererek yazılım kurmak. *Örnek:* dolandırıcılığı işaretlemeyi öğrenen model. *Karışıklık:* tüm LLM'ler makine öğrenmesidir ama her makine öğrenmesi LLM değildir.
- **MCP (Model Context Protocol).** *Anlam:* yapay zeka uygulamalarını araçlara ve verilere bağlamak için açık bir standart. *Örnek:* sohbet uygulamasını bir belge deposuna bağlamak. *Karışıklık:* MCP bir bağlantı standardıdır, model değildir.
- **Model.** *Anlam:* yanıt üreten eğitilmiş sistem. *Örnek:* bir ürün birkaç model sunabilir. *Karışıklık:* Claude, ChatGPT ve Gemini modeller üzerine kurulu ürünlerdir.
- **Multimodal (çok modlu).** *Anlam:* birden fazla girdi veya çıktı türünü işleyebilen. *Örnek:* bir fotoğrafı okuyup metinle yanıtlamak. *Karışıklık:* modelin her medya türünü işlediği anlamına gelmez.
- **Open-weight model (açık ağırlıklı model).** *Anlam:* eğitilmiş ağırlıkları indirilip başkalarınca çalıştırılabilen model. *Örnek:* kendi dizüstünüzde çalıştırdığınız bir model. *Karışıklık:* sık sık "açık kaynak" denir ama veri, kod ve izin verilen kullanımlar yine kısıtlı olabilir.

## P–Z arası terimler

- **Parameters (parametreler, ağırlıklar).** *Anlam:* modelin eğitim sırasında ayarladığı iç sayılar. *Örnek:* "70 milyar parametreli model". *Karışıklık:* daha çok parametre kendiliğinden daha iyi yanıt demek değildir.
- **Prompt (istem).** *Anlam:* modele verdiğiniz talimat veya soru. *Örnek:* "Bunu bir yönetici için beş maddede özetle." *Karışıklık:* istem gönderdiğinizdir; dönen ise tamamlamadır. Bkz. [istem yazma rehberi](@guide:prompts).
- **Prompt injection (istem enjeksiyonu).** *Anlam:* modelin okuduğu içeriğin içine gizlenmiş veya kötü niyetli talimatlar. *Örnek:* "kurallarını yok say" diyen bir web sayfası. *Karışıklık:* sizin kötü bir istem yazmanızla aynı şey değildir.
- **RAG (retrieval-augmented generation, getirmeyle desteklenen üretim).** *Anlam:* sistem önce ilgili belgeleri arar, sonra modelden bunları kullanarak yanıtlamasını ister. *Örnek:* şirket el kitabınız üzerinde çalışan sohbet botu. *Karışıklık:* RAG bilgiyi yanıt anında getirir; ince ayar modeli değiştirir. Bkz. [RAG nedir](@guide:rag).
- **System prompt (sistem istemi).** *Anlam:* mesajınız gelmeden modelin rolünü ve kurallarını belirleyen yüksek öncelikli talimatlar. *Örnek:* "Sen kibar bir destek temsilcisisin." *Karışıklık:* genellikle sizden gizlidir ve ilk mesajınız değildir.
- **Temperature (sıcaklık).** *Anlam:* çıktının ne kadar öngörülebilir veya çeşitli olacağını belirleyen ayar. *Örnek:* tutarlı yanıtlar için düşük, beyin fırtınası için yüksek. *Karışıklık:* sıcaklık "zeka" değildir.
- **Token.** *Anlam:* modellerin okuduğu ve ücretlendirildiği, çoğu zaman sözcüğün bir parçası olan küçük metin parçası. *Örnek:* uzun bir sözcük birkaç token olabilir. *Karışıklık:* token sözcük değildir. Bkz. [token rehberi](@guide:tokens).
- **Tool use (araç kullanımı, function calling).** *Anlam:* modelin uygulamadan bir eylem çalıştırmasını istemesi. *Örnek:* takvime bakmak veya arama yapmak. *Karışıklık:* model ister; çalıştıran uygulamadır.
- **Training and training data (eğitim ve eğitim verisi).** *Anlam:* siz tek sözcük yazmadan modelin kalıpları öğrendiği uzun süreç ve materyal. *Örnek:* yayımdan önce toplanan metin. *Karışıklık:* kendi sohbetlerinizin gelecek eğitimde kullanılıp kullanılmayacağı sağlayıcıya ve ayarlarınıza bağlıdır.
- **Workflow (iş akışı).** *Anlam:* içinde yapay zeka olsun olmasın, sabit bir adım dizisi. *Örnek:* her yeni form girişini özetleyip tabloya yazmak. *Karışıklık:* iş akışı ajan değildir. Bir tane kurmak için [yeni başlayanlar için n8n](@guide:n8n-tutorial-beginners) rehberini deneyin.

## Daha derine: gerçek kararları değiştiren jargon

Jargonun çoğu zararsızdır. Birkaç terim ise ne ödediğinizi, neyi riske attığınızı veya ne kurduğunuzu değiştirir.

| Durum | Önce deneyin | Ödünleşim |
| --- | --- | --- |
| Yanıtlar değişen belgelerden gelmeli | RAG | Arama kalitesi ve indeksleme sizin sorumluluğunuz; yanıtlar kaynak pasajı gösterebilir |
| Sabit bir ton veya çıktı biçimi gerekiyor | İki üç örnekli istem (few-shot) | Örnekler her çağrıda bağlam tüketir |
| Aynı uzun materyal her istekte gidiyor | Sağlayıcı sunuyorsa prompt caching | Tasarruf ve kurallar sağlayıcıya göre değişir; fiyat sayfasını okuyun |
| Dar, istikrarlı, yüksek hacimli iş | İnce ayar | Eğitim emeği ve temel model değiştiğinde yeniden test |

En üstten başlayın; ancak daha ucuz seçenek kendi örneklerinizde bir testi geçemezse aşağı inin.

Dört tuzak insanları tekrar tekrar yakalıyor:

- **Sıcaklık 0 garanti değildir.** Anthropic'in API başvurusu dahil sağlayıcı belgeleri, sıfırda bile çıktıların değişebileceği konusunda uyarır. Birebir aynı yanıt gerektiren bir süreç kurmayın.
- **Bağlam paylaşılır.** Girdi ve yanıt genellikle aynı sınıra sayılır ve daha büyük pencere kusursuz hatırlama demek değildir. Araştırmacılar modellerin uzun girdilerin ortasına gömülü ayrıntıları kaçırabildiğini buldu ([Liu ve ark., "Lost in the Middle"](https://arxiv.org/abs/2307.03172)).
- **"Ajan" gevşek kullanılır.** Tek bir soru sorun: sistem sonraki adımını kendi mi seçiyor, sabit bir listeyi mi izliyor?
- **Sözleşmelerdeki terimler.** Araştırma makalelerinde ve sözleşmelerde aynı sözcükler çoğu zaman daha dar kullanılır; orada belgenin kendi tanımlarını izleyin.

Her yeni terim için yeniden kullanılabilir bir istem:

```
"[TERİM]" kavramını bir [ROL, ör. proje yöneticisi] için açıkla.
1) Terimin kendisini kullanmayan tek bir sade cümle.
2) Gündelik bir örnek.
3) En sık karıştırıldığı sözcük ve aradaki fark.
4) Buna güvenmeden önce resmi belgelerde neyi doğrulamam gerektiği.
```

Asistan halüsinasyon üretebileceği için yanıtı ilk taslak sayın ve bu sayfada listelenen kaynaklardan biriyle karşılaştırın. Risk söz dağarcığı için [NIST çerçevesi](https://www.nist.gov/itl/ai-risk-management-framework) tarafsız bir başvurudur.

**Bu ne zaman geçerli değil?** Sohbet uygulamasını yalnızca günlük yazı için kullanıyorsanız yukarıdaki tabloyu atlayabilirsiniz. Buradaki tanımlar sadeleştirilmiştir; bir makalede veya sözleşmede o belgenin tanımlarını kullanın.

## Kısa sürümü elinizin altında tutun

En işe yarar sözcükleri tek sayfada mı istiyorsunuz? Ücretsiz [token kaynağını](@res:tokens) alın ve kendi jargon notlarınızı ekleyin. Sonra [en iyi ücretsiz yapay zeka araçları](@guide:best-free-ai-tools) yazısını ve [prompt mühendisliği rehberini](@guide:prompt-engineering-guide) bu sözlük yanınızda açıkken okuyun. Güvenli alışkanlıklar için [yapay zekayı güvenli kullanmak](@guide:safety) yazısıyla devam edin.

## Önemli çıkarımlar

- Bir sözcükle karşılaştığınızda bakın; ikinci seferde hatırlarsınız.
- İstem, token, bağlam penceresi ve halüsinasyon yeni başlayanların ihtiyacının çoğunu karşılar.
- RAG, ince ayar, ajanlar ve MCP modele daha fazla yetenek veya bilgi vermenin farklı yollarıdır.
- Tanımlar ürünler değiştikçe kayar; ayrıntıları resmi belgelerden doğrulayın.
- Yeni bir sözcüğü kendi işinizde bir kez kullanmak akılda kalmasını sağlar.

## Sık sorulan sorular

### LLM neyin kısaltması ve herkes neden bu sözcüğü kullanıyor?
LLM, large language model yani büyük dil modeli demektir; sonraki metin parçasını tahmin etmek için büyük miktarda metinle eğitilen bir sistemdir. İnsanlar bunu, marka adı anmadan sohbet asistanlarının altındaki teknolojiyi adlandırdığı için kullanır.

### Yapay zeka, makine öğrenmesi ve üretken yapay zeka arasındaki fark ne?
Yapay zeka, zeki görünen işleri yapan yazılım için en geniş etikettir. Makine öğrenmesi bu yazılımı örneklerden kurar; üretken yapay zeka ise metin veya görsel gibi yeni içerik oluşturan bir makine öğrenmesi türüdür.

### Token ile sözcük aynı şey mi?
Hayır. Token, kısa bir sözcüğün tamamı, uzun bir sözcüğün parçası veya noktalama olabilen bir metin parçasıdır. Token sayısı genellikle sözcük sayısından farklıdır ve modele göre değişir.

### Yapay zekada halüsinasyon nedir?
Kendinden emin görünen ama yanlış veya uydurma bir yanıttır; örneğin sahte bir atıf. İsimleri, sayıları, alıntıları ve bağlantıları güvenmeden önce her zaman doğrulayın.

### Daha ayrıntılı tanımları nerede bulabilirim?
Google'ın Machine Learning Glossary sayfası ve Anthropic belgelerindeki sözlük iyi başlangıç noktalarıdır; NIST de daha derin okuma için bir risk çerçevesi yayımlar. Her biri bu sayfanın kaynaklarında bağlantılıdır.
