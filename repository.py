from typing import List
from models import Poisteny

class PojistenciRepository:
    """Jednoduché úložisko v pamäti (list)."""

    def __init__(self) -> None:
        self._data: List[Poisteny] = []

    def pridaj(self, p: Poisteny) -> None:
        self._data.append(p)

    def vsetci(self) -> List[Poisteny]:
        # vraciame kópiu zoznamu, aby sa mimo triedy nemenil
        return list(self._data)

    def najdi(self, meno: str, priezvisko: str) -> List[Poisteny]:
        m = meno.strip().lower()
        pr = priezvisko.strip().lower()
        return [p for p in self._data if p.meno.lower() == m and p.priezvisko.lower() == pr]
