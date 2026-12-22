# 03 - Linux

## Linux nedir?

Linux, özgür ve açık kaynaklı bir işletim sistemi çekirdeğidir. Günlük kullanımda "Linux işletim sistemi" denildiğinde çoğunlukla Linux çekirdeğini, sistem araçlarını, paket yöneticisini ve masaüstü ortamını bir araya getiren bir dağıtım kastedilir.

## Dağıtım örnekleri

- **Debian:** Kararlılık ve geniş paket deposu yaklaşımıyla bilinir.
- **Ubuntu:** Masaüstü, sunucu ve bulut kullanımlarında yaygın bir dağıtımdır.
- **Fedora:** Yeni teknolojileri ve açık kaynak ekosistemini yakından takip eder.
- **Linux Mint:** Masaüstü kullanımına odaklanan bir dağıtımdır.
- **Arch Linux:** Kullanıcıya sistemini ayrıntılı biçimde kurup yapılandırma esnekliği sunar.
- **openSUSE:** Farklı yönetim ve kurumsal kullanım seçenekleri sunar.

Bu kısa tanımlar genel yönelimleri anlatır; her dağıtımın sürümü ve türevi ayrıca incelenmelidir.

## Teknik inceleme başlıkları

- Linux çekirdeği ve modüller
- systemd ve alternatif başlatma sistemleri
- APT, DNF, Pacman ve diğer paket yöneticileri
- ext4, XFS, Btrfs ve ZFS desteği
- Kullanıcı/grup izinleri, capabilities ve güvenlik modülleri
- Masaüstü ortamları ve Wayland/X11
- Sunucu, konteyner ve bulut senaryoları

## Önemli ayrım

Linux çekirdeği ile GNU kullanıcı alanı araçları aynı şey değildir. Her Linux dağıtımı aynı paketleri, varsayılan ayarları veya destek süresini sunmaz.

## Mimari bilgiden uygulamaya

Bu sayfa işletim sistemi mimarisinin haritasını verir. Terminal pratiği, Bash/Python/C programlama, süreç ve servis yönetimi, ağ, depolama, hata ayıklama ve güvenli işletim için **[Ergin Linux Lab — 14 modüllük uygulamalı müfredat](https://github.com/eerrgin/ergin-linux-lab/tree/main/egitim)** kullanılabilir.

Çekirdek iç yapısını kaynak kod ve sürüm sabitleyerek incelemek için **[Kodların Derin Analizi — Linux](https://github.com/eerrgin/Kodlarin-Derin-Analizi/blob/main/systems/linux.md)** sayfasına geç.

## Resmî kaynaklar

- https://www.kernel.org/
- https://docs.kernel.org/
- https://www.debian.org/doc/
- https://ubuntu.com/tutorials
- https://docs.fedoraproject.org/
