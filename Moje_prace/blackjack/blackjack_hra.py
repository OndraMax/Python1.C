import random

print("--- BLACKJACK ---")
print("Dostaň se co nejblíže k 21 bodům.")

# Počáteční rozdání karet hráči a počítači
hrac_body = random.randint(2, 11) + random.randint(2, 11)
pocitac_body = random.randint(2, 11) + random.randint(2,11)

print(f"Tvoje začínající body: {hrac_body}")
print(f"Počítač má na začátku {pocitac_body} bodů\n")

# Tah hráče (dokud chce táhnout a má méně než 21 bodů)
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
else:
    # Tah počítače: táhne, dokud má méně než 17 bodů
    print("\n--- Tah Počítače ---")
    while pocitac_body < 17:
        karta = random.randint(2, 11)
        pocitac_body += karta
        print(f"Počítač táhne kartu za {karta} bodů. Má celkem {pocitac_body} bodů.")

    # Finální vyhodnocení výsledku
    print("\n--- Výsledek ---")
    print(f"Tvoje body: {hrac_body} - Body počítače: {pocitac_body}")

    if pocitac_body > 21 or hrac_body > pocitac_body:
        print("Vyhrál jsi!")
    elif hrac_body < pocitac_body:
        print("Prohrál jsi!")
    else:
        print("Remíza!")
          