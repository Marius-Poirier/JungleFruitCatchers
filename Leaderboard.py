import cv2
from Game import Game

game = Game()


class Leaderboard:
    def __init__(self):
        self.scores = []
        self.leaderboard_background = cv2.imread("backgrounds/leaderboard.JPG")



    def add_score(self, player_name, score):
        self.scores.append({'player': player_name, 'score': score})
        self.scores = sorted(self.scores, key=lambda x: x['score'], reverse=True)

    def get_top_players(self, n):
        return self.scores[:n]
    

    def display_leaderboard(self):
        while True:
            # Affichage du leaderboard
            leaderboard_copy = self.leaderboard_background.copy()
            y_position = int(game.height / 2.3)  # Position de départ verticale

            for player in top_players:
            # Draw white outline
                cv2.putText(img=leaderboard_copy, 
                            text=f"{player['player']}: {player['score']}", 
                            org=(int(game.width / 4.3), y_position),
                            fontFace=cv2.FONT_HERSHEY_DUPLEX, 
                            fontScale=4, 
                            color=(255, 255, 255),
                            thickness=10)

                # Draw main text
                cv2.putText(img=leaderboard_copy, 
                            text=f"{player['player']}: {player['score']}", 
                            org=(int(game.width / 4.3), y_position),
                            fontFace=cv2.FONT_HERSHEY_DUPLEX, 
                            fontScale=4, 
                            color=(160, 0, 150),
                            thickness=3)  

                y_position += 270  # Espacement entre les lignes

            cv2.imshow("game_window", leaderboard_copy)
            if cv2.waitKey(1) & 0xFF == ord('q'):  # Quitter avec 'q'
                break


leaderboard = Leaderboard()
leaderboard.add_score('Alice', 150)
leaderboard.add_score('Bob', 200)
leaderboard.add_score('Charlie', 100)
top_players = leaderboard.get_top_players(4)
leaderboard.display_leaderboard()