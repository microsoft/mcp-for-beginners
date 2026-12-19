# Katalógus gyorsítótárazása a bérlők adatainak megosztása nélkül

Ez a lecke a következőre irányul: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó. **Becsült idő:** 45–60 perc, a beállítás és a letöltések nélkül
Használja a CPython `3.13.17` és a hivatalos `mcp` SDK-t `2.3.0`.

Mielőtt elkezdené, végezze el a [lapozási leckét](../pagination/README.md).
Ugyanazt a katalógusötletet és ugyanazokat a parancsokat használja.

Ismerje meg, hogyan jelzi a szerver az ügyfeleknek, meddig marad friss egy eredmény, és ki
használhatja fel újra. Ezután figyelje meg, ahogy az SDK-ügyfél ismételt olvasásokat szolgál ki a gyorsítótárából. A futtatható
szerver [szerver](../../../../04-PracticalImplementation/caching/server.py) és [kliens](../../../../04-PracticalImplementation/caching/client.py) a hivatalos SDK-t használja.
Egy [TypeScript-port](typescript/README.md) ugyanazokat a forgatókönyveket futtatja a
TypeScript SDK-val.

## Tanulási célok

- Állítsa be a `ttlMs` és a `cacheScope` értékeket egy eredményen, vagy töltse ki őket egy szerverre kiterjedő tipp alapján.
- Jósolja meg, mely ügyfélhívások jutnak el a szerverhez, és melyeket szolgálja ki a gyorsítótár,
  majd bizonyítsa ezt a kérések megszámlálásával.
- Válasszon `cache_mode` értékeket egyetlen híváshoz: `use`, `refresh`, vagy `bypass`.
- Tartsa a bizalmas eredményeket egyetlen engedélyezési kontextuson belül, ha a gyorsítótár
  közös.
- Érvénytelenítsen egy még friss bejegyzést, amikor módosítási értesítés érkezik, és soha ne gyorsítótárazzon
  több körös (MRTR) újrapróbálkozást.
- A prompt-előtag stabilitását a katalógus-gyorsítótár találati arányától külön mérje.

## Miért gyorsítótárazzunk?

Az ügyfél gyakran sokszor kéri ugyanazt a listát vagy erőforrást: minden
modellforduló előtt, újracsatlakozás után, vagy amikor a felhasználó megnyit egy panelt. Ha a válasz
nem változott, minden kérés időt és szerverkapacitást pazarol. A
[gyorsítótárazási specifikáció](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) lehetővé teszi a szerver számára, hogy két tippet csatoljon egy teljes eredményhez:

| Mező | Jelentés | Példa ebben a leckében |
| --- | --- | --- |
| `ttlMs` | Hány ezredmásodpercig tekintheti az ügyfél frissnek az eredményt. `0` azt jelenti, hogy azonnal elavult. | Katalóguslista: `60000`. Élő állapot: `0`. |
| `cacheScope` | `"public"` ha az eredmény nem tartalmaz felhasználóspecifikus adatokat, `"private"` ha igen. | Katalóguselemek: `public`. Profil: `private`. |

A szervereknek **kell** megadniuk ezeket a tippeket a következőkből származó teljes eredményekhez:
`server/discover`, a négy listázó metódushoz és a `resources/read`metódushoz. Egy
`input_required` eredmény egy
[több körös adatcseréből](../../03-GettingStarted/18-multi-round-trip/README.md)
nem gyorsítótárazható.

### A TTL nem lekérdezési időköz

Tekintsen a `ttlMs` értékre úgy, mint egy minőségmegőrzési dátumra, ne pedig ébresztőórára. Az ügyfél akkor ellenőrzi
az adatok frissességét, amikor szüksége van rájuk, és csak akkor kér le újra, ha a példány elavult.
A specifikáció szerint az ügyfeleknek **NEM SZABAD** a TTL-t lekérdezési időköznek tekinteniük,
amely automatikus, háttérben végzett újralekérést indít el. Azoknak a megvalósításoknak, amelyek mégis úgy döntenek,
hogy lekérdezéseket futtatnak, **KELL** véletlenszerű eltérést és visszalépést alkalmazniuk.

A hideg, meleg és lejárt állapotot ellenőrző teszt ezt igazolja: amikor egy bejegyzés lejár, a
kérések száma nem változik, amíg a kód ismét le nem olvassa a bejegyzést.

## A teljes példa futtatása

Ebből a könyvtárból használja a Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Az ügyfél alfolyamatként indítja el a szervert, egyes erőforrásokat többször is
beolvas, majd kiírja a visszakapott értékeket. Minden szerverválasz tartalmaz egy számot, amely
minden, a szerverig eljutó olvasáskor növekszik. Ha a szám ismétlődik, az azt jelenti, hogy az
ügyfél a gyorsítótárából szolgálta ki az olvasást:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

A tényleges kimenet több sorba tördelve, behúzva jelenik meg. Értelmezése:

- A második elemet a gyorsítótár szolgálja ki, ezért az 1. válasz ismétlődik.
- Az élő állapot TTL-értéke `ttlMs: 0`így mindkét olvasás eljut a szerverhez.
- A harmadik profilolvasás a következőt használja: `cache_mode="refresh"`. Lekéri az 5. választ,
  és eltárolja, így a negyedik olvasás ismét az 5. választ használja.

Ha a PowerShell letiltja az aktiválást, futtassa a következőt: `.\.venv\Scripts\python.exe` helyett
parancsot `python` minden parancsnál.

## A szerver megértése

[server.py](../../../../04-PracticalImplementation/caching/server.py) az alacsony szintű SDK-t használja, `Server` és kétféleképpen állítja be a tippeket:
:

- **Szerverre kiterjedő tipp.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  mindkét mezőt kitölti minden `resources/list` oldalnál. A specifikáció előírja, hogy
  egy lista minden oldalán ugyanazt a `cacheScope`értéket kell használni, és a szerverre kiterjedő tipp
  biztosítja ezt.
- **Eredményenkénti értékek.** A `resources/read` kezelő a következőket adja vissza: `ttl_ms` és
  `cache_scope` minden egyes `ReadResourceResult`esetében, mert minden URI-hoz
  eltérő értékek szükségesek. A kezelő által beállított mező mindig felülírja a szerverre kiterjedő
  tippet.

| Erőforrás | `ttlMs` | `cacheScope` | Miért |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Mindenki számára azonos, és ritkán változik. |
| `account://profile` | `30000` | `private` | A tartalom attól függ, ki kérdezi le. |
| `status://live` | `0` | `private` | Minden olvasáskor változik. |
| `report://export` | `30000` | `private` | Először több körös adatcserével kér formátumot. Az ügyfél a tippek értékétől függetlenül soha nem gyorsítótárazza. |

`resources/list` három elemenként adja vissza ezt a hat erőforrást, ezért a második
oldal kurzora `catalog-v1:3`lesz. A profil és a jelentés szövege megnevezi azt a
hívót, aki `build_server(caller=...)` megkapja az eredményt. Ez az argumentum azt az
azonosítót helyettesíti, amelyet a hitelesítési middleware felold; alapértelmezés szerint „a
bejelentkezett felhasználó”.

Csak akkor válassza a `public` lehetőséget, ha az eredmény nem tartalmaz a hívóra vonatkozó adatot.
Egy megosztott átjáró vagy proxy bármely felhasználónak kiszolgálhat nyilvános eredményt, még akkor is, ha az
eredeti kérés hitelesített volt.

## Az ügyfél megértése

Az SDK `Client` alapértelmezés szerint gyorsítótáraz. `Client(server, mode="2026-07-28")` egy
privát, memóriabeli tárolót használ az adott ügyfélhez, és figyelembe veszi a szerver tippjeit. Tartsa
változatlanul az engedélyezési kontextust az ügyfél teljes élettartama alatt, megosztott tároló nélkül is. Adja meg a
paramétert `cache=None` a gyorsítótárazás kikapcsolásához.

Az ügyfél csak a következőket gyorsítótárazza:

- Egy lista **első oldalát** a `tools/list`, `prompts/list`, `resources/list`következőkből, valamint a
  `resources/templates/list`következőkből. A kurzort tartalmazó folytatóoldalak mindig eljutnak
  a szerverhez. Az üres karakterláncként megadott kurzor is kurzornak számít, nem az első
  oldalnak.
- `resources/read` eredményeket, URI szerint kulcsolva.

Az olyan hívás, amely megadja a `meta` paramétert, mindig eljut a szerverhez, majd lecseréli a
gyorsítótárazott bejegyzést.

### MRTR újrapróbálkozást soha ne gyorsítótárazzon

Egy [több körös adatcsere](../../03-GettingStarted/18-multi-round-trip/README.md)
a kérést a következővel válaszolja meg: `resultType: "input_required"`, majd az ügyfél újrapróbálkozik
a következővel: `inputResponses` és `requestState`. A specifikáció szerint a köztes
eredmények, amelyek `resultType: "input_required"` értéket tartalmaznak, nem gyorsítótárazhatók, és nem hordoznak gyorsítótárazási tippeket. A specifikáció azt is kimondja, hogy a kérésnek a
több körös kérések mechanizmusán keresztül történő újrapróbálkozásával előállított eredmények – vagyis azok a kérések, amelyek tartalmazzák a
vagy a
`inputResponses` paramétert – `requestState`—**NEM GYORSÍTÓTÁRAZHATÓK,** mert olyan
bemenetektől függnek, amelyek nem részei a gyorsítótár kulcsának.

`report://export` megmutatja, miért. A végső eredménye tartalmazza a `ttlMs: 30000` és a
`cacheScope: "private"`paramétert, de a szöveg a felhasználó által választott formátumtól függ.
Ha az ügyfél csak az URI alapján gyorsítótárazná, a következő olvasás ismét felhasználná az
előző választ, újabb kérés nélkül.

A Python SDK ügyfele automatikusan betartja ezt a szabályt. Soha nem gyorsítótáraz olyan eredményt, amely a
következőn keresztül érkezett, és az a hívás, amelyhez megadja a `input_required`vagy a
`input_responses` értéket, `request_state` mindig eljut a szerverhez, anélkül, hogy a gyorsítótárból olvasna vagy abba írna. Minden kör valódi kérésnek számít: a
következő két olvasás összesen négyszer jut el a szerverhez.
A `report://export` olvasásai

### Gyorsítótár-mód választása

Minden gyorsítótárazható hívás elfogad egy `cache_mode`:

| `cache_mode` | Olvas a gyorsítótárból? | Ír a gyorsítótárba? | Mikor használja? |
| --- | --- | --- | --- |
| `"use"` (alapértelmezett) | Igen | Igen | Normál olvasásokhoz. |
| `"refresh"` | Nem | Igen | Tudja, hogy az adatok megváltoztak, például a saját írási művelete után. |
| `"bypass"` | Nem | Nem | Egyszeri, friss válaszra van szüksége a gyorsítótár módosítása nélkül. |

### Bejegyzések eltávolításakor

Nem csak a TTL miatt válhat elavulttá egy bejegyzés. Az ügyfél a következő esetekben is eltávolít bejegyzéseket:

- Egy lista első oldala, amikor a folytatókurzor a következőt adja vissza: `-32602`
  (`Invalid Params`). A specifikáció szerint, ha egy kurzor
  érvénytelenné válik, az ügyfélnek **KELL** eldobnia az összes gyorsítótárazott oldalt, és újra le kell kérnie az adatokat
  az elejétől.
- Egy lista vagy erőforrás, amikor egy megfelelő módosítási esemény érkezik egy
  `subscriptions/listen` adatfolyamon. A
  [feliratkozásokról szóló lecke](../../03-GettingStarted/19-subscriptions/README.md)
  magát az adatfolyamot mutatja be.

### Érvénytelenítés módosítási értesítésre

A specifikáció szerint, ha egy releváns értesítés akkor érkezik, amikor egy
gyorsítótárazott válasz még friss, az értesítés **érvényteleníti** a gyorsítótárazott
választ, amelyet azonnal elavultnak kell tekinteni. A `2026-07-28`esetében a módosítási
értesítések egy `subscriptions/listen` adatfolyamon érkeznek, így csak akkor kapja meg őket,
amikor egy `client.listen(...)` blokk nyitva van.

A Python SDK-ban ez az érvénytelenítés **automatikus.**. Nem kell saját
eltávolító kódot írnia. Amíg egy figyelő adatfolyam nyitva van, az ügyfél eltávolítja a megfelelő
bejegyzéseket, mielőtt a ciklus megkapná az eseményt:

| Esemény | Az SDK által eltávolított bejegyzések |
| --- | --- |
| Az eszközlista megváltozott | A gyorsítótárazott `tools/list` első oldal. |
| A promptlista megváltozott | A gyorsítótárazott `prompts/list` első oldal. |
| Az erőforráslista megváltozott | A gyorsítótárazott `resources/list` és `resources/templates/list` első oldal. A listaváltozás nem távolítja el a `resources/read` bejegyzéseket. |
| Az erőforrás frissült | A gyorsítótárazott `resources/read` bejegyzés, kizárólag az adott URI-hoz. |

Így az esemény utáni következő olvasás pontosan egyszer jut el a szerverhez, az
azt követő olvasás pedig ismét gyorsítótárból történik. Ha más módon értesül egy változásról,
például webhookból, adja meg a `cache_mode="refresh"` paramétert a következő olvasásnál.

`build_server(bus=...)` egy `subscriptions/listen` kezelőt kapcsol egy
memóriabeli eseménybuszhoz, így a tesztek friss bejegyzés mellett is közzétehetnek egy módosítást.
a bejegyzés még friss.

## Gyorsítótár biztonságos megosztása

A megosztott tárolót használó átjárónak vagy többfelhasználós gazdagépnek külön kell választania az **engedélyezési
kontextusokat,**, nem csupán a felhasználókat. Ugyanahhoz az alanyhoz eltérő hatókörök,
bérlők, hitelesítő adatok vagy érvényes jogosultságok tartozhatnak. A specifikáció szerint a privát
gyorsítótárakat **nem szabad** megosztani az engedélyezési kontextusok között, beleértve a
különböző hozzáférési tokeneket is.

A `AuthorizationContext` segédfüggvény a [client.py](../../../../04-PracticalImplementation/caching/client.py) fájlból partíciót hoz létre
a kibocsátó, az alany, a bérlő, a célközönség, az érvényes hatókörök, a hitelesítő adat
azonossága és az engedélyezési szabályzat verziója alapján. A mezők kivonatolása előtt rendezi a hatóköröket,
így a hatókörök sorrendje nem változtatja meg a partíciót.

Ez a futtatható konfigurációs példa **tesztadatokat**, használ, nem valódi
hitelesítést. Egy alkalmazásban minden mezőt megbízható
hitelesítési és engedélyezési middleware-ből töltsön ki, miután az ellenőrizte a hitelesítő adatot,
és feloldotta az érvényes jogosultságokat:

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` egyéni tároló használatakor kötelező. Soha ne csak az alany
  azonosítóját használja, és ne bízza ezt a döntést a következőre: `clientInfo`, egy eszközargumentumra vagy nem ellenőrzött tokenállításokra
  a partíció kiválasztásakor. A mezők kivonatolása nem ellenőrzi a hitelesítő adatokat, és nem ad jogosultságot.
- `credential_id` a megbízható middleware által egy
  ellenőrzött hitelesítő adathoz rendelt átlátszatlan azonosító. Tokenrotációkor változtassa meg akkor is, ha az alany
  és a hatókörök nem változtak. Ne tegyen bearer tokeneket a gyorsítótár kulcsaiba vagy naplóiba.
- `policy_revision` akkor változik, ha az érvényes jogosultságok módosulnak, például ha
  új token nélkül vonnak vissza egy jogosultságot. Ez a példa hatókör-alapú szabályzatot használ; vegyen fel minden további szerepkört vagy állítást, amelytől a szabályzata függ, vagy
  tiltsa le a gyorsítótár újbóli felhasználását, ha nem tudja megbízhatóan azonosítani az azonos
  kontextusokat.
- Hozzon létre új `Client` példányt az új partícióval, valahányszor **bármelyik** ilyen
  kontextusmező megváltozik, beleértve az azonos alanyhoz tartozó szűkebb hatóköröket is.
  Engedélyezési változás után ne használja újra a régi ügyfelet.
- `target_id` azonosítja a kiszolgálót. Egyéni tároló esetén akkor szükséges, ha
  a kiszolgáló nem URL, például egy stdio-alfolyamat.

Hitelesíts és engedélyezz, mielőtt a gyorsítótárban tárolt privát adatokat keresnéd. A TTL
nem hosszabbítja meg a hitelesítő adat érvényességét, és `cacheScope` nem helyettesíti
az erőforrásonkénti hozzáférés-vezérlést. Ennek a labornak a profil szövege és kontextusértékei
tesztadatok; a labor nem valósít meg tokenellenőrzőt vagy engedélyezési szolgáltatást.

> [!WARNING]
> `share_public=True` minden olyan partíció számára kiszolgálja a bejegyzéseket, amelyeket a kiszolgáló `"public"` minden
> olyan partíciónak megjelölt, amely szintén engedélyezi. Csak olyan kiszolgálókon engedélyezd, amelyekben megbízol, és amelyekről feltételezhető, hogy helyesen
> címkézik az eredményeiket. Egy hibásan címkézett privát eredmény kiszivároghat
> a felhasználók között. A privát bejegyzések soha nem oszthatók meg, a beállítás értékétől függetlenül.

## A kiszolgálóhoz eljutó kérések megszámlálása

Az a gyorsítótárteszt, amely csak a kliens állapotát vizsgálja, akkor is sikeres lehet, ha a kliens továbbra is
hívja a kiszolgálót, vagy ha az egyik hívó adatait egy másiknak szolgálja ki. A labor
kiszolgálója minden, a kezelőihez beérkező kérést rögzít `(method, cursor or
URI)` párok formájában a `Counters.requests`fájlban. A TypeScript-port ugyanazt a rekordot tartja fenn
fájlban. Minden teszt ellenőrzi ezt a rekordot, és tesztórát használ `RequestLog`a TTL lejártának kivárása helyett.
helyett.

| Forgatókönyv | A kiszolgálóhoz eljutó kérések | Python-teszt | TypeScript-teszt |
| --- | --- | --- | --- |
| Hideg olvasás | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Meleg olvasás a TTL-en belül | 0 további | Ugyanaz a teszt | Ugyanaz a teszt |
| Lejárt olvasás | A következő olvasáskor 1 további. A lejárat önmagában nem küld kérést. | Ugyanaz a teszt | Ugyanaz a teszt |
| Eltérő kurzorok | 1 az első oldalért, majd minden folytatási hívásért 1, még ismétlődő kurzor esetén is | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Üres kurzor `""` | 1, kurzorként elküldve. Nem az első gyorsítótárazott oldalt szolgálja ki. | Ugyanaz a Python-teszt, valamint [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Hívóváltás megosztott tárolón | A privát profil esetén minden engedélyezési kontextushoz 1, tehát két hívó esetén 2. Egyik hívó sem láthatja a másik bejegyzését. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Az erőforráslista friss állapotban változik meg | Egyszer 1 további. A későbbi olvasások ismét gyorsítótárból szolgálódnak ki, az olvasási bejegyzések pedig gyorsítótárban maradnak. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Erőforrás frissítve | Csak az adott URI-hoz 1 további | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR-csere vagy előre betöltött újrapróbálkozás | Minden körben, minden alkalommal: 2 befejezett olvasásonként, 1 előre betöltött újrapróbálkozásonként | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

A [TypeScript-portnak](typescript/README.md) van néhány eltérése, amelyek
a kérésszámokból is láthatók. Kurzor nélküli
`listResources()` híváskor a kliens végigjár minden oldalt, és gyorsítótárazza az egyesített listát, ezért egy hideg listalekérés két
kérést küld. Nem üríti ki a gyorsítótárazott oldalakat a `-32602`eseményre, ezért a labor maga frissíti
azokat. A `readResource()` szintén gyorsítótárazza az ezen keresztül elért eredményt,
`input_required`ezért a TypeScript-labor a gyorsítótáron kívül hajtja végre az MRTR-köröket.

### Mérd külön a promptelőtag stabilitását

A katalógus-gyorsítótár találata egy MCP-kérést takarít meg. A modell szolgáltatójának promptgyorsítótára
valami mást takarít meg: csak akkor használja fel újra a munkát, ha a prompt kezdete
bájtról bájtra megegyezik az előzővel. Ez két különböző érték, ezért
külön mérd őket.

[client.py](../../../../04-PracticalImplementation/caching/client.py) a katalógust a modell promptjához a következővel jeleníti meg:
`catalog_prompt_prefix()`. Megőrzi a kiszolgáló sorrendjét, és kihagy
minden, lekérésenként változó adatot. Öt modellkörön keresztül (hideg, meleg, lejárt,
listaváltozás utáni, majd ismét meleg),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
mindkét értéket rögzíti:

| Mérés | Eredmény öt kör alatt | Miért |
| --- | --- | --- |
| Katalógus-gyorsítótár találati aránya | Az első oldalas olvasások közül 2 az 5-ből | A lejárat és a listaváltozás is új lekérést kényszerít ki. |
| Stabil promptelőtag | 1 különböző előtag | A katalógus tartalma nem változott, ezért az újralekérés ugyanazokat a bájtokat jeleníti meg. |
| Előtag lekérési időbélyeggel | 5 különböző előtag | Egyetlen változó érték is megakadályozza a promptgyorsítótár újrafelhasználását, még gyorsítótár-találat esetén is. |

Az alacsony katalógus-találati arány nem feltétlenül akadályozza meg a promptgyorsítótár újrafelhasználását, a
magas találati arány pedig nem garantálja azt. Gyakorlat: a modellnek szánt szöveget kizárólag
a katalógus tartalmából, stabil sorrendben állítsd elő, és hagyd ki az időbélyegeket és a kérések
azonosítóit a promptelőtagból. A promptgyorsítótárazás a modell szolgáltatójának feladata,
nem az MCP-é, és ez a labor nem hív meg modellt, illetve nem méri a szolgáltató gyorsítótárát.

### Bizonyítsd be, hogy az elkülönítési teszt el tud bukni

Gyakorlat: miután megírtál egy elkülönítési tesztet, rontsd el az általa védett kódot, és
ellenőrizd, hogy a várt okból bukik-e el a teszt. A
[client.py](../../../../04-PracticalImplementation/caching/client.py)fájlban állítsd be, hogy a `cache_partition()` return the same string for
minden kontextust, majd futtasd:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob most Alice gyorsítótárazott profilját kapja meg, ezért a teszt elbukik. A kimenet
ezt tartalmazza:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Vond vissza a módosítást, és folytatás előtt futtasd újra a tesztet. Az a teszt, amely egy állandó
partícióval is sikeres, nem bizonyítja, hogy a hívók elkülönülnek.

## Viselkedés ellenőrzése

A [gyorsítótártesztek](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) valódi SDK
klienseket futtatnak ezzel a kiszolgálóval szemben. Várakozás helyett tesztórát használnak. Ellenőrzik, hogy:
a következők teljesülnek:

- A lista gyorsítótárazási jelzése pontosan addig érvényesül, amíg le nem telik a `ttlMs` értéke; ezután újra megtörténik a lekérés.
- A folytatási oldalak mindig eljutnak a kiszolgálóhoz, az elavult kurzor pedig érvényteleníti a
  gyorsítótárazott első oldalt.
- `ttlMs: 0`, `refresh`és `bypass` a fenti táblázatban leírtak szerint működnek.
- Megosztott tároló esetén egy második alany újra lekéri a privát eredményeket. Ha mindkét kliensen engedélyezve van a
  `share_public` beállítás, a nyilvános eredmények újra felhasználhatók, de
  a privátak nem.
- Ugyanaz az alany csak ugyanazzal az engedélyezési kontextussal használja újra a privát bejegyzést. A szűkített hatókör, a lecserélt hitelesítő adat, a megváltozott szabályzatverzió
  vagy az eltérő bérlő mind új olvasást kényszerít ki, még akkor is, ha a
  beállítás engedélyezve van. `share_public=True`.
- A hideg, meleg és lejárt olvasások, az eltérő kurzorok, a hívóváltás, a listaváltozás, az erőforrás-frissítés és az MRTR-körök pontosan annyi kérést küldenek, amennyit a
  kérésszámokat tartalmazó táblázat megad.
  [A](#count-the-requests-that-reach-the-server).
- promptelőtag stabilitását a katalógus-gyorsítótár találati arányától külön mérjük:
  öt körön keresztül egy előtag van, miközben közülük csak kettőnél van gyorsítótár-találat.
- A dokumentált kliens kiírja a korábban bemutatott kimenetet.

A [lapozási tesztek](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) ellenőrzik, hogy
az üres kurzort és a meg nem adott kurzort külön kezeljük.

Ebből a könyvtárból futtasd a Python-tesztcsomagot:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

A TypeScriptben futó azonos forgatókönyvekhez kövesd a
[TypeScript-port](typescript/README.md).

## További tanulás

**Ellenőrizd:** Egy kiszolgáló ezt adja vissza: `ttlMs: 300000` öt `tools/list`. Kell-e a
kliensednek `tools/list` ötpercenként hívnia? Nem. A TTL határozza meg, hogy a kliens másolata
meddig marad friss. Akkor kérdezd le újra, amikor legközelebb szükséged van a listára, és a
másolat már elavult.

Ezután tanuld meg, hogyan váltják fel a változási események a lekérdezéseket az
[előfizetésekről szóló leckében](../../03-GettingStarted/19-subscriptions/README.md), vagy
térj vissza a [gyakorlati megvalósításhoz](../README.md).

## Forrás eredete

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`és `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` és `@modelcontextprotocol/server@2.4.0`
  a [TypeScript-port](typescript/README.md).
- [Gyorsítótárazási specifikáció](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  és a [2026-07-28-os változásnapló](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Lapozási specifikáció](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->