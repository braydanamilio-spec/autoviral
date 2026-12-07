---
id: vertical-video
title: Yatay Videoyu Ücretsiz Olarak 9:16 Dikeye Çevirme
seo_title: Yatay Videoyu 9:16 Dikeye Çevirme, Ücretsiz
description: 16:9 videoyu Shorts, Reels veya TikTok için ücretsiz 9:16 yapın: tarayıcınız ya da FFmpeg ile kırpma, bulanık arka plan veya bantlar arasından seçin.
order: 213
category: workflows
tags: dikey video|Shorts videoları|video
tagkeys: vertical-video|shorts|video
flow: Kadrajı seçin>Klibi kesin>Yeniden kadrajlayın>Altyazı ekleyin>Telefonda izleyin
glance: Maliyet=ücretsiz|Yaygın çıktı=1080 x 1920|Ödünleşim=kırpma genişliğin yaklaşık üçte birini tutar
anchors: yatay videoyu dikeye çevirme|16:9'dan 9:16'ya|uzun videodan Shorts yapma|ffmpeg crop 9:16
sources: YouTube Help: three-minute Shorts|https://support.google.com/youtube/answer/15424877;;YouTube Help: get started with Shorts|https://support.google.com/youtube/answer/10059070;;TikTok Ads: auction in-feed ad specifications|https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads;;Instagram Platform: IG User Media (Reels specifications)|https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media;;FFmpeg filters: crop, scale, pad, overlay, boxblur|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, srt-subtitles, audio-loudness
level: Başlangıç
value: Kırpma, bulanık arka plan veya düzen için bir karar tablosu, test edilmiş FFmpeg komutları ve kırpma penceresini ve görüntünün ne kadarını kaybettiğinizi hesaplayan standart kitaplık betiği.
format: decision-tree
opening: generic-you-situation
date: 2027-02-05
publish_at: 2027-02-05T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Elinizde iyi bir geniş ekran video var ve onu telefonda dik olarak istiyorsunuz. Bunun ücretsiz yolları: konu tek bir alanda kalıyorsa 9:16 bir pencereye **kırpmak**, kenarlar önemliyse görüntünün tamamını bulanık bir arka plan üzerine **sığdırmak**. [Dikey Klip Kesici](/tr/apps/vertical-clipper/) ikisini de dosyayı yüklemeden tarayıcınızda yapar; FFmpeg ikisini de komut satırından yapar. Yaygın bir çıktı boyutu 1080 x 1920'dir.

## Önce kadrajı seçin

Telefon biçimini yan çevirmek bir yeniden boyutlandırma değildir. 16:9 bir karenin tam yüksekliğini koruyup 9:16'ya kesmek, genişliğin yalnızca yaklaşık %31,6'sını bırakır. Neyi kaybetmeyi göze alabileceğinize karar verin.

| Görüntünüz | Kullanın | Neden |
| --- | --- | --- |
| Tek kişi, oldukça sabit | Kırpma | Yüz ekranı doldurur |
| İki nokta arasında gidip gelen konuşmacı | Kırpma, birkaç klibe bölme | Her klip kendi konumunu alır |
| Ekran kaydı, slayt, grafik | Bulanık arka planla sığdırma | Kesmek sözcükleri siler |
| Birbirinden uzak iki kişi | Sığdırma veya her konuşmacıya ayrı klip | Tek dar pencere ikisini alamaz |
| Okunması gereken küçük yazı | Dikey olarak yeniden kaydedin veya yeniden oluşturun | Küçülen yazı telefonda okunamayabilir |

Hızlı bir karar yolu:

1. Videoyu birkaç anda duraklatın. Genişliğin üçte biri kadar dar bir pencere çizin (ya da hayal edin).
2. Önemli olan her şey tek bir pencere konumunda kalıyor mu? Kırpın.
3. Yalnızca pencere belirli anlarda yer değiştirirse mi sığıyor? Videoyu o anlarda bölün.
4. Aksi halde görüntünün tamamını sığdırın ve boş alanı başlık ya da altyazı için kullanın.

## Platformlar ne diyor

2026-12-05 tarihinde kontrol edildi; platform sayfaları değişir:

- **YouTube:** [Shorts yardım sayfası](https://support.google.com/youtube/answer/15424877), belirtilen tarihlerden sonra yüklenen **kare veya dikey** en-boy oranlı, **üç dakikaya** kadar olan videoların Shorts sayıldığını söyler. Başka bir [yardım sayfası](https://support.google.com/youtube/answer/10059070), en yüksek Shorts çözünürlüğünü 1080p olarak verir.
- **TikTok reklamları:** [akış içi açık artırma reklamı teknik özellikleri](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads), dikey 9:16 ve Spark olmayan reklamlar için en az 540 x 960 önerir. Bu bir reklam özelliğidir, normal gönderiler için kural değildir.
- **API üzerinden Instagram Reels:** [yayımlama başvurusu](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media), kırpılmayı ya da boş alanı önlemek için 9:16 ve 23-60 FPS önerir. Uygulamadan yükleme başka sınırlara tabi olabilir.

"Güvenli alan" için piksel sayıları yayımlamıyoruz. Düğmeler ve açıklamalar uygulamaya ve biçime göre ekranın farklı yerlerini kapatır; gerçek bir telefonda önizleyin.

## 1. seçenek: tarayıcıda Dikey Klip Kesici

1. [Dikey Klip Kesici](/tr/apps/vertical-clipper/) sayfasını açın ve cihazınızdan bir video dosyası seçin. YouTube ya da sosyal medya bağlantıları kabul edilmez.
2. Klip için **Başlangıç (saniye)** ve **Bitiş (saniye)** değerlerini ayarlayın. İlk 30 saniyeyle başlar; en fazla 20 klip ekleyebilirsiniz.
3. **Kadraj** altında **Dolduracak şekilde kırp** seçip yatay konumu, dikey konumu ve yakınlaştırmayı (4 kata kadar) ayarlayın ya da **Bulanık arka planla sığdır** seçin.
4. İsterseniz bir SRT veya WebVTT dosyası ekleyin. Altyazı zamanları klibin başından sayılır; dosyanız videonun tamamına göre zamanlanmışsa kaydırma değerini kullanın.
5. Çıktı boyutunu, 720 x 1280 (varsayılan) veya 1080 x 1920, seçin ve **Bu klibi aktar** ya da **Tümünü aktar** düğmesine basın.
6. Her dosyayı indirip izleyin.

Başlamadan bilin:

- dışa aktarma **gerçek zamanlıdır**: bir dakikalık klip yaklaşık bir dakika sürer ve sekme görünür kalmalıdır;
- kırpma konumu her klip için sabittir; yüzleri takip etmez;
- video yeniden kodlanır, dolayısıyla bir miktar kalite kaybolur;
- sonuç tarayıcınıza göre MP4 ya da WebM olur; hedefin kabul ettiğini kontrol edin;
- kesikli güvenli alan kutusu aracın kaba bir kılavuzudur, platform ölçütü değildir ve dışa aktarılmaz.

## 2. seçenek: FFmpeg ile

Bu üç komut FFmpeg 8.1.2'de 1920 x 1080 boyutlu yapay bir test videosuyla çalıştırıldı ve her biri 1080 x 1920 dosya üretti. Kullanılan her filtre [filtre belgelerinde](https://ffmpeg.org/ffmpeg-filters.html) açıklanır.

**Ortadan kırpma:**

```bash
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920,setsar=1" -c:v libx264 -c:a copy crop.mp4
```

**Görüntünün tamamı, siyah bantlarla:**

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" -c:v libx264 -c:a copy bars.mp4
```

**Görüntünün tamamı, bulanık bir kopyanın üzerinde:**

```bash
ffmpeg -i in.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[b]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" -c:v libx264 -c:a copy blur.mp4
```

Görüntü yeniden kodlanmak zorundadır; `-c:a copy` [ses akışını olduğu gibi](https://ffmpeg.org/ffmpeg.html) tutar. Ses biçiminiz MP4'e giremiyorsa yerine `-c:a aac` yazın. Bir dakika noktasından 30 saniye dışa aktarmak için çıktı adından önce `-ss 60 -t 30` ekleyin.

## Merkezde olmayan konu için kırpmayı hesaplayın

Konuşmacı merkezin solundaysa konumunu 0 (sol kenar) ile 1 (sağ kenar) arasında bir sayı olarak verin. Standart kitaplıkla yazılmış bu betik pencereyi hesaplar ve komutu yazdırır. Çalışmak için FFmpeg gerektirmez ve hiçbir videoyu açmaz.

```python
def even(x):
    return int(x // 2) * 2

def crop_window(sw, sh, centre=0.5, tw=1080, th=1920):
    """Largest 9:16 window; centre = subject position, 0 left .. 1 right."""
    if sw * th >= sh * tw:          # source is wider than the target
        w, h = even(sh * tw / th), even(sh)
    else:
        w, h = even(sw), even(sw * th / tw)
    x = even(min(max(centre * sw - w / 2, 0), sw - w))
    return w, h, x, (sh - h) // 2

def report(sw, sh, centre=0.5):
    w, h, x, y = crop_window(sw, sh, centre)
    kept = 100 * w * h / (sw * sh)
    return w, h, x, y, round(kept, 1), round(1080 / w, 2)

def fitted(sw, sh, tw=1080, th=1920):
    """Size of the whole picture placed inside the vertical frame."""
    k = min(tw / sw, th / sh)
    w, h = even(sw * k), even(sh * k)
    return w, h, round(100 * w * h / (tw * th), 1)

def command(src, sw, sh, centre, out="vertical.mp4"):
    w, h, x, y = crop_window(sw, sh, centre)
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920,setsar=1"
    return ["ffmpeg", "-i", src, "-vf", vf, "-c:v", "libx264",
            "-c:a", "copy", out]

if __name__ == "__main__":
    for sw, sh in ((1280, 720), (1920, 1080), (3840, 2160)):
        w, h, x, y, kept, up = report(sw, sh)
        print(f"{sw}x{sh}: crop {w}x{h} at x={x}, keeps {kept}%, scale x{up}")
    print("fit 1920x1080:", fitted(1920, 1080))
    print(" ".join(command("in.mp4", 1920, 1080, 0.3)))

    assert crop_window(1920, 1080) == (606, 1080, 656, 0)
    assert crop_window(1920, 1080, 0.0)[2] == 0
    assert crop_window(1920, 1080, 1.0)[2] == 1920 - 606
    assert fitted(1920, 1080)[:2] == (1080, 606)
    assert crop_window(1080, 1920)[:2] == (1080, 1920)
```

`vertical.py` olarak kaydedip `python3 vertical.py` ile çalıştırın. Bizim çalıştırmamız şunu yazdırdı:

```text
1280x720: crop 404x720 at x=438, keeps 31.6%, scale x2.67
1920x1080: crop 606x1080 at x=656, keeps 31.6%, scale x1.78
3840x2160: crop 1214x2160 at x=1312, keeps 31.6%, scale x0.89
fit 1920x1080: (1080, 606, 31.6)
ffmpeg -i in.mp4 -vf crop=606:1080:272:0,scale=1080:1920,setsar=1 -c:v libx264 -c:a copy vertical.mp4
```

Sayıları bir kalite uyarısı olarak okuyun. 720p'den kırpma 2,67 kat, 1080p'den 1,78 kat büyütülür, 4K ise küçültülür. Büyütmek ayrıntı eklemez. Sığdırmada görüntünün tamamı dikey karenin yalnızca %31,6'sını kaplar, dolayısıyla içindeki yazılar küçülür.

## Kontrol edilecek tuzaklar

- Kaynaktaki **görüntüye gömülü altyazılar** kırpmayla kesilebilir. Temiz bir ana kopyadan başlayın ve altyazıyı yeniden kadrajladıktan sonra ekleyin. [SRT altyazı nasıl yapılır](@guide:srt-subtitles) rehberine bakın.
- Kenarlardaki **logolar ve alt bant yazıları** kaybolur ya da yarım kalır.
- **Hızlı hareket** kadrajdan çıkabilir. Yalnızca küçük resmi değil klibin tamamını izleyin.
- **Ses**, yeniden kadrajlamayla iyileşmez. [Ses yüksekliği rehberimizle](@guide:audio-loudness) kontrol edin.
- **Haklar.** Yalnızca sahibi olduğunuz ya da kullanma izniniz olan görüntü ve müziği yeniden kullanın.

İyi bir klibin tek başına anlamlı bir başlangıcı da olmalıdır. Planlama için [YouTube üreticileri için yapay zeka](@guide:ai-for-youtube-creators), [ücretsiz yapay zeka video araçları](@guide:free-ai-video-tools) ve [ücretsiz yapay zeka iş akışı kontrol listesi](@res:free-workflow) sayfalarını okuyun. Yapay ses ya da görsel içeren bir şeyi yayımlamadan önce [yapay zeka içerik açıklamasını](@page:ai) nasıl ele aldığımıza bakın.

## Derine inin

**Neden çift sayılar.** Betik, boyutları ve kaydırmaları aşağıya, çift değerlere yuvarlar; yaygın 4:2:0 piksel biçimi için güvenli bir seçimdir. Böylece pencere tam 607,5 yerine 606 piksel olur; 1080 x 1920'ye ölçeklendiğinde çok hafif bir esneme demektir.

**Örnek en-boy oranı.** `setsar=1` pikselleri kare olarak işaretler, böylece oynatıcılar sonucu esnetmez. Kırpma testimizde inceleme aracı 9:16 görüntüleme oranı bildirdi.

**Tarayıcı aracı nasıl kaydeder.** Dosyanızı oynatır, her kareyi bir tuvale çizer ve bu tuvali sesle birlikte MediaRecorder ile kaydeder; istenen değerler 1080p için 8 Mbps, 720p için 5 Mbps'tir. Gerçek kodlamaya tarayıcı karar verir.

**Hareketli konular.** Buradaki iki yöntem de yüz takibi yapmaz. Klibe bölmek elle yapılan geçici çözümdür. Kesintisiz hareket için anahtar kareli bir video düzenleyici kullanın.

**Testimizin sınırları.** Yapay görüntüde çıktı boyutlarını kontrol ettik. Görüntü kalitesini karşılaştırmadık, döndürülmüş telefon dosyalarını ya da HDR kaynakları test etmedik, sonuçları herhangi bir platforma yüklemedik.

## Sık sorulan sorular

### 1:1 kare Shorts için yeterli mi?

YouTube sayfası üç dakikaya kadar kare veya dikey videoları sayar. Kare görüntü uzun bir telefon ekranını doldurmaz.

### 720 x 1280 mi, 1080 x 1920 mi dışa aktarmalıyım?

Kaynağınızda yeterli ayrıntı varsa ve cihazınız akıcı kaydedebiliyorsa 1080 x 1920 kullanın; aksi halde 720 x 1280 deneyin.

### Videom Dikey Klip Kesici tarafından yükleniyor mu?

Hayır. Tarayıcı sekmesinin içinde okunur, oynatılır ve kaydedilir.

### Bunun yerine videoyu 90 derece döndürebilir miyim?

Bu, izleyicinin her şeyi yan görmesine yol açar. Yalnızca görüntü dik çekilip yan kaydedilmişse döndürün.

### Yazmadan altyazı elde edebilir miyim?

[Altyazı Stüdyosu](/tr/apps/subtitle-studio/), tarayıcınızda konuşmadan bir taslak oluşturabilir. Videoya gömmeden önce okuyun.
