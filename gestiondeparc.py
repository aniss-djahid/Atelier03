class Voiture:
    def __init__(self, matricule, marque, couleur):
        self.matricule=matricule
        self.marque=marque
        self.couleur=couleur

    def afficher_info(self):
        print("matricule : ", self.matricule)
        print("marque : ", self.marque)
        print("couleur : ", self.couleur)

