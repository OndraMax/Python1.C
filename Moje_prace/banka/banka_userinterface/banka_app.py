# Velmi jednoduchy Tkinter s hezcim UI: jen registrace a prihlaseni (bez trid a bez souboru)

import tkinter as tk
from tkinter import messagebox

# Slovnik uctu v pameti: klic = PIN, hodnota = jmeno
ucty = {
    "1234": "Demo ucet"
}

# Zakladni barvy pro hezci vzhled
BG_OKNO = "#0f172a"       # Tmave pozadi hlavniho okna
BG_KARTA = "#1e293b"      # Pozadi boxu (registrace / prihlaseni)
BG_POLE = "#334155"       # Pozadi vstupnich poli
TEXT_HLAVNI = "#f8fafc"   # Svetly text
TEXT_JEMNY = "#94a3b8"    # Podnadpisy / napoveda
MODRA = "#2563eb"         # Tlacitko prihlaseni
ZELENA = "#138335"        # Tlacitko registrace


def vytvor_ucet():
    # Nacteni a ocisteni vstupu pro registraci
    jmeno = reg_jmeno.get().strip()
    pin = reg_pin.get().strip()

    if jmeno == "" or pin == "":
        messagebox.showwarning("Chyba", "Vypln jmeno i PIN.")
        return

    if pin in ucty:
        messagebox.showwarning("Chyba", "Tento PIN uz nekdo pouziva.")
        return

    # Ulozeni noveho uctu v pameti
    ucty[pin] = jmeno

    # Vycisteni poli po uspesne registraci
    reg_jmeno.delete(0, tk.END)
    reg_pin.delete(0, tk.END)

    messagebox.showinfo("Hotovo", f"Ucet '{jmeno}' byl vytvoren.")


def prihlasit():
    # Overeni PINu pri prihlaseni
    pin = login_pin.get().strip()

    if pin in ucty:
        jmeno = ucty[pin]
        login_pin.delete(0, tk.END)
        messagebox.showinfo("Prihlaseno", f"Vitej, {jmeno}!")
    else:
        messagebox.showerror("Chyba", "Spatny PIN.")


# Hlavni okno
okno = tk.Tk()
okno.title("Banka")
okno.geometry("440x600")
okno.configure(bg=BG_OKNO)

# Horni nadpis
tk.Label(
    okno,
    text="BANKA",
    font=("Segoe UI", 22, "bold"),
    fg=TEXT_HLAVNI,
    bg=BG_OKNO,
).pack(pady=(22, 2))

tk.Label(
    okno,
    text="Demo PIN: 1234",
    font=("Segoe UI", 10),
    fg=TEXT_JEMNY,
    bg=BG_OKNO,
).pack(pady=(0, 14))

# Registrace
karta_reg = tk.Frame(
    okno,
    bg=BG_KARTA,
    highlightbackground="#475569",
    highlightthickness=1,
    padx=24,
    pady=18,
)
karta_reg.pack(fill="x", padx=28, pady=(0, 14))

tk.Label(
    karta_reg,
    text="Registrace",
    font=("Segoe UI", 13, "bold"),
    fg=TEXT_HLAVNI,
    bg=BG_KARTA,
).pack(anchor="w", pady=(0, 10))

tk.Label(karta_reg, text="Jmeno", font=("Segoe UI", 9), fg=TEXT_JEMNY, bg=BG_KARTA).pack(anchor="w")
reg_jmeno = tk.Entry(
    karta_reg,
    font=("Segoe UI", 11),
    bg=BG_POLE,
    fg=TEXT_HLAVNI,
    insertbackground=TEXT_HLAVNI,
    relief="flat",
)
reg_jmeno.pack(fill="x", ipady=6, pady=(2, 10))

tk.Label(karta_reg, text="Novy PIN", font=("Segoe UI", 9), fg=TEXT_JEMNY, bg=BG_KARTA).pack(anchor="w")
reg_pin = tk.Entry(
    karta_reg,
    font=("Segoe UI", 11),
    bg=BG_POLE,
    fg=TEXT_HLAVNI,
    insertbackground=TEXT_HLAVNI,
    relief="flat",
    show="*",
)
reg_pin.pack(fill="x", ipady=6, pady=(2, 12))

tk.Button(
    karta_reg,
    text="Vytvorit ucet",
    font=("Segoe UI", 10, "bold"),
    bg=ZELENA,
    fg="white",
    activebackground="#0f766e",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=vytvor_ucet,
).pack(fill="x", ipady=7)

# Prihlaseni
karta_login = tk.Frame(
    okno,
    bg=BG_KARTA,
    highlightbackground="#475569",
    highlightthickness=1,
    padx=24,
    pady=18,
)
karta_login.pack(fill="x", padx=28)

tk.Label(
    karta_login,
    text="Prihlaseni",
    font=("Segoe UI", 13, "bold"),
    fg=TEXT_HLAVNI,
    bg=BG_KARTA,
).pack(anchor="w", pady=(0, 10))

tk.Label(karta_login, text="PIN", font=("Segoe UI", 9), fg=TEXT_JEMNY, bg=BG_KARTA).pack(anchor="w")
login_pin = tk.Entry(
    karta_login,
    font=("Segoe UI", 11),
    bg=BG_POLE,
    fg=TEXT_HLAVNI,
    insertbackground=TEXT_HLAVNI,
    relief="flat",
    show="*",
)
login_pin.pack(fill="x", ipady=6, pady=(2, 12))

tk.Button(
    karta_login,
    text="Prihlasit se",
    font=("Segoe UI", 10, "bold"),
    bg=MODRA,
    fg="white",
    activebackground="#1d4ed8",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=prihlasit,
).pack(fill="x", ipady=7)

okno.mainloop()