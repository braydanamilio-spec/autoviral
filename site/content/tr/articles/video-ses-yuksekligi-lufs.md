---
id: audio-loudness
title: Video Ses Yüksekliği (LUFS) Nedir ve Ücretsiz Nasıl Normalize Edilir
seo_title: Video Sesini Ücretsiz Normalize Etme (LUFS)
description: LUFS ne demek, hangi hedefler gerçekten yayımlanmış ve videonuzun sesini FFmpeg veya Audacity ile ücretsiz nasıl ölçüp normalize edersiniz.
order: 212
category: workflows
tags: LUFS|ses|video
tagkeys: loudness|audio|video
flow: Ölçün>Hedef seçin>Tepeleri kontrol edin>Normalize edin>Yeniden ölçün
glance: Maliyet=ücretsiz araçlar|Birim=LUFS (entegre)|Dikkat=gerçek tepe ve örnekleme hızı
anchors: ses normalize etme|LUFS nedir|ffmpeg loudnorm iki geçiş|video sesi çok kısık
sources: ITU-R BS.1770 recommendation|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: audio requirements|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: loudness normalization|https://support.spotify.com/us/artists/article/loudness-normalization/;;FFmpeg filters: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: Başlangıç
value: Denenmiş, standart kütüphaneli bir ses yüksekliği ölçer ve kazanç planlayıcı ile sessizce mod veya örnekleme hızı değiştirdiği durumlar dahil ölçtüğümüz iki geçişli FFmpeg çalıştırması.
format: experiment
opening: number-from-a-source
date: 2027-02-01
publish_at: 2027-02-01T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Spotify parçaları [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/) düzeyinde çaldığını söylüyor; Apple ise podcast yayıncılarına [yaklaşık -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements) düzeyini korumalarını öneriyor. Kendi videonuzu ücretsiz normalize etmek için: entegre ses yüksekliğini ölçün, hedef platformun gerçekten yayımladığı değeri seçin, FFmpeg'in `loudnorm` filtresini iki kez çalıştırın (veya Audacity'de Loudness Normalization kullanın), görüntüye dokunmayın ve sonucu yeniden ölçün.

## Sade dille LUFS

LUFS, "tam ölçeğe göre ses yüksekliği birimi" demektir. Bir programın tamamının ne kadar yüksek **duyulduğunu** gösteren bir sayıdır, dalga biçiminin ne kadar uzun olduğunu değil. Normal dosyalarda tüm değerler negatiftir ve sıfıra yakın olan daha yüksektir: -14, -23'ten daha yüksek sestir. LKFS aynı birimin başka adıdır.

Ölçüm [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770) içinde tanımlanmıştır; kontrol ettiğimizde yürürlükte olarak işaretlenen sürüm BS.1770-5 idi. Kısaca: sinyal, işitmemize benzeyecek şekilde filtrelenir, kısa bloklar üzerinden ortalanır ve duraklamalar sayıyı aşağı çekmesin diye çok sessiz bloklar yok sayılır.

Karıştırılması kolay üç sayı vardır:

- **Entegre ses yüksekliği (LUFS):** tüm dosya için tek değer. Hedefler buna atıfta bulunur.
- **Gerçek tepe (dBTP):** örnekler arasında olanlar dahil, yeniden oluşturulan dalga biçiminin en yüksek düzeyi.
- **Örnek tepesi (dBFS):** saklanan en yüksek örnek. Gerçek tepeden düşük olabilir.

## Hangi hedefi kullanmalısınız?

Dosyayı alacak yerin yayımladığı değeri kullanın. 2026-12-05 tarihinde resmi sayfalarda doğrulayabildiklerimiz şunlar:

| Yayımlayan | Kapsam | Ses yüksekliği | Tepe |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | Yayın programları | -23,0 LUFS | üretimde -1 dBTP |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | Podcast sesi | yaklaşık -16 LKFS, ±1 dB | gerçek tepe -1 dB FS'nin üstünde değil |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | Müzik master'ları ve çalma | -14 LUFS | gerçek tepe -1 dB'nin altında; -14'ten yüksekse -2 |

**Peki YouTube, TikTok veya Reels?** Sayı vermiyoruz. Kontrol ettiğimiz [YouTube yükleme kodlama sayfası](https://support.google.com/youtube/answer/1722171) ses codec'ini, kanalları, örnekleme hızını ve bit hızını listeliyor, ancak ses yüksekliği hedefi vermiyor. Bu platformlar için bloglarda tekrarlanan rakamları doğrulayamıyoruz. Bir müşteri veya platform size yazılı bir hedef veriyorsa onu kullanın. Kimse vermiyorsa bir değer seçin, tüm videolarınızda onu kullanın ve rahat bulduğunuz videoların yanında dinleyin. Bu bir kural değil, kendi stilinizdir.

## Bir şeyi değiştirmeden önce ölçün

En hızlı yol kurulum gerektirmez. [Video Denetleyici](/tr/apps/video-checker/) aracımız bir video veya ses dosyasını yüklemeden tarayıcınızda okur, entegre ses yüksekliğini ve örnek tepesini gösterir. Sınırlarını bilin:

- yalnızca ölçer; dosyanızı değiştirmez;
- hedef kutusu kural olarak değil, yaygın bir başvuru olarak -14 ile başlar, kendi değerinizi yazın;
- gerçek tepeyi değil **örnek tepesini** bildirir;
- tarayıcı sesi 48 kHz'e yeniden örnekledikten sonra, yalnızca 15 dakikaya ve 500 MB'a kadar ölçer.

FFmpeg kuruluysa aşağıdaki komut bir sonraki adım için gereken sayıları yazdırır ve dosya yazmaz:

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

Buradaki -16 yalnızca örnek bir hedeftir. Kendi hedefinizle değiştirin. Günlüğün sonunda `input_i`, `input_tp`, `input_lra`, `input_thresh` ve `target_offset` değerlerini alırsınız.

## FFmpeg ile iki geçişte normalize edin

[loudnorm belgeleri](https://ffmpeg.org/ffmpeg-filters.html) tek geçişli ve çift geçişli kullanımı anlatır. Bitmiş bir dosya için iki geçiş kullanın: ölçülen değerleri geri besleyin.

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

Bunları değil, **kendi** ölçtüğünüz sayıları kullanın. `-c:v copy`, [video akışını](https://ffmpeg.org/ffmpeg.html) yeniden kodlamadan kopyalar; böylece yalnızca ses işlenir. `TP=-1.5`, -1'e göre biraz daha pay bırakır; bu pay bizim tercihimizdir. Bunu zsh'de kabuk değişkenleriyle yazıyorsanız tırnak içinde `${VAR}` yazın, çünkü `$VAR:l` orada özel bir anlam taşır.

### Çalıştırdığımızda ne oldu

Her 10 saniyede düzeyi değişen sentetik 997 Hz'lik bir ton içeren 40 saniyelik bir test videosu oluşturduk ve FFmpeg 8.1.2 kullandık. Testi tekrarlayabilmeniz için videoyu üreten komut:

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

Bu bir tondur, konuşma değil; bu yüzden sonuçları davranışın bir gösterimi olarak görün. Her dosyayı yukarıdaki ölçüm komutuyla (`input_i` ve `input_tp`) ölçtük ve ikinci geçişi her hedef için bir kez, yalnızca `I=` değerini değiştirerek çalıştırdık. Başka bir FFmpeg sürümü biraz farklı sayılar verebilir.

| Çalıştırma | Bildirilen mod | Yeniden ölçülen ses yüksekliği | Yeniden ölçülen gerçek tepe |
| --- | --- | --- | --- |
| Önce | yok | -21,57 LUFS | -17,88 dBTP |
| Hedef -16 | Linear | -15,97 LUFS | -12,31 dBTP |
| Hedef -5 (bilerek aşırı) | Dynamic | -5,24 LUFS | -1,50 dBTP |

İki ders çıkıyor. Birincisi, "Normalization Type" satırını okuyun. Belgelere göre doğrusal (linear) mod için ölçülen dört değerin tümü, kaynağınkinden düşük olmayan bir hedef ses yüksekliği aralığı ve gerçek tepeyi sınırınızın ötesine itmeyen bir kazanç gerekir; aksi halde zaman içinde düzeyi değiştiren **dinamik** moda döner. İkincisi, dinamik mod aşırı hedefe tam oturmadı: -5 hedefi için çıktı -5,24 LUFS ölçüldü, gerçek tepesi ise -1,5 sınırındaydı. Çıktı dosyasını her zaman ölçün.

Ayrıca `-ar 48000` olmadan -16 için tek geçiş çalıştırdık: çıktı sesi **96000 Hz** olarak çıktı. Belgeler, dinamik modun gerçek tepeleri saptamak için 192 kHz'e yükselttiğini açıklar ve çıktı hızını açıkça belirtmenizi söyler.

## Bunun yerine Audacity ile normalize edin

Düğmeleri tercih ediyorsanız ve bir ses dosyası üzerinde çalışıyorsanız, [Audacity kılavuzu](https://manual.audacityteam.org/man/loudness_normalization.html) bu işlevi **Effect > Volume and Compression > Loudness Normalization** altında gösterir. Algılanan ses yüksekliğini seçip hedefinizi yazın; varsayılan -23 LUFS'tur. "dual mono" seçeneğine dikkat edin: varsayılan olarak açıktır ve mono bir parçanın nasıl ölçüldüğünü değiştirir; bu yüzden başka bir ölçer yaklaşık 3 LU farklı sonuç verebilir. Bu rehber için Audacity'yi çalıştırmadık; bu paragraf kılavuza dayanır. Dışa aktarılan sesi düzenleyicinizle videonuza geri koyun.

## Aritmetiği Python ile kontrol edin

Bu betik yalnızca standart kütüphaneyi gerektirir, FFmpeg gerekmez. 48 kHz ölçümünü uygular, sonra şunu sorar: sesi hedefe kadar yalnızca açarsam tepeler hâlâ sığar mı?

```python
import array, json, math, wave

RATE = 48000
# ITU-R BS.1770 K-weighting for 48 kHz: (b0, b1, b2, a1, a2)
SHELF = (1.53512485958697, -2.69169618940638, 1.19839281085285,
         -1.69065929318241, 0.73248077421585)
HIGHPASS = (1.0, -2.0, 1.0, -1.99004745483398, 0.99007225036621)

def biquad(x, c):
    b0, b1, b2, a1, a2 = c
    x1 = x2 = y1 = y2 = 0.0
    out = []
    for v in x:
        y = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, y
        out.append(y)
    return out

def lk(power):
    return -0.691 + 10 * math.log10(power)

def lufs(channels):
    """Integrated loudness of 1 or 2 channels of floats at 48 kHz."""
    weighted = [biquad(biquad(c, SHELF), HIGHPASS) for c in channels]
    block, hop = int(0.4 * RATE), int(0.1 * RATE)
    powers = []
    for i in range(0, len(channels[0]) - block + 1, hop):
        p = sum(sum(v * v for v in c[i:i + block]) / block for c in weighted)
        if p > 0 and lk(p) > -70:          # absolute gate
            powers.append(p)
    if not powers:
        return None
    gate = lk(sum(powers) / len(powers)) - 10   # relative gate
    kept = [p for p in powers if lk(p) > gate]
    return lk(sum(kept) / len(kept))

def peak_db(channels):
    """Sample peak in dBFS (not true peak)."""
    top = max(abs(v) for c in channels for v in c)
    return 20 * math.log10(top) if top else float("-inf")  # pure silence

def plan(measured, peak, target, ceiling):
    """Plain gain needed, and whether peaks stay under the ceiling."""
    gain = target - measured
    return gain, peak + gain, peak + gain <= ceiling

def read_wav(path):
    with wave.open(path, "rb") as w:
        n = w.getnchannels()
        if w.getframerate() != RATE or w.getsampwidth() != 2 or n > 2:
            raise ValueError("need 48 kHz, 16-bit, mono or stereo WAV")
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [[v / 32768 for v in data[c::n]] for c in range(n)]

def tone(seconds, amp, freq=997):
    return [amp * math.sin(2 * math.pi * freq * i / RATE)
            for i in range(int(seconds * RATE))]

if __name__ == "__main__":
    quiet = tone(4, 0.05)
    clicky = list(quiet)
    clicky[1000] = 0.9                      # one loud click
    for name, ch in (("quiet tone", [quiet]), ("same + click", [clicky])):
        i, p = lufs([ch[0], ch[0]]), peak_db(ch)
        gain, new_peak, ok = plan(i, p, target=-16, ceiling=-1)
        print(f"{name}: {i:.1f} LUFS, peak {p:.1f} dBFS, gain {gain:+.1f} dB,"
              f" new peak {new_peak:.1f} dBFS, {'ok' if ok else 'TOO HIGH'}")

    assert abs(lufs([tone(4, 1.0)]) + 3.01) < 0.05
    a = lufs([quiet])
    assert abs(lufs([[v * 2 for v in quiet]]) - a - 6.02) < 0.05
    assert abs(lufs([quiet, quiet]) - a - 3.01) < 0.05
    assert abs(lufs([quiet + [0.0] * RATE * 4]) - a) < 0.2   # silence is gated
```

`loudness.py` adıyla kaydedip `python3 loudness.py` çalıştırın. Bizim çalıştırmamız şunu yazdırdı:

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

İki sinyal eşit yükseklikte duyulur, ama biri öylece açılamaz: tek bir tık zaten tam ölçeğe yakındır. Kazanç bir çıkarmadır (hedef eksi ölçülen) ve her tepe aynı miktarda kayar. Sığmıyorsa tıkı onarmanız, tepeleri sınırlamanız veya daha düşük bir hedefi kabul etmeniz gerekir.

Kendi dosyanızı ölçmek için 48 kHz 16 bit WAV dışa aktarın (`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`), sonra `lufs(read_wav("a.wav"))` çağırın. Yukarıdaki test dosyasında bu betik -21,44 LUFS verdi, FFmpeg'in `ebur128` filtresi ise AAC özgün dosya için -21,4 bildirdi. Sessiz bir dosyada `lufs`, `None` döndürür. Saf Python uzun dosyalarda yavaştır.

## Normalizasyonun çözemeyeceği sorunlar

- **Müzik sesi bastırıyor.** Tek bir kazanç değeri ikisini birlikte hareket ettirir. Önce düzenleyicinizde müziği kısın.
- **Bir konuşmacı çok daha kısık.** Bütünü normalize etmeden önce o bölümü veya parçayı ayarlayın.
- **Gürültü de yükselir.** Kısık bir kaydı açmak, hışırtıyı da aynı miktarda açar.
- **Kırpılmış kayıt.** Dosyada zaten var olan bozulma orada kalır.

## Diğer araçlarımız nereye oturuyor

[Senaryodan Videoya Stüdyo](/tr/apps/script-to-video-studio/), ürettiği yapay zeka seslendirmesini **RMS** ile dengeler (hedef -16 dBFS, tepe -1 dBFS'de veya altında tutulur). RMS, LUFS değildir; ses yüksekliği şartınız varsa dışa aktarılan videoyu ölçün. [Dikey Klip Kesici](/tr/apps/vertical-clipper/) ses düzeyi kontrolü içermez; önce kaynağınızın düzeyini ayarlayın, ardından yatay videoyu dikeye çevirme konusuna bakın.

İş akışının geri kalanı için [ücretsiz yapay zeka video araçları](@guide:free-ai-video-tools), [YouTube üreticileri için yapay zeka](@guide:ai-for-youtube-creators), [SRT altyazı yapma](@guide:srt-subtitles) rehberlerini ve [ücretsiz yapay zeka iş akışı kontrol listemizi](@res:free-workflow) okuyun. Videonuzda yapay zeka sesleri varsa, kendi içeriğimizi nasıl etiketlediğimiz için [yapay zeka içerik açıklamamıza](@page:ai) bakın.

## Derine inin

**Kapılama (gating).** Ölçer, %75 örtüşmeli 400 ms'lik bloklar kullanır. -70 LKFS'de veya altındaki bloklar atılır, sonra kalan ortalamanın 10 LU'dan fazla altındaki bloklar atılır. Betikteki sona sessizlik ekleyen son kontrolün sonucu neredeyse hiç oynatmamasının nedeni budur.

**Kanallar.** Aynı mono sinyal iki kanalda, tek kanala göre yaklaşık 3 LU daha yüksek ölçülür. Araçları karşılaştırmadan önce hangisini ölçtüğünüze karar verin.

**Ses yüksekliği aralığı.** LRA, ses yüksekliğinin ne kadar değiştiğini tanımlar. Testimizde ölçülen LRA'sı 0,00 olan sabit bir ton, ölçülen tüm değerler verilmiş ve `linear=true` iken -16 hedefinde bile dinamik modda kaldı. Bu tonu `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav` ile ürettik. Bunu görürseniz doğrusal mod olduğunu varsaymayın: özeti okuyun.

**Çalma sırasındaki normalizasyon sizin normalizasyonunuz değildir.** Spotify, çalma sırasında kazanç uyguladığını ve tepe payı nedeniyle kısık bir parçayı ne kadar yükselteceğini sınırlayabileceğini belirtiyor. Diğer servisler farklı davranabilir; kontrol etmediklerimiz hakkında bir iddiada bulunmuyoruz.

**Betiğin sınırları.** Bir veya iki kanal işler, yalnızca 48 kHz katsayıları vardır, yalnızca örnek tepesini ölçer ve gösterilen doğrulamaların ötesinde resmi test sinyalleriyle onaylanmamıştır.

## Sık sorulan sorular

### Daha yüksek ses her zaman daha mı iyi?

Hayır. Bir servis yüksek dosyaları kısıyorsa fazladan yükseklik hiçbir şey kazandırmaz, ağır sınırlama ise kaliteden götürebilir.

### Tepe normalizasyonu aynı şey mi?

Hayır. O, en yüksek tepeye göre ölçekler. Tepeleri eşit iki dosya çok farklı yükseklikte duyulabilir.

### Normalizasyon video kalitesini düşürür mü?

`-c:v copy` ile video yeniden kodlanmaz. Komutumuzda ses AAC olarak yeniden kodlanır, bu yüzden özgün dosyanızı saklayın.

### Bunu telefonda yapabilir miyim?

Dosyanızın kodunu çözebiliyorsa mobil tarayıcıda Video Denetleyici ile ölçebilirsiniz. Yukarıdaki FFmpeg yolu bilgisayar içindir.

### İki ölçer neden farklı sonuç veriyor?

Her birinin hangi dosyayı okuduğunu, gerçek tepe ile örnek tepesi farkını, yeniden örneklemeyi ve mono işlemeyi kontrol edin.
