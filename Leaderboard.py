class Leaderboard:
    def __init__(self):
        self.scores = []

    def add_score(self, player_name, score):
        self.scores.append({'player': player_name, 'score': score})
        self.scores = sorted(self.scores, key=lambda x: x['score'], reverse=True)

    def get_top_players(self, n):
        return self.scores[:n]
    

    def display_leaderboard(self):
        for idx, entry in enumerate(self.scores, start=1):
            print(f"{idx}. {entry['player']} - {entry['score']}")


leaderboard = Leaderboard()
leaderboard.add_score('Alice', 150)
leaderboard.add_score('Bob', 200)
leaderboard.add_score('Charlie', 100)
leaderboard.display_leaderboard()
top_players = leaderboard.get_top_players(2)
for player in top_players:
    print(f"{player['player']} : {player['score']}")

