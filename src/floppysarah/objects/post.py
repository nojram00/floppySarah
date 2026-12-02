import pygame
import random
from floppysarah.lib.game_object import GameObject

class Post(GameObject):
    def __init__(self, x, screen_height, score=0):
        super().__init__()
        self.x = x
        self.screen_height = screen_height
        self.width = 50
        self.color = (0, 255, 0)  # Green
        
        # Difficulty scaling
        self.speed = 3 + (score // 5)  # Increase speed every 5 points
        gap_reduction = min(score // 10 * 10, 50)  # Reduce gap by 10px every 10 points, max 50px
        self.gap_size = max(100, 150 - gap_reduction)  # Minimum gap of 100px
        
        # Calculate gap position (random height)
        self.gap_y = random.randint(self.gap_size, screen_height - self.gap_size)
        
        # Top and bottom post rectangles
        self.top_rect = pygame.Rect(x, 0, self.width, self.gap_y - self.gap_size // 2)
        self.bottom_rect = pygame.Rect(x, self.gap_y + self.gap_size // 2, self.width, screen_height)
        
        self.passed = False
    
    def start(self):
        pass
    
    def update(self):
        self.x -= self.speed
        self.top_rect.x = self.x
        self.bottom_rect.x = self.x
    
    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.top_rect)
        pygame.draw.rect(screen, self.color, self.bottom_rect)
    
    def is_off_screen(self):
        return self.x + self.width < 0
    
    def check_collision(self, bird):
        bird_rect = pygame.Rect(bird.x - bird.radius, bird.y - bird.radius, 
                               bird.radius * 2, bird.radius * 2)
        return self.top_rect.colliderect(bird_rect) or self.bottom_rect.colliderect(bird_rect)
    
    def check_passed(self, bird):
        if not self.passed and bird.x > self.x + self.width:
            self.passed = True
            return True
        return False
    
    def destroy(self):
        pass
