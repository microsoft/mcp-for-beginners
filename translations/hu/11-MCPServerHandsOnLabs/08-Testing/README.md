# Tesztelés és hibakeresés

Ez a lecke a következőre vonatkozik: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Használj CPythont **3.13.17**, **mcp 2.3.0**, és az opcionális Inspectort. **2.18.0**.
A [tesztkönyvtár](../../../../11-MCPServerHandsOnLabs/solution/tests) végrehajtható forráskód, nem pszeudokód.
Szánj rá 45–90 percet, a beállítási idő nélkül. Fejezd be a
[eszközfejlesztést](../06-Tools/README.md) és az
[offline beállítást](../solution/README.md#run-without-external-services).
Az éles adatbázis- és szolgáltató-ellenőrzésekhez a 04-es labor opcionális szolgáltatásai szükségesek
és a 07-esé; ezek nélkül is teljesítheted az offline útvonalat.

## Tanulási célok

- Implementálj egység- és integrációs tesztcsomagokat.
- Válassz megfelelő eszköz/adatbázis-tesztelési határokat.
- Hibakeresés a protokoll-, alkalmazás-, adatbázis- és szolgáltatói hibák esetén.
- Ellenőrizd a teljesítményt valósághű terhelés mellett.
- Kövesd az eredményeket hasznosítható telemetriával.
- Automatizáld a determinisztikus ellenőrzéseket a CI-ben.

## Futtasd az offline tesztcsomagot

A `solution`telepítése után, innen: `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Tesztfájl | Bizonyíték | Amit nem igazol |
| --- | --- | --- |
| `test_protocol.py` | Valódi, hivatalos kliens/szerver általi útválasztás, minden eszköz, determinisztikus listázási sorrend, MRTR, validáció, megtagadott adattárak, függőségi hibák | Adatbázis-szabályzat végrehajtása |
| `test_stdio.py` | Valódi JSON-RPC alfolyamat-átvitel, felderítés, `resultType`, verzióhiba, hiányzó erőforrás hibája, MRTR, stderr-naplózás protokollbeli naplóértesítések nélkül | HTTP-hitelesítés vagy gazdagépek közötti együttműködés |
| `test_database.py` | Tranzakción belüli beállítások, paraméterkötés, visszagörgetés/kiadási szerződés | A PostgreSQL által érvényesített RLS |
| `test_embeddings.py` | Valódi HTTP-kliens beinjektált átvitellel, telepítési/törzs/közönségszerződés, szolgáltatói hibák | Élő Foundry-kérés |
| `test_documents.py` | Aktuális célutasítások, Python-/SQL-szintaxis, JSON-alakzatok, forrásrészletek, helyi hivatkozások | Felhőbeli/konfiguráció futásidejű viselkedése |
| `test_live_database.py` | Valódi RLS korlátozott szerepkörrel és kapcsolatpool-újrafelhasználással, ha be van állítva | Felhőbeli HA vagy éles környezetű méretezés |

A tesztduplák a külső adattár-/és szolgáltatói interfészeket valósítják meg. Az alkalmazás
nem tartalmaz álüzemmódot vagy megkerülést engedélyező jelzőt. A wire-harness egy kizárólag tesztelésre szolgáló
kompozíciós gyökeret futtat, ugyanazzal az eszközregisztrációval és valódi SDK-val.

## Vizsgáld meg a többlépéses oda-vissza kommunikációt

A kézi MRTR-teszt megvizsgálja a köztes `InputRequiredResult`eredményt, megerősíti
a metódus/sémájának alakját, majd újrapróbálkozik a következővel: `ElicitResult`. Emellett kipróbál egy
jogosulatlan adattár-választ és az elutasítás,/megszakítás kimeneteleit is. A JSON-RPC-teszt
valódi stdio-csövön figyeli meg ugyanezt a folyamatot.

A tesztkliens az aktuális módot használja, és kifejezetten elküldi a `server/discover`,
választ ellenőrzi és elfogadja, majd ellenőrzi a kiválasztott protokollverziót.
Egy regressziós teszt a valódi SDK-útválasztáson keresztül futtatja a mintakliens belépési pontját,
és rögzített mód esetén is megkövetel egy felderítési kérést a szintetikus felderítési gyorsítótár ellenére.
Nem inicializál örökölt munkamenetet, és nem következtet a protokoll támogatására pusztán egy csomag
verziójából.
`input_required` köztes eredmény, nem pedig sikeresen befejezett jelentés.

## Ellenőrizd külön a valódi PostgreSQL-t

Állíts be és tölts fel adatokat egy dedikált adatbázisba a
[04-es laborban](../04-Database/README.md)leírtak szerint. Állítsd be a `TEST_DATABASE_URL` korlátozott
futásidejű bejelentkezést, majd futtasd:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

A teszt soha nem hoz létre és nem töröl adatbázist. Nem fogadja el a szuperfelhasználói vagy
`BYPASSRLS` hitelesítő adatokat érvényes bizonyítékként. Egyelemű kapcsolatpoolt használ a
kontextus újrafelhasználásának tesztelésére, ellenőrzi a Seattle-re vonatkozó ismert/Redmond-összegeket, ellenőrzi a kontextus nélküli
hozzáférés megtagadását, kikényszeríti a visszagörgetést, és megkísérel egy tiltott írást.

Ha ez a DSN nincs megadva, a pytest kihagyja az éles ellenőrzést. A tesztcsomag többi része nem
igazolja, hogy a PostgreSQL érvényesítette az RLS-t. Használj eldobható, feltöltött adatbázist, ne
éles hitelesítő adatokat.

## Hibakeresés a határfelületek mentén

Kezdd ezzel: `test_protocol.py` az üzleti viselkedéshez, majd ezzel: `test_stdio.py` a
szerializáció és/keretezés ellenőrzéséhez. Éles hibák esetén MCP-gazdagép indítása előtt ellenőrizd az adatbázis-kapcsolatot a
korlátozott bejelentkezéssel. Ellenőrizd külön a szolgáltató konfigurációját
jóváhagyott eszközök és anonimizált naplók segítségével.

Használj töréspontokat itt: `operation`, a repository tranzakciójában és a szolgáltató
adapterében. Az eszköz nevét, a kimenetelt és az időtartamot naplózd, ne a bemeneti értékeket vagy a hozzáférési tokeneket.
A stderr legyen látható az üzemeltető számára; soha ne adj diagnosztikai `print` hívásokat a
stdio-szerver stdout kimenetéhez.

A szerver a Python `logging` modulján keresztül naplóz a stderrre. Az MCP-protokoll
naplózása 2026-07-28-án elavulttá vált, ezért a minta nem hívja meg az SDK
naplóértesítési segédfüggvényét. A wire-teszt ellenőrzi, hogy egy olyan kérés, amely megadja a
következő `io.modelcontextprotocol/logLevel` metaadatkulcsot, továbbra sem kap
`notifications/message`értéket, az üzemeltetőnek szóló naplósor megjelenik a stderr-en, és
az stdout tiszta JSON-RPC marad. Nem hívja meg az eltávolított, tartós
naplószint-beállító metódust. Futtasd a tesztcsomagot úgy, hogy a figyelmeztetések hibának számítsanak, ezzel bizonyítva, hogy az alkalmazás nem használ
elavult SDK-segédfüggvényt:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Tervezz érdemi terhelési teszteket

A késleltetés azt jelenti, hogy mennyi ideig tart egy kérés. A p95-késleltetés az az érték, amelynél a megfigyelt kérések késleltetésének 95%-a kisebb vagy egyenlő.
Egy folyamatos integrációs (CI-)
feladat automatikusan ellenőrzéseket futtat a változtatásokon.

Használj szintetikus adatokat és külön terhelési identitásokat. Fokozatosan növeld az egyidejűséget,
rögzített lekérdezési/relevanciakorpuszt használva. Mérd a p50-,/p95- és/p99-késleltetést, az időtúllépési
arányt, a poolban való várakozást, az adatbázis CPU-használatát,/I/O-t, a szolgáltatói korlátozást és az adattárak közötti
helyességet. Számolj a megszakítással, a szolgáltatói 429-es/és 5xx-es hibákkal, a hideg gyorsítótárakkal, valamint egy lassú
lekérdezéssel, miközben egy másik adattár aktív.

Add meg az adatkészlet méretét, a pool korlátait, az index konfigurációját, a hardvert,/a szolgáltatási szintet,
a kérések összetételét és a megfigyelt időtartamot. Egy gyors, mockolt eszközciklus útválasztási
mikrobenchmark, nem pedig éles környezetű átviteli sebességre vagy bérlői elkülönítésre vonatkozó eredmény.

## CI-szerződés

A CI-nek CPython 3.13.17-et kell használnia, telepítenie kell a következőt: `solution/requirements-test.txt`, és futtatnia kell a következőt:
`python -m pytest -q` innen: `solution`. Nem nulla kilépési kód esetén a feladat bukjon el.
Az alapértelmezett ellenőrzésekhez nincs szükség éles hitelesítő adatokra. Az integrációs hitelesítő adatokat
korlátozd egy opcionális, védett feladatra; ne tedd elérhetővé nem megbízható kód számára.

A konténerbuildek, a felhőtelepítés és a felhasználói felülettel való interakció külön ellenőrzések,
nem pedig egy sikeres egységteszthez kapcsolódó elvárások.

## Ellenőrizd

úgy, hogy egy tesztelési célú kérésbe hibás adattárat illesztesz, a mock transzportba pedig hibás szolgáltatói
választ. Győződj meg róla, hogy mindkettő a várt határfelületen bukik el.
Ezután távolítsd el a változtatásokat, és futtasd újra a tesztet. Írd le, milyen bizonyítékokra lenne szükség
az egyes külső függőségek valódi környezetben történő ellenőrzéséhez.

Ellenőrizd a tudásodat: a sikeres `test_database.py` eredmény a mockolt
tranzakciós szerződést mutatja, nem az RLS tényleges érvényesítését. Magát a szabályzatot a beállított éles adatbázis
tesztjével kell ellenőrizni.

## A tanultak összefoglalása

A tesztek kizárólag az általuk végrehajtott határokon igazolnak tulajdonságokat.
[Előző: szemantikus keresés](../07-Semantic-Search/README.md) |
[Következő: VS Code-integráció](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->