---
id: git-for-ai-coding
title: Yapay Zeka ile Kodlamada Git: Kontrol Noktası ve Güvenli Geri Alma
seo_title: Yapay Zeka ile Kodlamada Git: Güvenli Geri Alma
description: Yapay zeka kodlama araçları için Git: ajan çalışmadan commit atın, sonra düzenlemeleri, yeni dosyaları veya hatalı commit'leri doğru komutla geri alın.
order: 220
category: workflows
tags: git|kodlama|geri alma
tagkeys: git|coding
flow: Kontrol noktası>Araç çalışsın>Diff'i oku>Tut ya da geri al>Doğrula
glance: Araç çalışmadan=bir dalda commit|Yeni dosyalar=restore onları bırakır|Hiç kapsanmayan=yok sayılan dosyalar
anchors: yapay zeka kodlama için git|yapay zeka kod değişikliklerini geri alma|yapay zeka öncesi git kontrol noktası|git restore ve revert farkı
sources: git-restore|https://git-scm.com/docs/git-restore;;git-stash|https://git-scm.com/docs/git-stash;;git-revert|https://git-scm.com/docs/git-revert;;git-reset|https://git-scm.com/docs/git-reset;;git-clean|https://git-scm.com/docs/git-clean;;git-reflog|https://git-scm.com/docs/git-reflog;;git-diff|https://git-scm.com/docs/git-diff;;Claude Code: Checkpointing|https://code.claude.com/docs/en/checkpointing
related: review-ai-code, claude-code, claude-md-project-setup, api-key-safety
level: Başlangıç
value: Duruma göre geri alma tablosu ve her geri alma komutunu geçici bir depoda, neyi geride bıraktığıyla birlikte kanıtlayan standart kitaplıkla yazılmış bir Python demosu.
format: incident-runbook
opening: direct-answer
date: 2027-02-12
publish_at: 2027-02-12T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Bir yapay zeka kodlama aracını güvenle kullanmak için **araç dokunmadan önce çalışan durumunuzu commit'leyin, ayrı bir dalda çalışın, diff'i okuyun, sonra tutun ya da geri alın**. İzlenen dosyalardaki commit'lenmemiş düzenlemeler için `git restore` kullanın. Yeni dosyalar için `git clean -n` ile önizleyin. Zaten attığınız bir commit için `git revert` kullanın. Commit sizin kontrol noktanızdır. Git'in izlemediği her şey bunun dışındadır.

Bu sayfa yalnızca Git'i kapsar; dolayısıyla klasörünüzdeki dosyaları düzenleyen her araca uygulanır. Araca özel anlatım için [ilk Claude Code oturumuna](@guide:claude-code) bakın. Değişikliklerin iyi olup olmadığını değerlendirmek için [yapay zekanın yazdığı kodun nasıl inceleneceğini](@guide:review-ai-code) okuyun.

## Araç çalışmadan önce kontrol noktası oluşturun

Bunları proje klasörünüzde çalıştırın:

```bash
git status
git add -A
git status
git commit -m "checkpoint before AI change"
git switch -c ai-attempt
```

İkinci `git status` önemlidir. `git add -A` yok sayılmayan her değişikliği hazırlar, bu yüzden commit'lemeden önce listeyi okuyun. Bir `.env` dosyası, bir anahtar ya da büyük bir veri dosyası görürseniz `git restore --staged <file>` ile hazırlıktan çıkarıp `.gitignore` dosyasına ekleyin. Henüz hiç commit'i olmayan yepyeni bir depoda bu komutun geri yükleyeceği bir şey yoktur, bu yüzden onun yerine `git rm --cached <file>` kullanın. Bir anahtar zaten commit'lendiyse ne yapılacağını [API anahtarlarını güvenle saklama](@guide:api-key-safety) rehberi açıklar.

Commit'lenecek bir şey yoksa zaten bir kontrol noktanız var: son commit. Kısa hash'ini `git log --oneline -1` ile not edin. Yeni dal, araç deneme yaparken ana hattınızın olduğu gibi kalmasını sağlar.

İstekleri küçük tutun. Commit başına tek görev, bütünüyle kabul ya da reddetmek zorunda olduğunuz büyük bir değişiklik yerine size dönülecek birçok nokta verir.

## Gerçekte neyin değiştiğini görün

```bash
git status --short
git diff HEAD
git diff --staged
```

[git diff kılavuzuna](https://git-scm.com/docs/git-diff) göre yalın `git diff` dosyalarınızı hazırlık alanıyla, `--staged` hazırlık alanını son commit'le karşılaştırır, `git diff HEAD` ise ikisini birlikte gösterir. Hiçbiri izlenmeyen dosyaları göstermez. Yepyeni bir dosya `git status` içinde görünür ama diff'te görünmez. İşaretlemek için `git add -N <file>` çalıştırın; içeriği görünür olur. **Ardından işareti kaldırmak için `git restore --staged <file>` çalıştırın.** İşaret dururken Git dosyayı hazırlık alanının parçası sayar: `git restore --staged --worktree` ve `git reset --hard` onu diskten siler, `git stash` ise başarısız olur.

Kabuk komutu çalıştıran araçlar kendi başlarına commit de atabilir. `git log --oneline` çıktısını da kontrol edin. İş dalınızda zaten commit'liyse `git diff <checkpoint>..HEAD` ile kontrol noktasıyla karşılaştırın.

## Hasara uyan geri almayı seçin

| Durum | Komut | Geride ne kalır |
| --- | --- | --- |
| İzlenen bir dosya yanlış, commit'lenmemiş | `git restore --staged --worktree -- path` | Diğer tüm değişiklikler |
| İzlenen tüm düzenlemeler yanlış | `git restore --staged --worktree -- .` | İzlenmeyen ve yok sayılan dosyalar |
| İstemediğiniz yeni dosyalar | `git clean -nd`, sonra `git clean -fd` | Yok sayılan dosyalar |
| Henüz emin değilsiniz, temiz klasör istiyorsunuz | `git stash push -u` | Yok sayılan dosyalar |
| Hatalı commit, geçmiş kalmalı | `git revert <commit>` | Sonraki commit'ler |
| Eski bir commit'ten tek dosya lazım | `git restore --source=<commit> -- path` | Hazırlık alanı |
| Bütün dal çıkmaz sokak | commit ya da stash, sonra `git switch -` | Dönüp bakabileceğiniz dal |

### Commit'lenmemiş düzenlemeler

Seçeneksiz [`git restore`](https://git-scm.com/docs/git-restore) çalışma ağacını hazırlık alanından geri yükler. Araç düzenlemelerini zaten hazırladıysa bu, kontrol noktanızı değil hazırlanmış sürümü geri getirir. `--staged --worktree` eklemek ikisini de son commit'ten sıfırlar. Zaten hazırlanmış yeni bir dosya bu komutla silinir, çünkü son commit onu içermez. Sizin commit'lemediğiniz düzenlemelerinizin de üzerine yazar; kontrol noktasının önce gelmesi bu yüzdendir.

### Yeni dosyalar

Geri yükleme izlenmeyen dosyaları kaldırmaz. [`git clean`](https://git-scm.com/docs/git-clean) kaldırır, hem de kalıcı olarak. Her zaman `git clean -nd` ile deneme çalıştırması yapın ve her adı okuyun. `-x` seçeneğini gelişigüzel eklemeyin: yok sayılan dosyaları da siler ve yerel ayarlar çoğu zaman oradadır.

### Silmek yerine kenara koyun

[`git stash push -u`](https://git-scm.com/docs/git-stash) izlenen değişiklikleri ve izlenmeyen dosyaları kaydeder, sonra klasörü temizler. `git stash pop` ile geri getirin. Pop bir çakışmaya denk gelirse Git stash girdisini saklar, böylece siz çözerken hiçbir şey düşmez.

### Commit'ler

[`git revert`](https://git-scm.com/docs/git-revert) önceki bir commit'i tersine çeviren yeni bir commit kaydeder. Temiz bir çalışma ağacı ister. Geçmişe yalnızca ekleme yapıldığından, zaten push'ladığınız işler için doğru seçimdir.

[`git reset --hard <commit>`](https://git-scm.com/docs/git-reset) dalı geri taşır ve izlenen dosyaların üzerine yazar. Commit'lenmemiş değişiklikler kaybolur. Kılavuz, izlenmeyen dosyaların da üzerine yazabileceği konusunda uyarır. Bunu yalnızca `git status` çıktısını kontrol ettiyseniz ve gerçekten istiyorsanız kullanın.

## Düşürdüğünüz bir commit'i kurtarın

Bir commit'i reset ile attıysanız [reflog](https://git-scm.com/docs/git-reflog) çıktısına bakın:

```bash
git reflog
git branch rescue "HEAD@{1}"
```

`HEAD@{1}`, HEAD'in bir hareket önce nerede olduğu anlamına gelir. Daha fazla hareketten sonra listeden doğru satırı seçin. Reflog klonunuza özeldir ve girdilerin süresi dolar; kılavuz varsayılan olarak ulaşılamayan girdiler için 30 gün, ulaşılabilenler için 90 gün belirtir. Commit'lerde yardımcı olur. Hiç commit'lemediğiniz işin yedeği değildir.

## Atılabilir bir depoda kanıtlayın

Bunu `undo_demo.py` olarak kaydedin. Python ve `git` programını gerektirir, yalnızca standart kitaplığı kullanır, çevrimdışı çalışır ve sonunda sildiği kendi geçici klasörünü oluşturur. Genel Git ayarlarınızı yok sayar ve projenize hiç dokunmaz.

```python
import os, shutil, subprocess, tempfile
from pathlib import Path

def demo():
    root = Path(tempfile.mkdtemp(prefix="git-undo-"))
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="Demo", GIT_AUTHOR_EMAIL="demo@example.invalid",
               GIT_COMMITTER_NAME="Demo", GIT_COMMITTER_EMAIL="demo@example.invalid")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(key, None)

    def git(*args):
        done = subprocess.run(["git", *args], cwd=root, env=env, check=True,
                              capture_output=True, text=True)
        return done.stdout.strip()

    def write(name, text):
        (root / name).write_text(text, encoding="utf-8")

    def read(name):
        return (root / name).read_text(encoding="utf-8")

    try:
        git("init", "-q")
        write(".gitignore", ".env\n")
        write("app.py", "VERSION = 1\n")
        write(".env", "KEY=original\n")
        git("add", "-A")
        git("commit", "-qm", "checkpoint")
        start = git("rev-parse", "HEAD")

        # 1. An uncommitted bad edit plus a new file
        write("app.py", "VERSION = 'broken'\n")
        write("extra.py", "junk = True\n")
        write(".env", "KEY=changed\n")
        git("restore", "--staged", "--worktree", "--", ".")
        assert read("app.py") == "VERSION = 1\n"
        assert (root / "extra.py").exists()
        print("restore: tracked file is back, new file is still there")
        print("clean preview:", git("clean", "-nd"))

        # 2. Park everything, including untracked files
        git("stash", "push", "-u", "-q", "-m", "agent attempt")
        assert not (root / "extra.py").exists()
        assert read(".env") == "KEY=changed\n"
        print("stash -u: new file parked, ignored .env untouched")
        git("stash", "pop", "-q")
        assert (root / "extra.py").exists()

        # 3. A bad commit, undone by a new commit
        write("app.py", "VERSION = 2\n")
        git("add", "-A")
        git("commit", "-qm", "agent change")
        bad = git("rev-parse", "HEAD")
        git("revert", "--no-edit", bad)
        assert read("app.py") == "VERSION = 1\n"
        assert not (root / "extra.py").exists()
        assert git("rev-list", "--count", "HEAD") == "3"
        print("revert: content undone, history now has 3 commits")

        # 4. reset --hard, then find the lost commit again
        tip = git("rev-parse", "HEAD")
        git("reset", "-q", "--hard", start)
        assert git("rev-parse", "HEAD@{1}") == tip
        git("branch", "rescue", "HEAD@{1}")
        assert git("rev-parse", "rescue") == tip
        print("reflog: the dropped commit is saved on branch 'rescue'")
        assert read(".env") == "KEY=changed\n"
        print("ignored .env was never restored by any step")
    finally:
        shutil.rmtree(root, ignore_errors=True)

demo()
```

`python3 undo_demo.py` çalıştırın. Başarılı bir çalıştırma şunu yazdırır:

```text
restore: tracked file is back, new file is still there
clean preview: Would remove extra.py
stash -u: new file parked, ignored .env untouched
revert: content undone, history now has 3 commits
reflog: the dropped commit is saved on branch 'rescue'
ignored .env was never restored by any step
```

Son satıra bakın. Betik `.env` dosyasını değiştirdi ve hiçbir adım eski değeri geri getirmedi, çünkü Git'te o değer hiç yoktu. Bir ayar dosyası önemliyse riskli bir oturumdan önce onu proje dışında bir yere kopyalayın.

## Git kontrol noktasının kapsamadıkları

- `.gitignore` içinde listelenen `.env` ya da yerel veritabanları gibi yok sayılan dosyalar.
- Genel yapılandırma dahil, depo klasörü dışındaki her şey.
- Komutların etkileri: veritabanı değişiklikleri, gönderilen e-postalar, yayımlanan sürümler, kurulan paketler.
- Başkalarının çekmiş olabileceği, zaten push'lanmış commit'ler.
- Sızmış bir gizli anahtar. Dosyayı silmek anahtarı yeniden güvenli yapmaz; anahtarı iptal edin.

Bunlarda savunma daha önce gelir. Aracın neleri çalıştırabileceğini sınırlayın ve gerçek kimlik bilgilerini ondan uzak tutun. Aracın okuduğu metin de onu yönlendirmeye çalışabilir; bunu [prompt injection](@guide:prompt-injection) sayfası açıklar. Genel alışkanlıklar [yapay zekayı güvenli kullanmak](@guide:safety) yazısında.

## Derine inin: yerleşik kontrol noktaları ve proje kuralları

Bazı araçlar kendi geri yükleme noktalarını tutar. Claude Code'un [checkpointing sayfası](https://code.claude.com/docs/en/checkpointing), `/rewind` komutunun dosya düzenleme araçlarıyla düzenlenen dosyaları geri yüklediğini söyler. Yalnızca kabuk komutlarıyla değiştirilen bir dosya izlenmez ve sayfa, kontrol noktalarının sürüm kontrolünün yerini tutmadığını belirtir. Diğer araçlar farklıdır; bir geri al düğmesine güvenmeden önce belgelerini okuyun.

Git kurallarınızı aracın okuduğu yere de yazabilirsiniz, örneğin "sormadan commit atma ya da push yapma". [CLAUDE.md ayarlama rehberi](@guide:claude-md-project-setup) bunun bir araçta nasıl yapıldığını gösterir. Talimat bir kilit değildir, bu yüzden sonrasında yine `git log` kontrol edin. [Claude Code özet kılavuzu](@res:claude-code) oturum komutlarını Git alışkanlıklarının yanında listeler.

## Sık sorulan sorular

### Bunun için GitHub gerekir mi?

Hayır. Buradaki her komut `git init` ile başlatılan yerel bir depoda çalışır. Uzak depo başka bir yerde kopya ekler; diskiniz bozulursa işe yarar, ama yalnızca push'ladıklarınızı içerir.

### restore, revert ve reset arasındaki fark nedir?

`restore` dosya içeriklerini değiştirir. `revert` önceki bir commit'i iptal eden yeni bir commit ekler. `reset` dal işaretçisini taşır ve `--hard` ile dosyalarınızın üzerine de yazar.

### Yapay zeka aracının Git komutları çalıştırmasına izin vermeli miyim?

`git status` ve `git diff` gibi okuma komutları düşük risklidir. `commit` iznini vermeden önce düşünün; `push`, `reset` ve `clean` konusunda katı olun, çünkü etkilerini geri almak daha zor ya da imkânsızdır.

### Kontrol noktası oluşturmayı unuttuysam değişiklikleri geri alabilir miyim?

Kısmen. İzlenen dosyalar son commit'e dönebilir, ama bu onlardaki kendi commit'lenmemiş çalışmanızı da siler. Hiçbir şey kaybolmasın diye önce `git stash push -u` çalıştırın, sonra gerekenleri seçip alın.
