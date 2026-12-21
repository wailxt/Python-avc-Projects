from flask import Flask

from gestion.gestion_reservation import GestionReservation
from models.salle import Salle
from models.utilisateur import Utilisateur

app = Flask(__name__)
app.secret_key = "estt-demo-secret-key"
gestion = GestionReservation()

# Sample data is reset each time the application starts.
gestion.ajouter_utilisateur(Utilisateur(1, "Professeur A", "prof.a@estt.ma", "Professeur"))
gestion.ajouter_utilisateur(Utilisateur(2, "Étudiant B", "etudiant.b@estt.ma", "Étudiant"))
gestion.ajouter_utilisateur(Utilisateur(3, "Club ThinkCraft", "thinkcraft@estt.ma", "Club"))

gestion.ajouter_salle(Salle("B12", "Salle B12", 30, "Salle de cours", ["Projecteur", "Tableau"]))
gestion.ajouter_salle(Salle("A03", "Salle A03", 50, "Salle de cours", ["Projecteur", "Tableau"]))
gestion.ajouter_salle(Salle("LAB1", "Laboratoire 1", 24, "Laboratoire", ["Ordinateurs", "Projecteur"]))
gestion.ajouter_salle(Salle("C05", "Salle C05", 20, "Salle de cours", ["Tableau"]))

# Importing these modules registers their routes on app.
import routes.pages
import routes.reservations
