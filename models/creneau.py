class Creneau:
    def __init__(self, jour, heure_debut, heure_fin):
        self.jour = jour
        self.heure_debut = heure_debut
        self.heure_fin = heure_fin

    def chevauche(self, autre):
        return (self.jour == autre.jour
                and self.heure_debut < autre.heure_fin
                and autre.heure_debut < self.heure_fin)
