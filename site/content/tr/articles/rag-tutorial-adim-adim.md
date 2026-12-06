---
id: rag-hands-on-tutorial
title: RAG Tutorial: Yapay Zekaya Kendi El Kitabınızı Öğretin
description: Adım adım RAG tutorial: el kitabınızı parçalara bölün, gömmelerle arayın ve yapay zekanın kendi belgelerinizden kaynak göstererek yanıtlamasını sağlayın.
date: 2027-01-01
publish_at: 2027-01-01T06:00
order: 111
category: agents-tools
tags: RAG tutorial|gömme vektörleri|bilgi tabanı
tagkeys: rag-tutorial|embeddings|knowledge-base
flow: Belgeleri toplayın>Parçalara bölün>Gömüp saklayın>En iyi eşleşmeleri getirin>Kaynakla yanıtlayın
glance: Temel fikir=Önce getir, sonra yanıtla|En zor kısım=İyi parçalar ve temiz belgeler|Güvenlik kontrolü=Kaynak gösterin ve doğrulayın
anchors: RAG tutorial|adım adım RAG|RAG sistemi kurma|RAG nasıl yapılır|retrieval-augmented generation eğitimi
sources: Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)|https://arxiv.org/abs/2005.11401;;Anthropic: Introducing Contextual Retrieval|https://www.anthropic.com/news/contextual-retrieval;;OpenAI API docs: vector embeddings|https://developers.openai.com/api/docs/guides/embeddings;;Anthropic: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
code_test: run
code_data: handbook.md
related: rag, context, embeddings, mcp-server-tutorial, hallucination
level: Orta düzey
verified: 2026-12-02
value: Bağımlılık gerektirmeyen, çalıştırılabilir bir parçalama ve getirme betiği ile recall@k test düzeneği, parçalama ve getirme seçimleri için bir karar tablosu ve çoğu eğitimin atladığı güvenlik hata biçimleri (prompt injection, erişim denetimi).
format: mini-project
opening: quote-from-docs
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

RAG'a adını veren, [Lewis ve çalışma arkadaşlarının](https://arxiv.org/abs/2005.11401) araştırma makalesi, önceden eğitilmiş bir metin üreticisini aranabilir bir belge belleğiyle eşleştirir; böylece model yalnızca ezberlediklerine güvenmek yerine bir şeylere bakabilir (makalenin özetini kendi sözlerimizle aktardık). Retrieval-augmented generation fikrinin tamamı budur ve bir saatten kısa sürede çalışan bir minyatürünü kurabilirsiniz. Bu **adım adım RAG tutorial** bir mini projedir: her biri kontrol edebileceğiniz bir sonuca sahip beş kilometre taşı.

Önce kavramı öğrenmek isterseniz [RAG'ın yeni başlayanlara yönelik anlatımını](@guide:rag) okuyun.

## Ne kuracaksınız ve neye ihtiyacınız var

Bir personel el kitabı hakkındaki soruları yanıtlayan ve kullandığı bölümü kaynak gösteren küçük bir asistan kuracaksınız. İki aşaması var: **dizinleme** (belgeyi parçalara bölün, her birini gömme (embedding) denen sayısal bir parmak izine çevirin, saklayın) ve **yanıtlama** (soruyu gömün, en yakın parçaları bulun, isteme yapıştırın, modele yalnızca onlardan yanıt vermesini söyleyin).

Python 3 (yalnızca standart kütüphane), bir metin düzenleyici ve isteğe bağlı olarak son istemi yapıştıracağınız bir sohbet asistanı gerekir. Süre: 30 ile 60 dakika. Bu projedeki gömme adımı, her şeyin çevrimdışı çalışması için basit bir kelime torbası taklididir; gerçek bir gömme modelinin nereye takılacağını 5. kilometre taşı gösterir. RAG'ın doğru araç olup olmadığından emin değilseniz sona yakın "geçerli olmadığı durumlar" notuna bakın.

Aşağıdakilerin tamamını 2026-12-02 tarihinde bir Python 3 ortamında biz çalıştırdık. Gösterilen çıktılar küçük örnek dosyada gözlemlediklerimizdir, sizin belgeleriniz hakkında bir vaat değildir.

## Kilometre taşları

### Kilometre taşı 1: küçük ve temiz bir kaynak dosyası oluşturun

Bunu `handbook.md` olarak kaydedin. Bu eğitim için yazılmış, uydurma bir örnek el kitabıdır:

```text
# Annual leave
Full-time staff get 25 days of paid annual leave per year. Request leave in the HR portal at least 14 days before the first day off. Leave of more than 10 days in a row needs written approval from your department head.

# Remote work
Staff may work from home up to 3 days per week. Core hours are 10:00 to 15:00 local time. Agree your home days with your manager each quarter.

# Expenses
Submit expense claims within 30 days of purchase, with a receipt. Purchases above 200 euros need approval from your manager before you buy. Meals while travelling are reimbursed up to 40 euros per day.

# Security
Use the company password manager. Report a lost laptop to the IT desk within 2 hours. Never paste customer data into public AI tools.
```

Beklenen sonuç: dört bölümlü bir dosya. Kendi belgelerinizde başlıkları koruyun (anlam taşırlar), tekrarları ve eski sürümleri çıkarın, taramaları OCR ile gerçek metne çevirin ve kaynak gösterme için dosya adını, bölümü ve tarihi not edin. Önce gizliliği kontrol edin; bkz. [yapay zekayı güvenli kullanmak](@guide:safety).

### Kilometre taşı 2: başlıklara göre parçalayın

Bunu `rag.py` olarak kaydedin. Markdown başlıklarından, ardından örtüşen kelime pencerelerine böler ve başlığı üst veri olarak saklar:

```python
import math, re
from collections import Counter

def chunk(text, max_words=120, overlap=20):
    out = []
    for section in re.split(r"\n(?=#{1,3} )", text):
        title = section.splitlines()[0].lstrip("# ").strip() if section.strip() else ""
        words = section.split()
        for i in range(0, max(len(words), 1), max_words - overlap):
            piece = " ".join(words[i:i + max_words])
            if piece:
                out.append({"heading": title, "text": piece})
            if i + max_words >= len(words):
                break
    return out

def embed(texts):  # TODO: swap for a real embedding model
    return [Counter(re.findall(r"[a-z0-9]+", t.lower())) for t in texts]

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a if w in b)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0

def search(question, chunks, vectors, k=3):
    q = embed([question])[0]
    return sorted(range(len(chunks)), key=lambda i: cosine(q, vectors[i]), reverse=True)[:k]

def recall_at_k(tests, chunks, vectors, k=3):
    """tests = [(question, expected_heading), ...]"""
    hits = sum(any(chunks[i]["heading"] == want for i in search(q, chunks, vectors, k))
               for q, want in tests)
    return hits / len(tests)
```

Bunu en alta ekleyin, sonra `python3 rag.py` çalıştırın:

```python
chunks = chunk(open("handbook.md").read())
vectors = embed([c["text"] for c in chunks])
print(len(chunks), "chunks:", [c["heading"] for c in chunks])
```

Beklenen sonuç (gördüğümüz): `4 chunks: ['Annual leave', 'Remote work', 'Expenses', 'Security']`. Her bölüm 120 kelimeden kısa olduğu için her biri tek parça. Uzun bölümlerde başlık başına birkaç parça görürsünüz.

### Kilometre taşı 3: arayın ve en iyi eşleşmeyi okuyun

Dosyanın sonuna ekleyin:

```python
q = "How many days can I work from home?"
for i in search(q, chunks, vectors, 2):
    print("[%s] %s" % (chunks[i]["heading"], chunks[i]["text"]))
```

Beklenen sonuç (gördüğümüz): ilk satır `[Remote work]` ile başlıyor ve "up to 3 days per week" ifadesini içeriyor. İkinci eşleşme `[Annual leave]` idi; bu, 2. sıranın çoğu zaman gürültü olduğunu hatırlatır.

### Kilometre taşı 4: bir şüpheci gibi test edin

Çoğu RAG sistemi getirme aşamasında başarısız olur, bu yüzden isteme dokunmadan önce onu ölçün. Kaynak bölümü bilinen sorular ekleyin:

```python
tests = [
    ("How many days of annual leave do I get?", "Annual leave"),
    ("How far ahead must I request holiday?", "Annual leave"),
    ("How many days can I work from home?", "Remote work"),
    ("What is the limit for meals on a business trip?", "Expenses"),
    ("Who do I tell if I lose my laptop?", "Security"),
]
print("recall@1", recall_at_k(tests, chunks, vectors, 1))
print("recall@3", recall_at_k(tests, chunks, vectors, 3))
```

Beklenen sonuç (gördüğümüz): `recall@1 0.8` ve `recall@3 1.0`. Bir soru 1. sırada ıskaladı: yemek sorusu "Security" bölümüne gitti, çünkü oyuncak gömme ortak kelimeleri eşleştiriyor ve "meals", "business" ve "trip" kelimeleri Expenses metninde geçmiyor; orada "travelling" yazıyor. Bu ıska sizin kopyanızdaki bir hata değil, dersin kendisi. Gerçek bir gömme modeli anlamı yakalar ve bunu daha iyi ele alması beklenir; varsaymak yerine ölçüp öğrenin. Kendi belgelerinizde 15 ile 30 gerçek soru kullanın ve hiç yanıtı olmayan birkaçını da ekleyin. Getirmeyi, sadakati, reddetmeyi, kaynak göstermeyi ve bir politika değiştiğinde dizini nasıl güncelleyeceğinizi kontrol edin.

### Kilometre taşı 5: yanıtlama istemini birleştirin

En iyi parçaları bu şablona yapıştırıp herhangi bir sohbet asistanına gönderin. Her parçanın neden orada olduğunu [istem yazma rehberimiz](@guide:prompts), prompt mühendisliği rehberi ve [Anthropic'in istem yazma için en iyi uygulamaları](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) açıklar:

```text
Sen personel el kitabımız için bir asistansın. Soruyu yalnızca aşağıdaki
alıntıları kullanarak yanıtla. Yanıt alıntılarda yoksa "Bunu el kitabında
bulamadım." de. Her iddiadan sonra köşeli parantez içinde bölüm adıyla kaynak göster.

Alıntılar:
[Remote work] Staff may work from home up to 3 days per week. ...

Soru: Haftada kaç gün evden çalışabilirim?
```

Beklenen sonuç: "Haftada en fazla 3 gün [Remote work]" gibi bir yanıt. Ardından el kitabının kapsamadığı bir şey sorun, örneğin ebeveyn izni politikasını. Beklenen: reddetme cümlesi. Model bunun yerine ezberden yanıt verirse "yalnızca alıntılar" talimatını sıkılaştırın. Daha ileri gitmek için `embed` işlevini gerçek bir gömme modeli çağrısıyla değiştirin; parçalar ve sorular için aynı modeli kullanın, adını kaydedin ve değiştirirseniz her şeyi yeniden gömün. [OpenAI'ın gömme rehberi](https://developers.openai.com/api/docs/guides/embeddings) okunabilir bir başvurudur.

## İşe yaramadıysa

| Belirti | Olası neden | Deneyin |
| --- | --- | --- |
| Doğru belge, yanlış paragraf | Parçalar çok büyük | Başlıklar boyunca daha küçük parçalar |
| Yanıt fikrin ortasında kesiliyor | Parçalar çok küçük, örtüşme yok | Daha fazla örtüşme, başlığı parçada tutun |
| Kodları ve birebir terimleri kaçırıyor | Gömmeler bunları bulanıklaştırır | Anahtar kelime araması ekleyin (hibrit) |
| Doğru parça 6. sırada | Zayıf sıralama | Yeniden sıralama veya k'yi artırın |
| Model alıntıları yok sayıyor | İstemde sınır yok | "Yalnızca alıntılar" ve reddetme cümlesi ekleyin |
| `FileNotFoundError` | Yanlış klasör | `handbook.md` dosyasının bulunduğu klasörden çalıştırın |

Hibrit arama veya yeniden sıralamayı ancak temel sürüm çalıştıktan ve farkı ölçebildikten sonra ekleyin.

## Derine inin: parça bağlamı, güvenlik, maliyet ve sınırlar

**Kaybolan bağlam.** Bir parça, geldiği belgenin bağlamını yitirebilir. Anthropic'in [contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) yazısı, dizinlemeden önce parçanın nereye oturduğuna dair kısa bir açıklama ekler. Yazı, bağlam eklemenin ve anahtar kelime ile gömme aramasını birleştirmenin Anthropic'in kendi testlerinde başarısız getirmeleri azalttığını bildiriyor (örneğin ilk 20 parça için %5,7'den %2,9'a, yeniden sıralamayla daha da aşağı). Bunları şirketin kendi verisi üzerindeki sonuçları sayın ve kendinizinkinde ölçün.

**Güvenlik.** Getirilen metni güvenilmez sayın: bir belge modele yönelik talimatlar içerebilir (prompt injection). Erişim denetimini getirme anında uygulayın ki insanlar yalnızca okuyabilecekleri parçaları alsın. Her yanıt için hangi parçaların kullanıldığını kaydedin.

**Hesap olarak maliyet.** Gömme maliyeti kabaca (tüm parçalardaki toplam token sayısı) x (sağlayıcının token başına fiyatı) kadardır; bir kez ve değişiklik olduğunda yeniden gömme için. Token'ları bir tokenizer ile sayın (bkz. [tokenlar](@guide:tokens)) ve güncel fiyatı kontrol edin. Yanıtlama maliyeti soru başına k x parça boyutu ile büyür ve parçalar [bağlam penceresini](@guide:context) kaplar.

**Canlı veri.** Asistanın sabit bir klasör yerine araçlardan veri çekmesini istiyorsanız [MCP sunucusu eğitimimize](@guide:mcp-server-tutorial) bakın. RAG halüsinasyonları azaltır ama ortadan kaldırmaz; bkz. [yapay zeka halüsinasyonları](@guide:hallucination).

**Bunun geçerli OLMADIĞI durumlar.** El kitabınızın tamamı modelin bağlam penceresine rahatça sığıyor ve nadiren değişiyorsa, yapıştırmak bir boru hattı kurmaktan daha iyi olabilir. Toplamlar gibi kesin ve yapılandırılmış yanıtlar gerekiyorsa veritabanı sorgusu daha iyi araçtır. Dosyaları kaynağa dayalı bir asistana yüklemek gibi kodsuz bir yol kişisel denemeler için yeterlidir ama parçalama ve getirme üzerinde daha az denetim verir; maliyetler ve sınırlar değişir, bu yüzden fiyatlandırmayı kontrol edin ve [en iyi ücretsiz yapay zeka araçlarımıza](@guide:best-free-ai-tools) bakın.

## Bir kontrol listesiyle başlayın

Bunu gerçek belgelere yöneltmeden önce ücretsiz [RAG başlangıç kontrol listemizden](@res:rag) geçin. Yukarıdaki kilometre taşlarını belgeleri, parçalamayı, testi ve güvenliği kapsayan tek sayfalık bir plana çevirir; böylece sorunları iş arkadaşlarınızın önünde değil kağıt üzerinde yakalarsınız.

## Önemli çıkarımlar

- RAG önce belgelerinizin ilgili parçalarını bulur, sonra modelden onlara dayanarak yanıt vermesini ister.
- Boru hattı şudur: temiz belgeler, parçalar, gömmeler, arama, kaynak gösteren istem, test.
- İstemi düzenlemeden önce getirmeyi bir recall testiyle ölçün.
- Modele yalnızca alıntılardan yanıt vermesini ve bir şeyi bulamadığında söylemesini bildirin.
- Yanıtlanamayan sorularla da test edin; RAG halüsinasyonları azaltır ama ortadan kaldırmaz.

## Sık sorulan sorular

### RAG basitçe nedir?

RAG, retrieval-augmented generation demektir. Sistem belgelerinizde soruyla en ilgili pasajları arar ve yapay zekaya verir; böylece model yalnızca eğitimde öğrendiklerine güvenmek yerine bunlardan yanıt verir.

### RAG sistemi kurmak için kod yazmam gerekir mi?

İlk deneme için hayır. Bazı asistanlar dosya yükleyip kaynak göstererek soru sormanıza izin verir. Parçalama, arama ve maliyet üzerinde daha fazla denetim için sıradaki adım küçük bir betik veya az kodlu bir iş akışıdır.

### RAG ile ince ayar (fine-tuning) arasındaki fark nedir?

RAG modele soru anında taze bilgi verir ve belgeleri değiştirerek kolayca güncellenir. İnce ayar, ek eğitimle modelin davranışını değiştirir ve değişen olgulardan çok üslup veya biçim için daha uygundur.

### Parçalarım ne kadar büyük olmalı?

Tek bir en iyi boyut yoktur. Bir bölüm veya birkaç paragraf gibi her biri tam bir fikri taşıyan parçalarla başlayın, küçük bir örtüşme ekleyin ve ayar yapmadan önce getirmeyi gerçek sorularla test edin.

### RAG yapay zekanın halüsinasyon görmesini durdurur mu?

Modelin önünde doğru metin olduğu için riski azaltır ama ortadan kaldırmaz. Zayıf getirme, eksik belgeler veya zayıf bir istem yine yanlış yanıt üretebilir; bu yüzden kaynak göstermeyi şart koşun ve önemli iddiaları doğrulayın.
