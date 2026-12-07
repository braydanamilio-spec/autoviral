---
id: compress-video
title: Görünür Kalite Kaybı Olmadan Ücretsiz Video Sıkıştırma
seo_title: Kalite Kaybı Görünmeden Video Sıkıştırma
description: FFmpeg ile videoyu ücretsiz küçültün: kalite ayarı seçin, kısa bir örnek deneyin, gözle ve SSIM ile karşılaştırın, özgün dosyayı saklayın.
order: 216
category: workflows
tags: sıkıştırma|FFmpeg|video
tagkeys: compression|ffmpeg|video
flow: Özgünü saklayın>Örnek deneyin>Kaliteyi seçin>Kodlayın>Karşılaştırın>Paylaşın
glance: Maliyet=ücretsiz|Araç=libx264 içeren FFmpeg|Kural=kendi gözünüzle değerlendirin
anchors: kalite kaybı olmadan video sıkıştırma|ücretsiz video boyutu küçültme|ffmpeg crf|videoyu küçültme
sources: FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;FFmpeg codecs: libx264 options|https://ffmpeg.org/ffmpeg-codecs.html;;FFmpeg formats: mov/mp4 faststart|https://ffmpeg.org/ffmpeg-formats.html;;FFmpeg filters: libvmaf|https://ffmpeg.org/ffmpeg-filters.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, vertical-video, audio-loudness, denoise-audio
level: Başlangıç
value: Aynı CRF değerinde grenin dosya boyutunu ve SSIM'i nasıl değiştirdiğini gösteren yinelenebilir bir test ve boyut sınırına sığdırmak için standart kütüphaneyle yazılmış bir betik.
format: head-to-head
opening: command-or-code
date: 2027-02-04
publish_at: 2027-02-04T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

```bash
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4
```

Kısa yanıt şu: özgün dosyanızı saklayın, görüntüyü sabit kalite ayarıyla (CRF) yeniden kodlayın, sesi kopyalayın, ardından sonucu izleyin. CRF sayısı yükseldikçe dosya küçülür, kalite düşer. Kayıplı hiçbir yeniden kodlama matematiksel olarak kayıpsız değildir; dolayısıyla dürüst hedef, gerçekten izleyeceğiniz boyutta göremeyeceğiniz bir kayıptır. Buradaki 20 değeri bir test için başlangıç noktamızdır, evrensel bir yanıt değildir.

## Sıkıştırmadan önce: gerçekten gerekiyor mu?

Sıkıştırma her zaman bir şeyden ödün verir. Önce şunları kontrol edin:

- **Gerekmeyen kısımları kesin.** Baştaki uzun sessiz bölümü çıkarmak, geri kalanına dokunmadan yer kazandırır.
- **Çözünürlüğe bakın.** [Video denetleme aracı](/tr/apps/video-checker/), dosyayı yüklemeden çözünürlüğü ve süreyi tarayıcınızda gösterir.
- **Hedefin ne kabul ettiğini sorun.** Bir platform yüklemenizi zaten yeniden kodlayabilir; ona çok küçük bir dosya göndermek iki tur kayıp anlamına gelebilir.
- **Yalnızca kapsayıcıyı mı değiştiriyorsunuz?** Akış kopyalamayı (stream copy) kullanın. [FFmpeg belgeleri](https://ffmpeg.org/ffmpeg.html), paketlerin çözülmeden ve kodlanmadan kopyalandığını söyler; yani kalite kaybı olmaz, boyuttan da neredeyse hiç kazanç olmaz.

```bash
ffmpeg -i in.mov -c copy out.mp4
```

Hedef kapsayıcı dosyanızdaki codec'i barındıramıyorsa bu komut başarısız olur. Kendi tarayıcı araçlarımız arasında video sıkıştırıcı yok: [görsel sıkıştırma aracı](/tr/apps/image-compressor/) yalnızca resimler içindir. Video için bu rehber, bilgisayarda FFmpeg kullanır.

## Dosyayı küçültmenin üç yolu

| Yaklaşım | Neyi denetlersiniz | Ne zaman iyi | Zayıf yanı |
| --- | --- | --- | --- |
| Sabit kalite (CRF) | Kalite düzeyi | Görüntünün düzgün olmasını istiyorsanız | Son boyut önceden bilinmez |
| Hedef bit hızı | Yaklaşık boyut | Kesin bir yükleme sınırı varsa | Zor sahneler daha kötü görünebilir |
| Daha düşük çözünürlük | Piksel sayısı | İzleyiciler küçük ekran kullanıyorsa | İnce ayrıntı ve küçük yazı zarar görür |

[FFmpeg codec belgeleri](https://ffmpeg.org/ffmpeg-codecs.html), `crf` seçeneğini sabit kalite modunda kaliteyi belirleyen ayar, `preset` ve `tune` seçeneklerini ise kodlama ön ayarını ve ince ayarı belirleyen seçenekler olarak anlatır. Daha yavaş bir ön ayar, sıkıştırmak için daha fazla işlem süresi harcar. Sizin görüntünüzde ne kadar kazandıracağını varsaymayın: aynı örnek üzerinde iki ön ayar deneyin.

## Komut, seçenek seçenek

- `-c:v libx264`, yaygın biçimde desteklenen H.264 ile kodlar. [YouTube'un yükleme sayfası](https://support.google.com/youtube/answer/1722171), MP4 içinde 4:2:0 renk örneklemeli H.264'ü ve kayıttakiyle aynı kare hızını önerir.
- `-crf 20` kalite düğmesidir.
- `-preset slow` zamandan verip verimlilik alır.
- `-pix_fmt yuv420p` 4:2:0 video üretir.
- `-c:a copy` sesi olduğu gibi bırakır. MP4 ses codec'inizi barındıramıyorsa `-c:a aac -b:a 192k` kullanın.
- `-movflags +faststart`, [biçim belgelerinde](https://ffmpeg.org/ffmpeg-formats.html) anlatıldığı gibi, kodlamadan sonra dizini dosyanın başına taşır. YouTube sayfası da bunu ister.

Kare hızını bilerek değiştirmek istemiyorsanız `-r` eklemeyin.

## Önce kısa bir örnekte deneyin

Uzun bir videoyu kodlayıp kötü göründüğünü sonradan fark etmek zaman kaybıdır. En zorlu malzemeyi içeren 20 saniyelik bir parça kesin: hızlı hareket, karanlık alanlar, gren, yapraklar, konfeti ya da küçük yazı.

```bash
ffmpeg -ss 60 -t 20 -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a copy sample20.mp4
```

Birkaç değerle yineleyin; örneğin 18, 23 ve 28. Sonra tam ekranda, normal hızda, izleyicinizin kullandığı ekranda izleyin. Her birinde aynı karede duraklatın. Sonucunu özgününden ayırt edemediğiniz en yüksek sayıyı seçin.

## Çalıştırdığımızda ne oldu

FFmpeg 8.1.2 ile 4 saniyelik iki yapay 720p video ürettik: temiz bir test deseni ve aynı desene rastgele gren eklenmiş hali. Aşağıdakini boş bir klasöre `c.sh` olarak kaydedip `bash c.sh` ile çalıştırın. `clean.mp4`, `grainy.mp4` ve `out.mp4` dosyalarının üzerine yazar.

```bash
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -c:v libx264 -crf 10 -pix_fmt yuv420p clean.mp4
ffmpeg -y -v error -f lavfi -i testsrc2=size=1280x720:rate=30 -t 4 -vf noise=alls=8:allf=t:all_seed=1 -c:v libx264 -crf 10 -pix_fmt yuv420p grainy.mp4
for src in clean grainy; do
  echo "$src source $(wc -c < $src.mp4)"
  for crf in 18 23 28; do
    ffmpeg -y -v error -i $src.mp4 -c:v libx264 -preset medium -crf $crf -pix_fmt yuv420p out.mp4
    ssim=$(ffmpeg -hide_banner -i out.mp4 -i $src.mp4 -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*')
    echo "$src crf=$crf bytes=$(wc -c < out.mp4) $ssim"
  done
done
```

Bizim çalıştırmamız şunu yazdırdı:

```text
clean source  3833059
clean crf=18 bytes= 2425385 All:0.998361
clean crf=23 bytes= 1568226 All:0.995498
clean crf=28 bytes=  762342 All:0.986832
grainy source  55343269
grainy crf=18 bytes= 24285740 All:0.937554
grainy crf=23 bytes= 3177509 All:0.796510
grainy crf=28 bytes=  831083 All:0.784016
```

Boyutlar bayt cinsindendir. SSIM çıktıyı kaynağıyla karşılaştırır; 1, bu ölçüte göre özdeş demektir. Başka bir derlemede ya da makinede sayılarınız farklı olabilir.

Buradan üç şey çıkar. Birincisi, aynı CRF çok farklı boyutlar verdi: 18 değerinde grenli dosya temiz olanın yaklaşık on katıydı. İkincisi, grenli dosya 18 ile 23 arasında keskin biçimde küçüldü ve SSIM'i de aynı adımda çok düştü: atılanların büyük kısmı grendi. Üçüncüsü, bu, yapay gürültü eklenmiş yapay bir görüntü. Davranışı gösterir, sizin alacağınız sayıları değil.

SSIM bir eleme sayısıdır, hüküm değil. İzleyicilerinizin neyi önemsediğini bilmez. FFmpeg'de, derlemeniz içeriyorsa, VMAF ölçüsü için bir [libvmaf filtresi](https://ffmpeg.org/ffmpeg-filters.html) de vardır; burada kullanmadık.

## Kesin bir boyut sınırı olduğunda

Bir form ya da sohbet belirli boyutun üzerini reddediyorsa geriye doğru hesaplayın: boyut bölü süre, toplam bit hızını verir. Sesi çıkarın; kalan videonundur. Bu betik yalnızca standart kütüphaneyi kullanır.

```python
def video_kbps(target_mb, seconds, audio_kbps=128, margin=0.03):
    """Video bitrate (kbit/s) that fits target_mb (1 MB = 1,000,000 bytes)."""
    if seconds <= 0:
        raise ValueError("duration must be positive")
    total = target_mb * 8000 * (1 - margin) / seconds
    video = total - audio_kbps
    if video <= 0:
        raise ValueError("audio alone does not fit")
    return int(video)

def size_mb(video, audio, seconds):
    return (video + audio) * seconds / 8000

def bits_per_pixel(kbps, width, height, fps):
    return kbps * 1000 / (width * height * fps)

if __name__ == "__main__":
    for minutes in (1, 5, 20):
        v = video_kbps(100, minutes * 60)
        bpp = bits_per_pixel(v, 1920, 1080, 30)
        print(f"{minutes:>2} min in 100 MB: video {v} kbit/s, "
              f"{bpp:.3f} bits per pixel at 1080p30")

    assert video_kbps(100, 60) == 12805
    assert size_mb(video_kbps(100, 300), 128, 300) <= 100
    assert abs(size_mb(8000, 0, 10) - 10) < 1e-9
    try:
        video_kbps(1, 3600)
    except ValueError:
        pass
    else:
        raise AssertionError("should not fit")
```

`python3 budget.py` komutunu çalıştırın. Bizim çıktımız:

```text
 1 min in 100 MB: video 12805 kbit/s, 0.206 bits per pixel at 1080p30
 5 min in 100 MB: video 2458 kbit/s, 0.040 bits per pixel at 1080p30
20 min in 100 MB: video 518 kbit/s, 0.008 bits per pixel at 1080p30
```

100 MB yalnızca bir örnektir; gerçek sınırı kullanın ve megabaytı 1.000.000 mu yoksa 1.048.576 bayt mı saydığına bakın. Betik, kapsayıcı ek yükü için %3 pay bırakır; bu bizim varsayımımızdır. Piksel başına bit düştükçe görünür bozulma bekleyin ve daha düşük bir çözünürlük düşünün.

Ardından 2458 yerine kendi rakamınızı yazarak iki geçişte kodlayın (macOS ve Linux sözdizimi; Windows'ta `/dev/null` yerine `NUL` yazın):

```bash
ffmpeg -y -i in.mp4 -c:v libx264 -b:v 2458k -pass 1 -pix_fmt yuv420p -an -f null /dev/null
ffmpeg -i in.mp4 -c:v libx264 -b:v 2458k -pass 2 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4
```

Sonrasında gerçek boyutu kontrol edin; kodlayıcı bir ortalamayı hedefler, bunu garanti etmez.

Çözünürlüğü de düşürmek için her iki geçişe `-vf "scale=-2:720"` ekleyin. `-2`, çift sayılı bir genişlikle en-boy oranını korur.

## Sık yapılan hatalar

- Zaten sıkıştırılmış bir dışa aktarımı tekrar tekrar sıkıştırmak. Özgün dosyaya dönün.
- Kaynak dosyanın üzerine yazmak.
- Bu komutları HDR görüntüde kontrol etmeden çalıştırmak. 8 bit video yazarlar ve HDR'den SDR'ye ton eşleme yapmazlar; renkler yanlış görünebilir. Önce bir örnek deneyin.
- İzleyiciler televizyon kullanırken telefon boyutundaki önizlemeye bakarak karar vermek.
- Kötü bir kaynağın bit hızını yükseltip ayrıntının geri gelmesini beklemek.
- Kurgudan önce sıkıştırmak. Önce kurgulayın, en son sıkıştırın.

Sorun sesteyse sıkıştırma onu çözmez. [Arka plan gürültüsünü azaltma](@guide:denoise-audio) ve [ses yüksekliğini normalize etme](@guide:audio-loudness) rehberlerine bakın. Kadraj için [yatay videoyu dikeye çevirme](@guide:vertical-video), altyazı için [SRT altyazı yapma](@guide:srt-subtitles). [Ücretsiz yapay zeka video araçları](@guide:free-ai-video-tools) rehberimiz, [YouTube üreticileri için yapay zeka](@guide:ai-for-youtube-creators) ve [ücretsiz iş akışı kontrol listesi](@res:free-workflow) sürecin geri kalanını kapsar.

## Derine inin

**Gren neden pahalıdır?** Video kodlayıcı, kareler içinde ve arasında benzer olanı yeniden kullanarak yer kazanır. Rastgele gren her karede farklıdır, bu yüzden yeniden kullanılacak pek az şey vardır. Kodlamadan önce gürültü temizlemek daha küçük dosya verir ama görüntüyü değiştirir; bu yaratıcı bir karardır.

**Adil karşılaştırma.** SSIM'i yalnızca çözünürlüğü ve kare hizalaması aynı olan dosyalarda çalıştırın. Çıktıyı küçülttüyseniz karşılaştırmadan önce yeniden büyütün ve bunu yaptığınızı belirtin.

**Daha yeni codec'ler.** FFmpeg'inizde H.265 ya da AV1 kodlayıcıları bulunabilir. Onların CRF sayıları H.264 sayılarıyla birbirinin yerine kullanılamaz; hedef cihazlarda oynatmayı doğrulamalısınız. Burada onları test etmedik.

**Testin sınırları.** Dört saniye, yapay içerik, tek ön ayar ve tek makine. Resmi bir izleme testi yapmadık.

## Sık sorulan sorular

### Video hiç kayıpsız sıkıştırılabilir mi?

Kayda değer bir kazançla nadiren. Akış kopyalama hiçbir şey kaybettirmez ama boyutu neredeyse hiç değiştirmez. Kayıplı yeniden kodlama yer kazandırır ve bir şeyler kaybettirir.

### Hangi CRF değerini kullanmalıyım?

Kendi örneğinizde size hâlâ aynı görünen en yüksek sayıyı. Görüntüler tek bir yanıt için fazla farklıdır.

### Dosyam neden büyüdü?

Kaynak büyük olasılıkla ayarınızın istediğinden zaten daha fazla sıkıştırılmıştı. Kaynağı kullanmaya devam edin ya da daha yüksek bir CRF deneyin.

### `-c:a copy` kaliteyi etkiler mi?

Hayır. Ses paketleri değiştirilmeden aktarılır.

### Ücretsiz bir çevrimiçi sıkıştırıcı uygun mu?

Olabilir, ama dosyanızı başkasına yüklersiniz. Önce gizlilik koşullarını okuyun. FFmpeg kendi bilgisayarınızda çalışır.
