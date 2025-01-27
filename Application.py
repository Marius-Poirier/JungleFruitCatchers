import cv2
import tkinter
from Game import Game
from Leaderboard import Leaderboard
import pygame
import threading

def play_home_sound():
    # Initialiser pygame
    pygame.mixer.init()

    # Charger le fichier audio
    pygame.mixer.music.load("musics/CorailSoundJungleFruitsCatcher.mp3")

    # Jouer le fichier audio
    pygame.mixer.music.play()

def play_game_sound():
    pygame.mixer.music.load("musics/JungleMusic.mp3")
    pygame.mixer.music.play()

def play_game_over_sound():
    print("ok")
    pygame.mixer.music.load("musics/fallaitPasDeconner.mp3")
    pygame.mixer.music.play()

root = tkinter.Tk()

class Application:
    def __init__(self):
        # Dimensions de l'écran
        self.width = root.winfo_screenwidth()
        self.height = root.winfo_screenheight()

        # Chargement des images
        self.starting_background = cv2.imread("backgrounds/start_screen.jpg")
        self.losing_background = cv2.imread("backgrounds/game_over.JPG")
        self.losing_background_name = cv2.imread("backgrounds/game_over_name.JPG")
        self.lore_background = cv2.imread("backgrounds/Lore.jpg")
        self.game_rules_background = cv2.imread("backgrounds/Regles_du_jeu.jpg")
        self.leaderboard = Leaderboard()
        self.last_score = 0
        self.first_time = True
        self.last_nb_bomb = 0
        self.last_nb_fruits = 0

    def launch_game(self):
        sound_thread = threading.Thread(target=play_home_sound)
        sound_thread.start()
        cv2.namedWindow('Jungle_Fruit_Catchers', cv2.WINDOW_NORMAL)
        cv2.imshow("Jungle_Fruit_Catchers", self.starting_background)
        cv2.waitKey(20)
        cv2.resizeWindow('Jungle_Fruit_Catchers', self.width, self.height)
        cv2.waitKey(20)
        cv2.setWindowProperty('Jungle_Fruit_Catchers', cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
        cv2.waitKey(20)
        cv2.imshow("Jungle_Fruit_Catchers", self.starting_background)
        cv2.waitKey()
        cv2.imshow("Jungle_Fruit_Catchers", self.lore_background)
        cv2.waitKey()
        cv2.imshow("Jungle_Fruit_Catchers", self.game_rules_background)
        cv2.waitKey()
        pygame.mixer.music.stop()  # Arrêter le son
        sound_thread.join()
        self.home_screen()

    def home_screen(self):
        # Démarrer le thread pour jouer le son
        sound_thread = threading.Thread(target=play_home_sound)
        sound_thread.start()
        
        while True:
            cv2.imshow("Jungle_Fruit_Catchers", self.starting_background)
            key = cv2.waitKey(50) & 0xFF
            if key == ord('p'):  # Passer à l'écran suivant
                pygame.mixer.music.stop()  # Arrêter le son
                sound_thread.join()
                self.play_game()
                break
            elif key == ord('q'):  # Quitter l'application
                pygame.mixer.music.stop()  # Arrêter le son
                sound_thread.join()
                break
            elif key == ord('l'):
                pygame.mixer.music.stop()  # Arrêter le son
                sound_thread.join()
                self.leaderboard_screen()
                break
        self.close()

    def play_game(self):
        sound_thread = threading.Thread(target=play_game_sound)
        sound_thread.start()
        game = Game()
        game.game_loop()
        pygame.mixer.music.stop()
        sound_thread.join()
        self.last_score = game.score
        self.last_time = int(game.get_time())
        self.last_nb_bomb = game.nb_bombs
        self.last_nb_fruits = game.nb_fruits
        self.game_over_screen()


    def game_over_screen(self):
        sound_thread = threading.Thread(target=play_game_over_sound)
        sound_thread.start()
        cv2.imshow("Jungle_Fruit_Catchers", self.losing_background)
        cv2.waitKey(1500)
        pygame.mixer.music.stop()  # Arrêter le son
        sound_thread.join()
        player_name = ""
        while True:
            display_image = self.losing_background_name.copy()
            
            # Afficher le nombre de bombes collectées
            cv2.putText(img=display_image, 
                        text=f"nb bombs collected: {self.last_nb_bomb}", 
                        org=(50, 150),
                        fontFace=cv2.FONT_HERSHEY_DUPLEX, 
                        fontScale=6, 
                        color=(0, 0, 0),
                        thickness=15)
            cv2.putText(img=display_image, 
                        text=f"nb bombs collected: {self.last_nb_bomb}", 
                        org=(50, 150),
                        fontFace=cv2.FONT_HERSHEY_DUPLEX, 
                        fontScale=6, 
                        color=(160, 0, 150),
                        thickness=3)
            
            # Afficher le nombre de fruits collectés
            cv2.putText(img=display_image, 
                        text=f"nb fruits collected: {self.last_nb_fruits}", 
                        org=(50, 300),
                        fontFace=cv2.FONT_HERSHEY_DUPLEX, 
                        fontScale=6, 
                        color=(0, 0, 0),
                        thickness=15)
            cv2.putText(img=display_image, 
                        text=f"nb fruits collected: {self.last_nb_fruits}", 
                        org=(50, 300),
                        fontFace=cv2.FONT_HERSHEY_DUPLEX, 
                        fontScale=6, 
                        color=(160, 0, 150),
                        thickness=3)
            
            # Afficher le temps écoulé
            cv2.putText(img=display_image, 
                        text=f"time elapsed: {self.last_time} s", 
                        org=(50, 450),
                        fontFace=cv2.FONT_HERSHEY_DUPLEX, 
                        fontScale=6, 
                        color=(0, 0, 0),
                        thickness=15)
            cv2.putText(img=display_image, 
                        text=f"time elapsed: {self.last_time} s", 
                        org=(50, 450),
                        fontFace=cv2.FONT_HERSHEY_DUPLEX, 
                        fontScale=6, 
                        color=(160, 0, 150),
                        thickness=3)
            
            # Afficher le nom du joueur
            cv2.putText(display_image, f"{player_name}", (1200, 870), cv2.FONT_HERSHEY_SIMPLEX, 8, (0, 0, 0), 14)
            cv2.imshow("Jungle_Fruit_Catchers", display_image)
            
            key = cv2.waitKey(300) & 0xFF
            if key == 13:  # Enter key
                self.leaderboard.add_score(player_name, self.last_score)
                self.home_screen()
                break

            elif key == 8:  # Touche Backspace pour supprimer le dernier caractère
                player_name = player_name[:-1]

            elif 32 <= key <= 126:  # Lettres, chiffres, et symboles standards
                player_name += chr(key)

            key = cv2.waitKey(50) & 0xFF
            if key == ord('p'):  # Lancer la partie
                self.play_game()
                break
            elif key == ord('q'):  # Quitter l'application
                break
            elif key == ord('l'):
                self.leaderboard_screen()
                break
        self.close()

    def leaderboard_screen(self):
        self.leaderboard.display_leaderboard()

    def close(self):
        """Fermer toutes les fenêtres et libérer les ressources."""
        cv2.destroyAllWindows()


# Exécuter l'application
if __name__ == "__main__":
    app = Application()
    app.launch_game()
