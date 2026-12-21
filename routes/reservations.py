from datetime import date, time
from flask import flash, redirect, render_template, request, url_for

from application import app, gestion


@app.route("/reserver", methods=["GET", "POST"])
def reserver():
    if request.method == "POST":
        try:
            utilisateur = gestion.trouver_utilisateur(int(request.form["utilisateur_id"]))
            salle = gestion.trouver_salle(request.form["salle_numero"])
            if utilisateur is None or salle is None:
                raise ValueError("Utilisateur ou salle introuvable.")
            jour = date.fromisoformat(request.form["jour"])
            debut = time.fromisoformat(request.form["heure_debut"])
            fin = time.fromisoformat(request.form["heure_fin"])
            gestion.ajouter_reservation(utilisateur, salle, jour, debut, fin, request.form["motif"])
            flash("Demande de réservation enregistrée.", "success")
            return redirect(url_for("liste_reservations"))
        except (ValueError, KeyError) as erreur:
            flash(str(erreur), "error")
    return render_template("reserver.html", utilisateurs=gestion.utilisateurs, salles=gestion.salles)


@app.route("/reservation/<int:reservation_id>/<action>", methods=["POST"])
def gerer_reservation(reservation_id, action):
    reservation = gestion.trouver_reservation(reservation_id)
    if reservation is None:
        flash("Réservation introuvable.", "error")
        return redirect(url_for("liste_reservations"))
    try:
        if action == "confirmer":
            reservation.confirmer()
            flash("Réservation confirmée.", "success")
        elif action == "refuser":
            reservation.refuser()
            flash("Réservation refusée.", "success")
        elif action == "annuler":
            reservation.annuler()
            flash("Réservation annulée.", "success")
        else:
            flash("Action inconnue.", "error")
    except ValueError as erreur:
        flash(str(erreur), "error")
    return redirect(url_for("liste_reservations"))
