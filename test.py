import cv2
import numpy as np
from Basket import Basket
from Game_phase import GamePhase

# Initialisation des objets et paramètres
basket = Basket()
gamephase = GamePhase()

# Ouvrir la webcam
cap = cv2.VideoCapture(0)

# Dimensions de l'écran simulé
screen_width = 800
screen_height = 600

# Position initiale du panier
basket.position = (screen_width // 2, screen_height - 100)

# Liste pour stocker les fruits (coordonnées et vitesse)
fruits = []

# Fréquence pour ajouter de nouveaux fruits
spawn_frequency = 15  # Un fruit toutes les 15 frames environ
frame_count = 0

# Fonction principale de test
def test_fruit_collection_with_webcam():
    global fruits, frame_count

    while True:
        # Lire une image de la webcam
        ret, frame = cap.read()
        if not ret:
            print("Erreur : Impossible d'accéder à la webcam.")
            break

        # Inverser l'image horizontalement pour un effet miroir
        frame = cv2.flip(frame, 1)

        # Redimensionner l'image de la webcam pour correspondre aux dimensions de l'écran
        frame = cv2.resize(frame, (screen_width, screen_height))

        # Obtenir la position actuelle du panier à partir de Mediapipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        basket_position = basket.get_position_basket(frame, rgb_frame)

        # Dessiner le panier
        basket.display_basket(basket_position, frame)

        # Ajouter un nouveau fruit à intervalle fixe
        if frame_count % spawn_frequency == 0:
            x_position = np.random.randint(50, screen_width - 50)  # Position aléatoire en x
            fruits.append({"coordinates": [0, x_position], "speed": np.random.randint(3, 6)})  # Coordonnées et vitesse

        # Mettre à jour les positions des fruits et vérifier les collisions
        fruits_to_remove = []
        for fruit in fruits:
            # Déplacer le fruit vers le bas
            fruit["coordinates"][0] += fruit["speed"]

            # Vérification de la collision avec le panier
            if basket.item_touch_basket(fruit["coordinates"]):
                fruits_to_remove.append(fruit)  # Le fruit est capturé
                print(f"Fruit récupéré à {fruit['coordinates']}!")

            # Retirer le fruit s'il sort de l'écran
            elif fruit["coordinates"][0] > screen_height:
                fruits_to_remove.append(fruit)

            # Dessiner le fruit sur l'écran uniquement s'il n'est pas capturé
            if fruit not in fruits_to_remove:
                cv2.circle(frame, (fruit["coordinates"][1], fruit["coordinates"][0]), 10, (0, 255, 0), -1)

        # Retirer les fruits capturés ou sortis de l'écran
        for fruit in fruits_to_remove:
            fruits.remove(fruit)

        # Afficher la fenêtre avec la vidéo et les fruits
        cv2.imshow("Test Panier", frame)

        # Quitter avec la touche 'q'
        if cv2.waitKey(30) & 0xFF == ord("q"):
            break

        # Incrémenter le compteur de frames
        frame_count += 1

    # Libérer les ressources
    cap.release()
    cv2.destroyAllWindows()


# Exécuter le test
test_fruit_collection_with_webcam()
