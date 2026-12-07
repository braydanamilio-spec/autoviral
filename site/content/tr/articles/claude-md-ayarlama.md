---
id: claude-md-project-setup
title: Claude Code CLAUDE.md Ayarlama: Uygulamalı Rehber
description: Claude Code'da CLAUDE.md dosyasını ayarlayın, proje kurallarınız her oturumda hatırlansın. Dosya nereye konur, ne yazılır, nelerden kaçınılır.
date: 2027-01-12
publish_at: 2027-01-12T06:00
order: 120
category: agents-tools
tags: Claude Code|CLAUDE.md|proje kurulumu
tagkeys: claude-code|claude-md|project-setup
flow: /init çalıştırın>Taslağı kırpın>Kural ekleyin>Dosya içe aktarın>Sık gözden geçirin
glance: En uygun=Tekrarlanan proje talimatları|Hedef=Kısa ve belirli|Unutmayın=Bu bağlamdır, zorlama değil
anchors: CLAUDE.md|Claude Code CLAUDE.md ayarlama|CLAUDE.md dosyası|Claude Code proje kurulumu
sources: How Claude remembers your project (Claude Code docs)|https://code.claude.com/docs/en/memory;;Claude Code overview|https://code.claude.com/docs/en/overview;;Model Context Protocol|https://modelcontextprotocol.io;;Building effective agents (Anthropic)|https://www.anthropic.com/research/building-effective-agents
related: claude-code, context, claude-code-vs-codex-copilot, mcp-server-tutorial, ai-agents-examples
level: Orta düzey
verified: 2026-12-02
format: teardown
opening: number-from-a-source
value: Doğrulanabilir kurallardan oluşan bir CLAUDE.md şablonu, yola bağlı bir kural dosyası ve neyin CLAUDE.md'ye, neyin kurallara, izinlere ya da hook'lara ait olduğunu gösteren bir karar tablosu; dosyaya gerçekten uyulduğunu kanıtlayan bir testle birlikte.
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Claude Code belgeleri her CLAUDE.md dosyasını yaklaşık 200 satırın altında tutmanızı öneriyor, çünkü uzun dosyalar daha fazla bağlam tüketir ve talimatlara uyumu azaltabilir ([bellek belgeleri](https://code.claude.com/docs/en/memory)). Bu sınırı aşan dosyaların çoğu tek bir büyük hata yüzünden bozulmaz. Onlarca küçük, makul görünen satır yüzünden bozulur.

Bu yüzden bu yazıda bir genel bakış daha sunmak yerine bir dosyayı söküp inceliyoruz. Aşağıda **örnek** olarak işaretlenmiş gerçekçi bir dosya var (bu yazı için biz yazdık; gerçek bir projeden alınmadı). Onu satır satır ayırıyor, sonra onarılmış hâlini gösteriyoruz. Araçla yeni tanışıyorsanız [Claude Code başlangıç rehberimizle](@guide:claude-code) ve resmi [genel bakış](https://code.claude.com/docs/en/overview) sayfasıyla başlayın.

## Örnek: iyi görünen ama iyi olmayan bir CLAUDE.md

```markdown
# Uygulamam
Bu bir web uygulaması. TypeScript, React ve Node arka ucu kullanır.
Temiz kodu severiz. İyi kod yaz ve dikkatli ol.
Projede şu dosyalar var: src/index.ts, src/app.tsx, src/api/users.ts, ... (40 satır daha)
Her zaman sekme kullan. Asla sekme kullanma. (stil rehberine bak)
Testler: npm test
Staging veritabanı parolası hunter2.
Lütfen generated klasörüne dokunma, gerçekten önemli!!!
Kimlik doğrulama için aşağıdaki uzun yazıya bak.
(yapıştırılmış 180 satırlık kimlik doğrulama tasarım yazısı)
```

Burada kötü niyetli hiçbir şey yok. Her satırı birisi iyi bir nedenle eklemiş. Şimdi inceleyelim.

## Satır satır: sorun ne ve neden zarar veriyor

| Örnek satır | Sorun | Neden zarar verir |
| --- | --- | --- |
| "TypeScript, React ve Node arka ucu kullanır." | Claude bunu koddan okuyabilir | Bağlam harcar, bilgi eklemez |
| "İyi kod yaz ve dikkatli ol." | Doğrulanamaz | Claude dahil kimse uyulup uyulmadığını anlayamaz |
| Tüm dosyaların listesi | Depoyu kopyalar | Hızla eskir; belgelere göre `/doctor` budaması dizin yapılarını ve Claude'un kod tabanından çıkarabileceği diğer içeriği siler |
| "Her zaman sekme kullan. Asla sekme kullanma." | Çelişki | Belgeler Claude'un ikisinden birini seçebileceği konusunda uyarır |
| "Veritabanı parolası hunter2" | Commit edilen dosyada sır | Sürüm kontrolüne girer; ortam değişkenleri veya izin kuralları kullanın |
| "Lütfen generated klasörüne dokunma!!!" | Metin olarak yazılmış katı kural | Belgeler CLAUDE.md'yi zorlama değil bağlam sayar |
| "(180 satırlık yazı)" | Satır içinde uzun açıklama | Dosyayı 200 satır ölçüsünün ötesine iter; bağlantı verin ya da içe aktarın |

Tablonun çoğunu belgelerdeki iki bilgi açıklıyor. Birincisi, CLAUDE.md **zorlanan bir yapılandırma değil, bağlamdır**; asla olmaması gereken eylemler için hook'lara ve izinlere yönlendiriyorlar. İkincisi, **belirli ve kısa olan en iyi çalışır**: talimat ne kadar net olursa o kadar tutarlı uyulur. [Bağlam penceresi](@guide:context) yazımız her fazladan satırın neden maliyeti olduğunu, [token rehberi](@guide:tokens) ise bu maliyetin neden her oturumda tekrarlandığını anlatıyor.

### Sonrası: onarılmış dosya

```markdown
# <Proje adı>
<!-- Bakımcı notu: blok düzeyindeki HTML yorumları yüklemeden önce çıkarılır, bu yüzden bağlam harcamaz -->

## Komutlar
- Kurulum: `<npm ci>`   Test: `<npm test>`   Lint: `<npm run lint>`

## Kurallar
- Bir görevin bittiğini söylemeden önce testleri ve lint'i çalıştır.
- `<src/generated/>` klasörünü düzenleme; `<npm run codegen>` ile yeniden üret.
- Yeni bir bağımlılık eklemeden önce sor.
- TypeScript strict modunu kullan; API işleyicileri `src/api/` içinde durur.

## Daha fazla ayrıntı
@docs/architecture.md
```

Ayakta kalan her satır ya kontrol edilebilir ("testler çalıştı mı?"), ya Claude'un tahmin edemeyeceği bir şeydir, ya da daha uzun bir dosyayı işaret eder. Açılı parantezli kısımları değiştirin ve doğrulayamadığınız satırları silin.

İçe aktarma bedavaya gelmez. `@path/to/file` sözdizimi, içe aktarılan dosyayı onu aktaran dosyayla birlikte bağlama ekler; dolayısıyla belgelerin açıkça belirttiği gibi düzeni iyileştirir ama bağlam maliyetini düşürmez. Bir yolu yalnızca anmak istiyorsanız ters tırnak içine alın.

### Düzeltilen her satır nerede durmalı

Örnekteki satırların birkaçı aslında yanlış yerdeydi. Bu tablo bellek belgelerini izliyor.

| Yapmak istediğiniz | Kullanın | Neden |
| --- | --- | --- |
| Komutları ve kuralları ekiple paylaşmak | Proje `CLAUDE.md` dosyası (`./CLAUDE.md` veya `./.claude/CLAUDE.md`) | Her oturumda yüklenir, git ile sürümlenir |
| Kişisel tercihleri tüm projelerde korumak | `~/.claude/CLAUDE.md` | Her yerde geçerli |
| Kişisel sandbox adresleri veya test verisi tutmak | `CLAUDE.local.md`, gitignore'da | Özeldir, CLAUDE.md gibi yüklenir |
| Şirket genelinde standart koymak | Yönetilen ilke dosyası | BT tarafından ayarlanır |
| Kuralları yalnızca bazı dosyalara uygulamak | `paths` alanlı `.claude/rules/*.md` | Yalnızca Claude eşleşen dosyalara dokununca yüklenir |
| Bir şeyin asla olmamasını güvenceye almak | İzin kuralı veya hook | Model yargısıyla değil, istemci tarafından zorlanır |

Çalışma dizininizdeki ve üst dizinlerdeki dosyalar oturum başında, alt dizin dosyaları ise gerektiğinde yüklenir. Birbirini ezmez, birleştirilir; bu yüzden üst dizindeki dosya, kullanıcı dosyanız ve iç içe bir dosya sessizce birbiriyle çelişebilir.

`.claude/rules/api.md` olarak kaydedilen, yola bağlı bir kural:

```markdown
---
paths:
  - "src/api/**/*.ts"
---
- Her uç nokta girdiyi doğrular ve standart hata biçimini döndürür.
```

Ve "lütfen dokunma!!!" yerine geçen izin kuralı. Bu kural bir sır dosyasının okunmasını engeller; güvenmeden önce güncel sözdizimi için [genel bakış](https://code.claude.com/docs/en/overview) sayfasından ulaşılan resmi belgelerin izinler bölümüne bakın.

```json
{ "permissions": { "deny": ["Read(./.env)"] } }
```

## Kendi dosyanızda uygulayın

1. Projenizi bir terminalde açın ve Claude Code'u başlatın.
2. `/init` çalıştırın. Belgelere göre kod tabanını inceleyip komutları ve kuralları taslak hâline getirir; CLAUDE.md zaten varsa üzerine yazmak yerine iyileştirme önerir.
3. İnceleme tablosunu taslağa uygulayın: bariz olanları silin, çelişkileri giderin, sırları çıkarın.
4. Claude'un tahmin edemeyeceklerini ekleyin: ekip alışkanlıkları, gizli tuzaklar, bilerek bırakılmış tuhaflıklar.
5. Test edin. Yeni bir oturum açıp "Bu proje için hangi komutları biliyorsun?" diye sorun. Ardından generated klasörünü düzenlemek gibi bir kuralı tetiklemesi gereken bir görev verin ve Claude'un reddedip etmediğine ya da sorup sormadığına bakın. Bir kural yok sayılıyorsa vurgu eklemeden önce onu daha kısa ve somut yapın.
6. Dosyayı commit edin; özel notları yerel dosyada tutup `.gitignore` dosyasına ekleyin.

Dosyayı sağlıklı tutun: Claude'u aynı konuda iki kez düzelttiyseniz bir satır ekleyin; ayda bir artık geçerli olmayan kuralları silin; bellek ayarlarını yönetmek için `/memory` komutunu çalıştırın. CLAUDE.md otomatik bellekten de farklıdır: CLAUDE.md sizin yazdığınız, otomatik bellek ise Claude'un öğrendiğidir. Dosyayı [daha iyi istem yazma](@guide:prompts) alışkanlıklarıyla ve [prompt mühendisliği rehberindeki](@guide:prompt-engineering-guide) yöntemlerle birlikte kullanın.

## Derine inin: ajanlar, AGENTS.md ve sınırlar

Claude Code dosya okuyan, komut çalıştıran ve bağlı araçları kullanan bir ajan gibi davranabilir. Anthropic'in [etkili ajanlar kurma (Building effective agents)](https://www.anthropic.com/research/building-effective-agents) yazısı net talimatlar ve makul sınırlar öneriyor; proje notları dosyasının sağladığı da budur. Aracın erişebildiklerini genişletmek için [Model Context Protocol](https://modelcontextprotocol.io) hakkında okuyun ve [MCP sunucusu eğitimimize](@guide:mcp-server-tutorial) bakın; küçük ajanların uygulamadaki hâli için [yapay zeka ajanı örnekleri](@guide:ai-agents-examples) yazısını inceleyin. Deponuzda zaten bir `AGENTS.md` varsa, belgelere göre CLAUDE.md yoksa Claude onu okuyabilir; ayrıca bir CLAUDE.md, kuralları tekrarlamamak için onu içe aktarabilir. Ayrıntılar sürümünüze göre değişir, belgelere bakın.

**Bu ne zaman geçerli değil?** Tek seferlik bir betik ya da geçici bir klasör için not dosyası fazladır; görevi doğrudan söyleyin. Not dosyası, riskli hiçbir şeyde testlerin, kod incelemesinin ya da izinlerin yerini tutmaz.

Dosyanızı düzenlerken hızlı bir başvuru mu istiyorsunuz? Ücretsiz [Claude Code özet kılavuzumuzu](@res:claude-code) indirin; komutlar ve kurulum adımları terminalinizin yanında dursun.

## Önemli çıkarımlar

- CLAUDE.md, Claude'un her oturumun başında okuduğu talimatları saklar.
- Taslak için `/init` çalıştırın, sonra kırpıp bariz olmayanları ekleyin.
- Kısa ve belirli tutun; hedef yaklaşık 200 satırın altı olsun.
- Davranışı yönlendirir ama zorlamaz; katı kurallar için hook veya izin kullanın.
- Farklı kapsamlar için kullanıcı, proje ve yerel dosyaları kullanın; sırları dışarıda tutun.
- Eskimiş veya çelişen kuralları kaldırmak için dosyayı düzenli gözden geçirin.

## Sık sorulan sorular

### Claude Code'da CLAUDE.md nedir?

Claude Code'un her oturumun başında okuduğu, talimatlardan oluşan bir markdown dosyasıdır; böylece proje kurallarını, komutları ve alışkanlıkları tekrar etmeniz gerekmez. Proje, kullanıcı, yerel ve kuruluş düzeylerinde bulunabilir.

### CLAUDE.md dosyasını nereye koymalıyım?

Paylaşılan proje dosyası için proje kökünde `./CLAUDE.md` veya `./.claude/CLAUDE.md` kullanın ve commit edin. Tüm projelerdeki kişisel tercihler için `~/.claude/CLAUDE.md` kullanın. Projeye özel gizli notlar için yerel bir dosya kullanıp `.gitignore` dosyasına ekleyin.

### CLAUDE.md dosyası ne kadar uzun olmalı?

Resmi belgeler dosya başına yaklaşık 200 satırın altında kalmayı öneriyor, çünkü uzun dosyalar daha fazla bağlam tüketir ve talimatlara uyumu azaltabilir. Nadiren gereken ayrıntıları yola bağlı kurallara veya bağlantılı dosyalara taşıyın.

### Claude CLAUDE.md'ye her zaman uyar mı?

Garanti değildir. Dosya zorlanan bir yapılandırma değil bağlam olarak ele alınır; bu yüzden somut ve kısa talimatlar en iyi sonucu verir. Asla olmaması gereken eylemlerde metne güvenmek yerine izinler veya hook'lar kullanın.

### CLAUDE.md'yi otomatik oluşturabilir miyim?

Evet. `/init` çalıştırdığınızda Claude kod tabanınızı inceler ve bulduğu komutlarla kuralları içeren bir başlangıç dosyası taslağı çıkarır. Ekibinizin yazılı olmayan kurallarını bilemeyeceği için taslağı gözden geçirip düzenleyin.
