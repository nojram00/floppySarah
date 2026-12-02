import pygame
from floppysarah.lib.game_object import GameObject
from pathlib import Path

class Face(GameObject):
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
        self.game_over = False
        self.lives = 3
        self.invulnerable = False
        self.invulnerable_timer = 0
        
        # Load and scale the sprite
        file_path = Path(__file__).parent.parent / 'assets/sprites/image.png'
        self.sprite = pygame.image.load(str(file_path))
        self.sprite = pygame.transform.scale(self.sprite, (40, 40))
        self.rect = self.sprite.get_rect()
        self.rect.center = (self.x, self.y)
        self.radius = 20  # For collision detection
    
    def start(self):
        pass
    
    def update(self):
        self.velocity_y += self.gravity
        if self.velocity_y > self.max_fall_speed:
            self.velocity_y = self.max_fall_speed
        
        self.y += self.velocity_y
        self.rect.center = (self.x, self.y)
        
        # Handle invulnerability timer
        if self.invulnerable:
            self.invulnerable_timer -= 1
            if self.invulnerable_timer <= 0:
                self.invulnerable = False
        
        # Collision with boundaries
        if self.y - self.radius <= 0 or self.y + self.radius >= self.screen_height:
            self.take_damage()
    
    def take_damage(self):
        if not self.invulnerable and self.lives > 0:
            self.lives -= 1
            if self.lives <= 0:
                self.game_over = True
            else:
                self.invulnerable = True
                self.invulnerable_timer = 120  # 2 seconds at 60 FPS
                # Reset position
                self.y = self.screen_height // 2
                self.velocity_y = 0
    
    def add_life(self):
        if self.lives < 3:
            self.lives += 1
    
    def jump(self):
        if not self.game_over:
            self.velocity_y = self.jump_strength
    
    def draw(self, screen):
        if not self.invulnerable or self.invulnerable_timer % 10 < 5:  # Flashing effect
            screen.blit(self.sprite, self.rect)
    
    def destroy(self):
        pass
