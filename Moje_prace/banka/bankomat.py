PIN = "1234"
zustatek = 5000.0
max_pokusu = 3

print("=== Vitejte u bankomatu ===")

# Overeni PINu (maximalne 3 pokusy)
prihlaseno = False
for pokus in range(1, max_pokusu + 1):
    zadany_pin = input("Zadejte PIN: ").strip()
    if zadany_pin == PIN:
        prihlaseno = True
        print("PIN je spravny. Vitejte!\n")
        break
    else:
        zbyva = max_pokusu - pokus
        if zbyva > 0:
            print(f"Nespravny PIN. Zbyva pokusu: {zbyva}.")
        else:
            print("Nespravny PIN. Karta byla zablokovana.")

# Hlavni menu bankomatu pouze pri uspesnem overeni PINu
if prihlaseno:
    while True:
        print("\n--- MENU ---")
        print("1 - Zobrazit zustatek")
        print("2 - Vlozit penize")
        print("3 - Vybrat penize")
        print("4 - Konec")

        volba = input("Vyberte moznost (1-4): ").strip()

        if volba == "1":
            print(f"Aktualni zustatek: {zustatek:.2f} Kc")

        elif volba == "2":
            # Bezpecny prevod textoveho vstupu na desetinne cislo
            try:
                castka = float(input("Zadejte castku ke vkladu: ").replace(",", "."))
            except ValueError:
                print("Chyba: zadejte prosim platne cislo.")
                continue

            if castka <= 0:
                print("Castka ke vkladu musi byt vetsi nez 0.")
            else:
                zustatek += castka
                print(f"Vlozeno {castka:.2f} Kc. Novy zustatek: {zustatek:.2f} Kc")

        elif volba == "3":
            # Bezpecny prevod textoveho vstupu na desetinne cislo
            try:
                castka = float(input("Zadejte castku k vyberu: ").replace(",", "."))
            except ValueError:
                print("Chyba: zadejte prosim platne cislo.")
                continue

            if castka <= 0:
                print("Castka k vyberu musi byt vetsi nez 0.")
            elif castka > zustatek:
                print("Nedostatek prostredku na uctu.")
            else:
                zustatek -= castka
                print(f"Vybrano {castka:.2f} Kc. Novy zustatek: {zustatek:.2f} Kc")

        elif volba == "4":
            print("Dekujeme za pouziti bankomatu. Na shledanou!")
            break

        else:
            print("Neplatna volba. Zadejte cislo 1 az 4.")