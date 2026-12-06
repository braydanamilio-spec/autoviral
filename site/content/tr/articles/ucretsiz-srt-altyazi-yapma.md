---
id: srt-subtitles
title: Ücretsiz SRT Altyazı Nasıl Yapılır ve Düzeltilir?
seo_title: Ücretsiz SRT Altyazı Yapma ve Düzeltme Rehberi
description: Tarayıcıda ücretsiz SRT altyazı yapın; yanlış kelimeleri, uzun satırları ve zamanlamayı çalıştırılabilir bir Python denetleyicisiyle düzeltin.
order: 205
category: workflows
tags: SRT altyazı|sesten yazıya|video
tagkeys: subtitles|speech-to-text|video
flow: Yazıya dökün>Kelimeleri düzeltin>Satır uzunluğunu düzeltin>Zamanlamayı düzeltin>Kontrol edin>Yükleyin
glance: Maliyet=ücretsiz, tarayıcınızda çalışır|Dosya=düz UTF-8 .srt|Şart=her satırı kendiniz okuyun
anchors: SRT altyazı nasıl yapılır|ücretsiz SRT oluşturucu|altyazı zamanlaması düzeltme|sesten altyazı
sources: YouTube Help: supported subtitle files|https://support.google.com/youtube/answer/2734698;;Netflix: Timed Text general requirements|https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements;;Netflix: English (USA) timed text style guide|https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide;;OpenAI Whisper model card|https://github.com/openai/whisper/blob/main/model-card.md;;MDN: WebVTT format|https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format;;YouTube Help: add subtitles|https://support.google.com/youtube/answer/2734796
related: free-ai-video-tools, ai-for-youtube-creators, youtube-subtitles-fix, free-workflow, ai-meeting-notes
level: Başlangıç
value: Çakışmaları ve okunması zor altyazıları bulan ve zamanlamayı kaydıran, test edilmiş bir standart kütüphane betiği ve belirti belirti bir onarım tablosu.
format: troubleshooting-walkthrough
opening: direct-answer
date: 2026-12-28
publish_at: 2026-12-28T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Ücretsiz SRT altyazı yapmak için [Altyazı Stüdyosu](/tr/apps/subtitle-studio/)'nu açın, video veya ses dosyanızı "Ses veya videodan otomatik altyazı" bölümüne ekleyin, konuşulan dili seçin, **Altyazı oluştur** düğmesine basın, giriş kutusundaki metni düzeltin ve `.srt` dosyasını indirin. Konuşma tanıma (Whisper) tarayıcınızda çalışır: model indirilir, kaydınız yüklenmez. Taslağın yine de bir insan tarafından okunması gerekir.

## Bir SRT dosyasının içinde ne var

SRT dosyası düz metindir. Her altyazının (bir "cue") bir numarası, bir zaman aralığı, bir veya daha fazla satırı ve ardından boş bir satırı vardır:

```text
1
00:00:01,000 --> 00:00:03,500
Merhaba, hoş geldiniz.

2
00:00:03,600 --> 00:00:06,000
Bugün altyazı yapıyoruz.
```

Zaman saat, dakika, saniye, ardından bir **virgül** ve milisaniyeden oluşur. [YouTube'un yardım sayfası](https://support.google.com/youtube/answer/2734698) SubRip'i (.srt) temel biçimleri arasında sayar, dosyanın düz UTF-8 olması gerektiğini ve biçimlendirme işaretlerinin tanınmadığını belirtir. WebVTT yakın bir akrabadır ama `WEBVTT` satırıyla başlar ve [milisaniyeden önce nokta](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format) kullanır. Dolayısıyla `.vtt` uzantısını `.srt` yapmak dönüştürmek değildir.

## İlk taslağı oluşturun

Ücretsiz araçlarımızdan ikisi SRT üretebilir. Sonraki adımda ne yapacağınıza göre seçin.

| | [Sesi Yazıya Dökme](/tr/apps/speech-to-text/) | [Altyazı Stüdyosu](/tr/apps/subtitle-studio/) |
| --- | --- | --- |
| Girdi | Ses dosyası, video dosyası veya mikrofon | Ses veya video dosyası ya da mevcut .srt, .vtt, .ass |
| Zamanlama kaynağı | Whisper bölüt zaman damgaları | Whisper kelime zaman damgaları, altyazılara gruplanmış |
| Modeller | tiny (yaklaşık 44 MB), base (yaklaşık 80 MB) | tiny (yaklaşık 41 MB), base (yaklaşık 77 MB) |
| İndirmeler | .txt, .srt, .vtt | SRT, WebVTT, ASS |
| Satır uzunluğu denetimi | Yok | 32, 37, 42 karakter veya kapalı; 1 veya 2 satır |
| En uygunu | Hızlı altyazı dosyasıyla bir döküm | Onarmayı düşündüğünüz altyazılar |

Altyazı Stüdyosu'nda adımlar:

1. Otomatik altyazı bölümüne kaydırın ve dosyanızı ekleyin.
2. Bir model seçin. Cihazınız kaldırıyorsa önce base'i, çok yavaşsa tiny'yi deneyin.
3. Konuşulan dili biliyorsanız otomatik algılama yerine onu seçin.
4. **Altyazı oluştur** düğmesine basın ve bekleyin. İlk çalıştırmada model indirilir.
5. Altyazılar giriş kutusunda belirir. Alttaki çıkış kutusu düzenlemelerinizi izler.
6. **İndir** düğmesine basın.

Sesi Yazıya Dökme aracında bir tuzak: `.srt` ve `.vtt` düğmeleri dosyayı döküm kutusundan **değil**, tanınan bölütlerden oluşturur. O kutuda düzelttiğiniz kelimeler kopyalanan metne ve `.txt` dosyasına yansır ama altyazı dosyasına yansımaz. Altyazıları düzeltmek için SRT'yi indirin, Altyazı Stüdyosu'nda açın ve orada düzenleyin.

## Kelimeleri düzeltin

[Whisper model kartı](https://github.com/openai/whisper/blob/main/model-card.md), modelin hiç söylenmemiş metinler yazabileceği, kendini tekrar edebileceği ve bazı diller, aksanlar ve lehçelerde daha az doğru olduğu konusunda uyarır. Bu yüzden videoyu oynatıp birlikte okuyun. Özellikle şunlara bakın:

- adlar, ürün adları ve teknik terimler;
- sayılar, fiyatlar, tarihler ve olumsuzluklar ("yapabilir" ile "yapamaz");
- sessizlik veya müzik sırasında beliren cümleler;
- aynı ifadenin birkaç kez tekrarlanması.

Noktalama için bir sohbet botundan yardım istiyorsanız sayıları ve zaman aralıklarını değiştirmemesini söyleyin, ardından aşağıdaki denetleyiciyi çalıştırın. Özel kayıtları kontrol etmediğiniz bir hizmete yapıştırmayın.

## Satır uzunluğunu ve okuma hızını düzeltin

Netflix kendi yapımları için teslim kuralları yayımlar. Bunlar kanalınız için yasa değil, yararlı bir ölçüttür. [Genel gereksinimler](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) en fazla iki satıra ve saniyenin altıda beşinden 7 saniyeye kadar süren bir altyazıya izin verir. [İngilizce stil rehberi](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) satır başına 42 karakter ve yetişkin programları için saniyede en fazla 20 karakter belirler.

Altyazı Stüdyosu varsayılan olarak 42 karakter ve 2 satır kullanır. Sığmayan bir altyazı birkaç altyazıya bölünür ve kelime zamanlaması yoksa süre karakter sayısıyla orantılı paylaştırılır. Yeni kesim noktalarını kulakla kontrol edin. Araç, okunamayacak kadar hızlı bir altyazıyı düzeltmez: cümleyi kısaltın veya altyazı süresini uzatın.

## Zamanlamayı düzeltin

| Belirti | Olası neden | Onarım |
| --- | --- | --- |
| Her satır aynı miktarda geç | Sabit kayma, örneğin yeni bir giriş kaldırılmış | **Kaydır** alanına negatif sayı |
| Her satır aynı miktarda erken | Başa bir şey eklenmiş | **Kaydır** alanına pozitif sayı |
| Başta iyi, sonra giderek kötüleşiyor | Farklı kare hızı veya oynatma hızı | Tüm zamanları tek bir katsayıyla uzatın |
| Bir kesimden sonra bir bölüm kaymış | Video düzenlenmiş | Kesimden itibaren yeniden zamanlayın veya yeniden döküm alın |
| Ekranda aynı anda iki altyazı | Çakışan zamanlar | İlkini sonraki başlamadan bitirin |
| Tuhaf karakterler | Yanlış metin kodlaması | UTF-8 olarak kaydedin |

**Kaydır** saniye cinsindendir. Artı altyazıların daha geç, eksi daha erken görünmesini sağlar ve zamanlar sıfırın altına inmez.

Kare hızı menüsü her zamanı sabit bir oranla çarpar. "23.976 → 25" etiketli seçenek yaklaşık 1,0427 ile çarpar, bu da zamanları geciktirir. "25 → 23.976" yaklaşık 0,959 ile çarpar. Yalnızca etikete güvenmeyin: seçtikten sonra videonun **sonuna** yakın bir satırı test edin. Kayma iki katına çıktıysa tersini kullanın.

## Dosyayı Python ile kontrol edin

Yukarıdaki araçlar çakışmaları veya okuma hızını bildirmez. Bu betik yalnızca standart kütüphaneyi kullanır, ağ gerektirmez ve zamanları kaydırıp uzatabilir.

```python
import re

TIME = re.compile(r"(\d\d):([0-5]\d):([0-5]\d),(\d{3})")

def to_ms(text):
    m = TIME.fullmatch(text.strip())
    if not m:
        raise ValueError("bad time: " + text)
    h, mi, s, ms = map(int, m.groups())
    return (h * 3600 + mi * 60 + s) * 1000 + ms

def to_text(ms):
    h, ms = divmod(max(0, ms), 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def parse(srt):
    srt = srt.lstrip("﻿").replace("\r\n", "\n").strip()
    cues = []
    for block in re.split(r"\n(?:[ \t]*\n)+", srt):
        lines = block.split("\n")
        if len(lines) < 3 or "-->" not in lines[1]:
            raise ValueError("bad block: " + lines[0])
        start, end = lines[1].split("-->")
        cues.append((to_ms(start), to_ms(end), lines[2:]))
    return cues

def check(cues):
    problems, last_end = [], 0
    for n, (start, end, lines) in enumerate(cues, 1):
        length = end - start
        chars = sum(len(x) for x in lines)
        if length <= 0:
            problems.append((n, "end is not after start"))
        else:
            if length < 833 or length > 7000:
                problems.append((n, "duration outside 5/6 to 7 s"))
            if chars * 1000 / length > 20:
                problems.append((n, "over 20 characters per second"))
        if start < last_end:
            problems.append((n, "overlaps an earlier cue"))
        if len(lines) > 2 or any(len(x) > 42 for x in lines):
            problems.append((n, "over 2 lines or 42 characters"))
        last_end = max(last_end, end)
    return problems

def retime(cues, shift_ms=0, factor=1.0):
    def f(t):
        return max(0, round(t * factor) + shift_ms)
    return [(f(a), f(b), lines) for a, b, lines in cues]

def write(cues):
    blocks = []
    for n, (a, b, lines) in enumerate(cues, 1):
        head = f"{n}\n{to_text(a)} --> {to_text(b)}\n"
        blocks.append(head + "\n".join(lines))
    return "\n\n".join(blocks) + "\n"

SAMPLE = """1
00:00:01,000 --> 00:00:03,500
Hello and welcome.

2
00:00:03,200 --> 00:00:03,700
Today we make subtitles.

3
00:00:05,000 --> 00:00:08,000
This single line is far too long to be read comfortably on a phone.
"""

cues = parse(SAMPLE)
for number, problem in check(cues):
    print(f"cue {number}: {problem}")
later = retime(cues, shift_ms=1500)
print(write(later[:1]), end="")

assert check(cues) == [
    (2, "duration outside 5/6 to 7 s"),
    (2, "over 20 characters per second"),
    (2, "overlaps an earlier cue"),
    (3, "over 20 characters per second"),
    (3, "over 2 lines or 42 characters"),
]
assert to_text(later[0][0]) == "00:00:02,500"
assert retime(cues, shift_ms=-2000)[0][0] == 0
assert parse(write(cues)) == cues
assert to_text(retime(cues, factor=25 / 23.976)[2][0]) == "00:00:05,214"
```

Bunu `srtcheck.py` olarak kaydedip `python3 srtcheck.py` çalıştırın. Bu bloğu çalıştırdığımızda şunu yazdırdı:

```text
cue 2: duration outside 5/6 to 7 s
cue 2: over 20 characters per second
cue 2: overlaps an earlier cue
cue 3: over 20 characters per second
cue 3: over 2 lines or 42 characters
1
00:00:02,500 --> 00:00:05,000
Hello and welcome.
```

Kendi dosyanızda kullanmak için `SAMPLE` yerine `open("video.srt", encoding="utf-8-sig").read()` yazın, `assert` satırlarını silin (onlar örneği anlatır) ve sonucu `open("fixed.srt", "w", encoding="utf-8").write(write(retime(cues, shift_ms=1500)))` ile yeni bir dosyaya kaydedin. `encoding` olmadan bazı sistemler (çoğunlukla Windows) aksanlı metinde hata verir veya yanlış kodlamayla kaydeder. Özgün dosyayı saklayın.

Ayrıştırıcı bilerek katıdır: eksik bir boş satırda veya virgül yerine nokta kullanıldığında durur. Hoşgörülü bir okuyucu böyle bir altyazıyı sessizce atlayabilir, bu yüzden burada yüksek sesli bir hata daha yararlıdır. Raporundaki altyazı numaraları dosyanın başından sayılır.

## YouTube'a yükleyin

YouTube Studio'da [belgelenen adımlar](https://support.google.com/youtube/answer/2734796) şunlardır: **Altyazılar** (Subtitles) bölümünü açın, videoyu seçin, dili ekleyin, **Ekle** (Add) düğmesine basın, **Dosya yükle** (Upload file) seçeneğini seçin, **Zamanlamalı** (With timing) seçeneğini işaretleyin, **Devam** (Continue) düğmesine basın, dosyayı seçin ve kaydedin. Ardından videoyu altyazılar açıkken izleyin.

Videonun kendisini de düzenliyorsanız ücretsiz yapay zeka video araçları, YouTube içerik üreticileri için yapay zeka ve [ücretsiz yapay zeka aracı iş akışı](@guide:free-workflow) konularına bakın. Görüşme kayıtlarında özet tarafını [yapay zeka toplantı notları](@guide:ai-meeting-notes) ele alır, [token nedir](@guide:tokens) ise modellerin metni nasıl parçalara böldüğünü anlatır.

## Derine inin

**Zaman damgaları nasıl oluşur.** İki araç da sesi tarayıcıda 16 kHz'e çözer ve örtüşmeli 30 saniyelik pencerelerle yazıya döker. Sesi Yazıya Dökme, Whisper'dan bölüt zaman damgaları ister. Altyazı Stüdyosu kelime zaman damgaları ister, sonra bir duraklamada, cümle sonu noktalamasından sonra, azami süre aşıldığında veya metin artık sığmadığında yeni bir altyazı başlatır. Bunlar model tahminleridir, bu yüzden bir altyazı sesten biraz önce veya sonra başlayabilir.

**Kelime zamanlamaları SRT'de tutulmaz.** SRT yalnızca altyazı aralığını saklar. Otomatik altyazıdan sonra stüdyo giriş kutusundaki SRT metninden çalışır, bu yüzden ondan yapılan karaoke ASS kelime kelime kontrol edilmelidir.

**Stereo dosyalar.** Araçlar ilk iki kanalın ortalamasını alır. Bir konuşmacı çok sessiz bir kanaldaysa dökümden önce ses karışımını düzeltin.

**Model seçimi.** [Whisper deposu](https://github.com/openai/whisper) tiny ve base'den büyük modelleri listeler ve performansın dile göre çok değiştiğini söyler. Tarayıcı araçları yalnızca iki küçük modeli sunar. Taslak kötüyse, kurulum ve bellek maliyeti karşılığında yerelde çalıştırılan daha büyük bir model bir seçenektir.

**Denetleyicinin sınırları.** Kelimelerin doğru olup olmadığını veya bir altyazının sese uyup uymadığını söyleyemez. Karakterleri Python kod noktası olarak sayar, bu yüzden önce ayrışık aksanlı metni normalleştirin (NFC).

→ [Ücretsiz yapay zeka araçları iş akışı](@guide:free-workflow) · [Yapay zeka toplantı notları](@guide:ai-meeting-notes) · [En iyi ücretsiz yapay zeka araçları](@guide:best-free-ai-tools)

## Sık sorulan sorular

### Videomu yüklemeden altyazı yapabilir miyim?

Evet. İki araçta da kayıt cihazınızda işlenir. Yalnızca model ve çalışma zamanı dosyaları indirilir.

### Altyazılar görüntüye gömülüyor mu?

Hayır. Ayrı bir dosya alırsınız. Altyazı Stüdyosu altyazıyı videoya gömemez; gerekiyorsa dosyayı bir video düzenleyiciye aktarın.

### SRT mi VTT mi?

Hedefin istediğini kullanın. YouTube ikisini de kabul eder. HTML `track` öğesini kullanan web sayfaları WebVTT kullanır.

### Altyazıları çevirebilir mi?

Bu araçlar konuşulan dili yazıya döker; çeviriye değil, döküme ayarlıdır. Metni ayrıca çevirin, zamanları koruyun ve dili bilen birine okutun.

### Ne kadar sürer?

Kaydın uzunluğuna, modele ve cihazınıza bağlıdır. Bir rakam vermiyoruz; önce bir dakikalık bir klip deneyin.
