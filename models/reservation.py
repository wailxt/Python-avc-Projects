from dataclasses import dataclass


@dataclass
class Reservation:
    id: int
    utilisateur: object
    salle: object
    jour: object
    heure_debut: object
    heure_fin: object
    motif: str
    statut: str = "En attente"

    def chevauche(self, autre_debut, autre_fin):
        return self.heure_debut < autre_fin and autre_debut < self.heure_fin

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
