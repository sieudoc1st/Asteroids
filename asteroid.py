import pygame
import random
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # Tự hủy tiểu hành tinh hiện tại
        self.kill()

        # Không phân tách nếu nó là loại nhỏ nhất
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # Tính toán góc ngẫu nhiên để phân tách
        angle = random.uniform(20, 50)
        
        # Tính toán vector vận tốc cho 2 tiểu hành tinh mới
        velocity1 = self.velocity.rotate(angle) * 1.2
        velocity2 = self.velocity.rotate(-angle) * 1.2
        
        # Tính toán bán kính mới
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Tạo và khởi tạo 2 tiểu hành tinh mới
        new_asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        new_asteroid1.velocity = velocity1

        new_asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        new_asteroid2.velocity = velocity2