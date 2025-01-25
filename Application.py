import cv2
import tkinter
from Game import Game
from Leaderboard import Leaderboard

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
        self.leaderboard = Leaderboard()
        self.last_score = 0
        self.first_time = True

    def launch_game(self):
        cv2.namedWindow('Jungle_Fruit_Catchers', cv2.WINDOW_NORMAL)
        cv2.resizeWindow('Jungle_Fruit_Catchers', self.width, self.height)
        cv2.setWindowProperty('Jungle_Fruit_Catchers', cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
        cv2.imshow("Jungle_Fruit_Catchers", self.starting_background)
        self.home_screen()

    def home_screen(self):
        if self.first_time:
            cv2.resizeWindow('Jungle_Fruit_Catchers', self.width, self.height)
            cv2.setWindowProperty('Jungle_Fruit_Catchers', cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
            self.first_time = False
        while True:
            cv2.imshow("Jungle_Fruit_Catchers", self.starting_background)
            key = cv2.waitKey(50) & 0xFF
            if key == ord('p'):  # Passer à l'écran suivant
                self.play_game()
                break
            elif key == ord('q'):  # Quitter l'application
                break
            elif key == ord('l'):
                self.leaderboard.display_leaderboard()
                break
        self.close()

    def play_game(self):
        game = Game()
        game.game_loop()
        self.last_score = game.score
        self.game_over_screen()


    def game_over_screen(self):
        cv2.imshow("Jungle_Fruit_Catchers", self.losing_background)
        cv2.waitKey(1500)
        player_name = ""
        while True:
            display_image = self.losing_background_name.copy()
            cv2.putText(display_image, f"Enter your name: {player_name}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            cv2.imshow("Jungle_Fruit_Catchers", display_image)
            
            key = cv2.waitKey(50) & 0xFF
            if key == 13:  # Enter key
                self.leaderboard.add_score(player_name, self.last_score)
                self.play_game()
                break
            elif key == 8:  # Backspace key
                player_name = player_name[:-1]
            elif 32 <= key <= 126 and len(player_name) < 6: # Ajouter le nom du joueur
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


