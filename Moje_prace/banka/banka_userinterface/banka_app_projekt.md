# Banka – registrace a přihlášení (Tkinter)

# Popis a cíl projektu

Procvičit tvorbu jednoduchého grafického rozhraní v knihovně `tkinter`, práci se slovníky v paměti, psaní vlastních funkcí (`def`), práci se vstupními poli (`Entry`), rozvržení oken (`Frame`, `pack`, `padx`/`pady`) a úpravu vzhledu aplikace.

# O co jde?

Program zobrazuje okenní aplikaci banky rozdělenou na dvě přehledné karty: registraci nového účtu a přihlášení do existujícího účtu. Účty jsou drženy pouze v paměti během běhu programu (včetně výchozího testovacího účtu s PINem `1234`), takže se po zavření okna neukládají na disk. Při registraci uživatel zadá jméno a nový PIN, při přihlášení ověří účet podle PINu a zobrazí informační hlášku.

# Technická část

Skript používá moduly `tkinter` a `messagebox`, slovník `ucty` (klíčem je PIN, hodnotou jméno účtu) a konstanty barev (`BG_OKNO`, `BG_KARTA`, `BG_POLE`, `MODRA`, `ZELENA`). Logiku obsluhují funkce `vytvor_ucet()` a `prihlasit()`, které načítají vstupy přes `.get().strip()`, hlídají prázdná pole i duplicitu PINu, čistí pole přes `.delete(0, tk.END)` a vykreslují prvky do rámců `tk.Frame` s upravenou výškou okna tak, aby se vešly obě sekce včetně tlačítka přihlášení.

# Kontrola funkčnosti

Spustit `banka_app.py` a ověřit, že je v okně viditelná karta registrace i přihlášení včetně obou tlačítek. Dále ověřit přihlášení výchozím PINem `1234`, registraci nového účtu, chybové hlášky při prázdných polích, duplicitním PINu nebo špatném PINu a vyčištění polí po úspěšné akci.

# Evidence dokumentace

Dokumentace vytvořena 19. 12. 2026 k projektu Banka – registrace a přihlášení (Tkinter).
