---
id: rag
title: RAG Başlangıç Kontrol Listesi (yazdırılabilir)
description: İlk retrieval-augmented generation (RAG) projenizi planlamak, kurmak ve test etmek için adım adım kontrol listesi.
date: 2026-11-22
---

## Karar verin

- [ ] Materyal, her isteme yapıştırılamayacak kadar büyük.
- [ ] Küçük, gerçek bir kullanım örneği seçtim (örneğin bir SSS ya da bir kılavuz).
- [ ] Hangi belgeleri kimin görebileceğini biliyorum (erişim kuralları).

## Bilgiyi hazırlayın

- [ ] Belgeler toplandı ve temizlendi (menüler, tekrarlar kaldırıldı).
- [ ] Başlıklara ve paragraflara göre, küçük bir örtüşmeyle parçalara bölündü.
- [ ] Her parça, atıf yapılabilsin diye başlığını ve kaynağını koruyor.
- [ ] Embedding'ler, hem parçalar hem sorular için kullanılan tek bir embedding modeliyle oluşturuldu.
- [ ] Parçalar ve embedding'ler bir dizinde saklandı (vektör deposu ya da vektör aramalı veritabanı).

## Cevaplayın

- [ ] Soru aynı modelle embedding'e dönüştürülüyor.
- [ ] En iyi 3 ila 5 parça getiriliyor (kesin terimler için hibrit aramayı deneyin).
- [ ] İstem şunu söylüyor: yalnızca pasajlardan cevapla, [n] biçiminde atıf yap, bulunamazsa söyle.

## Test edin

- [ ] Bilinen cevapları ve kaynak sayfaları olan 20 test sorusu.
- [ ] Her sonuç doğru, kısmen doğru ya da yanlış olarak işaretlendi.
- [ ] Her hata için not aldım: getirme sorunu mu, üretim sorunu mu.
- [ ] Her seferinde tek şeyi değiştiriyorum: parça boyutu, hibrit arama, yeniden sıralama, istem.

## Yayına alın

- [ ] Kaynaklar kullanıcılara görünür.
- [ ] Kötü bir cevabı bildirmenin bir yolu var.
- [ ] Eski belge sürümleri kaldırıldı ya da etiketlendi.
- [ ] İlgili tüm sağlayıcıların gizlilik politikaları kontrol edildi.

## Üretim adımı için istem

```
Soruyu yalnızca aşağıdaki pasajları kullanarak cevapla.
Pasajlar cevabı içermiyorsa bulamadığını söyle.
Her iddiadan sonra pasaj numarasını [2] gibi belirt.
```
