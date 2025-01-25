class Leaderboard:
    def __init__(self):
        self.scores = []

    def add_score(self, player_name, score):
        self.scores.append({'player': player_name, 'score': score})
        self.scores = sorted(self.scores, key=lambda x: x['score'], reverse=True)

    def get_top_players(self, n):
        return self.scores[:n]
    
