from dataclasses import dataclass
from utils import iba_cisla

@dataclass(frozen=True)
class Poisteny:
    meno: str
    priezvisko: str
    vek: int
    telefon: str

    def __post_init__(self):
        if not self.meno or not self.meno.strip():
            raise ValueError("Meno nesmie byť prázdne.")
        if not self.priezvisko or not self.priezvisko.strip():
            raise ValueError("Priezvisko nesmie byť prázdne.")
        if not isinstance(self.vek, int) or self.vek < 0 or self.vek > 120:
            raise ValueError("Vek musí byť celé číslo v rozsahu 0–120.")
        if not self.telefon or len(iba_cisla(self.telefon)) < 6:
            raise ValueError("Telefón musí obsahovať aspoň 6 číslic.")

    def __str__(self) -> str:
        return f"{self.meno:<12} {self.priezvisko:<12} {self.vek:>3}   {self.telefon}"