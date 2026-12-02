---
id: agents
title: Yapay Zeka Ajanı Tasarım Kontrol Listesi (yazdırılabilir)
description: İş akışı ile ajan arasında seçim yapmak ve ilk ajanınızı güvenle devreye almak için bir kontrol listesi.
date: 2026-11-23
---

## Ajana ihtiyacım var mı?

- [ ] Tek bir istem işi yapamıyor.
- [ ] Adımlar yol boyunca bulunanlara bağlı (aksi hâlde sabit bir iş akışı kullanın).
- [ ] Sonuç testler, kurallar ya da bir insan tarafından kontrol edilebilir.

## İşi tanımlayın

- [ ] Net bir bitiş çizgisi olan tek ve dar bir hedef.
- [ ] Yazılı talimatlar: hedef, izin verilen araçlar, emin olunmadığında ne yapılacağı.
- [ ] Ne zaman durup bir insana soracağına dair bir kural.

## Araçlar

- [ ] Salt okunur araçlarla başlayın: arama, okuma, listeleme.
- [ ] Her aracın net bir adı, açıklaması ve küçük, odaklı bir eylemi var.
- [ ] Hata mesajları, sonraki olarak neyin denenebileceğini açıklıyor.
- [ ] Yazma, gönderme ve silme araçları en son, eklenecekse eklenir.

## Sınırlar ve güvenlik

- [ ] En fazla adım sayısı, token bütçesi ve zaman aşımı belirlendi.
- [ ] Geri alınamayan veya maliyetli her şey için insan onayı.
- [ ] Web sayfalarından ve e-postalardan gelen metin, talimat değil veri olarak ele alınıyor.
- [ ] Dosyalara, hesaplara ve gizli bilgilere en az erişim.
- [ ] Araç çağrılarının ve sonuçlarının tam kaydı.

## Test edin ve iyileştirin

- [ ] Beklenen sonuçları olan 10 ila 20 gerçek örnek.
- [ ] Başarı oranını, çalıştırma başına maliyeti ve hata türlerini izleyin.
- [ ] Daha büyük bir model seçmeden önce araçları ve talimatları iyileştirin.

## Döngü

```
hedef -> model karar verir -> araç çalışır -> sonuç modele döner -> bitene kadar tekrarla
```
