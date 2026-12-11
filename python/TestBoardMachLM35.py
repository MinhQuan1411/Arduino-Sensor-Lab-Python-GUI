import serial
import matplotlib.pyplot as plt
import numpy as np
import time
import keyboard
import re  # dùng để tách số từ chuỗi

# Thiết lập Serial đúng cổng COM bạn đang dùng
ser = serial.Serial("COM3", baudrate=9600, timeout=1)

# Biểu đồ
plt.ion()
fig, ax = plt.subplots()
data = []
times = []
N = 100  # Số điểm tối đa hiển thị

start_time = time.time()

while True:
    try:
        if ser.in_waiting:
            raw = ser.readline().decode(errors='ignore').strip()
            print("Serial:", raw)

            # Tách số từ chuỗi kiểu "28.5°C - LED OFF"
            match = re.search(r"(\d+\.\d+)", raw)
            if match:
                temp = float(match.group(1))
                current_time = time.time() - start_time

                data.append(temp)
                times.append(current_time)

                if len(data) > N:
                    data = data[-N:]
                    times = times[-N:]

                ax.clear()
                ax.plot(times, data, color='red')
                ax.set_xlabel('Thời gian (s)')
                ax.set_ylabel('Nhiệt độ (°C)')
                ax.set_title('Biểu đồ nhiệt độ từ LM35')
                ax.grid(True)
                plt.pause(0.1)
            else:
                print("Không tách được nhiệt độ từ chuỗi:", raw)

        if keyboard.is_pressed('q'):
            print("Thoát chương trình.")
            break

    except KeyboardInterrupt:
        print("Đã ngắt bằng Ctrl+C")
        break

ser.close()
