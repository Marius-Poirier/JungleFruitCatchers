import cv2
from Items import Item
from Basket import Basket
from Game_phase import GamePhase
import random
import tkinter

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
    
    def create_items(self): 
        width_item = int(self.width/13)
        heigth_item = int(self.height/13)
        possible_positions = [[0, i] for i in range(int(width_item/2 + 1), self.width-width_item)]  # Générer des positions possibles
        elements = ["apple", "pear", "bomb", "super_bomb"]
        chosen_element = random.choices(elements, weights=self.game_phase.spawn_rate, k=1)[0]
        chosen_pos = list(map(int, random.choices(possible_positions, k=1)[0]))
        self.items_in_game.append(Item(chosen_pos, chosen_element,("sprites/" + chosen_element + ".png"),(width_item, heigth_item)))

    def nouvelle_pos(self):
        indices_to_remove = []
        for i, item in enumerate(self.items_in_game):
            new_coordinates = item.coordinates[0] + 1* self.game_phase.speed
            if new_coordinates > self.height - int(self.height/13):
                # self.items_in_game.pop(i)
                indices_to_remove.append(i)
            else:
                self.items_in_game[i].coordinates[0] = new_coordinates
        for i in indices_to_remove:
            self.items_in_game.pop(i)

    def display(self, frame):
        self.nouvelle_pos()
        for item in self.items_in_game:
            # Récupérer la taille de l'image de superposition
            overlay_h, overlay_w = int(self.height / 13), int(self.width / 13)

            # Redimensionner l'image de l'item avec alpha
            sprite = cv2.resize(item.sprite, (overlay_w, overlay_h), interpolation=cv2.INTER_AREA)

            # Récupérer les coordonnées de l'item
            y_offset, x_offset = item.coordinates[0], item.coordinates[1]

            # Ajuster les dimensions si elles dépassent les limites
            if y_offset + overlay_h > frame.shape[0]:
                overlay_h = frame.shape[0] - y_offset
                sprite = sprite[:overlay_h, :]
            if x_offset + overlay_w > frame.shape[1]:
                overlay_w = frame.shape[1] - x_offset
                sprite = sprite[:, :overlay_w]

            # Séparer les canaux BGR et Alpha
            if sprite.shape[2] == 4:  # Si l'image contient un canal alpha
                b, g, r, alpha = cv2.split(sprite)
                alpha = alpha / 255.0  # Normaliser l'alpha entre 0 et 1

                # Extraire la région de la frame où on va coller l'image
                roi = frame[y_offset:y_offset+overlay_h, x_offset:x_offset+overlay_w]

                # Mélange pondéré basé sur alpha
                for c in range(3):  # Pour chaque canal BGR
                    roi[:, :, c] = roi[:, :, c] * (1 - alpha) + sprite[:, :, c] * alpha

                # Remettre la région fusionnée dans le frame
                frame[y_offset:y_offset+overlay_h, x_offset:x_offset+overlay_w] = roi
            else:
                # Si pas de canal alpha, coller simplement l'image
                frame[y_offset:y_offset+overlay_h, x_offset:x_offset+overlay_w] = sprite

    def game_loop(self):
        if not self.cap.isOpened():
            print("Erreur : Impossible d'accéder à la caméra.")
            return  # Quitter proprement si la caméra n'est pas accessible

        panier1 = Basket()

        while True:
            ret, frame = self.cap.read()
            if not ret:
                print("Erreur : Impossible de lire un cadre vidéo.")
                break
            frame = cv2.flip(frame, 1)
            frame = cv2.resize(frame,(self.width,self.height))
            # Conversion de l'image en format RGB pour Mediapipe
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            # Dessiner le panier
            basket_position = panier1.get_position_basket(frame=frame, rgb_frame=rgb_frame)
            cv2.circle(frame, basket_position, 10, (0, 255, 0), -1)

            # Afficher les items
            self.create_items()
            self.display(frame)

            # Afficher la vidéo
            cv2.imshow('game_window', frame)

            # Quitter avec la touche 'q'
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        # Libérer les ressources après la boucle
        self.cap.release()
        cv2.destroyAllWindows()


# Lancer le jeu
partie = Game()
partie.game_loop()
