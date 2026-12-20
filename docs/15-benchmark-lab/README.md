# 15 - Benchmark Lab

## Amaç
İşletim sistemleri hakkında ölçülebilir ve tekrarlanabilir gözlemler üretmek için başlangıç altyapısı. İlk sürüm sistem bilgilerini toplar, Python tabanlı deterministik CPU iş yükünü ölçer ve kullanıcı isterse geçici dosyayla basit sıralı disk testi yapar.

## Başlangıç
```bash
python benchmarks/run_benchmarks.py --output benchmarks/results/my-machine.json
```
Disk testi varsayılan olarak kapalıdır. İsteğe bağlı:
```bash
python benchmarks/run_benchmarks.py --disk-mb 128 --disk-dir ./benchmark-temp
```

## Ölçülen alanlar
- İşletim sistemi adı, sürümü ve mimarisi
- Python sürümü ve uygulaması
- Mantıksal CPU sayısı
- Desteklenen platformlarda RAM bilgisi
- Tekrarlanan CPU iş yükü süresi
- İsteğe bağlı geçici dosya ile sıralı disk okuma/yazma

## Bilimsel sınırlar
Bu araç tek başına işletim sistemlerini sıralamaz. CPU testi Python yorumlayıcısını da ölçer. Disk testi gerçek uygulama iş yüklerinin yerine geçmez; önbellek ve donanım etkilerine açıktır. Karşılaştırmalarda donanım, sürücü, güç profili, sürüm ve test koşulları belgelenmelidir.

## Belgeler
- [Kullanım kılavuzu](../../benchmarks/README.md)
- [Sonuç raporlama](../../benchmarks/results/README.md)
- [CSV şablonu](../../benchmarks/results/results-template.csv)
- [Kaynak kod](../../benchmarks/run_benchmarks.py)
- [Üç platformda otomatik test](../../.github/workflows/benchmark-tool.yml)

Henüz kontrollü gerçek cihaz ölçümü yapılmadığından örnek veya uydurma sonuç yayımlanmamıştır.
