import cv2
import mediapipe as mp

class Basket:

    def __init__(self):
        self.sprite_path = "images/basket.jpg"
    
    def get_position_basket(frame,rgb_frame):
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

        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:
                # Obtenez les dimensions de l'image
                height, width, _ = frame.shape
                
                # Accéder au landmark 4 (bout du pouce)
                thumb_tip = hand_landmarks.landmark[4]
                
                # Convertir les coordonnées normalisées en pixels
                x_pixel = int(thumb_tip.x * width)
                y_pixel = int(thumb_tip.y * height)
                return (x_pixel,y_pixel)
        else:
            return(0,0)