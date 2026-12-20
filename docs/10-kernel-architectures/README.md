# 10 - Çekirdek mimarileri

## Monolitik çekirdek

Birçok temel işletim sistemi hizmeti çekirdek alanında çalışır. Bu yaklaşım performans ve doğrudan iletişim avantajları sağlayabilir; çekirdek alanındaki hata etkisi geniş olabilir.

## Mikro çekirdek

Çekirdek alanında yalnızca temel mekanizmalar tutulur; bazı hizmetler ayrı kullanıcı alanı süreçlerinde çalışır. İzolasyon ve modülerlik sağlayabilir; süreçler arası iletişim ve tasarım karmaşıklığı ek maliyet oluşturabilir.

## Hibrit yaklaşım

Bazı sistemler monolitik ve mikro çekirdek tasarımlarından farklı özellikleri bir arada kullanır. "Hibrit" etiketi tek başına performans veya güvenlik sonucu göstermez; gerçek tasarım bileşenleri incelenmelidir.

## Karşılaştırma ölçütleri

| Ölçüt | Sorulacak soru |
|---|---|
| Hata izolasyonu | Bir hizmet çökerse diğer bileşenler etkileniyor mu? |
| IPC | Bileşenler arası iletişim nasıl sağlanıyor? |
| Sürücü modeli | Sürücüler hangi ayrıcalık düzeyinde çalışıyor? |
| Performans | Geçiş ve iletişim maliyetleri nasıl ölçülüyor? |
| Genişletilebilirlik | Yeni hizmet ve sürücüler nasıl ekleniyor? |

## Not

Çekirdek türleri hakkında basit etiketlerden hareketle "daha güvenli" veya "daha hızlı" sonucu çıkarılmamalıdır. Uygulama ayrıntıları ve ölçümler gerekir.

## Kaynaklar

- https://docs.kernel.org/
- https://developer.apple.com/documentation/
- https://www.freebsd.org/
