# Uhodni číslo

# Popis a cíl projektu
Vytvořit hru na hádání čísla a procvičit náhodná čísla, podmínky a cyklus.

# O co jde?
Program vybere číslo od 1 do 20. Uživatel zadává tipy a dostává nápovědu, jestli má zkusit větší nebo menší číslo. Text a čísla mimo rozsah se jako pokus nepočítají. Po uhodnutí čísla se program zeptá, jestli chce hráč začít novou hru. Pokud zadá `ano`, vybere se nové tajné číslo a hra začne znovu. Při jiné odpovědi program skončí.

# Technická část
Soubor `uhadnicislo.py` používá random.randint, while a podmínky if/elif/else. Try/except zachytí chybný vstup, continue přeskočí neplatný tip a break ukončí hru při uhodnutí.

# Kontrola funkčnosti
Zadat text, -5 a 100 a ověřit, že se nepočítají jako pokus. Potom hádat číslo od 1 do 20. Zkontrolovat nápovědu a ukončení hry po uhodnutí.

# Evidence dokumentace
Dokumentace doplněna 24. 11. 2026 k již existujícímu programu.
Nová část dokumentace přidána 4. 12. 2026
