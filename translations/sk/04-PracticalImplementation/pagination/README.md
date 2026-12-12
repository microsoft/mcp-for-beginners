# Stránkovanie a veľké množiny výsledkov

Táto lekcia vychádza z [špecifikácie MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Odhadovaný čas:** 45–90 minút, bez prípravy
a sťahovania. Použite CPython `3.13.17` a oficiálny `mcp` SDK `2.3.0`.

Pred začatím dokončite [praktickú implementáciu](../README.md) alebo buďte
zvyknutí spúšťať klienta a server v Pythone cez štandardný vstup/a výstup
(`stdio`). Kurzor je záložka poskytnutá serverom pre nasledujúcu stránku;
nepriehľadný kurzor je taký, ktorý klient považuje za neinterpretovanú hodnotu.

Naučíte sa vracať ohraničené stránky, prenášať nepriehľadný kurzor, zachovať stabilné poradie
a odmietať neplatné kurzory. Spustiteľný
[server](../../../../04-PracticalImplementation/pagination/server.py) a [klient](../../../../04-PracticalImplementation/pagination/client.py) používajú oficiálne SDK.

## Prečo stránkovať?

Vrátenie celej databázy alebo adresára môže vyčerpať pamäť, oddialiť prvú
užitočnú odpoveď a prekročiť limit kontextu alebo požiadaviek klienta. Načítavajte a
spracúvajte vždy len ohraničenú stránku.

MCP podporuje stránkovanie pomocou kurzora pri `tools/list`, `resources/list`,
`prompts/list`a `resources/templates/list`. Stránka obsahuje položky a,
ak existuje ďalšia stránka, `nextCursor`. Klient odošle presne túto hodnotu ako
`cursor` v nasledujúcej požiadavke. Chýbajúci alebo nulový `nextCursor` ukončí prechádzanie.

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
Testovací balík pokrýva tento katalóg, prípravný príklad s prázdnym kurzorom, laboratórnu úlohu s ukladaním do vyrovnávacej pamäte
a praktickú ukážku v Pythone.
Hľadajte `"items": ["Item 001", ... "Item 012"]` a
`"supported_versions"` obsahujúce `2026-07-28`. Presný JSON sa vypíše na
jeden riadok. Ak chcete skončiť skôr, stlačte Ctrl+C.

Ak PowerShell blokuje aktiváciu, použite priamo interpret:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
potom `.\.venv\Scripts\python.exe client.py` a
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` po
inštalácii. Ak import zlyhá, skontrolujte, či sa príkaz na inštaláciu úspešne dokončil
v aktívnom prostredí.

**Riešenie problémov v systéme Windows:** Vyhľadávanie môže vypršať aj pri použití
`PYTHONUNBUFFERED=1`. Ak klientovi alebo testom vyprší čas čakania na
`server/discover`, skontrolujte verzie Pythonu a `mcp` , zaznamenajte chybu
a nepredpokladajte, že sa prešiel celý katalóg.

Katalóg je verejný, nemenný a zámerne malý: obsahuje dvanásť zdrojov
poskytovaných po štyroch na stránku. Neznázorňuje výkon databázy ani
autorizáciu. Oba koncové body sú lokálne procesy cez stdio, nie vzdialené služby.

## Porozumenie implementácii

### Spätné volania servera

[server.py](../../../../04-PracticalImplementation/pagination/server.py) používa nízkoúrovňové `on_list_resources` spätné volanie SDK
pretože potrebuje explicitne riadiť stránkovanie. Spätné volanie je funkcia, ktorú
SDK zavolá po prijatí požiadavky. Toto spätné volanie dostáva parametre
stránkovania a vracia `ListResourcesResult`. SDK pridáva podrobnosti o serveri
a tipy pre vyrovnávaciu pamäť: private znamená, že výsledok nie je určený pre zdieľanú vyrovnávaciu pamäť,
a nulová životnosť znamená, že by sa nemal opätovne použiť ako aktuálny výsledok.

Server rozpoznáva iba presné záložky, ktoré dokáže vydať pre verziu katalógu
verziu `v1`. Nikdy nemení ľubovoľný vstup na nekontrolovaný posun v zozname.
Prázdny, chybný, mimo rozsahu alebo zastaraný kurzor vráti `-32602`
(`Invalid Params`), namiesto tichého návratu na prvú stránku. Tento
server nikdy nevydáva `""`, takže tu je prázdny kurzor jednoducho taký, ktorý server
nevydal. Iný server môže vydávať `""` ako skutočný kurzor; pozrite si
[Rozlíšenie prázdneho kurzora od vynechaného](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` rozpoznáva iba URI z rovnakého katalógu; neznáma
položka tiež vráti `-32602`.

Textová podoba týchto záložiek nie je klientskym API. Klienti
ich nesmú analyzovať, zvyšovať ani vytvárať vlastné záložky.

### Prechádzanie klientom

[client.py](../../../../04-PracticalImplementation/pagination/client.py) vyberie aktuálnu verziu protokolu a odošle
`server/discover` s cieľom zistiť, čo server podporuje. SDK tiež uchováva
vopred vyplnený výsledok zisťovania pri výbere verzie. Samotný tento lokálny výsledok
nedokazuje, že server dostal požiadavku, preto klient kontroluje a
používa skutočnú odpoveď.

Následne prechádzanie:

1. Vyžiada prvú stránku bez kurzora.
2. Spracuje vrátené položky a načíta ich zdroje.
3. Odovzdá `next_cursor` nezmenený.
4. Zastaví sa iba vtedy, keď neexistuje ďalší kurzor. Kontrola je `cursor is None`, takže
   kurzor s prázdnym reťazcom pokračuje v prechádzaní.
5. Odmieta opakovaný kurzor namiesto nekonečného cyklu.

Pomocná funkcia `iter_pages(client)` v [client.py](../../../../04-PracticalImplementation/pagination/client.py) implementuje kroky 1,
3, 4 a 5 a postupne poskytuje jednotlivé stránky.

Táto drobná ukážka zhromažďuje názvy dvanástich položiek, aby bol výstup prehľadný.
Pri veľkých množinách údajov spracúvajte alebo poskytujte každú stránku priamo v cykle namiesto
uchovávania všetkých položiek. Obmedzte tiež celkový počet stránok, uplynutý čas a následné
načítavanie zdrojov podľa limitov svojej aplikácie.

## Rozlíšenie prázdneho kurzora od vynechaného

Požiadavka bez `cursor` žiada o prvú stránku. Požiadavka s
`cursor: ""` žiada o stránku, ktorú server označil prázdnym reťazcom.
Ide o rôzne požiadavky, preto s nimi zaobchádzajte odlišne.

Špecifikácia [stránkovania](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
uvádza:

- Klienti **MUSIA** považovať kurzory za nepriehľadné tokeny.
- Prázdny reťazec je platný kurzor, a preto sa **NESMIE** považovať za
  koniec výsledkov.
- Klienti **BY MALI** považovať chýbajúci `nextCursor` za koniec výsledkov.
- Neplatné kurzory **BY MALI** viesť k chybe s kódom `-32602`.
- Klienti **NESMÚ** predpokladať pevnú veľkosť stránky.

Špecifikácia [ukladania do vyrovnávacej pamäte](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
dodáva, že servery **MUSIA** použiť rovnaké `cacheScope` na všetky stránky odpovede
pre danú požiadavku na zoznam.

Precvičte si to: v Pythone porovnajte kurzor s `None`. `if not cursor` a
`if cursor:` obe považujú `""` za „žiadne ďalšie stránky“, takže prechádzanie sa predčasne zastaví
a zvyšok zoznamu sa potichu zahodí. V TypeScripte porovnávajte s
`undefined` namiesto testovania pravdivostnej hodnoty.

Testy [stránkovania](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) používajú malý
testovací server, ktorého prvý `nextCursor` je `""`. Každý prípad sa kontroluje
samostatne:

| Test | Požiadavka | Čo sa tým overuje |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Bez kurzora | Server vráti prvú stránku a jej `nextCursor` je `""`, čo znamená, že nasledujú ďalšie výsledky. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Server vráti druhú stránku, nie prvú. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Prechádzanie odošle žiadnu hodnotu kurzora, potom `""`, potom `page-3`, vráti všetkých päť položiek a každá stránka má rovnaké `ttlMs` a `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Stránka z vyrovnávacej pamäte ako prvá, potom `cursor: ""` | Klient SDK uložil do vyrovnávacej pamäte iba stránku bez kurzora. Požiadavka `""` sa napriek tomu dostala na server. |

Ak si chcete testy overiť sami, zmeňte `if cursor is None` v `iter_pages` na
`if not cursor` a spustite ich. Test prechádzania zlyhá, pretože sa načíta iba prvá
stránka. Potom zmenu vráťte späť.

## Výber stratégie kurzorov

| Údaje | Vhodný prístup | Dôležité obmedzenie |
| --- | --- | --- |
| Nemenný katalóg | Presné záložky s verziou | Odmietanie zastaraných verzií |
| Meniaca sa tabuľka | Stabilný kľúč s dodatočným rozlišovacím kľúčom | Definujte správanie pri vkladaní/a odstraňovaní |
| Snímka zostavy z jedného pevne určeného okamihu | ID snímky a posledný kľúč | Expirovanie uchovávaných snímok |
| Súkromný dotaz | Stav chránený a viazaný na volajúceho | Opätovná autorizácia pri každej stránke |

Keď majú riadky rovnakú hodnotu zoradenia, rozlišovací kľúč je ďalšia jedinečná hodnota,
napríklad ID položky, ktorá im zabezpečí konzistentné poradie.

Nepriehľadnosť neznamená šifrovanie ani nemožnosť uhádnutia. Kurzor nie je overenie totožnosti
ani oprávnenie na čítanie položky. Base64 vyjadruje údaje ako text a dá sa ľahko
dekódovať; nejde o šifrovanie. Samotné Base64 nezabezpečuje integritu ani
dôvernosť. V prípade citlivých údajov previažte stav kurzora s overeným
volajúcim, dotazom, poradím zoradenia, verziou množiny údajov a uplynutím platnosti. Odmietajte pozmenený alebo
expirovaný stav a nevkladajte do kurzorov tajné údaje.

Pri databázach uplatňujte zoradenie, filtrovanie a limity stránok priamo pri zdroji údajov.
Načítanie všetkých riadkov a ich následné rozdelenie na stránky nerieši tlak na pamäť.
Nepredpokladajte, že poradie iterácie adresára zostáva medzi požiadavkami na jednotlivé stránky stabilné.

## Overenie správania

Testy [protokolu](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) používajú skutočných klientov SDK
a podprocesy. Overujú, že:

- Všetky tri stránky sú ohraničené, usporiadané, úplné a neprekrývajú sa.
- Posledná stránka nemá kurzor na pokračovanie.
- Opakovaná požiadavka na prvú stránku je deterministická.
- Neplatné a zastarané kurzory spôsobia chybu namiesto vrátenia stránky, ktorá vyzerá ako úspešná odpoveď.
- Uvedené zdroje sa dajú načítať; neznáme zdroje zlyhajú.
- Sú prítomné aktuálne typy výsledkov a polia vyrovnávacej pamäte.

Testy [stránkovania](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) kontrolujú
vynechané kurzory a kurzory s prázdnym reťazcom samostatne, ako je opísané v časti
[Rozlíšenie prázdneho kurzora od vynechaného](#tell-an-empty-cursor-from-an-omitted-one).
V tomto adresári spustite oba súbory:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Po nastavení [CLI nástroja Inspector](../README.md#inspector-cli-setup)spustite:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Príkaz list v nástroji Inspector dokáže automaticky pokračovať podľa kurzorov a zobraziť všetkých
dvanásť položiek. Pomocou testov SDK si prezrite jednotlivé stránky so štyrmi položkami.

## Pokračovanie v štúdiu

**Zamyslite sa::** Prečo musí klient odovzdať `nextCursor` nezmenený? Význam záložky určuje server; jej vytvorením alebo úpravou môžete vybrať
nesprávnu stránku alebo vyvolať chybu neplatného kurzora.
Nesprávna stránka alebo chyba neplatného kurzora.

Prešli ste tri ohraničené stránky a zistili, že kurzor nie je oprávnením
na autorizáciu. Vráťte sa k časti [praktická implementácia](../README.md)alebo
pokračujte k [osvedčené postupy](../../08-BestPractices/README.md) a
[prípadové štúdie](../../09-CaseStudy/README.md). Viac informácií o správe kontextu nájdete v
nepovinnej lekcii [inžinierstvo kontextu](../../05-AdvancedTopics/mcp-contextengineering/README.md) .“

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->