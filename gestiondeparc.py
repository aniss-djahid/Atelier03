class Voiture:
    def __init__(self, matricule, marque, couleur):
        self.matricule=matricule
        self.marque=marque
        self.couleur=couleur

    def afficher_info(self):
        print("matricule : ", self.matricule)
        print("marque : ", self.marque)
        print("couleur : ", self.couleur)

class Parc:
    def __init__(self, id, adresse, capacite):
        self.id=id
        self.adresse=adressea
        self.capacite=capacite
        self.listeVoiture=[]

    def entrerVoiture(self, voiture):
        if voiture in self.listeVoiture:
            print("la voiture existe deja dans le parc")
            return
        if len(self.listeVoiture) >= self.capacite:
            print("le parc est plein")
            return
        self.listeVoiture.append(voiture)
        print("voiture ajouté au parc")

    def calculer_nbr_dePlaceeLibre(self):
        return self.capacite - len(self.listeVoiture)