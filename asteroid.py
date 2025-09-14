import pygame
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        # Vẽ một hình tròn trắng để đại diện cho tiểu hành tinh
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)
    
    def update(self, dt):
        # Di chuyển tiểu hành tinh theo vận tốc của nó
        self.position += self.velocity * dt