class Voiture:

    def __init__(self, matricule, marque, couleur):
        self.matricule = matricule
        self.marque = marque
        self.couleur = couleur

    def afficher_infos(self):
        print(f"voiture : {self.matricule}, marque : {self.marque}")


class Parc:

    def __init__(self, id, adresse, capacite):
        self.id = id
        self.adresse = adresse
        self.capacite = capacite
        self.liste_voitures = []

    def entrerVoiture(self, voiture):

        for v in self.liste_voitures:
            if v.matricule == voiture.matricule:
                print("voiture deja dans le parc")
                return

        if len(self.liste_voitures) >= self.capacite:
            print("parc plein")
            return

        self.liste_voitures.append(voiture)

    def sortirVoiture(self, voiture):

        if voiture in self.liste_voitures:
            self.liste_voitures.remove(voiture)
            print("voiture sortie")
            print("places libres :", self.calculerNbrPlacesLibres())

    def calculerNbrPlacesLibres(self):
        return self.capacite - len(self.liste_voitures)


parc1 = Parc(1, "centre", 3)

v1 = Voiture("AA111", "Toyota", "Rouge")
v2 = Voiture("BB222", "BMW", "Noir")
v3 = Voiture("CC333", "Audi", "Blanc")

parc1.entrerVoiture(v1)
parc1.entrerVoiture(v2)
parc1.entrerVoiture(v3)

parc1.sortirVoiture(v2)
parc1.sortirVoiture(v3)
parc1.entrerVoiture(v1)


