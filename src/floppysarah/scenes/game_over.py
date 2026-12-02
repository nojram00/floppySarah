import pygame
from floppysarah.lib.scene import Scene
from pathlib import Path

class GameOver(Scene):
    def __init__(self):
        super().__init__(3, "GameOver")
        self.font = None
        self.title_text = None
        self.restart_text = None
        self.menu_text = None
        self.background_image = None
    
    def start(self):
        super().start()
        self.font = pygame.font.Font(None, 74)
        self.title_text = self.font.render("GAME OVER", True, (255, 0, 0))
        self.restart_text = pygame.font.Font(None, 36).render("R - Restart", True, (255, 255, 255))
        self.menu_text = pygame.font.Font(None, 36).render("M - Main Menu", True, (255, 255, 255))
        
        # Load and scale background image
        file_path = Path(__file__).parent.parent / 'assets/images/court.png'
        self.background_image = pygame.image.load(str(file_path))
        self.background_image = pygame.transform.scale(self.background_image, (800, 600))
    
    def draw(self, screen):
        if self.active:
            # Draw background image
            screen.blit(self.background_image, (0, 0))
            
            # Center texts
            title_rect = self.title_text.get_rect(center=(screen.get_width()//2, screen.get_height()//2 - 50))
            screen.blit(self.title_text, title_rect)
            
            restart_rect = self.restart_text.get_rect(center=(screen.get_width()//2, screen.get_height()//2 + 20))
            screen.blit(self.restart_text, restart_rect)
            
            menu_rect = self.menu_text.get_rect(center=(screen.get_width()//2, screen.get_height()//2 + 60))
            screen.blit(self.menu_text, menu_rect)
