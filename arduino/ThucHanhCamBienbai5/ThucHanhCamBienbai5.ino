#include <LiquidCrystal.h>

LiquidCrystal lcd(12, 11, 5, 4, 3, 2); 
#define LM35 A0

float tempCelsius;
float preTempCelsius;
unsigned long elapsedTime = 0;

void setup() {
  lcd.begin(16, 2);
  Serial.begin(9600);
}

void loop() {
  if (millis() - elapsedTime >= 100) {
    elapsedTime = millis();

    int rawValue = analogRead(LM35);
    tempCelsius = (5.0 * rawValue * 100.0) / 1023.0;

    if (tempCelsius != preTempCelsius) {
      lcd.clear();  // Xóa màn hình LCD để cập nhật giá trị mới
      lcd.setCursor(0, 0);
      lcd.print("Temp: ");
      lcd.print(tempCelsius);
      lcd.print((char)223);
      lcd.print("C");

      Serial.println(tempCelsius);  // ✅ Gửi chỉ nhiệt độ độ C

      preTempCelsius = tempCelsius;
    }
  }
}
