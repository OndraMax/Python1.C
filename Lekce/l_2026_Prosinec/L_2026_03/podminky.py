vek = int(input("Zadejte svůj věk: "))

if not (0 <= vek <= 120):
    print("Neplatný věk. Zadejte číslo mezi 0 a 150.")
else:
    if vek < 6:
        kategorie = "Předškolák"
        zakladni_cena = 0.0
    elif vek < 18:
        kategorie = "Student"
        zakladni_cena = 250.0
    if vek < 66:
        kategorie = "Dospělý"
        zakladni_cena = 0.0
    else:
        kategorie = "Senior"
        zakladni_cena = 140.0
karta = input("Máte slevovou kartu? (a/n): ").strip().lower()
cena_po_sleve = zakladni_cena * 0.8 if karta == "a" else zakladni_cena

print(f"Vaše kategorie: {kategorie}")
print(f"Základní cena: {zakladni_cena:.2f} Kč")
print(f"Cena po slevě: {cena_po_sleve:.2f} Kč")