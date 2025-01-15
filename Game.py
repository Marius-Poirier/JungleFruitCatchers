import cv2
from Items import Item
from Basket import Basket
from Game_phase import GamePhase
import random


class Game:

    def __init__(self):
        self.cap = cv2.VideoCapture(0)  # Initialise la capture vidéo
        self.game_phase = GamePhase()
        self.items_in_game = []

    def create_items(self): 
        width = self.resolution()[0]
        possible_positions = [[0, i] for i in range(50, width-50)]  # Générer des positions possibles
        elements = ["apple", "pear", "bomb", "super_bomb"]
        chosen_element = random.choices(elements, weights=self.game_phase.spawn_rate, k=1)[0]
        chosen_pos = list(map(int, random.choices(possible_positions, k=1)[0]))
        self.items_in_game.append(Item(chosen_pos, chosen_element,("sprites/" + chosen_element + ".jpg")))

    def nouvelle_pos(self):
        indices_to_remove = []
        for i, item in enumerate(self.items_in_game):
            new_coordinates = item.coordinates[0] + 1* self.game_phase.speed
            if new_coordinates > self.resolution()[1] - 50:
                # self.items_in_game.pop(i)
                indices_to_remove.append(i)
            else:
                self.items_in_game[i].coordinates[0] = new_coordinates
        for i in indices_to_remove:
            self.items_in_game.pop(i)


        # for indice_item in range(len(self.items_in_game)):
        #     print(len(self.items_in_game),indice_item)
        #     new_coordinates = self.items_in_game[indice_item].coordinates[0] + 1* self.game_phase.speed
        #     if new_coordinates > self.resolution()[1] - 50:
        #         self.items_in_game.pop(indice_item)
        #     else:
        #         self.items_in_game[indice_item ].coordinates[0] = new_coordinates

    def display(self, frame):
        self.nouvelle_pos()
        for item in self.items_in_game:
            # Récupérer la taille de l'image de superposition
            overlay_h, overlay_w = item.sprite.shape[:2]

            # Récupérer les coordonnées de l'item
            y_offset, x_offset = item.coordinates[0], item.coordinates[1]

            # Ajuster les dimensions si elles dépassent les limites
            if y_offset + overlay_h > frame.shape[0]:
                overlay_h = frame.shape[0] - y_offset
            if x_offset + overlay_w > frame.shape[1]:
                overlay_w = frame.shape[1] - x_offset

            # Coller directement l'image redimensionnée sur le cadre
            frame[y_offset:y_offset+overlay_h, x_offset:x_offset+overlay_w] = item.sprite


    def resolution(self):
        # Récupérer les dimensions par défaut sans libérer la caméra
        width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        return width, height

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

            # Conversion de l'image en format RGB pour Mediapipe
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            # Dessiner le panier
            basket_position = panier1.get_position_basket(frame=frame, rgb_frame=rgb_frame)
            cv2.circle(frame, basket_position, 10, (0, 255, 0), -1)

            # Afficher les items
            self.create_items()
            self.display(frame)

            # Afficher la vidéo
            cv2.imshow('Mediapipe Hand Recognition', frame)

            # Quitter avec la touche 'q'
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        # Libérer les ressources après la boucle
        self.cap.release()
        cv2.destroyAllWindows()


# Lancer le jeu
partie = Game()
partie.game_loop()
