#include <LiquidCrystal.h>

// Khai báo chân
#define LM35 A0
#define POT A1
#define LED 13

// LCD: RS, EN, D4, D5, D6, D7
LiquidCrystal lcd(12, 11, 5, 4, 3, 2);

// Biến
float tempC;
int potValue;
unsigned long elapsedTime = 0;

void setup() {
  lcd.begin(16, 2);
  Serial.begin(9600);
  pinMode(LED, OUTPUT);
  digitalWrite(LED, LOW);
}

void loop() {
  if (millis() - elapsedTime >= 500) {
    elapsedTime = millis();

    // Đọc dữ liệu
    tempC = analogRead(LM35) * 5.0 * 100.0 / 1023.0;
    potValue = analogRead(POT);

    // Gửi dữ liệu nhiệt độ cho máy tính qua Serial (Python sẽ đọc cái này)
    Serial.println(tempC);

    // Hiển thị lên LCD
    lcd.clear();
    lcd.setCursor(0, 0);
    lcd.print("Nhiet do: ");
    lcd.print(tempC, 1);
    lcd.print((char)223); // ký hiệu độ
    lcd.print("C");

    lcd.setCursor(0, 1);
    lcd.print("Pot: ");
    lcd.print(potValue);

    // Bật LED nếu nhiệt độ > 30
    if (tempC > 30.0) {
      digitalWrite(LED, HIGH);
    } else {
      digitalWrite(LED, LOW);
    }
  }
}
