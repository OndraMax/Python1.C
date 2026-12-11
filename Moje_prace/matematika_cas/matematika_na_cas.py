import random
import time

print("--- MATEMATIKA NA ČAS ---")

# Výběr obtížnosti před začátkem hry
print("Vyber obtížnost:")
print("1 - Lehká (čísla 1–10, jen + a -)")
print("2 - Střední (čísla 1–15, +, -, *)")
print("3 - Těžká (čísla 10–30, +, -, *)")
volba = input("Zadej obtížnost (1/2/3): ")  # Načte volbu hráče jako text

# Nastavení rozsahu čísel a povolených operací podle zvolené obtížnosti
if volba == "1":
    min_cislo = 1  # Dolní hranice náhodných čísel pro lehkou úroveň
    max_cislo = 10  # Horní hranice náhodných čísel pro lehkou úroveň
    matematika_moznosti = ["+", "-"]  # Jen sčítání a odčítání
elif volba == "3":
    min_cislo = 10  # Dolní hranice náhodných čísel pro těžkou úroveň
    max_cislo = 30  # Horní hranice náhodných čísel pro těžkou úroveň
    matematika_moznosti = ["+", "-", "*"]  # Včetně násobení s vyššími čísly
else:
    min_cislo = 1  # Výchozí dolní hranice (střední úroveň i při jiném zadání)
    max_cislo = 15  # Výchozí horní hranice pro střední úroveň
    matematika_moznosti = ["+", "-", "*"]  # Základní tři operace

print("Spočítej 5 příkladů co nejrychleji!\n")

# Spuštění stopek a příprava bodů
start = time.time()
spravne = 0

# Hlavní herní smyčka (proběhne 5krát)
for i in range(5):
    # Vylosování dvou čísel podle zvolené obtížnosti a náhodné operace ze seznamu
    a = random.randint(min_cislo, max_cislo)
    b = random.randint(min_cislo, max_cislo)
    matematika = random.choice(matematika_moznosti)

    # Výpočet správného výsledku na pozadí
    if matematika == "+":
        vysledek = a + b
    elif matematika == "-":
        vysledek = a - b
    else:
        vysledek = a * b

    # Načtení odpovědi s ošetřením chyby (aby program nespadl)
    try:
        odpoved = int(input(f"{i + 1}. příklad: {a} {matematika} {b} = "))
        
        if odpoved == vysledek:
            print("Správně!\n")
            spravne += 1
        else:
            print(f"Chyba! Správně je {vysledek}.\n")
            
    except ValueError:
        # Spustí se, když hráč místo čísla zadá text nebo jen zmáčkne Enter
        print(f"Neplatný vstup! Počítám jako chybu. Správně bylo {vysledek}.\n")

# Zastavení stopek a výpis výsledků
cas = time.time() - start
print(f"Hotovo! Skóre: {spravne}/5 | Tvůj čas: {cas:.2f} sekund.")

# Kontrola a uložení rekordu pouze při všech správných odpovědích
rekord_soubor = "rekord.txt"  # Název souboru pro ukládání nejlepšího času
if spravne == 5:
    nejlepsi_cas = None  # Zatím neznáme uložený rekord

    try:
        # Pokusí se načíst dosavadní nejlepší čas ze souboru
        with open(rekord_soubor, "r", encoding="utf-8") as f:
            obsah = f.read().strip()  # Odstraní bílé znaky a nové řádky
            if obsah:
                nejlepsi_cas = float(obsah)  # Převede uložený čas na desetinné číslo
    except FileNotFoundError:
        # Soubor ještě neexistuje, vytvoří se až při zápisu nového rekordu
        pass
    except ValueError:
        # Pokud je v souboru poškozený text, bere se jako že rekord není nastavený
        nejlepsi_cas = None

    # Porovná aktuální čas s předchozím rekordem
    if nejlepsi_cas is None or cas < nejlepsi_cas:
        with open(rekord_soubor, "w", encoding="utf-8") as f:
            f.write(f"{cas:.4f}")  # Zapíše nový rekord přesněji na 4 desetinná místa
        print(f"Nový rekord! Nejlepší čas: {cas:.2f} s.")
    else:
        print(f"Aktuální rekord zůstává: {nejlepsi_cas:.2f} s.")
else:
    print("Rekord se ukládá jen při plném počtu bodů (5/5).")