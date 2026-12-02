# Claude Code Nedir? Yeni Başlayanlar İçin İlk Oturum

> Claude Code nedir, nasıl kurulur ve başlatılır, hangi komutlar ve alışkanlıklar önemlidir; dosyalarınızı düzenlerken güvende kalmanın yolları.

Claude Code, Anthropic'in kodlama asistanıdır. Bu rehber terminal sürümünü kullanıyor (masaüstü uygulamasında, web'de ve IDE'lerde de bulunur). Kodu sürekli sohbet penceresine yapıştırıp geri kopyaladığınız bir sohbet aracının aksine, **projenizi okuyabilir, dosyaları düzenleyebilir, komut ve test çalıştırabilir** ve ne yaptığını size anlatır; önemli işlemler için ise izin ister. Bu rehber, sakin ve verimli bir ilk oturum için bilmeniz gerekenleri anlatıyor. Özellikler ve komutlar zamanla değiştiği için resmî belgeleri esas kaynak olarak görün, bu yazıyı ise bir harita gibi kullanın.

## Claude Code nedir, ne değildir?

Claude Code, yazılım işlerine odaklanmış bir [yapay zeka ajanıdır](https://aistepguide.com/tr/guides/yapay-zeka-ajanlari/). Hedefinizi günlük dille anlatırsınız; hangi dosyaları açacağına, neyi değiştireceğine ve hangi komutları çalıştıracağına kendisi karar verir, işin bittiğini düşünene kadar bu döngüyü sürdürür.

Şu işlerde başarılıdır:

- tanımadığınız bir kod tabanını açıklamak
- belirtiyi tarif ettiğinizde bir hatayı düzeltmek
- küçük bir özellik eklemek veya test yazmak
- birçok dosyaya yayılan tekrarlı yeniden düzenlemeler (refactor)
- commit mesajı ve dokümantasyon taslağı hazırlamak

Bu yüzden onu bir sohbet kutusundan çok, projenizde yanınızda çalışan bir yardımcı olarak düşünmek en doğrusudur: işi hızlandırır, ama kararı ve sorumluluğu sizden almaz.

Doğru kodun garantisi **değildir**. Çıktısına, hızlı çalışan ama yeni başlamış bir meslektaşın işine yaklaştığınız gibi yaklaşın: faydalı, çoğu zaman doğru, ama her zaman gözden geçirmeye değer.

## Başlamadan önce

İhtiyacınız olanlar:

1. **Terminali olan bir bilgisayar** (macOS, Linux veya desteklenen bir kurulumla Windows).
2. **Bir proje klasörü**; ideal olarak Git ile sürüm kontrolü altında, böylece her değişikliği incelemek ve geri almak kolay olur.
3. **Claude Code'u kapsayan bir hesap.** [Hızlı başlangıca](https://code.claude.com/docs/en/quickstart) göre bir Claude aboneliği (Pro, Max, Ultra, Team veya Enterprise), bir Claude Console hesabı ya da desteklenen bir bulut sağlayıcısı. Planlar ve limitler değişir; güncel belgeleri kontrol edin.

Bu üç şey hazırsa ilk oturum için eksiğiniz yok demektir; özel bir donanım ya da karmaşık bir kurulum gerekmez. Yine de proje klasörünüzün neresinde çalıştığınızı bilmek, hatalı bir klasörde işlem yapma riskini ortadan kaldırır.

Git kullanmak tek başına en iyi güvenlik ağıdır. Başlamadan önce commit atarsanız her zaman karşılaştırabilir veya geri dönebilirsiniz.

## Kurulum ve başlatma

Kurulum yöntemi Anthropic'in resmî Claude Code sayfalarında anlatılır ve zaman içinde değişmiştir; yerel kurulum aracı ve npm paketi gibi seçenekler olmuştur. 2026-12-02 itibarıyla [hızlı başlangıç sayfası](https://code.claude.com/docs/en/quickstart) yerel yükleyiciyi önerilen yol olarak listeliyor; komutlar değiştiği için kopyalamadan önce orada doğrulayın. Kurulumdan sonra `claude --version` ile kontrol edin, sonra başlatın:

```
cd proje-klasorunuz
claude
```

İlk çalıştırmada oturum açma adımlarında size yol gösterilir. Sonrasında, isteklerinizi normal dilde yazabileceğiniz bir komut istemi görürsünüz.

## Adım adım ilk oturumunuz

### 1. Projeyi açıklamasını isteyin

Salt okunur başlayın. Şunu deneyin: "Bu projeye genel bir bakış ver: ne yapıyor, nasıl organize edilmiş ve nasıl çalıştırılır?" Bu, Claude Code'un dosyaları nasıl okuduğunu öğretir ve kod tabanınızı anlayıp anlamadığını gösterir.

### 2. `/init` komutunu çalıştırın

`/init` komutu projeyi analiz eder ve **CLAUDE.md** adında bir dosya oluşturur. Bu dosya projenin kalıcı talimatlarıdır: nasıl derlenir ve test edilir, kodlama kuralları, önemli klasörler ve "otomatik üretilen dosyaları asla düzenleme" gibi kurallar. Claude Code oturum başlarında bu dosyayı okur; yani kalıcı bir not defteri gibi çalışır. Dosyayı gözden geçirip düzenleyin. Kısa ve doğru notlar, uzun notlardan daha iyidir.

### 3. Tek bir küçük değişiklik yaptırın

Düşük riskli bir şey isteyin: "Tarihleri ayrıştıran fonksiyon için bir birim testi ekle" veya "Bu değişkenin adını proje genelinde değiştir." Neyi önerdiğini izleyin.

### 4. İzin isteklerini okuyun

Siz önceden izin vermediyseniz Claude Code dosya düzenlemeden veya komut çalıştırmadan önce sorar. Her isteği okuyun. Bir kez onaylayabilir, oturum boyunca onaylayabilir ya da reddedip bunun yerine ne istediğinizi anlatabilirsiniz. Silen, paket kuran, sistem ayarlarını değiştiren veya ağa dokunan komutlarda en dikkatli olun.

### 5. Sonucu kendiniz kontrol edin

Testleri çalıştırın. Farkı `git diff` ile okuyun. Anlamadığınız her şeyi Claude'dan açıklamasını isteyin. Değişiklik yanlışsa neyin yanlış olduğunu somut biçimde söyleyin.

## İlk öğrenilecek komutlar

Komutlar başına eğik çizgi konularak yazılır. Tam liste sürümler arasında değişir; kendi sürümünüzün sunduklarını görmek için `/help` yazın. Genellikle işe yarayanlar şunlardır:

| Komut | Ne işe yarar? |
| --- | --- |
| `/help` | Kullanılabilir komutları gösterir |
| `/init` | Proje için başlangıç CLAUDE.md dosyasını oluşturur |
| `/clear` | Konuşmayı temizler; yeni görev temiz başlar |
| `/compact` | Yer açmak için konuşmayı özetler |
| `/model` | Kullanılacak modeli seçer |

Terminaliniz ayrıca **plan moduna** geçmenize izin verebilir. Bu modda Claude bir plan önerir ve herhangi bir şeyi değiştirmeden önce onayınızı bekler. Büyük görevler için mükemmeldir. Güncel klavye kısayolu ve davranış için belgelere bakın.

## İyi çalışan istemler

[İstem yazma rehberimizdeki](https://aistepguide.com/tr/guides/prompt-nasil-yazilir/) her şey burada da geçerlidir. Kod için şunları ekleyin:

- **Hedef ve belirti**: "E-posta adresinde artı işareti olduğunda giriş 500 hatasıyla başarısız oluyor."
- **Nasıl doğrulanacağı**: "Değişiklikten sonra `tests/auth` içindeki testleri çalıştır."
- **Sınırlar**: "Herkese açık API'yi değiştirme" veya "Yalnızca `src/billing` içindeki dosyalara dokun."
- **Referans dosyalar**: İlgili dosya adlarını belirtin, böylece körlemesine aramak zorunda kalmaz.

İstemleriniz ne kadar somut olursa sonuç o kadar öngörülebilir olur. Belirsiz bir istek, Claude'un tahmin yürütmesine ve gereksiz dosyalara dokunmasına yol açabilir; somut bir istek ise hem işi kısaltır hem de farkı incelemenizi kolaylaştırır.

Büyük işlerde önce plan isteyin: "Değiştireceğin dosyaları içeren bir plan öner. Henüz hiçbir şeyi düzenleme."

## Bağlam ve maliyet yönetimi

Claude Code bir [bağlam penceresi](https://aistepguide.com/tr/guides/baglam-penceresi-nedir/) içinde çalışır ve uzun oturumlar bu pencereyi dosya içerikleri, komut çıktıları ve eski mesajlarla doldurur. Kullanım ayrıca planınız veya API faturanız üzerinden [token](https://aistepguide.com/tr/guides/yapay-zeka-token-nedir/) olarak sayılır. İşe yarayan alışkanlıklar:

- İlgisiz bir göreve geçerken `/clear` kullanın.
- Uzun bir görev sürerken geçmiş şişmişse `/compact` kullanın.
- CLAUDE.md dosyasını kısa tutun, çünkü sık yüklenir. Bu tür araçların arkasındaki sistemler, tekrarlanan bağlamı uygun maliyetli tutmak için [prompt caching](https://aistepguide.com/tr/guides/prompt-caching-nedir/) yöntemine dayanır; dolayısıyla sabit proje notları işinize yarar.
- "Her şeyi iyileştir" demek yerine belirli dosyalar üzerinde odaklı çalışma isteyin.

## Güvenlik kontrol listesi

- Git deposunda çalışın ve büyük değişikliklerden önce commit atın.
- API anahtarı gibi sırları, buna razı değilseniz aracın okuyabileceği dosyalarda tutmayın. Ortam değişkenleri ve bir sır yöneticisi kullanın, sır içeren dosyaları yok sayma listenize ekleyin.
- Onaylamadan önce komutları okuyun; özellikle `rm`, `sudo`, `curl | sh` veya paket kurulumu içerenleri.
- Riskli denemeleri ayrı bir dalda (branch) ya da projenin tek kullanımlık bir kopyasında yapın.
- Araç, issue veya web sayfası gibi güvenilmeyen içerikleri okurken dikkatli olun; bu içerikler onu yönlendirmeye çalışan metinler barındırabilir.
- Commit atmadan veya yayına almadan önce her farkı (diff) inceleyin.

Bu önlemlerin hiçbiri karmaşık değildir; hepsi birkaç saniyelik alışkanlıktır. Ama bir kez alışkanlık haline geldiklerinde, hem hatalardan hem de istenmeyen sürprizlerden sizi büyük ölçüde korurlar.

## Yeni başlayanların sık hataları

1. **Tek seferde çok şey istemek.** İşi küçük, test edilebilir adımlara bölün.
2. **CLAUDE.md dosyasını atlamak.** Notlar olmadan her oturumda aynı talimatları tekrarlarsınız.
3. **Okumadan her şeyi onaylamak.** İzin istekleri sizin kontrol noktanızdır.
4. **Test çalıştırmamak.** Asistan çalıştığını söyleyebilir. Siz doğrulayın.
5. **Hiç yeniden başlamamak.** Uzun ve karışmış oturumlar yoldan sapar. Temizleyin ve hedefi yeniden anlatın.

## Derinlemesine: bellek, izinler ve sınırlar

Bu rehber ilk oturum içindir. Araçları bağlamak için [MCP rehberine](https://aistepguide.com/tr/guides/mcp-nedir/) bakabilirsiniz.

**CLAUDE.md bağlamdır, zorlama değildir.** Anthropic'in [bellek dokümantasyonu](https://code.claude.com/docs/en/memory) dosyanın bağlam olarak ele alındığını söylüyor; modelin ne karar verdiğinden bağımsız olarak bir eylemi engellemek istiyorsanız bunun yerine bir hook ya da izin kuralı gerekir. Ayrıca her dosyayı yaklaşık 200 satırın altında tutmayı öneriyorlar. Başlangıç şablonu (köşeli parantezler yer tutucudur):

```markdown
# Proje notları
## Komutlar
- Test: [test komutunuz]
- Lint: [lint komutunuz]
## Kurallar
- [üretilen klasör]/ dizinini asla düzenleme
- Bağımlılık eklemeden önce sor
```

**İzin kuralları.** [İzin dokümantasyonu](https://code.claude.com/docs/en/permissions) izin ver (allow), sor (ask) ve reddet (deny) kurallarını anlatır; sıra reddet, sor, izin ver şeklinde denetlenir, yani reddetme her zaman kazanır. Dokümantasyonun kendi sözdizimine dayanan bir örnek (dosya konumu ve anahtarlar değişebilir, belgeye bakın):

```json
{
  "permissions": {
    "allow": ["Bash(npm run *)", "Bash(git commit *)"],
    "deny": ["Bash(git push *)", "Read(./.env)"]
  }
}
```

`*` işaretini alt komutun sonuna koyun: belge, `Bash(git * main)` kalıbının istemediğiniz git seçeneklerini de eşleştirdiği konusunda uyarıyor.

**Tuzaklar**

- Sorular dursun diye `Bash(git *)` gibi geniş bir kalıba izin vermek. Bu, her git alt komutuna izin verir.
- Sırları aracın okuyabileceği dosyalarda tutmak.
- Uzun oturumlar: belgeye göre her oturum taze bir bağlam penceresiyle başlar; kalıcı kurallar sohbette değil CLAUDE.md içinde durmalıdır.
- "Testler geçti" sözüne kendiniz çalıştırmadan güvenmek.

**Kurulum kontrolü.** [Hızlı başlangıç sayfası](https://code.claude.com/docs/en/quickstart), macOS, Linux ve WSL için bir yerel yükleyici (`curl -fsSL https://claude.ai/install.sh | bash`) ile Homebrew, WinGet ve Windows seçeneklerini listeliyor. `claude --version` ile doğrulayın. `curl | bash` uzak bir betiği çalıştırır; kuruluşunuzun politikası gerektiriyorsa önce betiği okuyun. Aynı sayfaya göre `Shift+Tab` izin modları arasında geçiş yapar.

**Bu öneriler ne zaman geçerli değil?** Terminal kullanmıyorsanız Claude Code masaüstü uygulamasında, web'de ve IDE entegrasyonlarında da bulunur; oradaki adımlar farklıdır. Ekibinizin yönetilen ayarları varsa yöneticinizin kuralları sizinkileri geçersiz kılabilir.

## Önemli çıkarımlar

- Claude Code, izninizle kodu okuyan, düzenleyen ve çalıştıran bir terminal ajanıdır.
- Git kullanın, salt okunur başlayın, `/init` çalıştırın ve önce küçük değişiklikler yapın.
- `/help`, `/clear`, `/compact`, `/model` komutlarını öğrenin; büyük işlerde plan modunu deneyin.
- Bağlam ve token bir bütçedir. Oturumları odaklı tutun.
- Farkları ve test sonuçlarını her zaman kendiniz inceleyin.

Temel bilgileri terminalinizin yanında tutmak için aşağıdaki ücretsiz [özet kılavuzu](https://aistepguide.com/tr/resources/claude-code-ozet-kilavuz/) indirin.

**Kaynaklar (kontrol: 2026-12-02)**

- [Claude Code hızlı başlangıç](https://code.claude.com/docs/en/quickstart)
- [Claude projenizi nasıl hatırlar (CLAUDE.md)](https://code.claude.com/docs/en/memory)
- [İzinleri yapılandırma](https://code.claude.com/docs/en/permissions)
- [Anthropic, Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)

## Sık sorulan sorular

### Claude Code kullanmak için kod yazmayı bilmem gerekir mi?

Temel aşinalık çok yardımcı olur, çünkü değişikliklerin doğru ve güvenli olup olmadığına siz karar verirsiniz. Yeni başlayanlar açıklama isteyerek öğrenmek için kullanabilir, ancak değişiklikleri küçük tutmalı ve gözden geçirmelidir.

### Claude Code ücretsiz mi?

Erişim, Anthropic'in güncel planlarına ve API fiyatlarına bağlıdır; bunlar değişir. Nelerin dahil olduğunu ve kullanım limitlerini resmî siteden kontrol edin.

### Claude Code projemi bozabilir mi?

Her araç gibi hata yapabilir. Sürüm kontrolü, izin istekleri ve testleri çalıştırmak sizin korumanızdır. Geri dönebilmek için büyük değişikliklerden önce commit atın.

### CLAUDE.md nedir?

Projenizde yer alan, Claude Code için talimat ve notlar içeren düz metin dosyasıdır; örneğin testlerin nasıl çalıştırılacağı veya hangi kurallara uyulacağı gibi. Herhangi bir belge gibi düzenleyebilirsiniz.

### Kod yazan bir sohbet botundan farkı nedir?

Sohbet botu size kopyalayacağınız metin verir. Claude Code ise projenizin içinde çalışır: dosyaları okur, düzenleme yapar, komut çalıştırır ve sonuçları bir döngü içinde kontrol eder; bu sırada size izin sorar.

---
AI Step Guide · https://aistepguide.com/tr/guides/claude-code-baslangic-rehberi/
