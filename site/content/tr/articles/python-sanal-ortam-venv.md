---
id: python-venv
title: Yapay Zeka Betiklerini Çalıştırmak İçin Python Sanal Ortamı
description: Sistem Python'una dokunmadan yapay zeka betiklerini sanal ortamda çalıştırın: karar ağacı, tam komutlar ve çevrimdışı bir denetleyici.
order: 230
category: workflows
tags: Kodlama|yeni başlayanlar|Python
tagkeys: coding|beginners
flow: Karar verin>venv oluşturun>Etkinleştirin>Kurun>Listeyi kaydedin
glance: Oluşturma=python3 -m venv .venv|Kontrol=sys.prefix != sys.base_prefix|Bozulursa=silip yeniden oluşturun
anchors: Python sanal ortam|python venv|externally managed environment|pip install yapay zeka betiği
sources: Python: venv, creation of virtual environments|https://docs.python.org/3/library/venv.html;;Python Packaging User Guide: pip and virtual environments|https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/;;PyPA: Externally managed environments|https://packaging.python.org/en/latest/specifications/externally-managed-environments/;;pip: pip freeze|https://pip.pypa.io/en/stable/cli/pip_freeze/;;pipx documentation|https://pipx.pypa.io/stable/
related: api-key-safety, git-for-ai-coding, review-ai-code, rate-limit-429
level: Başlangıç
value: venv, pipx ya da hiçbiri için bir karar ağacı ve hangi yorumlayıcının yalıtıldığını kanıtlayan çalıştırılabilir, çevrimdışı bir betik.
format: decision-tree
opening: mistake
date: 2027-02-24
publish_at: 2027-02-24T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Sık yapılan hata, bir yapay zeka betiği için `pip install` komutunu doğrudan bilgisayarınızın zaten kullandığı Python üzerinde çalıştırmaktır. Çözüm: **her projeye kendi sanal ortamını verin**. Proje klasöründe `python3 -m venv .venv` ile oluşturun, `source .venv/bin/activate` ile etkinleştirin (Windows: `.venv\Scripts\activate`), sonra `python -m pip install` ile kurun. Bir şey bozulursa `.venv` klasörünü silip yeniden oluşturun.

Sanal ortam, kurulan paketler için kendine ait yeri olan bir klasördür. [Python venv belgeleri](https://docs.python.org/3/library/venv.html), varsayılan olarak temel kurulumun paketlerinden yalıtıldığını söyler. Böylece bir proje, diğer projelerin gördüklerini değiştirmeden kendi kitaplık sürümlerini kullanabilir.

Bu bir güvenlik sandbox'ı değildir. İçindeki bir betik yine de sizin izinlerinizle dosyalarınızı okuyabilir ve ağınızı kullanabilir. Çalıştırmadan önce [yapay zekanın yazdığı kodu inceleyin](@guide:review-ai-code).

## Neye ihtiyacınız olduğuna karar verin

Soruları sırayla izleyin ve ilk "evet"te durun.

```text
1. Her yerde kullanmak istediğiniz bir komut satırı uygulaması (kitaplık değil) mı kuruyorsunuz?
   evet -> pipx'i düşünün
2. pip "externally managed" mesajıyla reddetti mi?
   evet -> venv oluşturun, zorlamayın
3. Bu tek kullanımlık bir deneme mi?
   evet -> geçici klasörde bir venv, sonra silin
4. Betik standart kitaplık dışından bir şey içe aktaracak mı?
   evet -> proje başına bir venv
5. Yalnızca standart kitaplık mı?
   evet -> venv isteğe bağlı
```

| Durumunuz | Seçim | Neden |
| --- | --- | --- |
| Bir kitaplık üzerinden yapay zeka hizmeti çağıran betik | Projede venv | Sürümler projeyle kalır |
| İki proje aynı kitaplığın farklı sürümlerini istiyor | İki venv | Bir ortam tek sürüm tutar |
| Biçimlendirici gibi hazır bir araç | pipx | Uygulama başına ortam oluşturur |
| Kısa bir standart kitaplık betiği | Hiçbiri ya da venv | Kurulacak bir şey yok |

[pipx](https://pipx.pypa.io/stable/), komut olarak çalıştırdığınız uygulamalar içindir. Kendi kodunuzun kitaplık içe aktardığı bir proje ortamının yerini tutmaz.

## Ortamı oluşturun ve etkinleştirin

macOS ve Linux:

```bash
cd my-ai-project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
```

Windows PowerShell:

```powershell
cd my-ai-project
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
```

Eski Komut İstemi'nde `.venv\Scripts\activate.bat` çalıştırın. fish kabuğunda `source .venv/bin/activate.fish` kullanın. `requests` yalnızca örnek bir pakettir ve kurulumu ağ bağlantısı ister.

PowerShell etkinleştirme betiğini çalıştırmayı reddederse Python belgeleri, kullanıcınız için izin vermeniz gerekebileceğini belirtir:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Bu, hesabınız için bir Windows güvenlik ayarını değiştirir. İş bilgisayarında önce yönetenlere sorun ya da aşağıda anlatıldığı gibi etkinleştirmeyi atlayın.

İşiniz bitince `deactivate` yazın. Bir dahaki sefere yalnızca yeniden etkinleştirirsiniz; yeniden oluşturmaz veya kurmazsınız.

Düz `pip` yerine `python -m pip` yazmak yararlı bir alışkanlıktır. `python` hangi yorumlayıcıysa ona kurar; böylece tek bir şeyi kontrol etmeniz yeter.

## Etkinleştirme engel oluyorsa atlayın

Etkinleştirme, terminaliniz için bir kolaylıktır. Belgeler, bunun yerine ortamın yorumlayıcısını tam yoluyla çağırabileceğinizi söyler:

```bash
.venv/bin/python my_script.py
```

Windows'ta yol `.venv\Scripts\python.exe` şeklindedir. Bu, kimsenin `activate` yazmadığı zamanlanmış işler ve editör görevleri için kullanışlıdır. Editörde `.venv` içindeki yorumlayıcıyı seçin ki Çalıştır düğmesi terminalinizle aynısını kullansın.

## Gerçekte hangi Python'u kullandığınızı kontrol edin

"Modül bulunamadı" karışıklığının çoğu, bir yorumlayıcının kurup başkasının çalıştırmasıdır. Belgelenmiş test, sanal ortam içinde `sys.prefix` değerinin `sys.base_prefix` değerinden farklı olmasıdır.

Aşağıdaki program yalnızca standart kitaplığı kullanır ve çevrimdışı çalışır. Mevcut yorumlayıcının bir venv içinde olup olmadığını bildirir, pip'siz geçici bir venv kurar, onun yorumlayıcısına aynı soruyu sorar ve kaldırır. `venv_check.py` olarak kaydedin.

```python
import json, os, subprocess, sys, tempfile, venv

PROBE = (
    "import json, sys; print(json.dumps({"
    "'in_venv': sys.prefix != sys.base_prefix, 'prefix': sys.prefix}))"
)

def interpreter(env_dir):
    """Path to the Python inside an environment, without activating it."""
    if os.name == "nt":
        return os.path.join(env_dir, "Scripts", "python.exe")
    return os.path.join(env_dir, "bin", "python")

def probe(python):
    done = subprocess.run([python, "-c", PROBE], capture_output=True, text=True, check=True)
    return json.loads(done.stdout)

def demo():
    print("current interpreter in a venv:", sys.prefix != sys.base_prefix)
    with tempfile.TemporaryDirectory() as tmp:
        env_dir = os.path.join(os.path.realpath(tmp), ".venv")
        venv.EnvBuilder(with_pip=False, symlinks=os.name != "nt").create(env_dir)
        info = probe(interpreter(env_dir))
        assert info["in_venv"]
        assert os.path.samefile(info["prefix"], env_dir)
        with open(os.path.join(env_dir, "pyvenv.cfg"), encoding="utf-8") as f:
            cfg = dict(line.split("=", 1) for line in f if "=" in line)
        cfg = {k.strip(): v.strip() for k, v in cfg.items()}
        print("new environment is a venv:", info["in_venv"])
        print("sees system packages:", cfg["include-system-site-packages"])
    print("temporary environment removed:", not os.path.exists(env_dir))

demo()
```

`python3 venv_check.py` çalıştırın. Etkinleştirilmemiş normal bir yorumlayıcıdan başlatıldığında çıktı şudur:

```text
current interpreter in a venv: False
new environment is a venv: True
sees system packages: false
temporary environment removed: True
```

Programı bir ortamın içinde çalıştırırsanız ilk satır `True` olur. Üçüncü satır, sistem genelindeki paketlerin yeni ortamdan gizlendiğini gösterir.

## Bağımlılıklarınızı kaydedin ve yeniden kurun

Ortam harcanabilirdir. Belgeler onu taşımamanızı, kopyalamamanızı ve Git'e eklememenizi söyler. Sakladığınız şey paket listesidir.

```bash
python -m pip freeze > requirements.txt
# sonra, ya da başka bir bilgisayarda, yeni bir venv içinde
python -m pip install -r requirements.txt
```

[pip freeze başvurusu](https://pip.pypa.io/en/stable/cli/pip_freeze/), çıktının kurulu paketleri requirements biçiminde listelediğini söyler. Bunun bir kilit dosyası ya da bağımlılık çözücü sonucu olmadığını da belirtir. Bir sistemde oluşturulan liste başka sistemde değişiklik gerektirebilir.

Python 3.13'ten itibaren `venv`, ortamın içine Git için bir `.gitignore` yazar. Eski sürümlerde `.venv/` satırını projenizin ignore dosyasına ekleyin. Kontrol noktaları için [yapay zeka ile kodlamada Git](@guide:git-for-ai-coding) rehberine bakın.

Yapay zeka betikleri çoğu zaman API anahtarı ister. Anahtarı koda veya `requirements.txt` dosyasına yazmayın, `.venv` içinde de tutmayın. [API anahtarlarını güvenle saklama](@guide:api-key-safety) rehberini izleyin.

## pip sistemin dışarıdan yönetildiğini söylediğinde

Bazı işletim sistemleri, pip'in sanal ortam dışında kurulum yapmaması için Python'larını işaretler. [Paketleme belirtimi](https://packaging.python.org/en/latest/specifications/externally-managed-environments/), bu paketlerin başka bir aracın, genellikle sistem paket yöneticisinin elinde olduğunu açıklar.

`--break-system-packages` seçeneğine uzanmayın. Belirtim bu geçersiz kılmayı riskli sayar ve araçları karıştırmanın en kötü durumda işletim sistemini bozabileceği konusunda uyarır. Bunun yerine venv oluşturun. Komut satırı uygulamaları için pipx kullanın.

İzin hatasını aşmak için `sudo pip install` kullanmaktan da kaçının. Dosyaları, sisteminizin yetkili olmayı beklediği yerlere koyar.

## Sık karşılaşılan sorunları giderin

| Belirti | Olası neden | Ne yapmalı |
| --- | --- | --- |
| Kurulumdan sonra `ModuleNotFoundError` | Başka yorumlayıcıya kuruldu | Denetleyiciyi çalıştırın, sonra `python -m pip` ile yeniden kurun |
| Klasörün adını değiştirince ortam bozuldu | Ortamlar taşınamaz | `.venv` silin, yeniden oluşturun, listeden kurun |
| Python yükseltmesinden sonra çalışmıyor | Eski temel Python'u gösteriyor | Yeniden oluşturun |
| macOS veya Linux'ta `python` bulunamıyor | Komut `python3` | `python3` ile oluşturun; etkinleştirmeden sonra `python` çalışır |
| Paket derlenirken kurulum başarısız | Python sürümü veya derleme araçları | İlk hata satırını ve paketin gereksinimlerini okuyun |

Bir yapay zeka aracından yardım isterken hatanın aynısını ve `python --version` çıktısını verin. Önce anahtarları ve kişisel yolları çıkarın.

## Birinin verdiği betiği çalıştırmadan önce

İster bir iş arkadaşından, ister bir eğitimden, ister bir asistandan gelsin, yeni bir betiğe şu sırayla yaklaşın.

Önce en üstteki import satırlarını okuyun. Standart kitaplığın parçası olmayan her şey kurulmalıdır; yani bu, bir ortama ihtiyacınız olup olmadığını söyler. Kurduğunuz adın içe aktardığınız addan farklı olabileceğini unutmayın. Kurulum adını tahminle değil, kitaplığın kendi belgelerinden alın.

İkinci olarak, kurmadan önce her paket adına bakın. Yanlış yazılmış ya da uydurulmuş bir ad var olmayabilir veya güvenmeyi düşünmediğiniz birine ait olabilir. Sanal ortam sizi kötü bir paketten korumaz.

Üçüncü olarak ortamı oluşturun, yalnızca betiğin ihtiyacını kurun ve verinizin bir kopyası üzerinde çalıştırın. Çalışırsa paket listesini, kullandığınız Python sürümüne dair kısa bir notla kodun yanına kaydedin. Altı ay sonraki siz dahil, sonraki kişi tahmin yürütmek zorunda kalmaz.

## Önemli çıkarımlar

- Bir proje, bir `.venv` klasörü; ilk kurulumdan önce oluşturulur.
- Paketi hangi yorumlayıcının aldığını bilmek için `python -m pip` ile kurun.
- `requirements.txt` dosyasını saklayın; `.venv` harcanabilir sayılsın.
- Sanal ortam paketleri ayırır, izinleri değil.
- Sistemin yönettiği Python'a zorla kurulum yapmayın.

## Derine inin

**Yalıtım neye dayanır.** Ortamda bir `pyvenv.cfg` dosyası vardır. `--system-site-packages` ile oluşturmadıysanız `include-system-site-packages` girdisi `false` olur.

**Baştan güncel pip.** `python3 -m venv --upgrade-deps .venv`, ortamı oluştururken pip'i yükseltir. Bu ağ bağlantısı gerektirir.

**Sırada ne var.** Betiğiniz barındırılan bir modeli çağırıyorsa [429 hataları için backoff ile yeniden deneme](@guide:rate-limit-429) ekleyin. Kendi makinenizde model isterseniz [modeli çevrimdışı çalıştırma](@guide:local-llm) rehberine bakın. Veri betikleri için [dağınık bir CSV'yi temizlemeyi](@guide:clean-csv) deneyin. Betiği sizinle bir asistan yazıyorsa [güvenli bir ilk Claude Code oturumu](@guide:claude-code) ile başlayın.

## Sık sorulan sorular

### Her betik için yeni bir sanal ortam gerekir mi?

Hayır. Proje başına bir tane kullanın. Aynı kitaplıkları paylaşan birkaç betik tek ortamı paylaşabilir.

### .venv klasörünü silebilir miyim?

Evet, kendi dosyalarınız içinde değilse. Kodu `.venv` dışında tutun, paket listesini saklayın ve istediğiniz zaman yeniden oluşturun.

### venv farklı bir Python sürümü kurar mı?

Hayır. Elinizde zaten olan bir Python üzerine kurulur. Başka bir sürüm için önce o yorumlayıcıyı kurun, sonra ortamı onunla oluşturun.

### Sanal ortam, bilinmeyen bir betiği güvenle çalıştırmayı sağlar mı?

Hayır. Yalnızca paketleri ayırır. Betik ve kurduğunuz her paket kullanıcınızın izinleriyle çalışır.
