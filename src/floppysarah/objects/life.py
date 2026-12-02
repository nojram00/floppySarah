import pygame
from floppysarah.lib.game_object import GameObject

class Life(GameObject):
    def __init__(self, x, y):
        super().__init__()
        self.x = x
        self.y = y
        self.radius = 15
        self.collected = False
        self.speed = -3
    
    def update(self):
        self.x += self.speed
    
    def draw(self, screen):
        if not self.collected:
            # Draw heart shape (simplified as circle with cross)
            pygame.draw.circle(screen, (255, 0, 0), (int(self.x), int(self.y)), self.radius)
            pygame.draw.line(screen, (255, 255, 255), (self.x - 8, self.y), (self.x + 8, self.y), 3)
            pygame.draw.line(screen, (255, 255, 255), (self.x, self.y - 8), (self.x, self.y + 8), 3)
    
    def check_collision(self, player):
        if not self.collected:
            distance = ((self.x - player.x) ** 2 + (self.y - player.y) ** 2) ** 0.5
            return distance < (self.radius + player.radius)
        return False
    
    def collect(self):
        self.collected = True
    
    def is_off_screen(self):
        return self.x < -50
