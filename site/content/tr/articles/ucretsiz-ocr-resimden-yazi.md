---
id: ocr-text
title: Ücretsiz OCR: Fotoğraftan veya Taranmış PDF'den Metin Çıkarma
seo_title: Ücretsiz OCR: Resimden ve PDF'den Yazı Kopyalama
description: Fotoğraf veya taranmış PDF'yi metne çevirmenin ücretsiz yolları: telefon, Windows, Google Docs, Tesseract, OCRmyPDF ve hata yakalayan Python kontrolü.
order: 214
category: workflows
tags: OCR|taranmış PDF|ücretsiz araçlar
tagkeys: ocr|pdf|free-tools
flow: Temiz bir görüntü alın>Araç seçin>Metni çıkarın>Sayıları ve adları kontrol edin>Özgün dosyayla kaydedin
glance: Tek fotoğraf=telefon veya Windows metin araçları|Taranmış PDF=OCRmyPDF|Her zaman kontrol=sayılar, adlar, tablolar
anchors: ücretsiz OCR|resimden yazı kopyalama|taranmış PDF'yi aranabilir yapma|OCR hatası kontrolü
sources: Google Drive Help: convert PDF and photo files to text|https://support.google.com/drive/answer/176692?hl=en;;Apple: copy text from a photo with Live Text|https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios;;Microsoft: use Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Microsoft: copy text from pictures in OneNote|https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4;;Tesseract: improving the quality of the output|https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html;;Tesseract: command line usage|https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html;;Tesseract: language data files|https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html;;OCRmyPDF: introduction|https://ocrmypdf.readthedocs.io/en/latest/introduction.html;;OCRmyPDF: cookbook|https://ocrmypdf.readthedocs.io/en/latest/cookbook.html
related: ai-summarize-documents, ai-for-excel, canva-ai-slides, hallucination, ai-privacy-checklist
level: Başlangıç
value: Ücretsiz OCR yolları için bir karar tablosu ve karakter hata oranı, karışık sözcükler ve yeniden toplanan tutarlarla yanlış rakamları bulan çalıştırılabilir bir Python kontrolü.
format: troubleshooting
opening: question
date: 2027-02-02
publish_at: 2027-02-02T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Bir resimdeki veya taramadaki sözcükleri yeniden yazmadan mı almak istiyorsunuz? Elinizde olanı kullanın. Tek bir fotoğraf için telefonunuzun veya bilgisayarınızın metin aracını kullanın. Yüklemenize izin verilen bir resim veya küçük PDF için dosyayı Google Drive'dan Google Docs ile açın. Gizli tutmak ve aranabilir kılmak istediğiniz taranmış bir PDF için kendi bilgisayarınızda **OCRmyPDF** çalıştırın. Sonra her sayıyı ve adı özgün belgeyle karşılaştırın, çünkü OCR sessizce hata yapar.

OCR, optik karakter tanıma demektir: yazılım harflerin resmine bakar ve hangi karakterler olduklarını tahmin eder. "Tahmin" sözcüğü önemlidir. Size kusursuz görünen bir tarama yine de 7'yi 1'e çevirebilir.

## Yolu tek tabloda seçin

| Malzemeniz | Ücretsiz yol | Cihazınızda kalır mı? | Dikkat edin |
| --- | --- | --- | --- |
| iPhone'da kayıtlı fotoğraf | Live Text | Apple'ın gizlilik koşullarına bakın | Her dilde veya bölgede yok |
| Windows 11 ekranındaki bir şey | Snipping Tool, Text actions | Evet, Microsoft'a göre | Kopyalayıp yapıştırın, sonra kontrol edin |
| Notlarınızın içindeki resim | OneNote, Copy Text from Picture | Eşitleme ayarınıza bağlı | Tanıma biraz sürebilir |
| Resim veya küçük PDF | Google Drive, Google Docs ile açma | Hayır, yüklenir | Tablolar ve sütunlar çoğu zaman kaybolur |
| Taranmış, çok sayfalı PDF | OCRmyPDF | Evet | Kurulum ve terminal gerekir |
| Betikte tek tek resimler | Tesseract | Evet | Görüntü kalitesi çok önemli |

Kimlik belgelerini, sağlık kayıtlarını veya sözleşmeleri herhangi bir yere yüklemeden önce [gizlilik ayarları kontrol listesini](@guide:ai-privacy-checklist) okuyun. Belgeyi paylaşma hakkı sizde değilse onu yerelde tutun.

## Yol 1: zaten elinizde olan araç

**iPhone.** [Apple'ın kılavuzu](https://support.apple.com/guide/iphone/interact-with-content-in-a-photo-or-video-iph37fdd714b/ios) şöyle anlatıyor: Language & Region ayarlarında Live Text'in açık olduğundan emin olun, fotoğrafı açın, metin algılama düğmesine dokunun, metni seçip kopyalayın. Bir nota yapıştırın. Live Text her dil ve bölge için sunulmaz; sizinkinin kapsandığını kontrol edin.

**Windows 11.** [Microsoft'un Snipping Tool sayfası](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b) bir ekran kesiti alıp **Text actions** seçmenizi, ardından metnin bir kısmını veya tamamını kopyalamanızı söyler. Microsoft bu tanımanın cihazınızda yerel olarak çalıştığını belirtir.

**OneNote.** Resmi ekleyin, sağ tıklayın ve **Copy Text from Picture** seçin. Çok sayfalı bir çıktı için OneNote tek sayfayı veya tüm sayfaları kopyalayabilir. [Microsoft'un notuna göre](https://support.microsoft.com/en-us/office/copy-text-from-pictures-and-file-printouts-using-ocr-in-onenote-93a70a2f-ebcd-42dc-9f0b-19b09fd775b4), resim hâlâ işlenirken komut hemen görünmeyebilir.

## Yol 2: Google Drive'dan Google Docs'a

Bilgisayarda dosyayı Drive'a yükleyin, sağ tıklayın, **Open with**, ardından **Google Docs** seçin. Tanınan metni içeren yeni bir belge elde edersiniz.

[Google'ın yardım sayfası](https://support.google.com/drive/answer/176692?hl=en), aracı suçlamadan önce bilinmesi gereken koşullar koyar:

- Dosya 2 MB veya daha küçük olmalı.
- Metin en az 10 piksel yüksekliğinde olmalı.
- Sayfa doğru yönde olmalı, bu yüzden önce döndürün.
- Eşit ışıklı ve belirgin kontrastlı keskin görüntüler, yaygın yazı tipleri gibi, en iyi sonucu verir.
- Kalın, italik ve satır sonları büyük olasılıkla korunur. Listeler, tablolar, sütunlar ve dipnotlar büyük olasılıkla korunmaz.

PDF'niz daha büyükse bölün veya aşağıdaki yerel yolu kullanın.

## Yol 3: taranmış PDF'ler için yerel ve gizli

[OCRmyPDF](https://ocrmypdf.readthedocs.io/en/latest/introduction.html) açık kaynaklıdır. Tesseract motorunu kullanır ve taranmış PDF'ye bir metin katmanı ekler; sayfa tarama gibi görünmeye devam ederken arama ve kopyalama yapabilirsiniz. Kurduktan sonra (sisteminiz için belgelerini izleyin) temel komut şudur:

```bash
ocrmypdf -l eng input.pdf output.pdf
```

[Cookbook sayfasındaki](https://ocrmypdf.readthedocs.io/en/latest/cookbook.html) yararlı seçenekler:

- Karışık diller için `-l eng+fra`; her dil paketi kurulu olmalı. `-l` olmadan İngilizce varsayılır.
- `--deskew` hafif eğik sayfaları düzeltir.
- `--rotate-pages` yan veya baş aşağı duran sayfaları düzeltir.
- `--sidecar output.txt` tanınan metni ayrıca düz bir dosyaya yazar.

PDF zaten metin içeriyorsa program varsayılan olarak hata verip durur. Bu, OCR'a hiç ihtiyacınız olmayabileceğine dair bir ipucudur: önce PDF okuyucunuzda metin seçmeyi deneyin.

Tek bir resim için [Tesseract'ın komut satırı](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html), çıktı adı olarak `-` verildiğinde metni ekrana yazdırır:

```bash
tesseract page.png - -l eng
```

[Dil listesi](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html) her dile bir kod verir; örneğin Vietnamca için `vie`. Komutun sonuna `tsv` eklemek, tanınan her sözcüğün güven değerini içeren `conf` sütunlu bir tablo verir. Düşük değerler önce nereye bakacağınızı söyler. Yüksek değer doğruluk kanıtı değildir.

## Sonuç çöpse

Araç değiştirmeden önce görüntüyü düzeltin. [Tesseract kalite kılavuzu](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) olağan nedenleri sıralar:

| Belirti | Olası neden | Ne denenmeli |
| --- | --- | --- |
| Her yerde çok sayıda yanlış harf | Düşük çözünürlük | 300 DPI veya üzerinde yeniden tarayın |
| Satırlar birleşmiş veya karışmış | Eğik sayfa | Eğikliği giderin veya tam karşıdan yeniden çekin |
| Kenarlarda tuhaf semboller | Koyu tarayıcı kenarlıkları | Kırpıp atın |
| Dar kırpmada boş veya zayıf sonuç | Kenar boşluğu yok ya da çok büyük | Küçük bir kenar bırakın |
| Benekler noktalama olarak okunmuş | Gürültü | Daha iyi ışık, daha temiz tarama |
| Tablo değerleri karışmış | Düzen anlaşılmamış | Sütunları kırpın veya tabloyu elle yazın |

Telefonla çekerken cihazı sayfaya paralel tutun, parlamayı önlemek için yandan aydınlatın ve kadrajı sayfayla doldurun.

El yazısı ayrı bir sorundur. OCRmyPDF belgeleri el yazısını tanıyamadığını söyler. Ayrıca çok sütunlu okuma sırasının yanlış çıkabileceği ve anlamsız metin bildirebileceği konusunda uyarır.

## Hataları kontrol edin, yalnızca göz atmayın

Göz gezdirmek tam da paraya mal olan hataları kaçırır. Üç ucuz kontrol kullanın:

1. Bir örnek üzerinde **ölçün**: birkaç satırı elle yazıp karşılaştırın.
2. `B1ue` gibi harf ve rakamı karıştıran **şüpheli sözcükleri işaretleyin**.
3. Aritmetik içeren her şeyi **yeniden hesaplayın**: satır tutarları ve toplamlar.

Bunu `check_ocr.py` adıyla kaydedip `python3 check_ocr.py` çalıştırın. Yalnızca standart kütüphaneyi kullanır. Fiş, yöntemi göstermek için **elle uydurulmuştur**; hiçbir OCR motoru üretmedi.

```python
import re
from unicodedata import normalize

# Made-up sample: a pretend receipt. TRUTH is typed by hand from the picture,
# OCR imitates typical misreadings. No OCR engine produced it.
TRUTH = """Notebook 2 x 15000 = 30000
Blue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12000
TOTAL 57000"""
OCR = """Notebook 2 x 15000 = 30000
B1ue pen 3 x 5000 = 15000
Folder 1 x 12000 = 12O00
TOTAL 51000"""


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def error_rate(truth, got):
    truth, got = normalize("NFC", truth), normalize("NFC", got)
    return edit_distance(truth, got) / len(truth)


def mixed_tokens(text):
    """Words that contain both letters and digits: B1ue, 12O00."""
    return [w for w in re.findall(r"\w+", text)
            if re.search(r"\d", w) and re.search(r"[^\W\d_]", w)]


def check_sums(text):
    problems, running = [], 0
    for n, line in enumerate(text.splitlines(), 1):
        item = re.search(r"(\d+) x (\d+) = (\w+)$", line)
        total = re.search(r"^TOTAL (\w+)$", line)
        if item:
            qty, price, shown = item.groups()
            amount = int(qty) * int(price)
            running += amount
            if shown != str(amount):
                problems.append(f"line {n}: {qty} x {price} is {amount}, text says {shown}")
        elif total and total.group(1) != str(running):
            problems.append(f"line {n}: items add to {running}, text says {total.group(1)}")
    return problems


print(f"character error rate: {error_rate(TRUTH, OCR):.1%}")
print("mixed tokens:", mixed_tokens(OCR))
for p in check_sums(OCR):
    print(p)

assert edit_distance(TRUTH, OCR) == 3
assert mixed_tokens(OCR) == ["B1ue", "12O00"]
assert len(check_sums(OCR)) == 2
assert check_sums(TRUTH) == [] and mixed_tokens(TRUTH) == []
```

Şunu yazdırır:

```text
character error rate: 3.4%
mixed tokens: ['B1ue', '12O00']
line 3: 1 x 12000 is 12000, text says 12O00
line 4: items add to 57000, text says 51000
```

Üç yanlış karakter yalnızca %3,4 hata oranı verir ve bu kulağa iyi gelir. Yine de toplam yanlıştır. Üçüncü hata, yani 57.000'in 51.000 okunması, harfle rakamı karıştırmaz; onu yalnızca aritmetik kontrol yakalar. Tek bir puanın yetmemesinin nedeni budur.

`check_sums` içindeki kalıpları kendi düzeninize uyarlayın ve `TRUTH` ile `OCR` yerine kendi metninizi koyun. Örnek sonuçları sabitleyen `assert` satırlarını güncelleyin veya kaldırın.

## Yapay zeka asistanıyla temizleme

Bir sohbet asistanı bozuk satır kaymalarını düzeltebilir veya satırları tabloya çevirebilir. Aynı zamanda bir sayıyı sessizce "düzeltebilir" veya eksik bir sözcük uydurabilir; bu bir tür [halüsinasyondur](@guide:hallucination). Siz onaylamadıkça her karakteri değiştirmeden bırakmasını, okunamayan yerleri `[?]` ile işaretlemesini isteyin; sonra çıktısını yalnızca hafızanızla değil OCR metniyle karşılaştırın.

Uzun belgeler için [yapay zeka ile PDF özetleme](@guide:ai-summarize-documents) rehberine bakın ve önce OCR çalıştırın. Tabloları elektronik tabloya taşımak için [Excel için yapay zeka](@guide:ai-for-excel) yazısını okuyun. Alıntılayacağınız rakamlar için [doğruluk kontrol listesini](@res:hallucination) yakında tutun.

## Derine inin

**Karakter ve sözcük hata oranı.** Betik, düzenleme mesafesini (ekleme, silme, değiştirme) başvuru metninin uzunluğuna böler. Sözcük hata oranı aynısını sözcüklerle yapar ve daha serttir, çünkü tek yanlış harf sözcüğün tamamını bozar. İkisi de bir insanın yazdığı güvenilir bir başvuru gerektirir.

**Aksanlı dillerde Unicode önemlidir.** Aynı aksanlı harf tek bir kod noktası veya harf artı işaret olarak saklanabilir. Betik, aynı görünen metin hata sayılmasın diye iki metni önce tek bir biçime normalleştirir.

**Sorunlu yerden örnek alın.** Uzun bir arşivde yalnızca ilk sayfayı değil, en kötü taramalardan sayfaları da kontrol edin. Hata oranı ne derse desin, hukuki, tıbbi veya mali her şeyde tüm rakamları kontrol edin.

**Özgün dosyayı saklayın.** OCR çıktısı kolaylık amaçlı bir kopyadır. Kanıt yine taramadır; ikisini de saklayın ve benzer adlandırın.

## Bunun işe yaramadığı yerler

Süslü yazı tipleri, metin üstündeki damgalar, soluk termal kağıt, el yazısı ve yoğun çok sütunlu düzenler ücretsiz araçları çoğu zaman yener. Bu durumlarda elle yazmak düzeltmekten hızlı olabilir. Aritmetik kontrol yalnızca sayıların tutması gereken yerde işe yarar; yanlış bir hesap numarasını veya yanlış okunan bir adı doğrulayamaz.

## Temel çıkarımlar

- Tek bir resim için yerleşik telefon veya Windows aracını kullanın.
- Taranmış PDF bilgisayarınızda kalmalıysa OCRmyPDF kullanın.
- Araç değiştirmeden önce görüntüyü iyileştirin.
- Sayıları ve adları doğrulayın, toplamları yeniden hesaplayın.
- Özgün taramayı metnin yanında saklayın.

## Sık sorulan sorular

### Ücretsiz OCR faturalar için yeterli mi?

İlk taslak için çoğu zaman evet, kontrol etmeden asla. Toplamları yeniden hesaplayın ve belge ve hesap numaraları gibi tanımlayıcıları karakter karakter karşılaştırın.

### Bir PDF'nin taranmış olduğunu nasıl anlarım?

Okuyucunuzda bir cümle seçmeyi deneyin. Yalnızca sayfanın tamamını resim olarak seçebiliyorsanız büyük olasılıkla taramadır.

### OCR tablo düzenimi koruyabilir mi?

Buna güvenmeyin. Google tabloların ve sütunların büyük olasılıkla algılanmadığını söylüyor, Tesseract kılavuzu da ek düzen çalışması olmadan tabloların zor olduğunu belirtiyor.

### OCR için belge yüklemek güvenli mi?

Belgeye ve servise bağlıdır. Hassas malzeme için yerel bir aracı tercih edin ve servisin veri koşullarını okuyun.

Sıradaki adım: [çıkarılan metni yapay zeka ile özetleyin](@guide:ai-summarize-documents).
