---
id: denoise-audio
title: Ses Kaydındaki Arka Plan Gürültüsü Ücretsiz Nasıl Azaltılır
seo_title: Kayıttan Arka Plan Gürültüsünü Ücretsiz Silme
description: Audacity veya FFmpeg ile tıslama, uğultu ve oda gürültüsünü ücretsiz azaltın, neyin değiştiğini ölçün ve hangi gürültülerin temiz silinemeyeceğini öğrenin.
order: 217
category: workflows
tags: gürültü azaltma|ses|FFmpeg
tagkeys: noise-reduction|audio|ffmpeg
flow: Özgünü saklayın>Gürültüyü tanıyın>Örnek alın>Nazikçe azaltın>Dinleyin>Dışa aktarın
glance: Maliyet=ücretsiz|Araçlar=Audacity veya FFmpeg|Dikkat=sulu, boş tınlayan ses
anchors: ses kaydından arka plan gürültüsü silme|ücretsiz gürültü azaltma|ffmpeg afftdn|audacity gürültü profili
sources: FFmpeg filters: afftdn, arnndn, anlmdn, highpass|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Noise Reduction|https://manual.audacityteam.org/man/noise_reduction.html;;MDN: noiseSuppression constraint|https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression
related: audio-loudness, srt-subtitles, sharpen-photo, ai-meeting-notes, free-ai-video-tools, compress-video
level: Başlangıç
value: Bir belirti tablosu, gürültü tabanı ayarının neden önemli olduğunu gösteren ölçülmüş bir afftdn çalıştırması ve standart kitaplıkla yazılmış bir gürültü tabanı ölçer.
format: troubleshooting
opening: definition-contrast
date: 2027-02-08
publish_at: 2027-02-08T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Gürültü azaltma, istediğiniz sesin **arkasında** duran istenmeyen sesi kısar; bozulmuş, kırpılmış (clipping) ya da mikrofondan uzak bir sesi onarmakla aynı şey değildir. Sabit gürültüyü ücretsiz gidermek için: Audacity'de yalnızca gürültü içeren bir bölüm seçip profilini alın, sonra Noise Reduction etkisini tüm parçaya uygulayın; ya da FFmpeg'in `afftdn` filtresini çalıştırın. Nazik başlayın, dinleyin ve özgün dosyayı saklayın.

## Önce gürültüyü adlandırın

| Duyduğunuz | Tür | Denenecek | Gerçekçi sonuç |
| --- | --- | --- | --- |
| Sürekli tıslama ya da fan | Sabit, geniş bantlı | Audacity Noise Reduction veya `afftdn` | Çoğu zaman belirgin biçimde iyileşir |
| Alçak gümbürtü, stand üzerinden masa darbeleri | Alçak frekans | Yüksek geçiren filtre | Sesin altındaki gümbürtüde işe yarar |
| Şebeke uğultusu ya da ıslık | Dar tonlar | Önce çentik (notch) filtresi | Harmoniklere bağlı |
| Trafik, kalabalık, klavye, tıkırtılar | Değişken | Elle düzenleyin ya da yeniden kaydedin | Profil yöntemleriyle zayıf |
| Yankılanan oda | Reverberasyon | Yaklaşın, odayı yumuşatın | Araç gürültü azaltma değil |
| Çatırtılı bozulma | Kırpılma | Giriş seviyesini düşürüp yeniden kaydedin | Gürültü sorunu değil |

[Audacity kılavuzu](https://manual.audacityteam.org/man/noise_reduction.html), etkisinin tıkırtı, patlama ya da trafik ve izleyici gibi düzensiz gürültüler için uygun olmadığını söyler. Ayrıca gürültü yüksek veya değişken olduğunda, ya da konuşma gürültüden çok daha yüksek olmadığında sonuçların hayal kırıklığı yaratabileceği konusunda uyarır.

## 1. yol: Audacity

Kılavuza göre (bu rehber için Audacity'yi çalıştırmadık):

1. Kaydınızın bir kopyasını açın.
2. **Yalnızca gürültü** içeren bir bölüm seçin; örneğin konuşmaya başlamadan önceki duraklama. Kılavuz en az 2048 örnek ister; uzunu daha iyidir.
3. **Effect > Noise Removal and Repair > Noise Reduction** menüsünü açıp **Get Noise Profile** düğmesine basın.
4. Temizlenecek sesi seçip etkiyi yeniden açın.
5. Ayarlayın, **Preview** ile dinleyin, sonra uygulayın.
6. Yeni bir dosya olarak dışa aktarın.

Kılavuz üç denetim listeler: dB cinsinden gürültü azaltma, hassasiyet ve frekans yumuşatma. Kabul edilebilir sonuç veren en düşük değerleri önerir. **Residue** seçeneği, çıkarılacak olanı dinletir. İçinde sözcük duyuyorsanız sesten de kesiyorsunuz demektir.

## 2. yol: FFmpeg

Bir kayıt ya da video dosyası için:

```bash
ffmpeg -i in.mp4 -c:v copy -af "highpass=f=80,afftdn=nr=12:nf=-40" -c:a aac -b:a 192k -ar 48000 out.mp4
```

`-c:v copy` görüntüye dokunmaz, çünkü [akış kopyalama](https://ffmpeg.org/ffmpeg.html) onu ne çözer ne kodlar. Ses dosyası için `ffmpeg -i in.wav -af "afftdn=nr=12:nf=-40" out.wav` kullanın.

[Filtre belgeleri](https://ffmpeg.org/ffmpeg-filters.html) `afftdn` için şunları verir:

- `nr`: dB cinsinden azaltma miktarı, varsayılan 12, 0,01 ile 97 arası.
- `nf`: tahmini gürültü tabanı, varsayılan -50, -80 ile -20 arası.
- `tn`: değişen gürültü tabanını izleme, varsayılan olarak kapalı.
- `om`: çıktı modu; `om=n` yalnızca çıkarılan gürültüyü verir, dinleyerek kontrol için yararlıdır.

`highpass` filtresi bir kesim frekansının altını atar. Belgelenen varsayılanı 3.000 Hz'dir ve konuşmayı mahveder, bu yüzden `f` değerini her zaman kendiniz belirleyin. Buradaki 80 Hz temkinli başlangıç değerimizdir; kalın sesleri dinleyerek kontrol edin.

FFmpeg'de ayrıca geniş bantlı gürültü için yerel olmayan ortalamalar kullanan `anlmdn` ve sinir ağlı bir konuşma temizleyici olan `arnndn` vardır. `arnndn`, sizin sağlamanız gereken bir model dosyası ister; yalnızca güvendiğiniz bir kaynaktan olanı kullanın. İkisini de test etmedik.

## Çalıştırdığımızda ne oldu

FFmpeg 8.1.2 ile yapay bir dosya oluşturduk: iki saniye yalnız beyaz gürültü, ardından aynı gürültüyle 300 Hz bir ton. Ton, sesin yerini tutar; konuşma değildir. Aşağıdakini boş bir klasöre `n.sh` olarak kaydedip `bash n.sh` ile çalıştırın.

```bash
ffmpeg -y -v error -f lavfi -i sine=frequency=300:sample_rate=48000:duration=8 -f lavfi -i anoisesrc=color=white:amplitude=0.02:seed=7:sample_rate=48000:duration=8 -filter_complex "[0]volume=0:enable='lt(t,2)'[s];[s][1]amix=inputs=2:normalize=0" -c:a pcm_s16le noisy.wav
rms() { ffmpeg -hide_banner -i "$1" -af "atrim=$2:$3,astats=measure_perchannel=none:measure_overall=RMS_level" -f null - 2>&1 | grep -o 'RMS level dB: .*' | awk '{print $4}'; }
for f in highpass=f=80 afftdn=nr=12 afftdn=nr=12:nf=-40 afftdn=nr=24:nf=-40; do
  ffmpeg -y -v error -i noisy.wav -af "$f" -c:a pcm_s16le out.wav
  echo "$f noise=$(rms out.wav 0.5 1.5) tone=$(rms out.wav 4 6)"
done
echo "before noise=$(rms noisy.wav 0.5 1.5) tone=$(rms noisy.wav 4 6)"
```

Bizim çalıştırmamız şunu yazdırdı:

```text
highpass=f=80 noise=-38.767793 tone=-21.026134
afftdn=nr=12 noise=-39.819677 tone=-21.019050
afftdn=nr=12:nf=-40 noise=-47.397804 tone=-21.064975
afftdn=nr=24:nf=-40 noise=-50.580902 tone=-21.069955
before noise=-38.740530 tone=-21.002609
```

Değerler dBFS cinsinden RMS seviyeleridir; daha negatif, daha sessiz demektir.

| Ayar | Yalnız gürültü bölümü ne kadar sessizleşti | Ton bölümü ne kadar değişti |
| --- | --- | --- |
| 80 Hz yüksek geçiren | neredeyse hiç | neredeyse hiç |
| `afftdn`, varsayılan taban | yaklaşık 1 dB | neredeyse hiç |
| `nf=-40`, `nr=12` | yaklaşık 9 dB | 0,1 dB'den az |
| `nf=-40`, `nr=24` | yaklaşık 12 dB | 0,1 dB'den az |

Ders şu: -50 varsayılan tabanıyla filtre çok az iş yaptı, çünkü gürültümüz -39 civarındaydı. Tabanın nerede olduğunu söylemek her şeyden önemliydi. Ayrıca `nr` değerini ikiye katlamak faydayı ikiye katlamadı. Saf bir tonu korumak insan sesine göre çok daha kolaydır; bu yüzden sonuç, konuşmanın ne kadar doğal duyulacağı hakkında hiçbir şey söylemez.

## Kendi gürültü tabanınızı ölçün

Standart kitaplıkla yazılmış bu betik, 16 bit bir WAV dosyasının en sessiz ve en yüksek yarım saniyesini bulur ve başlangıç için bir `nf` önerir.

```python
import array, math, random, wave

def read_mono(path):
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2:
            raise ValueError("need 16-bit PCM WAV")
        n, rate = w.getnchannels(), w.getframerate()
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [v / 32768 for v in data[::n]], rate   # first channel only

def db(block):
    power = sum(v * v for v in block) / len(block)
    return 10 * math.log10(power) if power else -120.0

def report(samples, rate, window=0.5):
    """Quietest and loudest window levels in dBFS."""
    size = int(rate * window)
    levels = sorted(db(samples[i:i + size])
                    for i in range(0, len(samples) - size + 1, size))
    if not levels:
        raise ValueError("recording shorter than one window")
    return levels[0], levels[-1]

def suggest_nf(floor):
    """Starting noise_floor for afftdn, kept inside its -80..-20 range."""
    return max(-80, min(-20, round(floor)))

if __name__ == "__main__":
    random.seed(1)
    rate = 8000
    hiss = [random.gauss(0, 0.01) for _ in range(rate * 4)]
    voice = [0.2 * math.sin(2 * math.pi * 300 * i / rate) if i >= rate * 2 else 0.0
             for i in range(rate * 4)]
    mix = [a + b for a, b in zip(hiss, voice)]
    floor, loud = report(mix, rate)
    print(f"floor {floor:.1f} dBFS, loudest {loud:.1f} dBFS, "
          f"gap {loud - floor:.1f} dB, try nf={suggest_nf(floor)}")

    assert abs(floor - (-40)) < 0.5
    assert abs(loud - (-17)) < 0.5
    assert suggest_nf(-100) == -80 and suggest_nf(-3) == -20
    assert db([0.0] * 10) == -120.0
```

`python3 floor.py` komutunu çalıştırın. Kendi test sinyalini üretir ve şunu yazdırdı:

```text
floor -40.1 dBFS, loudest -17.0 dBFS, gap 23.2 dB, try nf=-40
```

Kendi kaydınız için `ffmpeg -i in.mp4 -vn -ac 1 -c:a pcm_s16le a.wav` ile dönüştürün, sonra şunu çalıştırın:

```bash
python3 -c "from floor import *; f, l = report(*read_mono('a.wav')); print(f, l, suggest_nf(f))"
```

Betik, dosyanızda en az yarım saniyelik konuşmasız bölüm olduğunu varsayar. Yoksa "taban" aslında kısık konuşmadır ve öneri fazla yüksek çıkar. Dijital sessizlik içeren bir dosya gerçekçi olmayan düşük bir taban bildirir. Sayıyı ilk tahmin olarak görün.

## Eleştirmen gibi dinleyin

Kulaklık kullanın ve aynı on saniyeyi öncesi ve sonrasıyla karşılaştırın. Fazla ileri gittiğinizin işaretleri:

- ses sulu ya da metalik duyulur;
- sözcük sonları veya yumuşak ünsüzler kaybolur;
- arka plan sözcükler arasında yükselip alçalır;
- sessizlik o kadar ölüdür ki kesmeler belli olur.

Bunları duyarsanız azaltmayı düşürün. Biraz sabit tıslama, hasar görmüş bir sesten genellikle daha kolay dinlenir. Bu bizim editoryal tercihimizdir.

## Bir dahaki sefere önleyin

Mikrofonu ağza yaklaştırın, güvenliyse fanları kapatın, pencereleri kapatın, yumuşak eşyalar ekleyin ve başlangıçta birkaç saniye oda sesi kaydedin. [Ekran Kaydedici](/tr/apps/screen-recorder/) aracımız, mikrofonla kayıt yaparken tarayıcıdan yankı engelleme ve gürültü bastırma ister. Bunlar birer istektir: [MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/noiseSuppression), düz bir `true` değerinin tercih olduğunu ve desteğin sınırlı olduğunu söyler. Elinizde zaten bulunan dosyaları temizlemez; tarayıcı araçlarımızın hiçbiri bunu yapmaz.

## Gürültü azaltmanın iş sırasındaki yeri

Önce gürültüyü temizleyin, sonra seviyeyi ayarlayın; çünkü kaydın sesini açmak gürültüsünü de açar. [Ses yüksekliğini normalize etme](@guide:audio-loudness) rehberine bakın. Ardından [altyazı yapın](@guide:srt-subtitles) ve en son [videoyu sıkıştırın](@guide:compress-video). Görüşmeler için [yapay zeka toplantı notları](@guide:ai-meeting-notes); daha geniş araç seti için [ücretsiz yapay zeka video araçları](@guide:free-ai-video-tools) ve [ücretsiz iş akışı kontrol listesi](@res:free-workflow). [Video denetleme aracı](/tr/apps/video-checker/) sonucun ses yüksekliğini ölçebilir, ama gürültüyü ölçmez.

## Derine inin

**Gürültü örneği neden işe yarar.** Profil yöntemleri gürültünün frekanslar boyunca nasıl göründüğünü tahmin eder, sonra ona benzeyen kısımları kısar. Ses ile gürültü aynı frekansları paylaştığında birini kısmak ötekini etkiler.

**FFmpeg içinde örnek alma.** `afftdn`, girdiden profil öğrenmeyi başlatıp durdurmak için bir `sample_noise` komutuna sahiptir; belgeler bunu `asendcmd` ile gösterir. Burada kullanmadık.

**Stereo.** Her kanalın gürültüsü farklıysa ikisini de kontrol edin. Betik yalnızca ilkini okur.

## Sık sorulan sorular

### Gürültü tamamen silinebilir mi?

Genellikle korumak istediğiniz sese zarar vermeden değil. Rahatsız etmeyecek düzeyi hedefleyin.

### Yazıya dökmeden önce gürültü temizlemeli miyim?

İkisini de deneyip metni karşılaştırın. Yardımcı olup olmadığını ölçmedik.

### Sesin arkasındaki müziği çıkarabilir miyim?

Bu, kaynak ayrıştırmadır; buradaki yöntemlerden farklı bir iştir.

### Bu video kalitesini düşürür mü?

`-c:v copy` ile hayır. Ses yeniden kodlanır, bu yüzden özgün dosyanızı saklayın.

### Kayıtları çevrimiçi bir temizleyiciye yüklemek güvenli mi?

Onları kimin işlediğine ve neyi sakladığına bakın; kaydedilen kişilerin onayını alın. Yukarıdaki iki yol kendi bilgisayarınızda çalışır.
