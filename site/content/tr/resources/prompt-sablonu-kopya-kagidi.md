---
id: prompts
title: Prompt Şablonu Kopya Kağıdı (yazdırılabilir)
description: Doldurulabilir bir istem şablonu, yedi alışkanlığın kontrol listesi ve zayıf yapay zeka cevaplarını teşhis etmek için bir tablo.
date: 2026-11-21
---

## Doldurulabilir şablon

```
Rol: Sen [hedef kitleye] yardım eden bir [rol]sün.
Amaç: [sonucun ne için kullanılacağı].
Bağlam: [olgular, yapıştırılan materyal, kısıtlar].
Görev: [yapılacak somut iş].
Biçim: [yapı, uzunluk, ton].
Kalite ölçütü: [uyulacak kurallar; emin değilsen söyle].
```

## Yedi alışkanlık

- [ ] Amacı ve hedef kitleyi belirttim.
- [ ] Modelin bilemeyeceği bağlamı ekledim.
- [ ] Çıktının tam biçimini ve uzunluğunu tarif ettim.
- [ ] Üslup önemliyse bir iki örnek ekledim.
- [ ] Büyük görevi adımlara böldüm.
- [ ] "İyi"nin ne olduğunu, "emin değilsen söyle" dahil, tanımladım.
- [ ] Yalnızca "tekrar dene" demek yerine belirli geri bildirimle yineleyeceğim.

## Zayıf bir cevabı teşhis edin

| Belirti | Çözüm |
| --- | --- |
| Çok genel | Hedef kitleyi ve somut bir senaryoyu ekleyin |
| Yanlış biçim | Yapıyı ve uzunluğu belirtin |
| Çok uzun | Sözcük sayısı ya da madde sayısı belirleyin |
| Uydurma bilgiler | Kaynak metin verin; "bilinmiyor" demesine izin verin |
| Bir kuralı yok sayıyor | Kuralı sona koyun; kısa ve açık yazın |
| Tutarsız | Bir örnek ve bir kontrol listesi ekleyin |

## Göndermeden önce

- [ ] Parola, özel müşteri verisi ya da gizli dosya yok.
- [ ] Bu aracın konuşmalarımı nasıl kullandığını biliyorum.
- [ ] Önemli olguları kendim doğrulayacağım.
