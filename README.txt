ESTT - Application de reservation des salles

LANCEMENT
1. Ouvrir un terminal dans le dossier du projet.
2. Creer un environnement virtuel : py -m venv .venv
3. Activer sous Windows : .venv\Scripts\activate
4. Installer Flask : pip install -r requirements.txt
5. Lancer : python app.py
6. Ouvrir http://127.0.0.1:5000

ORGANISATION
- models/ contient une classe par fichier : Utilisateur, Salle et Reservation.
- gestion/ contient GestionReservation et ses listes en memoire.
- routes/ contient les pages generales et les actions de reservation.
- application.py cree Flask et initialise les donnees de demonstration.
- app.py lance l'application.
- templates/ contient les pages HTML.

Les donnees sont conservees en memoire et reinitialisees au redemarrage.
Cette version est une demonstration pedagogique sans base de donnees ni
authentification reelle.
