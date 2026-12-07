import random
import time

print("--- MATEMATIKA NA ČAS ---")
print("Spočítej 5 příkladů co nejrychleji!\n")

# Spuštění stopek a příprava bodů
start = time.time()
spravne = 0

# Hlavní herní smyčka (proběhne 5krát)
for i in range(5):
    # Vylosování dvou čísel (1–15) a náhodné operace ze seznamu
    a = random.randint(1, 15)
    b = random.randint(1, 15)
    operace = random.choice(["+", "-", "*"])

    # Výpočet správného výsledku na pozadí
    if operace == "+":
        vysledek = a + b
    elif operace == "-":
        vysledek = a - b
    else:
        vysledek = a * b

    # Načtení odpovědi s ošetřením chyby (aby program nespadl)
    try:
        odpoved = int(input(f"{i + 1}. příklad: {a} {operace} {b} = "))
        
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