import cv2

class Item:

    def __init__(self, coordinates, nom, path, size):
        print("tiem size :", size)
        self.coordinates = coordinates  # Height is in the first position
        self.nom = nom
        self.path = path
        self.sprite = cv2.imread(self.path, cv2.IMREAD_UNCHANGED) 
        self.sprite = cv2.resize(self.sprite, size, interpolation=cv2.INTER_AREA)
