import cv2
import API_Raspberry as API
import pygame
import threading

def play_leaderboard_sound():
    # Initialiser pygame
    pygame.mixer.init()

    # Charger le fichier audio
    pygame.mixer.music.load("musics/top1.mp3")

    # Jouer le fichier audio
    pygame.mixer.music.play()

class Leaderboard:
    def __init__(self):
        self.leaderboard_background = cv2.imread("backgrounds/leaderboard.JPG")

    def add_score(self, player_name, score):
        API.dweet_for("scores",{'player': player_name, 'score': score})

    def get_top_players(self, n):
        top = []
        scores = API.get_data("scores")
        for key in scores:
            top.append({'player': scores[key]['player'], 'score': scores[key]['score']})
        top = sorted(top, key=lambda x: x['score'], reverse=True)
        return top[:n]
    
    def display_leaderboard(self):
        from Application import Application
        application = Application()

        sound_thread = threading.Thread(target=play_leaderboard_sound)
        sound_thread.start()
        
        while True:
            # Créer une copie de l'image du leaderboard
            leaderboard_copy = self.leaderboard_background.copy()
            y_position = int(application.height / 2.3)  # Position de départ verticale
            x_position = int(application.width / 2.2)  # Position de départ horizontale
            top_players = self.get_top_players(4)

            # Dessiner les scores sur l'image
            for player in top_players:
                # Dessin du texte en surbrillance blanche
                cv2.putText(img=leaderboard_copy, 
                            text=f"{player['player']}: {player['score']}", 
                            org=(int(x_position), y_position),
                            fontFace=cv2.FONT_HERSHEY_DUPLEX, 
                            fontScale=4, 
                            color=(255, 255, 255),
                            thickness=10)

                # Dessin du texte principal
                cv2.putText(img=leaderboard_copy, 
                            text=f"{player['player']}: {player['score']}", 
                            org=(int(x_position), y_position),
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
                pygame.mixer.music.stop()  # Arrêter le son
                sound_thread.join()
                application.home_screen()
                break
            elif key == ord('q'):  # Quitter l'application
                pygame.mixer.music.stop()  # Arrêter le son
                sound_thread.join()
                cv2.destroyAllWindows()
                break
            elif key == ord('p'):  # Lancer la partie
                pygame.mixer.music.stop()  # Arrêter le son
                sound_thread.join()
                application.play_game()
                break