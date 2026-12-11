import tkinter as tk
import serial
import threading

# Mở cổng COM mà Arduino đang gửi dữ liệu (COM2 chỉ là ví dụ)
ser = serial.Serial('COM7', 9600, timeout=1)

window = tk.Tk()
window.title("Gas sensor - MQ2")

# Label và đèn trạng thái
tk.Label(window, text="No detected:").grid(row=0, column=0, padx=10)
canvas_green = tk.Canvas(window, width=30, height=30)
green_circle = canvas_green.create_oval(5, 5, 25, 25, fill="black")
canvas_green.grid(row=0, column=1)

tk.Label(window, text="Detected:").grid(row=0, column=2, padx=10)
canvas_red = tk.Canvas(window, width=30, height=30)
red_circle = canvas_red.create_oval(5, 5, 25, 25, fill="black")
canvas_red.grid(row=0, column=3)

# Cập nhật trạng thái UI
def update_ui(data):
    if data == "1":
        canvas_green.itemconfig(green_circle, fill="black")
        canvas_red.itemconfig(red_circle, fill="red")
    elif data == "0":
        canvas_green.itemconfig(green_circle, fill="green")
        canvas_red.itemconfig(red_circle, fill="black")

# Đọc dữ liệu serial từ Arduino
def read_serial():
    while True:
        try:
            data = ser.readline().decode().strip()
            if data in ["0", "1"]:
                update_ui(data)
        except Exception as e:
            print(f"Serial error: {e}")

# Chạy luồng đọc Serial riêng
thread = threading.Thread(target=read_serial, daemon=True)
thread.start()

window.mainloop()