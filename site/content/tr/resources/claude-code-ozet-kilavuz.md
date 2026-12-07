---
id: claude-code
title: Claude Code İlk Oturum: Açıklamalı Örnek ve Özet Kılavuz
description: Gerçek komutlar ve eğik çizgi komutlarıyla açıklamalı bir ilk Claude Code oturumu, güvenli alışkanlıklar, kodlama görevleri için bir istem kalıbı ve yazdırılabilir bir kontrol listesi.
date: 2026-11-24
updated: 2026-12-02
verified: 2026-12-02
format: session-transcript
tags: claude code | eğik çizgi komutları | komut satırı | yeni başlayanlar | kodlama iş akışı
value: Her komutu resmi Claude Code belgeleriyle kontrol edilmiş, satır satır açıklamalı bir ilk oturum; ayrıca bir istem kalıbı ve güvenlik alışkanlıkları.
image: /img/resources/claude-code-cheat-sheet.svg
image_alt: claude komutunu, bir genel bakış sorusunu, bir planı, bir diff incelemesini ve bir commit'i gösteren açıklamalı terminal oturumu
---

İlk Claude Code oturumunuz yaklaşık on dakikada yapılabilir ve değerin büyük kısmı beş hamleden gelir: temiz bir Git deposunda başlamak, salt okunur bir soru sormak, düzenlemeden önce plan yapmak, küçük bir değişiklik yapmak ve diff'i okumak. Bu sayfa örnek bir oturumu satır satır gezer, sonra komutları ve alışkanlıkları bir özet kılavuzda toplar. Komutlar ve özellikler değişir, bu yüzden buradaki her komut 2026-12-02'de resmi belgelerle kontrol edildi.

![Açıklamalı ilk oturum: claude, genel bakış sorusu, /init, plan, küçük değişiklik, /diff, commit|Altı hamlede bir oturum, her biri aşağıda açıklanıyor.](/img/resources/claude-code-cheat-sheet.svg)

## Oturumdan önce

Bir terminale, bir projeye ve bir Claude aboneliğine, Console hesabına ya da desteklenen bir bulut sağlayıcıya ihtiyacınız var. Belgelerdeki hızlı başlangıç, her sistem için kurulum komutlarını listeler. macOS, Linux ve WSL'de yerel kurulum aracı şudur:

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version
```

`claude --version` bir sürüm numarası ve ardından `(Claude Code)` yazdırıyorsa kurulum çalışmıştır. Kabuğunuz komutun bulunamadığını söylüyorsa kurulum klasörü PATH'inizde değildir; belgelerde bunun için bir çözüm var. Bu sayfa dahil, her kopyadan önce güncel resmi talimatları tercih edin.

Sonra projenin temiz bir commit'i olan bir Git deposu olduğundan emin olun. Geri al düğmeniz odur.

```bash
cd ~/projects/shop-api
git status
```

## Açıklamalı oturum

Bu, **örnek amaçlı** bir oturumdur. Yanıtlar gerçek bir kayıt değil, kısaltılarak kendi sözcüklerimizle aktarıldı ve sizin çıktınız farklı olacaktır. Komutlar ise gerçektir. `>` ile başlayan satırlar Claude Code içinde yazdıklarınızdır. `#` ile başlayan satırlar bizim notlarımızdır.

```text
$ claude
# Starts interactive mode from the project folder. On first use
# it asks you to log in through the browser.

> what does this project do?
> where is the main entry point?
# Read-only questions first. Claude reads files as needed; you
# do not paste context. You learn whether it understood the repo
# before it can break anything.

> /init
# Creates a starting CLAUDE.md for the project. Open it and
# edit it: keep what is true and short, delete the rest.

> /plan fix the discount bug in checkout
# Enters plan mode with a task. Claude proposes steps and does
# not edit files yet. Read the plan. Say "step 2 is too broad,
# change only discount.py" before approving.

> Goal: apply_discount() should never return a negative total.
> Symptom: order of 20 with a 25 coupon returns -5.
> Files: shop/discount.py, tests/test_discount.py
> Boundaries: do not touch the payment module.
> Verify: run pytest tests/test_discount.py
# The prompt pattern from the cheat sheet below. Claude changes
# the code and runs the verification you named.

> /diff
# Shows the working-tree changes, including what Claude edited.
# Read them like a pull request from a new teammate.

> commit this with a short message
# Git in plain language. You can also run git yourself.

> /clear
# Starts a new conversation with empty context for the next,
# unrelated task. Bring the old one back with /resume.
```

Her hamlenin size kazandırdıkları:

1. **`claude`:** Geçerli klasörde bir oturum başlatır. Belgelerden varyantlar: `claude "task"` bir istemle başlar, `claude -p "query"` bir kez çalışıp çıkar, `claude -c` bu dizindeki son konuşmayı sürdürür, `claude -r` önceki bir konuşmaya kaldığı yerden devam eder.
2. **Salt okunur sorular:** Belgelerin kendi ilk örnekleri "bu proje ne yapıyor?" ve "klasör yapısını açıkla" sorularıdır. Yanıt yanlışsa asıl sorun CLAUDE.md dosyanız ya da klasör yapınızdır.
3. **`/init`:** Komut başvurusuna göre projeyi bir CLAUDE.md kılavuzuyla başlatır. CLAUDE.md, Claude için yazdığınız ve her oturumda yüklenen talimatlardır. Kısa ve doğru tutun.
4. **`/plan`:** İsteğe bağlı bir açıklamayla istemden plan moduna girer. Büyük ya da riskli işler için kullanın.
5. **İstem kalıbı:** Etiketli beş satır, tahminin çoğunu ortadan kaldırır.
6. **`/diff` ve testler:** Claude'un "bitti" demesi kanıt değildir. Belgelerin en iyi uygulamalar sayfası bunu açıkça söyler: Claude'a çalıştıracağı bir kontrol verin. O kontrol sizin testlerinizdir.

## İstem kalıbı

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Büyük işler için şunu ekleyin: "Önce bir plan öner. Henüz hiçbir şeyi düzenleme." Belgelerin ipucu da özünde aynı: net olun. "Kullanıcılar yanlış kimlik bilgileri girdikten sonra boş ekran görüyor, bu oturum açma hatasını düzelt", "hatayı düzelt"ten iyidir.

## Komut özet tablosu

| Komut | Ne yapar (komut başvurusuna göre) |
| --- | --- |
| `/help` | Kullanılabilir komutları gösterir |
| `/init` | Projeyi bir CLAUDE.md kılavuzuyla başlatır |
| `/plan [description]` | Plan moduna girer, isteğe bağlı olarak bir görevle |
| `/diff` | Çalışma ağacı değişikliklerini, Claude'un düzenlemeleri dahil, inceler |
| `/context` | Geçerli bağlam kullanımını renkli bir ızgara olarak gösterir |
| `/compact [instructions]` | Bağlamı boşaltmak için konuşmayı özetler |
| `/clear` | Boş bağlamla yeni bir konuşma başlatır |
| `/resume [session]` | Bir konuşmayı kimliği ya da adıyla sürdürür veya seçiciyi açar |
| `/rewind` | Konuşmayı ve/veya kodu daha önceki bir noktaya geri sarar |
| `/model [model]` | Modeli değiştirir ve yeni oturumlar için varsayılan olarak kaydeder |
| `/memory` | CLAUDE.md dosyalarını ve otomatik bellek ayarlarını düzenler |
| `/permissions` | Araçlar için izin ver, sor ve reddet kurallarını yönetir |

Size sunulan her şeyi görmek için `/` yazın; liste sürümünüze, eklentilerinize ve becerilerinize bağlıdır. Hızlı başlangıçtaki kısayollar: Tab tamamlar, yukarı ok geçmişi geri çağırır, `Shift+Tab` izin modları arasında geçiş yapar.

## Güvenlik alışkanlıkları

- **Önce commit yapın, deneyler için dal açın.** Böylece her kötü düzenleme bir `git restore` uzaklığında olur. `/rewind` ayrıca konuşma ve kod denetim noktalarını da geri alabilir.
- **İzin modunuzu bilin.** En iyi uygulamalar sayfası, yeni terminal oturumlarının, rutin eylemleri bir sınıflandırıcının onayladığı ve riskli olanları engellediği otomatik modda başladığını söyler; kuruluşunuz bunu değiştirebilir. Modu görmek ya da değiştirmek için `Shift+Tab` tuşuna basın. "Asla" kurallarınızı umuda değil, reddetme kurallarına koyun: `/permissions` kullanın.
- **Onaylamadan önce komutları okuyun**, özellikle silme, `sudo` ve kurulumlar için, size sorulduğunda.
- **Claude'un okuyabildiği dosyalarda gizli bilgi olmasın.** Ortam değişkenlerini kullanın ve gerçek anahtarları depodan uzak tutun.
- **Güvenilmeyen metne dikkat edin.** Sorunlar (issue), web sayfaları ve yapıştırılan günlükler yapay zekaya yönelik talimatlar içerebilir. Bunları veri olarak ele alın.
- **Commit yapmadan önce testleri çalıştırın ve `git diff` çıktısını okuyun.**

## Sık yapılan hatalar

- Kirli bir depoda başlamak, sonra hangi değişikliklerin Claude'a ait olduğunu bilememek.
- Kimsenin doğru tutmadığı devasa bir CLAUDE.md dosyasını düzenlemek.
- Tek bir küçük değişiklik yerine "her şeyi düzelt" istemek.
- İlgisiz görevler arasında bağlamı hiç temizlememek, böylece eski ayrıntıların yeni yanıtlara sızması.

## Derine inin

**Bağlam bir bütçedir:** Her oturum yeni bir bağlam penceresiyle başlar. Kullanımı görmek için `/context`, uzun bir işi özetlemek için `/compact` (odak talimatları verebilirsiniz) ve ilgisiz görevler arasında `/clear` kullanın. Belgeler, konuşmaların pencere dolmadan önce otomatik olarak da sıkıştırıldığını söyler; bu yüzden elle sıkıştırma, nelerin korunacağını yönlendirmek içindir.

**CLAUDE.md ile otomatik bellek:** CLAUDE.md sizindir: kodlama standartları, iş akışları, mimari. Otomatik bellek, Claude'un düzeltmelerinizden kendi yazdığı notlardır. Kapsamlar ve yükleme sınırları için bellek belgelerine ve [CLAUDE.md kurulum rehberimize](@guide:claude-md-project-setup) bakın.

**İstisnası olamayacak kurallar**, istemlerde değil, reddetme kurallarında, sanal alanda (sandbox) ya da kancalarda (hooks) yer almalıdır. Bir modelin muhakemesi yanlış olabilir; belgeler bunu otomatik modun kendisi için de söyler.

**Bu ne zaman geçerli değil?** Bu sayfa terminal komut satırı arayüzünü kapsar. Masaüstü, web ve IDE sürümlerinin düzeni farklıdır. Ayrıca planlar, kullanılabilirlik ve varsayılanlar hesaba ve kuruluşa göre değişir.

## Sık sorulan sorular

### Önce Git bilmem gerekir mi?
Commit yapmaya ve bir diff'e bakmaya yetecek kadar. Geri alabilmek için başlamadan önce commit yapın ve anlamadığınız her Git komutunu Claude'a açıklatın.

### `/clear` ile `/compact` arasındaki fark nedir?
`/clear`, boş bağlamla yeni bir konuşma başlatır. `/compact` aynı konuşmayı korur ama yer açmak için özetler. İlgisiz görevler arasında `/clear`, uzun tek bir görevin içinde `/compact` kullanın.

### Temizlediğim bir konuşmayı nasıl geri getiririm?
`/resume` kullanın ya da `claude -r` ile başlayın. `claude -c`, geçerli dizindeki en son konuşmayı sürdürür.

### Komut çalıştırmasına izin vermek güvenli mi?
İzin moduna ve reddetme kurallarınıza bağlıdır. Onaylamanız istenen şeyi okuyun, gizli bilgileri erişim dışında tutun ve commit yapmadan önce diff'i ve testleri gözden geçirin.

### Komut listem neden bu sayfadakinden farklı?
Komutlar sürüme, platforma, plana, eklentilere ve becerilere göre değişir. Gerçek liste için oturumunuzda `/help` ya da `/` yazın.

## Kaynaklar

Son doğrulama: 2026-12-02.

- [Claude Code docs: Quickstart](https://code.claude.com/docs/en/quickstart)
- [Claude Code docs: Commands reference](https://code.claude.com/docs/en/commands.md)
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices.md)
- [Claude Code docs: How Claude remembers your project (CLAUDE.md)](https://code.claude.com/docs/en/memory)

## İlgili yazılar

- [Claude Code rehberi](@guide:claude-code)
- [CLAUDE.md proje kurulumu](@guide:claude-md-project-setup)
- [Bağlam pencereleri açıklandı](@guide:context)
- [Bir yapay zeka modeli seçmek](@guide:choosing-an-ai-model)
- [MCP açıklandı](@guide:mcp)

## Yazdırılabilir kontrol listesi {#print}

### İlk oturum

- [ ] Proje bir Git deposunda ve commit edilmiş durumda.
- [ ] Claude Code'u resmi, güncel talimatlarla kurdum.
- [ ] Proje klasöründen `claude` ile başlattım.
- [ ] Önce projenin salt okunur bir genel bakışını istedim.
- [ ] `/init` komutunu çalıştırdım ve oluşan CLAUDE.md dosyasını düzenledim.
- [ ] Tek bir küçük değişiklik yaptım ve diff'i gözden geçirdim.

### Komutlar (güncel liste için `/help` yazın)

| Komut | Kullanım |
| --- | --- |
| `/help` | Komutları listeler |
| `/init` | Başlangıç CLAUDE.md dosyasını oluşturur |
| `/clear` | Yeni bir görev için sıfırdan başlar |
| `/compact` | Uzun bir oturumu özetler |
| `/model` | Bir model seçer |

### Kod için istem kalıbı

```text
Goal: [what should work]
Symptom or context: [what happens now]
Files: [relevant paths]
Boundaries: [what not to touch]
Verify: [which tests or commands to run]
```

Büyük işler için şunu ekleyin: "Önce bir plan öner. Henüz hiçbir şeyi düzenleme."

### Güvenlik

- [ ] Büyük değişikliklerden önce commit yapın; deneyler için bir dal kullanın.
- [ ] Onaylamadan önce her komutu okuyun, özellikle silme, sudo ve kurulumları.
- [ ] Aracın okuyabildiği dosyalarda gizli bilgi olmasın; ortam değişkenlerini kullanın.
- [ ] Commit yapmadan önce testleri çalıştırın ve `git diff` çıktısını okuyun.
- [ ] Sorunlardan (issue) ve web sayfalarından gelen güvenilmeyen metne dikkat edin.

### Bağlamı yalın tutun

- [ ] İlgisiz görevler arasında `/clear`.
- [ ] Uzun bir görevin geçmişi şiştiğinde `/compact`.
- [ ] CLAUDE.md dosyasını kısa ve doğru tutun.

Komutlar ve özellikler değişir. Esas alınacak kaynak resmi belgelerdir.
