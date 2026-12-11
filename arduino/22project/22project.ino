#include <Password.h>
#include <Keypad.h>
#include <Servo.h>

// Tạo đối tượng servo và đặt mật khẩu đúng "2468"
Servo myservo;
Password password = Password("2468");

// Định nghĩa bàn phím 4x4 theo hình (sử dụng ký tự đại diện cho các biểu tượng)
const byte ROWS = 4;
const byte COLS = 4;
char keys[ROWS][COLS] = {
  {'7', '8', '9', '/'},   // Hàng 1: 7 8 9 ÷
  {'4', '5', '6', '*'},   // Hàng 2: 4 5 6 ×
  {'1', '2', '3', '-'},   // Hàng 3: 1 2 3 −
  {'C', '0', '=', '+'}    // Hàng 4: ON/C, 0, =, +
};

// Gán chân nối của bàn phím (theo ví dụ sử dụng Arduino Uno)
byte rowPins[ROWS] = {9, 8, 7, 6};  
byte colPins[COLS] = {5, 4, 3, 2};   

// Khởi tạo đối tượng Keypad
Keypad keypad = Keypad(makeKeymap(keys), rowPins, colPins, ROWS, COLS);

// Forward declaration để trình biên dịch biết các hàm này sẽ được định nghĩa sau
void keypadEvent(char key);
void checkPassword();

void setup() {
  Serial.begin(9600);
  
  // Cài đặt chân LED
  pinMode(11, OUTPUT);  // LED xanh báo mật khẩu đúng
  pinMode(12, OUTPUT);  // LED đỏ báo mật khẩu sai
  
  // Gắn servo vào chân 13
  myservo.attach(13);
  
  // Gán hàm xử lý sự kiện cho bàn phím
  keypad.addEventListener(keypadEvent);
  
  Serial.println("Hệ thống sẵn sàng.");
  Serial.println("Nhập mật khẩu (2468) và nhấn '=' để kiểm tra, nhấn 'C' để xóa.");
}

void loop() {
  // Lấy phím bấm từ bàn phím
  char key = keypad.getKey();
  if (key) {
    keypadEvent(key);  // Gọi hàm xử lý sự kiện cho phím bấm
    delay(300);        // Delay debounce (ngăn phím bấm quá nhanh)
  }
}

// Hàm xử lý sự kiện bàn phím
void keypadEvent(char key) {
  Serial.print("Phím bấm: ");
  Serial.println(key);
  
  if (key == '=') {
    // Nhấn '=' để kiểm tra mật khẩu đã nhập
    checkPassword();
  } 
  else if (key == 'C') {
    // Nhấn 'C' để xóa mật khẩu đã nhập
    password.reset();
    Serial.println("Đã xóa mật khẩu.");
  } 
  else {
    // Thêm phím vào mật khẩu
    password.append(key);
    Serial.println("Mật khẩu đã được cập nhật.");
  }
}

// Hàm kiểm tra mật khẩu
void checkPassword() {
  if (password.evaluate()) {
    Serial.println("✅ Mật khẩu đúng!");
    digitalWrite(11, HIGH);   // Bật LED xanh
    myservo.write(90);        // Servo quay 90 độ (mở khóa)
    delay(1000);
    digitalWrite(11, LOW);    // Tắt LED xanh
  } else {
    Serial.println("❌ Sai mật khẩu!");
    digitalWrite(12, HIGH);   // Bật LED đỏ
    myservo.write(0);         // Servo quay về 0 độ (khóa)
    delay(1000);
    digitalWrite(12, LOW);    // Tắt LED đỏ
  }
  // Reset mật khẩu sau khi kiểm tra
  password.reset();
}
