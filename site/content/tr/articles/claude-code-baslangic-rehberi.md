---
id: claude-code
title: Claude Code Mini Proje: İlk Güvenli Oturumunuz
description: Kurulumdan incelenmiş ve test edilmiş bir değişikliğe kadar 45 dakikalık Claude Code mini projesi; kilometre taşları, izinler ve "olmadı" bölümüyle.
date: 2026-11-24
order: 7
resource: claude-code
related: agents, context, prompts
value: Doğrulanmış bir kurulum yolu, bir CLAUDE.md şablonu ve öncelik sıralarıyla birlikte izin verme/reddetme kuralları.
sources: Claude Code hızlı başlangıç|https://code.claude.com/docs/en/quickstart;;Claude projenizi nasıl hatırlar (CLAUDE.md)|https://code.claude.com/docs/en/memory;;İzinleri yapılandırma|https://code.claude.com/docs/en/permissions;;Claude Code komutları başvurusu|https://code.claude.com/docs/en/commands
verified: 2026-12-06
updated: 2026-12-10
format: mini-project
opening: generic-you-situation
---

Terminal açık, önünüzde yarı yarıya anladığınız bir kod klasörü var. Bir kodlama asistanının projeyi okuyabildiğini, dosyaları değiştirip testleri çalıştırabildiğini duydunuz ve işinizi riske atmadan denemek istiyorsunuz. Bu mini proje tam o an için hazırlandı. Yaklaşık 45 dakikada Claude Code'u kuracak, bir projeyi anlattıracak, küçük ve test edilmiş bir değişiklik yaptıracak ve sonucu kendiniz inceleyeceksiniz. Özellikler ve komutlar zamanla değiştiği için esas kaynak resmî belgelerdir; bu yazıyı bir harita olarak kullanın.

**Ortaya çıkacak şey:** atılabilir bir Git deposunda küçük ve test edilmiş bir değişiklik, kısa bir CLAUDE.md ve iki izin kuralı.

**Süre:** 30-60 dakika. **Gerekenler:** bir terminal (macOS, Linux ya da desteklenen bir kurulumla Windows), Git ve Claude Code'u kapsayan bir hesap. [Hızlı başlangıç sayfasına](https://code.claude.com/docs/en/quickstart) göre bu, bir Claude aboneliği (Pro, Max, Ultra, Team veya Enterprise), bir Claude Console hesabı ya da desteklenen bir bulut sağlayıcısı demek. Planlar ve sınırlar değiştiği için güncel sayfaya bakın.

## Projeyi kilometre taşı kilometre taşı kurun

### Kilometre taşı 0: güvenli bir deneme alanı (5 dk)

Bozulmasına gönlünüzün razı olduğu küçük bir proje seçin: yan projenizin bir kopyası ya da tek bir fonksiyon ve tek bir test içeren yeni bir klasör. Git altına alıp commit atın; böylece her değişikliği incelemek ve geri almak kolay olur.

```
git status          # "nothing to commit, working tree clean" demeli
git switch -c claude-deneme
```

**Beklenen sonuç:** yeni bir dalda temiz bir çalışma ağacı. `git status` değişiklik gösteriyorsa önce commit atın ya da stash'leyin.

### Kilometre taşı 1: kurulum ve başlatma (10 dk)

2026-12-06 itibarıyla [hızlı başlangıç](https://code.claude.com/docs/en/quickstart) macOS, Linux ve WSL için yerel yükleyiciyi (`curl -fsSL https://claude.ai/install.sh | bash`) önerilen yol olarak listeliyor; Homebrew, WinGet ve Windows seçenekleri de var. Komutlar değişebildiği için kopyalamadan önce o sayfayı doğrulayın. `curl | bash` uzak bir betiği çalıştırır; kuruluşunuzun politikası gerektiriyorsa önce betiği okuyun.

```
claude --version
cd proje-klasorunuz
claude
```

**Beklenen sonuç:** bir sürüm numarası yazılır; ilk çalıştırmada oturum açma adımları size yol gösterir, ardından isteklerinizi günlük dille yazabileceğiniz bir komut istemi görürsünüz.

### Kilometre taşı 2: salt okunur tur (5 dk)

Şunu yazın: "Bu projeye genel bir bakış ver: ne yapıyor, nasıl organize edilmiş ve nasıl çalıştırılır?" Hem kod tabanınızı anlayıp anlamadığını hem de dosyaları nasıl okuduğunu görürsünüz. Diskte hiçbir şey değişmemeli.

**Beklenen sonuç:** sade bir özet. `git status` ile ağacın hâlâ temiz olduğunu doğrulayın.

### Kilometre taşı 3: CLAUDE.md oluşturma (5 dk)

`/init` komutunu çalıştırın. Proje analiz edilir ve derleme ile test komutlarını, kuralları ve önemli klasörleri içeren bir **CLAUDE.md** yazılır. Dosyayı açıp yanlış ya da belirsiz her şeyi silin. Anthropic'in [bellek belgeleri](https://code.claude.com/docs/en/memory) dosyanın zorlama değil bağlam olarak ele alındığını söylüyor ve her dosyayı yaklaşık 200 satırın altında tutmayı öneriyor. Başlangıç şablonu (köşeli parantezler yer tutucudur):

```markdown
# Proje notları
## Komutlar
- Test: [test komutunuz]
- Lint: [lint komutunuz]
## Kurallar
- [üretilen klasör]/ dizinini asla düzenleme
- Bağımlılık eklemeden önce sor
```

**Beklenen sonuç:** proje kökünde kısa bir CLAUDE.md ve gerçekten testlerinizi çalıştıran bir komut.

### Kilometre taşı 4: önce plan, sonra küçük bir değişiklik (10 dk)

Düşük riskli bir iş seçin: "Tarihleri ayrıştıran fonksiyon için bir birim testi ekle." Önce plan isteyin: "Değiştireceğin dosyaları içeren bir plan öner. Henüz hiçbir şeyi düzenleme." Terminaliniz Claude'un plan önerip onayınızı beklediği bir plan modu sunabilir; hızlı başlangıca göre `Shift+Tab` izin modları arasında geçiş yapar. Sonra onaylayın.

İyi bir istemin dört parçası vardır: hedef ve belirti ("E-posta adresinde artı işareti olduğunda giriş 500 hatasıyla başarısız oluyor"), nasıl doğrulanacağı ("`tests/auth` içindeki testleri çalıştır"), sınırlar ("Yalnızca `src/billing` içindeki dosyalara dokun") ve ilgili dosya adları. Ayrıntısı [istem yazma rehberimizde](@guide:prompts).

Her izin isteğini okuyun. Bir kez onaylayabilir, oturum boyunca onaylayabilir ya da reddedip ne istediğinizi anlatabilirsiniz. Silen, paket kuran, sistem ayarlarını değiştiren veya ağa dokunan komutlarda en dikkatli olun.

**Beklenen sonuç:** anladığınız bir plan, ardından yalnızca beklediğiniz dosyalara dokunan küçük bir fark (diff).

### Kilometre taşı 5: doğrulamayı kendiniz yapın (5 dk)

```
git diff
[test komutunuz]
```

Farkı okuyun. "Testler geçti" sözüne güvenmek yerine testleri kendiniz çalıştırın. Anlamadığınız her şeyin açıklamasını isteyin; yanlışsa neyin yanlış olduğunu somut söyleyin.

**Beklenen sonuç:** testler kendi terminalinizde geçiyor ve değişen her satırı açıklayabiliyorsunuz. Sonra deneme dalınıza `git commit` atın.

### Kilometre taşı 6: iki kural sabitleyin (5 dk)

[İzin belgeleri](https://code.claude.com/docs/en/permissions) izin ver (allow), sor (ask) ve reddet (deny) kurallarını anlatır; denetim sırası reddet, sor, izin ver şeklindedir, yani reddetme her zaman kazanır. Belgenin kendi sözdizimine dayanan bir örnek (dosya konumu ve anahtarlar değişebilir, belgeye bakın):

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

`*` işaretini alt komutun sonuna koyun: belge, `Bash(git * main)` kalıbının istemediğiniz git seçeneklerini de eşleştirdiği konusunda uyarıyor.

**Beklenen sonuç:** rutin komutlar artık sormuyor; push ve `.env` okuma ise engelli kalıyor.

## Yanıtı denetlenebilen bir alıştırma: yalnızca örnekleri geçen bir düzeltmeyi yakalayın

Deneyecek bir projeniz henüz yok mu? Bunu kullanın. Bir tutarı (tam sayı) birkaç kişi arasında bölen bir fonksiyon kalanı kaybediyor: 100'ü 3'e bölünce 33'lük üç pay çıkıyor. `split_v1` fonksiyonunu bir dosyaya kaydedin, commit edin ve Claude Code'a şunu söyleyin:

```
split_v1 kişi başına bir pay döndürmeli, payların toplamı özgün tutara eşit olmalı ve paylar en fazla 1 farklı olabilmeli.
Her örnek için ayrı değil, birçok toplam ve birçok kişi sayısı için testler yaz. Yalnızca bu dosyayı düzenle.
```

Aşağıdaki kodu çalıştırdık. Üç sürümün tamamı elle yazıldı, **Claude çıktısı değildir**: özgün sürüm, yalnızca örneği yamayan bir "düzeltme" ve doğru bir düzeltme.

```python
def split_v1(total, people):            # özgün, hatalı
    return [round(total / people)] * people

def split_v2(total, people):            # yalnızca örneği geçen "düzeltme"
    if (total, people) == (100, 3):
        return [34, 33, 33]
    return [round(total / people)] * people

def split_v3(total, people):            # doğru düzeltme
    share, rest = divmod(total, people)
    return [share + 1] * rest + [share] * (people - rest)

def correct(fn, total, people):
    out = fn(total, people)
    return len(out) == people and sum(out) == total and max(out) - min(out) <= 1

for name, fn in [("v1", split_v1), ("v2", split_v2), ("v3", split_v3)]:
    examples = correct(fn, 100, 4) and correct(fn, 100, 3)
    bad = sum(not correct(fn, t, n) for t in range(501) for n in range(1, 13))
    print(name, "| 2 örnek:", "geçti" if examples else "kaldı", "| hatalı durum:", bad, "/", 501 * 12)
```

```
v1 | 2 örnek: kaldı | hatalı durum: 4452 / 6012
v2 | 2 örnek: geçti | hatalı durum: 4451 / 6012
v3 | 2 örnek: geçti | hatalı durum: 0 / 6012
```

Ders `v2` satırında: iki örneği de geçiyor ama çok sayıda girdide hâlâ yanlış. Yalnızca örnek verip sonra testlerin geçip geçmediğini sorarsanız `v2` ile `v3`'ü ayırt edemezsiniz. **Özellikleri** belirtin (toplam değişmez, paylar en fazla 1 farklıdır), Claude'un yazdığı fonksiyonu `split_v3` yerine yapıştırın ve kendiniz çalıştırın.

## Olmadı: hızlı çözümler

- **Kurulumdan sonra `claude` bulunamıyor.** Yeni bir terminal açın ki yol (PATH) güncellensin, sonra `claude --version` komutunu hızlı başlangıçla karşılaştırın.
- **İstediğinizden fazla dosyayı düzenliyor.** Reddedin, sınırı yeniden söyleyin ("yalnızca `src/billing`") ve önce plan isteyin.
- **Testler geçti diyor ama sizde patlıyor.** Terminalinize inanın. Hatayı yapıştırıp düzeltme isteyin.
- **Uzun oturumda cevaplar sapıyor.** Yeni görevde `/clear`, uzun görevde `/compact` kullanın; bu, [bağlam penceresi](@guide:context) alışkanlıklarının parçasıdır.
- **İzin soruları bitmiyor.** `Bash(git *)` gibi geniş bir kurala sığınmayın; her git alt komutuna izin verir.

## Derine inin: bellek, maliyet ve sınırlar

Claude Code, uzun oturumlarda dosya içerikleri ve komut çıktılarıyla dolan bir bağlam penceresinde çalışır; kullanım da planınız ya da API faturanız üzerinden [token](@guide:tokens) olarak sayılır. CLAUDE.md dosyasını kısa tutun, çünkü sık yüklenir; bu tür araçların arkasındaki sistemler tekrarlanan bağlamı uygun maliyetli tutmak için [prompt caching](@guide:caching) yöntemine dayanır. Belgeye göre her oturum taze bir bağlam penceresiyle başlar; kalıcı kurallar sohbette değil CLAUDE.md içinde durmalıdır. Claude Code, yazılım işine uzmanlaşmış bir [yapay zeka ajanıdır](@guide:agents); CLAUDE.md'nin tam anlatımı için [CLAUDE.md proje kurulumu](@guide:claude-md-project-setup), araçları bağlamak için [MCP rehberi](@guide:mcp) sayfalarına bakın.

**Güvenlik alışkanlıkları:** sırları aracın okuyabileceği dosyalarda tutmayın; ortam değişkenlerini ve yok sayma listelerini kullanın. Issue ya da web sayfası gibi güvenilmeyen içeriklere dikkat edin, çünkü aracı yönlendirmeye çalışan metin barındırabilirler. Riskli denemeleri bir dalda yapın.

**Bu ne zaman geçerli değil?** Terminal kullanmıyorsanız Claude Code masaüstü uygulamasında, web'de ve IDE entegrasyonlarında da bulunur; oradaki adımlar farklıdır. Ekibinizin yönetilen ayarları varsa yöneticinizin kuralları sizinkileri geçersiz kılabilir. Çıktıya, hızlı çalışan bir genç meslektaşın işi gibi yaklaşın: faydalı, çoğu zaman doğru, ama her zaman gözden geçirmeye değer.

Temel bilgileri terminalinizin yanında tutmak için aşağıdaki ücretsiz [özet kılavuzu](@res:claude-code) indirin.

## Önemli çıkarımlar

- Bir Git dalında çalışın, salt okunur başlayın, `/init` çalıştırın, sonra tek bir küçük değişiklik yapın.
- Düzenlemeden önce plan isteyin ve her izin isteğini okuyun.
- Doğrulamayı kendi `git diff` çıktınızla ve kendi test çalıştırmanızla yapın.
- Reddetme kuralları kazanır; soruları susturmak için geniş izin kalıpları yazmayın.
- Oturumları odaklı tutun: görevler arasında `/clear`, uzun işlerde `/compact`.

**Kaynaklar (kontrol: 2026-12-06)**

- [Claude Code hızlı başlangıç](https://code.claude.com/docs/en/quickstart)
- [Claude projenizi nasıl hatırlar (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [İzinleri yapılandırma](https://code.claude.com/docs/en/permissions)
- [Claude Code komutları başvurusu](https://code.claude.com/docs/en/commands)

## Sık sorulan sorular

### Claude Code kullanmak için kod yazmayı bilmem gerekir mi?

Temel aşinalık çok yardımcı olur, çünkü değişikliklerin doğru ve güvenli olup olmadığına siz karar verirsiniz. Yeni başlayanlar açıklama isteyerek öğrenmek için kullanabilir, ancak değişiklikleri küçük tutmalı ve gözden geçirmelidir.

### Claude Code ücretsiz mi?

Erişim, Anthropic'in güncel planlarına ve API fiyatlarına bağlıdır; bunlar değişir. Nelerin dahil olduğunu ve kullanım sınırlarını resmî siteden kontrol edin.

### Claude Code projemi bozabilir mi?

Her araç gibi hata yapabilir. Sürüm kontrolü, izin istekleri ve testleri çalıştırmak sizin korumanızdır. Geri dönebilmek için büyük değişikliklerden önce commit atın.

### CLAUDE.md nedir?

Projenizde yer alan, Claude Code için talimat ve notlar içeren düz metin dosyasıdır; örneğin testlerin nasıl çalıştırılacağı veya hangi kurallara uyulacağı gibi. Herhangi bir belge gibi düzenleyebilirsiniz.

### Kod yazan bir sohbet botundan farkı nedir?

Sohbet botu size kopyalayacağınız metin verir. Claude Code ise projenizin içinde çalışır: dosyaları okur, düzenleme yapar, komut çalıştırır ve sonuçları bir döngü içinde kontrol eder; bu sırada size izin sorar.
