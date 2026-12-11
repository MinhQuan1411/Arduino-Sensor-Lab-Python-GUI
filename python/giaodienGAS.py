import tkinter as tk
import serial
import threading

# Thiết lập Serial (cổng COM của Arduino gửi dữ liệu đến đây)
SERIAL_PORT = 'COM4'  # Sửa lại nếu khác
BAUD_RATE = 9600

class GasSensorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Gas Sensor Flow - MQ2")
        self.canvas = tk.Canvas(root, width=500, height=300, bg='white')
        self.canvas.pack()

        # Vẽ các thành phần lưu đồ
        self.draw_flowchart()

        # Kết nối Serial
        try:
            self.serial = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        except:
            print(f"⚠️ Không thể mở {SERIAL_PORT}. Kiểm tra lại.")
            self.serial = None

        self.running = True
        self.update_gui_thread = threading.Thread(target=self.update_gui)
        self.update_gui_thread.start()

    def draw_flowchart(self):
        # Cảm biến MQ2
        self.canvas.create_rectangle(50, 50, 150, 100, fill='lightblue')
        self.canvas.create_text(100, 75, text="MQ2 Sensor")

        # Mũi tên xuống
        self.canvas.create_line(100, 100, 100, 130, arrow=tk.LAST)

        # Quyết định: Có khí gas không?
        self.canvas.create_polygon(70, 130, 130, 130, 100, 170, fill='lightyellow')
        self.canvas.create_text(100, 150, text="Gas?")

        # Mũi tên trái (No)
        self.canvas.create_line(70, 150, 20, 150, arrow=tk.LAST)
        self.canvas.create_rectangle(0, 120, 60, 180, fill='white')
        self.no_led = self.canvas.create_oval(10, 130, 50, 170, fill='black')
        self.canvas.create_text(30, 185, text="LED Xanh")

        # Mũi tên phải (Yes)
        self.canvas.create_line(130, 150, 180, 150, arrow=tk.LAST)
        self.canvas.create_rectangle(180, 120, 240, 180, fill='white')
        self.yes_led = self.canvas.create_oval(190, 130, 230, 170, fill='black')
        self.canvas.create_text(210, 185, text="LED Đỏ")

        # Dòng trạng thái text
        self.status_text = self.canvas.create_text(250, 50, text="Đang chờ dữ liệu...", anchor='nw', font=('Arial', 12), fill='blue')

    def update_gui(self):
        while self.running and self.serial:
            line = self.serial.readline().decode().strip()
            if line == "GAS":
                self.canvas.itemconfig(self.status_text, text="Phát hiện khí gas!", fill='red')
                self.canvas.itemconfig(self.yes_led, fill='red')
                self.canvas.itemconfig(self.no_led, fill='black')
            elif line == "SAFE":
                self.canvas.itemconfig(self.status_text, text="Không phát hiện khí gas.", fill='green')
                self.canvas.itemconfig(self.no_led, fill='green')
                self.canvas.itemconfig(self.yes_led, fill='black')

    def on_close(self):
        self.running = False
        if self.serial:
            self.serial.close()
        self.root.destroy()


# Chạy chương trình
if __name__ == "__main__":
    root = tk.Tk()
    gui = GasSensorGUI(root)
    root.protocol("WM_DELETE_WINDOW", gui.on_close)
    root.mainloop()
