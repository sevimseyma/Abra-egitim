// STM32 Nucleo-C031C6 I2C Example
// Simulation: https://wokwi.com/projects/483656645138899969

#include "LiquidCrystal_I2C.h"
#include "Servo.h"

#define I2C_ADDR    0x27
#define LCD_COLUMNS 20
#define LCD_LINES   4


LiquidCrystal_I2C lcd(I2C_ADDR, LCD_COLUMNS, LCD_LINES);
Servo degree;
const byte potansiyometre=A0;
int pot_deger;

void setup() {
  Serial.begin(9600);
  degree.attach(9);

  lcd.init();
  lcd.backlight();

  Serial.println("Program basladi");

}

void loop() {
  pot_deger=analogRead(potansiyometre);
  int servo_deger=map(pot_deger,0,1023,0,180);
  degree.write(servo_deger);
  lcd.setCursor(0,0);
  lcd.print("Servo kontrol");
  lcd.setCursor(0,1);
  lcd.print("Aci: ");
  lcd.print(servo_deger);
  lcd.print("   ");
  delay(100);

}
