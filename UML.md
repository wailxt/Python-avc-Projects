# Diagramme de classes UML

```mermaid
classDiagram
    direction TB

    class Role {
        <<enumeration>>
        ETUDIANT
        PROFESSEUR
        CLUB
        ADMIN
    }

    class Utilisateur {
        +int id
        +str nom
        +str email
        +Role role
        +role_label() str
    }

    class Equipement {
        +str nom
        +str etat
    }

    class Salle {
        +str numero
        +str nom
        +int capacite
        +str type_salle
        +list~Equipement~ equipements
    }

    class Creneau {
        +date jour
        +time heure_debut
        +time heure_fin
        +chevauche(autre) bool
    }

    class Notification {
        +int id
        +Utilisateur destinataire
        +str message
        +datetime date
        +bool lue
        +marquer_lue()
    }

    class Reservation {
        +int id
        +Utilisateur utilisateur
        +Salle salle
        +Creneau creneau
        +str motif
        +str statut
        +jour() date
        +heure_debut() time
        +heure_fin() time
        +chevauche(autre_creneau) bool
        +confirmer()
        +refuser()
        +annuler()
    }

    class GestionReservation {
        -list~Salle~ salles
        -list~Utilisateur~ utilisateurs
        -list~Reservation~ reservations
        -list~Notification~ notifications
        -int prochain_id
        -int prochain_id_notif
        +ajouter_salle(salle)
        +ajouter_utilisateur(utilisateur)
        +trouver_salle(numero) Salle
        +trouver_utilisateur(id) Utilisateur
        +trouver_reservation(id) Reservation
        +salle_est_disponible(salle, creneau) bool
        +ajouter_reservation(utilisateur, salle, creneau, motif) Reservation
        +changer_statut(reservation, action) str
        +notifier(destinataire, message) Notification
        +reservations_triees() list~Reservation~
    }

    Utilisateur --> Role : a
    Salle "1" o-- "*" Equipement : contient
    Reservation "*" --> "1" Utilisateur : concerne
    Reservation "*" --> "1" Salle : concerne
    Reservation "1" *-- "1" Creneau : possède
    Notification "*" --> "1" Utilisateur : destinataire
    GestionReservation "1" o-- "*" Salle : gère
    GestionReservation "1" o-- "*" Utilisateur : gère
    GestionReservation "1" o-- "*" Reservation : gère
    GestionReservation "1" o-- "*" Notification : gère
```

## Notes
- Getters/setters (`@property`) utilisés seulement quand utiles : `Utilisateur.role_label` et les raccourcis `Reservation.jour/heure_debut/heure_fin` (délégation vers `Creneau`).
- `Creneau` porte la logique de chevauchement ; `Reservation` délègue.
- `GestionReservation` crée une `Notification` à la création/changement de statut.
- Structure : `app.py` (routes+app), `models/` (une classe par fichier), `gestion.py` (logique).
