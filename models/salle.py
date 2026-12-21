from dataclasses import dataclass, field


@dataclass
class Salle:
    numero: str
    nom: str
    capacite: int
    type_salle: str
    equipements: list = field(default_factory=list)

    def __str__(self):
        return self.nom
