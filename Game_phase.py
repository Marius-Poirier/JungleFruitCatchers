

class GamePhase:
    def __init__(self):
        self.spawn_rate = [0.4,0.4,0.15,0.05]    #sum of numbers that add up to 1, probability for apple is first, pear second, bomb 3rd, superbomb 4th
        self.speed = 7
        self.spawn_speed = 1.0 #1 Objet généré toutes les self.speed secondes
        self.name = "normal" #Nom de la phase de jeu en cours

    def normal_phase(self):
        self.spawn_rate = [0.4,0.4,0.15,0.05]
        self.speed = 7
        self.spawn_speed = 1.0
        self.name = "normal"


    def double_score(self):
        self.spawn_rate = [0.5,0.5,0.0,0.0]
        self.speed = 7
        self.spawn_speed = 1.0        
        self.name = "double score"



    def fruits_rain(self):
        self.spawn_rate = [0.5,0.5,0.0,0.0]
        self.speed = 7
        self.spawn_speed = 1.0
        self.name = "fruits rain"


    def speeded_up(self):
        self.spawn_rate = [0.4,0.4,0.15,0.05]
        self.speed = 14
        self.spawn_speed = 0.5
        self.name = "speeded up"


    def only_bombs(self):
        self.spawn_rate = [0.0,0.0,0.8,0.2]
        self.speed = 7
        self.spawn_speed = 1.0
        self.name = "only bombs"

