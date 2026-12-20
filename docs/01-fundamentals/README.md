# 01 - İşletim sistemi temelleri

## İşletim sistemi nedir?

İşletim sistemi (Operating System, OS), uygulamalar ile donanım arasında kaynak yönetimi ve ortak hizmetler sağlayan sistem yazılımıdır. İşlemci zamanı, bellek, depolama, aygıt erişimi ve kullanıcı/uygulama yetkileri bu hizmetlerin başlıcalarıdır.

## Temel bileşenler

- **Kernel (çekirdek):** Ayrıcalıklı sistem işlevlerini ve donanım kaynaklarına erişimi yönetir.
- **Process (süreç):** Çalışan program örneği ve ona ait kaynak/çalışma bağlamıdır.
- **Thread (iş parçacığı):** Süreç içinde zamanlanabilen yürütme birimidir.
- **Virtual memory (sanal bellek):** Süreçlere adres alanı soyutlaması sağlar.
- **File system (dosya sistemi):** Verilerin kalıcı depolamada düzenlenmesini sağlar.
- **System call (sistem çağrısı):** Uygulamanın çekirdek hizmeti isteme arayüzüdür.
- **Driver (aygıt sürücüsü):** İşletim sistemi ile donanım/aygıt arasında iletişim kurar.

## Kullanıcı modu ve çekirdek modu

Modern genel amaçlı sistemlerde uygulama kodu çoğunlukla kısıtlı kullanıcı modunda çalışır. Çekirdek modu ise belirli ayrıcalıklı işlemleri yürütür. Bu ayrım, hatalı veya kötü niyetli uygulamaların tüm sistemi doğrudan kontrol etmesini zorlaştırır; tek başına tam güvenlik sağlamaz.

## İşletim sistemi türleri

- Masaüstü ve dizüstü sistemler
- Sunucu ve bulut sistemleri
- Mobil işletim sistemleri
- Gömülü işletim sistemleri
- Gerçek zamanlı işletim sistemleri (RTOS)
- Ağ ve depolama odaklı sistemler

## Kaynaklar

- Linux kernel documentation: https://docs.kernel.org/
- Microsoft Windows architecture: https://learn.microsoft.com/windows/
- Apple Platform Security: https://support.apple.com/guide/security/welcome/web
