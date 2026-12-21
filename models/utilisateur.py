from dataclasses import dataclass


@dataclass
class Utilisateur:
    id: int
    nom: str
    email: str
    role: str

    def __str__(self):
        return self.nom
