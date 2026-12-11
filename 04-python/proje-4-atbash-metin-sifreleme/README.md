# Türkçe Karakter Destekli Atbash Metin Şifreleme

29 harfli Türkçe alfabeye göre simetrik karakter eşleme tablosu kullanarak metin dosyalarını şifreleyen, şifreli metni tekrar orijinal haline çözen ve işlem sürelerini raporlayan Python uygulamasıdır.

## Çalışma Mantığı
- **Türkçe Alfabe Eşlemesi:** 29 harfli küçük ve büyük Türkçe alfabe dizileri ters çevrilerek birebir eşleme sözlüğü oluşturulur (`a <-> z`, `A <-> Z`, `ç <-> v`, `ğ <-> ü` vb.).
- **Simetrik Şifreleme ve Çözme:** Aynı dönüşüm fonksiyonu hem şifreleme hem de şifre çözme adımlarında kullanılır.
- **Karakter Bütünlüğü:** Büyük/küçük harf ayrımı korunurken boşluklar, rakamlar ve noktalama işaretleri değiştirilmeden aktarılır.
- **Doğrulama ve Raporlama:** Çözülen metnin giriş metniyle birebir eşleştiği doğrulanır; şifreleme ve çözme süreleri `operation_report.txt` dosyasına yazılır.

## Dosya Yapısı
- `atbash_sifreleme.py`: Şifreleme, çözme ve raporlama kaynak kodu.
- `giris.txt`: Şifrelenecek örnek giriş metni.
- `sifrelenmis_metin.txt`: Atbash algoritmasıyla üretilen şifreli çıktı.
- `cozulmus_metin.txt`: Şifreli metnin geri çözülmesiyle elde edilen doğrulama çıktısı.
- `operation_report.txt`: İşlem süreleri ve bütünlük doğrulama raporu.

## Çalıştırma
```bash
python atbash_sifreleme.py