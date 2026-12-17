# Simulátor bankomatu (Tkinter UI)

# Popis a cíl projektu

Procvičit tvorbu jednoduchého grafického rozhraní v knihovně `tkinter`, práci se slovníky, definování vlastních funkcí (`def`), práci se vstupními poli a ošetření uživatelských vstupů včetně chybových hlášek.

# O co jde?

Program nabízí okenní aplikaci bankomatu, ve které si uživatel může vytvořit nový účet (zadáním názvu/jména účtu, nového PINu a počátečního vkladu) a následně se přihlásit zadaným PINem. Po úspěšném přihlášení se zobrazí informační dialog s názvem účtu a aktuálním zůstatkem, zatímco při chybném vstupu nebo neplatných údajích program upozorní uživatele dialogovým oknem.

# Technická část

Skript využívá moduly `tkinter` a `messagebox` pro vykreslení okna, popisků (`Label`), vstupních polí (`Entry`), tlačítek (`Button`) a vyskakovacích zpráv. Účty jsou uloženy ve slovníku `ucty`, kde klíčem je PIN a hodnotou slovník s názvem účtu a zůstatkem (`float`). Funkce `vytvor_ucet()` a `prihlasit()` načítají text z polí přes `.get()` a `.strip()`, převádějí vklad přes `float` (s `.replace(",", ".")` a `try/except ValueError`), hlídají duplicitu PINu i záporné částky a po úspěšné akci mažou pole přes `.delete(0, tk.END)`.

# Kontrola funkčnosti

Spustit `bankomat_ui.py` a ověřit vytvoření nového účtu (např. jiný PIN a počáteční vklad) i přihlášení k výchozímu i nově vytvořenému účtu. Dále ověřit chování při prázdném jménu nebo PINu, neplatném čísle u vkladu, záporném vkladu, již použitém PINu a nesprávném PINu při přihlášení.

# Evidence dokumentace

Dokumentace vytvořena 17. 12. 2026 k projektu Simulátor bankomatu (Tkinter UI).
