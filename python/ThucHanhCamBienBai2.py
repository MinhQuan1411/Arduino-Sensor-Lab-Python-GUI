import serial
import tkinter as tk
import threading

# Mở kết nối cổng COM1 với baudrate 9600
ser = serial.Serial("COM3", baudrate=9600, timeout=1)

# Hàm đọc dữ liệu từ cổng Serial và hiển thị nhiệt độ lên GUI
def readserial():
    while True:
        if ser.in_waiting:
            dataRead = ser.readline().decode().strip()
            if len(dataRead) > 1:
                dataSplit = dataRead.split(',')
                tC_display.delete(0, "end")  # Xoá các ký tự trước đó
                tC_display.insert(0, dataSplit[0])  # Hiển thị độ C
                tF_display.delete(0, "end")  # Xoá các ký tự trước đó
                tF_display.insert(0, dataSplit[1])  # Hiển thị độ F

# Tạo cửa sổ GUI bằng Tkinter
root = tk.Tk()
root.title('LM35')
root.geometry("500x100")

# Nhãn và ô nhập cho nhiệt độ C
tC_label = tk.Label(root, text='Temp' + chr(176) + 'C: ')  # chr(176) là ký tự độ
tC_label.place(x=0, y=5, height=30, width=70)
tC_display = tk.Entry(root, font=("Times New Roman", 12, "bold"), justify='center')  # Đã sửa tại đây
tC_display.place(x=75, y=5, height=30, width=70)
tC_display.insert(0, '0')  # Gán giá trị mặc định là 0

# Nhãn và ô nhập cho nhiệt độ F
tF_label = tk.Label(root, text='Temp' + chr(176) + 'F: ')
tF_label.place(x=0, y=40, height=30, width=70)
tF_display = tk.Entry(root, font=("Times New Roman", 12, "bold"), justify='center')  # Đã sửa tại đây
tF_display.place(x=75, y=40, height=30, width=70)
tF_display.insert(0, '0')  # Gán giá trị mặc định là 0

# Chạy hàm đọc dữ liệu từ Serial trong một thread riêng
thread = threading.Thread(target=readserial)
thread.daemon = True
thread.start()

# Chạy giao diện Tkinter
if __name__ == "__main__":
    root.mainloop()

# Đóng cổng Serial khi thoát chương trình
ser.close()
