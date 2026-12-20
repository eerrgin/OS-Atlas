# 11 - Dosya sistemleri

## Amaç

Dosya sistemi, dosya ve dizinlerin depolama aygıtında nasıl düzenlendiğini, adlandırıldığını ve erişildiğini tanımlar. Özellikler; işletim sistemi, sürüm, yapılandırma ve depolama donanımına bağlıdır.

## Örnekler

| Dosya sistemi | Yaygın bağlam | İncelenecek özellikler |
|---|---|---|
| NTFS | Windows | ACL, günlükleme, Windows özellikleri |
| FAT32 / exFAT | Çıkarılabilir medya ve uyumluluk | Platformlar arası destek ve dosya boyutu sınırları |
| ext4 | Linux | Günlükleme, olgunluk ve genel amaçlı kullanım |
| XFS | Linux | Büyük dosya sistemleri ve paralel I/O davranışı |
| Btrfs | Linux | Copy-on-write, snapshot ve checksum özellikleri |
| APFS | Apple platformları | Snapshot, şifreleme ve flash depolama tasarımı |
| ZFS | BSD ve Linux ekosistemleri | Havuz, checksum, snapshot ve veri bütünlüğü |

Tablo, tüm sistemlerde aynı özelliklerin bulunduğu veya her senaryoda aynı performansın elde edildiği anlamına gelmez.

## Test ilkeleri

Dosya sistemi kıyaslamasında aynı donanım, aynı veri kümesi, aynı blok boyutu, aynı önbellek koşulları ve aynı iş yükü kullanılmalıdır. Test öncesi ve sonrası veri bütünlüğü kontrol edilmelidir.

## Kaynaklar

- https://learn.microsoft.com/windows/
- https://docs.kernel.org/
- https://openzfs.org/
- https://support.apple.com/guide/security/welcome/web
