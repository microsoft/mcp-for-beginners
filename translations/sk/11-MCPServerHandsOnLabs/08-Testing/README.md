# Testovanie a ladenie

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Adresár [testov](../../../../11-MCPServerHandsOnLabs/solution/tests) obsahuje spustiteľný zdrojový kód, nie pseudokód.
Vyhraďte si 45–90 minút bez času na prípravu. Dokončite
[vývoj nástrojov](../06-Tools/README.md) a
[offline prípravu](../solution/README.md#run-without-external-services).
Kontroly so živou databázou a poskytovateľom vyžadujú voliteľné služby z laboratórnych cvičení 04
a 07; offline postup môžete dokončiť aj bez nich.

## Ciele vzdelávania

- Implementovať jednotkové a integračné testovacie sady.
- Vybrať vhodné hranice testovania nástrojov/a databázy.
- Ladiť zlyhania protokolu, aplikácie, databázy a poskytovateľa.
- Overiť výkon pri realistickom zaťažení.
- Monitorovať výsledky pomocou užitočnej telemetrie.
- Automatizovať deterministické kontroly v CI.

## Spustenie offline testovacej sady

V `solution`, po nainštalovaní `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Testovací súbor | Čo sa overuje | Čo sa tým nepreukazuje |
| --- | --- | --- |
| `test_protocol.py` | Skutočný oficiálny klient/smerovanie servera, všetky nástroje, deterministické poradie zoznamu, MRTR, validácia, zamietnuté úložiská, chyby závislostí | Vykonávanie databázových zásad |
| `test_stdio.py` | Skutočný prenosový mechanizmus podprocesu JSON-RPC, zisťovanie, `resultType`, chyba verzie, chyba chýbajúceho prostriedku, MRTR, zaznamenávanie stderr bez oznámení protokolového zapisovania | Autorizácia HTTP alebo interoperabilita hostiteľa |
| `test_database.py` | Nastavenia platné v rámci transakcie, väzba parametrov, vrátenie zmien/zmluva vydania | Vynucovanie RLS systémom PostgreSQL |
| `test_embeddings.py` | Skutočný klient HTTP s vloženým transportom, nasadenie/tela/zmluva o publiku, chyby poskytovateľa | Živá požiadavka Foundry |
| `test_documents.py` | Aktuálne cieľové príkazy, Python/Syntax SQL, tvary JSON, úryvky zdrojového kódu, lokálne odkazy | Cloud/správanie konfigurácie za behu |
| `test_live_database.py` | RLS s obmedzenou rolou a opätovné použitie fondu pri nakonfigurovaní | Vysoká dostupnosť cloudu alebo produkčné škálovanie |

Testovacie náhrady implementujú rozhrania externého úložiska/a poskytovateľa. Aplikácia
neobsahuje režim náhrad ani príznak obídenia. Testovací wire harness spúšťa iba na testovanie určený
koreňový bod skladania s rovnakou registráciou nástrojov a skutočným SDK.

## Kontrola správania pri viacerých spiatočných výmenách

Manuálny test MRTR kontroluje priebežný výsledok `InputRequiredResult`, potvrdzuje
tvar schémy metódy/a opakuje pokus s `ElicitResult`. Skúša aj odpoveď
neautorizovaného úložiska a výsledky odmietnutia/a zrušenia. Test JSON-RPC
pozoruje rovnaký priebeh cez skutočnú linku stdio.

Testovací klient používa aktuálny režim a výslovne odosiela `server/discover`,
overuje a prijíma odpoveď a kontroluje vybranú verziu protokolu.
Regresný test spúšťa vstupný bod ukážkového klienta cez skutočné smerovanie SDK
a vyžaduje požiadavku na zisťovanie aj napriek syntetickej vyrovnávacej pamäti zisťovania v pevnom režime.
Neinicializuje staršiu reláciu ani neodvodzuje podporu protokolu iba z
verzie balíka.
`input_required` je priebežný výsledok, nie úspešne dokončená správa.

## Samostatne overte skutočné PostgreSQL

Zriaďte a naplňte vyhradenú databázu podľa pokynov v
[laboratórnom cvičení 04](../04-Database/README.md). Nastavte `TEST_DATABASE_URL` na obmedzené
prihlasovacie údaje runtime a potom spustite:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Test nikdy nevytvára ani neodstraňuje databázu. Za platný dôkaz nepovažuje ani superpoužívateľa, ani
`BYPASSRLS` prihlasovacie údaje. Používa fond s jedným pripojením na
overenie opätovného použitia kontextu; kontroluje známe súčty pre Seattle a/Redmond, zamietnutie bez kontextu,
vynúti vrátenie zmien a skúsi nepovolený zápis.

Bez tohto DSN pytest preskočí živú kontrolu. Zvyšok testovacej sady
nepreukazuje, že PostgreSQL vynucovalo RLS. Použite vyhradenú databázu s testovacími údajmi, nie
produkčné prihlasovacie údaje.

## Ladenie podľa hraníc

Začnite s `test_protocol.py` pre obchodné správanie a potom použite `test_stdio.py` na
serializáciu/a rámcovanie. Pri živých zlyhaniach pred spustením hostiteľa MCP skontrolujte pripojenie k databáze pomocou
obmedzených prihlasovacích údajov. Samostatne overte konfiguráciu poskytovateľa
pomocou schválených nástrojov a anonymizovaných protokolov.

Vložte body prerušenia do `operation`, transakcie úložiska a adaptéra poskytovateľa
. Zaznamenávajte názov nástroja, výsledok a trvanie, nie vstupné hodnoty ani prístupové tokeny.
Protokol stderr ponechajte viditeľný pre operátora; nikdy nepridávajte diagnostické `print` volania do
stdout servera stdio.

Server zapisuje do protokolu pomocou modulu Pythonu `logging` na stderr. Zapisovanie do protokolu MCP je v špecifikácii 2026-07-28 zastarané, preto ukážka nevolá pomocnú funkciu SDK na
oznámenia o protokolovaní. Wire test overuje, že požiadavka obsahujúca
kľúč
metadát `io.modelcontextprotocol/logLevel` stále nevytvorí oznámenie
`notifications/message`, že riadok protokolu operátora sa objaví na stderr a
že stdout obsahuje výlučne JSON-RPC. Test nevolá odstránenú trvalú metódu
úrovne protokolovania. Spustite testovaciu sadu s upozorneniami považovanými za chyby, aby ste dokázali, že aplikácia nepoužíva
žiadnu zastaranú pomocnú funkciu SDK:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Navrhnite zmysluplné záťažové testy

Latencia je čas, ktorý trvá vybavenie požiadavky. Latencia p95 je hodnota, na ktorej alebo pod ktorou sa nachádza
95 % pozorovaných latencií požiadaviek. Úloha kontinuálnej integrácie (CI)
automaticky spúšťa kontroly pri zmenách.

Používajte syntetické údaje a samostatné identity na záťažové testy. Postupne zvyšujte súbežnosť,
pričom zachovajte pevný korpus/relevantných dotazov. Merajte p50,/p95,/p99, časové limity,
mieru, čakanie vo fonde, vyťaženie procesora databázy,/I/O, obmedzovanie požiadaviek poskytovateľom a správnosť medzi úložiskami. Zahrňte zrušenie, odpovede poskytovateľa 429
a 5xx, prázdne vyrovnávacie pamäte a jeden pomalý/dotaz, kým je aktívne iné úložisko.
Stav veľkosť súboru údajov, limity fondu, konfiguráciu indexov, hardvér

a úroveň služby,/kombináciu požiadaviek a pozorované trvanie. Rýchla simulácia cyklu nástroja pomocou náhrad je
mikrobenchmark smerovania, nie výsledok o produkčnej priepustnosti ani izolácii nájomníkov.
Zmluva CI

## CI má používať CPython 3.13.17, nainštalovať

a spustiť `solution/requirements-test.txt`z
`python -m pytest -q` . Pri nenulovom návratovom kóde úlohu označte ako neúspešnú. `solution`Predvolené kontroly nevyžadujú živé prihlasovacie údaje. Prihlasovacie údaje pre integračné testy obmedzte
na chránenú úlohu, ktorá sa spúšťa iba na požiadanie; nesprístupňujte ich nedôveryhodnému kódu.
Zostavenia kontajnerov, nasadenie do cloudu a interakcia s používateľským rozhraním sú samostatné kontroly,

nie predpoklady, ktoré by sa automaticky považovali za splnené po úspešnom jednotkovom teste.
Precvičte si

## Vložte nesprávne úložisko do testovacej požiadavky a nesprávne naformátovanú odpoveď poskytovateľa

do simulovaného transportu. Potvrďte, že každá zlyhá na očakávanej hranici.
Potom zmeny odstráňte a testy spustite znova. Zapíšte si, aké dôkazy by boli potrebné
na overenie každej externej závislosti v skutočnom prostredí.
Overte si porozumenie: úspešný výsledok

preukazuje simulovanú `test_database.py` zmluvu transakcie, nie skutočné vynucovanie RLS. Na overenie samotnej zásady je potrebný test
nakonfigurovanej živej databázy.
Čo ste sa naučili

## Testy preukazujú iba vlastnosti na hraniciach, ktoré vykonávajú.

Predchádzajúce: sémantické vyhľadávanie
[Nasledujúce: integrácia s VS Code](../07-Semantic-Search/README.md) |
[.](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->