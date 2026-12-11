import tkinter as tk
import serial
import threading

# Thay đổi COMx thành cổng Arduino thật sự (ví dụ COM3 trên Windows, /dev/ttyUSB0 trên Linux)
ser = serial.Serial('COM4', 9600)

def read_serial():
    while True:
        if ser.in_waiting:
            try:
                data = ser.readline().decode('utf-8').strip()
                angle_var.set(f"Góc Servo: {data}°")
            except:
                pass

# Giao diện Tkinter
root = tk.Tk()
root.title("Góc quay Servo")
root.geometry("300x100")

angle_var = tk.StringVar()
angle_var.set("Góc Servo: ---°")

label = tk.Label(root, textvariable=angle_var, font=("Arial", 24))
label.pack(pady=20)

# Thread để không làm treo GUI
thread = threading.Thread(target=read_serial)
thread.daemon = True
thread.start()

root.mainloop()
