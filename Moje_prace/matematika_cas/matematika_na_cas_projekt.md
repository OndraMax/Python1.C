# Matematika na čas

# Popis a cíl projektu

Procvičit generování náhodných hodnot, práci s podmínkami, volbu obtížnosti, měření času v Pythonu, práci se soubory a ošetření uživatelských vstupů.

# O co jde?

Uživatel si na začátku zvolí obtížnost `1` (Lehká: čísla 1–10, jen `+` a `-`), `2` (Střední: čísla 1–15, `+`, `-`, `*`) nebo `3` (Těžká: čísla 10–30, `+`, `-`, `*`). Pokud zadá jinou hodnotu, program použije výchozí střední obtížnost. Poté vygeneruje 5 náhodných příkladů a změří čas, za který je uživatel vyřeší. Po každé odpovědi vyhodnotí její správnost a při zadání textu nebo prázdného vstupu nespadne, ale započítá chybu. Na konci vypíše celkové skóre a čas. Pokud hráč dosáhne plného počtu bodů (`5/5`), program porovná dosažený čas s nejlepším časem uloženým v souboru `rekord.txt` a při překonání rekord přepíše.

# Technická část

Soubor `matematika_na_cas.py` používá moduly `random` a `time`. Podmínky `if/elif/else` na začátku nastavují hranice `min_cislo` a `max_cislo` a seznam `operace_moznosti` podle volby `1`, `2` nebo `3` (při jiném zadání se nastaví výchozí střední obtížnost). Funkce `time.time()` měří uplynulý čas, cyklus `for` opakuje pět příkladů, `random.randint` losuje čísla v daném rozsahu a `random.choice` vybírá operaci. Blok `try/except` u příkladů zachytává `ValueError` při neplatném vstupu uživatele. Při skóre `5/5` program čte a zapisuje nejlepší čas do souboru `rekord.txt` (s ošetřením chyb `FileNotFoundError` a `ValueError`).

# Kontrola funkčnosti

Spustit program a vyzkoušet volby `1`, `2` a `3` (ověřit rozsahy čísel a povolené operace), dále zadat jiný znak a ověřit, že se spustí výchozí střední obtížnost. U příkladů otestovat správnou odpověď, špatné číslo i text nebo Enter (program nespadne a započítá chybu), na konci zkontrolovat skóre a čas na dvě desetinná místa. Dále ověřit, že při skóre `5/5` se vytvoří nebo přepíše soubor `rekord.txt` s lepším časem, zatímco při menším počtu bodů se rekord neukládá.

# Evidence dokumentace

Dokumentace upravena 11. 12. 2026 po přidání ukládání nejlepšího času do souboru rekord.txt při skóre 5/5.
