#include <LiquidCrystal.h> 

// Khai báo các chân kết nối LCD
LiquidCrystal lcd(12, 11, 5, 4, 3, 2); 

#define LM35 A0 // Chân cảm biến nhiệt độ LM35
float tempCelsius; // Biến lưu trữ nhiệt độ theo độ C
float tempFahrenheit; // Biến lưu trữ nhiệt độ theo độ F

unsigned long elapsedTime = 0; // Biến thời gian trôi qua

bool isReading = false; // Biến điều khiển việc gửi dữ liệu

void setup() {
  lcd.begin(16, 2);   // Khởi tạo màn hình LCD
  Serial.begin(9600); // Khởi tạo giao tiếp Serial
}

void loop() {
  // Kiểm tra nếu có dữ liệu gửi đến từ Serial (từ Python)
  if (Serial.available()) {
    char command = Serial.read(); // Đọc ký tự gửi từ Serial
    if (command == 'S') {
      // Bắt đầu gửi dữ liệu
      isReading = true;
    } else if (command == 'P') {
      // Dừng gửi dữ liệu
      isReading = false;
    }
  }

  // Nếu đang đọc dữ liệu (khi nút "Start" trong Python được nhấn)
  if (isReading) {
    if (millis() - elapsedTime >= 1000) { // Cập nhật mỗi giây
      elapsedTime = millis();

      // Đọc giá trị từ cảm biến LM35 và tính toán nhiệt độ
      tempCelsius = (5.0 * (float)analogRead(LM35) * 100.0 / 1023.0); // Độ C
      tempFahrenheit = (tempCelsius * 1.8) + 32.0; // Độ F

      // Hiển thị nhiệt độ lên LCD
      lcd.clear();
      lcd.setCursor(0, 0);
      lcd.print("Temp C: ");
      lcd.print(tempCelsius);
      lcd.print(" C");
      lcd.setCursor(0, 1);
      lcd.print("Temp F: ");
      lcd.print(tempFahrenheit);
      lcd.print(" F");

      // Gửi dữ liệu nhiệt độ qua Serial
      Serial.print(tempCelsius);  // Gửi nhiệt độ C
      Serial.print(',');
      Serial.println(tempFahrenheit);  // Gửi nhiệt độ F
    }
  }
}
