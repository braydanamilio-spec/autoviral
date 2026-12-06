---
id: agent-skills
title: Agent Skills (Ajan Becerileri) Nedir? İlk SKILL.md Dosyanız
seo_title: Agent Skills Nedir? İlk SKILL.md Dosyanızı Yazın
description: Ajan becerileri, yapay zeka ajanının yalnızca gerektiğinde yüklediği talimat klasörleridir. SKILL.md biçimi, zayıf taslağın onarımı, Python kontrolü.
order: 243
category: agents-tools
tags: ajan becerileri|SKILL.md dosyası|yapay zeka ajanı
tagkeys: agent-skills|skill-md|ai-agents
flow: Tekrarlanan işi bulun>Açıklamayı yazın>Adımları yazın>Dosyayı denetleyin>Tetiklemeyi test edin
glance: Beceri=SKILL.md içeren bir klasör|Zorunlu=name ve description|Yükleme=aşamalı, yalnızca gerektiğinde
anchors: agent skills nedir|SKILL.md nasıl yazılır|agent skills eğitimi|Claude skills
sources: Agent Skills specification|https://agentskills.io/specification;;Agent Skills overview (open format)|https://agentskills.io/home;;Claude: Agent Skills overview|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview;;Claude: skill authoring best practices|https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices;;Claude Code: skills|https://code.claude.com/docs/en/skills
related: claude-md-project-setup, claude-code, mcp, prompt-injection
level: Orta düzey
value: Zayıf bir SKILL.md'nin satır satır onarımı, frontmatter kuralları için standart kütüphaneyle çalışan bir denetleyici ve tetiklenmeli/tetiklenmemeli test tablosu.
format: teardown
opening: definition-contrast
date: 2027-03-11
publish_at: 2027-03-11T06:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

İstem, modele **bu seferlik** ne yapacağını söyler. Ajan becerisi (agent skill) ise ajanın **uyan bir görev çıktığında** devreye alabileceği, kaydedilmiş bir yöntemdir. Somut olarak beceri, içinde `SKILL.md` adlı bir dosya bulunan klasördür: en üstte kısa bir ad ve açıklama, ardından Markdown biçiminde talimatlar, isteğe bağlı olarak da betikler ve başvuru dosyaları. Ajan önce adı ve açıklamayı görür, gerisini yalnızca görev gerektirdiğinde açar.

Biçim Anthropic tarafından geliştirildi ve bir dizi ajan ürününün desteklediği [açık bir standart](https://agentskills.io/home) olarak yayımlandı. Tek tek özelliklerin desteği değişir; kullandığınız aracın belgelerine bakın.

## Bir becerinin içinde ne var?

[Belirtim](https://agentskills.io/specification) yalnızca `SKILL.md` dosyasını zorunlu tutar. Diğer klasörler gelenektir:

```text
weekly-report/
├── SKILL.md        zorunlu: üst veri ve talimatlar
├── scripts/        isteğe bağlı: ajanın çalıştırabileceği kod
├── references/     isteğe bağlı: gerektiğinde okunan belgeler
└── assets/         isteğe bağlı: şablonlar ve diğer dosyalar
```

Yükleme aşamalı olur; belgeler buna kademeli açığa çıkarma (progressive disclosure) der:

| Aşama | Ne yüklenir | Ne zaman |
| --- | --- | --- |
| Keşif | `name` ve `description` | Başlangıçta, her beceri için |
| Etkinleştirme | `SKILL.md` gövdesi | Görev eşleştiğinde |
| Yürütme | Atıf yapılan dosyalar ve betikler | Yalnızca gerektikçe |

Böylece bir beceri ilgili hale gelene kadar [bağlam penceresi](@guide:context) boş kalır. Belirtim, ana dosyayı 500 satırın altında tutmayı ve ayrıntıları ayrı dosyalara taşımayı önerir.

## Beceri mi, proje dosyası mı, MCP sunucusu mu, istem mi?

| İhtiyacınız | Başvurulacak şey |
| --- | --- |
| Tek seferlik bir istek | Normal, [iyi yazılmış bir istem](@guide:prompts) |
| Her oturumda geçerli bilgiler ve kurallar | [CLAUDE.md](@guide:claude-md-project-setup) gibi bir proje dosyası |
| Ara sıra kullanılan çok adımlı bir yöntem | Bir beceri |
| Dış bir sisteme veya veriye erişim | Bir araç veya [MCP sunucusu](@guide:mcp) |
| Her seferinde mutlaka olması gereken bir şey | Söz değil, kod veya hook |

[Claude Code belgeleri](https://code.claude.com/docs/en/skills) ikinci satırı somutlaştırır: aynı yöntemi sohbete yapıştırıp duruyorsanız ya da CLAUDE.md'nin bir bölümü bilgi olmaktan çıkıp bir yönteme dönüştüyse bir beceri oluşturun. Beceri ile MCP sunucusu birlikte çalışabilir: sunucu eylemi sağlar, beceri ekibinizin onu nasıl kullandığını anlatır.

## İnceleme: zayıf bir taslak

Bu, yazı için hazırlanmış bir örnektir, gerçek bir projenin dosyası değildir.

```markdown
---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
```

**`name: Weekly_Report`** biçimi bozar. Ad en fazla 64 karakterdir; küçük harf, rakam ve tire kullanır, tireyle başlamaz veya bitmez, çift tire içermez ve klasör adıyla aynı olmalıdır. Claude platformu ayrıca "claude" ve "anthropic" [sözcüklerini ayırmıştır](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).

**`description: Helps with reports.`** geçerli ama işe yaramaz. Ajan sizin isteğinizi bu satırla karşılaştırır. Satır, becerinin ne yaptığını **ve ne zaman kullanılacağını**, insanların gerçekten yazacağı sözcüklerle söylemelidir. En fazla 1024 karakter olabilir. Anthropic'in [yazım rehberi](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) üçüncü tekil şahısla yazmayı söyler.

**Gövde** yalnızca başka yeri gösterir ve atıf yapılan dosya örnekte yoktur. Dosyayı okuyan ne bir adım, ne bir sınır, ne de çıktı biçimi öğrenir.

## Onarılmış sürüm

```markdown
---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report

## Steps
1. Read the notes the user gives. Ask for them if there are none.
2. Group items into Done, Blocked and Next.
3. For each blocked item, name what is needed and from whom.

## Rules
- Never invent progress, dates or numbers. Ask when a status is unclear.
- Keep it under 200 words.
- Show the draft. Do not send it anywhere.

## Output
Three headings (Done, Blocked, Next), each a bullet list.
```

Ne değişti ve neden:

- Açıklama artık görevi ve onu tetiklemesi gereken ifadeleri adlandırıyor.
- Adımlar sıralı ve girdi eksikken ne yapılacağını söylüyor.
- Kurallar, gönderme yasağı dahil sınırları belirtiyor.
- Çıktının denetleyebileceğiniz bir biçimi var.

Yazım rehberi ayrıca modelin zaten yetkin olduğunu varsaymanızı ister. Raporun ne olduğunu anlatmayın. Onun bilemeyeceğini yazın: başlıklarınız, sınırlarınız, istisnalarınız.

## Dosyayı Python ile denetleyin

Bunu `check_skill.py` olarak kaydedip `python3 check_skill.py` komutunu çalıştırın. Yalnızca standart kütüphaneyi kullanır. Tek satırlık `key: value` alanlarını okur; yani bir YAML ayrıştırıcısı değil, hızlı bir denetimdir. Harfler konusunda belirtimden daha katıdır, yalnızca a'dan z'ye kabul eder.

```python
import re

SAMPLE = """---
name: Weekly_Report
description: Helps with reports.
---
# Weekly report
Follow references/format.md.
"""

FIXED = """---
name: weekly-report
description: Turns raw task notes into a short weekly status report. Use when the user asks for a weekly report, status update or summary of finished work.
---
# Weekly report
1. Group the notes into Done, Blocked and Next.
2. Never invent progress. Ask when a status is unclear.
"""


def check(text, folder):
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        return ["frontmatter must start on line 1 and be closed by ---"]
    meta = dict(line.split(":", 1) for line in m[1].splitlines() if ":" in line)
    name = meta.get("name", "").strip()
    desc = meta.get("description", "").strip()
    problems = []
    if not (len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        problems.append("name: 1-64 of a-z, 0-9, single hyphens inside")
    if name != folder:
        problems.append("name must match the folder name")
    if not 1 <= len(desc) <= 1024:
        problems.append("description: 1-1024 characters")
    if "use when" not in desc.lower():
        problems.append("hint: say when to use it ('Use when ...')")
    if len(m[2].splitlines()) >= 500:
        problems.append("hint: keep SKILL.md under 500 lines")
    return problems


for label, text in (("draft", SAMPLE), ("fixed", FIXED)):
    print(label, check(text, "weekly-report") or "OK")

assert len(check(SAMPLE, "weekly-report")) == 3
assert check(FIXED, "weekly-report") == []
assert check("name: x", "x")
```

Şunu yazdırır:

```text
draft ['name: 1-64 of a-z, 0-9, single hyphens inside', 'name must match the folder name', "hint: say when to use it ('Use when ...')"]
fixed OK
```

"Use when" testi biçimin bir kuralı değil, bizim kendi alışkanlık denetimimizdir. Daha kapsamlı bir biçim denetimi için belirtim, `skills-ref` başvuru kütüphanesini gösterir.

## Nereye koyulur

Claude Code'da belgelenen konumlar, kendi projeleriniz için `~/.claude/skills/<skill-name>/SKILL.md` ve bir depo içinde `.claude/skills/<skill-name>/SKILL.md` yoludur; ikincisini paylaşmak için commit edebilirsiniz. Beceriyi ajanın seçmesine izin verebilir veya `/skill-name` yazabilirsiniz. Konumlar değişebilir, diğer ürünler farklıdır. Anthropic'in genel bakış sayfası, özel becerilerin claude.ai, API ve Claude Code arasında eşitlenmediğini de belirtir. Araç size yeniyse [Claude Code başlangıç rehberiyle](@guide:claude-code) başlayın.

## Tetiklendiğini test edin

Önceki sohbetiniz yardımcı olmasın diye yeni bir oturum açın ve şunları deneyin:

| Yazdığınız | Beceri yüklenmeli mi? |
| --- | --- |
| "Write my weekly report from these notes" | Evet |
| "Summarize what I finished this week" | Evet |
| "Summarize this research paper" | Hayır |
| "What is a status code?" | Hayır |

Yüklenmiyorsa gerçekten kullandığınız sözcükleri açıklamaya ekleyin ve dosyanın yüklenen bir konumda olduğunu, frontmatter'ın 1. satırda başladığını doğrulayın. Fazla sık yükleniyorsa açıklamayı daraltın. Claude Code'da yan etkisi olan bir beceri `disable-model-invocation: true` ayarlayabilir; böylece onu yalnızca siz başlatırsınız.

Tetikleme testin yarısıdır. Aynı birkaç girdide beceriyle ve becerisiz çıktıyı karşılaştırın. [Yeni başlayanlar için LLM değerlendirme](@guide:llm-eval) yazısındaki yöntem burada da işe yarar.

## Kurmadan önce güvenlik

Beceri, talimatlar ve belki de koddur. Birini kurmayı yazılım kurmak gibi ele alın.

- Kendi yazdığınız veya güvendiğiniz bir kaynaktan gelen becerileri kullanın.
- Betikler dahil her dosyayı, amacın açıklamadığı ağ çağrıları veya dosya erişimi var mı diye okuyun.
- Dışarıdan içerik çeken becerilere dikkat edin; bunlar [enjekte edilmiş talimatlar](@guide:prompt-injection) taşıyabilir.
- Beceri dosyalarına parola veya anahtar koymayın.
- Önceden onaylanmış araçları dikkatle inceleyin; `allowed-tools` alanı belirtimde deneysel olarak işaretlidir. Claude Code'da bir depodaki beceri, bunu size sormadan araç çalıştırmak için kullanabilir; başkasının deposunda çalışmadan önce kontrol edin.
- `!` ile başlayıp ardından komut gelen satırlara ya da üç ters tırnak ve `!` ile açılan kod bloklarına bakın. Claude Code bunları model beceriyi okumadan önce çalıştırabilir.

[Yapay zekanın yazdığı kodu inceleme](@guide:review-ai-code) alışkanlıkları paketteki betikler için de geçerlidir. Aracın kendisi için tek sayfalık başvuru olarak [Claude Code özet kılavuzuna](@res:claude-code) bakın.

## Derine inin

**Test vakalarını erken yazın.** Anthropic, görevi önce becerisiz çalıştırmayı, nerede başarısız olduğunu not etmeyi, birkaç test senaryosu kurmayı ve ardından yalnızca bu boşlukları kapatacak kadar yazmayı önerir.

**Başvuruları tek seviye derinlikte tutun.** Destek dosyalarına doğrudan `SKILL.md`'den bağlantı verin. Dosyaları gösteren dosya zincirleri yalnızca kısmen okunabilir.

**Kırılgan adımlar için betik kullanın.** Test edilmiş bir betik her seferinde aynı davranır ve yalnızca çıktısının bağlama girmesi gerekir. Ajanın betiği çalıştırması mı yoksa yalnızca okuması mı gerektiğini açıkça söyleyin.

**Ortama dikkat edin.** Dizüstünüzde çalışan bir betik başka yerde başarısız olabilir. Genel bakış sayfası, Claude API üzerindeki becerilerin ağ erişimi olmadığını ve çalışma sırasında paket kuramadığını söyler.

## Sık sorulan sorular

### Beceri yazmak için kod bilmem gerekir mi?

Hayır. Bir beceri tek bir Markdown dosyası olabilir. Betikler isteğe bağlıdır.

### Beceri ile ajan aynı şey mi?

Hayır. [Ajan](@guide:agents) planlayan ve eyleme geçen şeydir. Beceri ise onun yükleyebileceği bilgi ve adımlardır.

### Beceriye her zaman uyulur mu?

Hayır. Beceri modele verilen bir yönlendirmedir; ajan onu yüklemeyebilir veya her satırına uymayabilir. Kesin sınırları izinlerle veya kodla uygulayın.

### Becerim diğer araçlarda çalışır mı?

Temel `SKILL.md` biçimi ortaktır, ancak ek alanlar, konumlar ve kullanılabilir araçlar farklıdır. Kullanmayı planladığınız her üründe test edin.
