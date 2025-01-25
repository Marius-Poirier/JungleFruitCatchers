import cv2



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
        from Application import Application
        application = Application()
        while True:
            # Créer une copie de l'image du leaderboard
            leaderboard_copy = self.leaderboard_background.copy()
            y_position = int(application.height / 2.3)  # Position de départ verticale
            top_players = self.get_top_players(4)

            # Dessiner les scores sur l'image
            for player in top_players:
                # Dessin du texte en surbrillance blanche
                cv2.putText(img=leaderboard_copy, 
                            text=f"{player['player']}: {player['score']}", 
                            org=(int(application.width / 4.3), y_position),
                            fontFace=cv2.FONT_HERSHEY_DUPLEX, 
                            fontScale=4, 
                            color=(255, 255, 255),
                            thickness=10)

                # Dessin du texte principal
                cv2.putText(img=leaderboard_copy, 
                            text=f"{player['player']}: {player['score']}", 
                            org=(int(application.width / 4.3), y_position),
                            fontFace=cv2.FONT_HERSHEY_DUPLEX, 
                            fontScale=4, 
                            color=(160, 0, 150),
                            thickness=3)

                y_position += 270  # Espacement entre les lignes

            # Afficher l'image dans la fenêtre principale
            cv2.imshow("Jungle_Fruit_Catchers", leaderboard_copy)

            # Quitter le leaderboard si 'q' est pressé
            key = cv2.waitKey(50) & 0xFF
            if key == ord('h'):  # Retourner à l'écran d'accueil   
                application.home_screen()
                break
            elif key == ord('q'):  # Quitter l'application
                cv2.destroyAllWindows()
                break