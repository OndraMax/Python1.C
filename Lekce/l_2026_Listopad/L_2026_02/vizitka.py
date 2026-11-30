# Vizitka
jmeno = input("Zadej své jméno: ").strip()
prijmeni = input("Zadejte příjmení: ").strip()
trida = input("Zadejte třídu: ").strip().upper()

cele_jmeno_velke = f"{jmeno} {prijmeni}".upper()
login = f"{prijmeni.lower()}.{jmeno.lower()}"
email = f"{login}@tria-tr.cz"
pocet_pismen = len(jmeno) + len(prijmeni)

# Vykreslení vizitky
cara = "-" * 40
print("\n" + cara)
print(f"{'SKOLNI VIZITKA': ^40}") # ^ - AltGr + 94
print(cara)
print(f"{'Jméno a příjmení:':<20}{cele_jmeno_velke}")
print(f"{'Třída:':<20}{trida}")
print(f"{'Login:':<20}{login}")
print(f"{'Email:':<20}{email}")
print(f"{'Počet písmen:':<20}{pocet_pismen}")