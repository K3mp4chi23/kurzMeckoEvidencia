def iba_cisla(text: str) -> str:
    return "".join(ch for ch in text if ch.isdigit())

def zadaj_text(vyzva: str) -> str:
    while True:
        hodnota = input(vyzva).strip()
        # "0" znamená návrat do menu
        if hodnota == "0":
            return "0"
        if hodnota:
            return hodnota
        chyba("Hodnota nesmie byť prázdna.")

def zadaj_cislo(vyzva: str, minimum: int, maximum: int, allow_back: bool = False) -> int | None:
    while True:
        raw = input(vyzva).strip()
        if allow_back and raw == "0":
            return None
        if raw.isdigit():
            cislo = int(raw)
            if minimum <= cislo <= maximum:
                return cislo
        chyba(f"Zadajte celé číslo v rozsahu {minimum}–{maximum}.")

def zadaj_telefon(vyzva: str) -> str:
    while True:
        tel = input(vyzva).strip()
        if tel == "0":
            return "0"
        if tel and len(iba_cisla(tel)) >= 6:
            return tel
        chyba("Telefón musí obsahovať aspoň 6 číslic.")

def vycisti() -> None:
    print("\n" * 3)

def sekcia(nadpis: str) -> None:
    print("=" * 30)
    print(nadpis)
    print("=" * 30)
    print()

def pokracuj() -> None:
    print("\nPokračujte ľubovoľnou klávesou...")
    try:
        import msvcrt  # Windows
        msvcrt.getch()
    except Exception:
        input()

def chyba(sprava: str) -> None:
    print(f"[CHYBA] {sprava}")
