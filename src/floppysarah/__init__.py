from .lib.main import GameEngine

__all__ = [
    'GameEngine'
]

def main():
    game = GameEngine()
    game.run()

