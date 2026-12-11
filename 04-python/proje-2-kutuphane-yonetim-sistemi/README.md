# Kütüphane Yönetim Sistemi (ZeroMQ & PyQt5)

ZeroMQ (`REQ/REP` mimarisi) ve PyQt5 kullanılarak geliştirilmiş istemci-sunucu tabanlı kütüphane otomasyon uygulamasıdır.

## Özellikler
- **Listeleme:** Kayıtlı tüm kitapları ISBN, kitap adı, yazar ve mevcut stok adediyle tabloda görüntüleme.
- **Arama:** Kitap adı veya yazar adına göre büyük/küçük harf duyarsız arama.
- **Yeni Kitap Ekleme:** Açılır form penceresi (`QDialog`) üzerinden veri doğrulamalı yeni kayıt ekleme.
- **Ödünç Alma ve İade Etme:** Tablodan seçilen kitabın stok adedini sunucu üzerinde güncelleme (stok kontrolü ve toplam demirbaş sınırı dahil).
- **Kalıcı Depolama:** Tüm veriler `ornek.json` dosyasında UTF-8 formatında saklanır.

Uygulama iki ayrı terminal üzerinden çalıştırılır. Sunucuyu başlatın: python sunucu.py
İstemci arayüzünü başlatın: python istemci.py

## Kurulum
Gerekli Python kütüphanelerini yükleyin:
```bash
pip install pyzmq PyQt5

