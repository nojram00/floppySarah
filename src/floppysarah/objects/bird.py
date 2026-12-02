import pygame
from floppysarah.lib.game_object import GameObject

class Bird(GameObject):
    def __init__(self, screen_width, screen_height):
        super().__init__()
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.x = screen_width // 2
        self.y = screen_height // 2
        self.velocity_y = 0
        self.gravity = 0.5
        self.jump_strength = -10
        self.max_fall_speed = 200
        self.radius = 20
        self.color = (255, 255, 0)  # Yellow
        self.game_over = False
    
    def start(self):
        pass
    
    def update(self):
        self.velocity_y += self.gravity
        if self.velocity_y > self.max_fall_speed:
            self.velocity_y = self.max_fall_speed
        
        self.y += self.velocity_y
        
        # Collision with boundaries
        if self.y - self.radius <= 0 or self.y + self.radius >= self.screen_height:
            self.game_over = True
    
    def jump(self):
        if not self.game_over:
            self.velocity_y = self.jump_strength
    
    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)
    
    def destroy(self):
        pass
