---
id: ai-flashcards
title: Yapay Zeka ile Bilgi Kartı ve Çalışma Planı Nasıl Yapılır
seo_title: Yapay Zeka ile Bilgi Kartı ve Çalışma Planı
description: Notlarınızı kontrol edilmiş yapay zeka kartlarına çevirin, Anki için dışa aktarın ve çevrimdışı çalışan Python betiğiyle aralıklı plan kurun.
order: 225
category: workflows
tags: bilgi kartı|Ders çalışma|Öğrenciler
tagkeys: flashcards|study|students
flow: Notlarınızı seçin>Alıntılı kart isteyin>Her kartı kontrol edin>İçe aktarın>Tekrarları planlayın
glance: Her kartta=notlarınızdan bir alıntı|Biçim=sekmeyle ayrılmış metin|Plan=tekrarları yayın, sonra hatırlayın
anchors: yapay zeka ile flashcard hazırlama|yapay zeka bilgi kartı oluşturucu|yapay zeka ile çalışma planı|notlardan Anki kartı
sources: Anki Manual: importing text files|https://docs.ankiweb.net/importing/text-files.html;;Anki Manual: background|https://docs.ankiweb.net/background.html;;Dunlosky: Strengthening the Student Toolbox (American Educator)|https://www.aft.org/ae/fall2013/dunlosky;;Gemini Notebook Help: flashcards and quizzes|https://support.google.com/gemininotebook/answer/16958963?hl=en
related: ai-tools-for-students, notebooklm-guide, ai-essay-rules, ai-music-rights, hallucination, ai-summarize-documents
level: Başlangıç
value: Notlarınızda dayanağı olmayan yapay zeka kartlarını reddeden, Anki metin dosyası dışa aktaran ve sınav tarihinden önce tekrar turlarını yerleştiren çalıştırılabilir bir betik.
format: checklist
opening: question
date: 2027-02-23
publish_at: 2027-02-23T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Yapay zeka bir yığın notu güvenebileceğiniz bilgi kartlarına (flashcard) dönüştürebilir mi? Evet, çıktısını taslak olarak görürseniz. **Yapay zeka ile flashcard hazırlamanın** kısa yolu şudur: ona yalnızca kendi notlarınızı verin, kart başına tek bilgi ve onu destekleyen cümlenin aynısını isteyin, cümlesi notlarınızda bulunmayan her kartı reddedin, kalanları kendiniz okuyun, sonra tekrarlarınızı sınavdan önceki günlere yayın. Yapay zeka yazma yükünü azaltır. Hatırlamak yine size düşer.

Bu rehber yalnızca kartlar ve tekrar takvimi hakkındadır. Okulda neye izin verildiğini ve yapay zekanın sizin yerinize nerede düşünmemesi gerektiğini öğrenmek için önce [öğrenciler için yapay zeka araçları](@guide:ai-tools-for-students) rehberini okuyun.

## Kartlarla çalışma hakkında araştırmalar ne diyor

Bilgi kartları, yanıtı yeniden okumak yerine hatırlamanızı gerektirdiği için işe yarar. [Bir araştırma derlemesini özetleyen American Educator makalesinde](https://www.aft.org/ae/fall2013/dunlosky) John Dunlosky, deneme testlerini ve dağıtılmış pratiği (çalışmayı zamana yaymayı) en etkili stratejiler arasında sayar ve yeniden okumanın tutarsız etkileri olduğunu bildirir. [Anki kılavuzu](https://docs.ankiweb.net/background.html) aynı iki fikre dayanır ve bunlara aktif hatırlama ve aralıklı tekrar der.

Bu araştırma insanların nasıl çalıştığıyla ilgilidir. Yapay zekanın yazdığı kartlarla ilgili değildir ve bir not vaat etmez.

## 1. adım: küçük bir kaynak seçin

Tek bir ders ya da bir bölümün tek bir kısmını seçin. Kısa kaynağı kontrol etmek kolaydır; yavaş olan adım kontroldür. Kendi notlarınızı veya yüklemenize izin verilen materyali kullanın. Adları, öğrenci numaralarını ve başkalarının bilgilerini çıkarın; [güvenli yapay zeka kullanımı kontrol listesi](@res:safety) bunu kapsar. Bir sitenin kişisel verileri nasıl işlediği kendi politikasında anlatılır; bizimki [gizlilik sayfasında](@page:privacy) yer alır.

Kaynağınız uzun bir PDF ise [onu yapay zeka ile özetlemek](@guide:ai-summarize-documents) hangi bölümün önemli olduğuna karar vermenize yardımcı olabilir. Hatalar üst üste binmesin diye kartları özetten değil özgün metinden yapın.

## 2. adım: kontrol edebileceğiniz kartlar isteyin

```text
İşaretler arasındaki notlardan bilgi kartları yap. Başka hiçbir şey kullanma.
Kurallar:
- Kart başına tek bilgi. Yanıt en fazla 15 kelime.
- Üçüncü bir alan ekle: yanıtı destekleyen, notlardan birebir alıntı.
- Notların söylemediği her şeyi atla. Boşlukları doldurma.
- Satırları şu biçimde ver: soru | yanıt | alıntı
NOTLAR BAŞLANGIÇ
(notlarınızı yapıştırın)
NOTLAR BİTİŞ
```

Önemli olan kısım alıntıdır. "Bu doğru mu?" sorusunu "Bu cümle notlarımda var mı ve bunu mu söylüyor?" sorusuna çevirir. İlk yarısını bir betik kontrol edebilir. İkinci yarısı için siz gereklisiniz.

Kaynağa dayalı bir araç başka bir yoldur. [Google'ın yardım sayfasına](https://support.google.com/gemininotebook/answer/16958963?hl=en) göre Gemini Notebook (eski adıyla NotebookLM) yüklediğiniz kaynaklardan bilgi kartı üretebilir, zorluk düzeyi ayarlamanıza ve kart silmenize izin verir ve CSV indirme sunar. Bazı kısıtlı kaynaklarda indirme engellenebilir. [NotebookLM rehberine](@guide:notebooklm-guide) bakın. Kaynağa dayandırmak [uydurma içerik](@guide:hallucination) riskini daraltır; gözden geçirme işinizi ortadan kaldırmaz.

## 3. adım: kartları kontrol edin, dışa aktarın, tekrarları planlayın

Bunu `cards.py` olarak kaydedin ve `python3 cards.py` ile çalıştırın. Yalnızca standart kitaplığı kullanır. Notlar ve altı taslak kart **elle yazdığım örnek verilerdir**; hiçbirini bir model üretmedi. Kendi yanıtınızı soru, yanıt ve alıntı üçlüleri olarak `DRAFT` içine kopyalayın.

```python
import csv
import io
from datetime import date, timedelta
from unicodedata import normalize

# Your own study notes. These three lines are sample data.
NOTES = """A token is a piece of text that a model reads and writes.
The context window is the limit on how much a model can handle at once.
An embedding is a list of numbers that represents a piece of text."""

# Hand-written sample of an AI reply: (question, answer, quote). Not model output.
DRAFT = [
    ("What is a token?", "A piece of text a model reads and writes",
     "A token is a piece of text"),
    ("What does the context window limit?", "How much a model can handle at once",
     "limit on how much a model can handle at once"),
    ("What is an embedding?", "A list of numbers representing text",
     "An embedding is a list of numbers"),
    ("How many letters is one token?", "Always four", "one token is four letters"),
    ("What is a token?", "A unit of text", "A token is a piece of text"),
    ("Describe embeddings.", "An embedding is a list of numbers that represents a piece of text and is used for many things such as search",
     "An embedding is a list of numbers"),
]
MAX_ANSWER_WORDS = 15


def fold(s):
    return " ".join(normalize("NFC", s).casefold().split())


def check(cards, notes):
    good, bad, seen = [], [], set()
    for number, card in enumerate(cards, 1):
        question, answer, quote = (part.strip() for part in card)
        if not (question and answer and quote):
            bad.append((number, "empty field"))
        elif fold(quote) not in fold(notes):
            bad.append((number, "quote not in notes"))
        elif fold(question) in seen:
            bad.append((number, "duplicate question"))
        elif len(answer.split()) > MAX_ANSWER_WORDS:
            bad.append((number, "answer too long"))
        else:
            seen.add(fold(question))
            good.append((question, answer))
    return good, bad


def to_anki(cards):
    out = io.StringIO()
    out.write("#separator:tab\n#html:false\n")
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(cards)
    return out.getvalue()


def plan(topics, start, exam, gaps=(0, 1, 3, 7), per_day=3):
    """Put each review round on the first day with room, before the exam day."""
    days = {start + timedelta(d): [] for d in range((exam - start).days)}
    missed = []
    for topic in topics:
        earliest = start
        for round_number, gap in enumerate(gaps, 1):
            if round_number > 1:
                earliest = previous + timedelta(gap)
            day = earliest
            while day in days and len(days[day]) >= per_day:
                day += timedelta(1)
            if day not in days:
                missed.append((topic, round_number))
                break
            days[day].append(f"{topic} #{round_number}")
            previous = day
    return days, missed


good, bad = check(DRAFT, NOTES)
print("kept:", len(good), "rejected:", bad)
print(to_anki(good), end="")

topics = ["tokens", "context", "embeddings", "prompts"]
days, missed = plan(topics, date(2027, 3, 1), date(2027, 3, 15))
for day, work in days.items():
    if work:
        print(day.isoformat(), ", ".join(work))
print("does not fit:", missed)

assert len(good) == 3 and [n for n, _ in bad] == [4, 5, 6]
assert missed == []
assert all(len(work) <= 3 for work in days.values())
assert plan(topics, date(2027, 3, 1), date(2027, 3, 3))[1]
assert plan(topics, date(2027, 3, 1), date(2027, 3, 1))[0] == {}
```

Çıktısı şöyledir (soru ile yanıt arasındaki sekmeler boşluk olarak gösterilmiştir):

```text
kept: 3 rejected: [(4, 'quote not in notes'), (5, 'duplicate question'), (6, 'answer too long')]
#separator:tab
#html:false
What is a token?    A piece of text a model reads and writes
What does the context window limit? How much a model can handle at once
What is an embedding?   A list of numbers representing text
2027-03-01 tokens #1, context #1, embeddings #1
2027-03-02 tokens #2, context #2, embeddings #2
2027-03-03 prompts #1
2027-03-04 prompts #2
2027-03-05 tokens #3, context #3, embeddings #3
2027-03-07 prompts #3
2027-03-12 tokens #4, context #4, embeddings #4
2027-03-14 prompts #4
does not fit: []
```

Üç kart kalır. 4. kart notlarda bulunmayan bir cümleyi alıntılıyor. 5. kart bir soruyu tekrarlıyor. 6. kart tek bir yanıta fazla şey sığdırıyor.

## Betiğin yakalayamadıkları

Bir kart notlarınızı kusursuz alıntılayıp yine de yanlış olabilir. Alıntı yanıtı desteklemeyebilir, soru belirsiz olabilir ya da notlarınızın kendisinde hata bulunabilir. Kalan her kartı okuyun ve şu listeyi uygulayın:

- Alıntı bu soruyu gerçekten yanıtlıyor mu?
- Tek bir makul yanıt mı var?
- Soruyu bir ay sonra, ders notu açık olmadan anlayabilir misiniz?
- Beş maddelik bir liste değil, tek bir bilgi mi?
- Formül, tarih veya ad ders kitabınızla uyuşuyor mu?

| Zayıf kart | Sorun | Daha iyi kart |
| --- | --- | --- |
| "Bana tokenları anlat" | Net bir yanıt yok | "Token nedir?" |
| "Gömme (embedding) bir sayı listesi midir?" | Tahmin edilebilir evet/hayır | "Bir gömme neyden oluşur?" |
| "Bağlam penceresinin tüm özelliklerini sırala" | Çok fazla bilgi | Her özellik için bir kart |

## 4. adım: bir bilgi kartı uygulamasına aktarın

Betiğin çıktısı, iki başlık satırı olan sekmeyle ayrılmış bir metin dosyasıdır. Diske yazmak için `to_anki(good)` sonucunu UTF-8 kodlamasıyla kaydedin; örneğin `open("cards.txt", "w", encoding="utf-8").write(to_anki(good))`.

[Anki kılavuzunun metin içe aktarma bölümü](https://docs.ankiweb.net/importing/text-files.html) düz bir UTF-8 metin dosyası kullanmanızı söyler ve Anki 2.1.54 ve sonrası için `#separator` ve `#html` gibi başlık satırlarını belgeler. Ayrıca Anki'nin yinelenenleri bulmak için ilk alanı kullandığını ve varsayılan olarak aynı türdeki eşleşen notu güncellediğini belirtir. Özellikle hazır bir desteniz varsa onaylamadan önce içe aktarma seçeneklerini kontrol edin.

Kağıt da olur. Soruyu bir yüze, yanıtı diğerine yazın.

## 5. adım: çalışma planını kurun

`plan` işlevi her konuya dört tur verir. Sonraki her tur bir öncekinden en az 1, sonra 3, sonra 7 gün sonra gelir ve günde en fazla üç madde olur. **Bu aralıklar benim seçtiğim bir örnektir, araştırma sonucu değildir.** Takviminize göre değiştirin. Yukarıdaki kaynakların desteklediği nokta, tekrarların yayılması ve hatırlamayı içermesidir.

Sınav çok yakınsa işlev sığmayanları gizlemek yerine listeler. Sonra karar verin: daha az konu, daha az tur ya da günde daha fazla madde. Günleri konu listenizin sırasıyla doldurur; bu yüzden en zor ya da ağırlığı en yüksek konuları başa koyun.

Kendi aralıklı tekrar zamanlayıcısı olan bir uygulama kullanıyorsanız tek tek kartların zamanlamasını uygulamaya bırakın. Takvimi yalnızca yeni materyal ve geçmiş sınavlar için kullanın.

Planı bir asistana da taslak olarak hazırlatabilirsiniz, ama ona gerçekleri verin ve sonra hesabı kontrol edin:

```text
Sınav tarihi: <tarih>. Çalışma günleri ve dakikalar: <liste>.
1-5 arası kendi puanımla konular: <liste>.
Her konuya ayrı günlerde dönen ve hatırlamayla başlayan bir plan taslağı yap.
Sığmayanları listele. Fazladan zaman olduğunu varsayma.
```

## Kartları iyi kullanan bir oturum

1. Soruyu okuyun ve kartı çevirmeden önce yanıtınızı söyleyin ya da yazın.
2. Dürüstçe işaretleyin. "Bilirdim" kaçırılmış sayılır.
3. Kaçırdığınız bir kartta özgün notları alıntılanan cümleden açın.
4. Kafanızı karıştıran kartın ifadesini ezberlemek yerine kartı yeniden yazın.
5. Oturumu, hiç kart kullanmadan bir problem çözerek ya da bir fikri açıklayarak bitirin.

Son adım önemlidir, çünkü kartlar küçük bilgileri kapsar. Kompozisyonlar, ispatlar ve problem çözme kendi biçimlerinde alıştırma ister.

## Derine inin

**Unicode ve boşluklar.** Betik, alıntıları karşılaştırmadan önce metni normalleştirir, büyük-küçük harfi ve yinelenen boşlukları yok sayar. Noktalaması değiştirilmiş bir alıntıyı yine de reddeder. Bu kasıtlıdır: kontrolü gevşetmek yerine karta bakın.

**Baştaki `#`.** Anki kılavuzu, `#` ile başlayan satırların yorum sayıldığını söyler. Bir soru bu karakterle başlıyorsa dışa aktarmadan önce yeniden yazın.

**Kısa alıntılar.** Tek kelimelik bir alıntı testi geçer ve pek az şey kanıtlar. Bunu sık görüyorsanız asgari uzunluk şartı koyun.

**İki yön.** Kelime çalışmasında hem terimden tanıma hem tanımdan terime isteyebilirsiniz. Ters çiftleri kontrolden sonra ekleyin ve her ters sorunun hâlâ tek yanıtı olduğundan emin olun.

**Kaynak etiketi tutun.** Pasajı sonradan bulabilmek için her karta bölüm ya da sayfa ekleyin.

**Ders kuralları.** Bazı dersler, ders materyalinin çevrimiçi hizmetlere yüklenmesini kısıtlar. Yüklemeden önce sorun; kendi kullanımımızı nasıl etiketlediğimiz için de bu sitenin [yapay zeka içeriği açıklamasına](@page:ai) bakın.

## Temel çıkarımlar

- Yapay zekaya yalnızca notlarınızı verin ve her kartta destekleyici bir alıntı isteyin.
- Dayanaksız kartları betikle reddedin, kalanları kendiniz okuyun.
- Kart başına tek bilgi ve tek net yanıt tutun.
- Tekrarları birkaç güne yayın ve bakmadan önce yanıtlayın.
- Tekrar aralıklarını kural değil, ayarlanabilir değerler olarak görün.

## Sık sorulan sorular

### Yapay zekanın yaptığı bilgi kartları doğru mu?

Kendiliğinden değil. Bir kaynağı yanlış aktarabilir ya da kaynağın hiç söylemediği şeyler ekleyebilir. Alıntı kontrolü eksik dayanağı, sizin okumanız ise yanlış olanı yakalar.

### Kaç kart yapmalıyım?

Evrensel bir sayı yoktur. Kontrol edebileceğiniz ve gerçekten tekrar edebileceğiniz kadar yapın. Dersinizin gerektirmediği ayrıntıları sınayan kartları silin.

### Anki şart mı?

Hayır. Herhangi bir bilgi kartı uygulaması, hesap tablosu ya da kağıt olur. Buradaki metin dosyası Anki'nin belgelenmiş içe aktarma biçimini izler.

### Yapay zeka tüm tekrar programımı planlayabilir mi?

Taslağını hazırlayabilir. Gerçek saatlerinizi ve zayıf konularınızı siz bilirsiniz; o yüzden taslağı düzenleyin ve her deneme sınavından sonra yeniden yapın.

Sıradaki adım: son notlarınızdan on cümle alın ve beş kart yapın. Yazdırılabilir bir sayfa da istiyorsanız [Ders Planı ve Çalışma Kâğıdı Hazırlama](/tr/apps/worksheet-maker/) aracı, kontrol ettiğiniz soruları bir belgeye yazmanızı sağlar.
