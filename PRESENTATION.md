# Présentation du projet — Prompt PPT + UML

## Prompt (à donner à Claude pour générer le PowerPoint)

Copie-colle le prompt ci-dessous dans Claude (ou un outil de génération PPT) :

---

**Prompt :**

Crée une présentation PowerPoint professionnelle (10-12 slides) pour présenter un projet universitaire Python : **« Système de réservation des salles — ESTT »**.

### Contexte du projet
- Application web de réservation de salles (cours, labo, club) pour l'ESTT.
- Stack : Python 3 + Flask, templates Jinja2 (HTML), données en mémoire (démo, sans base de données).
- Objectif : permettre à un utilisateur (étudiant/professeur/club/admin) de consulter les salles, créer une demande de réservation sur un créneau, puis confirmer/refuser/annuler ; une notification est générée à chaque action.
- Structure du code :
  - `app.py` : point d'entrée Flask, routes, données de démonstration
  - `gestion.py` : logique métier (`GestionReservation`)
  - `models/` : une classe par fichier (`role.py`, `equipement.py`, `creneau.py`, `utilisateur.py`, `salle.py`, `notification.py`, `reservation.py`)
  - `templates/` : pages HTML (accueil, salles, réservations, nouvelle réservation, notifications)

### Plan de la présentation (slides attendues)
1. **Titre** — Nom du projet, sous-titre « Application Python/Flask de réservation des salles », contexte ESTT, nom de l'équipe/auteur, date.
2. **Problématique & objectif** — Pourquoi réserver les salles de façon centralisée ? (conflits de créneaux, suivi). Objectif de l'application.
3. **Fonctionnalités principales** — Catalogue des salles, création de demande de réservation, validation (confirmer/refuser/annuler), tableau de bord, notifications.
4. **Stack technique & architecture** — Python, Flask, Jinja2, architecture simple (app / gestion / models / templates), exécution `python app.py`.
5. **Conception orientée objet (UML)** — Expliquer le choix POO : séparation des responsabilités, classes simples, properties/getters utilisés seulement là où c'est utile (ex. `role_label`, délégation du créneau). Insérer/rendre le diagramme de classes UML Mermaid fourni ci-dessous.
6. **Description des classes (modèles)** — `Role` (enum), `Utilisateur`, `Equipement`, `Salle`, `Creneau` (chevauchement), `Reservation` (statut/cycle de vie), `Notification`.
7. **Logique métier — `GestionReservation`** — Rôle central : gestion des listes, vérification de disponibilité (`salle_est_disponible`), création de réservation, changement de statut, génération de notifications.
8. **Flux clé : créer une réservation** — Schéma simple : formulaire -> validation (heure fin > début, motif non vide) -> test de chevauchement du créneau -> création `Reservation` (statut « En attente ») -> notification.
9. **Flux clé : cycle de vie d'une réservation** — Diagramme d'états simple : En attente -> Confirmée / Refusée ; Confirmée -> Annulée (règles métier dans `Reservation`).
10. **Démonstration / Interface** — Captures ou description des pages : Tableau de bord, Liste des salles, Formulaire de réservation, Gestion des réservations, Notifications.
11. **Limites & perspectives** — Démo en mémoire (pas de persistance), pas d'authentification réelle ; perspectives : base de données (SQLite), authentification, rôles/permissions, API REST, tests unitaires.
12. **Conclusion** — Résumé : projet POO clair, architecture modulaire, règles métier centralisées, extensible.

### Consignes de style
- Ton clair et professionnel, adapté à une soutenance universitaire.
- Slides aérées : puces courtes, peu de texte par slide.
- Inclure le diagramme de classes Mermaid (rendu) sur la slide UML.
- Utiliser une palette sobre (bleu/gris).

---

## Code Mermaid UML (à rendre dans la présentation)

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

## Mermaid bonus — Cycle de vie d'une réservation (optionnel pour la slide 9)

```mermaid
stateDiagram-v2
    [*] --> EnAttente : création
    EnAttente --> Confirmee : confirmer()
    EnAttente --> Refusee : refuser()
    EnAttente --> Annulee : annuler()
    Confirmee --> Annulee : annuler()
    Refusee --> [*]
    Annulee --> [*]
```
