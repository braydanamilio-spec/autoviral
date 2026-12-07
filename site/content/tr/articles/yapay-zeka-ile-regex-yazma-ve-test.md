---
id: ai-regex
title: Yapay Zeka ile Regex Yazın, Kullanmadan Önce Test Edin
seo_title: Yapay Zeka ile Regex Yazma ve Kullanmadan Önce Test
description: Yapay zekadan regex'i doğru biçimde isteyin, sonra standart kitaplıkla yazılmış bir Python düzeneğiyle test edin: eşleşme ve ret vakaları, gizli tuzaklar, yavaş kalıp zaman aşımı.
order: 224
category: prompting
tags: düzenli ifade|yapay zeka ile kodlama|yapay zeka kalitesi
tagkeys: regex|ai-coding|ai-testing
flow: Biçimi anlatın>Örnekleri listeleyin>Kalıp isteyin>Testleri çalıştırın>En kötü durumu ölçün
glance: İsterken=eşleşecek ve reddedilecek örnekler|Kontrol=re.fullmatch|Dikkat=yavaş geri izleme
anchors: yapay zeka ile regex yazma|yapay zeka regex oluşturucu|regex test etme|istemden regex
sources: Python docs: re module|https://docs.python.org/3/library/re.html;;OWASP: Regular expression Denial of Service|https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS;;Claude: prompting best practices|https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
related: prompts, prompt-engineering-guide, vibe-coding-checklist, llm-eval, hallucination
level: Başlangıç
value: Reddetmesi gereken iki girdiyi kabul eden akla yatkın bir regex'i gösteren çalıştırılabilir, standart kitaplıkla yazılmış düzenek ve kontrolden çıkan kalıbı yakalayan zaman aşımı testi.
format: mini-project
opening: command-or-code
date: 2027-02-17
publish_at: 2027-02-17T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```text
^ORD-\d{4}-\d{4}$
```

Bu satır, `ORD-2026-0042` gibi bir sipariş kodu için doğru bir kalıba benziyor. Python'da `re.match` ile kullanıldığında, ardından satır sonu gelen kodu ve Arap-Hint rakamlarıyla yazılmış bir kodu da kabul eder. Yani **yapay zeka ile regex nasıl yazılır** sorusunun kısa yanıtı şu: yapay zekaya biçimi tam olarak ve eşleşmesi gereken, eşleşmemesi gereken örnekleri verin, kendi diliniz için bir kalıp isteyin, sonra kalıp gerçek veriye dokunmadan önce o örnekleri test olarak çalıştırın. Ayrıca neredeyse eşleşen uzun bir girdiye karşı süresini ölçün.

Bu rehber o testi tek bir Python dosyasında kurar. Yalnızca standart kitaplığı kullanır ve ağ gerektirmez.

## Yapay zekadan gelen regex neden test ister

Düzenli ifade yoğun bir yazımdır. Tek bir karakter neyi kabul ettiğini değiştirir ve yanlış bir kalıp çoğunlukla hata vermez. Yalnızca kötü veriyi içeri alır ya da iyi veriyi dışarıda bırakır. Bir yapay zeka asistanı, okunuşu düzgün olduğu halde kurallarınızı kaçıran bir kalıp üretebilir; tıpkı [yanlış bir bilgiyi güvenle söyleyebildiği](@guide:hallucination) gibi. Ona hiç söylemediğiniz kuralları bilemez.

İyi haber: regex doğrulaması en kolay şeylerden biridir. Her girdi için yanıt evet ya da hayırdır. Kalıpla birlikte gelen açıklamaya güvenmeniz gerekmez. Vakalara ihtiyacınız var.

## 1. adım: istemden önce kuralları yazın

Bir dakika ayırıp biçimi düz cümlelerle yazın. Sipariş kodu için:

- `ORD` büyük harfleriyle başlar.
- Ardından bir tire, dört rakam, bir tire ve dört rakam gelir.
- Rakam yalnızca 0 ile 9 arasıdır.
- Öncesinde ve sonrasında, boşluk ve satır sonu dahil, hiçbir şey olamaz.

Sonra iki taraf için de örnek listeleyin. En önemlisi reddedilecekler, çünkü her şeyi kabul eden bir kalıp tüm olumlu örneklerden geçer.

| Girdi | Eşleşmeli mi | Sınadığı kural |
| --- | --- | --- |
| `ORD-2026-0042` | Evet | Olağan durum |
| boş metin | Hayır | Hiçbir şey yazılmamış |
| `ORD-2026-42` | Hayır | Rakam az |
| `ORD-2026-00421` | Hayır | Rakam fazla |
| `ord-2026-0042` | Hayır | Küçük harf |
| `ORD-2026-0042` ve bir boşluk | Hayır | Sondaki karakterler |
| `ORD-2026-0042` ve bir satır sonu | Hayır | Sondaki satır sonu |
| Arap-Hint rakamları | Hayır | "Rakam" 0-9'dan geniş |

## 2. adım: yapay zekaya sorun

Kalıbı hangi dilin ya da aracın çalıştıracağını söyleyin, çünkü regex lehçeleri farklıdır. JavaScript için yazılmış bir kalıp Python'da, bir veritabanında ya da bir metin düzenleyicide farklı davranabilir.

```text
re.fullmatch ile kullanılacak, Python 3 için bir düzenli ifade yaz.
Biçim: ORD, tire, 4 rakam, tire, 4 rakam. Rakamlar yalnızca ASCII 0-9.
Eşleşmeli: ORD-2026-0042, ORD-1999-0000
Eşleşmemeli: ORD-2026-42, ord-2026-0042, "ORD-2026-0042 " (sonda boşluk)
İç içe tekrardan kaçın. Her parçayı tek satırda açıkla.
Sonra kalıbını bozabilecek beş girdi daha listele.
```

[Anthropic'in istem rehberi](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), örnekleri çıktıyı yönlendirmenin en güvenilir yollarından biri olarak tanımlar ve modelden yanıtını test ölçütlerine göre kontrol etmesini istemeyi önerir. Bu yardımcı olur, ama modelin kendini kontrol etmesi test değildir. İstemin son satırı yalnızca ek vaka fikirleri kaynağıdır. Her biri için beklenen yanıta kendiniz karar verin. İstemleri yapılandırma hakkında daha fazlası için [daha iyi istem yazma](@guide:prompts) yazısına bakın ya da [istem oluşturucuda](/tr/apps/prompt-builder/) bir taslak hazırlayın.

Örnek olarak gerçek müşteri kayıtlarını yapıştırmayın. [Güvenli yapay zeka kullanımı kontrol listesinin](@res:safety) özel veriler için genel olarak önerdiği gibi, aynı biçimde uydurma değerler üretin.

## 3. adım: testleri çalıştırın

Aşağıdaki dosyada `DRAFT`, **akla yatkın bir ilk yanıtı göstermek için elle yazılmış** bir kalıptır. Onu hiçbir model üretmedi ve herhangi bir ürün hakkında bir şey söylemez. Asistanınız ne döndürürse onunla değiştirin. Dosyayı `regex_test.py` olarak kaydedip `python3 regex_test.py` çalıştırın.

```python
import re
import subprocess
import sys

# DRAFT is a hand-written example of a plausible first answer, not real model output.
DRAFT = r"^ORD-\d{4}-\d{4}$"
FIXED = r"ORD-[0-9]{4}-[0-9]{4}"

# (text, should_match)
CASES = [
    ("ORD-2026-0042", True),
    ("ORD-1999-0000", True),
    ("", False),
    ("ORD-2026-42", False),
    ("ORD-2026-00421", False),
    ("ord-2026-0042", False),
    ("ORD-2026-0042 ", False),
    ("ORD-2026-0042\n", False),
    ("ORD-٢٠٢٦-0042", False),  # Arabic-Indic digits
    ("xORD-2026-0042", False),
]


def failures(pattern, whole=False):
    rx = re.compile(pattern)
    check = rx.fullmatch if whole else rx.match
    return [text for text, want in CASES if bool(check(text)) != want]


def finishes(pattern, text, seconds=2.0):
    """Run the match in a child process so a runaway pattern can be stopped."""
    child = "import re, sys; re.fullmatch(sys.argv[1], sys.argv[2])"
    try:
        subprocess.run([sys.executable, "-c", child, pattern, text],
                       check=True, timeout=seconds)
        return True
    except subprocess.TimeoutExpired:
        return False


print("draft fails on:", [ascii(t) for t in failures(DRAFT)])
print("fixed fails on:", [ascii(t) for t in failures(FIXED, whole=True)])

RISKY = r"(\w+\s?)+"
SAFER = r"\w+(?:\s\w+)*"
attack = "a" * 40 + "!"
print("risky finishes:", finishes(RISKY, attack))
print("safer finishes:", finishes(SAFER, attack))

assert len(failures(DRAFT)) == 2
assert failures(FIXED, whole=True) == []
assert not finishes(RISKY, attack)
assert finishes(SAFER, attack)
assert re.fullmatch(SAFER, "red blue green")
assert not re.fullmatch(SAFER, "red  blue")
assert not re.fullmatch(SAFER, "red ")
```

Şunu yazdırır:

```text
draft fails on: ["'ORD-2026-0042\\n'", "'ORD-\\u0662\\u0660\\u0662\\u0666-0042'"]
fixed fails on: []
risky finishes: False
safer finishes: True
```

Riskli kalıp zaman aşımıyla durdurulduğu için çalıştırma yaklaşık iki saniye sürer.

## 4. adım: iki hatayı okuyun

**Satır sonu.** [Python belgeleri](https://docs.python.org/3/library/re.html), `$` işaretinin dizenin sonunda ya da sondaki bir satır sonunun hemen öncesinde eşleştiğini söyler. Bu yüzden `re.match` ile `^...$`, satır sonu taşıyan bir kodu kabul eder. `re.fullmatch` ise dizenin tamamının eşleşmesini ister; bir doğrulayıcının ihtiyacı budur.

**Rakamlar.** Aynı belgeler, metin kalıplarında `\d` ifadesinin yalnızca 0-9 değil, her Unicode ondalık rakamıyla eşleştiğini söyler. Veriyi sonradan alan sistem düz rakam bekliyorsa `[0-9]` yazın ya da `re.ASCII` bayrağını verin.

Yalnızca olağan durumu denediğinizde iki hata da görünmez. İkisi de ortaya çıkar, çünkü vaka listesi kalıba göre değil kurallara göre yazılmıştır.

Gerçekten Unicode rakamları istiyorsanız vaka listesindeki beklenen değeri değiştirin. Test kararınızı kaydeder; sizin yerinize karar vermez.

## 5. adım: en kötü durumun süresini ölçün

Bazı kalıplar doğrudur ve yine de tehlikelidir. Birçok regex motoru geri izlemeyle çalışır: eşleşme başarısız olunca metni bölmenin başka yollarını dener. [OWASP'ın ReDoS sayfası](https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS), bazı kalıplarda yol sayısının girdi uzunluğuyla üstel olarak büyüdüğünü açıklar. Uyarı işareti, içinde başka bir tekrar ya da örtüşen seçenekler bulunan tekrarlı bir gruptur; örneğin `(a+)+$`.

`(\w+\s?)+` bu biçimdedir. Boşluk isteğe bağlı olduğundan, bir harf dizisi grubun turları arasında muazzam sayıda yolla bölünebilir. 40 harf ve ardından `!` ile eşleşme, verilen iki saniye içinde bitmedi. `\w+(?:\s\w+)*` biçimindeki yeniden yazım her yeni sözcükten önce bir ayırıcı ister; bu da belirsizliği kaldırır.

İki kalıp özdeş değildir. Riskli olan sondaki boşluğu kabul eder, güvenli olan etmez. Hız için bir kalıbı her değiştirdiğinizde, başka ne değiştiğini görmek için eşleşme ve ret vakalarını yeniden çalıştırın.

Zaman aşımı testi bir kanıt değil, denediğiniz girdiler hakkında bir bulgudur. Kalıbınızın tekrarladığı her karakter sınıfından uzun diziler deneyin; her biri başarısızlığı zorlayan bir karakterle bitsin.

## Yeni bir tahmin değil, onarım isteyin

Bir vaka başarısız olduğunda kalıbı, başarısız girdiyi, ne olduğunu ve ne beklediğinizi geri gönderin:

```text
Kalıp: ^ORD-\d{4}-\d{4}$  re.match ile kullanıldı
Girdi: "ORD-2026-0042\n"  sonuç: eşleşti  beklenen: eşleşmemeli
Yalnızca bunu düzelt ve hangi parçanın buna yol açtığını açıkla.
```

Onarımdan sonra **tüm** vakaları yeniden çalıştırın. Bir girdi için yapılan düzeltme başkasını bozabilir. Bu, [istemi değiştirmeden önce test etme](@guide:llm-eval) alışkanlığının aynısıdır, yalnızca daha ucuzdur, çünkü notlandırma kesindir.

Vakaları kodun yanında tutun. İleride biri kalıbı düzenlediğinde eski kurallar yine kontrol edilir. Projenizin içinde bir kodlama asistanı kullanıyorsanız, [Claude Code başlangıç rehberi](@guide:claude-code) böyle bir dosyayı ona nasıl çalıştırtacağınızı gösterir; vakalarda yaptığı değişiklikleri kalıpta yaptıkları kadar dikkatle okuyun.

## Regex'in yanlış araç olduğu durumlar

Girdi iç içe yapı ya da yayımlanmış bir dilbilgisi içeriyorsa, örneğin HTML, JSON ya da tırnaklı alanlı CSV, bir ayrıştırıcı veya kitaplık kullanın. Tarihlerde bir kalıp biçimi denetleyebilir, ama 30 Şubat'ın var olmadığını anlayamaz; değeri `datetime` ile ayrıştırın. E-posta adreslerinde gevşek bir biçim kontrolü ve bir onay iletisi, çok uzun bir kalıptan daha fazlasını söyler.

## Derine inin

**Kaçış.** Python kalıplarını ham dize olarak, `r"..."` biçiminde yazın; böylece ters eğik çizgiler regex motoruna değişmeden ulaşır. Kullanıcı metninden kalıp kuruyorsanız o metni `re.escape` işlevinden geçirin.

**Uzunluk sınırları.** Eşleştirmeden önce girdinin uzunluğunu kontrol edin. Bu, yavaş bir kalıbın ne kadar kötüleşebileceğine ucuz bir sınır koyar; yine de 40 harflik vakanın gösterdiği gibi üstel kalıplar kısa girdilerde de takılabilir.

**Rastgele girdiler.** Elle seçilen vakaların ötesinde, biçiminizin kullandığı karakterlerden çok sayıda dize üretin ve regex'i `split` ve `isdigit` ile yazılmış daha sade ikinci bir kontrolle karşılaştırın. `isdigit` işlevinin ASCII dışı rakamları da kabul ettiğini unutmayın; `isascii` de test edin.

**Diğer motorlar.** Bu düzenek yalnızca Python davranışını test eder. Kalıp bir tarayıcıda ya da veritabanında çalışacaksa aynı vakaları orada çalıştırın.

## Önemli çıkarımlar

- Yapay zekanın kalıbını okumadan önce kuralları ve ret vakalarını yazın.
- `re.fullmatch` ile doğrulayın; ASCII rakam kastediyorsanız `[0-9]` kullanın.
- İç içe ya da örtüşen tekrarı zaman aşımı testi çalıştırma gerekçesi sayın.
- Ne kadar küçük olursa olsun her değişiklikten sonra tüm vakaları yeniden çalıştırın.
- Test dosyasını kalıbı kullanan kodun yanında tutun.

## Sık sorulan sorular

### Yapay zekanın açıkça anlattığı bir regex'e güvenebilir miyim?

Yalnızca açıklamaya dayanarak hayır. Açık bir açıklama, motorun ne yaptığını değil, yazanın niyetini anlatıyor olabilir. Vakaları çalıştırın.

### Kaç test vakası yeter?

Sabit bir sayı yok. Her kuralı yalnızca o kuralı bozan en az bir girdiyle, ayrıca boş girdi, iki uçta fazladan karakter ve neredeyse eşleşen uzun bir diziyle kapsayın.

### Verilerimi isteme yapıştırmak güvenli mi?

Aynı biçimde uydurma değerler kullanın. Gerçek bir şey paylaşmadan önce hizmetin veri koşullarını okuyun; bu sitenin yapay zekayı nasıl kullandığını [yapay zeka içerik sayfasında](@page:ai) görebilirsiniz.

### Python kullanmıyorsam?

Yöntem aynıdır: beklenen sonuçları olan bir girdi listesi, kalıbı kullanacak motorda çalıştırılır.

Sıradaki adım: kendi işinizden bir biçim üzerinde alıştırma yapın. Reddedilen her vakanın hangi kuralı koruduğunu söyleyebildiğinizde tamamdır.
