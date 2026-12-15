# Blackjack

# Popis a cíl projektu

Procvičit generování náhodných hodnot, práci se smyčkami `while`, řízení toku pomocí `break`, úpravu uživatelského vstupu, počítání skóre napříč koly a vyhodnocování více herních stavů.

# O co jde?

Program simuluje zjednodušenou hru Blackjack (Oko bere) proti počítači s možností hrát více kol za sebou a sledovat skóre. V každém kole dostanou hráč i počítač dvě náhodné karty v hodnotách 2 až 11. Hráč se pak ve smyčce rozhoduje, zda chce další kartu (`a`) nebo tah ukončí (`n`), přičemž cílem je přiblížit se co nejvíce hodnotě 21 a nepřetáhnout. Pokud hráč přesáhne 21 bodů, okamžitě prohrává. Jinak táhne počítač (dokud nemá alespoň 17 bodů) a program vyhodnotí výhru, prohru nebo remízu, přičte výsledek do počítadla (`vyhry`, `prohry`, `remizy`) a zeptá se, zda chce hráč pokračovat dalším kolem.

# Technická část

Skript využívá modul `random` a funkci `random.randint(2, 11)` pro losování hodnot karet. Celou hru obaluje cyklus `while True` pro opakování kol a proměnné `vyhry`, `prohry` a `remizy` uchovávají statistiku. Tah hráče řídí cyklus `while hrac_body < 21` s úpravou vstupu přes `.strip().lower()` a ukončením přes `break` při volbě `n`. Po případném přetažení hráče (`hrac_body > 21`) následuje cyklus `while pocitac_body < 17` pro tah počítače, vyhodnocení vítěze přes `if/elif/else` a na konci kola dotaz na další kolo (`!= "a"` ukončí smyčku přes `break`).

# Kontrola funkčnosti

Spustit program a ověřit zadání neplatného znaku u tažení karty, tažení karet (`a`) včetně přetažení 21 bodů i zastavení (`n`), kdy táhne počítač. Dále ověřit správné přičítání výher, proher a remíz do skóre po každém kole, možnost spustit další kolo zadáním `a` a ukončení hry s výpisem konečného skóre při zadání jiného znaku.

# Evidence dokumentace

Dokumentace upravena 15. 12. 2026 po přidání počítadla výher, proher a remíz a možnosti opakování kol.
