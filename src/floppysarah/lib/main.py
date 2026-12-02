import pygame
import sys
from .game_object import GameObject
from .persistence import game_data

class GameEngine(GameObject):
    def __init__(self, width=800, height=600):
        super().__init__()
        self.width = width
        self.height = height
        self.screen = None
        self.clock = None
        self.running = False
        self.scenes = {}
        self.current_scene = None
    
    def start(self):
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Flappy Bird")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Initialize scenes
        from floppysarah.scenes.main_menu import MainMenu
        from floppysarah.scenes.main_game import MainGame
        from floppysarah.scenes.pause import Pause
        from floppysarah.scenes.game_over import GameOver
        
        self.scenes["main_menu"] = MainMenu()
        self.scenes["main_game"] = MainGame(self.width, self.height)
        self.scenes["pause"] = Pause()
        self.scenes["game_over"] = GameOver()
        
        # Start with main menu
        self.switch_scene("main_menu")
    
    def switch_scene(self, scene_name):
        if self.current_scene:
            self.current_scene.active = False
        
        self.current_scene = self.scenes[scene_name]
        self.current_scene.start()
    
    def update(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self.handle_key_down(event.key)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self.handle_mouse_click(event.pos)
        
        if self.current_scene:
            self.current_scene.update()
            
            # Check for game over in main game
            if self.current_scene.name == "MainGame" and self.current_scene.is_game_over_delay_complete():
                # Save highscore when game ends
                game_data.set_highscore(self.current_scene.get_score())
                self.switch_scene("game_over")
        
        self.draw()
    
    def handle_key_down(self, key):
        scene_name = self.current_scene.name if self.current_scene else ""
        
        if scene_name == "MainGame":
            if key == pygame.K_ESCAPE:
                self.switch_scene("pause")
            else:
                self.current_scene.handle_input(key)
        elif scene_name == "Pause":
            if key == pygame.K_ESCAPE:
                self.switch_scene("main_game")
            elif key == pygame.K_m:
                # Save current score when going to main menu
                game_data.set_highscore(self.scenes["main_game"].get_score())
                self.scenes["main_menu"].update_high_score(self.scenes["main_game"].get_score())
                self.switch_scene("main_menu")
        elif scene_name == "GameOver":
            if key == pygame.K_r:
                self.scenes["main_game"].reset()
                self.switch_scene("main_game")
            elif key == pygame.K_m:
                self.scenes["main_menu"].update_high_score(self.scenes["main_game"].get_score())
                self.switch_scene("main_menu")
    
    def handle_mouse_click(self, pos):
        if self.current_scene and self.current_scene.name == "MainMenu":
            action = self.current_scene.handle_click(pos)
            if action == "start_game":
                self.scenes["main_game"].reset()
                self.switch_scene("main_game")
    
    def draw(self):
        if self.current_scene:
            self.current_scene.draw(self.screen)
        
        pygame.display.flip()
        self.clock.tick(60)
    
    def run(self):
        self.start()
        while self.running:
            self.update()
        self.destroy()
    
    def destroy(self):
        # Save game data before exiting
        game_data.save_data()
        for scene in self.scenes.values():
            scene.destroy()
        pygame.quit()
        sys.exit()
