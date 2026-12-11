import tkinter as tk
import serial
import threading
import time

ser = serial.Serial("COM3", baudrate=9600, timeout=1)

def turnOnLED1():
    ser.write(b'o')

def turnOffLED1():
    ser.write(b'x')

def turnOnLED2():
    ser.write(b'1')

def turnOffLED2():
    ser.write(b'0')

def readserial():
    while True:
        state = ser.readline().decode().strip()
        if state == 'o':
            canvas1.itemconfig(led1, fill='green')
        elif state == 'x':
            canvas1.itemconfig(led1, fill='black')
        elif state == '1':
            canvas2.itemconfig(led2, fill='green')
        elif state == '0':
            canvas2.itemconfig(led2, fill='black')
        time.sleep(0.05)

# GUI setup
root = tk.Tk()
root.title('Điều khiển 2 LED')
root.geometry("300x100")

# LED1
btn_on1 = tk.Button(root, text="On LED1", command=turnOnLED1)
btn_on1.place(x=10, y=10, width=80)

btn_off1 = tk.Button(root, text="Off LED1", command=turnOffLED1)
btn_off1.place(x=10, y=50, width=80)

canvas1 = tk.Canvas(root, width=30, height=30)
canvas1.place(x=100, y=25)
led1 = canvas1.create_oval(5, 5, 25, 25, fill='black')

# LED2
btn_on2 = tk.Button(root, text="On LED2", command=turnOnLED2)
btn_on2.place(x=150, y=10, width=80)

btn_off2 = tk.Button(root, text="Off LED2", command=turnOffLED2)
btn_off2.place(x=150, y=50, width=80)

canvas2 = tk.Canvas(root, width=30, height=30)
canvas2.place(x=240, y=25)
led2 = canvas2.create_oval(5, 5, 25, 25, fill='black')

# Thread đọc dữ liệu từ Arduino
thread = threading.Thread(target=readserial)
thread.daemon = True
thread.start()

root.mainloop()
ser.close()
