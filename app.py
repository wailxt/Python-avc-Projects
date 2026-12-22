from datetime import date, time

from flask import Flask, flash, redirect, render_template, request, url_for

from gestion import GestionReservation
from models.creneau import Creneau
from models.equipement import Equipement
from models.role import Role
from models.salle import Salle
from models.utilisateur import Utilisateur

app = Flask(__name__)
app.secret_key = "estt-demo-secret-key"
gestion = GestionReservation()

gestion.ajouter_utilisateur(Utilisateur(1, "Professeur A", "prof.a@estt.ma", Role.PROFESSEUR))
gestion.ajouter_utilisateur(Utilisateur(2, "Étudiant B", "etudiant.b@estt.ma", Role.ETUDIANT))
gestion.ajouter_utilisateur(Utilisateur(3, "Club ThinkCraft", "thinkcraft@estt.ma", Role.CLUB))

gestion.ajouter_salle(Salle("B12", "Salle B12", 30, "Salle de cours", [Equipement("Projecteur"), Equipement("Tableau")]))
gestion.ajouter_salle(Salle("A03", "Salle A03", 50, "Salle de cours", [Equipement("Projecteur"), Equipement("Tableau")]))
gestion.ajouter_salle(Salle("LAB1", "Laboratoire 1", 24, "Laboratoire", [Equipement("Ordinateurs"), Equipement("Projecteur")]))
gestion.ajouter_salle(Salle("C05", "Salle C05", 20, "Salle de cours", [Equipement("Tableau")]))


@app.route("/")
def accueil():
    reservations = gestion.reservations_triees()
    en_attente = sum(1 for r in reservations if r.statut == "En attente")
    confirmees = sum(1 for r in reservations if r.statut == "Confirmée")
    return render_template("index.html", salles=gestion.salles, reservations=reservations,
                           en_attente=en_attente, confirmees=confirmees)


@app.route("/salles")
def liste_salles():
    return render_template("salles.html", salles=gestion.salles)


@app.route("/reservations")
def liste_reservations():
    return render_template("reservations.html", reservations=gestion.reservations_triees())


@app.route("/notifications")
def liste_notifications():
    return render_template("notifications.html", notifications=gestion.notifications)


@app.route("/notifications/clear", methods=["POST"])
def effacer_notifications():
    nombre_notifications = len(gestion.notifications)
    gestion.notifications.clear()
    flash(f"{nombre_notifications} notification(s) effacée(s).", "success")
    return redirect(url_for("liste_notifications"))


@app.route("/reserver", methods=["GET", "POST"])
def reserver():
    demandeur_nom = ""
    if request.method == "POST":
        try:
            demandeur_nom = request.form["demandeur_nom"].strip()
            if not demandeur_nom:
                raise ValueError("Veuillez saisir le nom du demandeur.")

            utilisateur = next(
                (u for u in gestion.utilisateurs if u.nom.casefold() == demandeur_nom.casefold()),
                None,
            )
            nouvel_utilisateur = utilisateur is None
            if nouvel_utilisateur:
                prochain_id = max((u.id for u in gestion.utilisateurs), default=0) + 1
                utilisateur = Utilisateur(prochain_id, demandeur_nom, "", Role.ETUDIANT)

            salle = gestion.trouver_salle(request.form["salle_numero"])
            if salle is None:
                raise ValueError("Salle introuvable.")
            creneau = Creneau(
                date.fromisoformat(request.form["jour"]),
                time.fromisoformat(request.form["heure_debut"]),
                time.fromisoformat(request.form["heure_fin"]),
            )
            gestion.ajouter_reservation(utilisateur, salle, creneau, request.form["motif"])
            if nouvel_utilisateur:
                gestion.ajouter_utilisateur(utilisateur)
            flash("Demande de réservation enregistrée.", "success")
            return redirect(url_for("liste_reservations"))
        except (ValueError, KeyError) as erreur:
            flash(str(erreur), "error")
    return render_template(
        "reserver.html",
        demandeur_nom=demandeur_nom,
        salles=gestion.salles,
    )


@app.route("/reservation/<int:reservation_id>/<action>", methods=["POST"])
def gerer_reservation(reservation_id, action):
    reservation = gestion.trouver_reservation(reservation_id)
    if reservation is None:
        flash("Réservation introuvable.", "error")
        return redirect(url_for("liste_reservations"))
    try:
        libelle = gestion.changer_statut(reservation, action)
        flash(f"Réservation {libelle}.", "success")
    except ValueError as erreur:
        flash(str(erreur), "error")
    return redirect(url_for("liste_reservations"))


if __name__ == "__main__":
    app.run(debug=True)
