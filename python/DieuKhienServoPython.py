import tkinter as tk
import serial
import time

# Khởi tạo Serial (chỉnh lại COM nếu cần)
try:
    ser = serial.Serial('COM4', 9600, timeout=1)
    time.sleep(2)  # Đợi Arduino reset
except serial.SerialException:
    print("Không thể mở cổng COM4. Kiểm tra kết nối.")
    exit()

# Khởi tạo góc ban đầu
current_angle = 0

# Gửi giá trị 0 độ đến Arduino khi mở chương trình
def send_angle(angle):
    ser.write(f"{angle}\n".encode('utf-8'))
    print(f"Gửi góc: {angle}°")

send_angle(current_angle)  # Gửi 0 độ khi khởi động

# Hàm xử lý các nút
def decrease_angle():
    global current_angle
    if current_angle > 0:
        current_angle -= 5
        send_angle(current_angle)
        label.config(text=f"Góc hiện tại: {current_angle}°")

def reset_angle():
    global current_angle
    current_angle = 0
    send_angle(current_angle)
    label.config(text=f"Góc hiện tại: {current_angle}°")

def increase_angle():
    global current_angle
    if current_angle < 180:
        current_angle += 5
        send_angle(current_angle)
        label.config(text=f"Góc hiện tại: {current_angle}°")

# Giao diện Tkinter
root = tk.Tk()
root.title("Điều khiển Servo")
root.geometry("300x200")

label = tk.Label(root, text=f"Góc hiện tại: {current_angle}°", font=("Arial", 14))
label.pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=20)

btn_decrease = tk.Button(frame, text="-", font=("Arial", 16), width=5, command=decrease_angle)
btn_decrease.grid(row=0, column=0, padx=10)

btn_reset = tk.Button(frame, text="0", font=("Arial", 16), width=5, command=reset_angle)
btn_reset.grid(row=0, column=1, padx=10)

btn_increase = tk.Button(frame, text="+", font=("Arial", 16), width=5, command=increase_angle)
btn_increase.grid(row=0, column=2, padx=10)

root.mainloop()
