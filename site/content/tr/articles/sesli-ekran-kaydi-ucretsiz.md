---
id: screen-recording
title: Sesli Ekran Kaydı Ücretsiz Nasıl Yapılır?
seo_title: Sesli Ekran Kaydı Ücretsiz Nasıl Yapılır?
description: Ekranınızı sesinizle ücretsiz kaydedin, sonra sık karşılaşılan sorunları giderin: ses yok, sistem sesi yok, engellenen izin, düşen kareler, tuhaf biçimler.
order: 227
category: workflows
tags: ekran kaydı|video|ses
tagkeys: video|audio
flow: Kaynağı seçin>Mikrofona izin verin>Kısa deneme>Kaydedin>Sesi kontrol edin>İndirin
glance: Maliyet=ücretsiz, sisteminizde ya da tarayıcınızda yerleşik|Gerekli=ekranı yakalayabilen bir tarayıcı|Şart=asıl çekimden önce kısa deneme
anchors: sesli ekran kaydı ücretsiz|ekran kaydında ses yok|mikrofonlu ücretsiz ekran kaydedici|ekran ve ses kaydetme
sources: MDN: getDisplayMedia|https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia;;MDN: MediaRecorder.isTypeSupported|https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static;;Apple Support: record the screen on Mac|https://support.apple.com/en-us/102618;;Apple Support: screen and system audio permission|https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac;;Apple Support: record the screen on iPhone|https://support.apple.com/en-us/102653;;Microsoft Support: Snipping Tool|https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b;;Chrome Help: camera and microphone permissions|https://support.google.com/chrome/answer/2693767;;Matroska: codec IDs|https://www.matroska.org/technical/codec_specs.html;;MP4 Registration Authority: handlers|https://mp4ra.org/registered-types/handlers;;FFmpeg: ffprobe documentation|https://ffmpeg.org/ffprobe.html
related: compress-video, audio-loudness, denoise-audio, ai-for-youtube-creators
level: Başlangıç
value: Sessiz ya da başarısız ekran kayıtları için belirtiye göre çözüm listesi ve dosyada ses izi arayan, test edilmiş bir stdlib betiği.
format: troubleshooting
opening: situation
date: 2027-02-19
publish_at: 2027-02-19T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Anlatacak bir dersiniz ya da gösterecek bir hatanız var ve kayda basıyorsunuz. Sonra video sessiz oynuyor. Tarayıcıda ekranınızı sesinizle ücretsiz kaydetmek için [Ekran Kaydedici](/tr/apps/screen-recorder/) aracını açın, **Mikrofonu kaydet** kutusunu işaretli bırakın, **Kaydı başlat** düğmesine basın, ekranı, pencereyi ya da sekmeyi seçin ve mikrofona izin verin. Asıl çekimden önce on saniye kaydedin, **Durdur** düğmesine basın ve oynatın.

## Bir kaydedici seçin

| Bulunduğunuz yer | Ücretsiz seçenek | Ses |
| --- | --- | --- |
| Masaüstü tarayıcı | [Ekran Kaydedici](/tr/apps/screen-recorder/) | Mikrofon kutusu, varsayılan olarak işaretli |
| Mac | [Ekran görüntüsü araç çubuğu](https://support.apple.com/en-us/102618), Shift-Command-5 | Options altından bir mikrofon seçin |
| Windows | [Snipping Tool (Ekran Alıntısı Aracı)](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b), Windows tuşu + Shift + R | Okuduğumuz yardım sayfası ses ayarlarını anlatmıyor, deneyin |
| iPhone | [Control Center'da ekran kaydı](https://support.apple.com/en-us/102653) | Record düğmesine basılı tutun, Microphone'u açın |

Menüler sistem sürümlerine göre değişir. Sizinki farklı görünüyorsa bağlantılı sayfayı izleyin. Web aracı iPhone ya da iPad'de ekranı yakalayamaz, çünkü o tarayıcılar web sayfalarına ekran yakalama sunmaz.

## Tarayıcı aracıyla kaydedin

1. **Ne kaydedilsin** ayarını ekran, pencere ya da sekme yapın.
2. Sesiniz için **Mikrofonu kaydet** kutusunu işaretli bırakın.
3. **Ekran veya sekme sesini kaydet** de işaretlidir. Yalnızca kendi sesinizi istiyorsanız işareti kaldırın.
4. Yüzünüzün bir köşede görünmesini istiyorsanız **Web kamerası bindirmesi** kutusunu işaretleyin, sonra köşe, boyut ve şekil seçin.
5. Üç saniyelik geri sayımı bırakın ya da başka birini seçin.
6. **Kaydı başlat** düğmesine basın, neyi paylaşacağınızı seçin ve izin istemlerine onay verin.
7. **Durdur** düğmesine basın, sonucu oynatın ve **İndir** düğmesine basın.

Paylaşımı tarayıcının kendi denetimiyle durdurmak da kaydı bitirir. Kayıt bellekte tutulduğu için sayfayı kapatmadan önce indirin. **Örnek dene**, izin istemi olmadan, çizilmiş bir animasyon ve bir tonla kısa bir kayıt yapar. Tarayıcınızın hiç kayıt yapıp yapamadığını gösterir.

## Çözüm: ses yok

- Başlat'a basmadan önce **Mikrofonu kaydet** kutusunun işaretli olduğunu kontrol edin. Kayıt sırasında kutu kilitlidir.
- Tarayıcının site iznini kontrol edin. Chrome'da [belgelenen yol](https://support.google.com/chrome/answer/2693767): Ayarlar, Gizlilik ve güvenlik, Site ayarları, sonra Mikrofon.
- Sisteminizin konuştuğunuz mikrofonu kullandığını kontrol edin. Takılmış bir kulaklık ya da web kamerası mikrofonu seçili olabilir.
- Aygıtı tutuyor olabilecek görüşme uygulamalarını kapatıp yeniden deneyin.
- Sayfa erişimin engellendiğini söylüyorsa izin verip Başlat'a yeniden basın. Mikrofon bulunamadığını söylüyorsa bir tane bağlayın.

Araç mikrofonu yankı giderme ve gürültü bastırma açık olacak şekilde ister. Bunlar tarayıcıya yönelik isteklerdir; neyi uygulayabileceğine tarayıcı karar verir.

## Çözüm: bilgisayar sesi yok

Sesiniz ve bilgisayardan gelen ses iki ayrı kaynaktır. İkincisini sunup sunamayacağına tarayıcı karar verir. [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia), ses izinin yalnızca, paylaşmayı seçtiğiniz kaynak için ses destekleniyor ve mevcutsa eklendiğini açıklar.

Bu yüzden paylaşım penceresinde bir ses paylaşma anahtarı arayın. Ses bir web sayfasından geliyorsa tüm ekran yerine bir tarayıcı sekmesi paylaşmayı deneyin. Paylaşılan ses gelmezse araç, kaydın onu içermeyeceğine dair bir uyarı gösterir. Yirmi dakika konuşmadan önce o uyarıyı okuyun.

Tarayıcı iki kaynağı karıştıramıyorsa araç yalnızca mikrofonu kaydeder ve bunu söyler. Karıştırabiliyorsa ikisini tek ize karıştırır. Sonradan dengelerini yeniden ayarlayamazsınız; diğer sesin düzeyini, sesiniz net kalacak kadar düşük tutun.

## Çözüm: başlamıyor

| Belirti | Olası neden | Ne denemeli |
| --- | --- | --- |
| "İptal edildi veya engellendi" iletisi | Paylaşım penceresini kapattınız ya da sistem engelliyor | Başlat'a yeniden basın; sistem iznini kontrol edin |
| Mac'te seçilecek bir şey yok | Tarayıcının ekran izni yok | Apple menüsü, System Settings, Privacy & Security, [Screen & System Audio Recording](https://support.apple.com/guide/mac-help/control-access-screen-system-audio-recording-mchld6aa7d23/mac) |
| Başlat düğmesi soluk | Tarayıcıda gereken bir özellik yok | Denetimlerin üstündeki notu okuyun; başka bir güncel tarayıcı deneyin |
| Web kamerası bindirmesi reddedildi | Tuval kaydı ya da kamera kullanılamıyor | Bindirmenin işaretini kaldırıp yalnızca ekranı kaydedin |
| "Kamera veya mikrofon bulunamadı" | Aygıt yok | Bağlayın ya da o seçeneğin işaretini kaldırın |

Ekran paylaşımı bir tıklamayla başlamalıdır ve her seferinde izin vermeniz gerekir. Bu, tarayıcı arayüzünün tasarımıdır, arıza değildir.

## Çözüm: video takılıyor ya da tuhaf

Web kamerası bindirmesi açıkken araç iki görüntüyü de saniyede yaklaşık 30 kez bir tuvale çizer. Gizli ya da simge durumuna küçültülmüş bir sekme kare düşürebilir; gerçek pencerelerinizle kısa bir deneme yapın. Bindirme olmadan tuval adımı yoktur. Bindirme açıkken birleşik görüntü ayrıca en uzun kenarda 1920 pikselle sınırlıdır.

Dosya WebM ya da MP4 olabilir. Araç biçimleri sabit bir sırayla, önce WebM olmak üzere dener ve tarayıcının desteklendiğini bildirdiği ilkini kullanır. [Destek yanıtı bir garanti değildir](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder/isTypeSupported_static); kayıt yine de başarısız olabilir. Bazı oynatıcılar yeni kaydedilmiş bir dosyada ileri geri saramaz. Bir düzenleyici dosyayı reddederse dönüştürmek ya da [videoyu sıkıştırmak](@guide:compress-video) işe yarayabilir; aslını saklayın.

## Dosyada ses izi olup olmadığını kontrol edin

Sessizliğin iki farklı anlamı vardır. Dosyada hiç ses izi olmayabilir ya da hiçbir şey kaydetmemiş bir iz olabilir. Bu standart kütüphane betiği WebM ve MP4 dosyalarında iz işaretlerini arar. [Matroska kodek kimliklerini](https://www.matroska.org/technical/codec_specs.html) ve [MP4 işleyici kodlarından](https://mp4ra.org/registered-types/handlers) `vide` ile `soun` değerlerini kullanır.

```python
VIDEO_IDS = (b"V_VP8", b"V_VP9", b"V_AV1", b"V_MPEG4/ISO/AVC")
AUDIO_IDS = (b"A_OPUS", b"A_VORBIS", b"A_AAC")

def tracks(data):
    """Return (container, set of track kinds) found in the bytes of a recording."""
    kinds = set()
    if data[:4] == b"\x1a\x45\xdf\xa3":
        if any(x in data for x in VIDEO_IDS):
            kinds.add("video")
        if any(x in data for x in AUDIO_IDS):
            kinds.add("audio")
        return "webm/mkv", kinds
    if data[4:8] == b"ftyp":
        i = data.find(b"hdlr")
        while i != -1:
            handler = data[i + 12:i + 16]
            if handler == b"vide":
                kinds.add("video")
            elif handler == b"soun":
                kinds.add("audio")
            i = data.find(b"hdlr", i + 4)
        return "mp4/mov", kinds
    return "unknown", kinds

def report(data):
    kind, found = tracks(data)
    return f"{kind}: " + (" + ".join(sorted(found)) or "no tracks recognised")

# Tiny made-up byte strings that imitate the markers; they are not playable files.
webm = b"\x1a\x45\xdf\xa3....V_VP9....A_OPUS...."
silent = b"\x1a\x45\xdf\xa3....V_VP8...."
box = b"hdlr" + bytes(8)
mp4 = bytes(4) + b"ftypisom...." + box + b"vide...." + box + b"soun"

for sample in (webm, silent, mp4, b"hello"):
    print(report(sample))

assert tracks(webm) == ("webm/mkv", {"video", "audio"})
assert tracks(silent) == ("webm/mkv", {"video"})
assert tracks(mp4) == ("mp4/mov", {"video", "audio"})
assert tracks(b"hello") == ("unknown", set())
```

`tracks.py` olarak kaydedip `python3 tracks.py` çalıştırın. Bu bloğu çalıştırdığımızda şunu yazdırdı:

```text
webm/mkv: audio + video
webm/mkv: video
mp4/mov: audio + video
unknown: no tracks recognised
```

Kendi dosyanız için örnek yorumundan aşağısını `print(report(open("recording.webm", "rb").read()))` ile değiştirin. Dosyanın tamamını belleğe okur. Tam bir ayrıştırıcı değil, işaretler için hızlı bir aramadır; başka kodekleri kaçırabilir ya da tesadüfen bayt eşleştirebilir. Kapsamlı bir yanıt için [`-show_streams` ile ffprobe](https://ffmpeg.org/ffprobe.html) her akışı listeler.

Ses izi yoksa kaynak hiç yakalanmamıştır: izne ve onay kutularına dönün. İz var ama sessizse yanlış ya da sesi kapalı bir mikrofona işaret eder.

## Asıl çekimden önce

Bildirimleri ve özel her şeyi kapatın. Tüm ekran kaydı, görünen her şeyi yakalar; tek bir pencere ya da sekmeyi tercih edin. Parola ya da anahtar göstermeyin. Sesleri veya yüzleri kaydedilecekse insanlara söyleyin. [Gizlilik Politikamız](@page:privacy) bu siteyi kapsar; dosyayı sonradan bir yapay zeka hizmetine gönderecekseniz [güvenli yapay zeka kullanımı kontrol listesi](@res:safety) yardımcı olur.

Sonrasında [ses yüksekliğini dengelemek](@guide:audio-loudness), [arka plan gürültüsünü azaltmak](@guide:denoise-audio) ya da [kaydı yazıya dökmek](@guide:transcribe-audio) isteyebilirsiniz. Yayımlamak için [YouTube üreticileri için yapay zeka](@guide:ai-for-youtube-creators) yazısına ve [ücretsiz iş akışı kontrol listesine](@res:free-workflow) bakın.

## Derine inin

**Zamanlayıcı neden çalışmayı sürdürür.** Gizli sekmelerde sayfa zamanlayıcıları yavaşlatıldığı için araç, zamanlayıcısını ve bindirme çizimini arka plandaki bir çalışandan yürütür. Bu yardımcı olur, ama tam kare hızı vaat etmez.

**Bellek.** Kaydedici her saniye veri toplar ve sonunda tek bir dosya oluşturur. Uzun çekimler daha fazla bellek ister. Önemli işleri parçalar halinde kaydedin.

**Neler hatırlanır.** Araç, onay kutusu ve menü seçimlerinizi cihazınıza kaydeder. Kaydın kendisini oraya kaydetmez.

## Sık sorulan sorular

### Ekran kaydım bir yere yükleniyor mu?

Hayır. Siz indirene kadar sayfanın belleğinde kalır.

### Yalnızca sesimi kaydedebilir miyim?

Evet. **Ne kaydedilsin** ayarını yalnızca mikrofon yapın.

### Duraklatabilir miyim?

Evet, tarayıcının kaydedicisi destekliyorsa. **Duraklat**, sonra **Sürdür** düğmesini kullanın.

### Bu sayfayla telefon ekranını kaydedebilir miyim?

iPhone ya da iPad'de hayır; birçok başka mobil tarayıcı da ekran yakalama sunmaz. Telefonun kendi kaydedicisini kullanın.
