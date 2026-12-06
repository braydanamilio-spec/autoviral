---
id: clean-csv
title: Dağınık Bir CSV'yi Yapay Zeka ve Python ile Temizleyin
description: Temizleme kurallarını yapay zeka önersin, Python uygulasın. Reddedilen satırları görünür tutan ve her kaydı sayan, çalıştırılabilir bir stdlib betiği.
order: 223
category: workflows
tags: CSV|veri temizleme|Python
tagkeys: csv|data-cleaning|python
flow: Ham dosyayı kopyalayın>Güvenle örnekleyin>Yapay zeka kural önersin>Python uygulasın>Sayıları tutturun
glance: Yapay zeka yapar=kural önerir|Python yapar=her seferinde aynı biçimde uygular|Asla=sessizce silme ya da tahmin
anchors: dağınık CSV temizleme|Python ile CSV temizleme|yapay zeka ile veri temizleme|CSV temizleme betiği
sources: Python: csv module|https://docs.python.org/3/library/csv.html;;RFC 4180: CSV format|https://www.rfc-editor.org/rfc/rfc4180;;Python: utf-8-sig codec|https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig;;OWASP: CSV injection|https://community.owasp.org/attacks/CSV_Injection;;Python: unicodedata|https://docs.python.org/3/library/unicodedata.html
related: ai-for-excel, structured-output, faq-chatbot, prompts, safety
level: Orta düzey
value: Açık tarih ve ondalık kuralları, reddedilen satır raporu, kayıt mutabakatı ve elektronik tablo formül koruması olan, test edilmiş bir stdlib temizleyici.
format: mini-project
opening: answer-first
date: 2027-02-16
publish_at: 2027-02-16T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Dağınık bir CSV'yi yapay zeka ve Python ile temizlemek için dosyanın tamamını bir sohbet botuna yapıştırıp temiz bir kopya istemeyin. Ona sütun adlarını ve anonimleştirilmiş birkaç satır gösterin, **kural önermesini** isteyin, bu kuralları kendiniz kontrol edin ve uygulamayı bir betiğe bırakın. Betik 5.000. satıra tam olarak 5. satır gibi davranır, reddedilen her kaydı gerekçesiyle saklar ve gelecek ay yeniden çalıştırılabilir. Bu mini projede o betiği yalnızca standart kütüphaneyle kuracaksınız.

## Dağınık dosya ve hedef

Örnek, alışılmış sorunları taşıyan küçük bir sipariş dışa aktarımıdır:

- başta bir bayt sırası işareti (BOM) ve virgül yerine noktalı virgül;
- iki tarih biçimi ve gerçekte var olmayan bir tarih;
- adlarda fazladan boşluklar;
- iki farklı biçimde yazılmış aynı kategori ve bir bilinmeyen kategori;
- iki kez girilmiş aynı sipariş, kısa bir satır ve `=` ile başlayan bir hücre.

Hedef, hiç sorunu olmayan bir dosya değildir. Hedef temiz bir dosya **ve** temizlenemeyenlerin listesidir; iyi + reddedilen + yinelenen kayıt sayısı girdi kayıt sayısına eşit olmalıdır. Boş satırlar yok sayılır.

## 1. adım: aslını koruyun

Ham dosyayı salt okunur tutun ve sonuçları yeni bir dosyaya yazın. Veride adlar, e-posta adresleri ya da hesap bilgileri varsa, çevrim içi bir asistana herhangi bir şey göstermeden önce bunları uydurma değerlerle değiştirin ve işvereninizin kurallarına uyun. [Yapay zekayı güvenli kullanma](@guide:safety) rehberine ve [güvenli kullanım kontrol listesine](@res:safety) bakın.

## 2. adım: yapay zekadan veri değil, kural isteyin

```text
İşte bir CSV dışa aktarımından sütun adları ve uydurma 8 satır.
Gördüğün her veri kalitesi sorununu listele.
Her biri için bir kural öner: ne değiştirilecek, ne reddedilecek ve neye karar veremiyorsun.
Satırları yeniden yazma. Emin değilsen tarih sırasını ve ondalık işaretini bana sor.
```

Son cümle önemlidir. `05/12/2026` bir geleneğe göre 5 Aralık, başka birine göre 12 Mayıs'tır ve o tek değerin içinde hangisi olduğunu söyleyen hiçbir şey yoktur. `1.250` bin iki yüz elli de olabilir, bir tam çeyrek de. Bunlar dosyayı dışa aktaran sisteme ait olgulardır; öğrenin, kimsenin tahmin etmesine izin vermeyin. Kategoriler için de aynısı geçerlidir: asistan iki yazımın tek grup olduğunu önerebilir, kararı siz verirsiniz. [Daha iyi istemler](@guide:prompts) burada işe yarar; kuralları veri olarak geri almak istiyorsanız [bir LLM'den güvenilir JSON alma](@guide:structured-output) yazısına bakın.

| Karar | Kim verir | Nerede durur |
| --- | --- | --- |
| Tarih sırası, ondalık işareti | Siz, kaynak sisteme göre | `RULES` |
| Hangi yazımlar tek kategori | Yapay zeka önerir, siz onaylarsınız | `RULES` |
| Neyin yinelenen sayılacağı | Siz | betik |
| Kuralların uygulanması | Python | betik |

## 3. adım: kuralları Python'da uygulayın

Betik Python 3.9 veya üstünü gerektirir. Ağ ya da anahtar kullanmaz.

```python
import csv, io, re, unicodedata
from datetime import datetime
from decimal import Decimal

def tidy(value):
    return " ".join(unicodedata.normalize("NFC", value).split())

def read_rows(data, delimiter=None):
    text = data.decode("utf-8-sig")  # fails loudly if the file is not UTF-8
    if delimiter is None:
        first = text.split("\n", 1)[0]
        delimiter = max(",;\t", key=first.count)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter, strict=True)
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if not rows:
        raise ValueError("file is empty")
    header = [tidy(h).lower().replace(" ", "_") for h in rows[0]]
    if "" in header or len(set(header)) != len(header):
        raise ValueError(f"empty or repeated column name: {header}")
    return header, rows[1:]

def parse_date(value, formats):
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    raise ValueError("unknown date")

def parse_amount(value, decimal_mark):
    group = "," if decimal_mark == "." else "."
    g, d = re.escape(group), re.escape(decimal_mark)
    if not re.fullmatch(rf"-?([1-9][0-9]{{0,2}}({g}[0-9]{{3}})+|[0-9]+)({d}[0-9]+)?", value):
        raise ValueError("unknown amount")
    return format(Decimal(value.replace(group, "").replace(decimal_mark, ".")), "f")

def clean(data, rules, delimiter=None):
    header, rows = read_rows(data, delimiter)
    missing = {rules["date"], rules["amount"], rules["category"]} - set(header)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")
    categories = {tidy(k).casefold(): v for k, v in rules["categories"].items()}
    good, rejected, seen, duplicates = [], [], set(), 0
    for number, row in enumerate(rows, 2):  # record number; the header is 1
        if len(row) != len(header):
            rejected.append((number, "wrong number of fields", row))
            continue
        record = {key: tidy(value) for key, value in zip(header, row)}
        try:
            record[rules["date"]] = parse_date(record[rules["date"]], rules["date_formats"])
            record[rules["amount"]] = parse_amount(record[rules["amount"]], rules["decimal_mark"])
            name = record[rules["category"]].casefold()
            record[rules["category"]] = categories[name]
        except KeyError:
            rejected.append((number, "unknown category", row))
            continue
        except ValueError as error:
            rejected.append((number, str(error), row))
            continue
        key = tuple(record.values())
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        good.append(record)
    return header, good, rejected, duplicates

def safe_cell(value):
    """Mark text that a spreadsheet could run as a formula. Plain negative numbers stay."""
    if value.startswith(("=", "+", "-", "@", "\t", "\r", "\n", "＝", "＋", "－", "＠")):
        if not re.fullmatch(r"-[0-9]+(\.[0-9]+)?", value):
            return "'" + value
    return value

def to_csv(header, records):
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow([safe_cell(h) for h in header])
    for record in records:
        writer.writerow([safe_cell(record[h]) for h in header])
    return out.getvalue()

RAW = ("\ufeffOrder Date;Customer;Category;Amount\r\n"
       "05/12/2026;  Ana   Silva ;Office;1.250,50\r\n"
       "2026-12-05;Ana Silva;office supplies;1250,50\r\n"
       "31/02/2026;Bo;office;10,00\r\n"
       "06/12/2026;=SUM(A1:A9);Travel;-20,00\r\n"
       "07/12/2026;Chi;gadgets;5,00\r\n"
       "08/12/2026;Dee;travel\r\n").encode("utf-8")

RULES = {
    "date": "order_date", "amount": "amount", "category": "category",
    "date_formats": ["%d/%m/%Y", "%Y-%m-%d"],
    "decimal_mark": ",",
    "categories": {"office": "Office", "office supplies": "Office", "travel": "Travel"},
}

header, good, rejected, duplicates = clean(RAW, RULES)
print(to_csv(header, good).replace("\r\n", "\n"), end="")
for number, reason, row in rejected:
    print("rejected record", number, reason)
print("duplicates removed:", duplicates)
assert len(good) + len(rejected) + duplicates == len(read_rows(RAW)[1])
assert (len(good), len(rejected), duplicates) == (2, 3, 1)

```

`clean_csv.py` olarak kaydedip `python3 clean_csv.py` çalıştırın. 2026-12-05 tarihli çalıştırmanın çıktısı:

```text
order_date,customer,category,amount
2026-12-05,Ana Silva,Office,1250.50
2026-12-06,'=SUM(A1:A9),Travel,-20.00
rejected record 4 unknown date
rejected record 6 unknown category
rejected record 7 wrong number of fields
duplicates removed: 1
```

Altı kayıt girdi: ikisi temiz çıktı, üçü reddedildi, biri yinelenen kayıttı. Kayıt numarası, başlık 1 olacak şekilde boş olmayan kayıtları sayar; boş satırlar ya da bir alanın içinde satır sonları varsa editördeki satır numarasından farklı olabilir.

## 4. adım: betik neden böyle davranır

**Okuma.** Python'un [csv belgeleri](https://docs.python.org/3/library/csv.html), tırnak içindeki alanlarda satır sonlarının doğru okunması için dosyaların `newline=''` ile açılmasını söyler; betik aynı işi `io.StringIO` ile yapar. [`utf-8-sig` kodlayıcısı](https://docs.python.org/3/library/codecs.html#module-encodings.utf_8_sig) baştaki bayt sırası işaretini kaldırır; aksi halde bu işaret ilk sütun adına yapışırdı. Başka kodlamadaki bir dosya hata verir; gerçek kodlamayı öğrenip o satırı değiştirin.

**Ayırıcı.** Betik ilk satırdaki virgül, noktalı virgül ve sekmeleri sayar. Bu, başlık diğer karakterleri içeriyorsa başarısız olan basit bir tahmindir; ayırıcıyı biliyorsanız `delimiter=` ile verin. Standart kütüphanede `csv.Sniffer` de vardır, o da bir sezgisel yöntemdir.

**Yapı.** Bir standart değil, bilgilendirici bir açıklama olan [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180), her satırda aynı sayıda alan olması gerektiğini ve boşlukların alanın parçası olduğunu söyler. Gerçek dosyalar değişir. Betik, alan sayısı yanlış olan kaydı doldurmak yerine reddeder, çünkü eksik değer ortada olabilir. `strict=True`, hatalı tırnaklanmış girdinin hata vermesini sağlar.

**Değerler.** Metin, [unicodedata sayfasında](https://docs.python.org/3/library/unicodedata.html) anlatıldığı gibi NFC'ye normalleştirilir ve bir alanın içindeki satır sonları dahil ardışık boşluk karakterleri tek boşluk olur. Satır sonlarının önemli olduğu notlarınız varsa `tidy` işlevini değiştirin. Tutarlar `Decimal` ve katı bir kalıp kullanır; böylece `1,2,3` 123 diye okunmak yerine reddedilir, nokta binlik ayırıcıyken `0.500` de reddedilir. `1.250` gibi bir değer yine de `decimal_mark` ayarınıza göre okunur, dolayısıyla o ayarın doğru olması gerekir.

**Yinelenenler.** Satırlar yalnızca temizlenmiş tüm sütunlar eşleştiğinde yinelenen sayılır. Değerleri birebir aynı olan iki gerçek satın alma da birleştirilirdi; mümkünse dışa aktarıma bir sipariş kimliği ekleyin.

**Formüller.** `=SUM(A1:A9)` gibi bir hücre bir elektronik tablo tarafından çalıştırılabilir. [OWASP'ın CSV enjeksiyonu sayfası](https://community.owasp.org/attacks/CSV_Injection) riskli ilk karakterleri listeler. Betik başa bir kesme işareti ekler, ancak OWASP, Excel'in kaydedip yeniden açtıktan sonra bu korumayı kaldırabileceği ve her programa uyan tek bir yöntem olmadığı konusunda uyarır. Yabancılardan gelen dosyaları güvenilmez sayın.

## 5. adım: kendi dosyanızda çalıştırın

`RAW` örneğini `open("orders.csv", "rb").read()` ile değiştirin, `RULES` içeriğini düzenleyin, yalnızca örneğin sayılarıyla eşleşen son `assert` satırını silin ve sonucu yazın:

```text
with open("orders_clean.csv", "w", newline="", encoding="utf-8-sig") as f:
    f.write(to_csv(header, good))
```

Ardından mutabakat yapın. Kayıtları sayın, kaynak sistemden bildiğiniz bir toplamı karşılaştırın ve rastgele on temiz satırı asıllarının yanında açın. Reddedilen her kaydı okuyun. Birçoğu aynı gerekçeyi taşıyorsa bir kural eksiktir; kuralı ekleyip dosyanın tamamını yeniden çalıştırın. Çıktıyı elle düzenlemeyin.

## Derine inin: büyük dosyalar ve tekrar çalıştırmalar

Bu sürüm tüm dosyayı bellekte tutar; mütevazı dışa aktarımlar için bu sorun değildir. Büyük dosyalarda kayıt kayıt okuyup yazın ve yinelenen tespiti için yalnızca bir anahtar kümesi saklayın. pandas gibi kütüphaneler daha fazla araç sunar; bedeli bir bağımlılık ve denetlemeniz gereken tür tahminidir.

Kuralları ve küçük bir test dosyasını betiğin yanında tutun. Yeni bir tür dağınıklık ortaya çıktığında önce test dosyasına bir satır ekleyin, sonra kuralı değiştirin. İş bir elektronik tabloda yürüyorsa ve sorun içe aktarma değil bir formülse, [Excel için yapay zeka](@guide:ai-for-excel) rehberimizi kullanın. Yapay zekanın önerdiği kurallar, diğer [halüsinasyonlar](@guide:hallucination) gibi kendinden emin biçimde yanlış olabilir; [doğrulama kontrol listesi](@res:hallucination) yararlı bir alışkanlıktır.

## Sık sorulan sorular

### CSV'yi bir yapay zeka aracına yükleyip temizlemesini isteyebilir miyim?

Çok küçük ve hassas olmayan bir dosyada deneyebilirsiniz, ama her satırı doğrulamanız gerekir. Betik, değişiklikleri incelenebilir ve tekrarlanabilir kılar.

### Neden hatalı satırlar otomatik silinmiyor?

Reddedilen bir satır, yazım hatası olan gerçek bir sipariş olabilir. Biri kaynağında düzeltebilsin diye gerekçesiyle birlikte saklayın.

### Karışık biçimli tarihleri nasıl temizlerim?

Kaynağın ürettiğini bildiğiniz biçimleri sırayla listeleyin. Aynı kalıp için hem gün-önce hem ay-önce biçimini asla eklemeyin: belirsiz değerler hangisi önce geliyorsa ona göre okunurdu.

### Betik özgün dosyamı değiştirir mi?

Hayır. Örnek baytları bir dizeden okur; dosya sürümü de girdiyi yalnızca okur. Farklı bir dosya adına yazın.
