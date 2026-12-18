# STM32 Servo Motor Açı Kontrolü ve UART Analizi

STM32 NUCLEO-C031C6 kartı kullanılarak potansiyometreden okunan analog değerin (`0-1023`) servo açı aralığına (`0-180°`) dönüştürüldüğü, açının I²C LCD ekranda gösterildiği ve açılış mesajının UART/Logic Analyzer ile doğrulandığı Wokwi simülasyon projesidir.

## Wokwi Simülasyon Bağlantısı
-https://wokwi.com/projects/483656645138899969

## Pin Bağlantıları
- **Potansiyometre:** SIG → `A0`, VCC → `5V`, GND → `GND`
- **Servo Motor:** PWM → `D9`, VCC → `5V`, GND → `GND`
- **I²C LCD (20x4, `0x27`):** SDA → `D2` (`PA10`), SCL → `D8` (`PA9`), VCC → `5V`, GND → `GND`
- **Logic Analyzer:** `D0` → UART TX (`PA2`), GND → `GND` (`9600 baud, 8N1`)

## Klasör İçeriği
- `sketch.ino`: Ana kontrol yazılımı (açılışta bir kez `Program basladi` UART mesajı gönderir).
- `diagram.json`: Wokwi devre ve kablo bağlantı şeması.
- `LiquidCrystal_I2C.h` / `.cpp` ve `libraries.txt`: Şablondan gelen I²C LCD sürücü dosyaları.
- `wokwi-logic.vcd`: Logic Analyzer üzerinden alınan UART dijital sinyal kaydı (`9600 baud, 8N1`).
- `devre.png`: Çalışan simülasyon ve LCD açı ekranı görüntüsü.
- `uart-analiz.png`: VCD kaydının UART protokol çözücüyle incelenmiş ekran görüntüsü.