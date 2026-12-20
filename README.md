# OS-Atlas
### Operating Systems Atlas | İşletim Sistemleri Atlası

**OS-Atlas**, masaüstü, sunucu, mobil ve gömülü platformlardaki işletim sistemlerini mimari, güvenlik, performans, dosya sistemleri, yazılım ekosistemi ve kullanım senaryoları açısından inceleyen bağımsız bir eğitim ve araştırma projesidir.

**Project status:** Research and documentation in progress  
**Dil / Language:** Türkçe ağırlıklı, teknik terimler gerektiğinde İngilizce  
**Scope:** Windows, Linux, macOS, Android, iOS, BSD/Unix, ChromeOS ve gerçek zamanlı işletim sistemleri.

> OS-Atlas bağımsız bir eğitim projesidir. Microsoft, Apple, Google, Linux dağıtımları veya burada adı geçen diğer kuruluşlarla bağlantılı, onlar tarafından desteklenen ya da onaylanan resmî bir proje değildir.

## Amaç

İşletim sistemlerini yalnızca kullanıcı arayüzlerine göre sıralamak yerine, hangi tasarım kararlarının hangi kullanım alanlarında anlamlı olduğunu açıklamak. Her karşılaştırmada ölçütleri, varsayımları, kaynakları ve bilinen sınırlamaları görünür kılmak.

## İçindekiler

| Bölüm | İçerik |
|---|---|
| [01 - Temel kavramlar](docs/01-fundamentals/README.md) | İşletim sistemi, çekirdek, süreç, bellek ve sistem çağrıları |
| [02 - Windows](docs/02-windows/README.md) | Windows istemci ve sunucu ailesi |
| [03 - Linux](docs/03-linux/README.md) | Linux çekirdeği ve dağıtımlar |
| [04 - macOS](docs/04-macos/README.md) | Apple masaüstü işletim sistemi |
| [05 - Android](docs/05-android/README.md) | Android platformu ve uygulama modeli |
| [06 - iOS ve iPadOS](docs/06-ios-ipados/README.md) | Apple mobil platformları |
| [07 - BSD ve Unix](docs/07-bsd-unix/README.md) | FreeBSD, OpenBSD, NetBSD ve Unix yaklaşımı |
| [08 - ChromeOS](docs/08-chromeos/README.md) | ChromeOS ve web merkezli bilgisayar kullanımı |
| [09 - RTOS](docs/09-rtos/README.md) | Gerçek zamanlı işletim sistemleri |
| [10 - Çekirdek mimarileri](docs/10-kernel-architectures/README.md) | Monolitik, mikro çekirdek ve hibrit yaklaşımlar |
| [11 - Dosya sistemleri](docs/11-file-systems/README.md) | NTFS, ext4, XFS, APFS, ZFS ve diğerleri |
| [12 - Güvenlik](docs/12-security/README.md) | Yetkilendirme, izolasyon, güncelleme ve tehdit modeli |
| [13 - Performans](docs/13-performance/README.md) | Tekrarlanabilir test ve ölçüm ilkeleri |
| [14 - Karşılaştırma matrisi](docs/14-comparison-matrix/README.md) | Ortak ölçütlerle sistem karşılaştırması |

## Karşılaştırma yöntemi

Her sistem şu başlıklarda değerlendirilir:

- **Mimari:** çekirdek tasarımı, süreç ve bellek yönetimi.
- **Güvenlik:** yetki modeli, uygulama izolasyonu, güncelleme yaklaşımı.
- **Performans:** ölçüm koşulları açıkça belirtilmiş CPU, bellek, depolama ve güç testleri.
- **Uyumluluk:** donanım, sürücü, uygulama ve dosya biçimi desteği.
- **Yönetim:** paket/uygulama dağıtımı, yapılandırma ve bakım.
- **Kullanım alanı:** masaüstü, sunucu, mobil, ağ ve gömülü sistemler.

Tek bir "en iyi işletim sistemi" sonucu üretmek yerine, senaryoya göre güçlü ve zayıf yönleri açıklıyoruz. Ölçülmemiş performans değerleri yayımlamıyoruz.

## Bilgi kalitesi ve kaynak ilkeleri

1. Teknik açıklamalar özgün cümlelerle hazırlanır; başka dokümanlardan paragraf kopyalanmaz.
2. Öncelik üreticilerin ve projelerin resmî teknik belgelerine verilir.
3. Her teknik iddiada mümkün olduğunda kaynak bağlantısı ve erişim tarihi bulunur.
4. Sürümden sürüme değişebilecek bilgiler sürüm ve tarih bağlamıyla yazılır.
5. Tahminler, görüşler ve ölçülmüş sonuçlar birbirinden ayrılır.
6. Üçüncü taraf metin, kod, ekran görüntüsü, logo ve görseller ancak kullanım izni ve lisans koşulları kontrol edilerek eklenir.

## Katkı

Düzeltme ve katkı göndermeden önce [CONTRIBUTING.md](CONTRIBUTING.md) dosyasını okuyun. Kaynak, sürüm ve test koşullarını belirtmeyen karşılaştırmalar kabul edilmeyebilir.

## Lisans ve marka notu

Bu depoda OS-Atlas için özgün olarak hazırlanan açıklayıcı metinler ve özgün diyagramlar **CC BY 4.0** koşullarıyla paylaşılır. Bu lisans üçüncü taraf materyalleri, işletim sistemi adlarını, logoları, ticari markaları veya harici bağlantılardaki içerikleri kapsamaz. Ayrıntı: [CONTENT-LICENSE.md](CONTENT-LICENSE.md) ve [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

Bu depo şu anda üçüncü taraf kodu veya işletim sistemi dağıtım dosyalarını yeniden dağıtmayı amaçlamaz. İleride eklenecek yazılım kodları için ayrı bir yazılım lisansı ve bağımlılık lisans incelemesi yapılacaktır.

## Kaynaklar

Başlangıç kaynak listesi: [SOURCES.md](SOURCES.md).

---
**OS-Atlas** · Independent educational documentation project.

## Benchmark laboratuvarı

OS-Atlas artık Windows, Linux ve macOS üzerinde test edilmek üzere tasarlanmış, bağımlılıksız bir Python ölçüm aracı da içerir. Sistem bilgilerini ve tekrarlanan CPU iş yükünü JSON raporuna kaydeder; disk testi yalnızca açıkça etkinleştirildiğinde geçici dosya kullanır.

- [Benchmark Lab rehberi](docs/15-benchmark-lab/README.md)
- [Aracı çalıştırma ve metodoloji](benchmarks/README.md)
- [Python benchmark aracı](benchmarks/run_benchmarks.py)
- [Testler](benchmarks/test_benchmarks.py)
- [Sonuç şablonu](benchmarks/results/results-template.csv)

Gerçek donanım ölçümleri henüz yayımlanmamıştır. Proje ölçülmemiş sonuçları uydurmaz ve farklı donanımların sonuçlarını doğrudan işletim sistemi puanı olarak sunmaz.
