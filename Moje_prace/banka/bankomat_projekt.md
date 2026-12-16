# Simulátor bankomatu

# Popis a cíl projektu

Procvičit práci s proměnnými a stavem účtu, cyklus `for` s omezeným počtem pokusů, hlavní smyčku `while True`, větvení `if/elif/else` a základní ošetření číselného vstupu přes `try/except`.

# O co jde?

Program simuluje jednoduchý bankomat se startovním zůstatkem 5 000 Kč a ověřením PINu (`1234`) na maximálně 3 pokusy. Pokud uživatel zadá správný PIN, otevře se textové menu, ve kterém může zobrazit aktuální zůstatek, vložit peníze, vybrat peníze nebo program ukončit. U vkladu i výběru se hlídá zadání platného čísla, kladná částka a u výběru také to, aby částka nepřesáhla dostupný zůstatek na účtu.

# Technická část

Skript používá konstantu `PIN`, proměnnou `zustatek` (uloženou jako `float`), proměnnou `max_pokusu` a příznak `prihlaseno`. Ověření PINu řeší cyklus `for` s `range(1, max_pokusu + 1)` a úpravou vstupu přes `.strip()`. Po úspěšném přihlášení běží smyčka `while True` s menu (`1` až `4`). Při vkladu i výběru program převádí text na `float` (včetně nahrazení čárky tečkou přes `.replace(",", ".")`) uvnitř `try/except ValueError`, při chybě přeskočí zbytek kroku přes `continue` a pomocí `if/elif/else` kontroluje záporné či nulové částky i nedostatek prostředků.

# Kontrola funkčnosti

Spustit program a ověřit zadání špatného PINu (včetně vyčerpání 3 pokusů a zablokování karty) i správného PINu (`1234`). Dále ověřit zobrazení zůstatku (`1`), vklad peněz (`2`) včetně neplatného textu, desetinné čárky/tečky a záporné/nulové částky, výběr peněz (`3`) včetně částky vyšší než zůstatek, neplatnou volbu v menu a korektní ukončení přes `4`.

# Evidence dokumentace

Dokumentace vytvořena 16. 12. 2026 k první verzi projektu Simulátor bankomatu.
