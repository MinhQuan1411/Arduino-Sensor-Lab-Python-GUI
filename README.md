# Arduino Sensor Lab – Cảm biến, cơ cấu chấp hành & giao diện Python (Tkinter / Matplotlib) qua Serial

Tổng hợp bài thực hành và bài kiểm tra môn **Cảm biến**. Arduino Uno đọc cảm biến (**LM35, MQ-2, biến trở, keypad 4×4**) và điều khiển cơ cấu chấp hành (**LED, servo SG90, động cơ DC qua L298N, LCD 16×2**). Máy tính chạy **Python** để giám sát và điều khiển qua **UART 9600 baud**: giao diện Tkinter, đồ thị nhiệt độ thời gian thực bằng Matplotlib.

---

## 1. Danh sách bài

| Bài | Arduino (`arduino/`) | Python (`python/`) | Giao thức Serial |
|---|---|---|---|
| **Bài 1 – Điều khiển 2 LED** | `ThucHanhCamBienBai1` (LED chân 13, 12) | `ThucHanhCamBienBai1.py`: 4 nút On/Off, nhãn trạng thái | PC → `o`/`x` (LED1), `1`/`0` (LED2); Arduino gửi lại đúng ký tự để xác nhận |
| **Bài 2/4 – LM35 hiển thị °C, °F** | `ThucHanhCamBienbai4` (LCD + LM35 A0, chu kỳ 100 ms) | `ThucHanhCamBienBai2.py`: 2 nhãn °C/°F | `"tC,tF\n"` |
| **Bài 5 – Đồ thị nhiệt độ** | `ThucHanhCamBienbai5` (chỉ gửi khi nhiệt độ thay đổi) | `ThucHanhCamBienBai5.py`: Matplotlib vẽ N điểm gần nhất, nhấn `q` để thoát | `"tC\n"` |
| **Bài 6 – Start/Stop + đồ thị** | `ThucHanhCamBienbai6` (gửi mỗi 1 s khi đang đo) | `ThucHanhCamBienBai6.py`: nút Start/Stop + `FuncAnimation` | PC → `S` (bắt đầu) / `P` (dừng); Arduino → `"tC,tF\n"` |
| **Kiểm tra – Board LM35 + biến trở** | `testboard`, `TestBoardLCD` (LCD, LED 13 sáng khi > 30 °C) | `TestBoardMachLM35.py`: đồ thị, tách số bằng regex | `"tC\n"` hoặc `"tC°C - LED ON"` |
| **Cảm biến khí gas MQ-2** | `MachThucHanhKhiGas` (D8 = ngõ ra số của MQ-2, LED xanh D6 / đỏ D7, LCD) | `MachThucHanhKhiGas.py` (đèn trạng thái), `giaodienGAS.py` (vẽ lưu đồ trên Canvas) | `1` = có gas, `0` = không |
| **Servo SG90** | `servoSG90` (biến trở A0 → góc 0–180°), `DieuKhienServoTuDong` / `testServo` (quét 0↔180°), `ServoQuay0-180` (bước 5°), `CodeArduinoServoDieuKhien` (nhận góc) | `DieuKhienServoPython.py` (nút −/0/+), `TestServo.py` (hiển thị góc) | PC → `"<góc>\n"`; Arduino → `"<góc>\n"` |
| **Khoá mật khẩu keypad** | `22project` (keypad 4×4, thư viện Password, mã demo `2468`, `=` kiểm tra, `C` xoá, LED xanh 11 / đỏ 12, servo D13: đúng → 90°, sai → 0°) | — | Log ra Serial Monitor |
| **Động cơ DC – L298N** | `l298n` (ENA/ENB PWM 0→255→0, chạy tới, LCD I²C hiển thị % tốc độ) | — | — |
| Khác | — | `testCameraPython.py` (mở webcam OpenCV), `TestCameraIPhone.py` (thực tế là **mô phỏng đèn giao thông ngã tư** bằng pygame) | — |

### Công thức LM35
`T(°C) = analogRead × 5.0 × 100 / 1023` (10 mV/°C, ADC 10 bit với tham chiếu 5 V), nên **độ phân giải khoảng 0.49 °C** mỗi bước ADC. `T(°F) = T(°C) × 1.8 + 32`.

## 2. Cài đặt và chạy
1. Nạp sketch tương ứng cho Arduino Uno bằng Arduino IDE. Thư viện cần: `LiquidCrystal`, `LiquidCrystal_I2C`, `Servo`, `Keypad`, `Password`.
2. `pip install -r requirements.txt`
3. Sửa cổng COM ở đầu file Python (ví dụ `COM3`, `COM4`, `COM7`; Linux dùng `/dev/ttyUSB0` hoặc `/dev/ttyACM0`), rồi chạy `python python/<file>.py`.
4. **Đóng Serial Monitor** của Arduino IDE trước khi chạy Python, vì mỗi cổng chỉ mở được một lần.

## 3. Ưu điểm
- Bao quát nhiều loại cảm biến và cơ cấu chấp hành thường gặp. Mỗi bài có cặp **firmware + giao diện máy tính** rõ ràng.
- Giao thức Serial đơn giản, dễ đọc (ký tự lệnh, CSV một dòng). Bài 1 có **phản hồi xác nhận** từ Arduino.
- Arduino dùng `millis()` để lấy mẫu định kỳ thay cho `delay()` (LM35, MQ-2), và chỉ cập nhật LCD hoặc gửi khi giá trị thay đổi.
- Python đọc Serial trong **thread riêng**, nên giao diện không bị treo. Có đồ thị thời gian thực và nút Start/Stop điều khiển việc gửi dữ liệu từ PC (Bài 6).

## 4. Nhược điểm / lỗi còn tồn tại
1. **`giaodienGAS.py` không khớp firmware**: Python chờ chuỗi `"GAS"` / `"SAFE"`, nhưng `MachThucHanhKhiGas.ino` gửi `"1"` / `"0"`, nên giao diện luôn ở trạng thái "Đang chờ dữ liệu…". File `MachThucHanhKhiGas.py` thì khớp.
2. `l298n.ino` khai báo `LiquidCrystal_I2C lcd(0x27, 44, 4)`, tức **44 cột** (gõ nhầm, LCD thực là 16×2 hoặc 20×4). Code chỉ có hướng "Tiến" dù có sẵn case "Lùi".
3. **Cổng COM viết cứng** và khác nhau giữa các file. `DieuKhienServoPython.py` chỉ in lỗi khi không mở được cổng, sau đó bấm nút sẽ gây `NameError` vì `ser` chưa được tạo.
4. Một số chương trình **cập nhật widget Tkinter từ thread nền** (Tkinter không an toàn với đa luồng). Thread không đặt `daemon=True` (Bai1, Bai2, Bai6, TestServo, giaodienGAS) nên **đóng cửa sổ mà tiến trình không thoát**.
5. Bài 5 và bài kiểm tra dùng thư viện `keyboard` (trên Linux cần quyền root) và gọi `ax.plot` vẽ lại toàn bộ mỗi vòng lặp, nên chậm dần.
6. LM35 đọc **một mẫu, không lọc**, nên nhiễu ±0.5 °C. So sánh float bằng `!=` khiến LCD và Serial cập nhật liên tục. Tham chiếu ADC là 5 V của USB (không ổn định).
7. Khoá keypad: mã ghi cứng, không giới hạn số lần nhập sai. Mở đúng thì servo **giữ trạng thái mở** đến lần nhập sai tiếp theo. Debounce bằng `delay(300)`.
8. `servoSG90` dùng `map(value, 0, 1000, 0, 180)` trong khi ADC đạt 1023, nên góc vượt 180° (Servo tự cắt ở 180°). Tên file `TestCameraIPhone.py` không đúng với nội dung.

## 5. Hướng khắc phục & tối ưu
- Thống nhất giao thức (ví dụ `GAS:1` / `TEMP:25.3,77.5`) và dùng chung một module `serial_utils.py`: tự dò cổng bằng `serial.tools.list_ports`, có timeout, tự kết nối lại.
- Chỉ cập nhật Tkinter trong luồng chính: thread nền đẩy dữ liệu vào `queue.Queue`, giao diện đọc bằng `root.after()`. Đặt `daemon=True` và đóng cổng trong `WM_DELETE_WINDOW`.
- Vẽ đồ thị bằng `line.set_data()` + `FuncAnimation(blit=True)` hoặc pyqtgraph. Thêm lưu CSV và nút xuất dữ liệu.
- LM35: lấy trung bình 10–20 mẫu, dùng `analogReference(INTERNAL)` (1.1 V) để tăng độ phân giải lên khoảng 0.1 °C. So sánh có ngưỡng trễ (hysteresis) cho cảnh báo > 30 °C.
- MQ-2: đọc thêm **ngõ ra analog** để biết nồng độ (ppm, sau khi hiệu chuẩn Rs/R0), làm nóng sensor 24–48 giờ trước khi dùng. Thêm còi báo.
- Keypad: lưu mã trong EEPROM, khoá tạm sau 3 lần sai, tự đóng sau N giây. L298N: sửa khai báo LCD, thêm lùi/rẽ và điều khiển từ Python.

---
*Bài thực hành môn Cảm biến · Arduino Uno, LM35, MQ-2, SG90, L298N, LCD 16×2 · Python (pyserial, Tkinter, Matplotlib).*
