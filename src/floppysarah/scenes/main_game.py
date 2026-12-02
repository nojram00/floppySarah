import pygame
import random
from floppysarah.lib.scene import Scene
from floppysarah.objects.face import Face
from floppysarah.objects.post import Post
from floppysarah.objects.life import Life
from pathlib import Path

class MainGame(Scene):
    def __init__(self, screen_width, screen_height):
        super().__init__(1, "MainGame")
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.face = None
        self.posts = []
        self.score = 0
        self.font = None
        self.post_spawn_timer = 0
        self.post_spacing = 300  # 100px minimum + post width + buffer
        self.rain_drops = []
        self.life_collectibles = []
        self.life_spawn_timer = 0
        self.water_level = 0  # Water level height from bottom
        self.background_image = None
        self.game_over_timer = 0
        self.game_over_delay = 120  # 2 seconds at 60 FPS
    
    def start(self):
        super().start()
        self.font = pygame.font.Font(None, 36)
        
        # Load and scale background image
        file_path = Path(__file__).parent.parent / 'assets/images/manila.png'
        self.background_image = pygame.image.load(str(file_path))
        self.background_image = pygame.transform.scale(self.background_image, (self.screen_width, self.screen_height))
        
        self.face = Face(self.screen_width, self.screen_height)
        self.add_game_object(self.face)
        self.posts = []
        self.score = 0
        self.post_spawn_timer = 0
        
        # Initialize rain
        for _ in range(100):
            self.rain_drops.append([random.randint(0, self.screen_width), random.randint(0, self.screen_height)])
        
        # Initialize life system
        self.life_collectibles = []
        self.life_spawn_timer = 0
        
        # Initialize water level
        self.water_level = 0
        
        # Initialize game over timer
        self.game_over_timer = 0
        
        # Spawn first post
        self.spawn_post()
    
    def update(self):
        super().update()
        
        # Handle game over delay
        if self.face.game_over:
            self.game_over_timer += 1
            return  # Stop all other updates when game over
        
        # Update posts
        for post in self.posts[:]:
            post.update()
            
            # Check collision
            if post.check_collision(self.face):
                self.face.take_damage()
            
            # Check if face passed through post
            if post.check_passed(self.face):
                self.score += 1
                # Update water level every 10 points, max at 100 points
                if self.score <= 100:
                    self.water_level = (self.score // 10) * (self.screen_height // 10)
            
            # Remove off-screen posts
            if post.is_off_screen():
                self.posts.remove(post)
        
        # Update life collectibles
        for life in self.life_collectibles[:]:
            life.update()
            
            # Check collision with player
            if life.check_collision(self.face):
                self.face.add_life()
                life.collect()
            
            # Remove off-screen or collected lives
            if life.is_off_screen() or life.collected:
                self.life_collectibles.remove(life)
        
        # Spawn new posts
        self.post_spawn_timer += 1
        if self.post_spawn_timer >= 120:  # Spawn every 2 seconds at 60 FPS
            self.spawn_post()
            self.post_spawn_timer = 0
        
        # Spawn life collectibles occasionally
        self.life_spawn_timer += 1
        if self.life_spawn_timer >= 600:  # Spawn every 10 seconds
            if random.randint(1, 3) == 1:  # 33% chance
                self.spawn_life()
            self.life_spawn_timer = 0
        
        # Update rain
        for drop in self.rain_drops:
            drop[1] += 5  # Fall speed
            if drop[1] > self.screen_height:
                drop[1] = 0
                drop[0] = random.randint(0, self.screen_width)
    
    def spawn_post(self):
        # Only spawn if we have less than 2 posts on screen
        if len(self.posts) < 2:
            x_position = self.screen_width
            if self.posts:  # If there are existing posts, space them properly
                last_post_x = max(post.x for post in self.posts)
                x_position = max(self.screen_width, last_post_x + self.post_spacing)
            
            new_post = Post(x_position, self.screen_height, self.score)
            self.posts.append(new_post)
    
    def spawn_life(self):
        x_position = self.screen_width + 50
        y_position = random.randint(100, self.screen_height - 100)
        new_life = Life(x_position, y_position)
        self.life_collectibles.append(new_life)
    
    def handle_input(self, key):
        if key == pygame.K_SPACE:
            if self.face and not self.face.game_over:
                self.face.jump()
    
    def is_game_over(self):
        return self.face and self.face.game_over
    
    def is_game_over_delay_complete(self):
        return self.face and self.face.game_over and self.game_over_timer >= self.game_over_delay
    
    def get_score(self):
        return self.score
    
    def reset(self):
        self.game_objects.clear()
        self.face = Face(self.screen_width, self.screen_height)
        self.add_game_object(self.face)
        self.posts = []
        self.score = 0
        self.post_spawn_timer = 0
        self.rain_drops = []
        for _ in range(100):
            self.rain_drops.append([random.randint(0, self.screen_width), random.randint(0, self.screen_height)])
        self.life_collectibles = []
        self.life_spawn_timer = 0
        self.water_level = 0
        self.game_over_timer = 0
        self.spawn_post()
    
    def draw(self, screen):
        if self.active:
            # Draw background image
            screen.blit(self.background_image, (0, 0))
            
            # Draw water level (flooding effect)
            if self.water_level > 0:
                water_rect = pygame.Rect(0, self.screen_height - self.water_level, self.screen_width, self.water_level)
                pygame.draw.rect(screen, (0, 100, 200), water_rect)  # Dark blue water
                # Add water surface effect
                pygame.draw.line(screen, (100, 150, 255), (0, self.screen_height - self.water_level), 
                               (self.screen_width, self.screen_height - self.water_level), 3)
            
            # Draw rain
            for drop in self.rain_drops:
                pygame.draw.line(screen, (200, 200, 255), (drop[0], drop[1]), (drop[0], drop[1] + 10), 1)
            
            # Draw posts
            for post in self.posts:
                post.draw(screen)
            
            # Draw life collectibles
            for life in self.life_collectibles:
                life.draw(screen)
            
            super().draw(screen)
            
            # Draw score
            score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
            screen.blit(score_text, (10, 10))
            
            # Draw lives
            lives_text = self.font.render(f"Lives: {self.face.lives}", True, (255, 255, 255))
            screen.blit(lives_text, (10, 50))
