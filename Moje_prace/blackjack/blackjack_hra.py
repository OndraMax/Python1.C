import random

print("--- BLACKJACK ---")
print("Dostaň se co nejblíže k 21 bodům.")

vyhry = 0
prohry = 0
remizy = 0 

while True:  # Smyčka pro hraní více kol za sebou
    # Rozdání karet
    hrac_body = random.randint(2, 11) + random.randint(2, 11)
    pocitac_body = random.randint(2, 11) + random.randint(2,11)

    print(f"Tvoje začínající body: {hrac_body}")
    print(f"Počítač má na začátku {pocitac_body} bodů\n")

    while hrac_body < 21:
        volba = input("Chceš tahat další kartu? (a/n): ").strip().lower()

        if volba == "a":
            karta = random.randint(2,11)
            hrac_body += karta
            print(f"Vytáhl si kartu {karta} bodů. Celkem máš {hrac_body}")
        elif volba == "n":
           # Hráč končí svůj tah a předává slovo počítači
           break
        else:
            print("Zadej 'a' pro další kartu nebo 'n' pro zastavení.")

    # Pokud hráč přetáhl 21, prohrává rovnou
    if hrac_body > 21:
        print(f"\nPřetáhl jsi 21 (máš {hrac_body}). Vyhrává počítač!")
        prohry += 1  # Přičte prohru při přetažení 21
    else:
        print("\n--- Tah Počítače ---")
        while pocitac_body < 17:
            karta = random.randint(2, 11)
            pocitac_body += karta
            print(f"Počítač táhne kartu za {karta} bodů. Má celkem {pocitac_body} bodů.")

        print("\n--- Výsledek ---")
        print(f"Tvoje body: {hrac_body} - Body počítače: {pocitac_body}")

        if pocitac_body > 21 or hrac_body > pocitac_body:
            print("Vyhrál jsi!")
            vyhry += 1
        elif hrac_body < pocitac_body:
            print("Prohrál jsi!")
            prohry += 1
        else:
            print("Remíza!")
            remizy += 1

    print(f"\nSkóre: Výhry: {vyhry} | Prohry: {prohry} | Remízy: {remizy}")  # Výpis skóre po kole
    if input("Hrát další kolo? (a/n): ").strip().lower() != "a":  # Zeptá se, zda pokračovat
        break  # Ukončí hru, pokud hráč nezadá 'a'

print(f"\nKonečné skóre - Výhry: {vyhry}, Prohry: {prohry}, Remízy: {remizy}")  # Finální přehled