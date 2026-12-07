from dataclasses import dataclass


@dataclass
class Tratta:
    id: int
    id_stazione1 : int
    id_stazione2 : int
    distanza : float
    tipo : str
    durata : str
    anno : int

    def __eq__(self, other):
        return isinstance(other, Tratta) and self.id == other.id

    def __str__(self):
        return f"{self.id_stazione1} ({self.id_stazione2})"

    def __repr__(self):
        return f"{self.id_stazione1} ({self.id_stazione2})"

    def __hash__(self):
        return hash(self.id)