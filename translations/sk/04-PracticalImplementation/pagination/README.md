# Stránkovanie a veľké množiny výsledkov

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Odhadovaný čas:** 45–90 minút, bez času na nastavenie
a sťahovanie. Použite CPython `3.13.17` a oficiálny `mcp` SDK `2.3.0`.

Pred začatím absolvujte [praktickú implementáciu](../README.md) alebo buďte
zvyknutí spúšťať klienta a server v Pythone cez štandardný vstup/výstup
(`stdio`). Kurzor je záložka, ktorú poskytuje server a ktorá označuje nasledujúcu stránku;
nepriehľadný kurzor je taký, s ktorým klient zaobchádza ako s neinterpretovanou hodnotou.

Naučte sa vracať stránky s obmedzeným počtom položiek, prenášať nepriehľadný kurzor, zachovať stabilné poradie
a odmietať neplatné kurzory. Spustiteľný
[server](../../../../04-PracticalImplementation/pagination/server.py) a [klient](../../../../04-PracticalImplementation/pagination/client.py) používajú oficiálny SDK.

## Prečo stránkovať?

Vrátenie celej databázy alebo adresára môže vyčerpať pamäť, oddialiť prvú
užitočnú odpoveď a prekročiť limit kontextu alebo požiadaviek klienta. Načítavajte a
spracúvajte vždy len stránku s obmedzeným počtom položiek.

MCP podporuje stránkovanie pomocou kurzorov v `tools/list`, `resources/list`,
`prompts/list`, a v `resources/templates/list`. Stránka obsahuje položky a,
ak existuje ďalšia stránka, aj `nextCursor`. Klient posiela presne túto hodnotu ako
`cursor` v nasledujúcej požiadavke. Neprítomná alebo null hodnota `nextCursor` ukončí prechádzanie.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Spustenie kompletného príkladu

V tomto adresári použite Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klient spustí vlastný podproces a vypíše názvy všetkých dvanástich položiek vo formáte JSON.
Testovacia súprava pokrýva tento katalóg, prípad s prázdnym kurzorom, laboratórnu úlohu s ukladaním do vyrovnávacej pamäte
a praktickú ukážku v Pythone.
Vyhľadajte `"items": ["Item 001", ... "Item 012"]` a
`"supported_versions"` obsahujúci `2026-07-28`. Presný JSON sa vypíše na
jeden riadok. Ak chcete skončiť skôr, stlačte Ctrl+C.

Ak PowerShell blokuje aktiváciu, použite priamo interpret:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
potom `.\.venv\Scripts\python.exe client.py` a
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` po
inštalácii. Ak sa import nepodarí, skontrolujte, či sa príkaz na inštaláciu úspešne vykonal
v aktívnom prostredí.

**Riešenie problémov v systéme Windows:** Vyhľadávanie môže vypršať aj pri použití
`PYTHONUNBUFFERED=1`. Ak klientovi alebo testom vyprší čas pri čakaní na
`server/discover`, skontrolujte verzie Pythonu a `mcp` , zaznamenajte chybu
a nepredpokladajte, že sa prešiel celý katalóg.

Katalóg je verejný, nemenný a zámerne malý: obsahuje dvanásť zdrojov
poskytovaných po štyroch. Nepredstavuje výkon databázy ani
autorizáciu. Oba koncové body sú lokálne procesy stdio, nie vzdialené služby.

## Pochopenie implementácie

### Spätné volania servera

[server.py](../../../../04-PracticalImplementation/pagination/server.py) používa spätné volanie nízkoúrovňového SDK `on_list_resources` pretože potrebuje explicitne riadiť stránkovanie. Spätné volanie je funkcia, ktorú
SDK zavolá pri prijatí požiadavky. Toto spätné volanie dostáva parametre
stránkovania a vracia
. SDK pridá podrobnosti servera `ListResourcesResult`a pokyny týkajúce sa vyrovnávacej pamäte: private znamená, že výsledok nie je určený na zdieľanú vyrovnávaciu pamäť,
a nulová životnosť znamená, že sa nemá opätovne použiť ako čerstvý výsledok.
Server rozpoznáva iba presné záložky, ktoré môže vydať pre danú verziu katalógu

. Ľubovoľný vstup nikdy nekonvertuje na nekontrolovaný posun v zozname.
Prázdny, nesprávne vytvorený, mimo rozsahu alebo zastaraný kurzor vráti `v1`, namiesto tichého opätovného spustenia prvej stránky. Tento
server nikdy nevydáva `-32602`
(`Invalid Params`), takže tu je prázdny kurzor jednoducho taký, ktorý
nevydal. Iný server môže vydávať `""`ako skutočný kurzor; pozrite si
Rozlíšenie prázdneho kurzora od vynechaného `""` rieši iba URI prítomné v tom istom katalógu; neznáma
[položka tiež vráti](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` Reťazcová reprezentácia týchto záložiek nie je klientskym API. Klienti
ich nesmú analyzovať, inkrementovať ani vytvárať vlastné záložky. `-32602`.

Prechádzanie klientom
client.py

### vyberá aktuálny protokol a odosiela

[s cieľom zistiť, čo server podporuje. Pri výbere verzie SDK poskytne aj](../../../../04-PracticalImplementation/pagination/client.py) vopred vyplnený výsledok zisťovania. Samotný tento lokálny výsledok
`server/discover` nedokazuje, že server prijal požiadavku, preto ho klient skontroluje a
použije skutočnú odpoveď.
Prechádzanie potom:
Vyžiada prvú stránku bez kurzora.

Spracuje vrátené položky a načíta ich zdroje.

1. Nezmenenú odovzdá
2. .
3. Skončí iba vtedy, keď neexistuje ďalší kurzor. Kontrola je `next_cursor` , takže
4. kurzor s prázdnym reťazcom pokračuje v prechádzaní. `cursor is None`Odmietne opakovaný kurzor namiesto nekonečného cyklu.
   Pomocná funkcia
5. v

client.py `iter_pages(client)` implementuje kroky 1, [3, 4 a 5 a postupne poskytuje jednu stránku.](../../../../04-PracticalImplementation/pagination/client.py) Táto drobná ukážka zhromažďuje názvy dvanástich položiek, aby bol výstup prehľadný.
Pri veľkých množinách údajov spracúvajte alebo poskytujte každú stránku v cykle namiesto

uchovávania všetkých položiek. Obmedzte aj celkový počet stránok, uplynutý čas a nadväzujúce
načítavanie zdrojov podľa limitov vašej aplikácie.
Rozlíšenie prázdneho kurzora od vynechaného
Požiadavka bez

## žiada o prvú stránku. Požiadavka s

žiada o stránku, ktorú server označil prázdnym reťazcom. `cursor` Ide o rôzne požiadavky, preto s nimi zaobchádzajte odlišne.
`cursor: ""` Špecifikácia
stránkovania

uvádza: [Klienti](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
MUST

- považovať kurzory za nepriehľadné tokeny. **Prázdny reťazec je platný kurzor, a preto sa** MUST NOT
- považovať za **koniec výsledkov.** Klienti
  SHOULD
- považovať chýbajúce **za koniec výsledkov.** Neplatné kurzory `nextCursor` SHOULD
- viesť k chybe s kódom **Klienti** MUST NOT `-32602`.
- predpokladať pevnú veľkosť stránky. **Špecifikácia ukladania do vyrovnávacej pamäte** dopĺňa, že servery

MUST [uplatňovať rovnaké](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
na všetky stránky odpovede **pre danú požiadavku na zoznam.** Precvičte si to: v Pythone porovnajte kurzor s `cacheScope` a
v oboch prípadoch považujú

za „žiadne ďalšie stránky“, takže prechádzanie sa predčasne zastaví `None`. `if not cursor` a zvyšok zoznamu sa potichu vynechá. V TypeScripte porovnávajte s
`if cursor:` namiesto testovania pravdivostnej hodnoty. `""` Testy stránkovania
používajú malý
`undefined` testovací server, ktorého prvý

je [. Každý prípad kontrolujú](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) samostatne:
Test `nextCursor` Požiadavka `""`Čo dokazuje
Bez kurzora

| Server vráti prvú stránku a jej | je | , čo znamená, že nasledujú ďalšie výsledky. |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Server vráti druhú stránku, nie prvú. | Prechádzanie odošle najprv požiadavku bez kurzora, potom `nextCursor` , potom `""`, vráti všetkých päť položiek a každá stránka má rovnaké |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | a |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Najprv stránka uložená vo vyrovnávacej pamäti, potom `""`Klient SDK uložil do vyrovnávacej pamäte iba stránku bez kurzora. Požiadavka s `page-3`kurzorom sa napriek tomu dostala na server. `ttlMs` Ak si chcete testy vyskúšať sami, zmeňte `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | v `cursor: ""` | na `""` a spustite ich. Test prechádzania zlyhá, pretože sa načíta iba prvá |

stránka. Potom zmenu vráťte späť. `if cursor is None` Výber stratégie kurzorov `iter_pages` Údaje
`if not cursor` Vhodný prístup
Dôležité obmedzenie

## Nemenný katalóg

| Presné záložky s verziou | Odmietanie zastaraných verzií | Meniaca sa tabuľka |
| --- | --- | --- |
| Stabilný kľúč a pomocné triedenie | Určite správanie pri vkladaní | a odstraňovaní |
| Snímka zostavy zachytená v konkrétnom čase | ID snímky a posledný kľúč | Vypršanie uchovávaných snímok/Súkromný dotaz |
| Stav chránený a viazaný na volajúceho | Opätovná autorizácia pri každej stránke | Keď majú riadky rovnakú hodnotu triedenia, pomocná hodnota je ďalšia jedinečná hodnota, |
| napríklad ID položky, ktorá im určuje konzistentné poradie. | Nepriehľadnosť neznamená šifrovanie ani nemožnosť uhádnutia. Kurzory nie sú overením totožnosti | ani oprávnením na čítanie položky. Base64 predstavuje údaje ako text a dá sa ľahko |

dekódovať; nejde o šifrovanie. Samotné Base64 neposkytuje integritu ani
dôvernosť. Pri citlivých údajoch naviažte stav kurzora na overeného

volajúceho, dotaz, poradie triedenia, verziu množiny údajov a čas vypršania. Odmietnite pozmenený alebo
expirovaný stav a nevkladajte do kurzorov tajné údaje.
Pri databázach uplatňujte triedenie, filtrovanie a limity stránok priamo pri zdroji údajov.
Načítanie všetkých riadkov a ich následné rozdelenie nevyrieši tlak na pamäť.
Nepredpokladajte, že poradie prechádzania adresára zostane stabilné medzi požiadavkami na jednotlivé stránky.
Overenie správania

Testy protokolu
používajú skutočných klientov SDK
a podprocesy. Overujú:

## Všetky tri stránky majú obmedzený počet položiek, sú zoradené, úplné a neprekrývajú sa.

Posledná stránka nemá kurzor na pokračovanie. [Opakovaná požiadavka na prvú stránku je deterministická.](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) Neplatné a zastarané kurzory spôsobia chybu namiesto vrátenia stránky, ktorá vyzerá ako úspešná.
Uvedené zdroje sa dajú načítať; neznáme zdroje zlyhajú.

- Sú prítomné aktuálne typy výsledkov a polia vyrovnávacej pamäte.
- Testy stránkovania
- osobitne kontrolujú
- vynechané a prázdne reťazce kurzorov, ako je uvedené v časti
- Rozlíšenie prázdneho kurzora od vynechaného
- V tomto adresári spustite oba súbory:

Po nastavení [Inspector CLI](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) spustite:
Príkaz list nástroja Inspector dokáže automaticky sledovať kurzory a zobraziť všetkých
[dvanásť položiek. Jednotlivé stránky so štyrmi položkami si prezrite pomocou testov SDK.](#tell-an-empty-cursor-from-an-omitted-one).
Pokračujte v učení

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Skontrolujte [Prečo musí klient odovzdať](../README.md#inspector-cli-setup)bez zmeny? Server

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

určuje význam záložky; jej vytvorenie alebo zmena môže viesť k výberu
nesprávnej stránky alebo k chybe neplatného kurzora.

## Prešli ste tri stránky s obmedzeným počtom položiek a zistili ste, že kurzor nie je

**oprávnením na prístup. Vráťte sa k:** praktickej implementácii `nextCursor` alebo
pokračujte k
osvedčeným postupom

a
prípadovým štúdiám [. Ak chcete podrobnejšie preskúmať správu kontextu,](../README.md)pozrite si voliteľnú lekciu
o konštruovaní kontextu [.](../../08-BestPractices/README.md) Vysvetlenie konštruovania kontextu
[Vyberte stratégiu kurzorov](../../09-CaseStudy/README.md)Stránkovanie a veľké množiny výsledkov
Pokračujte v učení [Overenie správania](../../05-AdvancedTopics/mcp-contextengineering/README.md) Pochopenie implementácie

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->