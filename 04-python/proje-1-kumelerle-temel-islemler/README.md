# Kümelerle Temel İşlemler ve Performans Analizi

JSON dosyasından okunan iki tam sayı kümesi üzerinde birleşim, kesişim ve fark işlemlerini gerçekleştiren, her işlemin çalışma süresini ölçerek en hızlı ve en yavaş işlemi raporlayan Python uygulamasıdır.

## Özellikler
- **Küme İşlemleri:** Python `set` veri yapısı ile birleşim (`|`), kesişim (`&`) ve iki yönlü fark (`A - B`, `B - A`) hesaplama.
- **Hassas Süre Ölçümü:** `time.perf_counter()` ile mikrosaniye düzeyinde işlem süresi analizi.
- **Hata Yönetimi:** Eksik dosya (`FileNotFoundError`), bozuk JSON yapısı (`JSONDecodeError`) ve eksik anahtar (`KeyError`) durumlarına karşı güvenli çıkış.
- **Çıktı Raporlama:** Sıralı küme sonuçlarını ve performans karşılaştırmasını `cikti.json` dosyasına kaydetme.

## Çalıştırma
```bash
python kumeler.py