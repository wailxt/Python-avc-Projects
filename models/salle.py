class Salle:
    def __init__(self, numero, nom, capacite, type_salle, equipements=None):
        self.numero = numero
        self.nom = nom
        self.capacite = capacite
        self.type_salle = type_salle
        self.equipements = equipements or []

    def __str__(self):
        return self.nom
