# Príklad príspevku s lokálnym CSV

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Odhadovaný čas:** 45–90 minút, bez započítania nastavenia a
sťahovania závislostí.

Tento server vytvorený pre učebné osnovy používa oficiálny Python SDK na ukážku
užitočného príspevku bez databázy, modelu, kľúča API alebo sieťovej služby.
Používa `mcp==2.3.0` a CPython `3.13.17`. Minimálna verzia Pythonu pre SDK
je 3.10; ostatné prostredia neboli pre túto ukážku úplne overené.

## Čo budete robiť

Spustíte klienta, ktorý spustí lokálny server, nájde jeho nástroj a požiada ho, aby
zhrnul, filtroval a previedol CSV (text oddelený čiarkami) . Potom upravíte filter
klienta a predpoviete výsledok. Budete potrebovať základné znalosti Pythonu, JSON-u,
terminálu a volaní nástrojov MCP z
[komunitnej lekcie](../../README.md).

Budete potrebovať lokálnu kópiu tohto repozitára, CPython `3.13.17`, terminál
a prístup k sieti na inštaláciu pripnutých balíkov. Nepotrebujete účet ani kľúč API.
Používajte syntetické údaje: nevkladajte osobné ani dôverné údaje CSV do
ukážkového kódu, verejných hlásení problémov ani záznamov.

## Nastavenie a spustenie

V koreňovom adresári repozitára prejdite do adresára ukážky a vytvorte izolované
prostredie Pythonu. Inštalácia balíkov vyžaduje prístup k sieti; spustenie
ukážky nie.

Vo Windows PowerShelli s vybranou verziou CPython `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

V systémoch macOS alebo Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Pred pokračovaním skontrolujte výstup verzie. Testy a klient boli spustené v
Linuxe s CPython `3.13.17`. Presné kroky na vytvorenie nového virtuálneho prostredia a
CPython `3.13.17` v systémoch macOS a Windows sú **NEOVERENÉ** , pretože neboli
spustené. Vo Windows s CPython `3.13.14`sa občas vyskytli časové limity pri zisťovaní a
vypínaní; nemusia nevyhnutne znamenať chybu v nastavení.
Ak chcete iba spustiť program, nainštalujte `requirements.txt` namiesto toho; príkaz na testovanie
vyžaduje `requirements-test.txt`.

Klient spustí `csv_server.py` pomocou toho istého interpretera, odošle skutočné
`server/discover`, skontroluje a použije jeho výsledok, vypíše nástroj a zavolá všetky
tri operácie. Používa modernú revíziu; neprechádza na zastarané nadviazanie
inicializačného spojenia. Chyby sa propagujú a nevypisujú sa ako úspešné výsledky.
Server zapisuje správy protokolu iba na stdout; diagnostické hlásenia SDK
smerujú na stderr.

Výstup JSON obsahuje `protocol: "2026-07-28"`, nástroj s názvom
`csv_processor`, súhrn s `rowCount: 2`, filter vracajúci Grace v
New Yorku a dva prevedené záznamy. `supported_versions` je skutočný zoznam, ktorý oznamuje
server, nie pevne zakódované očakávanie, že podporuje
iba jednu revíziu.

## Vyskúšajte iný filter

1. Otvorte `client.py` v textovom editore. Nájdite `filter_value="York"` a zmeňte
   `York` na `London`. Uložte súbor.
2. V adresári ukážky znova spustite klienta pomocou toho istého interpretera:
   `.\.venv\Scripts\python.exe client.py` v PowerShelli alebo
   `.venv/bin/python client.py` v systéme macOS/či Linux.
3. V `results.filter`očakávajte, že `filteredRowCount` bude `1` a `data` bude
   obsahovať Adu v Londýne namiesto Grace v New Yorku. Súhrn aj
   prevod budú naďalej obsahovať oba záznamy.
4. Zmeňte `London` späť na `York` a uložte. Znova spustite klienta a testy, aby ste
   obnovili a overili pôvodnú ukážku.

Prečo filter našiel Londýn? Kontroluje, či sa hodnota filtra vyskytuje
ako doslovný reťazec rozlišujúci veľké a malé písmená v poli `city` .

## Riešenie problémov

- **Verzia Pythonu sa líši alebo príkaz sa nenašiel:** nainštalujte CPython
  `3.13.17` a uistite sa, že interpret so zadanou verziou je dostupný v ceste terminálu.
  Znova vytvorte virtuálne prostredie pomocou tohto interpretera.
- **Inštalácia balíka zlyhá:** skontrolujte prístup k sieti a znova spustite príkaz
  na inštaláciu z tohto adresára. Závislosti potrebné na testovanie nainštalujú aj SDK.
- **`No module named mcp` alebo `pytest`:** použite Python z virtuálneho prostredia
  uvedený vyššie a nainštalujte `requirements-test.txt` do tohto prostredia.
- **`server/discover` vyprší časový limit:** skontrolujte, či virtuálne prostredie používa
  zdokumentovanú verziu Pythonu a závislosti, a potom to skúste znova. Klient čaká
  na odpoveď desať sekúnd; pomalé spustenie servera môže tento limit prekročiť.
- **Chyba týkajúca sa hlavičiek CSV alebo počtu polí v riadku:** zadajte jedinečné neprázdne hlavičky
  a rovnaký počet polí v každom riadku. Pozrite si limity nižšie.
- **Klient alebo testy zlyhajú po experimente s filtrom:** obnovte `York` v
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

Filtrovanie používa doslovnú zhodu **podreťazca** , ktorá rozlišuje veľké a malé písmená, nie regulárny
výraz. Prázdna hodnota filtra zodpovedá každému riadku. Argumenty filtra pri
inej operácii spôsobia chybu. Pri prevode zostávajú hodnoty reťazcami,
vrátane identifikátorov, ako je `"001"`. CSV obsahujúce iba hlavičku je platné a vráti
žiadne dátové riadky.

Server prijíma najviac 16 384 bajtov UTF-8, 100 dátových riadkov a 32 stĺpcov.
Hlavičky musia byť neprázdne a jedinečné a každý záznam musí mať rovnaký počet
polí ako hlavička. Podporované sú úvodzovkami ohraničené čiarky a nové riadky. Prázdne záznamy bez polí
sa odmietajú ako záznamy s nesprávnym počtom polí. Chýbajúce vstupy, nepodporované operácie,
nesprávne formátované CSV a prekročenie limitov vedú k viditeľným chybovým výsledkom nástroja.

Server neprijíma adresy URL, neotvára súbory, nevyhodnocuje vzorce ani neodvodzuje
číselné typy údajov. Prevod vracia záznamy kompatibilné s JSON; nevytvára
tabuľku. Ide o limity na úrovni aplikácie, nie o limity veľkosti správy alebo frekvencie na úrovni prenosu.
Hostiteľ by aj tak mal obmedziť prichádzajúce správy, súbežnosť a celkové zdroje procesu.
Toto lokálne cvičenie neukazuje
vzdialené nasadenie HTTP, overovanie, publikovanie v registri
ani integráciu používateľského rozhrania hostiteľa.

## Testy

`python -m pytest -q` testujú nainštalované oficiálne SDK pomocou skutočného štandardného vstupu/výstupu
podprocesu, nie simulovaného prenosu. Zahŕňajú zisťovanie, vygenerovanú schému vstupu,
všetky tri operácie, doslovné filtrovanie, polia v úvodzovkách, zachovanie
reťazcových hodnôt, prázdne výsledky, nesprávne vstupy, presné limity a ich
prekročenia, ako aj zdokumentovaného klienta. Test surového prenosu overuje moderné
metadáta, úplné obálky výsledkov a odmietnutie nepodporovanej verzie
bez odoslania `initialize`.

Neexistuje krok kompilácie ani/zostavenia týchto zdrojových súborov Pythonu. Inštalácia,
importy, testy a kompletné spustenie klienta sú relevantné spustiteľné
kontroly; nejde o zostavenie distribuovaného balíka.

## Referencie

Správanie CSV je kód vytvorený pre učebné osnovy, nie vstavaná štandardná knižnica MCP.
Ak chcete preskúmať použité rozhrania SDK, pozrite si:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, schémy odvodené od typov a oficiálny názov balíka.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  registráciu nástrojov a obsluhu cez stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` pri zlyhaniach aplikácie, ktoré sa majú zobraziť.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  režim klienta s pripnutou verziou a zisťovanie typov/výpisu/a výsledkov volaní.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` a `adopt`.

Referenčná príručka protokolu:
[verziovanie a kompatibilita MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Kľúčové poznatky

Klient nájde lokálny nástroj a zavolá ho s textom CSV. Server
vracia štruktúrované výsledky, zachováva reťazce a odmieta neplatné vstupy.

## Čo ďalej

Vráťte sa na [komunitnú lekciu](../../README.md)alebo pokračujte na
[Lekcie z raného prijatia](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->