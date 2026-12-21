from dataclasses import dataclass, field
from models.reservation import Reservation


@dataclass
class GestionReservation:
    salles: list = field(default_factory=list)
    utilisateurs: list = field(default_factory=list)
    reservations: list = field(default_factory=list)
    prochain_id: int = 1

    def ajouter_salle(self, salle):
        self.salles.append(salle)

    def ajouter_utilisateur(self, utilisateur):
        self.utilisateurs.append(utilisateur)

    def trouver_salle(self, numero):
        for salle in self.salles:
            if salle.numero == numero:
                return salle
        return None

    def trouver_utilisateur(self, identifiant):
        for utilisateur in self.utilisateurs:
            if utilisateur.id == identifiant:
                return utilisateur
        return None

    def trouver_reservation(self, identifiant):
        for reservation in self.reservations:
            if reservation.id == identifiant:
                return reservation
        return None

    def salle_est_disponible(self, salle, jour, debut, fin):
        for reservation in self.reservations:
            if (reservation.salle.numero == salle.numero
                    and reservation.jour == jour
                    and reservation.statut in ("En attente", "Confirmée")
                    and reservation.chevauche(debut, fin)):
                return False
        return True

    def ajouter_reservation(self, utilisateur, salle, jour, debut, fin, motif):
        if debut >= fin:
            raise ValueError("L'heure de fin doit être après l'heure de début.")
        if not motif.strip():
            raise ValueError("Veuillez préciser le motif de la réservation.")
        if not self.salle_est_disponible(salle, jour, debut, fin):
            raise ValueError("Cette salle est déjà réservée sur ce créneau.")
        reservation = Reservation(self.prochain_id, utilisateur, salle, jour, debut, fin, motif.strip())
        self.reservations.append(reservation)
        self.prochain_id += 1
        return reservation

    def reservations_triees(self):
        resultat = list(self.reservations)
        index = 0
        while index < len(resultat):
            autre_index = index + 1
            while autre_index < len(resultat):
                premiere = resultat[index]
                seconde = resultat[autre_index]
                cle_premiere = (premiere.jour, premiere.heure_debut, premiere.salle.numero)
                cle_seconde = (seconde.jour, seconde.heure_debut, seconde.salle.numero)
                if cle_premiere > cle_seconde:
                    resultat[index] = seconde
                    resultat[autre_index] = premiere
                autre_index += 1
            index += 1
        return resultat
