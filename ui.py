from service import PojistenciService
from utils import vycisti, sekcia, zadaj_text, zadaj_cislo, zadaj_telefon, chyba

class KonzoloveUI:
    """UI vrstva – všetok vstup/výstup sústredený tu (SoC)."""

    def __init__(self, service: PojistenciService) -> None:
        self._svc = service

    def spust(self) -> None:
        while True:
            vycisti()
            sekcia("Evidence poistených")
            print("Vyberte si akciu:")
            print("1 – Pridať nového poisteného")
            print("2 – Vypísať všetkých poistených")
            print("3 – Vyhľadať poisteného")
            print("4 – Koniec")
            print()
            volba = input("> ").strip()

            if volba == "1":
                self._pridaj()
            elif volba == "2":
                self._vypis()
            elif volba == "3":
                self._hladaj()
            elif volba == "4":
                return
            else:
                chyba("Neplatná voľba. Zadajte 1–4.")
                input("\nStlačte Enter pre návrat do menu...")

    # --- obrazovky ---

    def _pridaj(self) -> None:
        vycisti()
        sekcia("Pridať poisteného (zadajte 0 pre návrat)")

        meno = zadaj_text("Zadajte meno poisteného: ")
        if meno == "0":
            return
        priezvisko = zadaj_text("Zadajte priezvisko: ")
        if priezvisko == "0":
            return
        vek = zadaj_cislo("Zadajte vek: ", 0, 120, allow_back=True)
        if vek is None:
            return
        telefon = zadaj_telefon("Zadajte telefónne číslo: ")
        if telefon == "0":
            return

        try:
            self._svc.vytvor(meno, priezvisko, vek, telefon)
            print("\nDáta boli uložené.")
        except Exception as ex:
            chyba(f"Uloženie zlyhalo: {ex}")

        input("\nStlačte Enter pre návrat do menu...")

    def _vypis(self) -> None:
        vycisti()
        sekcia("Zoznam poistených")
        print(f'{"Meno":<12} {"Priezvisko":<12} {"Vek":>3}   Telefón')
        print("-" * 45)
        for p in self._svc.vypis_vsetkych():
            print(p)
        input("\nStlačte Enter pre návrat do menu...")

    def _hladaj(self) -> None:
        vycisti()
        sekcia("Vyhľadanie poisteného (zadajte 0 pre návrat)")
        meno = zadaj_text("Zadajte meno: ")
        if meno == "0":
            return
        priezvisko = zadaj_text("Zadajte priezvisko: ")
        if priezvisko == "0":
            return
        vysledky = self._svc.vyhladaj(meno, priezvisko)
        print()
        if vysledky:
            for p in vysledky:
                print(p)
        else:
            chyba("Poistený nebol nájdený.")

        input("\nStlačte Enter pre návrat do menu...")
