import pygame
from floppysarah.lib.scene import Scene

class Pause(Scene):
    def __init__(self):
        super().__init__(2, "Pause")
        self.font = None
        self.title_text = None
        self.resume_text = None
        self.menu_text = None
    
    def start(self):
        super().start()
        self.font = pygame.font.Font(None, 74)
        self.title_text = self.font.render("PAUSED", True, (255, 255, 255))
        self.resume_text = pygame.font.Font(None, 36).render("ESC - Resume", True, (255, 255, 255))
        self.menu_text = pygame.font.Font(None, 36).render("M - Main Menu", True, (255, 255, 255))
    
    def draw(self, screen):
        if self.active:
            # Semi-transparent overlay
            overlay = pygame.Surface((screen.get_width(), screen.get_height()))
            overlay.set_alpha(128)
            overlay.fill((0, 0, 0))
            screen.blit(overlay, (0, 0))
            
            # Center texts
            title_rect = self.title_text.get_rect(center=(screen.get_width()//2, screen.get_height()//2 - 50))
            screen.blit(self.title_text, title_rect)
            
            resume_rect = self.resume_text.get_rect(center=(screen.get_width()//2, screen.get_height()//2 + 20))
            screen.blit(self.resume_text, resume_rect)
            
            menu_rect = self.menu_text.get_rect(center=(screen.get_width()//2, screen.get_height()//2 + 60))
            screen.blit(self.menu_text, menu_rect)
