ESTT - Application de reservation des salles

LANCEMENT
1. Ouvrir un terminal dans le dossier du projet.
2. Creer un environnement virtuel : py -m venv .venv
3. Activer sous Windows : .venv\Scripts\activate
4. Installer Flask : pip install -r requirements.txt
5. Lancer : python app.py
6. Ouvrir http://127.0.0.1:5000

ORGANISATION
- app.py : application Flask, routes et donnees de demonstration.
- models/ : une classe par fichier (role, equipement, creneau, utilisateur, salle, notification, reservation).
- gestion.py : classe GestionReservation (logique metier en memoire).
- templates/ : pages HTML.
- UML.md : diagramme de classes.

Les donnees sont conservees en memoire et reinitialisees au redemarrage.
Version de demonstration (sans base de donnees ni authentification reelle).

FONCTIONNALITES DE DEMONSTRATION
- Le demandeur peut etre saisi directement lors d'une reservation.
- Un nouveau nom est ajoute en memoire comme demandeur etudiant de demonstration.
- Les notifications peuvent etre effacees depuis la page Notifications.
- Le compte affiche dans l'interface est le compte Demo; il ne s'agit pas d'une authentification.
