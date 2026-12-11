#include <LiquidCrystal.h>

// Khai báo các chân kết nối LCD
LiquidCrystal lcd(12, 11, 5, 4, 3, 2);

#define LM35 A0  // Chân cảm biến nhiệt độ LM35

float tempCelsius;    // Biến lưu nhiệt độ độ C
float tempFahrenheit; // Biến lưu nhiệt độ độ F
float preTempCelsius; // Biến lưu giá trị nhiệt độ C trước đó để so sánh
unsigned long elapsedTime; // Biến lưu thời gian đã trôi qua để kiểm soát độ trễ

void setup() {
  lcd.begin(16, 2); // Khởi tạo LCD 16x2
  Serial.begin(9600); // Khởi tạo giao tiếp Serial để gửi dữ liệu nhiệt độ
}

void loop() {
  // Kiểm tra mỗi 100ms để đọc dữ liệu từ cảm biến
  if (millis() - elapsedTime >= 100) {
    elapsedTime = millis(); // Cập nhật thời gian trôi qua

    // Đọc giá trị cảm biến và chuyển đổi sang độ C
    int analogValue = analogRead(LM35);
    tempCelsius = (5.0 * analogValue * 100.0) / 1023.0;

    // Chuyển đổi sang độ F
    tempFahrenheit = (tempCelsius * 1.8) + 32.0;

    // Kiểm tra xem nhiệt độ có thay đổi so với lần đọc trước không
    if (tempCelsius != preTempCelsius) {
      lcd.setCursor(7, 0);
      lcd.print("         "); // In 9 khoảng trắng để xóa
      lcd.setCursor(7, 1);
      lcd.print("         "); // In 9 khoảng trắng để xóa
    }

    // Hiển thị nhiệt độ lên LCD
    lcd.setCursor(0, 0);
    lcd.print("TEMP ");
    lcd.print(char(223));  // Ký hiệu độ
    lcd.print("C:");
    lcd.print(tempCelsius, 1); // Hiển thị nhiệt độ C với 1 chữ số thập phân
    lcd.print(char(223));  // Ký hiệu độ
    lcd.print("C");

    lcd.setCursor(0, 1);
    lcd.print("TEMP ");
    lcd.print(char(223));  // Ký hiệu độ
    lcd.print("F:");
    lcd.print(tempFahrenheit, 1); // Hiển thị nhiệt độ F với 1 chữ số thập phân
    lcd.print(char(223));  // Ký hiệu độ
    lcd.print("F");

    // Gửi giá trị nhiệt độ qua cổng Serial
    Serial.print(tempCelsius);
    Serial.print(',');
    Serial.println(tempFahrenheit);

    // Lưu giá trị nhiệt độ hiện tại để so sánh lần đọc sau
    preTempCelsius = tempCelsius;
  }
}
