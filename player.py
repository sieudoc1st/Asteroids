import pygame
from circleshape import CircleShape

class Player(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.rotation = 0

    def draw(self, screen):
        # Vẽ một hình tam giác trắng
        pygame.draw.polygon(screen, "white", self.triangle(), 2)

    def update(self, dt):
        # Chúng ta sẽ làm điều này sau, hiện tại để trống
        pass

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]