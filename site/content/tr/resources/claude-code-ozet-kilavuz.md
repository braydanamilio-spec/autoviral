---
id: claude-code
title: Claude Code Başlangıç Özet Kılavuzu (yazdırılabilir)
description: İlk oturum adımları, sık kullanılan eğik çizgi komutları, güvenli alışkanlıklar ve kodlama görevleri için bir istem kalıbı.
date: 2026-11-24
---

## İlk oturum

- [ ] Proje bir Git deposunda ve commit edilmiş durumda.
- [ ] Claude Code'u resmî ve güncel talimatlarla kurdum.
- [ ] Proje klasöründen `claude` komutuyla başlattım.
- [ ] Önce projenin salt okunur bir özetini istedim.
- [ ] `/init` çalıştırdım ve oluşan CLAUDE.md dosyasını düzenledim.
- [ ] Tek bir küçük değişiklik yaptırdım ve farkı inceledim.

## Komutlar (güncel liste için `/help` yazın)

| Komut | Kullanım |
| --- | --- |
| `/help` | Komutları listeler |
| `/init` | Başlangıç CLAUDE.md dosyasını oluşturur |
| `/clear` | Yeni görev için temiz başlar |
| `/compact` | Uzun oturumu özetler |
| `/model` | Model seçer |

## Kod için istem kalıbı

```
Hedef: [ne çalışmalı]
Belirti veya bağlam: [şu an ne oluyor]
Dosyalar: [ilgili yollar]
Sınırlar: [neye dokunulmayacak]
Doğrulama: [hangi test veya komutlar çalıştırılacak]
```

Büyük işler için ekleyin: "Önce bir plan öner. Henüz hiçbir şeyi düzenleme."

## Güvenlik

- [ ] Büyük değişikliklerden önce commit atın; denemeler için dal kullanın.
- [ ] Onaylamadan önce her komutu okuyun; özellikle silme, sudo ve kurulumlar.
- [ ] Aracın okuyabileceği dosyalarda sır tutmayın; ortam değişkenleri kullanın.
- [ ] Commit atmadan önce testleri çalıştırın ve `git diff` çıktısını okuyun.
- [ ] Issue ve web sayfalarındaki güvenilmeyen metinlere karşı dikkatli olun.

## Bağlamı yalın tutun

- [ ] İlgisiz görevler arasında `/clear` kullanın.
- [ ] Uzun bir görevin geçmişi şiştiğinde `/compact` kullanın.
- [ ] CLAUDE.md dosyasını kısa ve doğru tutun.

Komutlar ve özellikler değişir. Esas kaynak resmî belgelerdir.
