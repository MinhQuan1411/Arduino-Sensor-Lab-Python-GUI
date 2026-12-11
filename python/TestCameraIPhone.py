import pygame
import time

# Khởi tạo Pygame
pygame.init()

# Kích thước cửa sổ
WIDTH, HEIGHT = 800, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mô phỏng giao thông ngã tư")

# Màu sắc
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
GRAY = (100, 100, 100)
BLUE = (0, 0, 255)

# Đồng hồ
clock = pygame.time.Clock()

# Biến xe
car = pygame.Rect(0, 290, 50, 30)
car_speed = 2

# Đèn giao thông (chuyển màu)
light_green = True
light_timer = 0
light_interval = 200  # frame (~4s nếu 50fps)

def draw_window():
    WIN.fill(WHITE)

    # Vẽ đường
    pygame.draw.rect(WIN, GRAY, (0, 250, WIDTH, 100))  # đường ngang

    # Vẽ xe
    pygame.draw.rect(WIN, BLUE, car)

    # Vẽ đèn giao thông
    if light_green:
        pygame.draw.circle(WIN, GREEN, (700, 240), 20)
    else:
        pygame.draw.circle(WIN, RED, (700, 240), 20)

    pygame.display.update()

def main():
    global car_speed, light_green, light_timer

    running = True
    while running:
        clock.tick(50)  # 50 fps
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Cập nhật đèn giao thông
        light_timer += 1
        if light_timer >= light_interval:
            light_green = not light_green
            light_timer = 0

        # Xe di chuyển
        if car.right < 680:
            car.x += car_speed
        else:
            if light_green:
                car.x += car_speed  # qua đèn xanh
            else:
                pass  # dừng đèn đỏ

        # Reset xe
        if car.left > WIDTH:
            car.x = -50

        draw_window()

    pygame.quit()

if __name__ == "__main__":
    main()
