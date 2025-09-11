import json
import os

class GameData:
    def __init__(self):
        self.data_file = "data/game_data.json"
        self.data = {"highscore": 0}
        self.load_data()
    
    def load_data(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    self.data = json.load(f)
            except:
                self.data = {"highscore": 0}
    
    def save_data(self):
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f)
    
    def get_highscore(self):
        return self.data.get("highscore", 0)
    
    def set_highscore(self, score):
        if score > self.data.get("highscore", 0):
            self.data["highscore"] = score
            self.save_data()
            return True
        return False

# Global instance
game_data = GameData()
