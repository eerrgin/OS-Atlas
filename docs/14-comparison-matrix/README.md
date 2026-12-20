# 14 - İşletim sistemi karşılaştırma matrisi

Bu tablo ilk araştırma haritasıdır. "Değişir" ifadesi eksik bilgi değil, sürüm/cihaz/dağıtım farklarının önemli olduğuna dair uyarıdır. Bu tablo benchmark sonucu veya mutlak sıralama değildir.

| Sistem ailesi | Tipik cihaz | Lisans/dağıtım modeli | Özelleştirme | Uygulama ekosistemi |
|---|---|---|---|---|
| Windows | PC ve sunucu | Ticari; bazı bileşenler farklı lisanslı | Orta-yüksek | Geniş masaüstü ve kurumsal |
| Linux dağıtımları | PC, sunucu, bulut, gömülü | Çoğunlukla açık kaynak; bileşen lisansları değişir | Yüksek | Dağıtım ve masaüstüne göre değişir |
| macOS | Mac | Apple tarafından dağıtılan tescilli sistem; bazı açık kaynak bileşenler | Orta | Mac uygulama ekosistemi |
| Android | Telefon, tablet, TV ve gömülü | AOSP açık kaynak temeli ve üreticiye bağlı bileşenler | Üretici/cihaza göre değişir | Mobil uygulama ekosistemi |
| iOS/iPadOS | iPhone ve iPad | Apple tarafından dağıtılan tescilli sistem | Sınırlı | Apple mobil uygulama ekosistemi |
| BSD ailesi | Sunucu, ağ ve özel amaçlı cihazlar | BSD lisansları ve proje koşulları | Yüksek | Daha niş; kullanım alanına göre değişir |
| ChromeOS | Chromebook | Google platformu; açık kaynak bileşenler mevcut | Sınırlı-orta | Web merkezli, desteklenen ek uygulama ortamları |
| RTOS | Mikrodenetleyici ve gömülü cihazlar | Projeye göre açık kaynak veya ticari | Projeye göre değişir | Belirli gömülü görevler |

## Senaryoya göre değerlendirme

| Senaryo | İncelenmesi gereken öncelikler |
|---|---|
| Günlük masaüstü | Uygulama uyumluluğu, erişilebilirlik, güncelleme, donanım |
| Yazılım geliştirme | Araç zinciri, konteyner, terminal, hedef platform |
| Sunucu | Uzaktan yönetim, güvenlik, kararlılık, otomasyon |
| Mobil kullanım | Güç yönetimi, uygulama izinleri, güncelleme desteği |
| Gömülü cihaz | Bellek ayak izi, donanım desteği, gerçek zaman gereksinimi |
| Eğitim/lab | Sanallaştırma, dokümantasyon, maliyet ve geri yükleme kolaylığı |

## Puanlama yapılacaksa

İleride puanlama eklenirse ağırlıklar önceden açıklanmalı, her puan kanıtla desteklenmeli ve ölçülmeyen alanlar "veri yok" olarak bırakılmalıdır. Tek bir genel kazanan ilan edilmemelidir.
