class Utilisateur:
    def __init__(self, id_utilisateur, nom, email, role):
        self.id = id_utilisateur
        self.nom = nom
        self.email = email
        self.role = role

    @property
    def role_label(self):
        return self.role.value

    def __str__(self):
        return self.nom
