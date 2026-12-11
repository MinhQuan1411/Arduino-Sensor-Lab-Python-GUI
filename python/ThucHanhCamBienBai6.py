import serial
import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import threading
import time

# Khởi tạo Serial
try:
    ser = serial.Serial('COM3', baudrate=9600, timeout=1)  # Thay COM3 bằng cổng thật
except:
    messagebox.showerror("Lỗi", "Không thể mở cổng COM!")
    exit()

# Biến điều khiển
is_running = False
data = []
time_data = []
start_time = None

# Gửi lệnh Start
def start_reading():
    global is_running, start_time
    if not is_running:
        try:
            ser.write(b'S')  # Gửi lệnh bắt đầu
            is_running = True
            start_time = time.time()
        except:
            messagebox.showerror("Lỗi", "Không thể gửi dữ liệu đến Arduino!")

# Gửi lệnh Stop
def stop_reading():
    global is_running
    if is_running:
        try:
            ser.write(b'P')  # Gửi lệnh dừng
            is_running = False
        except:
            messagebox.showerror("Lỗi", "Không thể gửi dữ liệu đến Arduino!")

# Hàm đọc dữ liệu từ Arduino
def read_serial():
    global data, time_data
    while True:
        if is_running and ser.in_waiting:
            try:
                line = ser.readline().decode().strip()
                if line:
                    temp = float(line.split(',')[0])  # Lấy nhiệt độ độ C
                    current_time = time.time() - start_time
                    data.append(temp)
                    time_data.append(current_time)
            except:
                continue

# Vẽ đồ thị động
def animate(i):
    if len(data) > 0:
        ax.clear()
        ax.plot(time_data, data, color='red')
        ax.set_title("Biểu đồ nhiệt độ real-time từ LM35")
        ax.set_xlabel("Thời gian (s)")
        ax.set_ylabel("Nhiệt độ (°C)")
        ax.grid(True)

# Giao diện tkinter
root = tk.Tk()
root.title("Đọc nhiệt độ LM35 - Start/Stop")

start_btn = tk.Button(root, text="Start", command=start_reading, bg='lightgreen')
start_btn.pack(padx=10, pady=10, side=tk.LEFT)

stop_btn = tk.Button(root, text="Stop", command=stop_reading, bg='tomato')
stop_btn.pack(padx=10, pady=10, side=tk.LEFT)

# Khởi động luồng đọc dữ liệu serial
thread = threading.Thread(target=read_serial)
thread.daemon = True
thread.start()

# Thiết lập matplotlib
fig, ax = plt.subplots()
ani = animation.FuncAnimation(fig, animate, interval=1000)

# Mở đồ thị trong cửa sổ riêng
plt.show(block=False)

# Chạy GUI
root.mainloop()

# Khi tắt GUI thì đóng serial
ser.close()
