---
id: tokens
title: Token Hızlı Rehberi (yazdırılabilir)
description: Token pratik kuralları, bir boyut tablosu ve daha az token harcamak için 10 maddelik kontrol listesi içeren tek sayfalık rehber.
date: 2026-11-18
---

## Token nedir

- Token bir metin parçasıdır: bir sözcük, sözcüğün bir kısmı, bir noktalama işareti ya da bir kod parçası.
- Hem girdi token'ları (sizin gönderdikleriniz) hem çıktı token'ları (modelin yazdıkları) sayılır.
- Bağlam penceresi = bir modelin tek bir konuşmada işleyebileceği en yüksek token sayısı; girdi ve çıktı birlikte.

## Pratik kurallar (İngilizce metin)

| Öğe | Yaklaşık token |
| --- | --- |
| 1 token | yaklaşık 4 karakter ya da 0,75 sözcük |
| 100 sözcük | 130 ile 140 arası |
| 1 sayfa (500 sözcük) | 650 ile 700 arası |
| 1.000 sözcük | 1.300 ile 1.400 arası |

Başka diller, kod ve yoğun biçimlendirilmiş veriler genellikle daha fazlasına ihtiyaç duyar. Kesin sayılar için sağlayıcınızın token sayacını kullanın.

## Tasarruf kontrol listesi

- [ ] Konu değiştiğinde yeni bir sohbet açıyorum.
- [ ] Belirli bir çıktı biçimi ve uzunluğu istiyorum.
- [ ] Belgenin yalnızca ilgili kısmını yapıştırıyorum.
- [ ] İmzaları, tekrar eden başlıkları ve kalıp metinleri sildim.
- [ ] Uzun açıklamaları kısa bir madde listesiyle değiştirdim.
- [ ] Sağlayıcım destekliyorsa sabit talimatları prompt caching ile yeniden kullanıyorum.
- [ ] Basit işlerde daha küçük bir model kullanıyorum.
- [ ] Önemli veya pahalı işlerde gerçek token sayısını kontrol ettim.
- [ ] Muhakemenin ve araç sonuçlarının da token ekleyebileceğini biliyorum.
- [ ] Devam etmeden önce modelden uzun konuşmaları özetlemesini istedim.

## Unutmayın

Daha az ama daha iyi token: odaklı bir istem genellikle daha az maliyetlidir ve daha iyi bir cevap verir.
