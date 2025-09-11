import pygame
import os

def create_simple_airplane_sprite(width=64, height=32, color=(100, 150, 255)):
    """Create a simple airplane sprite using pygame drawing functions"""
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    
    # Main body (fuselage)
    pygame.draw.ellipse(surface, color, (width//4, height//3, width//2, height//3))
    
    # Wings
    pygame.draw.ellipse(surface, color, (width//8, height//2-2, width*3//4, height//6))
    
    # Tail
    pygame.draw.polygon(surface, color, [
        (width//8, height//2),
        (0, height//3),
        (0, height*2//3),
        (width//8, height//2)
    ])
    
    # Nose (front)
    pygame.draw.circle(surface, (80, 120, 200), (width*7//8, height//2), height//6)
    
    return surface

def create_airplane_sprites():
    """Generate different airplane sprite variations"""
    pygame.init()
    
    sprites_dir = os.path.dirname(__file__)
    
    # Different airplane colors/styles
    airplane_configs = [
        {"name": "blue_airplane", "color": (100, 150, 255), "size": (64, 32)},
        {"name": "red_airplane", "color": (255, 100, 100), "size": (64, 32)},
        {"name": "green_airplane", "color": (100, 255, 100), "size": (64, 32)},
        {"name": "small_airplane", "color": (150, 150, 255), "size": (48, 24)},
        {"name": "large_airplane", "color": (200, 200, 100), "size": (80, 40)},
    ]
    
    for config in airplane_configs:
        sprite = create_simple_airplane_sprite(
            config["size"][0], 
            config["size"][1], 
            config["color"]
        )
        pygame.image.save(sprite, os.path.join(sprites_dir, f"{config['name']}.png"))
    
    print("Airplane sprites generated successfully!")

if __name__ == "__main__":
    create_airplane_sprites()