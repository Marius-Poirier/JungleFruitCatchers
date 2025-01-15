import cv2

class Item:

    def __init__(self, coordinates, nom, path):
        self.coordinates = coordinates  #height is in the first position
        self.nom = nom
        self.path = path
        self.sprite = cv2.imread(self.path, cv2.IMREAD_COLOR)
        self.sprite = cv2.resize(self.sprite,(50,50))
