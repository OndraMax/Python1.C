import random # nahraju čísla

while True: # nekonečná smyčka
    print("--- HRA UHODNI TAJNÉ ČÍSLO ---")
    print("Myslím na číslo od 1 do 20. Zkus ho uhodnout")

    tajne_cislo = random.randint(1, 20) # náhodné číslo od 1 do 20
    pocet_pokusu = 0 # Počítadlo pokusů, které je nastavené na 0

    while True:
        tip = int(input("\nZadej svoje číslo: ")) # načtu odpověď od uživatele a převedu ho na číslo
        pocet_pokusu += 1 # Zvýším  pokusy o 1

        if tip < tajne_cislo:
            print("Moc nízko, zkus větší číslo.")

        elif tip > tajne_cislo:
            print("Moc vysoko, zkus menší číslo.")

        else:
            print(f"\nSUPER! Uhodl jsi číslo {tajne_cislo}!") # pokud tip není menší ani větší, znamená to, že se rovná správnému číslu
            print(f"Spotřeboval jsi {pocet_pokusu} pokusů.")
            break

    znovu = input("Chceš hrát znovu? (ano/ne): ")

    if znovu != "ano":
        break # použiju break a ukončím while True a hra skončí

print("Dohrál jsi hru - konec hry.")