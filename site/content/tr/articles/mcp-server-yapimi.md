---
id: mcp-server-tutorial
title: MCP Server Yapımı: Yeni Başlayanlar İçin İlk Araç
description: Yeni başlayanlar için MCP server eğitimi: küçük ve güvenli tek bir araç yapın, bir yapay zeka uygulamasına bağlayın ve güvenlik temellerini öğrenin.
date: 2026-12-18
publish_at: 2026-12-18T06:00
order: 106
category: agents-tools
tags: MCP|Ajanlar|Başlangıç
tagkeys: mcp|agents|beginners
flow: Küçük bir araç seçin>Sunucuyu yazın>Bir host'a bağlayın>Onaylarla test edin>İzinleri sıkılaştırın
glance: İlk hedef=Salt okunur tek araç|Taşıma=yerel için stdio|Temel alışkanlık=Onaylar açık kalsın
anchors: MCP server eğitimi|MCP server|MCP server yapımı|MCP aracı|yeni başlayanlar için MCP
sources: MCP mimarisine genel bakış|https://modelcontextprotocol.io/docs/learn/architecture;;MCP sunucusu oluşturma|https://modelcontextprotocol.io/docs/develop/build-server;;Claude Code genel bakış|https://code.claude.com/docs/en/overview;;MCP dokümantasyon ana sayfası|https://modelcontextprotocol.io
related: mcp, agents, safety, n8n-tutorial-beginners
level: Orta düzey
value: Host yapılandırmasıyla birlikte çalıştırılabilir, salt okunur bir Python MCP sunucusu ve zarar veremeyecek bir ilk araç için tehdit kontrol listesi.
format: mini-project
opening: quote-from-docs
verified: 2026-12-02
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Yapay zekaya dokunması tehlikeli hiçbir şey vermeden bir saatten kısa sürede çalışan bir MCP server kurabilir misiniz? Evet, ilk araç salt okunursa. Bu **yeni başlayanlar için MCP server eğitimi**, bir metin dosyasını okuyan `list_tasks` adlı küçük bir Python aracını adım adım anlatır, ardından onu bir yapay zeka uygulamasına bağlar ve asistanın onu çağırmasını gösterir. MCP (Model Context Protocol), yapay zeka uygulamalarını dış araçlara ve verilere bağlayan açık bir standarttır; resmi [mimari genel bakışı](https://modelcontextprotocol.io/docs/learn/architecture) onu host, istemci ve sunucu olarak üçe ayırır. Önce arka planı öğrenmek isterseniz [MCP nedir](@guide:mcp) yazımızı okuyun.

## Ne yapıyorsunuz

Bir sunucu üç temel yapı sunabilir: **araçlar** (modelin çağırabildiği işlevler), **kaynaklar** (okunacak veri) ve **istemler** (yeniden kullanılabilir şablonlar). Siz tek bir araç yapacaksınız: görevlerin yazılı olduğu kısa bir metin dosyasını okuyan `list_tasks`. Hiçbir şey silemez, gönderemez ya da değiştiremez. Üç katılımcı şöyle:

```text
 [ Host: Claude Desktop / IDE ]
        |  contains
 [ Client ] ---- one connection ---- [ Server: your tasks_server.py ]
                                              |
                                        tasks.txt (read-only)
```

Ön koşullar: Python 3.10 veya daha yenisi ve resmi [MCP sunucusu oluşturma](https://modelcontextprotocol.io/docs/develop/build-server) rehberinde anlatılan Python MCP SDK'sı. SDK adları sürümden sürüme değişir; güncel komutlar için o rehberi izleyin. Aşağıdaki kodu rehberdeki Python hızlı başlangıcından uyarladık, ancak her SDK sürümünde test etmedik.

Biz **stdio** kullanıyoruz: host'un başlattığı yerel bir süreç. Ağa açık bir yüzeyi ve tasarlanacak bir oturum açma adımı yoktur. Diğer taşıma yöntemi Streamable HTTP uzak sunucular içindir ve düzgün bir kimlik doğrulama gerektirir (dokümanlar token'lar için OAuth önerir); bu yüzden onu sonraya bırakın.

## 1. aşama: görev dosyasını oluşturun

Bir klasör ve üç dört satırlık bir `tasks.txt` dosyası oluşturun; örneğin "Send report - Tue" (salı günü raporu gönder) ve "Book dentist - Thu" (perşembe için dişçi randevusu al).

Beklenen sonuç: `cat tasks.txt` satırlarınızı yazdırır. Dosyanın mutlak yolunu not edin.

## 2. aşama: sunucuyu yazın

Aşağıdakini `tasks_server.py` adıyla kaydedin ve yer tutucu yolu değiştirin:

```python
# tasks_server.py - one read-only tool. Replace the placeholder path.
import logging
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

logger = logging.getLogger(__name__)      # stderr only: never print() in a stdio server
mcp = MCPServer("tasks")
TASKS_FILE = Path("/ABSOLUTE/PATH/TO/tasks.txt")   # placeholder

@mcp.tool()
def list_tasks(max_lines: int = 50) -> str:
    """List tasks from the user's task file. Read-only. Use when asked what is due."""
    if not 1 <= max_lines <= 200:
        raise ToolError("max_lines must be between 1 and 200.")
    try:
        lines = TASKS_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        raise ToolError("Cannot read the task file.")
    logger.info("list_tasks called")
    return "\n".join(lines[:max_lines]) or "The task list is empty."

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Neden böyle kuruldu: yol kodda sabittir, yani model onu başka bir dosyaya yönlendiremez. Argüman sınırlandırılmıştır, hatalar okunaklıdır ve docstring aracın ne zaman kullanılacağını söyler. Model araçları adına ve açıklamasına göre seçer; bu yüzden muğlak ifadeler yanlış çağrılara yol açar. Bir stdio sunucusu standart girdi ve çıktı üzerinden konuşur; asla `print()` kullanmayın, günlükleri standart hataya yazın, yoksa protokol mesajları bozulabilir.

Beklenen sonuç: dosyayı terminalden çalıştırdığınızda hata vermeden sessizce girdi bekler. Ctrl+C ile durdurun.

## 3. ve 4. aşama: test edin, sonra bağlayın

### 3. aşama: yapay zeka modeli olmadan test edin

MCP projesi, geliştirme araçları arasında bir Inspector listeler; bu araç, işin içine hiç model katmadan araç listesini gösterir ve bir çağrı denemenize izin verir. Güncel komut için oluşturma rehberine bakın.

Beklenen sonuç: açıklaması ve `max_lines` argümanıyla tek bir araç, `list_tasks`, görürsünüz ve bir çağrı görev satırlarınızı döndürür.

### 4. aşama: bir host'a kaydedin

Claude Desktop gibi bir host'ta yapılandırma, komut ve argümanlar içeren bir `mcpServers` girdisi kullanır (yollar yer tutucudur; dosyanın konumu host'a göre değişir, dokümanlarına bakın):

```json
{
  "mcpServers": {
    "tasks": {
      "command": "uv",
      "args": ["--directory", "/ABSOLUTE/PATH/TO/PROJECT", "run", "tasks_server.py"]
    }
  }
}
```

Host'u tamamen yeniden başlatın.

Beklenen sonuç: host "tasks" adlı yeni bir araç ya da bağlayıcı gösterir.

## 5. aşama: aracı gerektiren bir soru sorun

Şunu sorun: "Bu hafta teslim edilecek ne var?" Host, `list_tasks` için bir onay penceresi göstermelidir. Tasarım böyledir: araçlar, modelin kullanıcı onayıyla çağırabildiği işlevlerdir. Onaylayın.

Beklenen sonuç: yanıtta kendi görev satırlarınız yer alır. Perde arkasında olan şuydu: istemci araç listesini keşfetti, host modele adları, açıklamaları ve şemaları verdi, model bir çağrı üretti, host onu sunucunuza gönderdi ve model sonucu kullandı. Araç çıktısı [bağlam penceresini](@guide:context) de tüketir; bu yüzden yalnızca gerekeni döndürün.

## Çalışmadıysa: olasılık sırasına göre nedenler

| Belirti | En olası neden | Kontrol |
| --- | --- | --- |
| Araç hiç görünmüyor | Host tamamen yeniden başlatılmadı, başlatma komutu yanlış ya da sunucu çöktü | Komutu elle çalıştırın ve hata çıktısını okuyun |
| Araç görünüyor ama hiç çağrılmıyor | Muğlak açıklama | Ne zaman kullanılacağını yazın, örnek bir girdi ekleyin |
| Tuhaf protokol hataları | Bir şey standart çıktıya yazıyor | `print(` arayın; günlükleri stderr'e yazın |
| İşe yaramayan sonuç | Çıktı çok uzun ya da etiketsiz | Kısa, açıkça etiketlenmiş metin döndürün |
| Güncellemeden sonra bozuldu | MCP ve SDK'lar gelişiyor | Sürümünüzün dokümanlarını yeniden okuyun |

## Daha derine: güvenlik ve ne zaman ileri gidilmeli

Sunucu, bir yapay zeka adına iş gören koddur; dosyalarınıza erişimi olan herhangi bir programa göstereceğiniz dikkati gösterin. [Yapay zekayı güvenli kullanma](@guide:safety) ve [yapay zeka ajanları](@guide:agents) rehberlerimiz daha ayrıntılıdır. Temel kurallar: en az yetki (diskiniz değil, tek bir klasör), önce salt okunur, güvenene kadar onaylar açık, yalnızca tanıdığınız kaynaklardan gelen sunucuları kodunu okuduktan sonra çalıştırın ve gizli anahtarları ortam değişkenlerinde tutun.

İkinci bir araç eklemeden önce şu tehdit kontrolünü yapın:

1. Herhangi bir araç hem güvenilmeyen metin okuyup hem de bir şey yazıyor ya da gönderiyor mu? Bunları ayırın. Dosyalardaki veya e-postalardaki metin, modele yönelik talimatlar taşıyabilir (prompt injection).
2. Her argüman doğrulanıp sınırlandırılıyor mu?
3. Çıktı talimat içerebilir mi? Araç çıktısını veri olarak ele alın.
4. Durumu değiştiren her şey için onaylar açık kalıyor mu?

| İhtiyaç | Daha iyi seçenek |
| --- | --- |
| Kendiniz için tek bir yerel dosya ya da betik | Bunun gibi küçük bir stdio sunucusu |
| Standart uygulama entegrasyonu | Güvendiğiniz hazır bir sunucu, kodunu okuduktan sonra |
| Zamanlanmış, kurala dayalı işler | n8n eğitimimizdeki gibi sabit bir iş akışı |

Sonraki adımlar: ikinci bir araç ekleyin, bir dosyayı kaynak olarak sunun ya da bir istem şablonu yazın. [Claude Code genel bakışı](https://code.claude.com/docs/en/overview), onu genişletme yolları arasında MCP'yi de sayar; [MCP dokümantasyon ana sayfası](https://modelcontextprotocol.io) ise gerisine bağlantı verir. Pratik yapacağınız ücretsiz araçlar için [en iyi ücretsiz yapay zeka araçları](@guide:best-free-ai-tools) yazısına bakın.

**Bu tavsiye ne zaman GEÇERLİ DEĞİL.** Yalnızca hazır sunucular istiyorsanız kendiniz yazmanız gerekmez. Dizüstü bilgisayarınızdaki bir stdio sunucusu da bir öğrenme kurulumudur; paylaşılan uzak bir sunucu bu kontrol listesinin çok ötesinde kimlik doğrulama, günlük kaydı ve inceleme ister.

Herhangi bir asistana yeni bir yetki vermeden önce [yapay zeka ajanı kontrol listesini](@res:agents) okuyun; bir ajanın ne yapabileceğine, neyin onay gerektirdiğine ve neyin yasak kalması gerektiğine karar vermenize yardım eder.

## Öne çıkanlar

- MCP server, bir istemci aracılığıyla bir yapay zeka uygulamasına araç, kaynak ya da istem sunan küçük bir programdır.
- Salt okunur tek bir araç ve yerel bir stdio bağlantısıyla başlayın.
- Modelin aracınızı doğru kullanmasını sağlayan şey, net araç adları ve açıklamalarıdır.
- İşe bir asistan katmadan önce geliştirici aracıyla test edin ve güncel kod için resmi rehberi izleyin.
- En az yetki ilkesini uygulayın, onayları açık tutun ve her girdiyi güvenilmez sayın.

## Sık sorulan sorular

### MCP server nedir?

Araçları, verileri ya da istem şablonlarını Model Context Protocol üzerinden yapay zeka uygulamalarına açan bir programdır. Yapay zeka uygulaması bir istemci aracılığıyla bağlanır, sunucunun neler sunduğunu keşfeder ve ilgili olduğunda onu çağırabilir.

### MCP server yapmak için kod yazmam gerekir mi?

Evet, kendi sunucunuzu yapmak programlama gerektirir. Hazır sunucuları kullanmak ise yalnızca bir uygulamanın ayarlarında yapılandırma gerektirebilir. Hangisini seçerseniz seçin, önce sunucunun neye erişebildiğini okuyun.

### Yerel ve uzak MCP server arasındaki fark nedir?

Yerel sunucu kendi makinenizde, genellikle stdio taşımasıyla çalışır. Uzak sunucu bir ağ üzerinde çalışır ve ona, tipik olarak kimlik doğrulamayla, Streamable HTTP üzerinden ulaşılır. İkisi de kendiliğinden daha güvenli değildir; her birini kimin çalıştırdığına ve neye erişebildiğine göre değerlendirin.

### Hangi yapay zeka uygulamaları MCP server kullanabilir?

MCP açık bir standarttır ve resmi dokümantasyonda Claude Desktop ile Claude Code dahil birkaç host adıyla anılır. Destek uygulamaya ve sürüme göre değişir; kendi uygulamanızın dokümanlarına bakın.

### Asistanıma bir MCP server bağlamak güvenli mi?

Erişimi sınırlar, güvendiğiniz kaynaklardan gelen sunucuları kullanır ve onayları açık tutarsanız güvenli olabilir. Risk yalnızca protokolden değil, sunucunun yapabildiklerinden ve modelin okuduğu içerikten gelir.
