import serial
import matplotlib.pyplot as plt
import numpy as np
import time
import keyboard

# Khởi tạo Serial (chỉnh cổng COM cho đúng)
ser = serial.Serial("COM3", baudrate=9600, timeout=1)

# Cài đặt biểu đồ
plt.ion()
fig, ax = plt.subplots()
line, = ax.plot([], [], 'r-')  # Đường màu đỏ

data = []
times = []

# Thời gian bắt đầu
start_time = time.time()
N = 100  # Số điểm hiển thị tối đa

while True:
    try:
        if ser.in_waiting:
            raw = ser.readline().decode().strip()
            print("Serial:", raw)

            try:
                temp = float(raw)

                current_time = time.time() - start_time

                data.append(temp)
                times.append(current_time)

                # Giới hạn dữ liệu hiển thị
                if len(data) > N:
                    data = data[-N:]
                    times = times[-N:]

                # Cập nhật biểu đồ
                ax.clear()
                ax.plot(times, data, color='red')
                ax.set_xlabel('Thời gian (s)')
                ax.set_ylabel('Nhiệt độ (°C)')
                ax.set_title('Biểu đồ nhiệt độ từ LM35')
                ax.grid(True)
                plt.pause(0.1)

            except ValueError:
                print("Dữ liệu lỗi:", raw)

        if keyboard.is_pressed('q'):
            print("Thoát chương trình.")
            break

    except KeyboardInterrupt:
        print("Đã ngắt bằng Ctrl+C")
        break

ser.close()
