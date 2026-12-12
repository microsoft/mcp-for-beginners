# Príklad príspevku s lokálnym CSV

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Odhadovaný čas:** 45–90 minút, bez času na nastavenie a
sťahovanie závislostí.

Tento server vytvorený pre učebné osnovy používa oficiálnu súpravu Python SDK na ukážku
užitočného príspevku bez databázy, modelu, kľúča API či sieťovej služby.
Používa `mcp==2.3.0` a CPython `3.13.17`. Minimálna verzia Pythonu pre SDK
je 3.10; ostatné runtime prostredia neboli pre túto ukážku úplne overené.

## Čo budete robiť

Spustíte klienta, ktorý spustí lokálny server, vyhľadá jeho nástroj a požiada ho o
zhrnutie, filtrovanie a prevod CSV (hodnoty oddelené čiarkami) textu. Potom zmeníte
filter klienta a predpoviete výsledok. Budete potrebovať základné znalosti Pythonu, JSON-u,
terminálu a volaní nástrojov MCP z
[komunitnej lekcie](../../README.md).

Budete potrebovať lokálnu kópiu tohto úložiska, CPython `3.13.17`, terminál
a prístup na internet na inštaláciu pripnutých balíkov. Nepotrebujete účet ani kľúč API.
Používajte syntetické údaje: do ukážkového kódu, verejných hlásení problémov ani
protokolov nevkladajte osobné ani dôverné údaje CSV.

## Nastavenie a spustenie

V koreňovom priečinku úložiska prejdite do priečinka ukážky a vytvorte izolované
prostredie Pythonu. Inštalácia balíkov vyžaduje prístup na internet; spustenie
ukážky nie.

V prostredí Windows PowerShell, keď je vybratý CPython, na `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

V systéme macOS alebo Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Skôr než budete pokračovať, skontrolujte výstup s verziou. Testy aj klient boli spustené v
systéme Linux s CPython `3.13.17`. Presné kroky na vytvorenie nového virtuálneho prostredia a
CPython `3.13.17` v systémoch macOS a Windows sú **NEOVERENÉ** pretože neboli
spustené. V systéme Windows s CPython `3.13.14`, pri vyhľadávaní a vypínaní občas dochádzalo k časovým limitom;
nemusí to nevyhnutne znamenať chybu v nastavení.
Ak chcete iba spúšťať, nainštalujte `requirements.txt` namiesto toho; príkaz na testovanie
vyžaduje `requirements-test.txt`.

Klient spúšťa `csv_server.py` pomocou toho istého interpretera, odosiela skutočné
`server/discover`, kontroluje a preberá jeho výsledok, vypíše zoznam nástrojov a zavolá všetky
tri operácie. Používa pripnutú modernú revíziu; neprechádza na zastarané
úvodné podanie ruky. Chyby sa prenášajú ďalej, namiesto toho, aby sa vypisovali
ako úspešné výsledky. Server zapisuje správy protokolu iba na stdout;
diagnostika SDK sa zapisuje na stderr.

Výstup JSON obsahuje `protocol: "2026-07-28"`, nástroj s názvom
`csv_processor`, zhrnutie s `rowCount: 2`, filter vracajúci Grace v
New Yorku a dva prevedené záznamy. `supported_versions` je skutočný
zoznam ponúkaný serverom, nie napevno zakódovaný predpoklad, že podporuje
iba jednu revíziu.

## Vyskúšajte iný filter

1. Otvorte `client.py` v textovom editore. Nájdite `filter_value="York"` a zmeňte
   `York` na `London`. Uložte súbor.
2. V priečinku ukážky znova spustite klienta pomocou toho istého interpretera:
   `.\.venv\Scripts\python.exe client.py` v prostredí PowerShell alebo
   `.venv/bin/python client.py` v systéme macOS/či Linux.
3. V `results.filter`očakávajte, že `filteredRowCount` bude `1` a `data` bude
   obsahovať Adu v Londýne namiesto Grace v New Yorku. Zhrnutie aj
   prevod budú naďalej obsahovať oba záznamy.
4. Zmeňte `London` späť na `York` a uložte. Znova spustite klienta a testy, aby ste
   obnovili a overili pôvodnú ukážku.

Prečo filter zodpovedal Londýnu? Kontroluje, či sa hodnota filtra vyskytuje
ako doslovný podreťazec rozlišujúci veľké a malé písmená v poli `city` .

## Riešenie problémov

- **Verzia Pythonu sa nezhoduje alebo príkaz nebol nájdený:** nainštalujte CPython
  `3.13.17` a uistite sa, že sa verzovaný interpreter nachádza v ceste vyhľadávania terminálu.
  Znova vytvorte virtuálne prostredie pomocou tohto interpretera.
- **Inštalácia balíka zlyhá:** skontrolujte prístup na internet a znova spustite inštalačný
  príkaz z tohto priečinka. Požiadavky na testovanie tiež nainštalujú SDK.
- **`No module named mcp` alebo `pytest`:** použite Python z virtuálneho prostredia
  uvedený vyššie a nainštalujte `requirements-test.txt` do tohto prostredia.
- **`server/discover` vyprší časový limit:** overte, že virtuálne prostredie používa
  zdokumentovanú verziu Pythonu a závislosti, a potom to skúste znova. Klient čaká
  na odpoveď desať sekúnd; pomalé spustenie servera môže tento limit prekročiť.
- **Chyba týkajúca sa hlavičiek CSV alebo počtu polí v riadku:** zadajte jedinečné, neprázdne hlavičky
  a rovnaký počet polí v každom riadku. Pozrite si nižšie uvedené limity.
- **Klient alebo testy zlyhajú po vyskúšaní filtra:** obnovte `York` v
  `client.py`; test zdokumentovaného klienta očakáva pôvodnú ukážku.

## Zmluva nástroja

Všetky volania vyžadujú `csv_data` (text CSV) a `operation`.

| Operácia | Ďalšie argumenty | Štruktúrovaný výsledok |
| --- | --- | --- |
| `summary` | Žiadne | Stĺpce, počty, prvých päť ukážkových riadkov |
| `filter` | `filter_column`, `filter_value` | Počty a zodpovedajúce záznamy |
| `convert` | Žiadne | `columns`, `rowCount`, všetky riadky v `data` |

Polia súhrnu sú `columns`, `columnCount`, `rowCount`a `sampleRows`.
Polia filtra sú `originalRowCount`, `filteredRowCount`a `data`.

Filtrovanie je doslovná zhoda podreťazca **rozlišujúca veľké a malé písmená** , nie regulárny výraz
. Prázdna hodnota filtra zodpovedá každému riadku. Argumenty filtra pri inej
operácii spôsobujú chybu. Prevod zachováva hodnoty ako reťazce,
vrátane identifikátorov, ako je `"001"`. CSV obsahujúce iba hlavičku je platné a vráti
nulové riadky s údajmi.

Server prijíma najviac 16 384 bajtov UTF-8, 100 riadkov s údajmi a 32 stĺpcov.
Hlavičky nesmú byť prázdne a musia byť jedinečné; každý záznam musí mať rovnaký počet polí ako hlavička.
Podporované sú čiarky a nové riadky v úvodzovkách. Prázdne záznamy bez polí
sa odmietnu pre nesúlad počtu polí. Chýbajúce vstupy, nepodporované operácie,
neplatné CSV a prekročené limity vedú k viditeľným výsledkom nástroja s chybou.

Server neprijíma URL, neotvára súbory, nevyhodnocuje vzorce ani neodvodzuje
číselné typy údajov. Prevod vracia záznamy kompatibilné s JSON; neexportuje
tabuľku. Ide o limity na úrovni aplikácie, nie o limity veľkosti správ na úrovni
prenosu ani o limity počtu požiadaviek. Hostiteľ by mal aj tak obmedzovať prichádzajúce správy,
súbežnosť a celkové zdroje procesov. Toto lokálne cvičenie
neukazuje vzdialené nasadenie cez HTTP, autentifikáciu, publikovanie v registri
ani integráciu s používateľským rozhraním hostiteľa.

## Testy

`python -m pytest -q` testuje nainštalované oficiálne SDK pomocou skutočného štandardného vstupu a výstupu podprocesu,
nie napodobeného prenosu. Pokrýva vyhľadávanie nástroja, generovanú schému
vstupu, všetky tri operácie, doslovné filtrovanie, polia v úvodzovkách, zachovanie
reťazcových hodnôt, prázdne výsledky, neplatný vstup, presné limity a ich
prekročenie, ako aj zdokumentovaného klienta. Test surovej komunikácie overuje moderné
metadáta, úplné obálky výsledkov a odmietnutie nepodporovanej verzie
bez odoslania `initialize`.

Pre tieto zdrojové súbory Pythonu nie je potrebný krok kompilácie/ani zostavenia. Inštalácia,
importy, testy a spustenie klienta od začiatku do konca sú relevantné spustiteľné
kontroly; nejde o zostavenie distribuovaného balíka.

## Referencie

Správanie CSV je kód vytvorený pre učebné osnovy, nie súčasť štandardnej knižnice MCP.
Ak chcete preskúmať tu použité rozhrania API súpravy SDK, pozrite si:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, schémy odvodené od typov a oficiálny názov balíka.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  registráciu nástrojov a poskytovanie cez stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` pre viditeľné chyby aplikácie.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  režim klienta s pripnutou verziou a typované vyhľadávanie/zoznamov/a výsledkov volaní.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` a `adopt`.

Referencie k protokolu:
[verziovanie MCP a kompatibilita](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Kľúčové poznatky

Klient vyhľadá lokálny nástroj a zavolá ho s textom CSV. Server
vracia štruktúrované výsledky, zachováva reťazce a odmieta neplatný vstup.

## Čo ďalej

Vráťte sa na [komunitnú lekciu](../../README.md), alebo pokračujte na
[Lekcie z raného prijatia](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->