import tkinter as tk
from tkinter import messagebox


# Testovaci ucet
ucty = {
    "1234": {
        "jmeno": "Testovaci ucet",
        "zustatek": 5000.0
    }
}


def vytvor_ucet():
    # Nacteni a ocisteni udaju ze vstupnich poli
    jmeno = entry_nove_jmeno.get().strip()
    pin = entry_novy_pin.get().strip()
    vklad_text = entry_novy_vklad.get().strip().replace(",", ".")

    # Kontrola ze jmeno i PIN jsou vyplnene
    if not jmeno or not pin:
        messagebox.showwarning("Chyba", "Vyplnte prosim jmeno uctu i PIN.")
        return

    # Bezpecny prevod pocatecniho vkladu na cislo
    try:
        vklad = float(vklad_text)
    except ValueError:
        messagebox.showerror("Chyba", "Pocatecni vklad musi byt platne cislo.")
        return

    if vklad < 0:
        messagebox.showwarning("Chyba", "Pocatecni vklad nesmi byt zaporny.")
        return

    # Pokud uz ucet se stejnym PINem existuje neprepise se
    if pin in ucty:
        messagebox.showwarning("Chyba", "Ucet s timto PINem uz existuje. Zvolte jiny PIN.")
        return

    # Ulozeni noveho uctu do slovniku
    ucty[pin] = {
        "jmeno": jmeno,
        "zustatek": vklad
    }

    # Vycisteni poli po uspesnem vytvoreni uctu
    entry_nove_jmeno.delete(0, tk.END)
    entry_novy_pin.delete(0, tk.END)
    entry_novy_vklad.delete(0, tk.END)

    messagebox.showinfo("Hotovo", f"Ucet '{jmeno}' byl vytvoren se zustatkem {vklad:.2f} Kc.")


def prihlasit():
    # Overeni zadaneho PINu proti ulozenym uctum
    zadany_pin = entry_prihlas_pin.get().strip()

    if zadany_pin in ucty:
        ucet = ucty[zadany_pin]
        entry_prihlas_pin.delete(0, tk.END)
        messagebox.showinfo(
            "Prihlaseno",
            f"Vitejte, {ucet['jmeno']}!\nAktualni zustatek: {ucet['zustatek']:.2f} Kc"
        )
    else:
        messagebox.showerror("Chyba", "Nespravny PIN nebo ucet neexistuje.")


# Vytvoreni hlavniho ui aplikace
okno = tk.Tk()
okno.title("Bankomat")
okno.geometry("420x380")

# --- Vytvoreni noveho uctu ---
tk.Label(okno, text="Vytvoreni noveho uctu", font=("Arial", 12, "bold")).pack(pady=(12, 4))

tk.Label(okno, text="Nazev nebo jmeno uctu:").pack()
entry_nove_jmeno = tk.Entry(okno, width=28)
entry_nove_jmeno.pack(pady=2)

tk.Label(okno, text="Novy PIN:").pack()
entry_novy_pin = tk.Entry(okno, width=28, show="*")  # show="*" skryje zadavany PIN
entry_novy_pin.pack(pady=2)

tk.Label(okno, text="Pocatecni vklad (Kc):").pack()
entry_novy_vklad = tk.Entry(okno, width=28)
entry_novy_vklad.pack(pady=2)

tk.Button(okno, text="Vytvorit ucet", command=vytvor_ucet, width=20).pack(pady=(6, 14))

# --- Vytvoreni prihlaseni do existujiciho uctu ---
tk.Label(okno, text="Prihlaseni do uctu", font=("Arial", 12, "bold")).pack(pady=(6, 4))

tk.Label(okno, text="Zadejte PIN:").pack()
entry_prihlas_pin = tk.Entry(okno, width=28, show="*")
entry_prihlas_pin.pack(pady=2)

tk.Button(okno, text="Prihlasit se", command=prihlasit, width=20).pack(pady=8)

# Spusteni hlavni smycky okna
okno.mainloop()