class Reservation:
    def __init__(self, id_reservation, utilisateur, salle, creneau, motif):
        self.id = id_reservation
        self.utilisateur = utilisateur
        self.salle = salle
        self.creneau = creneau
        self.motif = motif
        self.statut = "En attente"

    @property
    def jour(self):
        return self.creneau.jour

    @property
    def heure_debut(self):
        return self.creneau.heure_debut

    @property
    def heure_fin(self):
        return self.creneau.heure_fin

    def chevauche(self, autre_creneau):
        return self.creneau.chevauche(autre_creneau)

    def confirmer(self):
        if self.statut != "En attente":
            raise ValueError("Seule une réservation en attente peut être confirmée.")
        self.statut = "Confirmée"

    def refuser(self):
        if self.statut != "En attente":
            raise ValueError("Seule une réservation en attente peut être refusée.")
        self.statut = "Refusée"

    def annuler(self):
        if self.statut in ("Annulée", "Refusée"):
            raise ValueError("Cette réservation ne peut pas être annulée.")
        self.statut = "Annulée"
