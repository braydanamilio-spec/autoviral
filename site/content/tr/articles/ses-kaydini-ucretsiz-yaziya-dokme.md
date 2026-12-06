---
id: transcribe-audio
title: Bir Ses Kaydı Ücretsiz Nasıl Yazıya Dökülür?
seo_title: Bir Ses Kaydı Ücretsiz Nasıl Yazıya Dökülür?
description: Tarayıcınızdaki Whisper ile bir kaydı ücretsiz metne çevirin, sonra ham taslağı inceleyin: hatalar, adlar, sayılar, tekrarlar ve eksik paragraflar.
order: 226
category: workflows
tags: sesten yazıya|transkripsiyon|ses
tagkeys: speech-to-text|audio
flow: Kaydedin>Yazıya dökün>Sesle karşılaştırarak okuyun>Sayı ve adları düzeltin>Paragraflara bölün>Kaydedin
glance: Maliyet=tarayıcınızda ücretsiz araç|Yükleme=kaydınız cihazınızda kalır|Şart=taslağı sesle karşılaştırın
anchors: sesi ücretsiz yazıya dökme|kaydı metne çevirme|tarayıcıda ücretsiz transkripsiyon|sesli notu metne çevirme
sources: OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;OpenAI Whisper repository|https://github.com/openai/whisper;;MDN: decodeAudioData|https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData;;Google Docs Help: type with your voice|https://support.google.com/docs/answer/4492226;;Microsoft Support: transcribe your recordings|https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57
related: srt-subtitles, ai-meeting-notes, denoise-audio, audio-loudness
level: Başlangıç
value: Ham bir dökümün parça parça incelenmesi ve kontrol edilecek sayıları ve yinelenen cümleleri listeleyen, test edilmiş bir stdlib betiği.
format: teardown
opening: direct-answer
date: 2027-02-18
publish_at: 2027-02-18T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Bir kaydı ücretsiz yazıya dökmek için [Sesi Yazıya Dökme](/tr/apps/speech-to-text/) aracını açın, ses veya video dosyanızı ekleyin, konuşulan dili seçin, **Yazıya dök** düğmesine basın, sonra metni kopyalayın ya da `.txt` olarak indirin. Araç, OpenAI'ın Whisper modelini tarayıcınızda çalıştırır. Model dosyaları indirilir, ama sesiniz yüklenmez. Elde ettiğiniz bir taslaktır ve işe yarayan uğraş onu kontrol etmektir.

Hedefiniz bir altyazı dosyasıysa [SRT altyazı yapma](@guide:srt-subtitles) yazısını okuyun. Hedefiniz bir görüşmeden karar ve eylem maddeleri çıkarmaksa [yapay zeka toplantı notları](@guide:ai-meeting-notes) yazısına bakın. Bu sayfa tek bir şey hakkında: okunabilir, güvenilir metin.

## İlk geçişi yapın

1. [Sesi Yazıya Dökme](/tr/apps/speech-to-text/) aracını açın.
2. Bir model seçin. Tiny yaklaşık 44 MB, base yaklaşık 80 MB olarak listelenir. İkisinden base daha doğru, tiny daha hızlıdır.
3. **Konuşulan dil** ayarını kontrol edin. Menü zaten sayfanın diline ya da son seçiminize ayarlı olabilir. Gerçekte konuşulan dile çevirin ya da otomatik algılamayı seçin.
4. Bir ses veya video dosyası ekleyin. Dosya okunamazsa sayfa MP3, WAV, M4A veya MP4 önerir. **Mikrofonla kaydet** düğmesine de basabilirsiniz.
5. **Yazıya dök** düğmesine basın. İlk çalıştırma modeli ve bir çalışma zamanı dosyasını indirir; veri harcamaktan çekinmeyeceğiniz bir bağlantı kullanın.
6. Metin görününce ayrılmadan önce kopyalayın ya da indirin. Yeni bir çalıştırma başlatmak kutuyu temizler.

Mikrofon düğmesi yalnızca araç yazıya dökebilsin diye kaydeder. Sayfada o sesi kaydetmek için bir düğme yoktur; saklamanız gerekiyorsa önce bir kayıt aracı kullanın. [Ekran kaydedicimizin](/tr/apps/screen-recorder/) indirme düğmeli, yalnızca mikrofon modu vardır.

Yazıya dökme başlamadan önce tarayıcının [dosyanın tamamını](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData) okuyup çözmesi gerekir. Bu yüzden çok uzun bir kayıt çok bellek ister. Sayfa zorlanıyorsa parçalara bölün ve bir saate girişmeden önce bir dakikayı deneyin.

## Ham bir dökümün incelenmesi

İşte alabileceğiniz taslak türünün uydurma bir örneği. Bu rehber için yazıldı, bir testin çıktısı değildir:

```text
yani toplantı cuma günü 14:30'a alındı 25 sandalye lazım izlediğiniz için teşekkürler
izlediğiniz için teşekkürler bütçe henüz onaylandı ayın 12'sinden önce Lan'a sorun
```

Parça parça ele alalım.

**Blok biçimi.** Araç dökümü tek parça metin olarak gösterir. Başlık ve konuşmacı adı eklemez. Noktalama ve büyük harfler modelden gelir ve düzensiz olabilir. Paragraflar sizin işiniz.

**Saatler ve sayılar.** "14:30" ve "25" kesin görünür, bu da onlara güvenmeyi kolaylaştırır. O anları yeniden dinleyin. Yanlış bir rakam doğrusu kadar akıcı okunur.

**Yabancı cümle.** "İzlediğiniz için teşekkürler" bir toplantıya ait değildir. [Whisper model kartı](https://github.com/openai/whisper/blob/main/model-card.md), çıktının gerçekte söylenmemiş metin içerebileceğini ve tekrarlanan metin görülebileceğini söyler. O noktayı dinleyin. Kimse söylemediyse iki kopyayı da silin.

**Tersine dönen anlam.** "Bütçe henüz onaylandı" tuhaf. Konuşmacı büyük olasılıkla "onaylanmadı" demiştir. Küçücük bir ek kararı tersine çevirir; her olumsuzluğu kulakla kontrol edin.

**Adlar.** Model bir kişi ya da ürün adının yazılışını yalnızca tahmin edebilir. Doğru yazımların listesini yanınızda tutup her birini arayın.

**Konuşmacı.** "Lan'a sorun" sözünü kimin söylediğini gösteren bir şey yok. Aynı model kartı, konuşmacı sınıflandırma ve diarization'ın sağlam biçimde değerlendirilmediğini söyler. Adları kendiniz ve yalnızca emin olduğunuz yerlere ekleyin.

## Ücretsiz yolları karşılaştırın

| Yol | Dosya alır mı? | Ses nereye gider | Bilinmesi iyi olan |
| --- | --- | --- | --- |
| [Sesi Yazıya Dökme](/tr/apps/speech-to-text/) | Evet, ses veya video | Cihazınızda işlenir | İki küçük model; konuşmacı etiketi yok |
| [Google Dokümanlar sesle yazma](https://support.google.com/docs/answer/4492226) | Yardım sayfası yalnızca canlı mikrofon konuşmasını anlatıyor | Google'ın koşullarına bakın | Chrome, Edge veya Safari gerekir |
| [Word transkripsiyonu](https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57) | Evet: WAV, MP4, M4A, MP3 | OneDrive'ınıza kaydedilir | Microsoft 365 aboneliği gerekir; yalnızca zaten varsa ücretsizdir |

Word konuşmacıları "Speaker 1", "Speaker 2" biçiminde ayırır ve sayfasında yüklenen ses için aylık bir sınır belirtir. Planlar değişir; güvenmeden önce bağlantılı sayfayı okuyun. Bir dosyayı hoparlörden çalıp sesle yazma kutusuna aktarmak denenebilir, ama ortam gürültüsü ekler ve bunu önermiyoruz.

## Yeniden çalıştırmadan önce sesi iyileştirin

Taslak kötüyse onu sözcük sözcük düzeltmek, girdiyi düzeltmekten daha yavaş olabilir.

- Sabit hışırtı ya da uğultuyu [arka plan gürültüsünü azaltma](@guide:denoise-audio) yöntemiyle giderin, sonra kulakla karşılaştırın.
- Çok kısık bir kaydı [ses yüksekliği](@guide:audio-loudness) adımlarıyla yükseltin.
- Tiny kullandıysanız base modelini deneyin.
- Otomatik algılama yanlış seçtiyse konuşulan dili elle ayarlayın.
- Bir kişi mikrofondan uzakta oturuyorsa onun satırlarında daha çok hata bekleyin ve önce onları kontrol edin.

[Whisper deposu](https://github.com/openai/whisper), performansın diller arasında büyük ölçüde değiştiğini belirtir. Bir kayıttaki iyi sonuç, başka bir kayıt hakkında pek az şey söyler.

## Kontrol edilecekleri Python ile listeleyin

Bu betik yalnızca standart kütüphaneyi kullanır ve ağ gerektirmez. Cümleleri paragraflara ayırır, doğrulanacak sayıları listeler ve birden fazla geçen cümleleri bildirir. Cümle sonu noktalamasına dayanır; taslağınızda yoksa önce nokta ekleyin.

```python
import re
from collections import Counter

def sentences(text):
    parts = re.split(r"(?<=[.!?…])\s+", " ".join(text.split()))
    return [p for p in parts if p]

def paragraphs(text, per=3):
    s = sentences(text)
    return [" ".join(s[i:i + per]) for i in range(0, len(s), per)]

def numbers(text):
    return re.findall(r"\d+(?:[.,:/]\d+)*%?", text)

def repeats(text):
    keys = [s.casefold().strip(" .!?…") for s in sentences(text)]
    return [(k, n) for k, n in Counter(keys).items() if n > 1]

SAMPLE = """So the meeting moves to 14:30 on Friday. We need 25 chairs.
Thank you for watching. Thank you for watching.
The budget is not approved yet. Ask Lan before the 12th."""

for block in paragraphs(SAMPLE):
    print("-", block)
print("check numbers:", numbers(SAMPLE))
print("repeated:", repeats(SAMPLE))

assert numbers(SAMPLE) == ["14:30", "25", "12"]
assert repeats(SAMPLE) == [("thank you for watching", 2)]
assert len(paragraphs(SAMPLE)) == 2
assert " ".join(paragraphs(SAMPLE)) == " ".join(SAMPLE.split())
```

`review.py` olarak kaydedip `python3 review.py` çalıştırın. Bu bloğu çalıştırdığımızda şunu yazdırdı:

```text
- So the meeting moves to 14:30 on Friday. We need 25 chairs. Thank you for watching.
- Thank you for watching. The budget is not approved yet. Ask Lan before the 12th.
check numbers: ['14:30', '25', '12']
repeated: [('thank you for watching', 2)]
```

Kendi dökümünüz için `SAMPLE` değerini `open("transcript.txt", encoding="utf-8").read()` ile değiştirin ve `assert` satırlarını silin. Betik yalnızca bakılacak yerleri gösterir. Ne söylendiğini bilemez ve sözcükle yazılmış sayılar listelenmez.

## Bitirin ve saklayın

Metnin tamamını ses çalarken bir kez okuyun. Anlayamadığınız yerleri tahmin etmek yerine "[anlaşılmıyor 12:40]" diye işaretleyin. Metin kabul edilene kadar özgün kaydı saklayın.

Paylaşılan bir bilgisayarda, bu sitenin en son ne yaptığınızı göstermek için sonucun ilk 80 karakterini tarayıcınızın yerel depolamasına da kaydettiğini unutmayın. Bu önemliyse site verilerini temizleyin.

Kayıttaki insanları düşünün. Onları kaydetmeden ya da yazıya dökmeden önce izin alın. Metni düzenlemesi için bir sohbet botuna yapıştırmayı düşünüyorsanız [güvenli yapay zeka kullanımı kontrol listesini](@res:safety) ve [yapay zeka gizlilik ayarları rehberini](@guide:ai-privacy-checklist) gözden geçirin. Adları ve sayıları değiştirmemesini isteyin, sonra [doğrulama kontrol listesiyle](@res:hallucination) taslağınızla karşılaştırın. [Gizlilik politikamız](@page:privacy) bu sitenin verileri nasıl işlediğini açıklar.

## Derine inin

**Sese ne olur.** Araç sesi tarayıcıda 16 kHz'e çözer. İki veya daha fazla kanallı dosyada ilk ikisinin ortalamasını alır. Ardından arka plandaki bir çalışanda, 5 saniyelik adımla 30 saniyelik pencereler halinde yazıya döker. Üçüncü kanaldaki bir konuşmacı dışarıda kalırdı.

**Her indirmede ne var.** `.txt` dosyası, düzeltmeleriniz dahil döküm kutusunda ne varsa onu alır. `.srt` ve `.vtt` düğmeleri tanınan bölümlerden oluşturur; kutudaki düzenlemeler onlara ulaşmaz.

**Çeviri değil, yazıya dökme.** Araç transkripsiyona ayarlıdır. Konuşulandan farklı bir dil seçmek güvenilir bir çeviri yolu değildir.

## Sık sorulan sorular

### Kaydım bir yere yükleniyor mu?

Hayır. Model ve çalışma zamanı dosyaları indirilir, ses cihazınızda işlenir.

### Konuşmacıları ayırabiliyor mu?

Hayır. Araç, konuşmacı etiketi olmadan metin döndürür. Dinlerken siz ekleyin.

### Video dosyası kullanabilir miyim?

Evet. Dosya seçici ses ve video kabul eder. Belirli bir dosyanın çözülüp çözülmeyeceği tarayıcınıza bağlıdır.

### Ne kadar doğru?

Bir oran vermiyoruz. Kayda, dile, seslere ve modele bağlıdır. Kısa bir parçayı deneyip hataları kendiniz sayın.
