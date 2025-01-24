class GamePhase:
    def __init__(self):
        self.spawn_rate = [0.5,0.2,0.2,0.1]    #sum of numbers that add up to 1, probability for apple is first, pear second, bomb 3rd, superbomb 4th
        self.speed = 9
        self.spawn_speed = 1.0

    def normal_phase(self):
        self.spawn_rate = 10
        self.speed = 10
