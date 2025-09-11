from .game_object import GameObject

class Scene(GameObject):
    def __init__(self, index, name):
        super().__init__()
        self.index = index
        self.name = name
        self.game_objects = []
        self.active = False
    
    def start(self):
        self.active = True
        for obj in self.game_objects:
            obj.start()
    
    def update(self):
        if self.active:
            for obj in self.game_objects:
                obj.update()
    
    def draw(self, screen):
        if self.active:
            for obj in self.game_objects:
                if hasattr(obj, 'draw'):
                    obj.draw(screen)
    
    def add_game_object(self, obj):
        self.game_objects.append(obj)
    
    def destroy(self):
        for obj in self.game_objects:
            obj.destroy()
        self.active = False
