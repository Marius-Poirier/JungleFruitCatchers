import cv2
from Items import Item
from Basket import Basket
from Game_phase import GamePhase
from Leaderboard import Leaderboard
import random
import tkinter
import time

root = tkinter.Tk()

class Game:

    def __init__(self):
        self.cap = cv2.VideoCapture(0)  # Initialise la capture vidéo
        cv2.namedWindow('game_window',cv2.WND_PROP_FULLSCREEN)
        cv2.setWindowProperty('game_window', cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
        self.game_phase = GamePhase()
        self.items_in_game = []
        self.width = root.winfo_screenwidth()
        self.height = root.winfo_screenheight()
        self.score = 0
        self.lifes = 3
        self.time_last_fruit_created = 0.0
        self.losing_background = cv2.imread("backgrounds/game_over.JPG")
        self.starting_background = cv2.imread("backgrounds/start_screen.jpg")
        self.leaderboard_background = cv2.imread("backgrounds/leaderboard.JPG")
        self.basket = Basket((int(self.width/2), self.height))  #coodronees de départ du panier
        self.game_phase = GamePhase()
        self.acceleration = 1.0
        self.leaderboard = Leaderboard()
    
    def create_items(self): 
        time = self.get_time()
        if time > self.time_last_fruit_created + (self.game_phase.spawn_speed /self.acceleration)*1.6:
            print(time,int(self.acceleration))
            self.time_last_fruit_created = time
            width_item = int(self.width/10)
            heigth_item = int(self.height/10)
            possible_positions = [[0, i] for i in range(0, self.width-width_item)]  # Générer des positions possibles
            elements = ["apple", "pear", "bomb", "super_bomb"]
            chosen_element = random.choices(elements, weights=self.game_phase.spawn_rate, k=1)[0]
            chosen_pos = list(map(int, random.choices(possible_positions, k=1)[0]))
            self.items_in_game.append(Item(chosen_pos, chosen_element,("sprites/" + chosen_element + ".png"),(width_item, heigth_item)))
    
    def get_time(self):
            return time.perf_counter() - self.start_time

    def nouvelle_pos(self):
        indices_to_remove = []
        for i, item in enumerate(self.items_in_game):
            new_coordinates = int((item.coordinates[0] + 1* self.game_phase.speed * self.acceleration))
            if new_coordinates > self.height - int(self.height/13):
                # self.items_in_game.pop(i)
                indices_to_remove.append(i)
            else:
                self.items_in_game[i].coordinates[0] = new_coordinates
            if Basket.item_touch_basket(self.basket,self.items_in_game[i].coordinates,self.acceleration):
                indices_to_remove.append(i)
                if item.nom == "apple":
                    self.score += 100
                if item.nom == "pear":
                    self.score += 200
                if item.nom == "bomb":
                    self.lifes -= 1
                if item.nom == "super_bomb":
                    self.lifes -= 2  
                print("score :",self.score, "lifes :", self.lifes)         
        for i in indices_to_remove:
            self.items_in_game.pop(i)

    def display(self, frame):
        self.nouvelle_pos()
        for item in self.items_in_game:
            # Taille de l'image de superposition
            overlay_h, overlay_w = int(self.height / 10), int(self.width / 10)

            # Redimensionner l'image de l'item
            sprite = cv2.resize(item.sprite, (overlay_w, overlay_h), interpolation=cv2.INTER_AREA)

            # Récupérer les coordonnées de l'item
            y_offset, x_offset = item.coordinates[0], item.coordinates[1]

            # Ajuster les dimensions si elles dépassent les limites
            overlay_h = min(overlay_h, frame.shape[0] - y_offset)
            overlay_w = min(overlay_w, frame.shape[1] - x_offset)
            sprite = sprite[:overlay_h, :overlay_w]

            # Vérifier si l'image contient un canal alpha
            if sprite.shape[2] == 4:  # Image RGBA
                b, g, r, alpha = cv2.split(sprite)

                # Normaliser l'alpha entre 0 et 1
                alpha = alpha / 255.0

                # Extraire la région de la frame où on va appliquer l'image
                roi = frame[y_offset:y_offset+overlay_h, x_offset:x_offset+overlay_w]

                # Appliquer le mélange alpha sur chaque canal
                for c in range(3):  # B, G, R
                    roi[:, :, c] = (roi[:, :, c] * (1 - alpha) + sprite[:, :, c] * alpha).astype(frame.dtype)

                # Remettre la région fusionnée dans la frame
                frame[y_offset:y_offset+overlay_h, x_offset:x_offset+overlay_w] = roi
            else:
                # Pas de canal alpha, coller directement l'image
                frame[y_offset:y_offset+overlay_h, x_offset:x_offset+overlay_w] = sprite

    def game_loop(self):
        if not self.cap.isOpened():
            print("Erreur : Impossible d'accéder à la caméra.")
            return  # Quitter proprement si la caméra n'est pas accessible
        
        # Set the window size to screen dimensions before setting it to fullscreen
        cv2.namedWindow('game_window', cv2.WINDOW_NORMAL)
        cv2.resizeWindow('game_window', self.width, self.height)
        cv2.setWindowProperty('game_window', cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

        while True:
            cv2.imshow("game_window", self.starting_background)
            if cv2.waitKey(1) & 0xFF == ord('p'):
                break

        self.start_time = time.perf_counter()

        while self.lifes > 0:
            self.acceleration = (self.get_time()/20) +1
            ret, frame = self.cap.read()
            if not ret:
                print("Erreur : Impossible de lire un cadre vidéo.")
                break
            frame = cv2.flip(frame, 1)
            frame = cv2.resize(frame, (self.width, self.height))
            # Conversion de l'image en format RGB pour Mediapipe
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            # Dessiner le panier
            basket_position = self.basket.get_position_basket(frame=frame, rgb_frame=rgb_frame)

            # Afficher les items
            self.create_items()
            self.display(frame)

            cv2.putText(img=frame, text=f"score:{str(self.score)}", org=(0, int(self.height - self.height / 1.1)),
                        fontFace=cv2.FONT_HERSHEY_DUPLEX, fontScale=3.0, color=(0, 100, 0), thickness=10)
            
            cv2.putText(img=frame, text=f"lifes:{str(self.lifes)}", org=(int(self.width - self.width / 6), int(self.height - self.height / 1.1)),
                        fontFace=cv2.FONT_HERSHEY_DUPLEX, fontScale=3.0, color=(0, 100, 0), thickness=10)
            
            if self.game_phase.name == "normal" and (self.get_time() - int(self.get_time())) < 0.5:
                cv2.putText(img=frame, text=f"{str(self.game_phase.name)}", org=(int(self.width - self.width / 1.7), int(self.height - self.height / 1.1)),
                        fontFace=cv2.FONT_HERSHEY_DUPLEX, fontScale=3.0, color=(0,0,139), thickness=10)
                
            if basket_position:
                self.basket.display_basket(basket_position, frame)

            # Afficher la vidéo
            cv2.imshow('game_window', frame)

            # Quitter avec la touche 'q'
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        # Libérer les ressources après la boucle
        self.cap.release()

        # Affichage après la fin du jeu
        self.leaderboard.add_score("Marius", self.score)
        self.leaderboard.add_score("Alice", 150)
        self.leaderboard.add_score("Bob", 200)
        self.leaderboard.add_score("Charlie", 10000)
        top_players = self.leaderboard.get_top_players(4)  # Obtenir les 4 meilleurs scores

        while True:
            # Affichage de l'écran de défaite
            losing_background_copy = self.losing_background.copy()
            cv2.imshow("game_window", losing_background_copy)
            if cv2.waitKey(1) & 0xFF == ord('p'):  # Passez à l'écran suivant avec 'p'
                break

        while True:
            # Affichage du leaderboard
            leaderboard_copy = self.leaderboard_background.copy()
            y_position = int(self.height / 2.3)  # Position de départ verticale

            for player in top_players:
            # Draw white outline
                cv2.putText(img=leaderboard_copy, 
                            text=f"{player['player']}: {player['score']}", 
                            org=(int(self.width / 4.3), y_position),
                            fontFace=cv2.FONT_HERSHEY_DUPLEX, 
                            fontScale=4, 
                            color=(255, 255, 255),
                            thickness=10)

                # Draw main text
                cv2.putText(img=leaderboard_copy, 
                            text=f"{player['player']}: {player['score']}", 
                            org=(int(self.width / 4.3), y_position),
                            fontFace=cv2.FONT_HERSHEY_DUPLEX, 
                            fontScale=4, 
                            color=(160, 0, 150),
                            thickness=3)  

                y_position += 270  # Espacement entre les lignes

            cv2.imshow("game_window", leaderboard_copy)
            if cv2.waitKey(1) & 0xFF == ord('q'):  # Quitter avec 'q'
                break

        cv2.destroyAllWindows()


# Lancer le jeu
partie = Game()
partie.game_loop()
