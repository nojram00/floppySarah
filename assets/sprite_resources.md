# Airplane Sprite Resources

## Free Sprite Resources

### 1. OpenGameArt.org
- **URL**: https://opengameart.org/
- **Search**: "airplane" or "plane"
- **License**: Various (CC0, CC-BY, etc.)
- **Quality**: High-quality pixel art and vector sprites

### 2. Itch.io Assets
- **URL**: https://itch.io/game-assets/free
- **Search**: "airplane sprites" or "aircraft"
- **License**: Various free licenses
- **Quality**: Professional game-ready sprites

### 3. Kenney.nl
- **URL**: https://kenney.nl/assets
- **Search**: Look for "Space Shooter" or "Aircraft" packs
- **License**: CC0 (Public Domain)
- **Quality**: Consistent, professional style

### 4. Freepik (Game Assets)
- **URL**: https://www.freepik.com/vectors/game-sprites
- **Search**: "airplane game sprite"
- **License**: Free with attribution
- **Quality**: Vector-based, scalable

### 5. Craftpix.net
- **URL**: https://craftpix.net/freebies/
- **Search**: "airplane" in free section
- **License**: Free for commercial use
- **Quality**: Professional game assets

## Recommended Sprite Specifications

For your Flappy Bird-style game:
- **Size**: 32x32 to 64x64 pixels
- **Format**: PNG with transparency
- **Style**: Simple, clear silhouette
- **Colors**: Bright, contrasting colors
- **Animation**: 2-4 frames for wing flapping (optional)

## Generated Sprites

Run `python airplane_sprite_generator.py` in this directory to create basic airplane sprites:
- blue_airplane.png
- red_airplane.png  
- green_airplane.png
- small_airplane.png
- large_airplane.png

## Integration Tips

1. Load sprites in your bird.py file
2. Replace the circle drawing with sprite rendering
3. Consider adding rotation for diving/climbing effects
4. Use sprite scaling for different airplane sizes