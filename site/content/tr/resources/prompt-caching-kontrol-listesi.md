---
id: caching
title: Prompt Caching Kontrol Listesi (yazdırılabilir)
description: Tekrarlanan metnin yeniden kullanılması ve yapay zeka maliyetlerinin düşük kalması için istemleri yapılandırmaya yarayan yayın öncesi liste.
date: 2026-11-20
---

## Bu istem için önbellekleme uygun mu?

- [ ] Aynı uzun metin (talimatlar, belgeler, örnekler) defalarca gönderiliyor.
- [ ] İstekler, önbellek süresi dolmadan yeniden kullanılacak kadar sık geliyor.
- [ ] İstem, sağlayıcının asgari önbelleğe alınabilir uzunluğundan daha uzun.

Üçü de doğruysa önbellekleme büyük olasılıkla yardımcı olur.

## Yapı

- [ ] Sabit içerik başta: talimatlar, referans materyal, örnekler.
- [ ] Değişen içerik sonda: kullanıcının güncel sorusu.
- [ ] Başlangıca yakın yerde zaman damgası, kullanıcı adı ya da rastgele kimlik yok.
- [ ] Araçlar, örnekler ve belgeler her zaman aynı sırada.
- [ ] Sabit kısımda küçük ifade değişikliklerinden kaçınıyorum.

## Doğrulama

- [ ] Kullanım raporunu okudum: önbelleğe yazma, önbellekten okuma ve normal girdi token'ları.
- [ ] İkinci ve sonraki isteklerde önbellek okumaları sıfırın üzerinde.
- [ ] Okumalar sıfırsa, ilk farkı bulmak için art arda gelen iki istemi karşılaştırıyorum.

## Önek şeması

```
[ sabit ]    sistem talimatları
[ sabit ]    referans belgeler
[ sabit ]    örnekler
[ değişen ]  güncel soru   <- yalnızca bu kısım yeni
```

## Hatırlatmalar

- Fiyatlar, asgari uzunluklar ve süreler değişir. Sağlayıcınızın güncel dokümantasyonuna bakın.
- Önbellekleme cevapları değiştirmez. Tekrarlanan girdinin nasıl işlendiğini ve faturalandığını değiştirir.
