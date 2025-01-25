import cv2
import tkinter
from Game import Game
root = tkinter.Tk()

class Application:
    def __init__(self):
        # Dimensions de l'écran
        self.width = root.winfo_screenwidth()
        self.height = root.winfo_screenheight()

        # Chargement des images
        self.starting_background = cv2.imread("backgrounds/start_screen.jpg")
        self.losing_background = cv2.imread("backgrounds/game_over.JPG")

    def launch_game(self):
        cv2.namedWindow('Jungle_Fruit_Catchers', cv2.WINDOW_NORMAL)
        cv2.resizeWindow('Jungle_Fruit_Catchers', self.width, self.height)
        cv2.setWindowProperty('Jungle_Fruit_Catchers', cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
        cv2.imshow("Jungle_Fruit_Catchers", self.starting_background)
        self.home_screen()

    def home_screen(self):
        cv2.resizeWindow('Jungle_Fruit_Catchers', self.width, self.height)
        cv2.setWindowProperty('Jungle_Fruit_Catchers', cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
        while True:
            cv2.imshow("Jungle_Fruit_Catchers", self.starting_background)
            key = cv2.waitKey(50) & 0xFF
            if key == ord('p'):  # Passer à l'écran suivant
                self.play_game()
                break
            elif key == ord('q'):  # Quitter l'application
                break
        self.close()

    def play_game(self):
        game = Game()
        game.game_loop()
        self.game_over_screen()

    def game_over_screen(self):
        while True:
            cv2.imshow("Jungle_Fruit_Catchers", self.losing_background)
            key = cv2.waitKey(50) & 0xFF
            if key == ord('p'):  # Quitter l'application   
                self.play_game()
                break
            elif key == ord('q'):  # Quitter l'application
                break      
        self.close()

    def close(self):
        """Fermer toutes les fenêtres et libérer les ressources."""
        cv2.destroyAllWindows()

# Exécuter l'application
if __name__ == "__main__":
    app = Application()
    app.launch_game()
