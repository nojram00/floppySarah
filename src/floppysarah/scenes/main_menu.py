import pygame
from floppysarah.lib.scene import Scene
from floppysarah.lib.persistence import game_data

class MainMenu(Scene):
    def __init__(self):
        super().__init__(0, "MainMenu")
        self.font = None
        self.title_text = None
        self.start_text = None
        self.high_score_text = None
        self.start_button_rect = None
    
    def start(self):
        super().start()
        self.font = pygame.font.Font(None, 74)
        self.title_text = self.font.render("FLAPPY SARAH", True, (255, 255, 255))
        self.start_text = pygame.font.Font(None, 36).render("START", True, (0, 0, 0))
        self.high_score_text = pygame.font.Font(None, 36).render(f"High Score: {game_data.get_highscore()}", True, (255, 255, 255))
        
        # Create start button rect
        self.start_button_rect = pygame.Rect(0, 0, 120, 50)
        self.start_button_rect.center = (400, 350)  # Centered horizontally, below title
    
    def handle_click(self, pos):
        if self.start_button_rect.collidepoint(pos):
            return "start_game"
        return None
    
    def update_high_score(self, score):
        if game_data.set_highscore(score):
            self.high_score_text = pygame.font.Font(None, 36).render(f"High Score: {game_data.get_highscore()}", True, (255, 255, 255))
    
    def draw(self, screen):
        if self.active:
            screen.fill((135, 206, 235))  # Sky blue background
            
            # Center title
            title_rect = self.title_text.get_rect(center=(screen.get_width()//2, screen.get_height()//2 - 100))
            screen.blit(self.title_text, title_rect)
            
            # Draw start button
            pygame.draw.rect(screen, (255, 255, 255), self.start_button_rect)
            start_text_rect = self.start_text.get_rect(center=self.start_button_rect.center)
            screen.blit(self.start_text, start_text_rect)
            
            # High score
            score_rect = self.high_score_text.get_rect(center=(screen.get_width()//2, screen.get_height()//2 + 100))
            screen.blit(self.high_score_text, score_rect)
        
        super().draw(screen)
