---
id: ai-translation
title: Yapay Zeka ile Belge Çevirisi: Terimleri Tutarlı Tutun
description: Önce bir sözlük sabitleyin, belgeyi bölüm bölüm sözlükle birlikte çevirin, sonra terimleri ve sayıları kodla kontrol edin. Çevrimdışı denetleyici dahil.
order: 222
category: workflows
tags: yapay zeka çevirisi|sözlük|belgeler
tagkeys: ai-translation|glossary|documents
flow: Metni çıkarın>Sözlükte anlaşın>Bölüm bölüm çevirin>Kodla kontrol edin>İnsan incelemesi
glance: Temel araç=onaylı bir sözlük|Kontrol=terimler, sayılar, yer tutucular|Yine gerekli=hedef dili bilen bir okur
anchors: yapay zeka ile belge çevirisi|yapay zeka çeviri sözlüğü|tutarlı terminoloji çevirisi|yapay zeka belge çevirisi
sources: DeepL API: glossaries|https://developers.deepl.com/api-reference/multilingual-glossaries;;Google Cloud Translation: glossaries|https://docs.cloud.google.com/translate/docs/advanced/glossary;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: prompts, ai-summarize-documents, hallucination, safety
level: Başlangıç
value: Sözlükle başlayan bir rutin ve örtüşen terimleri ele alıp eksik terimleri, değişen sayıları ve kaybolan yer tutucuları bildiren, test edilmiş, standart kitaplıkla yazılmış bir denetleyici.
format: mistakes
opening: mistake
date: 2027-02-15
publish_at: 2027-02-15T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

En yaygın hata, uzun bir belgeyi sözcük listesi olmadan sohbet penceresine yapıştırıp çeviri istemektir. **Yapay zeka ile belge çevirirken** terminolojiyi tutarlı tutmak için dört şey yapın: başlamadan önce bir sözlükte anlaşın, ilgili sözlüğü her bölümle birlikte gönderin, çıktıdaki terimleri ve sayıları kodla kontrol edin ve hedef dili okuyabilen birine incelettirin. İnsanların atladığı kısım sözlüktür; tek bir ürün özelliğinin üç ayrı adla görünmesini engelleyen kısım da odur.

## Hata 1: sözlüksüz başlamak

Model her seferinde makul bir sözcük seçer. Makul olmak aynı olmak demek değildir, özellikle belge birkaç istekte çevriliyorsa. Değişmemesi gereken terimleri yazın:

- orijinal dilde kalanlar dahil ürün, özellik ve menü adları;
- "owner" ile "administrator" gibi unvanlar ve roller;
- kurumunuzda üzerinde anlaşılmış karşılığı olan hukuki, tıbbi ya da teknik sözcükler;
- kastettiğiniz anlamla birlikte belirsiz sözcükler.

İki sütun yeter: kaynak terim, hedef terim. Hem insanlar hem programlar okuyabilsin diye dosyayı CSV olarak tutun. Modelden kaynaktan aday terimler önermesini isteyebilirsiniz, ama alanı bilen bir kişi her satırı onaylamalıdır. Yanlış bir sözlük girdisi her yerde sadakatle tekrarlanır.

| Kaynak terim | Onaylı Fransızca | Not |
| --- | --- | --- |
| workspace | espace de travail | Paylaşılan alan, masa değil |
| billing account | compte de facturation | "compte" diye kısaltmayın |
| workspace owner | propriétaire de l'espace de travail | Ek yetkileri olan bir rol |

## Hata 2: tek dev istek ya da kopuk cümleler göndermek

Tek bir dev isteği kontrol etmek zordur ve çıktı sınırına takılabilir; [token nedir](@guide:tokens) ve [bağlam penceresi nasıl işler](@guide:context) yazılarına bakın. Tek tek cümleler, "it" ya da "charge" sözcüğünün ne anlama geldiğini belirleyen bağlamı kaybeder. Başlığa ya da bölüme göre ayırın, paragraf aralarını koruyun ve dosyaları numaralandırın.

Uyarlayabileceğiniz bir istem:

```text
<glossary>
workspace => espace de travail
billing account => compte de facturation
</glossary>
<document>
[kaynağın bir bölümü]
</document>
Belgeyi işletme müşterileri için Fransızcaya çevir.
Her kaynak terim için sözlükteki hedefi kullan; yalnızca uyum gibi dilbilgisi ayarlamaları yap.
Paragraf aralarını, sayıları, tarihleri ve {süslü parantez} içindeki metni anlamca değiştirmeden koru.
Bir cümle belirsizse ya da bir terim sözlükte yoksa, çeviriden sonra listele.
```

[Anthropic'in istem rehberi](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), talimatları girdiden ayırmak için XML tarzı etiketler kullanmayı, uzun belgeleri başa yakın koymayı ve bir talimatın gerekçesini açıklamayı önerir. Bu konuda daha fazlası [daha net istem yazmak](@guide:prompts) yazısında. Modeli bir API üzerinden çağırıyorsanız kalıcı kuralları bir [sistem istemine](@guide:system-prompts) koyun.

## Hata 3: aracın sözlüğünün sandığınız gibi davrandığını varsaymak

Özel çeviri hizmetlerinde sözlük özellikleri vardır ve önce okumaya değer kuralları olur. Aşağıdaki noktalar 2026-12-05'te resmi sayfalarda yer alıyordu.

| Hizmet | Sayfası ne diyor |
| --- | --- |
| [DeepL API](https://developers.deepl.com/api-reference/multilingual-glossaries) | Bir sözlük, her dil çifti için birer dictionary barındırır ve `glossary_id` ile seçilir. Sözlüklü belge çevirisi `source_lang` gerektirir. En büyük boyut 10 MiB; Tayca sözlüklerde desteklenmiyor. |
| [Google Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary) | Eşleştirme varsayılan olarak büyük/küçük harfe duyarlıdır ve bu kapatılabilir. Tek yönlü CSV ya da TSV sözlüğün iki sütunu vardır ve başlık satırı yoktur. 1024 bayttan uzun terimler yok sayılır, bazı etkisiz sözcükler (stopword) de yok sayılır. |

Bunlar geliştirici API'leridir. Aynı şirketin tüketici uygulaması ya da web sitesi farklı özellikler sunabilir; bu yüzden gerçekten kullandığınız ürünün yardım sayfasına bakın. Planlar, fiyatlar ve desteklenen diller değişir.

## Hata 4: yalnızca baştan sona okuyarak kontrol etmek

Akıcı bir çeviri yine de bir cümleyi düşürebilir, 30 günü 60 yapabilir ya da bir rol adını değiştirebilir. Betik üslubu yargılayamaz ama sayılabilir şeyleri karşılaştırabilir. Aşağıdaki betik yalnızca Python 3.9 ya da üstünü gerektirir; ağ ve anahtar istemez. Şunları yapar:

1. iki sütunlu bir sözlük yükler ve yinelenen ya da boş hücreleri reddeder;
2. önce uzun terimleri sayar, böylece "workspace owner" içindeki "workspace" iki kez sayılmaz;
3. sayıları ve `{placeholders}` biçimindeki yer tutucuları karşılaştırır;
4. paragraf sayılarının eşleştiğini doğruladıktan sonra paragraf paragraf kontrol eder.

Metin önce normalleştirilir, çünkü aksanlı bir harf tek karakter olarak ya da harf artı işaret olarak saklanabilir; burada kullanılan NFC biçimini [Python'un unicodedata sayfası](https://docs.python.org/3/library/unicodedata.html) açıklar.

```python
import csv, io, re, unicodedata
from collections import Counter

def norm(text):
    return unicodedata.normalize("NFC", text).casefold()

def load_glossary(csv_text):
    terms = {}
    for row in csv.reader(io.StringIO(csv_text.lstrip("\ufeff")), strict=True):
        if not row:
            continue
        if len(row) != 2 or not row[0].strip() or not row[1].strip():
            raise ValueError(f"bad glossary row: {row}")
        source, target = norm(row[0].strip()), row[1].strip()
        if source in terms:
            raise ValueError(f"term listed twice: {row[0]}")
        terms[source] = target
    return terms

def find(term, text):
    pattern = r"(?<!\w)" + re.escape(norm(term)) + r"(?!\w)"
    return [m.span() for m in re.finditer(pattern, text)]

def count_terms(terms, text):
    """Count longest terms first, so a short term inside a long one is not counted again."""
    text, counts = norm(text), {}
    for term in sorted(terms, key=lambda t: len(norm(t)), reverse=True):
        spans = find(term, text)
        counts[term] = len(spans)
        for start, end in reversed(spans):
            text = text[:start] + "|" * (end - start) + text[end:]
    return counts

def numbers(text):
    return Counter(re.sub(r"[.,]", "", n) for n in re.findall(r"[0-9]+(?:[.,][0-9]+)*", text))

def check(glossary, source, target):
    problems = []
    if not target.strip():
        return ["empty translation"]
    wanted = count_terms(glossary, source)
    found = count_terms({norm(v) for v in glossary.values()}, target)
    need = Counter()
    for term, n in wanted.items():
        need[norm(glossary[term])] += n
    for translated, n in need.items():
        if found[translated] < n:
            problems.append(f"term '{translated}': expected {n}, found {found[translated]}")
    if numbers(source) != numbers(target):
        problems.append("numbers differ")
    if Counter(re.findall(r"\{[^{}]*\}", source)) != Counter(re.findall(r"\{[^{}]*\}", target)):
        problems.append("placeholders differ")
    return problems

def check_document(glossary, source_doc, target_doc):
    split = lambda doc: [p.strip() for p in re.split(r"\n\s*\n", doc) if p.strip()]
    source, target = split(source_doc), split(target_doc)
    if not source:
        return ["empty source"]
    if len(source) != len(target):
        return [f"paragraph count: source {len(source)}, translation {len(target)}"]
    return [f"paragraph {i}: {p}" for i, (s, t) in enumerate(zip(source, target), 1) for p in check(glossary, s, t)]

GLOSSARY = """workspace,espace de travail
billing account,compte de facturation
workspace owner,propriétaire de l'espace de travail"""
SOURCE = """Each workspace has one billing account.

The workspace owner can export {count} invoices within 30 days."""
GOOD = """Chaque espace de travail dispose d'un compte de facturation.

Le propriétaire de l'espace de travail peut exporter {count} factures sous 30 jours."""
BAD = """Chaque espace de travail dispose d'un compte client.

L'administrateur peut exporter {count} factures sous 60 jours."""

terms = load_glossary(GLOSSARY)
print("good:", check_document(terms, SOURCE, GOOD))
for line in check_document(terms, SOURCE, BAD):
    print("bad:", line)
assert check_document(terms, SOURCE, GOOD) == []
assert len(check_document(terms, SOURCE, BAD)) == 3

```

`check_terms.py` olarak kaydedip `python3 check_terms.py` çalıştırın. 2026-12-05 tarihli çalıştırmanın çıktısı:

```text
good: []
bad: paragraph 1: term 'compte de facturation': expected 1, found 0
bad: paragraph 2: term 'propriétaire de l'espace de travail': expected 1, found 0
bad: paragraph 2: numbers differ
```

Kendi dosyalarınızda kullanmak için üç örnek metni sözlüğünüzün, kaynak bölümünüzün ve çevrilmiş bölümünüzün içeriğiyle değiştirin ve yalnızca örneği test eden iki `assert` satırını kaldırın.

### Betiğin yakalayamadıkları

Betik sözcük biçimlerini birebir eşleştirir. Çoğullar, durum ekleri ve diğer çekimler doğru olsalar bile eksik olarak bildirilir; bu yüzden ya beklediğiniz biçimleri listeleyin ya da raporu kontrol listesi olarak değerlendirin. Japonca, Çince ya da Tayca gibi sözcükler arasında boşluk bırakmadan yazılan dillerde çalışmaz. Sayı karşılaştırması, 1,000.5 ile 1.000,5 eşleşsin diye nokta ve virgülü yok sayar; bu 1.5 ile 15'in de aynı görünmesi demektir. Yazıyla yazılmış sayılar, dönüştürülmüş birimler ve yeniden biçimlendirilmiş tarihler bir insan gerektirir.

## Hata 5: insan kontrolünü ve gizlilik sorusunu atlamak

İnceleyiciden hataların en pahalı olduğu yerlere bakmasını isteyin: olumsuzluklar, tutarlar, son tarihler, yükümlülükler ("may" ile "must" farkı), adlar ve başlıklar. Modelden sonucu geri çevirmesini istemek kaybolan bir "değil"i ortaya çıkarabilir, ama iyi okunan bir geri çeviri çevirinin doğru olduğunu kanıtlamaz. Modeller içerik ekleyebilir ya da pürüzleri örtebilir; bu sorun [yapay zeka halüsinasyonları](@guide:hallucination) yazısında anlatılır. [Doğrulama kontrol listemiz](@res:hallucination) bu geçiş için işe yarar.

Herhangi bir şey yüklemeden önce belgenin kurumunuzdan dışarı çıkıp çıkamayacağını sorun. Sözleşmeler, İK dosyaları ve hasta bilgileri çoğu zaman çıkamaz. [Yapay zekayı güvenli kullanmak](@guide:safety) yazısına bakın ve [güvenli kullanım kontrol listesini](@res:safety) yakında tutun.

Kaynağınız bir taramaysa [görseli metne dönüştürün](@guide:ocr-text) ve önce o metni düzeltin. Çeviri değil yalnızca ana fikir gerekiyorsa [belgeyi özetlemek](@guide:ai-summarize-documents) farklı ve daha küçük bir iştir.

## Derine inin: sürümler arasında tutarlılığı korumak

Sözlüğe kaynak kod gibi davranın. Sürüm verin, her değişikliği kimin onayladığını kaydedin ve her çevrilmiş dosya için hangi sürümün kullanıldığını saklayın. Kaynak belge güncellendiğinde yalnızca değişen bölümleri çevirin, ama eski bölümler yeni sözlükle karşılaştırılsın diye denetleyiciyi bütün belgede çalıştırın.

Çok sayıda dosyada yalnızca kaynak terimi o bölümde geçen sözlük satırlarını gönderin. Bu istekleri kısa tutar ve inceleyicinin hangi kuralların uygulandığını görmesini kolaylaştırır. Birkaç zor paragraf için onaylı bir çeviri çifti saklayın ve model ya da istem değiştirdiğinizde [yapay zeka yanıtlarını test etme](@guide:llm-eval) yazısındaki gibi yeniden çalıştırın.

Bu yaklaşım ne zaman yetmez? Onaylı, yeminli ya da düzenlemeye tabi çevirilerin kendi gereklilikleri vardır ve yapay zeka taslağı bunları tek başına karşılamaz. Belgeyi alacak kuruma neyi kabul ettiğini sorun.

## Sık sorulan sorular

### Yapay zeka bütün bir PDF'yi düzeni koruyarak çevirebilir mi?

Bazı hizmetler belge dosyalarını doğrudan çevirir, ama sonuç biçime ve ürüne bağlıdır. Güvenmeden önce tablolu, dipnotlu ve üstbilgili birkaç sayfayı kontrol edin ve sayıları orijinalle karşılaştırın.

### Sözlüğüm ne kadar büyük olmalı?

Değişirse gerçek karışıklık yaratacak terimlerle başlayın. İnsanların güncel tuttuğu kısa ve onaylı bir liste, kimsenin kontrol etmediği uzun bir listeden daha yararlıdır.

### Model neden bir sözlük terimini yok sayıyor?

Sözlük uzun bir istemin içine gömülmüş olabilir, terim başka bir dilbilgisi biçiminde geçiyor olabilir ya da iki girdi çelişiyor olabilir. Daha az ve ilgili girdi gönderin, bunların zorunlu olduğunu belirtin ve çıktıyı kodla kontrol edin.

### Genel bir sohbet botu mu, çeviri hizmeti mi daha iyi?

Dil çiftine ve metne bağlıdır. Aynı örnek sayfayı ikisiyle de çevirin, sonra hedef dili okuyan birine hangisinin hangisi olduğunu bilmeden karşılaştırtın.
