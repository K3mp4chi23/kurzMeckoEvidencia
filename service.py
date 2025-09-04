from typing import List
from models import Poisteny
from repository import PojistenciRepository

class PojistenciService:
    """Doménová logika nad úložiskom."""

    def __init__(self, repo: PojistenciRepository) -> None:
        self._repo = repo

    def vytvor(self, meno: str, priezvisko: str, vek: int, telefon: str) -> None:
        self._repo.pridaj(Poisteny(meno.strip(), priezvisko.strip(), vek, telefon.strip()))

    def vypis_vsetkych(self) -> List[Poisteny]:
        return self._repo.vsetci()

    def vyhladaj(self, meno: str, priezvisko: str) -> List[Poisteny]:
        return self._repo.najdi(meno, priezvisko)