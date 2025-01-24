import cv2
import mediapipe as mp
from Game_phase import GamePhase

gamephase = GamePhase()
class Basket:
    def __init__(self, position):
        self.sprite_path = "sprites/basket.png"
        self.position = position
        self.mp_hands = mp.solutions.hands
        self.mp_drawing = mp.solutions.drawing_utils
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
    
    def get_position_basket(self, frame, rgb_frame):
        result = self.hands.process(rgb_frame)

        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:
                # Obtenez les dimensions de l'image
                height, width, _ = frame.shape
                
                # Accéder au landmark 9 (milieu de la paume)
                palm_center = hand_landmarks.landmark[9]
                
                # Convertir les coordonnées normalisées en pixels
                x_pixel = int(palm_center.x * width)
                y_pixel = int(palm_center.y * height)
                self.position = (x_pixel,y_pixel)
                return self.position #Retourne la position actuelle du centre du panier
        else:
            return self.position


    def display_basket(self, coordinates, background):

        # Charger l'image du sprite
        sprite = cv2.imread(self.sprite_path, cv2.IMREAD_UNCHANGED)  # Inclut le canal alpha si présent
        
        if sprite is None:
            raise FileNotFoundError(f"Le fichier sprite {self.sprite_path} est introuvable.")
        
        # Dimensions du sprite
        sprite_h, sprite_w = sprite.shape[:2]
        
        # Coordonnées pour placer le sprite
        x, y = coordinates
        x1 = max(0, x - sprite_w // 2)
        y1 = max(0, y - sprite_h // 2)
        x2 = x1 + sprite_w
        y2 = y1 + sprite_h
        
        # Ajuster si le sprite dépasse les bords du fond
        bg_h, bg_w = background.shape[:2]
        if x2 > bg_w:
            x1 = bg_w - sprite_w
            x2 = bg_w
        if y2 > bg_h:
            y1 = bg_h - sprite_h
            y2 = bg_h
        
        # Recadrer le sprite si nécessaire
        sprite_x1 = max(0, -x1)
        sprite_y1 = max(0, -y1)
        sprite_x2 = sprite_w - max(0, x2 - bg_w)
        sprite_y2 = sprite_h - max(0, y2 - bg_h)
        
        # Extraire les canaux du sprite
        cropped_sprite = sprite[sprite_y1:sprite_y2, sprite_x1:sprite_x2]
        if cropped_sprite.shape[2] == 4:  # Si le sprite a un canal alpha
            alpha = cropped_sprite[:, :, 3] / 255.0  # Normaliser le canal alpha
            for c in range(3):  # Fusionner chaque canal (B, G, R)
                background[y1:y2, x1:x2, c] = (
                    alpha * cropped_sprite[:, :, c]
                    + (1 - alpha) * background[y1:y2, x1:x2, c]
                )
        else:
            # Si pas de canal alpha, copier directement l'image
            background[y1:y2, x1:x2] = cropped_sprite

    def item_touch_basket(self, coordinates_fruit, acceleration):

        # Charger l'image du sprite
        sprite = cv2.imread(self.sprite_path, cv2.IMREAD_UNCHANGED)  # Inclut le canal alpha si présent

        if sprite is None:
            raise FileNotFoundError(f"Le fichier sprite {self.sprite_path} est introuvable.")

        # Dimensions du sprite
        sprite_h, sprite_w = sprite.shape[:2]

        # Coordonnées du centre du panier
        x_basket, y_basket = self.position

        # Calculer les limites du panier
        x1 = x_basket - sprite_w // 2
        y1 = y_basket - sprite_h // 2 #Bord supérieur du panier
        x2 = x1 + sprite_w

        # Coordonnées du fruit
        x_fruit, y_fruit = coordinates_fruit[1],coordinates_fruit[0]

        # Vérifier si le fruit touche le bord supérieur du panier
        if x1 <= x_fruit <= x2 and int((y1 - 1.5 * gamephase.speed*acceleration)) <= y_fruit <= int((y1 + 1.5 * gamephase.speed*acceleration)) :
            return True
        return False


