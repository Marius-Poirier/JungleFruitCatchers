import cv2
import mediapipe as mp

class Basket:

    def __init__(self):
        self.sprite_path = "images/basket.jpg"
    
    def get_position_basket(rgb_frame):
        # Initialisation des solutions Mediapipe
        mp_hands = mp.solutions.hands
        mp_drawing = mp.solutions.drawing_utils

        # Création de l'objet Hand
        hands = mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        result = hands.process(rgb_frame)
        print(result)