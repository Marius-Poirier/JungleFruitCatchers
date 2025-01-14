import cv2
from Panier import Basket

cap = cv2.VideoCapture(0)
panier1 = Basket()
while cap.isOpened():
    if not cap.isOpened():
        print("Erreur : Impossible d'accéder à la caméra.")
        exit()
    ret, frame = cap.read()
    if not ret:
        print("Erreur : impossible de lire la vidéo.")
        break

    # Conversion de l'image en format RGB pour Mediapipe
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    cv2.circle(frame, panier1.get_position_basket(frame=frame, rgb_frame=rgb_frame), 10, (0, 255, 0), -1)
    
    # Afficher la vidéo
    cv2.imshow('Mediapipe Hand Recognition', frame)

    # Quitter avec la touche 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

