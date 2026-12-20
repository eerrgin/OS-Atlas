# 09 - Gerçek zamanlı işletim sistemleri (RTOS)

## Gerçek zaman ne demektir?

Gerçek zamanlı sistemlerde doğruluk yalnızca doğru sonucu üretmeye değil, sonucu tanımlı zaman sınırları içinde üretmeye de bağlıdır. Gerçek zamanlı olmak, mutlaka çok hızlı olmak anlamına gelmez; zamanlama davranışının öngörülebilir olması önemlidir.

## Türler

- **Hard real-time:** Belirlenmiş son tarihin kaçırılması sistem açısından kabul edilemez sonuç doğurabilir.
- **Firm real-time:** Süresi geçen sonuç değerini kaybeder; nadir kaçırmalar sistemin tamamını zorunlu olarak geçersiz kılmaz.
- **Soft real-time:** Son tarih önemlidir ancak gecikmeler kaliteyi düşürür, sistemi mutlaka başarısız kılmaz.

## Örnek platformlar

FreeRTOS ve Zephyr gibi projeler gömülü cihazlarda kullanılan örnek RTOS platformlarıdır. Seçim yapılırken donanım desteği, zamanlayıcı, bellek ayak izi, güvenlik, lisans ve bakım modeli değerlendirilmelidir.

## Ölçüm başlıkları

- Kesme gecikmesi
- Zamanlayıcı gecikmesi
- Görev geçiş süresi
- Öncelik terslenmesi yönetimi
- Bellek ve kaynak kısıtları
- Worst-case execution time (WCET) analizi

## Kaynaklar

- https://www.freertos.org/Documentation/
- https://docs.zephyrproject.org/
