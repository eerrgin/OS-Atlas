# 05 - Android

## Genel bakış

Android, mobil cihazlar ve farklı form faktörleri için geliştirilen bir yazılım platformudur. Android Open Source Project (AOSP), platformun açık kaynak temelini sağlar. Ticari cihazlarda üretici özelleştirmeleri ve ek servisler bulunabilir.

## Mimari katmanlara genel bakış

- Linux kernel tabanı
- Donanım soyutlama katmanı (HAL)
- Yerel sistem kütüphaneleri ve çalışma zamanı
- Android framework API'leri
- Uygulamalar ve uygulama süreçleri

Bu katmanlar kavramsal bir özettir; gerçek cihaz ve Android sürümüne göre ayrıntılar değişebilir.

## Güvenlik ve uygulama modeli

Android uygulamaları normalde ayrı uygulama kimlikleri ve sandbox yaklaşımıyla çalışır. İzinler, uygulama imzalama, güvenli önyükleme ve güncelleme mekanizmaları güvenlik modelinin parçalarıdır. Üretici desteği ve güncelleme takvimi cihazdan cihaza değişebilir.

## İnceleme başlıkları

- AOSP ve üretici katmanları
- ART çalışma zamanı
- APK/AAB ve uygulama dağıtımı
- İzinler ve uygulama sandbox'ı
- Güncelleme ve cihaz desteği
- Güç yönetimi ve mobil performans

## Kaynaklar

- https://source.android.com/
- https://developer.android.com/
