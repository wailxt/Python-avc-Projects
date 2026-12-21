from flask import render_template

from application import app, gestion


@app.route("/")
def accueil():
    reservations = gestion.reservations_triees()
    en_attente = 0
    confirmees = 0
    for reservation in reservations:
        if reservation.statut == "En attente":
            en_attente += 1
        elif reservation.statut == "Confirmée":
            confirmees += 1
    return render_template("index.html", salles=gestion.salles, reservations=reservations,
                           en_attente=en_attente, confirmees=confirmees)


@app.route("/salles")
def liste_salles():
    return render_template("salles.html", salles=gestion.salles)


@app.route("/reservations")
def liste_reservations():
    return render_template("reservations.html", reservations=gestion.reservations_triees())
