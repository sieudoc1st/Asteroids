import pygame
from circleshape import CircleShape
from constants import *

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)
        
    def draw(self, screen):
        # Vẽ viên đạn như một hình tròn nhỏ màu trắng
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)
    
    def update(self, dt):
        # Di chuyển viên đạn theo vận tốc của nó
        self.position += self.velocity * dt