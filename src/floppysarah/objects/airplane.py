import pygame
import os
from floppysarah.lib.game_object import GameObject

class Airplane(GameObject):
    def __init__(self, screen_width, screen_height, sprite_name="blue_airplane"):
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
        
        # Load airplane sprite
        self.load_sprite(sprite_name)
        
        # Rotation for visual effect
        self.rotation = 0
        self.max_rotation = 30  # Maximum rotation angle
    
    def load_sprite(self, sprite_name):
        """Load the airplane sprite"""
        try:
            sprite_path = os.path.join("assets", "sprites", f"{sprite_name}.png")
            self.original_sprite = pygame.image.load(sprite_path).convert_alpha()
            self.sprite = self.original_sprite
            self.rect = self.sprite.get_rect()
            self.rect.center = (self.x, self.y)
        except pygame.error:
            # Fallback to circle if sprite not found
            self.original_sprite = None
            self.sprite = None
            self.radius = 20
            self.color = (255, 255, 0)
    
    def start(self):
        pass
    
    def update(self):
        self.velocity_y += self.gravity
        if self.velocity_y > self.max_fall_speed:
            self.velocity_y = self.max_fall_speed
        
        self.y += self.velocity_y
        
        # Update rotation based on velocity (visual effect)
        if self.sprite:
            self.rotation = max(-self.max_rotation, 
                             min(self.max_rotation, self.velocity_y * 3))
            self.sprite = pygame.transform.rotate(self.original_sprite, -self.rotation)
            self.rect = self.sprite.get_rect()
            self.rect.center = (self.x, self.y)
        
        # Collision with boundaries
        if self.sprite:
            if self.rect.top <= 0 or self.rect.bottom >= self.screen_height:
                self.game_over = True
        else:
            if self.y - self.radius <= 0 or self.y + self.radius >= self.screen_height:
                self.game_over = True
    
    def jump(self):
        if not self.game_over:
            self.velocity_y = self.jump_strength
    
    def draw(self, screen):
        if self.sprite:
            screen.blit(self.sprite, self.rect)
        else:
            # Fallback to circle
            pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)
    
    def get_collision_rect(self):
        """Get collision rectangle for the airplane"""
        if self.sprite:
            return self.rect
        else:
            return pygame.Rect(self.x - self.radius, self.y - self.radius, 
                             self.radius * 2, self.radius * 2)
    
    def destroy(self):
        pass