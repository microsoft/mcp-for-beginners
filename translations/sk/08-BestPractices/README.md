# Osvedčené postupy pri vývoji MCP

[![Video lekcia o osvedčených postupoch pri vývoji MCP](../../../translated_images/sk/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Video je doplnkové. Aktuálne usmernenia a spustiteľné príklady
pre aktuálny protokol nájdete nižšie.

## Prehľad

Vytvárajte spoľahlivé nástroje Model Context Protocol (MCP) kontrolou troch vecí:
správ medzi klientom a serverom, správania vašej aplikácie a
externých služieb, ktoré volá. Úspešný jednotkový test sám osebe nedokazuje, že
klient a server dokážu komunikovať ani že nasadenie je pripravené na produkciu.

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Obsahuje lokálny server MCP a klienta v jazyku Python, ako aj voliteľné cvičenie
spoľahlivosti SQLite. Príklady používajú fiktívne údaje a nevyžadujú cloudový
účet ani kľúč API modelu.

**Úroveň:** Stredne pokročilá. **Čas:** 20–40 minút bez času na nastavenie a sťahovanie.

## Skôr než začnete

Dokončite lekciu [Praktická implementácia](../04-PracticalImplementation/README.md)
alebo ekvivalentné cvičenie s prvým serverom a klientom MCP. Mali by ste poznať
funkcie v jazyku Python, objekty JSON, nástroje príkazového riadka a pojmy MCP
*klient*, *server*, a *nástroj*. Nemusíte mať skúsenosti s produkčným nasadením.

Začnite vyhľadávaním dokumentov nižšie a pomocou testov prepojte jednotlivé
postupy s pozorovateľnými výsledkami. Po overení vedomostí si vyberte
voliteľnú lekciu o spoľahlivosti alebo pokračujte prípadovými štúdiami.

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Navrhovať cielené nástroje s obmedzenými vstupmi a štruktúrovanými výstupmi.
- Rozlišovať chyby protokolu od zlyhaní pri vykonávaní nástrojov.
- Kombinovať nástroje bez zatajovania zlyhaní a opakovania zápisov s neistým výsledkom.
- Samostatne testovať správanie aplikácie, komunikáciu medzi klientom a serverom a nespracované správy
  .
- Plánovať riadenie prístupu, monitorovanie, ukladanie do vyrovnávacej pamäte a testy výkonu bez
  toho, aby ste si cvičenie zamieňali s produkčným nasadením.

## Základné princípy MCP

MCP používa JSON-RPC 2.0 (požiadavky určujú metódu a obsahujú ID na priradenie
odpovede), nejde o štandardizovanú kolekciu trás REST, ako napríklad
`GET /tools` alebo `POST /mcp/execute`. Pri Streamable HTTP posielajte metódy JSON-RPC
na koncový bod MCP POST servera. Pri stdio si so serverovým procesom vymieňajte správy
oddelené znakom nového riadka prostredníctvom jeho štandardných vstupných a výstupných prúdov.

Súprava SDK (súprava na vývoj softvéru) poskytuje kód na implementáciu klienta alebo
servera. Schéma opisuje tvar a obmedzenia vstupu alebo výstupu.
Autorizácia určuje, či môže identifikovaný volajúci vykonať danú akciu.
Operácia je *idempotentná* vtedy, keď jej opakovanie nezopakuje jej účinok.

### Začnite zisťovaním a volaním nástroja

Lokálny príklad v ďalšej časti tejto lekcie postupuje takto:

1. Klient sa servera opýta, ktoré verzie protokolu a schopnosti
   ponúka. Tento krok sa nazýva *zisťovanie* a používa `server/discover`.
2. Klient overí, či server ponúka `2026-07-28` a zavolá
   `search_documents`. Testy tiež kontrolujú dostupné nástroje.
3. Server vráti výsledok; klient skontroluje, či nástroj nevrátil chybu, a
   pred použitím výsledok overí.

Každá požiadavka obsahuje verziu protokolu, identitu klienta a jeho
schopnosti v objekte metadát s názvom `_meta`. Tieto metadáta nie sú dôkazom
identity: chránené operácie stále vyžadujú autentifikáciu a autorizáciu.
V tejto revízii sa požiadavky nespoliehajú na nadviazanie spojenia MCP ani na reláciu protokolu.

Pri Streamable HTTP posielajte hlavičky `MCP-Protocol-Version` a `Mcp-Method` .
Posielajte tiež `Mcp-Name` pre `tools/call`, `resources/read`a `prompts/get`.
Hodnota každej hlavičky sa musí zhodovať so zodpovedajúcim poľom v tele požiadavky.
Lokálne cvičenie používa stdio, preto tieto hlavičky HTTP netestuje.

### Funkcie, ktoré treba skontrolovať podľa potreby

Ukážka používa iba malú podmnožinu MCP. Ak vaša aplikácia pridá ďalšie
funkcie, testujte ich samostatne:

| Ak vaša aplikácia potrebuje... | Skontrolujte toto správanie |
| --- | --- |
| Výsledky alebo opakovane použiteľné odpovede | `resultType` je `"complete"` alebo `"input_required"`, prípadne `"task"` , keď bola dohodnutá rozšírená funkcia Tasks. Neznámu hodnotu odmietnite. Zisťovanie, zoznamy a čítanie zdrojov obsahujú pokyny pre vyrovnávaciu pamäť: `ttlMs` opisuje, ako dlho možno odpoveď opakovane použiť, a `cacheScope` opisuje, kde ju možno opakovane použiť. |
| Oznámenia o zmenách | Vyjadrite súhlas pomocou `subscriptions/listen`. Oznámenie o zmene je oddelené od aktualizácií priebehu jednotlivej požiadavky. |
| Viac než jedna výmena na dokončenie požiadavky | Požiadavka s viacerými výmenami (MRTR) pokračuje s rovnakým `requestState` a novým ID JSON-RPC. Pred dôverovaním tomuto stavu server overí jeho integritu, volajúceho, pôvodnú požiadavku a čas vypršania. |
| Dlho trvajúca práca | Použite voliteľné rozšírenie Tasks namiesto experimentálneho rozhrania Tasks API z `2025-11-25`. ID úlohy nezabraňuje duplicitným zápisom. |

Použite súpravu SDK implementujúcu zvolenú revíziu a potom otestujte správy odosielané
cez skutočný prenos. Úspešný import ani samotné nastavenie verzie
nepotvrdzujú kompatibilitu. Podpora starších klientov je samostatné
rozhodnutie, ktoré si vyžaduje vlastné testy. Podrobnosti nájdete v častiach [pravidlá verzovania][versioning],
[väzba na prenos][http]a [zoznam zmien][changelog] .

## Oficiálne osvedčené postupy MCP

### Kontrola používateľom a autorizácia

Špecifikácia [nástrojov][tools] odporúča zapojenie človeka do procesu, viditeľnú aktivitu nástrojov
a výzvy na potvrdenie, najmä pri citlivých operáciách. Nevyžaduje
však **jedno konkrétne používateľské rozhranie ani nové potvrdzovacie** dialógové okno pred každým volaním nástroja. Zvoľte politiku schvaľovania aplikácie, ktorá
zohľadňuje riziko operácie; nikdy nepoužívajte schválenie ako náhradu za
autorizáciu na serveri.
Overujte identitu a oprávnenia pri každej chránenej požiadavke. Identitu

odvodzujte z dôveryhodného kontextu prenosu alebo servera, nie z hodnoty
dodanej modelom
`caller_id`, roly ani nájomníka. Vrátené ID dokumentu alebo identifikátor pracovného postupu označuje
stav; neposkytuje k nemu prístup.

Pri vzdialených nasadeniach HTTP dodržiavajte [špecifikáciu autorizácie][auth]
a požiadavky na prenos vrátane overovania Origin, vhodnej
autentifikácie, limitov rýchlosti a obmedzenia veľkosti požiadaviek. Poverenia
obmedzte na zamýšľaného vydavateľa a príjemcu. Nepoužívajte token
z nadradenej služby ako univerzálne poverenie.

### Hranice vstupov, výstupov a funkcií

Opíšte vstupy pomocou JSON Schema a pri vykonávaní vynucujte rovnaké obmedzenia.
Používajte úzko zamerané operácie, napríklad `search_documents(category, limit)` namiesto
univerzálneho nástroja na vykonávanie SQL. Hodnoty databázy odovzdávajte pomocou zástupných symbolov;
SQL nevytvárajte spájaním argumentov ani sa nespoliehajte na filtrovanie kľúčových slov.

Vracajte iba polia, ktoré volajúci potrebuje. Ak nástroj deklaruje `outputSchema`,
jeho `structuredContent` musí byť v súlade. S popismi nástrojov, anotáciami,
textom zdrojov a obsahom z nadväzujúcich systémov zaobchádzajte ako s údajmi, nie ako s pokynmi alebo autoritou.

Nepridávajte nové závislosti od zastaraných funkcií Roots, Sampling, Logging ani Dynamic
Client Registration. Register [zastaraných funkcií][deprecated] vysvetľuje
možnosti migrácie a obdobie kompatibility.

## Príklady praktickej implementácie

### Spustenie vyhľadávania dokumentov

Požiadavky: **Python 3.13**, vrátane `sqlite3`, a prístup na internet na
inštaláciu pripnutých závislostí. V koreňovom adresári repozitára vytvorte virtuálne
prostredie a aktivujte ho:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

V systéme macOS alebo Linux použite `python3 -m venv .venv` a
`source .venv/bin/activate` namiesto toho. Nasledujúce príkazy spustite z koreňového adresára
repozitára. Premenná prostredia nastaví štandardné prúdy Pythonu na režim bez vyrovnávacej pamäte pre
klienta aj jeho podproces servera:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

V systéme macOS alebo Linux nastavte `export PYTHONUNBUFFERED=1` namiesto toho a v cestách používajte lomky
.

Klient spustí a zastaví vlastný server stdio. Výstup JSON obsahuje dve príručky a jeden
referenčný dokument:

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

Príkaz testu sa končí textom `Ran 7 tests` a `OK`. Ak chcete skontrolovať jednu hranicu,
otvorte `test_practices.py` a vyhľadajte
`test_workflow_does_not_report_partial_success`: zlyhanie povinného vyhľadávania musí
ukončiť pracovný postup chybou, nie vrátiť neúplný zoznam na čítanie.

Ak sa nenájde `python` , nainštalujte Python 3.13 a znova otvorte terminál. Ak sa zobrazí
`No module named 'mcp'` , aktivujte to isté virtuálne prostredie, ktoré ste použili
pri inštalácii, a znova spustite príkaz `pip install` . Ak vyprší časový limit príkazu `server/discover`
, skontrolujte, či je v termináli, v ktorom beží `PYTHONUNBUFFERED` klient, nastavená premenná
. V systéme Windows môže napriek tomuto nastaveniu časový limit stále vypršať. Ak problém pretrváva,
znova spustite príkaz a skontrolujte jeho chybu. Počas vyšetrovania môžete pokračovať pomocou
[sprievodného cvičenia o spoľahlivosti](./reliability-sidecars/README.md)
. Ak test zlyhá, overte, či sa spúšťa z koreňového adresára repozitára
s pripnutými závislosťami; čiastočný výsledok nepovažujte za úspech.

Otvorte úplné zdrojové súbory namiesto skladania súpravy SDK z úryvkov:

- [Operácie servera a databázy](../../../08-BestPractices/samples/python/server.py)
- [Klient SDK a ohraničený pracovný postup](../../../08-BestPractices/samples/python/client.py)
- [Testy aplikácie, súpravy SDK a prenosu](../../../08-BestPractices/samples/python/test_practices.py)
- [Pripnutá závislosť](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Ide o lokálne cvičenie stdio s pevnou ukážkovou identitou a
> dočasnou databázou. Nejde o vzdialenú službu s autentifikáciou pre viacerých používateľov.
> Filter vlastníka ukazuje, kde dôveryhodná identita obmedzuje dotaz;
> neimplementuje však autentifikáciu ani produkčný limit rýchlosti.

### Udržujte nástroj zameraný

`search_documents` prijíma kategóriu a limit. Jeho anotácie typov v jazyku Python
a obmedzenia Pydantic vytvárajú vstupnú schému SDK: kategória je
výpočet a limit je celé číslo od 1 do 20 s prísnou kontrolou typu. Model nemôže vybrať
cestu k databáze ani volajúceho prostredníctvom deklarovaných argumentov nástroja.

Obslužná funkcia deleguje na `query_documents`, ktorá nezávisle kontroluje svoje
vstupy aplikácie. Vďaka tomu možno priame volania testovať bez spustenia servera
MCP. Databázu otvára v režime iba na čítanie a vyberá explicitné
stĺpce v deterministickom poradí s ohraničeným limitom:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Toto je úryvok zo súboru `query_documents`, nie samostatný program.
Pokyny k väzbe parametrov v [SQLite][sqlite] nájdete v dokumentácii k príslušnému API.
V nasadenej službe získajte hodnotu `caller_id` z overeného kontextu požiadavky a
používajte databázový účet s minimálnymi potrebnými oprávneniami.

### Jasne definujte zmluvy pre výsledky a chyby

`SearchResult` definuje `matches` a `returned_count`. Súprava SDK generuje svoju
výstupnú schému a okrem štruktúrovaného obsahu vytvára aj textový blok obsahu JSON.
je počet položiek na tejto ohraničenej stránke, nie odhad `returned_count` všetkých zhôd.
Prázdny výsledok znamená úspešný dotaz bez zodpovedajúcich záznamov. Chyba databázy

nie je prázdny výsledok: obslužná funkcia zaznamená výnimku do
a vyvolá chybu SDK `stderr`
so zrozumiteľnou a užitočnou správou. Klientovi `ToolError` nevracia cesty k databáze ani text výnimky.
Zmluva chýb nástrojov v

rozlišuje chyby protokolu [(požiadavku][tools] nemožno spracovať ako správu MCP) (od chýb nástrojov
(požadovaná) operácia zlyhala) (Chyba
Očakávané spracovanie):

| Chybné JSON-RPC alebo neznáma metóda | Chyba protokolu; skontrolujte jej kód. |
| --- | --- |
| Nepodporovaná verzia protokolu | Vyberte vzájomne podporovanú verziu alebo operáciu ukončite. |
| Chyba pri overení alebo vykonaní nástroja | Výsledok nástroja s |
| Neznámy zdroj | Neplatné parametre `isError: true`. |
| , nie staršie | Odpojenie po odoslaní zápisu (`-32602`)Výsledok je neznámy; najprv ho zosúlaďte. `-32002`. |
| Nepodporovaná verzia vyvolá | Výsledok nástroja s chybou nikdy nepovažujte za úspešný obchodný výstup. |

Klient kontroluje `UnsupportedProtocolVersionError` (`-32022`).
a overuje

voči `is_error` pred jeho použitím. Úspešnosť nástroja neodvodzujte iba z HTTP 200. `structured_content` Osvedčené postupy pri testovaní
`SearchResult` Testy aplikácie

## Testy aplikácie

### Testy aplikácie

overujú výsledky obmedzené podľa vlastníka, deterministické poradie, `QueryTests` limity, platnú prázdnu stránku, neplatný vstup, hodnoty s úvodzovkami a správanie pri chýbajúcej databáze.
Dočasné testovacie údaje izolujú testy a po každom spustení sa odstránia.
Nepotrebujú cloudový účet ani LLM.
Externú službu nahraďte testovacím dvojníkom iba vtedy, keď ju potrebujete izolovať.

Napríklad fiktívny klient MCP môže overiť spracovanie chýb v pracovnom postupe, ale
nemôže dokázať, že fungujú skutočné správy, zisťovanie, schémy alebo prenos.
Testy súpravy SDK a prenosu

### spustia skutočný serverový proces a použijú nainštalovaného klienta MCP.

`ProtocolTests` Odosielajú
, kontrolujú ponúkanú revíziu a používajú `server/discover`odpoveď pred vypísaním a volaním nástrojov. Je to dôležité, pretože testovaná súprava SDK
môže naplniť svoju vyrovnávaciu pamäť zisťovania z
bez toho, aby `Client(..., mode="2026-07-28")` sa opýtala servera. Samotné nastavenie verzie nedokazuje, že ju server podporuje.
Test SDK kontroluje schému nástroja, štruktúrované výsledky aj textové výsledky JSON a

neplatné volania. Samostatný nespracovaný test stdio kontroluje samotné správy
vrátane metadát požiadavky,
, pokynov pre vyrovnávaciu pamäť, identity servera a `resultType`chyby pri nepodporovanej verzii. Môže odhaliť rozdiely, ktoré súprava SDK skrýva.
.

Test podprocesu spustí zdokumentovaný príkaz klienta a spracuje jeho výstup.
Test zlyhania pracovného postupu overuje, či sa neúspešné povinné vyhľadanie nezmení na
úspešný čiastočný zoznam čítania.

Ide o cielené regresné testy, **nie o úplnú sadu testov zhody s MCP**.
Netestujú hlavičky HTTP, kontroly Origin, OAuth, odbery, MRTR,
úlohy ani zaťaženie v produkcii. Pred tvrdením, že dané funkcie podporujete, doplňte testy
pre funkcie a nasadenie, ktoré používate.

### Automatizácia testov

Spúšťajte zdokumentované `unittest` príkazy v CI s nainštalovanou pripnutou závislosťou.
Nechajte, aby nenulové návratové kódy zlyhali úlohu, a ako dôkaz uchovávajte verziu prostredia,
verzie závislostí, príkazy a výstupy.

Tri druhy dôkazov uchovávajte oddelene:

1. Testy aplikácie preukazujú obchodné správanie a spracovanie zlyhaní.
2. Testy protokolu preukazujú správanie testovaného prenosu a funkcií.
3. Testy nasadenia preukazujú správanie s vaším proxy serverom, poskytovateľom identity,
   databázou, limitmi zdrojov a konfiguráciou monitorovateľnosti.

Komplexný test riadený modelom poskytuje ďalšie dôkazy o výbere nástrojov,
schvaľovacom procese a prezentácii výsledkov. Nenahrádza opakovateľné
testy protokolu.
Používajte fiktívne testovacie údaje a testovacie identity s minimálnymi oprávneniami namiesto
napevno vloženého bearer tokenu.

## Vzory návrhu pracovných postupov MCP

### Reťazenie a skladanie

Použite [klienta `reading_list`](../../../08-BestPractices/samples/python/client.py) ako malý
príklad skladania. Vykoná dve nezávislé vyhľadávania, overí oba
výsledky a potom vytvorí jeden výstup usporiadaný podľa kategórií. Pracovný postup má
10-sekundový časový limit a vytvorí presne dve podradené úlohy.

Opakované pokusy o idempotentné vytvorenie požiadavky by napríklad nemali vytvoriť druhú
požiadavku. Vyhľadávanie iba na čítanie je jednoduchšie, ale aj tak potrebuje časový limit a spracovanie
chýb.

Pri reťazci spracovania dokumentov explicitne definujte každý prechod:

| Fáza | Zmluva, ktorú treba overiť pred ďalšou fázou |
| --- | --- |
| Načítanie | Autorizované ID dokumentu, obmedzený počet bajtov a podporovaný typ média. |
| Extrahovanie | Text a stav extrahovania; pri neúspešnom extrahovaní sa nevytvorí súhrn. |
| Klasifikácia | Hodnota z dokumentovanej množiny kategórií s uvedeným pôvodom. |
| Zhrnutie | Súhrn prepojený s ID zdroja a verziou jeho obsahu. |

Odovzdávajte iba potrebné polia, nie celý výsledok predchádzajúceho nástroja. V prípade potreby ukladajte
stav medzi volaniami pod explicitným identifikátorom a autorizujte každé jeho použitie.
Nespoliehajte sa na to, že si pripojenie pamätá predchádzajúce volanie.

### Dispečer a paralelné spracovanie

Ak dispečer vyberá medzi extraktormi, použite zoznam povolených mapovaní formátov na obslužné programy.
Nepodporované formáty odmietnite namiesto dynamického importovania kódu alebo
vytvárania názvu nástroja z ľubovoľného vstupu. Na cieľovom mieste znova overte oprávnenia;
smerovanie neprenáša oprávnenia.

Paralelizujte iba nezávislú prácu. Ukážka `TaskGroup` ruší súvisiace úlohy
pri zlyhaní povinnej vetvy a neoznámi úspech, kým sa nedokončia obe
vetvy. Pri rozvetvení podľa veľkosti vstupu použite obmedzený front a počet pracovných procesov
namiesto vytvárania jednej úlohy na dokument. Určite, či sú povolené čiastočné výsledky,
a explicitne ich označte.

### Obnova po chybách a bezpečné opakovanie

Závislosť určenú iba na čítanie opakujte iba pri zdokumentovaných prechodných zlyhaniach, s
obmedzeným počtom pokusov, celkovým časovým limitom, oneskorením, náhodnou odchýlkou a prípadnými
`Retry-After` pokynmi. Neopakujte pokusy po zlyhaní overenia alebo oprávnení.
Označte zdroj a aktuálnosť schváleného záložného riešenia namiesto tichého
nahradenia údajmi s odlišným významom.

Pri zápisoch timeout alebo zrušenie nedokazuje, že sa akcia
nepotvrdila. Zachovajte rovnaký stabilný kľúč operácie a naviažte ho na volajúceho, verziu nástroja
a vstupy určujúce účinok, potom pred ďalším pokusom zosúlaďte autoritatívny stav.
Ani pokračovania MRTR nezaručujú idempotentnosť vedľajších účinkov.
Chráňte integritu pokračovania a vynucujte jednorazové použitie na strane servera alebo
odstraňovanie duplikátov, ak to aplikácia vyžaduje.

## Doplnková lekcia o návrhu nástrojov

[Navrhujte nástroje, ktoré si model dokáže vybrať a ktorým môže klient dôverovať](./tool-design/README.md)
podrobnejšie rozoberá štruktúrované výsledky, obmedzenia JSON Schema 2020-12, porušenia schémy výstupu,
pravidlá pre názvy nástrojov, stabilné `tools/list` poradie a pripnutie skontrolovaných
definícií, aby sa zmenený opis pred použitím odmietol. Jej testy sa spúšťajú
offline s klientom v tom istom procese:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Doplnková lekcia o spoľahlivosti

[Bezpečné opakovanie pokusov nástrojov MCP: vzor vedľajšieho modulu pre spoľahlivosť][sidecar] obsahuje
šesť deterministických testov vstrekovania zlyhaní, ktoré pokrývajú stratené odpovede, obnovu po
reštarte, zmenené vstupy, neisté tvrdenia a súbežné prijímanie.

V koreňovom adresári úložiska spustite:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Tieto pomocné nástroje používajú iba Python a SQLite. Ide o **bežný aplikačný
kód, nie o koncové body protokolu MCP**. Úspešné testy preukazujú algoritmus
obnovy, nie zhodu s protokolom. Navrhovaná definícia nástroja v doplnkovom materiáli
znázorňuje zmluvu adaptéra; pomocný nástroj ju neregistruje ani neoveruje.

Kontrolný bod operácie je dôkazom toho, čo zaznamenala vaša aplikácia.
Autoritatívne opätovné načítanie zo cieľového systému potvrdzuje externý účinok.
Ak takéto dôkazy chýbajú alebo si odporujú, zastavte sa namiesto odhadovania, či je
bezpečné pokus zopakovať.

## Optimalizácia výkonu

### Ukladanie do vyrovnávacej pamäte a limity zdrojov

Pred zavedením ukladania do vyrovnávacej pamäte vykonajte merania. Ukážka dokumentov vráti najviac 20 malých záznamov,
neudržiava vyrovnávaciu pamäť výsledkov a používa časový limit čakania na zámok SQLite. Tento
časový limit **nie je** všeobecným časovým limitom vykonávania dotazu. Časový limit pracovného postupu klienta
obmedzuje dobu čakania; zrušenie nezaručuje, že sa blokujúca práca s databázou
okamžite zastavila.

V prípade vyrovnávacej pamäte výsledkov pre produkčné prostredie zahrňte do kľúča vyrovnávacej pamäte rozsah
oprávnení, normalizované argumenty, verziu schémy a príslušnú verziu údajov.
Pri prístupe k vyrovnávacej pamäti znova overte oprávnenia, obmedzte dobu uchovávania a po zmenách údaje zneplatnite.
Nikdy nepoužívajte výsledok z vyrovnávacej pamäte jedného nájomníka pre iného nájomníka.

Tipy protokolu pre vyrovnávaciu pamäť predstavujú inú zmluvu. Rešpektujte `ttlMs` a
`cacheScope` pri zisťovaní, zoznamoch a zdrojoch; automaticky tým nevzniká možnosť
ukladať do vyrovnávacej pamäte ľubovoľné výsledky nástrojov. Zoznamy nástrojov vracajte v deterministickom poradí.

Obmedzte súbežnosť, dĺžku frontu, veľkosť dátovej časti, fondy pripojení a časové limity
nadväzujúcich systémov. Na vhodnej hranici nasadenia používajte atómový obmedzovač rýchlosti;
počítadlo lokálne pre proces nezabezpečuje spoločnú kvótu naprieč viacerými replikami.

### Monitorovateľnosť a záťažové testy

Ponechajte stdio `stdout` výhradne na správy MCP. Diagnostiku posielajte do `stderr`
a na štruktúrované trasovanie používajte OpenTelemetry. Nezaznamenávajte tokeny, obsah dokumentov
ani nespracované identifikátory používateľov. Používajte štítky s obmedzenou kardinalitou, napríklad názov nástroja
a výsledok, nie ID požiadaviek ako štítky metrík.

Zaznamenávajte rozdelenia latencií (napríklad p50, p95 a p99), priepustnosť, chybovosť,
čas vo fronte, pamäť, CPU a vyťaženie nadväzujúcich systémov. Rozlišujte chyby aplikácie
od zlyhaní prenosu. Prahové hodnoty prijateľnosti určite podľa definovaného
zaťaženia a cieľa úrovne služby, nie podľa nevysvetleného priemeru.

Záťažovo testujte skutočný prenos pomocou platných požiadaviek MCP a realistických testovacích údajov.
Zahrňte zahrievanie, postupné zvyšovanie záťaže, ustálené zaťaženie a obdobie obnovy. Overte, či
výsledky zostávajú správne pri súbežnosti, obmedzovaní rýchlosti a simulovaných zlyhaniach.
Všeobecný test HTTP voči vlastnej `/execute` route nedokazuje interoperabilitu MCP
ani kapacitu.

## Implementácie SDK s odkazmi na zdrojový kód

Pri porovnávaní registrácie SDK a nastavenia prenosu v rôznych jazykoch použite úplné projekty v [Module 04](../04-PracticalImplementation/README.md)
:

- [Server Python](../../../04-PracticalImplementation/samples/python/server.py)
  a [klient](../../../04-PracticalImplementation/samples/python/client.py).
- [Server TypeScript](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [Server JavaScript](../../../04-PracticalImplementation/samples/javascript/index.js).
- [Aplikácia# C](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  a [hostiteľ](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java](../04-PracticalImplementation/samples/java/containerapp/README.md).

Tieto projekty majú vlastné závislosti a požiadavky na overenie.
Testy Module 08 tieto projekty nezostavujú ani necertifikujú. V súbore
README každého projektu si pred spustením overte cieľovú revíziu a postup nastavenia.

Lokálna ukážka v Pythone používa rovnaké skutočné rozhrania `MCPServer`, `@server.tool()`,
`Client`a `StdioServerParameters` ako projekt v Pythone. Nezavádza
náhradné `ITool` rozhranie, vymyslené triedy odpovedí nástrojov ani
vlastné koncové body REST, akoby išlo o rozhrania API SDK MCP.

## Precvičenie

Najprv pomocou existujúcich testov odpovedzte na tieto otázky:

1. Čo sa stane, keď zlyhá ktorékoľvek z povinných vyhľadávaní?
2. Prečo úspešný lokálny test nedokazuje, že vzdialený používateľ má oprávnenie?
3. Ak sa odpoveď na vytvorenie požiadavky stratí, je bezpečné vytvoriť požiadavku znova?

Kontrola odpovedí: pracovný postup zlyhá; ukážka používa pevnú demonštračnú
identitu namiesto vzdialeného overovania; výsledok zápisu nie je známy,
preto ho pred opakovaním pokusu treba zosúladiť.

Ako voliteľné rozšírenie upravte pracovný postup s dokumentmi tak, aby prijímal TXT, PDF
a DOCX prostredníctvom explicitných
autorizovaných odkazov na dokumenty. Najprv implementujte jeden formát a potom doplňte:

1. Schému s obmedzenými vstupmi, zdokumentovanými výstupmi a chybami pre nepodporované formáty.
2. Jednotkové testy extrahovania a klasifikácie s fiktívnymi testovacími údajmi.
3. Integračný test SDK, ktorý overuje skutočné zisťovanie a štruktúrované výsledky.
4. Test zlyhania, ktorý zabráni vytvoreniu súhrnu po zlyhaní extrahovania.
5. Obmedzenú paralelnú dávku s explicitnými pravidlami pre čiastočné zlyhania.
6. Samostatný návrh idempotentnosti a zosúladenia pred pridaním akéhokoľvek zápisu.

Zaznamenajte presné príkazy a pozorované výsledky. Rozlišujte medzi tým, čo ste otestovali, a
tým, čo ste netestovali. Lokálne testovacie údaje nedokazujú funkčnosť overovania
v produkcii, výkon ani nasadenie v cloude.

## Zhrnutie

Cielené nástroje s obmedzeným rozsahom a explicitné chyby uľahčujú testovanie pracovných postupov.
Správanie aplikácie, skutočné správy MCP a kontroly nasadenia testujte
oddelene. Pri neistom zápise pred opakovaním pokusu skontrolujte cieľový systém.

## Ďalšie referencie

- [Špecifikácia `2026-07-28` MCP][spec]
- [Správa verzií a kompatibilita][versioning]
- [Nástroje, schémy, výsledky a chyby][tools]
- [Streamable HTTP][http]
- [Požiadavky s viacerými kolami][mrtr]
- [Rozšírenie Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Zastarané funkcie][deprecated]
- [SDK pre Python](https://github.com/modelcontextprotocol/python-sdk)
- [Komunita vývojárov Microsoft Foundry](https://aka.ms/foundrydevs)

## Čo ďalej

Predchádzajúce: [Praktická implementácia](../04-PracticalImplementation/README.md).
Voliteľné: [Bezpečné opakovanie pokusov a vedľajšie moduly na zaistenie spoľahlivosti][sidecar] podrobnejšie rozoberá
prípad neistého zápisu a vracia sa k tejto lekcii.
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