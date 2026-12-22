class Equipement:
    def __init__(self, nom, etat="Disponible"):
        self.nom = nom
        self.etat = etat

    def __str__(self):
        return self.nom
