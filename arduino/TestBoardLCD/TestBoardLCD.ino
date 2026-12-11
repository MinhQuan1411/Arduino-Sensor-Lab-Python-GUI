#include <LiquidCrystal.h>

#define LM35 A0
#define LED 13

LiquidCrystal lcd(12, 11, 5, 4, 3, 2);

float tempCelsius;         // độ C
float tempFahrenheit;      // độ F
float preTempCelsius;      // để so sánh nhiệt độ cũ
unsigned long elapsedTime;

void setup() {
  lcd.begin(16, 2);           // Khởi tạo LCD 16x2
  Serial.begin(9600);         // Serial monitor
  pinMode(LED, OUTPUT);       // LED trên chân 13
  digitalWrite(LED, LOW);     // Tắt LED ban đầu
}

void loop() {
  if (millis() - elapsedTime >= 100) {
    elapsedTime = millis();

    // Đọc nhiệt độ từ LM35
    tempCelsius = (5.0 * (float)analogRead(LM35) * 100.0 / 1023.0);
    tempFahrenheit = (tempCelsius * 1.8) + 32.0;

    // Kiểm tra nếu có thay đổi nhiệt độ
    if (tempCelsius != preTempCelsius) {
      lcd.setCursor(7, 0);
      lcd.print("         ");  // Xóa dòng cũ
      lcd.setCursor(7, 1);
      lcd.print("         ");  // Xóa dòng cũ
    }

    // Hiển thị nhiệt độ lên LCD
    lcd.setCursor(0, 0);
    lcd.print("TEMP ");
    lcd.print(char(223));
    lcd.print("C:");
    lcd.print(tempCelsius);
    lcd.print(char(223));
    lcd.print("C");

    lcd.setCursor(0, 1);
    lcd.print("TEMP ");
    lcd.print(char(223));
    lcd.print("F:");
    lcd.print(tempFahrenheit);
    lcd.print(char(223));
    lcd.print("F");

    // Kiểm tra điều kiện nhiệt độ > 30°C
    if (tempCelsius > 30.0) {
      digitalWrite(LED, HIGH);        // Bật LED
      Serial.print(tempCelsius);
      Serial.println("°C - LED ON");
    } else {
      digitalWrite(LED, LOW);         // Tắt LED
      Serial.print(tempCelsius);
      Serial.println("°C - LED OFF");
    }

    preTempCelsius = tempCelsius;
  }
}