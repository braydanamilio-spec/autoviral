---
id: review-ai-code
title: Yapay Zekanın Yazdığı Koda Güvenmeden Önce İnceleme Rehberi
description: Yapay zeka kodunu sırayla inceleyin: kapsam, testler, bağımlılıklar, riskli satırlar ve kendi çalıştırdığınız davranış. Python diff tarayıcısı dahil.
order: 221
category: workflows
tags: kod inceleme|kodlama
tagkeys: code-review|coding
flow: Kapsamı kontrol edin>Testleri kontrol edin>Paketleri kontrol edin>Satırları okuyun>Çalıştırın
glance: Önce oku=değişen dosya listesi|Kırmızı bayrak=silinmiş test|Kanıt=kendiniz çalıştırdınız
anchors: yapay zeka kodu inceleme|yapay zeka kodu nasıl incelenir|yapay zeka koduna güvenilir mi|yapay zeka kod inceleme kontrol listesi
sources: Google: What to look for in a code review|https://google.github.io/eng-practices/review/reviewer/looking-for.html;;GitHub Docs: Review AI-generated code|https://docs.github.com/en/copilot/tutorials/review-ai-generated-code;;Claude Code: Best practices|https://code.claude.com/docs/en/best-practices;;git-diff|https://git-scm.com/docs/git-diff
related: git-for-ai-coding, claude-code, chatgpt-vs-claude-coding, prompt-injection
level: Orta düzey
value: Durma koşulları olan bir inceleme sırası ve önce okunacak diff satırlarını gösteren, yalnızca standart kitaplık kullanan bir Python tarayıcısı.
format: checklist
opening: situation
date: 2027-02-11
publish_at: 2027-02-11T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Yapay zeka aracınız az önce birkaç dosyayı değiştirdi ve her şeyin çalıştığını bildiriyor. Ona güvenmeden önce **beş şeyi sırayla kontrol edin: değişikliğin kapsamı, testler, yeni bağımlılıklar, riskli satırlar ve kendiniz çalıştırdığınızdaki davranış**. Biri başarısız olur olmaz durun ve geri gönderin. Açıklayamadığınız kodu kabul etmeyin.

Bu sayfa bir değişikliği değerlendirmekle ilgili. Hangi aracın yazdığına bağlı değil. Önce bir geri alma yolu gerekiyorsa bir [Git kontrol noktası](@guide:git-for-ai-coding) oluşturun.

## İnceleme kontrol listesi

- Değişen dosyalar görevle uyuşuyor, açıklanmayan fazlalık yok.
- Hiçbir test silinmemiş, atlanmamış ya da zayıflatılmamış.
- Her yeni bağımlılık gerçekten var olan, kastettiğiniz ve gerçekten gerekli bir paket.
- Gizli anahtar, kapatılmış güvenlik kontrolü ya da sessizce yutulan hata yok.
- Değişen her satırı kendi sözlerinizle açıklayabiliyorsunuz.
- Testleri çalıştırdınız ve özelliği, hatalı bir girdi dahil, denediniz.

Sıra bilinçli. İlk kontroller hızlıdır ve yakından okumaya zaman harcamadan bir değişikliği reddedebilirsiniz.

## 1. Kapsamı kontrol edin

```bash
git status --short
git diff HEAD --stat
```

İzlenmeyen dosyalar `git status` ile listelenir ama `git diff` içinde yer almaz; [git diff kılavuzu](https://git-scm.com/docs/git-diff) yalnızca commit'leri, hazırlık alanını ve izlenen dosyaları karşılaştırarak bunu ima eder. Yeni dosyaları diff'te görünür yapmak için `git add -N .`, okumayı bitirince `git reset -q` çalıştırın. Reset her şeyi hazırlık alanından çıkarır ve dosyalarınıza dokunmaz. Bunu atlamayın: yeni bir dosya yalnızca bu şekilde işaretliyken `git restore --staged --worktree` ve `git reset --hard` onu siler, `git stash` ise başarısız olur. Araç zaten commit attıysa `git diff <checkpoint>..HEAD --stat` kullanın.

Her dosya için sorun: bunun neden değişmesi gerekti? Bir hata düzeltmesi aynı zamanda yapılandırmayı yeniden yazıyor, bütün bir klasörü yeniden biçimlendiriyor ya da bir derleme betiğini düzenliyorsa sorgulanmayı hak eder. Karışık büyük değişiklikleri incelemek zordur. İlgisiz kısımların çıkarılmasını ya da ayrı commit'lere bölünmesini isteyin.

## 2. Koddan önce testleri kontrol edin

Önce test değişikliklerini açın. [GitHub'ın yapay zeka kodunu inceleme rehberi](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code), derlemeyi geçirmek için kaldırılan ya da atlanan testlere karşı özellikle uyarıyor. Yanlış çıktıya uysun diye değiştirilen beklenen değere ve test edilen şeyin ta kendisinin yerine geçen mock'a da dikkat edin.

[Google'ın inceleyici rehberi](https://google.github.io/eng-practices/review/reviewer/looking-for.html), kod bozulursa testlerin gerçekten başarısız olup olmayacağını sorar. Bunu doğrudan kontrol edebilirsiniz: düzeltmeyi geri alın, yeni testi bırakın ve çalıştırın. Hâlâ geçen bir test düzeltme hakkında hiçbir şey kanıtlamaz.

Geçen testler yalnızca test edilen durumların geçtiğini gösterir. Kodu ve testleri aynı araç yazdıysa aynı yanlış anlamayı paylaşabilirler. Koddan değil gereksinimden alınmış en az bir durumu kendiniz ekleyin.

## 3. Her yeni bağımlılığı kontrol edin

`requirements.txt`, `pyproject.toml`, `package.json` ya da dengi dosyalara ve yeni import satırlarına bakın. Üretilen kod var olmayan bir paketi ya da fonksiyonu adlandırabilir. GitHub'ın rehberi slopsquatting'i de anıyor ve bunu sahte ya da kötü amaçlı paketler kullanan teorik bir saldırı olarak adlandırıyor. Endişe, birinin modellerin sık uydurduğu bir adla paket yayımlamasıdır.

Kurmadan önce paketi resmi kayıt deposunda bulun. Yazımını, projenin kaynak bağlantısını, bakımını ve lisansını doğrulayın. Var olması yetmez, çünkü kötü amaçlı paket de vardır. Standart kitaplığın ya da zaten kullandığınız bir paketin iş görüp görmeyeceğini sorun.

## 4. Tarayın, sonra riskli satırları okuyun

Aşağıdaki betik bir diff okur ve ilk dikkat edilmesi gereken satırları gösterir. Yalnızca standart kitaplığı kullanır, çevrimdışı çalışır ve kodunuzu çalıştırmaz.

```python
import re

RULES = [
    ("test-removed", "-", re.compile(r"^\s*(def test_|it\(|test\(|assert\b|expect\()")),
    ("test-skipped", "+", re.compile(r"pytest\.mark\.skip|unittest\.skip|\b(it|test|describe)\.skip\(")),
    ("error-swallowed", "+", re.compile(r"^\s*except\s*((Base)?Exception(\s+as\s+\w+)?\s*)?:|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("tls-off", "+", re.compile(r"verify\s*=\s*False|rejectUnauthorized:\s*false")),
    ("shell-or-eval", "+", re.compile(r"shell\s*=\s*True|\beval\(|\bexec\(")),
    ("possible-secret", "+", re.compile(r"(?i)(api_?key|secret|token|password)\w*\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("new-import", "+", re.compile(r"^\s*(import\s+\w|from\s+[\w.]+\s+import\b)")),
]
DEPENDENCY_FILES = ("requirements.txt", "pyproject.toml", "package.json")

def scan(diff):
    """Return (rule, file, line_number) for each suspicious line of a unified diff."""
    found, path, old, new, in_hunk = [], "?", 0, 0, False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path, in_hunk = line.split(" b/", 1)[-1], False
            if path.rsplit("/", 1)[-1] in DEPENDENCY_FILES:
                found.append(("dependency-file", path, 0))
            continue
        hunk = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", line)
        if hunk:
            old, new, in_hunk = int(hunk[1]), int(hunk[2]), True
            continue
        if not in_hunk or line.startswith("\\"):
            continue
        sign, text = line[:1], line[1:]
        number = old if sign == "-" else new
        for rule, wanted, pattern in RULES:
            if sign == wanted and pattern.search(text):
                found.append((rule, path, number))
        old += sign != "+"
        new += sign != "-"
    return found

SAMPLE = """diff --git a/pay.py b/pay.py
--- a/pay.py
+++ b/pay.py
@@ -1,3 +1,7 @@
 import json
+import fastpay_utils
+API_KEY = "demo-not-a-real-key"
 def send(url, body):
-    return post(url, body)
+    try:
+        return post(url, body, verify=False)
+    except Exception:
+        pass
diff --git a/test_pay.py b/test_pay.py
--- a/test_pay.py
+++ b/test_pay.py
@@ -1,3 +1,2 @@
-def test_rejects_negative_amount():
-    assert send_amount(-1) is False
+@pytest.mark.skip
 def test_ok():
diff --git a/requirements.txt b/requirements.txt
--- a/requirements.txt
+++ b/requirements.txt
@@ -1 +1,2 @@
 requests
+fastpay-utils
"""

def main(argv):
    if argv:
        with open(argv[0], encoding="utf-8", errors="replace") as handle:
            found = scan(handle.read())
    else:
        found = scan(SAMPLE)
        assert [f[0] for f in found] == ["new-import", "possible-secret", "tls-off",
                                          "error-swallowed", "test-removed", "test-removed",
                                          "test-skipped", "dependency-file"], found
        assert scan("") == []
    for rule, path, number in found:
        print(f"{rule:16} {path}:{number}")
    print(f"{len(found)} line(s) to read first")

if __name__ == "__main__":
    import sys
    main([a for a in sys.argv[1:] if not a.startswith("-")])
```

`diff_scan.py` olarak kaydedin ve yerleşik örneği taramak için `python3 diff_scan.py` komutunu argümansız çalıştırın:

```text
new-import       pay.py:2
possible-secret  pay.py:3
tls-off          pay.py:6
error-swallowed  pay.py:7
test-removed     test_pay.py:1
test-removed     test_pay.py:2
test-skipped     test_pay.py:1
dependency-file  requirements.txt:0
8 line(s) to read first
```

Sonra diff'i proje dışına yazarak kendi değişikliğinizde çalıştırın:

```bash
git add -N .
git diff HEAD > ../change.diff
git reset -q
python3 diff_scan.py ../change.diff
```

Silinen satırlarda numara eski dosyaya, eklenen satırlarda yeni dosyaya aittir. `dependency-file` girdisi bütün dosyayı işaretlediği için 0 kullanır.

Bu bir desen eşleştirmedir, güvenlik aracı değildir. Mantık hatalarını, gizli anahtarların çoğunu ve birçok dili kaçırır; zararsız satırları da işaretleyebilir. Değiştirilen bir assertion, yenisi sorunsuz olsa bile `test-removed` olarak görünür. **Boş bir rapor kodun güvenli olduğu anlamına gelmez.** Özel veri içerebiliyorsa diff dosyasını sonrasında silin.

### Tarayıcının yargılayamadıklarını okuyun

Şimdi bütün diff'i okuyun. Her yeni mantık parçası için sorun:

- Boş, eksik, çok büyük ya da kötü niyetli girdide ne olur?
- Kullanıcı girdisi veritabanı sorgusuna, kabuk komutuna, dosya yoluna ya da web sayfasına nerede ulaşıyor?
- Bunu kim çağırabilir ve bu nerede kontrol ediliyor?
- Ağ çağrısı ya da dosya yazımı yarıda başarısız olursa ne olur?
- Bu, projenin başka bir yerinde zaten var mı?

Karmaşıklık da bir bulgudur. Google'ın rehberi, okuyanların hızlıca anlayamadığı kodu fazla karmaşık sayar ve henüz sahip olmadığınız ihtiyaçlar için geliştirme yapmaya karşı uyarır. Daha basit sürümü isteyin.

## 5. Kendiniz çalıştırın

Testleri kendi terminalinizde çalıştırın. Sonra özelliği bir kullanıcının kullanacağı gibi kullanın: normal durum, boş girdi, yanlış tür ve tekrarlanan eylem. Asla üretim verisi ve kimlik bilgisi değil, test verisi ve test kimlik bilgileri kullanın.

"Tüm testler geçiyor" mesajı bir iddiadır. Kanıt, ekranınızdaki çıktıdır. Projede test yoksa denediğiniz adımları ve sonuçlarını yazın ki bir sonraki değişiklikten sonra tekrarlayabilesiniz. Model çağıran özelliklerde [yeni başlayanlar için LLM değerlendirmesi](@guide:llm-eval) yazısındaki gibi birkaç sabit örnek yardımcı olur.

Bilinmeyen kodu çalıştırmanın kendi riski vardır. Herhangi bir şey çalıştırmadan önce kurulum betiklerini ve yeni kabuk komutlarını okuyun ve gerçek gizli anahtarların bulunmadığı yalıtılmış bir ortamı tercih edin.

## Ne zaman onarmak yerine reddetmeli

Değişikliği açıklayamıyorsanız, görevin çok ötesine dokunuyorsa, testler gerekçesiz zayıflatılmışsa ya da düzeltmek yeniden yazmaktan uzun sürecekse geri gönderin veya baştan başlayın. Kesin bir gerekçe verin: "negatif tutar testi kaldırılmış, onu geri getir ve fonksiyonu düzelt".

Çabayı riske göre ayarlayın. Kopya veri üzerinde çalışan tek kullanımlık bir betik daha hafif bir incelemeyle yetinebilir. Giriş, ödeme, yetkiler, veri silme ve migration'lar o alanı bilen bir kişi gerektirir. O kişi siz değilseniz bunu söyleyin ve birini isteyin.

## Derine inin: ikinci inceleyici

Yeni bir inceleyici yardımcı olur, çünkü kodu üreten akıl yürütmeyi takip etmemiştir. [Claude Code en iyi uygulamaları](https://code.claude.com/docs/en/best-practices) bir diff'i yeni bir alt ajanda incelemeyi anlatır ve sorun bulması istenen inceleyicinin bir şeyler bulmaya eğilimli olacağı konusunda da uyarır. Ondan doğruluğu etkileyen eksikleri bildirmesini isteyin ve her bulguyu kendiniz doğrulayın.

Model inceleyici [yapay zeka halüsinasyonları](@guide:hallucination) yazısındaki nedenlerle kendinden emin biçimde yanılabilir. Fazladan bir çift göz ekler; sorumluluğu taşımaz. Kodun içindeki yorumlar ya da belgeler de [prompt injection](@guide:prompt-injection) yazısında anlatıldığı gibi onu yönlendirmeye çalışabilir.

Asistanlar arasında seçim yapmak için [aynı kodlama testini](@guide:chatgpt-vs-claude-coding) kendi görevinizde çalıştırın. Değişiklikleri planlama ve okuma alışkanlıkları için [Claude Code özet kılavuzunu](@res:claude-code) yakınınızda tutun; terminal akışı size yeniyse [ilk oturum projesine](@guide:claude-code) bakın.

## Sık sorulan sorular

### Yeni başlayan biri olarak yapay zeka kodunu inceleyebilir miyim?

Kapsamı, silinen testleri, yeni paketleri ve davranışı kontrol edebilirsiniz. Araçtan satırları açıklamasını isteyin, sonra açıklamayı resmi belgelerden doğrulayın. Güvenlik ya da para söz konusuysa deneyimli bir inceleyici bulun.

### Testlerin geçmesi yeterli mi?

Hayır. Testler yalnızca içlerine yazılan durumları kapsar. Neyi doğruladıklarını okuyun, kendi durumunuzu ekleyin ve özelliği elle deneyin.

### Yapay zeka kendi kodunu incelemeli mi?

Özellikle yeni bir oturumda bazı hataları yakalayabilir. Sonucu öneri olarak değerlendirin. Sizin okumanızın ve test çalıştırmanızın yerini tutmaz.

### Bir seferde ne kadar kod incelemeliyim?

Tamamen anlayabileceğiniz kadar az. Dikkatiniz dağılıyorsa daha küçük bir değişiklik isteyin. Birkaç küçük commit, büyük bir tanesine göre kontrol etmesi ve geri alması daha kolaydır.
