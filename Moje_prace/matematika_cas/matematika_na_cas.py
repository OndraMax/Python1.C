import random
import time

print("--- MATEMATIKA NA ČAS ---")

# Výběr obtížnosti před začátkem hry
print("Vyber obtížnost:")
print("1 - Lehká (čísla 1–10, jen + a -)")
print("2 - Střední (čísla 1–15, +, -, *)")
print("3 - Těžká (čísla 10–30, +, -, *)")
volba = input("Zadej obtížnost (1, 2 nebo 3): ")

# Nastavení rozsahu čísel a povolené matematiky podle obtížnosti
if volba == "1":
    min_cislo = 1 
    max_cislo = 10
    obtiznost_moznosti = ["+", "-"] # Obtížnost 1
elif volba == "3":
    min_cislo = 10
    max_cislo = 30
    obtiznost_moznosti = ["+", "-", "*"] # Obtížnost 3
else:
    min_cislo = 1
    max_cislo = 15
    obtiznost_moznosti = ["+", "-", "*"] # Obtížnost 2

print("Spočítej 5 příkladů co nejrychleji!\n")

# Spuštění stopek a příprava bodů
start = time.time()
spravne = 0

# Hlavní hra (proběhne 5krát)
for i in range(5):
    # Vylosování dvou čísel podle zvolené obtížnosti a náhodné operace ze seznamu
    a = random.randint(min_cislo, max_cislo)
    b = random.randint(min_cislo, max_cislo)
    matematika = random.choice(obtiznost_moznosti)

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
print(f"Hotovo! Skóre: {spravne}/5 - Tvůj čas: {cas:.2f} sekund.")