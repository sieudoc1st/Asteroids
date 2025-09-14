import pygame
from constants import *

def main():
    # Bước 1: Khởi tạo Pygame
    pygame.init()

    # Bước 2: Lấy cửa sổ GUI
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Bước 3: Vòng lặp game
    while True:
        # Xử lý input từ người dùng
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Cập nhật trạng thái game (sẽ làm trong các bài sau)
        # Hiện tại không có gì để cập nhật

        # Vẽ lên màn hình
        screen.fill((0, 0, 0))  # Tô màu đen cho màn hình
        pygame.display.flip()   # Cập nhật toàn bộ màn hình

if __name__ == "__main__":
    main()