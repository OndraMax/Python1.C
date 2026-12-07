# Matematika na čas

# Popis a cíl projektu

Procvičit generování náhodných hodnot, práci s podmínkami, měření času v Pythonu a ošetření uživatelských vstupů.

# O co jde?

Program vygeneruje 5 náhodných matematických příkladů (sčítání, odčítání a násobení čísel od 1 do 15) a měří čas, za který je uživatel vyřeší. Po každé odpovědi program vyhodnotí její správnost. Pokud uživatel místo čísla zadá text nebo prázdný vstup, program nespadne a započítá odpověď jako chybu. Na konci se vypíše celkové skóre a dosažený čas.

# Technická část

Soubor `matematika_na_cas.py` využívá moduly `random` a `time`. Funkce `time.time()` měří uplynulý čas od spuštění hry do posledního příkladu. Cyklus `for` opakuje hru pětkrát, `random.randint` losuje čísla a `random.choice` vybírá matematickou operaci. Podmínky `if/elif/else` počítají správný výsledek a blok `try/except` zachytává chybu `ValueError` při neplatném zadání od uživatele.

# Kontrola funkčnosti

Spustit program a postupně otestovat správnou odpověď, špatný číselný výsledek a neplatný vstup (např. text nebo stisknutí klávesy Enter). Ověřit, že program při zadání textu nespadne, správně spočítá body z 5 příkladů a na konci vypíše reálný čas v sekundách zaokrouhlený na dvě desetinná místa.

# Evidence dokumentace

Dokumentace vytvořena 7. 12. 2026 k novému programu.