import random


# === FUNKTIONER FÖR ANSIKTEN ===

def skapa_ansikte(ogon, mun, ram):
    """
    Skapar ett ASCII-ansikte som en sträng.
    
    Parametrar:
        ogon (str): Tecken för ögon (t.ex. "o", "-", "^", "x", "T", ">", "@")
        mun (str): Tecken för mun (t.ex. "_", "o", "^", "x", "T")
        ram (str): Två tecken för ram (t.ex. "()", "[]", "{}", "<>")
    
    Returnerar:
        str: Ansiktet som en sträng, t.ex. "(o_o)"
    """
    # TODO: Implementera funktionen
    return ram[0] + ogon + mun + ogon + ram[1]
    


def slumpa_ansikte():
    """
    Skapar ett slumpmässigt ansikte.
    """
    
    ogon_lista = ["o", "-", "^", "x", "T", ">", "@"]
    mun_lista = ["_", "o", "^", "x", "T"]
    ram_lista = ["()", "[]", "{}", "<>", "()]", "[)"]
    
    ogon = random.choice(ogon_lista)
    mun = random.choice(mun_lista)
    ram = random.choice(ram_lista)
    
    return skapa_ansikte(ogon, mun, ram)


# === FUNKTIONER FÖR KLUSTER ===

def skriv_ut_kluster(bredd, hojd, ansikte):
    """
    Skriver ut ett kluster (rutnät) av samma ansikte.
    
    Parametrar:
        bredd (int): Antal ansikten per rad
        hojd (int): Antal rader
        ansikte (str): Ansiktet som ska skrivas ut
    """
    for rad in range(hojd):
        for kolumn in range(bredd):
            print(ansikte, end=" ")
        print()  


def skriv_ut_slumpkluster(bredd, hojd):
    """
    Skriver ut ett kluster med slumpade ansikten.
    
    Parametrar:
        bredd (int): Antal ansikten per rad
        hojd (int): Antal rader
    """
    for rad in range(hojd):
        for kolumn in range(bredd):
            print(slumpa_ansikte(), end=" ")
        print()  


# === MENYFUNKTIONER ===

ogon_alternativ = ["o", "-", "^", "x", "T", ">", "@"]
mun_alternativ = ["_", "o", "^", "x", "T"]
ram_alternativ = ["()", "[]", "{}", "<>", "()]", "[)"]


def skapa_eget_ansikte():
    """
    Låter användaren designa ett eget ansikte.
    """
    print("\nVälj ögon:")
    for i, oga in enumerate(ogon_alternativ, start=1):
        print(f"{i}. {oga}")

    ogon_val = int(input("Val: ")) - 1

    print("\nVälj mun:")
    for i, mun in enumerate(mun_alternativ, start=1):
        print(f"{i}. {mun}")

    mun_val = int(input("Val: ")) - 1

    print("\nVälj ram:")
    for i, ram in enumerate(ram_alternativ, start=1):
        print(f"{i}. {ram}")

    ram_val = int(input("Val: ")) - 1

    ansikte = skapa_ansikte(
        ogon_alternativ[ogon_val],
        mun_alternativ[mun_val],
        ram_alternativ[ram_val]
    )

    print("\nDitt ansikte:")
    print(ansikte)

    return ansikte


def skapa_kluster():
    """
    Låter användaren skapa ett kluster med samma ansikte.
    """
    print("\n1. Skapa eget ansikte")
    print("2. Använd slumpat ansikte")

    val = input("Val: ")

    if val == "1":
        ansikte = skapa_eget_ansikte()
    else:
        ansikte = slumpa_ansikte()
        print(f"Slumpat ansikte: {ansikte}")

    bredd = int(input("Ange bredd: "))
    hojd = int(input("Ange höjd: "))

    skriv_ut_kluster(bredd, hojd, ansikte)


def visa_slump_ansikte():
    """
    Visar ett slumpmässigt ansikte.
    """
    print("\nSlumpat ansikte:")
    print(slumpa_ansikte())


def visa_slumpkluster():
    """
    Skapar ett kluster med slumpade ansikten.
    """
    bredd = int(input("Ange bredd: "))
    hojd = int(input("Ange höjd: "))

    skriv_ut_slumpkluster(bredd, hojd)


# === HUVUDPROGRAM ===

def huvudprogram():
    """
    Huvudprogrammet som styr menyn.
    """
    while True:
        print("\n--- ASCII-ANSIKTEN ---")
        print("1. Skapa eget ansikte")
        print("2. Skapa kluster (samma ansikte)")
        print("3. Slumpa ett ansikte")
        print("4. Slumpa kluster (blandade ansikten)")
        print("5. Avsluta")

        val = input("Välj: ")

        if val == "1":
            skapa_eget_ansikte()

        elif val == "2":
            skapa_kluster()

        elif val == "3":
            visa_slump_ansikte()

        elif val == "4":
            visa_slumpkluster()

        elif val == "5":
            print("Hej då!")
            break

        else:
            print("Ogiltigt val, försök igen.")

if __name__ == "__main__":
    huvudprogram()


