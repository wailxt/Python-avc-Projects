from models.notification import Notification
from models.reservation import Reservation


class GestionReservation:
    def __init__(self):
        self._salles = []
        self._utilisateurs = []
        self._reservations = []
        self._notifications = []
        self._prochain_id = 1
        self._prochain_id_notif = 1

    @property
    def salles(self):
        return self._salles

    @property
    def utilisateurs(self):
        return self._utilisateurs

    @property
    def reservations(self):
        return self._reservations

    @property
    def notifications(self):
        return self._notifications

    def ajouter_salle(self, salle):
        self._salles.append(salle)

    def ajouter_utilisateur(self, utilisateur):
        self._utilisateurs.append(utilisateur)

    def trouver_salle(self, numero):
        for salle in self._salles:
            if salle.numero == numero:
                return salle
        return None

    def trouver_utilisateur(self, identifiant):
        for utilisateur in self._utilisateurs:
            if utilisateur.id == identifiant:
                return utilisateur
        return None

    def trouver_reservation(self, identifiant):
        for reservation in self._reservations:
            if reservation.id == identifiant:
                return reservation
        return None

    def salle_est_disponible(self, salle, creneau):
        for reservation in self._reservations:
            if (reservation.salle.numero == salle.numero
                    and reservation.statut in ("En attente", "Confirmée")
                    and reservation.chevauche(creneau)):
                return False
        return True

    def ajouter_reservation(self, utilisateur, salle, creneau, motif):
        if creneau.heure_debut >= creneau.heure_fin:
            raise ValueError("L'heure de fin doit être après l'heure de début.")
        if not motif.strip():
            raise ValueError("Veuillez préciser le motif de la réservation.")
        if not self.salle_est_disponible(salle, creneau):
            raise ValueError("Cette salle est déjà réservée sur ce créneau.")
        reservation = Reservation(self._prochain_id, utilisateur, salle, creneau, motif.strip())
        self._reservations.append(reservation)
        self._prochain_id += 1
        self.notifier(utilisateur, f"Demande de réservation #{reservation.id} enregistrée.")
        return reservation

    def changer_statut(self, reservation, action):
        actions = {"confirmer": ("confirmer", "confirmée"), "refuser": ("refuser", "refusée"), "annuler": ("annuler", "annulée")}
        if action not in actions:
            raise ValueError("Action inconnue.")
        methode, libelle = actions[action]
        getattr(reservation, methode)()
        self.notifier(reservation.utilisateur, f"Votre réservation #{reservation.id} a été {libelle}.")
        return libelle

    def notifier(self, destinataire, message):
        notification = Notification(self._prochain_id_notif, destinataire, message)
        self._notifications.append(notification)
        self._prochain_id_notif += 1
        return notification

    def reservations_triees(self):
        return sorted(self._reservations, key=lambda r: (r.jour, r.heure_debut, r.salle.numero))
