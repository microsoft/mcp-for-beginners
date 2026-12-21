# Najlepšie postupy pri vývoji MCP

[![Video lekcia o najlepších postupoch pri vývoji MCP](../../../translated_images/sk/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Video je doplnkovým materiálom. Aktuálny protokol nájdete vo verziovaných pokynoch a spustiteľných príkladoch
nižšie.

## Prehľad

Vytvárajte spoľahlivé nástroje Model Context Protocol (MCP) a kontrolujte tri veci:
správy medzi klientom a serverom, správanie vašej aplikácie a
externé služby, ktoré volá. Úspešný test jednotky sám osebe nedokazuje, že
klient a server dokážu komunikovať ani že nasadenie je pripravené na produkčné použitie.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Obsahuje lokálny server a klienta MCP v Pythone a tiež voliteľné cvičenie
zamerané na spoľahlivosť v SQLite. Príklady používajú fiktívne údaje a nevyžadujú
cloudový účet ani kľúč API modelu.

**Úroveň:** Stredne pokročilá. **Čas:** 20 – 40 minút bez času na inštaláciu a sťahovanie.

## Skôr než začnete

Absolvujte lekciu [Praktická implementácia](../04-PracticalImplementation/README.md)
alebo ekvivalentné úvodné cvičenie so serverom a klientom MCP. Mali by ste poznať
funkcie jazyka Python, objekty JSON, nástroje príkazového riadka a pojmy MCP
*klient*, *server*, a *nástroj*. Skúsenosti s produkčným nasadením nepotrebujete.

Začnite vyhľadávaním dokumentov nižšie a pomocou testov si spojte jednotlivé
postupy s pozorovateľnými výsledkami. Po overení znalostí si vyberte
voliteľnú lekciu o spoľahlivosti alebo pokračujte prípadovými štúdiami.

## Ciele výučby

Na konci tejto lekcie budete vedieť:

- Navrhovať úzko zamerané nástroje s obmedzenými vstupmi a štruktúrovanými výstupmi.
- Rozlišovať chyby protokolu od zlyhaní pri vykonávaní nástrojov.
- Kombinovať nástroje bez skrývania zlyhaní či opakovania zápisov s neistým výsledkom.
- Testovať správanie aplikácie, komunikáciu klienta so serverom a surové správy
  oddelene.
- Plánovať riadenie prístupu, monitorovanie, ukladanie do vyrovnávacej pamäte a testy výkonu bez
  toho, aby ste si cvičenie zamieňali s produkčným nasadením.

## Základné princípy MCP

MCP používa JSON-RPC 2.0 (požiadavky určujú metódu a majú ID na spárovanie
odpovede), nejde o štandardizovanú skupinu trás REST, ako napríklad
`GET /tools` alebo `POST /mcp/execute`. V prípade Streamable HTTP odosielajte metódy JSON-RPC
na koncový bod MCP POST servera. Pri použití stdio si so serverovým procesom vymieňajte
správy oddelené novým riadkom prostredníctvom štandardných vstupných a výstupných prúdov.

SDK (súprava na vývoj softvéru) poskytuje kód na implementáciu klienta alebo
servera. Schéma opisuje štruktúru a obmedzenia vstupu alebo výstupu.
Autorizácia určuje, či môže identifikovaný volajúci vykonať danú akciu.
Operácia je *idempotentná* vtedy, keď jej opakovanie nezopakuje jej účinok.

### Začnite zisťovaním a volaním nástroja

Lokálny príklad uvedený ďalej v tejto lekcii postupuje takto:

1. Klient sa servera opýta, ktoré verzie protokolu a možnosti
   ponúka. Tento krok sa nazýva *zisťovanie* a používa `server/discover`.
2. Klient skontroluje, či server ponúka `2026-07-28` a zavolá
   `search_documents`. Testy kontrolujú aj dostupné nástroje.
3. Server vráti výsledok; klient skontroluje, či nedošlo k chybe nástroja, a
   pred použitím výsledok overí.

Každá požiadavka obsahuje verziu protokolu, identitu klienta a jeho
možnosti v objekte metadát s názvom `_meta`. Tieto metadáta nie sú dôkazom
identity: chránené operácie stále vyžadujú autentifikáciu a autorizáciu.
V tejto revízii sa požiadavky nespoliehajú na nadviazanie spojenia MCP ani na reláciu protokolu.

Pri použití Streamable HTTP odošlite hlavičky `MCP-Protocol-Version` a `Mcp-Method` .
Odošlite aj `Mcp-Name` pre `tools/call`, `resources/read`a `prompts/get`.
Hodnota každej hlavičky sa musí zhodovať so zodpovedajúcim poľom v tele požiadavky.
Lokálne cvičenie používa stdio, a preto tieto hlavičky HTTP netestuje.

### Funkcie, ktoré treba kontrolovať podľa potreby

Ukážka používa iba malú podmnožinu MCP. Ak vaša aplikácia obsahuje ďalšie
funkcie, testujte ich osobitne:

| Ak vaša aplikácia potrebuje... | Skontrolujte toto správanie |
| --- | --- |
| Výsledky alebo opakovane použiteľné odpovede | `resultType` je `"complete"` alebo `"input_required"`, prípadne `"task"` pri vyjednaní rozšírenia Tasks. Odmietnite neznámu hodnotu. Zisťovanie, výpisy a čítanie zdrojov obsahujú pokyny na ukladanie do vyrovnávacej pamäte: `ttlMs` opisuje, ako dlho možno odpoveď opätovne použiť, a `cacheScope` opisuje, kde ju možno opätovne použiť. |
| Oznámenia o zmenách | Povoľte ich pomocou `subscriptions/listen`. Oznámenie o zmene je oddelené od aktualizácií priebehu konkrétnej požiadavky. |
| Viacero výmen potrebných na dokončenie požiadavky | Požiadavka s viacerými výmenami (MRTR) pokračuje s rovnakým `requestState` a novým ID JSON-RPC. Pred dôverovaním tomuto stavu server overí jeho integritu, volajúceho, pôvodnú požiadavku a čas vypršania. |
| Dlhšie trvajúca práca | Použite voliteľné rozšírenie Tasks namiesto experimentálneho rozhrania Tasks API z verzie `2025-11-25`. ID úlohy nezabraňuje duplicitným zápisom. |

Použite SDK, ktoré implementuje zvolenú revíziu, a potom otestujte správy odosielané
cez skutočný prenosový mechanizmus. Úspešné importovanie ani samotné nastavenie
verzie nezaručuje kompatibilitu. Podpora starších klientov je samostatnou
voľbou, ktorá si vyžaduje vlastné testy. Podrobnosti uvádzajú [pravidlá správy verzií][versioning],
[väzba na prenosový mechanizmus][http]a [zoznam zmien][changelog] .

## Oficiálne osvedčené postupy MCP

### Kontrola používateľom a autorizácia

Špecifikácia [nástrojov][tools] odporúča ponechať človeka v rozhodovacom procese, zobrazovať aktivitu nástrojov
a používať výzvy na potvrdenie, najmä pri citlivých operáciách. Ne
predpisuje **však** konkrétne používateľské rozhranie ani nové dialógové okno na potvrdenie
pred každým volaním nástroja. Zvoľte pravidlá schvaľovania aplikácie podľa
rizikovosti operácie; schvaľovanie nikdy nepoužívajte ako náhradu za autorizáciu
na serveri.

Pri každej chránenej požiadavke overte identitu a oprávnenia. Odvodzujte
subjekt z dôveryhodného prenosového mechanizmu alebo kontextu servera, nie z modelom dodaného
`caller_id`, roly či tenanta. Vrátené ID dokumentu alebo identifikátor pracovného postupu označuje
stav, ale neudeľuje k nemu prístup.

Pri vzdialených nasadeniach HTTP dodržiavajte [špecifikáciu autorizácie][auth]
a požiadavky na prenos vrátane overovania hlavičky Origin, vhodnej
autentifikácie, obmedzení frekvencie požiadaviek a limitov veľkosti požiadaviek. Poverenia
obmedzte na určeného vydavateľa a cieľovú skupinu. Nepreposielajte token
z nadradeného systému ako univerzálne poverenie.

### Hranice vstupov, výstupov a funkcií

Opíšte vstupy pomocou JSON Schema a pri vykonávaní presadzujte rovnaké obmedzenia.
Používajte úzko zamerané operácie, napríklad `search_documents(category, limit)` namiesto
univerzálneho nástroja na vykonávanie SQL. Hodnoty databázy odovzdávajte pomocou zástupných symbolov;
SQL nezostavujte spájaním argumentov a nespoliehajte sa na filtrovanie kľúčových slov.

Vráťte iba polia, ktoré volajúci potrebuje. Ak nástroj deklaruje `outputSchema`,
jeho `structuredContent` údaje musia byť v súlade so schémou. S popismi nástrojov, anotáciami,
textom zdrojov a obsahom z nadväzujúcich systémov zaobchádzajte ako s údajmi, nie s pokynmi či oprávneniami.

Nepridávajte nové závislosti od zastaraných funkcií Roots, Sampling, Logging ani Dynamic
Client Registration. Register [zastaraných funkcií][deprecated] vysvetľuje
možnosti migrácie a obdobie kompatibility.

## Príklady praktickej implementácie

### Spustenie vyhľadávania dokumentov

Požiadavky: **Python 3.13**, vrátane `sqlite3`, a prístup na internet na
inštaláciu pripnutých závislostí. V koreňovom adresári úložiska vytvorte virtuálne
prostredie a aktivujte ho:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

V systéme macOS alebo Linux použite `python3 -m venv .venv` a namiesto toho
`source .venv/bin/activate` . Potom spustite nasledujúce príkazy z koreňového
adresára úložiska. Premenná prostredia nastaví nebúferovaný štandardný vstup a výstup Pythonu pre
klienta a jeho serverový podproces:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

V systéme macOS alebo Linux nastavte namiesto toho `export PYTHONUNBUFFERED=1` a v cestách použite lomky
dopredu.

Klient spúšťa a ukončuje vlastný server stdio. Výstup JSON na štandardnom výstupe obsahuje dva návody a jednu
referenciu:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Testovací príkaz sa končí reťazcom `Ran 7 tests` a `OK`. Ak chcete skontrolovať jednu hranicu,
otvorte `test_practices.py` a vyhľadajte
`test_workflow_does_not_report_partial_success`: neúspešné povinné vyhľadávanie musí
zlyhať v celom pracovnom postupe namiesto vrátenia neúplného zoznamu odporúčanej literatúry.

Ak `python` sa nenájde, nainštalujte Python 3.13 a znova otvorte terminál. Ak sa zobrazí
`No module named 'mcp'` , aktivujte to isté virtuálne prostredie, ktoré ste použili
pri inštalácii, a znova spustite príkaz `pip install` . Ak `server/discover`
vyprší časový limit, skontrolujte, či je `PYTHONUNBUFFERED` nastavená v termináli, v ktorom spúšťate
klienta. V systéme Windows môže časový limit nastať aj pri tomto nastavení. Ak problém s časovým limitom
pretrváva, znova spustite príkaz a skontrolujte jeho chybu. Počas skúmania problému môžete pokračovať v
[doplnkovom cvičení o spoľahlivosti](./reliability-sidecars/README.md)
. Ak test zlyhá, overte, že sa spúšťa z koreňového adresára úložiska
s pripnutými závislosťami; čiastočný výsledok nepovažujte za úspech.

Otvorte úplné zdrojové súbory namiesto toho, aby ste SDK skladali z útržkov:

- [Server a operácie s databázou](../../../08-BestPractices/samples/python/server.py)
- [Klient SDK a ohraničený pracovný postup](../../../08-BestPractices/samples/python/client.py)
- [Testy aplikácie, SDK a prenosu](../../../08-BestPractices/samples/python/test_practices.py)
- [Pripnutá závislosť](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Ide o lokálne cvičenie stdio s pevnou ukážkovou identitou a
> dočasnou databázou. Nie je to vzdialená služba s autentifikáciou a podporou viacerých používateľov.
> Filter vlastníka ukazuje, kde dôveryhodná identita obmedzuje dotaz;
> neimplementuje autentifikáciu ani obmedzovanie frekvencie požiadaviek v produkcii.

### Zamerajte sa na konkrétny nástroj

`search_documents` prijíma kategóriu a limit. Jeho typové anotácie Pythonu
a obmedzenia Pydantic vytvárajú vstupnú schému SDK: kategória je
výčet a limit je striktne celé číslo od 1 do 20. Model nemôže vybrať
cestu k databáze ani volajúceho prostredníctvom deklarovaných argumentov nástroja.

Obslužný kód deleguje na `query_documents`, ktorý nezávisle kontroluje svoje
vstupy aplikácie. Vďaka tomu možno priame volania testovať bez spustenia servera
MCP. Databázu otvára iba na čítanie a vyberá výslovne určené
stĺpce v deterministickom poradí s naviazaným limitom:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Toto je úryvok zo súboru `query_documents`, nie samostatný program.
Pokyny k naviazaniu parametrov v [SQLite][sqlite] nájdete v dokumentácii k príslušnému API.
V nasadenej službe získajte `caller_id` z overeného kontextu požiadavky a
použite databázový účet s minimálnymi potrebnými oprávneniami.

### Jasne definujte zmluvy pre výsledky a chyby

`SearchResult` definuje `matches` a `returned_count`. SDK generuje svoju
výstupnú schému a okrem štruktúrovaného obsahu vytvára aj blok textového obsahu
vo formáte JSON. `returned_count` je dĺžka tejto ohraničenej stránky, nie odhad počtu
všetkých zhôd.

Prázdny výsledok znamená úspešný dotaz bez zodpovedajúcich záznamov. Zlyhanie databázy
nie je prázdny výsledok: obslužný kód zaznamená výnimku v `stderr`
a vyvolá chybu SDK `ToolError` s kontrolovaným a užitočným chybovým hlásením. Klientovi
nevracia cesty k databáze ani text výnimky.

Zmluva o chybách [nástrojov][tools] rozlišuje chyby protokolu (požiadavku
nemožno spracovať ako správu MCP) od chýb nástroja (požadovaná
operácia zlyhala):

| Zlyhanie | Očakávané spracovanie |
| --- | --- |
| Nesprávny formát JSON-RPC alebo neznáma metóda | Chyba protokolu; skontrolujte jej kód. |
| Nepodporovaná verzia protokolu | Vyberte verziu podporovanú oboma stranami alebo činnosť ukončite. |
| Zlyhanie pri overovaní alebo vykonávaní nástroja | Výsledok nástroja s `isError: true`. |
| Neznámy zdroj | Neplatné parametre (`-32602`), nie staršie `-32002`. |
| Odpojenie po odoslaní zápisu | Výsledok je neznámy; najprv ho zosúlaďte. |

Nepodporovaná verzia vedie k výsledku `UnsupportedProtocolVersionError` (`-32022`).
Chybový výsledok nástroja nikdy nepovažujte za úspešný výstup operácie.

Klient kontroluje `is_error` a overuje `structured_content` podľa
`SearchResult` pred použitím. Úspech nástroja nevyvodzujte iba z kódu HTTP 200.

## Osvedčené postupy testovania

### Testy aplikácie

Vzorové testy `QueryTests` overujú výsledky obmedzené podľa vlastníka, deterministické poradie,
limity, platnú prázdnu stránku, neplatné vstupy, hodnoty s úvodzovkami a správanie pri chýbajúcej databáze.
Dočasné prípravky izolujú testy a po každom spustení sa odstránia.
Nepotrebujú cloudový účet ani LLM.

Externú službu nahraďte testovacou náhradou iba vtedy, keď ju potrebujete izolovať.
Napríklad fiktívny klient MCP môže otestovať spracovanie chýb v pracovnom postupe, ale
nedokáže preukázať, že fungujú skutočné správy, zisťovanie, schémy alebo prenosový mechanizmus.

### Testy SDK a prenosu

`ProtocolTests` spúšťajú skutočný serverový proces a používajú nainštalovaného klienta MCP
Odosielajú `server/discover`, kontrolujú ponúkanú revíziu a používajú
odpoveď pred výpisom a volaním nástrojov. Je to dôležité, pretože testované SDK
môže naplniť svoju vyrovnávaciu pamäť zisťovania z `Client(..., mode="2026-07-28")` bez toho, aby sa
opýtalo servera. Samotné nastavenie verzie nedokazuje, že ju server podporuje.

Test SDK kontroluje schému nástroja, štruktúrované výsledky aj textové výsledky JSON a
neplatné volania. Samostatný test surového stdio kontroluje samotné správy
vrátane metadát požiadaviek, `resultType`, pokynov pre vyrovnávaciu pamäť, identity servera a
chyby pri nepodporovanej verzii. Vďaka tomu možno odhaliť rozdiely, ktoré SDK skryje.

Test podprocesu spustí zdokumentovaný príkaz klienta a analyzuje jeho výstup.
Test zlyhania pracovného postupu overuje, že zlyhané povinné vyhľadávanie sa nezmení na
úspešný čiastočný zoznam na čítanie.

Ide o cielené regresné testy, **nie o úplnú súpravu testov zhody s MCP**.
Netestujú hlavičky HTTP, kontroly Origin, OAuth, odbery, MRTR,
úlohy ani produkčné zaťaženie. Pred tvrdením, že podporujete funkcie a nasadenie, ktoré používate, doplňte testy
pre ne.

### Automatizácia testovania

Spúšťajte zdokumentované `unittest` príkazy v CI s nainštalovanou pripnutou závislosťou
Nulové návratové kódy považujte za podmienku úspešnosti úlohy a uchovávajte verziu runtime,
verzie závislostí, príkazy a výstupy ako dôkazy.

Oddeľujte tri druhy dôkazov:

1. Testy aplikácie overujú obchodné správanie a spracovanie zlyhaní.
2. Testy protokolu overujú správanie testovaného prenosu a funkcií.
3. Testy nasadenia overujú správanie s vaším proxy serverom, poskytovateľom identity,
   databázou, limitmi zdrojov a konfiguráciou monitorovateľnosti.

Komplexný test od začiatku do konca riadený modelom poskytuje ďalšie dôkazy o výbere nástrojov,
schvaľovaní a prezentácii výsledkov. Nenahrádza opakovateľné
testy protokolu.
Používajte fiktívne testovacie dáta a testovacie identity s minimálnymi oprávneniami, nie
pevne zakódovaný token bearer.

## Vzory návrhu pracovných postupov MCP

### Reťazenie a skladanie

Použite [klienta `reading_list`](../../../08-BestPractices/samples/python/client.py) ako malý príklad
skladania. Vykoná dve nezávislé vyhľadávania, overí oba
výsledky a potom vytvorí jeden výstup usporiadaný podľa kategórie. Pracovný postup má
10-sekundový limit a vytvorí presne dve podradené úlohy.

Opakovanie idempotentného vytvorenia požiadavky by napríklad nemalo vytvoriť druhú
požiadavku. Vyhľadávanie iba na čítanie je jednoduchšie, no aj tak potrebuje časový limit a
spracovanie chýb.

Pri reťazci spracovania dokumentov výslovne určite každý prechod:

| Fáza | Zmluva, ktorú treba overiť pred nasledujúcou fázou |
| --- | --- |
| Načítanie | Autorizované ID dokumentu, obmedzený počet bajtov a podporovaný typ média. |
| Extrahovanie | Text a stav extrahovania; žiadne zhrnutie, ak extrahovanie zlyhalo. |
| Klasifikácia | Hodnota z dokumentovanej množiny kategórií s údajmi o pôvode. |
| Zhrnutie | Zhrnutie prepojené s ID zdroja a verziou obsahu. |

Odovzdávajte iba potrebné polia, nie celý výsledok predchádzajúceho nástroja. Ak je to potrebné, uchovávajte
stav medzi volaniami pod výslovným identifikátorom a autorizujte každé použitie
tohto identifikátora. Nespoliehajte sa na to, že pripojenie si pamätá predchádzajúce volanie.

### Dispečer a paralelné spracovanie

Ak dispečer vyberá medzi extraktormi, použite zoznam povolených mapovaní formátu na obslužný program.
Nepodporované formáty odmietnite namiesto dynamického importovania kódu alebo
vytvárania názvu nástroja z ľubovoľného vstupu. Opätovne skontrolujte oprávnenia v
cieľovom mieste; smerovanie neprenáša oprávnenia.

Paralelizujte iba nezávislé úlohy. Ukážka `TaskGroup` zruší súrodeneckú
úlohu, keď povinná vetva zlyhá, a neoznámi úspech, kým sa nedokončia obe
vetvy. Pri rozvetvení podľa veľkosti vstupu použite obmedzený front a počet pracovníkov
namiesto vytvárania jednej úlohy na každý dokument. Určite, či sú čiastočné výsledky
povolené, a reprezentujte ich výslovne.

### Obnova po chybách a bezpečné opakovanie

Závislosť iba na čítanie opakujte len pri dokumentovaných prechodných zlyhaniach, s
obmedzeným počtom pokusov, celkovým časovým limitom, exponenciálnym čakaním, náhodným rozptylom a prípadnými
`Retry-After` pokynmi. Neopakujte kontroly ani zlyhania oprávnení.
Zdroj a aktuálnosť schváleného náhradného riešenia označte namiesto tichej
náhrady údajmi s odlišným významom.

Pri zápisoch časový limit alebo zrušenie nedokazuje, že sa akcia ne
vykonala. Zachovajte rovnaký stabilný kľúč operácie, naviažte ho na volajúceho, verziu nástroja
a vstupy určujúce účinok a pred ďalším pokusom zosúlaďte autoritatívny stav.
Ani pokračovania MRTR nezabezpečujú idempotentnosť vedľajších účinkov.
Chráňte integritu pokračovania a vynucujte jednorazové použitie na strane servera alebo
deduplikáciu, keď to aplikácia vyžaduje.

## Súvisiaca lekcia o návrhu nástrojov

[Navrhujte nástroje, ktoré si model dokáže vybrať a ktorým klient môže dôverovať](./tool-design/README.md)
podrobnejšie rozoberá štruktúrované výsledky, obmedzenia JSON Schema 2020-12, porušenia výstupnej schémy,
pravidlá názvov nástrojov, stabilné `tools/list` poradie a pripnutie skontrolovaných
definícií, aby sa zmenený opis pred použitím odmietol. Testy sa spúšťajú
offline s klientom v tom istom procese:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Súvisiaca lekcia o spoľahlivosti

[Bezpečné opakovanie volaní nástrojov MCP: vzor bočného modulu spoľahlivosti][sidecar] obsahuje
šesť deterministických testov vstrekovania zlyhaní, ktoré pokrývajú stratené odpovede, obnovu
po reštarte, zmenené vstupy, neisté tvrdenia a súbežné prijímanie.

V koreňovom adresári repozitára spustite:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Tieto pomocné nástroje používajú iba Python a SQLite. Sú to **bežný aplikačný
kód, nie koncové body prenosu MCP**. Úspešné testy dokazujú správnosť algoritmu
obnovy, nie súlad s protokolom. Navrhovaná definícia nástroja v súvisiacej lekcii
ilustruje zmluvu adaptéra; pomocný nástroj ju neregistruje ani neoveruje.

Kontrolný bod operácie je dôkazom toho, čo zaznamenala vaša aplikácia.
Autoritatívne spätné načítanie z cieľového systému potvrdzuje externý účinok.
Ak tento dôkaz chýba alebo si protirečí, zastavte sa namiesto hádania, či je
opakovanie bezpečné.

## Optimalizácia výkonu

### Ukladanie do vyrovnávacej pamäte a obmedzenia zdrojov

Pred ukladaním do vyrovnávacej pamäte vykonajte merania. Ukážka dokumentu vracia najviac 20 malých záznamov,
neudržiava vyrovnávaciu pamäť výsledkov a používa časový limit čakania na zámok SQLite. Tento
časový limit **nie je** všeobecným časovým limitom vykonávania dotazu. Časový limit pracovného postupu klienta
obmedzuje jeho čakanie; zrušenie nezaručuje, že sa blokujúca práca s databázou
okamžite zastavila.

Pri produkčnej vyrovnávacej pamäti výsledkov zahrňte do kľúča vyrovnávacej pamäte rozsah autorizácie, normalizované
argumenty, verziu schémy a príslušnú verziu údajov.
Opätovne autorizujte prístup k vyrovnávacej pamäti, používajte obmedzené uchovávanie a zneplatnite ju po zmenách.
Nikdy nepoužívajte výsledok z vyrovnávacej pamäte jedného nájomníka pre iného nájomníka.

Nápovedy protokolu týkajúce sa vyrovnávacej pamäte predstavujú inú zmluvu. Rešpektujte `ttlMs` a
`cacheScope` pri zisťovaní, zoznamoch a zdrojoch; automaticky tým nepovolíte
ukladanie ľubovoľných výsledkov nástrojov do vyrovnávacej pamäte. Zoznamy nástrojov vracajte v deterministickom poradí.

Obmedzte súbežnosť, dĺžku frontu, veľkosť dátových častí, fondy pripojení a časové limity nadväzujúcich systémov.
Používajte atómový obmedzovač frekvencie na vhodnej hranici nasadenia;
počítadlo lokálne pre proces nie je zdieľanou kvótou medzi viacerými replikami.

### Monitorovateľnosť a záťažové testy

Štandardný vstup/výstup ponechajte `stdout` výhradne pre správy MCP. Diagnostiku posielajte do `stderr`
a na štruktúrované trasovanie používajte OpenTelemetry. Nezaznamenávajte tokeny, obsah dokumentov
ani nespracované identifikátory používateľov. Používajte štítky s obmedzenou kardinalitou, napríklad názov nástroja
a výsledok, namiesto ID požiadaviek ako štítkov metrík.

Zaznamenávajte rozdelenia latencií (napríklad p50, p95 a p99), priepustnosť, chybovosť
a čas vo fronte, pamäť, CPU a vyťaženie nadväzujúcich systémov. Rozlišujte chyby aplikácie
od zlyhaní prenosu. Prahové hodnoty prijatia stanovte na základe uvedenej
záťaže a cieľa úrovne služieb, nie nevysvetleného priemeru.

Testujte zaťažením skutočný prenos pomocou platných požiadaviek MCP a realistických testovacích dát.
Zahrňte zahriatie, nábehovú fázu, ustálené zaťaženie a obdobie obnovy. Overte, že
výsledky zostávajú správne pri súbežnosti, obmedzovaní frekvencie a vstrekovaných zlyhaniach.
Všeobecný test HTTP voči vlastnej `/execute` route nedokazuje interoperabilitu MCP
ani kapacitu.

## Implementácie SDK s odkazmi na zdrojový kód

Pri porovnávaní registrácie SDK a nastavenia prenosu v rôznych jazykoch použite úplné projekty v [module 04](../04-PracticalImplementation/README.md)
:

- [Server v jazyku Python](../../../04-PracticalImplementation/samples/python/server.py)
  a [klient](../../../04-PracticalImplementation/samples/python/client.py).
- [Server v jazyku TypeScript](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [Server v jazyku JavaScript](../../../04-PracticalImplementation/samples/javascript/index.js).
- [Aplikácia v jazyku C# nástroj](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  a [hostiteľ](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Aplikácia v jazyku Java](../04-PracticalImplementation/samples/java/containerapp/README.md).

Tieto projekty majú vlastné závislosti a požiadavky na overenie.
Testy v module 08 tieto projekty nevytvárajú ani necertifikujú. Pred spustením skontrolujte súbor
README každého projektu, kde nájdete cieľovú revíziu a pokyny na nastavenie.

Miestny príklad v Pythone používa rovnaké skutočné rozhrania `MCPServer`, `@server.tool()`,
`Client`a `StdioServerParameters` ako projekt v Pythone. Ne
zavádza náhradné `ITool` rozhranie, vymyslené triedy odpovedí nástrojov ani
vlastné koncové body REST vydávané za rozhrania API SDK MCP.

## Precvičte si

Najprv pomocou existujúcich testov odpovedzte na tieto otázky:

1. Čo sa stane, keď zlyhá ktorékoľvek povinné vyhľadávanie?
2. Prečo úspešný miestny test nedokazuje, že vzdialený používateľ má oprávnenie?
3. Ak sa odpoveď na vytvorenie požiadavky stratí, je bezpečné vytvoriť požiadavku znova?

Kontrola odpovedí: pracovný postup zlyhá; ukážka používa pevnú demonštračnú
identitu namiesto vzdialeného overovania; výsledok zápisu nie je známy,
preto ho pred opakovaním zosúlaďte.

V rámci voliteľného rozšírenia upravte pracovný postup s dokumentmi tak, aby prijímal TXT, PDF
a DOCX prostredníctvom výslovne
autorizovaných odkazov na dokumenty. Najprv implementujte jeden formát a potom pridajte:

1. Schému s obmedzenými vstupmi, dokumentovanými výstupmi a chybami pre nepodporované formáty.
2. Jednotkové testy extrahovania a klasifikácie s fiktívnymi testovacími dátami.
3. Integračný test SDK, ktorý overuje skutočné zisťovanie a štruktúrované výsledky.
4. Test zlyhania, ktorý zabráni zhrnutiu po zlyhaní extrahovania.
5. Obmedzenú paralelnú dávku s výslovnými pravidlami pre čiastočné zlyhania.
6. Samostatný návrh idempotentnosti a zosúladenia pred pridaním akéhokoľvek zápisu.

Zaznamenajte presné príkazy a pozorované výsledky. Rozlišujte, čo ste otestovali, od
toho, čo ste netestovali. Miestne testovacie dáta nedokazujú produkčné
overovanie, výkon ani nasadenie v cloude.

## Zhrnutie

Cielené nástroje s obmedzeným rozsahom a výslovné chyby uľahčujú testovanie pracovných postupov.
Testujte správanie aplikácie, skutočné správy MCP a riadenie nasadenia
samostatne. Pri neistom zápise pred opakovaním skontrolujte cieľový systém.

## Ďalšie zdroje

- [Špecifikácia `2026-07-28` MCP][spec]
- [Verziovanie a kompatibilita][versioning]
- [Nástroje, schémy, výsledky a chyby][tools]
- [Prenosné HTTP][http]
- [Požiadavky s viacerými kolami][mrtr]
- [Rozšírenie Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Zastarané funkcie][deprecated]
- [SDK pre Python](https://github.com/modelcontextprotocol/python-sdk)
- [Komunita vývojárov Microsoft Foundry](https://aka.ms/foundrydevs)

## Čo ďalej

Predchádzajúce: [Praktická implementácia](../04-PracticalImplementation/README.md).
Voliteľné: [Bezpečné opakovanie a bočné moduly spoľahlivosti][sidecar] podrobnejšie skúma prípad
neistého zápisu a vracia sa k tejto lekcii.
Nasledujúce: [Prípadové štúdie](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->