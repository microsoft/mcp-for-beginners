# Testovanie a ladenie

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Použite CPython **3.13.17**, **mcp 2.3.0**, a voliteľný Inspector **2.18.0**.
Adresár [testov](../../../../11-MCPServerHandsOnLabs/solution/tests) je spustiteľný zdrojový kód, nie pseudokód.
Vyhraďte si 45–90 minút, bez času na nastavenie. Dokončite
[vývoj nástrojov](../06-Tools/README.md) a
[offline nastavenie](../solution/README.md#run-without-external-services).
Kontroly so živou databázou a poskytovateľom vyžadujú voliteľné služby z laboratórnych cvičení 04
a 07; offline postup môžete dokončiť aj bez nich.

## Ciele vzdelávania

- Implementovať jednotkové a integračné testovacie sady.
- Vybrať vhodné hranice testovania nástrojov/a databázy.
- Ladiť zlyhania protokolu, aplikácie, databázy a poskytovateľa.
- Overiť výkon pri realistickom zaťažení.
- Monitorovať výsledky pomocou využiteľnej telemetrie.
- Automatizovať deterministické kontroly v CI.

## Spustenie offline testovacej sady

Vykonajte `solution`, po nainštalovaní `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Testovací súbor | Dôkaz | Nepotvrdzuje |
| --- | --- | --- |
| `test_protocol.py` | Skutočný oficiálny klient/smerovanie servera, všetky nástroje, deterministické poradie zoznamu, MRTR, validáciu, zamietnutie úložísk, chyby závislostí | Vykonávanie databázových pravidiel |
| `test_stdio.py` | Skutočný prenos cez podproces JSON-RPC, zisťovanie, `resultType`, chybu verzie, chybu chýbajúceho zdroja, MRTR, zaznamenávanie stderr bez oznámení protokolového logovania | Autorizáciu HTTP ani interoperabilitu hostiteľa |
| `test_database.py` | Nastavenia platné v rámci transakcie, väzbu parametrov, vrátenie zmien/zmluvu o vydaní | Vynucovanie RLS zo strany PostgreSQL |
| `test_embeddings.py` | Skutočný klient HTTP s vloženým transportom, nasadenie/tela/zmluvu o publiku, chyby poskytovateľa | Živú požiadavku Foundry |
| `test_documents.py` | Aktuálne cieľové príkazy, Python/syntaktickú správnosť SQL, tvary JSON, úryvky zdrojového kódu, lokálne odkazy | Cloudovú/funkčnosť konfigurácie za behu |
| `test_live_database.py` | Skutočnú RLS s obmedzenou rolou a opätovné použitie fondu pri nakonfigurovaní | Vysokú dostupnosť cloudu ani produkčné zaťaženie |

Testovacie náhrady implementujú rozhrania externého úložiska/a poskytovateľa. Aplikácia
neobsahuje režim imitácie ani príznak obídenia. Testovací komunikačný rámec spúšťa iba na testovanie určený
koreň kompozície s rovnakou registráciou nástrojov a skutočným SDK.

## Kontrola správania pri viacerých kolách komunikácie

Manuálny test MRTR kontroluje priebežný výsledok `InputRequiredResult`, potvrdzuje
tvar schémy metódy/a opakuje pokus s `ElicitResult`. Skúša tiež odpoveď
neautorizovaného úložiska a výsledky odmietnutia/a zrušenia. Test JSON-RPC
pozoruje rovnaký postup cez skutočný kanál stdio.

Testovací klient používa aktuálny režim a výslovne odosiela `server/discover`,
overí a prijme odpoveď a skontroluje vybratú verziu protokolu.
Regresný test spúšťa vstupný bod vzorového klienta cez skutočné smerovanie SDK
a vyžaduje požiadavku na zisťovanie aj napriek syntetickej vyrovnávacej pamäti zisťovania v pevnom režime.
Neinicializuje staršiu reláciu ani nevyvodzuje podporu protokolu iba z
verzie balíka.
`input_required` je priebežný výsledok, nie úspešne dokončená správa.

## Samostatne overte skutočné PostgreSQL

Zriaďte vyhradenú databázu a naplňte ju počiatočnými údajmi podľa pokynov v
[laboratórnom cvičení 04](../04-Database/README.md). Nastavte `TEST_DATABASE_URL` na obmedzený
prihlasovací účet za behu a potom spustite:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Test nikdy nevytvára ani neodstraňuje databázu. Odmieta považovať prihlasovacie údaje superpoužívateľa ani
`BYPASSRLS` údaje za dôkaz platnosti. Používa fond s jedným pripojením na
testovanie opätovného použitia kontextu, overuje známe súčty za Seattle/a Redmond, kontroluje zamietnutie bez kontextu
a vynúti vrátenie zmien, potom sa pokúsi o zakázaný zápis.

Ak tento DSN nie je k dispozícii, pytest preskočí živú kontrolu. Zvyšok testovacej sady
nepotvrdzuje, že PostgreSQL vynucovalo RLS. Použite jednorazovú databázu naplnenú počiatočnými údajmi, nie
produkčné prihlasovacie údaje.

## Ladenie podľa hraníc

Začnite s `test_protocol.py` pre správanie aplikácie a potom použite `test_stdio.py` na kontrolu
serializácie/a rámcovania. Pri živých zlyhaniach pred spustením hostiteľa MCP skontrolujte pripojenie k databáze pomocou
obmedzeného prihlasovacieho účtu. Konfiguráciu poskytovateľa overte
nezávisle pomocou schválených nástrojov a anonymizovaných protokolov.

Používajte body prerušenia v `operation`, transakcii úložiska a adaptéri
poskytovateľa. Zaznamenávajte názov nástroja, výsledok a trvanie, nie hodnoty vstupov ani prístupové tokeny.
Výstup stderr nechajte operátorovi viditeľný; nikdy nepridávajte diagnostické `print` volania do
stdout servera stdio.

Server zaznamenáva udalosti pomocou modulu Pythonu `logging` na stderr. Protokolové
logovanie MCP je v 2026-07-28 zastarané, preto vzor nepoužíva pomocnú funkciu SDK na
oznamovanie logov. Test komunikácie overuje, že požiadavka obsahujúca
kľúč `io.modelcontextprotocol/logLevel` metadát stále nevyvolá
`notifications/message`, že riadok záznamu určený operátorovi sa objaví na stderr a
že stdout zostane čistým JSON-RPC. Nevolá odstránenú metódu trvalej
úrovne logovania. Spustite testovaciu sadu s upozorneniami považovanými za chyby a overte, že aplikácia nepoužíva
žiadnu zastaranú pomocnú funkciu SDK:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Navrhovanie zmysluplných záťažových testov

Latencia je čas, ktorý trvá vybavenie požiadavky. Latencia p95 je hodnota, na ktorej alebo pod ktorou sa nachádza
95 % nameraných latencií požiadaviek. Úloha priebežnej integrácie (CI)
automaticky spúšťa kontroly pri zmenách.

Používajte syntetické údaje a samostatné identity na záťažové testy. Postupne zvyšujte súbežnosť,
pričom zachovávajte pevný korpus na vyhodnocovanie/relevantnosti dopytov. Merajte latenciu p50/p95/p99, časové limity
a ich počet, čakanie na pripojenie vo fonde, využitie CPU databázy/a/I/O, obmedzovanie požiadaviek poskytovateľom a správnosť pri viacerých úložiskách. Zahrňte zrušenie, odpovede poskytovateľa 429
a 5xx, studené vyrovnávacie pamäte a jeden pomalý/dopyt, kým je aktívne iné úložisko.
dopyt, kým je aktívne iné úložisko.

Uveďte veľkosť súboru údajov, limity fondu, konfiguráciu indexov, hardvér/a úroveň služby,
zmes požiadaviek a nameraný čas trvania. Rýchla slučka napodobňovaných volaní nástroja je mikrobechmarkom smerovania,
nie výsledkom o produkčnej priepustnosti ani izolácii nájomníkov.

## Požiadavky CI

CI má používať CPython 3.13.17, nainštalovať `solution/requirements-test.txt`a spustiť
`python -m pytest -q` z `solution`. Pri nenulovom návratovom kóde má úloha zlyhať.
Predvolené kontroly nevyžadujú živé prihlasovacie údaje. Integračné prihlasovacie údaje
obmedzte na chránenú úlohu, ktorá sa spúšťa len na vyžiadanie; nesprístupňujte ich nedôveryhodnému kódu.

Zostavenie kontajnera, nasadenie do cloudu a interakcia s používateľským rozhraním sú samostatné kontroly,
nie predpoklady, ktoré by automaticky vyplývali z úspešného jednotkového testu.

## Overte

Vložte do testovacej požiadavky úložisko, ktoré nemá byť použité, a do napodobňovaného transportu chybnú odpoveď poskytovateľa.
Potvrďte, že každá zlyhá na očakávanej hranici.
Potom zmeny odstráňte a testy spustite znova. Zapíšte si, aké dôkazy by boli potrebné
na kontrolu každej externej závislosti v skutočnom prostredí.

Overte si porozumenie: úspešný test `test_database.py` preukazuje napodobňovanú
zmluvu transakcie, nie skutočné vynucovanie RLS. Na kontrolu samotného pravidla je potrebný nakonfigurovaný test so živou databázou.
test.

## Čo ste sa naučili

Testy preukazujú iba vlastnosti na hraniciach, ktoré skutočne vykonávajú.
[Predchádzajúce: sémantické vyhľadávanie](../07-Semantic-Search/README.md) |
[Nasledujúce: integrácia s VS Code](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->