---
id: schedule-scripts
title: Bir betiği ücretsiz zamanlayarak çalıştırma: işletim kılavuzu
seo_title: Betiği Ücretsiz Zamanlayarak Çalıştırma Kılavuzu
description: Betiğinizi cron, launchd, Görev Zamanlayıcı veya GitHub Actions ile zamanlayın, günlük ve canlılık işareti ekleyin, iş sessizce durunca kılavuzu izleyin.
order: 232
category: workflows
tags: cron görevi|görev zamanlayıcı|betik yazma
tagkeys: cron|task-scheduling|scripting
flow: Elle çalıştırın>Günlük ve kilitle sarın>Zamanlayıcı seçin>Hemen test edin>Canlılık işaretini izleyin
glance: Maliyet=Kendi bilgisayarınızda ücretsiz|Ana risk=Sessiz başarısızlık|İlk kontrol=Makine uyanık mıydı
anchors: betiği zamanlayarak çalıştırma|yeni başlayanlar için cron görevi|Python betiği zamanlama|launchd ve cron farkı
sources: crontab(5) manual page|https://man7.org/linux/man-pages/man5/crontab.5.html;;Apple: scheduling timed jobs (archived)|https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html;;GitHub Docs: schedule event|https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule;;GitHub Docs: Actions billing|https://docs.github.com/en/billing/concepts/product-billing/github-actions
related: automation, api-key-safety, ai-crawlers, rate-limit-429, git-for-ai-coding
level: Başlangıç
value: Kilit, günlük ve bayatlık denetimi olan, çalıştırılabilir bir standart kütüphane sarmalayıcısı ve çalışmayan işler için belirti belirti ilerleyen bir kılavuz.
format: incident-runbook
opening: question
date: 2027-02-26
publish_at: 2027-02-26T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Sunucuya para ödemeden bir betiği her sabah nasıl çalıştırırsınız? Sisteminizde zaten bulunan zamanlayıcıyı kullanın: Linux'ta **cron**, Mac'te **launchd**, Windows'ta **Görev Zamanlayıcı** (Task Scheduler). Bilgisayarınız çoğu zaman kapalıysa, bakılacak ücretsiz alternatif zamanlanmış bir GitHub Actions iş akışıdır. Her durumda betiği tam yoluyla çağırın, günlük tutun ve son başarılı çalışmanın kaydını tutun; böylece durduğunda fark edersiniz.

Aşağıdaki Python sarmalayıcısını çalıştırdık. cron, launchd, Görev Zamanlayıcı ve GitHub Actions parçaları bağlantı verilen belgelere ve kılavuz sayfalarına uyar, ancak onları zamanlanmış iş olarak çalıştırmadık; bu yüzden her birini kendi sisteminizde test edin.

Bu sayfa bir işletim kılavuzudur (runbook). Önce işi, başarısızlık görünür olacak şekilde kurarsınız. Sonra bir şey ters gittiğinde belirtiden nedene doğru ilerlersiniz.

## İşin nerede çalışacağını seçin

| Seçenek | Uygun olduğu durum | Ana sorun |
| --- | --- | --- |
| cron | Sürekli açık kalan Linux makineler | Uykudayken kaçırılan çalışmalar atlanır |
| launchd | macOS | Özellik listesi (plist) dosyası daha uzun |
| Görev Zamanlayıcı | Windows | Hesap ve oturum açma ayarları önemlidir |
| GitHub Actions | Yerel dosya gerektirmeyen işler | Çalışmalar gecikebilir veya düşebilir |

İş dizüstü bilgisayarınızdaki dosyaları okuyorsa dizüstünde kalsın. Yalnızca herkese açık web servislerini çağırıyorsa barındırılan bir çalıştırıcı işe yarayabilir. Uygulamaları kodsuz bağlayan akışlar için, betik yazmadan önce [yapay zeka otomasyonunun nasıl çalıştığını](@guide:automation) okuyun. [İlk otomasyon planlayıcısı](@res:automation) tetikleyiciyi, adımları ve başarısızlık planını yazmanıza yardım eder.

## Zamanlamadan önce: işi gözetimsiz çalışmaya hazırlayın

Zamanlayıcı betiğinizi kimse bakmazken başlatır. Önce şunları kontrol edin:

- Yollarını kendi konumundan oluşturduğu için herhangi bir klasörden çalışır.
- Asla klavye girdisi beklemez.
- Başarısız olduğunda sıfırdan farklı bir kodla çıkar.
- Aynı gün iki kez çalışırsa zarar vermez.
- Sırları komut satırından değil, korunan bir yerden okur. Bkz. [API anahtarları güvenle nasıl saklanır](@guide:api-key-safety).

Aşağıdaki sarmalayıcı insanların atlamaya eğilimli olduğu kısımları halleder. İki kopya üst üste binemesin diye bir kilit alır. Dosya sonsuza kadar büyümesin diye döndürmeli (rotation) günlük yazar. Son başarılı çalışmayı kaydeder ve bu kayıt çok eskidiğinde size söyleyebilir. `job.py` olarak kaydedin ve `python3 job.py` çalıştırın. Yalnızca standart kütüphaneyi kullanır ve ağ gerektirmez.

```python
import logging
import os
import tempfile
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path


def make_logger(folder):
    log = logging.getLogger(str(folder))
    log.setLevel(logging.INFO)
    handler = RotatingFileHandler(folder / "job.log", maxBytes=200_000, backupCount=3, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    log.addHandler(handler)
    return log


def run_job(task, folder, stale_lock_after=3600):
    """Return 0 on success, 1 on failure, 2 if another copy is running."""
    folder = Path(folder)
    log = make_logger(folder)
    lock = folder / "job.lock"
    if lock.exists() and time.time() - lock.stat().st_mtime > stale_lock_after:
        log.warning("removing old lock")
        lock.unlink(missing_ok=True)
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        log.warning("skipped: another run holds the lock")
        return 2
    try:
        log.info("start")
        log.info("done: %s", task())
        (folder / "last_success").write_text(str(time.time()))
        return 0
    except Exception:
        log.exception("failed")
        return 1
    finally:
        lock.unlink(missing_ok=True)
        for handler in list(log.handlers):
            handler.close()
            log.removeHandler(handler)


def is_stale(folder, max_age_hours, now=None):
    mark = Path(folder) / "last_success"
    try:
        last = float(mark.read_text())
    except (OSError, ValueError):
        return True
    now = time.time() if now is None else now
    return now - last > max_age_hours * 3600


def broken_task():
    raise RuntimeError("source file is missing")


with tempfile.TemporaryDirectory() as demo:
    print("before first run, stale:", is_stale(demo, 26))
    print("good run exit:", run_job(lambda: "3 files checked", demo))
    print("after success, stale:", is_stale(demo, 26))
    print("two days later, stale:", is_stale(demo, 26, now=time.time() + 48 * 3600))
    print("bad run exit:", run_job(broken_task, demo))
    (Path(demo) / "job.lock").write_text("")
    code = run_job(lambda: "never called", demo)
    print("overlap exit:", code)
    assert code == 2
    assert "source file is missing" in (Path(demo) / "job.log").read_text(encoding="utf-8")
```

Şunu yazdırır:

```text
before first run, stale: True
good run exit: 0
after success, stale: False
two days later, stale: True
bad run exit: 1
overlap exit: 2
```

Gerçek kullanımda demo bloğunu kendi görevinizle değiştirin. `Path(__file__).resolve().parent` gibi sabit bir klasör kullanın ve `raise SystemExit(run_job(my_task, folder))` ile bitirin. Günlük bir iş 26 saatlik sınırla kontrol edilebilir; bu biraz pay bırakır. [RotatingFileHandler belgeleri](https://docs.python.org/3/library/logging.handlers.html) iki boyut ayarını açıklar.

## Linux'ta cron kurun

Tablonuzu `crontab -e` ile açın. Her satırda beş zaman alanı ve ardından komut bulunur: dakika, saat, ayın günü, ay, haftanın günü. Bu satır her gün 06:17'de çalışır:

```text
17 6 * * * /usr/bin/python3 /home/you/jobs/job.py >> /home/you/jobs/cron.log 2>&1
```

[crontab kılavuzu](https://man7.org/linux/man-pages/man5/crontab.5.html) bilmeye değer tuzakları sıralar. Komuttaki kaçışsız bir `%` satır sonuna dönüşür, bu yüzden `\%` yazın. Son satır bir satır sonuyla bitmelidir. Hem ayın gününü hem haftanın gününü kısıtlarsanız, ikisinden biri eşleştiğinde iş çalışır. Cron ayrıca `SHELL` değişkenini, yazdığınız kabuğa değil `/bin/sh` değerine ayarlar. Terminalinizdeki `PATH` değerine güvenmeyin: `which python3` ile bulduğunuz tam yolları kullanın.

## Mac'te launchd kurun

Apple'ın [zamanlanmış işlere dair arşivlenmiş kılavuzu](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) launchd'yi tercih eder ve cron'u kullanımdan kaldırılmış (deprecated) olarak niteler. Aşağıdakini kendi yollarınızla `~/Library/LaunchAgents/local.daily-job.plist` olarak kaydedin:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0">
<dict>
  <key>Label</key><string>local.daily-job</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/you/jobs/job.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key><integer>6</integer>
    <key>Minute</key><integer>17</integer>
  </dict>
  <key>StandardErrorPath</key><string>/Users/you/jobs/launchd.err</string>
</dict>
</plist>
```

`launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.daily-job.plist` ile yükleyin. `launchctl kickstart gui/$(id -u)/local.daily-job` ile hemen başlatın. `launchctl print` ve aynı hedefle inceleyin. Bu hedefle `launchctl bootout` işi kaldırır.

macOS, bir arka plan işinin Masaüstü, Belgeler veya İndirilenler klasörlerinizi okumasını engelleyebilir; bu yüzden betiği ve dosyalarını `~/jobs` gibi başka bir yerde tutun.

macOS'taki `launchd.plist` kılavuzuna göre, uyku sırasında kaçırılan bir takvim işi Mac uyandığında başlar. `StartInterval` işi o tetiklenmeyi kaçırır. Mac kapalıyken ikisi de çalışmaz.

## Windows'ta Görev Zamanlayıcı kurun

Komut isteminden şu komutlar günlük bir görev oluşturur:

```text
schtasks /create /tn DailyJob /tr "C:\Python\python.exe C:\jobs\job.py" /sc daily /st 06:17
schtasks /run /tn DailyJob
schtasks /query /tn DailyJob /v
```

Python yolunu `where python` komutunun gösterdiğiyle değiştirin. İlk denemenizde yollarda boşluk olmasın; böylece iç içe tırnak sorunu yaşamazsınız. Microsoft Learn'deki `schtasks create` başvurusu, `schtasks`'ın dosya konumlarını ya da parolaları doğrulamadığını belirtir; yani bir görev oluşturulup yine de hiç çalışmayabilir. `/v` çıktısında **Logon Mode** alanını kontrol edin: `Interactive only` (`/it` bunu ayarlar), görevin yalnızca o kullanıcı oturum açmışken çalışacağı anlamına gelir. Dizüstünde ayrıca Task Scheduler uygulamasını açıp görevin **Conditions** (Koşullar) sekmesini (AC güç ayarı) ve **Settings** (Ayarlar) sekmesini (kaçırılan başlangıçtan sonra görevi çalıştırma) kontrol edin; yoksa pildeyken veya uykudayken bir çalışma hiç gerçekleşmeyebilir.

## Bilgisayarınız kapalıyken GitHub Actions kullanın

`.github/workflows/` içine bir iş akışı dosyası koyun:

```yaml
name: daily-job
on:
  schedule:
    - cron: "17 6 * * *"
  workflow_dispatch:
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: python3 job.py
```

[schedule olayı belgeleri](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule), bir saat dilimi ayarlamadıkça zamanların UTC olduğunu ve en kısa aralığın beş dakika olduğunu söyler. Zamanlanmış çalışmalar yalnızca varsayılan dalı kullanır. Yük altında, özellikle saat başlarında gecikebilirler ve bazıları düşebilir. Herkese açık bir depoda 60 gün etkinlik olmazsa zamanlama devre dışı bırakılır.

Maliyet konusunda [GitHub'ın faturalandırma sayfası](https://docs.github.com/en/billing/concepts/product-billing/github-actions), standart barındırılan çalıştırıcıların herkese açık depolar için ücretsiz olduğunu söyler. Ücretsiz plandaki özel depolar sınırlı bir aylık kota alır. Buna güvenmeden önce sayfayı kontrol edin. Bir çalışmanın yazdığı dosyaların sonraki çalışmada orada olmasını beklemeyin; sonuçları kalıcı bir yere kaydedin. Depolara yeni misiniz? [Git temelleriyle](@guide:git-for-ai-coding) başlayın.

## Kılavuz: iş çalışmadı

Bu sırayla ilerleyin ve ilk yanıtta durun.

1. Zamanlayıcının kullandığı komutun aynısıyla **elle çalıştırın**. Burada başarısız oluyorsa sorun betiktedir.
2. **Günlüğe bakın.** Hiç yeni satır yoksa betik hiç başlamamıştır. "skipped" satırı kilidin tutulduğu anlamına gelir. "failed" satırı hatayla birlikte gelir. Ne "done" ne "failed" olan bir "start", işin hâlâ çalıştığı, takıldığı veya sonlandırıldığı anlamına gelir.
3. **Makineyi kontrol edin.** O saatte açık ve uyanık mıydı?
4. **Zamanlamayı kontrol edin.** Saat dilimini ve beş alanı doğrulayın.
5. **Ortamı kontrol edin.** Tam yolları, çalışma klasörünü, kullanıcı hesabını ve izinleri karşılaştırın.
6. Zamanlayıcının kendi çalıştırma komutuyla **şimdi tetikleyin**, sonra günlüğü yeniden okuyun.

## Kılavuz: çalıştı ama yanlış şey yaptı

| Belirti | Olası neden | İlk adım |
| --- | --- | --- |
| "command not found" | Zamanlayıcıda kısa `PATH` | Tam yollar kullanın |
| "file not found" | Farklı çalışma klasörü | Yolları `__file__` üzerinden oluşturun |
| Sürekli "skipped" | Sonlandırılan bir çalışmadan kalan kilit | Hiçbir şeyin çalışmadığını doğrulayıp kilidi silin |
| Yalnızca elle çalışıyor | Eksik değişkenler veya izinler | Kullanıcıyı ve değişken adlarını günlüğe yazın, değerleri asla |
| Web çağrıları toplu halde başarısız | Hız sınırı | [Backoff ile yeniden deneme](@guide:rate-limit-429) ekleyin |
| Yinelenen çıktı | Aynı iş iki zamanlayıcıda | Birini kaldırın |

Her düzeltmeden sonra bir çalışma tetikleyin ve günlüğü okuyun. Neyin bozulduğunu ve neyi değiştirdiğinizi tek satırla not edin.

## Derine inin

Canlılık işareti (heartbeat) dosyası ancak biri onu okursa işe yarar. İkinci, daha basit bir zamanlanmış iş `is_stale` çağırıp size haber verebilir. İkisi de aynı bilgisayardaysa, bilgisayar durduğunda ikisi de durur. Önemli her şey için denetimi farklı bir makineye veya servise koyun.

Buradaki kilit bilinçli olarak basittir. Bir saatten eski kilidi terk edilmiş sayar; işiniz daha uzun sürebiliyorsa bu sınırı yükseltin. İki süreç eski bir kilidi kaldırmak için yarışabilir de. Üst üste binme veriye zarar verecekse bunun yerine veritabanı işlemi (transaction) veya işletim sistemi kilidi kullanın.

Yaz saati değişiklikleri bir yerel saatin iki kez yaşanmasına veya hiç yaşanmamasına yol açabilir. Geçiş saatlerinden uzak zamanlamak ya da UTC kullanmak bu sorunu ortadan kaldırır.

## Temel çıkarımlar

- Önce betiği zamanlayıcının komutunun aynısıyla elle çalıştırın.
- Başlangıcı, sonucu ve son başarıyı günlüğe yazın.
- Makinenin uykuda olabileceğini varsayın ve kaçırılan bir çalışmanın önemli olup olmadığına karar verin.
- Yapay zekanın yazdığı bir betiği gözetimsiz bırakmadan önce şu [kod inceleme rutiniyle](@guide:review-ai-code) gözden geçirin.

→ [API Nedir? Yapay Zeka Aracı Kullananlar İçin Sade Rehber](@guide:what-is-api)

## Sık sorulan sorular

### Bilgisayarım uykudayken cron görevi çalışır mı?

Apple'ın kılavuzuna göre düz cron onu atlar ve bir sonraki zamanlanmış saati bekler. macOS'ta launchd takvim işi uyandıktan sonra çalışır. Makine kapalıyken ikisi de çalışmaz.

### Mac'te cron mu launchd mi daha iyi?

Apple launchd'yi önerir. Cron hızlı bir kişisel deneme için hâlâ uygundur, ancak launchd takvim işlerinde uykuyu daha iyi yönetir.

### Sunucu olmadan bir Python betiğini ücretsiz zamanlayabilir miyim?

Evet. Kendi bilgisayarınızın zamanlayıcısını ya da yukarıda anlatılan sınırlar içinde zamanlanmış bir GitHub Actions iş akışını kullanın.

### Zamanlanmış bir işin sessizce durduğunu nasıl anlarım?

Her başarının zamanını kaydedin ve yaşını başka bir yerden kontrol edin. Hata bildirimi gelmeyen boş bir gelen kutusu, işin çalıştığını kanıtlamaz.
