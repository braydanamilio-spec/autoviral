---
id: local-llm
title: Ollama ile bilgisayarda çevrimdışı yapay zeka çalıştırma
description: Ollama ile çevrimdışı yapay zeka: kurun, model indirin, bulut özelliklerini kapatın, bellek kullanımını kontrol edin ve yerel API'yi Python'dan çağırın.
order: 210
category: basics
tags: Ollama|yeni başlayanlar|çevrimdışı yapay zeka
tagkeys: local-llm|beginners
flow: Ollama kurun>Model indirin>Bulutu kapatın>Bağlantıyı kesip test edin>Yerel API'yi çağırın
glance: Yerel adres=127.0.0.1:11434|İnternet gerekir=indirmeler için|Bellek kontrolü=ollama ps
anchors: çevrimdışı yapay zeka çalıştırma|yerel LLM|Ollama|bilgisayarda yapay zeka modeli çalıştırma
sources: Ollama quickstart|https://docs.ollama.com/quickstart;;Ollama FAQ|https://docs.ollama.com/faq;;Ollama CLI reference|https://docs.ollama.com/cli;;Ollama API: generate|https://docs.ollama.com/api/generate;;Ollama API: list models|https://docs.ollama.com/api/tags;;Ollama API: authentication|https://docs.ollama.com/api/authentication;;Ollama: context length|https://docs.ollama.com/context-length;;Ollama on GitHub|https://github.com/ollama/ollama
related: llm-explained, choosing-an-ai-model, ai-glossary, context, safety
level: Başlangıç
value: Uzak modelleri reddedip hız ölçen, yalnızca stdlib kullanan bir Python istemcisi; ayrıca bellek tahmini ve çevrimdışı kanıt testi.
format: mini-project
opening: direct-answer
date: 2027-01-28
publish_at: 2027-01-28T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Bir yapay zeka modelini çevrimdışı çalıştırmak için **Ollama'yı kurun, çevrimiçiyken tek bir model indirin, bulut özelliklerini kapatın ve sonra o modelle kendi bilgisayarınızda sohbet edin**. İndirme için internet gerekir. [SSS sayfasına](https://docs.ollama.com/faq) göre, indirilmiş bir yerel modeli çalıştırmak istemlerinizi Ollama'ya göndermez. Sayfanın geri kalanı adımları, çevrimdışı çalıştığını nasıl kanıtlayacağınızı ve yerel bir modelin sizi nerede hayal kırıklığına uğratacağını gösterir.

Model fikri size yeni mi? Önce [büyük dil modeli nedir](@guide:llm-explained) yazısını okuyun. Diskteki tek bir dosyanın neden soruları yanıtlayabildiğini açıklar.

## Yerel model ne zaman doğru seçimdir?

Yerel model bir ödünleşimdir. Metnin nereye gittiği üzerinde denetim kazanırsınız. Rahatlıktan ve çoğu zaman yanıt kalitesinden vazgeçersiniz.

| Durumunuz | Yerel model | Barındırılan asistan |
| --- | --- | --- |
| Güvenilir bağlantı yok | Kurulumdan sonra çalışır | Çalışmaz |
| Metin makinede kalmalı | Bulut özellikleri kapalıysa uygundur | Onaylı bir sözleşme gerekir |
| En güçlü yanıtlara ihtiyacınız var | Çoğu zaman daha zayıf | Genellikle daha iyi tercih |
| Eski veya küçük bilgisayar | Yavaş olabilir veya yüklenmeyebilir | Sorunsuz çalışır |
| Güncel haber istiyorsunuz | Kendi başına yeni hiçbir şey bilmez | Ürüne bağlı |

İyi ilk işler; bir paragrafı yeniden yazmak, kısa notları özetlemek, commit mesajı taslağı hazırlamak veya bir kod parçasını açıklamaktır. Bunlar sonucu kendiniz kontrol edebileceğiniz görevlerdir. Daha geniş bir karşılaştırma için [hangi yapay zeka modelini kullanmalı](@guide:choosing-an-ai-model) yazısına bakın.

## Ollama'yı kurun ve bir model indirin

1. [Hızlı başlangıç](https://docs.ollama.com/quickstart) sayfasını izleyerek macOS, Windows veya Linux uygulamasını indirin. [GitHub deposu](https://github.com/ollama/ollama) terminal kurulum komutlarını da listeler. Herhangi bir kurulum betiğini kabuğa aktarmadan önce okuyun.
2. Uygulamayı açın ya da terminalden başlatın.
3. Ollama kütüphanesinden bir model seçin. Küçük bir modelle başlayın.
4. İndirip çalıştırın. `MODEL_NAME` yerine kütüphanedeki tam adı yazın.

```bash
ollama pull MODEL_NAME
ollama run MODEL_NAME
```

Sohbetten çıkmak için `/bye` yazın. Bu komutlar elinizdekileri yönetmenize yardımcı olur:

```bash
ollama ls
ollama ps
ollama stop MODEL_NAME
ollama rm MODEL_NAME
```

`ls` kurulu modelleri listeler. `ps` o anda belleğe yüklü modelleri gösterir. `stop` birini bellekten kaldırır, `rm` ise diskten siler. Tam liste [CLI başvurusunda](https://docs.ollama.com/cli) bulunur.

Her modelin kendi lisansı vardır. Ollama'nın açık kaynak olması, bir modelin çıktısıyla ne yapabileceğinizi belirlemez. İş amaçlı kullanımdan önce modelin lisansını okuyun.

## Bilgisayarınıza sığar mı?

Kaba bir tahmin iki sayı gerektirir: modelin kaç parametresi olduğu ve her birinin kaç bitle saklandığı. Ağırlıklar yaklaşık `parametre × bit ÷ 8` bayt yer kaplar.

Örnek olarak, 4 bitle saklanan 7 milyar parametreyi ele alın. Bu 7.000.000.000 × 4 ÷ 8, yani yaklaşık 3,5 GB eder. 8 bitte aynı model yaklaşık 7 GB ister. Bu bir ölçüm değil aritmetiktir. Gerçek kullanım daha yüksektir, çünkü çalışan program ve konuşma da bellek ister.

Daha düşük bit sayılarına niceleme (quantisation) denir. Dosyayı küçültür ve bir miktar doğruluk kaybettirebilir. Seçmeden önce yanıtları kendi görevlerinizde karşılaştırın.

Bir model yükledikten sonra `ollama ps` çalıştırın ve işlemci sütununu okuyun. SSS bunu açıklar: tamamı GPU, modelin bütünüyle grafik belleğinde olduğu; tamamı CPU, sistem belleğinde olduğu; bölünmüş ise ikisinde birden olduğu anlamına gelir. Bölünmüş veya CPU ile çalışma genellikle daha yavaştır.

## Bulut özelliklerini kapatın, sonra kanıtlayın

Ollama bulut modelleri de çalıştırabilir. Bunlar çevrimdışı değildir ve isteminiz bilgisayarınızdan çıkar. Yalnızca yerel modu kullanmak için SSS iki seçenek verir. `OLLAMA_NO_CLOUD=1` ayarlayın ya da `~/.ollama/server.json` dosyasına şunu yazın:

```json
{
  "disable_ollama_cloud": true
}
```

Dosyada zaten ayarlar varsa dosyayı değiştirmek yerine anahtarı onlara ekleyin. Ardından Ollama'yı yeniden başlatın. Bulut modellerini ve web aramasını kaybedersiniz.

Bir terminalde değişken ayarlamak, menüden veya hizmet olarak başlatılan bir uygulamaya her zaman ulaşmaz. İşletim sisteminiz için SSS'deki talimatları izleyin.

Şimdi iddiayı kendiniz test edin:

- Çevrimiçiyken modeli indirin ve bir kez çalıştırın.
- Ollama'dan tamamen çıkın, sonra Wi-Fi'yi kapatın ve ağ kablosunu çıkarın.
- Ollama'yı yeniden başlatın ve `ollama ls` çalıştırın. Modeliniz listede görünmelidir.
- `ollama run` ile bir soru sorun. Yanıt gelmesi, bu kurulumun ağ olmadan çalıştığı anlamına gelir.
- Ancak kullanmayı planladığınız her özelliği kontrol ettikten sonra yeniden bağlanın.

Yerel, gizli demek değildir. Bilgisayarınızdaki diğer yazılımlar, yedekler ve kabuk geçmişi metninizi yine de tutabilir. [Yapay zekayı güvenli kullanma](@guide:safety) yazısındaki alışkanlıklar ve [güvenli kullanım kontrol listesi](@res:safety) burada da geçerlidir.

## Yerel modeli Python'dan çağırın

Ollama makinenizde bir HTTP API sunar. Varsayılan olarak `127.0.0.1` adresinin `11434` portuna bağlanır. Aşağıdaki betik yalnızca standart kütüphaneyi kullanır. Yerel modelleri listeler, uzak bir sunucuyu gösteren girdileri atlar, bir soru sorar ve hızı bildirir.

`local_llm.py` olarak kaydedin.

```python
import json, sys, urllib.error, urllib.request

BASE = "http://127.0.0.1:11434"  # this computer only

def http(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    # An empty ProxyHandler keeps the request away from any system proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(req, timeout=600) as r:
        return json.load(r)

def local_models(call=http):
    """Installed models that run here: entries pointing at a remote host are skipped."""
    found = call("/api/tags").get("models", [])
    return [(m["name"], m.get("size", 0)) for m in found
            if not m.get("remote_host") and not m.get("remote_model")]

def ask(model, prompt, call=http):
    names = [name for name, _ in local_models(call)]
    if model not in names and model + ":latest" in names:
        model += ":latest"  # a name typed without a tag means ":latest"
    if model not in names:
        raise ValueError("not an installed local model: " + model)
    r = call("/api/generate", {"model": model, "prompt": prompt, "stream": False})
    seconds = r.get("eval_duration", 0) / 1e9  # the API reports nanoseconds
    speed = r.get("eval_count", 0) / seconds if seconds else 0.0
    return r.get("response", ""), speed

def fake(path, payload=None):
    """Made-up replies, so the logic can be tested with no Ollama and no network."""
    if path == "/api/tags":
        return {"models": [{"name": "demo:small", "size": 2_000_000_000},
                           {"name": "demo:remote", "size": 400, "remote_host": "https://example.com"}]}
    return {"response": "Hello from the fake model.", "eval_count": 50, "eval_duration": 2_000_000_000}

def selftest():
    assert local_models(fake) == [("demo:small", 2_000_000_000)]
    text, speed = ask("demo:small", "hi", fake)
    assert speed == 25.0 and text.startswith("Hello")
    try:
        ask("demo:remote", "hi", fake)
    except ValueError as e:
        print("blocked:", e)
    else:
        raise AssertionError("a remote model was accepted")
    print(f"fake run: {speed:.1f} tokens per second")
    print("self-test passed")

def main(argv):
    if not argv:
        return selftest()
    try:
        if argv[0] == "list":
            for name, size in local_models():
                print(f"{name}  {size / 1e9:.1f} GB on disk")
        elif argv[0] == "ask" and len(argv) == 3:
            text, speed = ask(argv[1], argv[2])
            print(text)
            print(f"\n[{speed:.1f} tokens per second]")
        else:
            sys.exit('usage: local_llm.py [list | ask MODEL "question"]')
    except urllib.error.HTTPError as e:
        sys.exit(f"Ollama answered with HTTP {e.code}. Check the model name.")
    except OSError:  # refused, reset or timed out
        sys.exit("No answer on 127.0.0.1:11434. Is Ollama installed and running?")
    except ValueError as e:
        sys.exit(str(e))

if __name__ == "__main__":
    main(sys.argv[1:])
```

Önce argümansız çalıştırın. Bu mod uydurma yanıtlar kullanır, bu yüzden Ollama ve ağ olmadan çalışır:

```bash
python3 local_llm.py
```

Bizim çalıştırmamızın çıktısı şudur:

```text
blocked: not an installed local model: demo:remote
fake run: 25.0 tokens per second
self-test passed
```

25 sayısı betikteki uydurma rakamlardan gelir. Donanımınız hakkında hiçbir şey söylemez. Ollama çalışırken gerçek komutları kullanın:

```bash
python3 local_llm.py list
python3 local_llm.py ask MODEL_NAME "Rewrite this politely: send me the file now."
```

Hız, `eval_count` değerinin `eval_duration` değerine bölümüdür. [Generate API](https://docs.ollama.com/api/generate) süreyi nanosaniye olarak bildirir, bu yüzden betik bir milyara böler. API varsayılan olarak akış halinde yanıt verir. Betik tek bir JSON yanıtı almak için `stream` değerini false yapar. Uzak model kontrolü, [model listesinin](https://docs.ollama.com/api/tags) `remote_host` ve `remote_model` alanlarına dayanır. Bu bir güvenlik ağıdır; "yalnızca yerel" modunun yerine geçmez.

## Derine inin

**Bağlam uzunluğu.** Modelin bir seferde dikkate alabileceği metin miktarıdır ve [token](@guide:tokens) ile sayılır. Ollama'nın [bağlam uzunluğu sayfası](https://docs.ollama.com/context-length), varsayılanın kullanılabilir grafik belleğine bağlı olduğunu ve daha büyük bir pencerenin daha fazla bellek istediğini söyler. Uzun bir belge göz ardı ediliyor gibi görünüyorsa olası neden budur. Güncel varsayılanı oradan kontrol edin, çünkü değişebilir. [Bağlam penceresi sorunları](@guide:context) rehberimiz belirtileri açıklar.

Sunucuyu başlatırken ayarlayabilirsiniz:

```bash
OLLAMA_CONTEXT_LENGTH=8192 ollama serve
```

**Yanıttan sonra bellek.** SSS, bir modelin varsayılan olarak birkaç dakika yüklü kaldığını söyler. `keep_alive` ayarı bunu değiştirir, `ollama stop` ise hemen bellekten kaldırır.

**API'ye kim erişebilir?** [Kimlik doğrulama sayfası](https://docs.ollama.com/api/authentication), yerel API'nin kimlik doğrulama gerektirmediğini belirtir. Varsayılan adres yalnızca kendi bilgisayarınızdan gelen bağlantıları kabul eder. `OLLAMA_HOST` değerini `0.0.0.0` yapmak API'yi ağınıza açar. Önüne erişim denetimi koymadan bunu yapmayın.

**Disk alanı.** Modeller büyüktür. SSS her sistem için varsayılan klasörü ve onu taşımaya yarayan `OLLAMA_MODELS` değişkenini listeler.

**Kaliteyi kendi örneklerinizle değerlendirin.** On gerçek girdi ve iyi bir yanıtın neye benzediğini yazın. İki modelde çalıştırın. [LLM değerlendirme](@guide:llm-eval) rehberimiz bunun nasıl adil tutulacağını gösterir.

## Sorun giderme

- **11434 portunda yanıt yok.** Ollama çalışmıyor. Uygulamayı açın veya `ollama serve` çalıştırın.
- **Model bulunamadı.** `ollama ls` çalıştırın ve adı iki noktadan sonraki bölümle birlikte tam olarak kopyalayın.
- **Çok yavaş yanıtlar.** `ollama ps` ile bakın. Daha küçük bir model veya daha kısa bir bağlam deneyin.
- **Şirket ağında indirme başarısız oluyor.** Bir proxy gerekebilir. SSS'ye bakın ve önce BT ekibinize sorun.
- **Kendinden emin ama yanlış yanıtlar.** Küçük modeller bilgi uydurabilir. Önemli her şeyi birincil bir kaynaktan kontrol edin.

## Bu tavsiye ne zaman geçerli değil?

Bu sayfa tek bilgisayardaki tek bir kişiyi kapsar. Paylaşılan bir ekip sunucusunda kimlik doğrulama, günlükleme, güncellemeler ve bir sorumlu gerekir. Düzenlemeye tabi bir işyeri, çevrimdışı çalışsa bile onaylanmamış yazılımı yasaklayabilir. Betiğin yalnızca çevrimdışı modunu test ettik. Bu sayfa için model veya donanım kıyaslaması yapmadık, dolayısıyla hız iddiasında bulunmuyoruz.

## Sık sorulan sorular

### Ollama'yı kullanmak için internet gerekir mi?

Ollama'yı ve modelleri indirmek için gerekir. Sonrasında yerel modeller makinenizde çalışır. Yukarıda gösterildiği gibi ağ kapalıyken test edin.

### Ekran kartı gerekli mi?

Hayır. SSS, modellerin tamamen CPU üzerinde çalışabildiğini anlatır. Bunun GPU'dan yavaş olmasını bekleyin.

### Hesap veya API anahtarı gerekli mi?

Yerel API için hayır. Oturum açmak bulut modelleri ve bazı yayımlama veya indirme özellikleri içindir.

### Yerel bir model dosyalarımı okuyabilir mi?

Kendi başına hayır. Model yalnızca gönderdiğiniz metni görür. Ona bağladığınız bir araç veya ajan dosyaları okuyabilir, bu yüzden izinlerini kontrol edin.

### Nasıl güncellerim veya kaldırırım?

SSS, macOS ve Windows uygulamalarının güncellemeleri otomatik indirdiğini, Linux kullanıcılarının ise kurulum betiğini yeniden çalıştırdığını söyler. Modelleri `ollama rm` ile silin.
