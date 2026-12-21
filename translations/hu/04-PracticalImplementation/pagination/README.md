# Lapozás és nagy eredményhalmazok

Ez a lecke a következőre épül: [MCP specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó. **Becsült idő:** 45–90 perc, a beállítás
és a letöltések nélkül. Használja a CPython `3.13.17` és a hivatalos `mcp` SDK-t `2.3.0`.

Kezdés előtt végezze el a [gyakorlati megvalósítás](../README.md) leckét, vagy
tudjon magabiztosan futtatni Python-klienst és -szervert a szabványos bemeneten/kimeneten keresztül
(`stdio`). A kurzor a szerver által megadott könyvjelző a következő oldalhoz; az
átlátszatlan kurzort a kliens értelmezés nélküli értékként kezeli.

Tanulja meg korlátozott méretű oldalak visszaadását, átlátszatlan kurzor továbbítását, a stabil sorrend megőrzését
és az érvénytelen kurzorok elutasítását. A futtatható
[szerver](../../../../04-PracticalImplementation/pagination/server.py) és [kliens](../../../../04-PracticalImplementation/pagination/client.py) a hivatalos SDK-t használja.

## Miért érdemes lapozást használni?

Egy teljes adatbázis vagy könyvtár visszaadása kimerítheti a memóriát, késleltetheti az első
hasznos választ, és túllépheti a kliens kontextus- vagy kéréskeretét. Egyszerre egy korlátozott méretű oldalt
kérjen le és dolgozzon fel.

Az MCP kurzoros lapozást támogat a következőkön: `tools/list`, `resources/list`,
`prompts/list`, valamint `resources/templates/list`. Egy oldal bejegyzéseket tartalmaz,
és ha van további oldal, `nextCursor`értéket is. A kliens pontosan ezt az értéket küldi el
`cursor` értékként a következő kérésben. Ha hiányzik vagy null értékű a `nextCursor` , a bejárás véget ér.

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

## A teljes példa futtatása

Ebben a könyvtárban használja a Python alábbi változatát: `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

A kliens elindítja saját alfolyamatát, és mind a tizenkét elem nevét kiírja JSON formátumban.
A tesztcsomag ezt a katalógust, egy üres kurzort használó tesztkörnyezetet, a gyorsítótárazási labort
és a gyakorlati Python-mintát is lefedi.
Keresse meg a `"items": ["Item 001", ... "Item 012"]` és a
`"supported_versions"` értéket, amely a következőt tartalmazza: `2026-07-28`. A pontos JSON-kimenet
egyetlen sorban jelenik meg. A korai leállításhoz nyomja meg a Ctrl+C billentyűkombinációt.

Ha a PowerShell blokkolja az aktiválást, használja közvetlenül az értelmezőt:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
majd `.\.venv\Scripts\python.exe client.py` és
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` a
telepítés után. Ha egy importálás sikertelen, ellenőrizze, hogy a telepítési parancs sikeresen lefutott-e
az aktív környezetben.

**Hibaelhárítás Windows rendszeren:** A felderítés akkor is időtúllépéssel végződhet, ha
`PYTHONUNBUFFERED=1`. Ha a kliens vagy a tesztek időtúllépés miatt leállnak, miközben erre várnak:
`server/discover`, ellenőrizze a Python és a `mcp` verzióját, jegyezze fel a hibát,
és ne feltételezze, hogy a katalógus bejárása megtörtént.

A katalógus nyilvános, változtathatatlan és szándékosan kicsi: tizenkét erőforrást
szolgáltat négyesével lapozva. Nem szemlélteti az adatbázis teljesítményét vagy
a jogosultságkezelést. Mindkét végpont helyi stdio-folyamat, nem távoli szolgáltatás.

## A megvalósítás megértése

### Szerveroldali visszahívási függvények

[server.py](../../../../04-PracticalImplementation/pagination/server.py) az alacsony szintű SDK `on_list_resources` visszahívási függvényét használja,
mert kifejezetten vezérelnie kell a lapozást. A visszahívási függvény olyan függvény, amelyet az
SDK egy kérés érkezésekor hív meg. Ez a függvény megkapja a lapozási
paramétereket, és egy `ListResourcesResult`értéket ad vissza. Az SDK hozzáadja a szerver
adatait és a gyorsítótárazási útmutatásokat: a privát jelzés azt jelenti, hogy az eredmény nem közös gyorsítótárba való,
a nulla élettartam pedig azt, hogy nem használható fel újra friss eredményként.

A szerver csak azokat a pontos könyvjelzőket ismeri fel, amelyeket a katalógus
verziójához kiadhat: `v1`. Tetszőleges bemenetet soha nem alakít át ellenőrizetlen listaeltolássá.
Az üres, hibás formátumú, tartományon kívüli vagy elavult kurzor eredménye `-32602`
(`Invalid Params`), nem pedig az első oldal csendes újraindítása. Ez a
szerver soha nem ad ki ilyen kurzort: `""`, ezért itt az üres kurzor egyszerűen olyan, amelyet nem
adott ki. Egy másik szerver kiadhatja ezt: `""` valódi kurzorként; lásd:
[Az üres és az elhagyott kurzor megkülönböztetése](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` csak az ugyanabban a katalógusban szereplő URI-kat oldja fel; ismeretlen
elem esetén az eredmény szintén `-32602`.

E könyvjelzők karakterláncos alakja nem része a kliens API-jának. A kliensek
nem értelmezhetik, nem növelhetik, és nem készíthetik el saját könyvjelzőiket.

### Kliensoldali bejárás

[client.py](../../../../04-PracticalImplementation/pagination/client.py) kiválasztja az aktuális protokollt, és elküldi ezt:
`server/discover` hogy megtudja, mit támogat a szerver. Az SDK emellett tárol egy
előre kitöltött felderítési eredményt, amikor egy verziót kiválasztanak. Ez a helyi eredmény
önmagában nem bizonyítja, hogy a szerver megkapta a kérést, ezért a kliens ellenőrzi és
felhasználja a tényleges választ.

A bejárás ezután:

1. Kurzor nélkül lekéri az első oldalt.
2. Feldolgozza a visszaadott bejegyzéseket, és beolvassa erőforrásaikat.
3. A következőt: `next_cursor` változatlanul visszaküldi.
4. Csak akkor áll le, ha nincs következő kurzor. Az ellenőrzés: `cursor is None`, így
   az üres karakterláncú kurzorral a bejárás folytatódik.
5. Az ismétlődő kurzort elutasítja a végtelen ciklus helyett.

A `iter_pages(client)` segédfüggvény ebben a fájlban: [client.py](../../../../04-PracticalImplementation/pagination/client.py) megvalósítja az 1.,
3., 4. és 5. lépést, és egyszerre egy oldalt ad vissza.

Ez az apró bemutató az olvasható kimenet érdekében összegyűjti tizenkét elem nevét.
Nagy adathalmazok esetén ehelyett a cikluson belül dolgozza fel vagy adja tovább az egyes oldalakat,
ne tartsa meg az összes bejegyzést. Az oldalak teljes számát, az eltelt időt és a további
erőforrás-olvasásokat is korlátozza az alkalmazás kereteinek megfelelően.

## Az üres és az elhagyott kurzor megkülönböztetése

A következő nélküli kérés: `cursor` az első oldalt kéri le. A következőt tartalmazó kérés:
`cursor: ""` azt az oldalt kéri le, amelyet a szerver az üres karakterlánccal nevezett meg.
Ezek különböző kérések, ezért kezelje őket különbözőképpen.

A [lapozási specifikáció](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
szerint:

- A klienseknek **KÖTELEZŐ** a kurzorokat átlátszatlan tokenként kezelniük.
- Az üres karakterlánc érvényes kurzor, ezért **TILOS** az eredmények
  végének tekinteni.
- A klienseknek **AJÁNLOTT** a hiányzó `nextCursor` értéket az eredmények végének tekinteniük.
- Érvénytelen kurzorok esetén **AJÁNLOTT** a következő kódú hibát visszaadni: `-32602`.
- A klienseknek **TILOS** rögzített oldalméretet feltételezniük.

A [gyorsítótárazási specifikáció](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
hozzáteszi, hogy a szervereknek **KÖTELEZŐ** ugyanazt a `cacheScope` értéket alkalmazniuk az összes válaszoldalon
egy adott listakérés esetén.

Gyakorlat: Pythonban hasonlítsa össze a kurzort ezzel: `None`. `if not cursor` és
`if cursor:` egyaránt úgy kezeli ezt: `""` mintha nem lenne több oldal, ezért a bejárás idő előtt leáll,
és észrevétlenül elhagyja a lista többi részét. TypeScriptben ezzel hasonlítsa össze:
`undefined` a logikai igazságérték vizsgálata helyett.

A [lapozási tesztek](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) egy kis
tesztszervert használnak, amelynek első `nextCursor` értéke `""`. Minden esetet
külön ellenőriznek:

| Teszt | Kérés | Mit bizonyít |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Nincs kurzor | A szerver az első oldalt adja vissza, és annak `nextCursor` értéke `""`, ami azt jelenti, hogy további eredmények következnek. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | A szerver a második oldalt adja vissza, nem az elsőt. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | A bejárás először nem küld kurzort, majd `""`, aztán `page-3`értéket küld, mind az öt elemet visszaadja, és minden oldal ugyanazt a `ttlMs` és `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Gyorsítótárazott első oldal, majd `cursor: ""` | Az SDK kliense csak a kurzor nélküli oldalt tárazta gyorsítótárba. A `""` kérés így is eljutott a szerverhez. |

A tesztek saját ellenőrzéséhez módosítsa ezt: `if cursor is None` ebben: `iter_pages` erre:
`if not cursor` és futtassa őket. A bejárási teszt sikertelen lesz, mert csak az első
oldalt kéri le. Utána vonja vissza a módosítást.

## Kurzorstratégia kiválasztása

| Adatok | Megfelelő megközelítés | Fontos korlát |
| --- | --- | --- |
| Változtathatatlan katalógus | Pontos, verziózott könyvjelzők | Az elavult verziók elutasítása |
| Változó tábla | Stabil kulcs és holtversenyfeloldó érték | A beszúrási/törlési viselkedés meghatározása |
| Adott időpontra rögzített pillanatképjelentés | Pillanatkép-azonosító és utolsó kulcs | A megőrzött pillanatképek lejáratása |
| Privát lekérdezés | Védett és a hívóhoz kötött állapot | Minden oldalnál a jogosultság újraellenőrzése |

Ha a sorok rendezési értéke azonos, a holtversenyfeloldó egy további egyedi érték,
például egy elemazonosító, amely következetes sorrendet biztosít.

Az átlátszatlan nem jelent titkosítottat vagy kitalálhatatlant. A kurzor nem hitelesítés,
és nem jogosít fel egy elem olvasására. A Base64 szövegként ábrázolja az adatokat, és könnyen
visszafejthető; nem titkosítás. A Base64 önmagában sem integritást, sem
bizalmasságot nem biztosít. Érzékeny adatok esetén minden kurzorállapotot kössön az ellenőrzött
hívóhoz, a lekérdezéshez, a rendezési sorrendhez, az adathalmaz verziójához és a lejárathoz. Utasítsa el a manipulált vagy
lejárt állapotot, és ne helyezzen titkokat a kurzorokba.

Adatbázisoknál a rendezést, szűrést és oldalméret-korlátozást az adatforrásnál alkalmazza.
Az összes sor betöltése és utólagos szeletelése nem oldja meg a memóriaterhelést.
Ne feltételezze, hogy egy könyvtár bejárási sorrendje stabil marad az oldalkérések között.

## A működés ellenőrzése

A [protokolltesztek](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) tényleges SDK-
klienseket és alfolyamatokat használnak. Ellenőrzik, hogy:

- Mindhárom oldal korlátozott méretű, rendezett, teljes és átfedésmentes.
- Az utolsó oldalon nincs folytatási kurzor.
- Az első oldal ismételt lekérése determinisztikus.
- Az érvénytelen és elavult kurzorok hibát okoznak a sikeresnek látszó oldal visszaadása helyett.
- A listázott erőforrások olvashatók; az ismeretlen erőforrások hibát okoznak.
- Az aktuális eredménytípusok és gyorsítótármezők jelen vannak.

A [lapozási tesztek](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) külön ellenőrzik
az elhagyott és az üres karakterláncú kurzorokat, a következő részben leírtak szerint:
[Az üres és az elhagyott kurzor megkülönböztetése](#tell-an-empty-cursor-from-an-omitted-one).
Ebben a könyvtárban futtassa mindkét fájlt:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Az [Inspector CLI beállítása](../README.md#inspector-cli-setup)után futtassa:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Az Inspector listázó parancsa automatikusan követheti a kurzorokat, és megjelenítheti mind
a tizenkét bejegyzést. Az egyes négybejegyzéses oldalak vizsgálatához használja az SDK-teszteket.

## További tanulás

**Ellenőrzés:** Miért kell a kliensnek ezt: `nextCursor` változatlanul visszaküldenie? A könyvjelző jelentését
a szerver határozza meg; létrehozásával vagy módosításával a kliens rossz
oldalt választhat ki, vagy érvénytelen kurzorra utaló hibát okozhat.

Bejárt három korlátozott méretű oldalt, és megtanulta, hogy a kurzor nem
jelent jogosultságot. Térjen vissza a [gyakorlati megvalósítás](../README.md)részhez, vagy
folytassa a [bevált gyakorlatokkal](../../08-BestPractices/README.md) és az
[esettanulmányokkal](../../09-CaseStudy/README.md). A kontextuskezelés mélyebb megismeréséhez
tekintse meg az opcionális [kontextustervezési](../../05-AdvancedTopics/mcp-contextengineering/README.md) leckét.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->