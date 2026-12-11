# Metin Analizi, Arama ve Değiştirme Uygulaması

Kullanıcıdan alınan metin veya `.txt` dosyası üzerinde istatistiksel analiz yapan, kelime arama/değiştirme işlemlerini uygulayan ve işlem sürelerini `operation_report.txt` dosyasına kaydeden Python uygulamasıdır.

## Kelime ve Cümle Ayrımı Kuralları
- **Kelime Ayrımı:** Metin Türkçe karakter uyumlu biçimde (`I -> ı`, `İ -> i`) küçük harfe çevrilir ve boşluk karakterlerine (`split()`) göre parçalanır. Her parçanın başındaki ve sonundaki noktalama işaretleri (`.,!?;:()[]{}"'`) temizlendikten sonra boş olmayan öğeler kelime olarak sayılır.
- **Cümle Ayrımı:** Soru işareti (`?`) ve ünlem (`!`) karakterleri noktaya (`.`) dönüştürülerek metin nokta karakterinden bölünür; yalnızca boşluk karakterlerinden oluşan parçalar elenerek geçerli cümleler sayılır.
- **Arama ve Değiştirme:** Tam kelime eşleşmesi için düzenli ifadelerde kelime sınırı (`\b...\b`) ve büyük/küçük harf duyarsız (`re.IGNORECASE`) arama kullanılır.

## Özellikler
- **Esnek Girdi:** `.txt` dosyasından okuma veya konsoldan doğrudan metin girişi.
- **Metin İstatistikleri:** Toplam kelime sayısı, ortalama kelime uzunluğu, en sık geçen kelime ve toplam cümle sayısı hesaplama.
- **Etkileşimli Güncelleme:** Bulunan kelimeyi kullanıcı onayıyla değiştirme ve kaynak dosyayı güncelleme.
- **Performans Raporu:** Analiz, arama ve değiştirme sürelerini `time.perf_counter()` ile ölçerek en uzun/en kısa işlemlerle birlikte `operation_report.txt` dosyasına yazma.

## Çalıştırma
```bash
python metin_analizi.py