# Előfizetések és változási események

Ez a lecke a következőre készült: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tanuld meg, hogyan értesülhetsz a változásokról lekérdezések helyett. A kliens megnyit egy
`subscriptions/listen` adatfolyamot, megadja, milyen változások érdeklik, majd újra lekéri az
adatokat, de csak akkor, ha a szerver változásról értesít. Azt is megtanulod, mi a teendő, ha az
adatfolyam véget ér, mert az eseményeket nem játssza le újra a rendszer.

Gondolj az előfizetésre úgy, mint egy kézbesítési értesítésre. Nem ellenőrzöd folyamatosan
a bejárati ajtót. Megvárod az üzenetet, aztán odamész a csomagért. Ha ki volt kapcsolva a
telefonod, amikor újra bekapcsolod, egyszer ellenőrzöd az ajtót.

## Tanulási célok

- Nyiss meg egy `subscriptions/listen` adatfolyamot értesítési szűrővel.
- Ellenőrizd a jóváhagyott szűrőt és az előfizetésazonosítót.
- Kérdezd le újra az erőforrást, amikor `ResourceUpdated` esemény érkezik, és értsd meg, miért
  üríti ki előbb az SDK a gyorsítótárazott példányt.
- Tudd megkülönböztetni a szabályos lezárást a megszakadt adatfolyamtól.
- Iratkozz fel újra, és kérdezd le az adatokat, ha bármilyen okból véget ér az adatfolyam.
- Különböztesd meg a figyelő adatfolyamot a folyamatjelentést küldő külön hívástól,
  rögzített vezetékes nyomvonal segítségével.
- Próbálj újra egy olyan írást, amelynek elveszett a válasza, anélkül hogy kétszer hajtanád végre, egy
  alkalmazásszintű műveletkulcs segítségével.

## Előfeltételek

Végezd el [az ügyfélről szóló leckét](../02-client/README.md) és
[az állapot nélküli kérésekről szóló leckét](../17-stateless-core/README.md). A
[gyorsítótárazási labor](../../04-PracticalImplementation/caching/README.md) elmagyarázza a
`ttlMs` és `cache_mode`működését, amelyet ez a lecke használ.

| Nyelv | Futtatókörnyezet | Rögzített SDK-verzió | Útmutató |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-megoldás](solution/python/README.md) |

Nincs szükség felhő-erőforrásokra vagy modell-hitelesítő adatokra. A labor csak a stdio
átvitelt használja. A TypeScript- és C-# verziók itt nincsenek megvalósítva; hiányuk
nem bizonyítja az SDK korlátait.

## Az előfizetés működése

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

A kliens ezekkel a szűrőmezőkkel választja ki a kívánt eseményeket. Mindegyik
opcionális; ha kihagysz egyet, nem kapod meg az adott eseményt.

| Szűrőmező | A kliens által fogadott esemény |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` a felsorolt URI-khoz |

Az [előfizetésekről szóló specifikáció](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
a következő szabályokat határozza meg:

- A szerver **nem küldhet** olyan értesítéstípust, amelyet a kliens nem kért.
- A szervernek **először** el kell küldenie `notifications/subscriptions/acknowledged` az üzenetet.
  A szűrő az a részhalmaz, amelyet a szerver vállalt betartani. A kliensnek **érdemes**
  összevetnie azzal, amit kért.
- Az adatfolyam minden üzenete tartalmazza ezt:
  `io.modelcontextprotocol/subscriptionId` mezőben `_meta`. Az értéke a kérés
  JSON-RPC-azonosítója. Stdio használatakor a klienseknek `subscriptions/listen` a kérés azonosítóját kell használniuk ahhoz, hogy az értesítéseket az előfizetésükhöz rendeljék.
  **kell** használniuk, hogy az értesítéseket az előfizetésükhöz rendeljék.
- Egy kliens **több** előfizetést is fenntarthat egyszerre.
- Ha a szerver maga zár le egy előfizetést, **célszerű** az eredeti kérésre
  `subscriptions/listen` egy `complete` eredménnyel válaszolnia. Ez szabályos
  lezárás.
- Stdio használatakor újracsatlakozás után a kliensnek **újra el** kell küldenie a kérést
  `subscriptions/listen` . A szerver nem őriz meg előfizetési állapotot.

## A labor futtatása

Kövesd a [Python-megoldás README-fájlját](solution/python/README.md). A kliens
alfolyamatként indítja el a szervert, majd:

1. Beolvassa az üres táblát.
2. Feliratkozik a következő frissítésekre: `board://tasks`.
3. Hozzáad egy feladatot, megvárja az eseményt, majd újra beolvassa a táblát.
4. Meghívja a `import_tasks` függvényt folyamatjelentést küldő visszahívással, miközben a figyelő adatfolyam nyitva marad. A folyamatjelentés a hívással érkezik; egy változási esemény pedig a
   figyelő adatfolyamon.
   Érkezik.
5. Meghívja a `drain_subscriptions`függvényt, amely szabályosan lezár minden
   nyitott adatfolyamot, ahogyan például egy telepítés során történhet.
6. Hozzáad egy másik feladatot, miközben senki sem figyel.
7. Újra feliratkozik, majd kétszer olvassa be a táblát: egyszer a gyorsítótárból, egyszer pedig
   a következővel `cache_mode="refresh"`.

Várt kimenet, a szóközök összevonásával. Egy tábla `revision` értéke a feladatok
száma:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Kimenet | Mit mutat |
| --- | --- |
| `honored` | A szerver a teljes szűrőt elfogadta. Hasonlítsd össze a kéréseddel. |
| `board_after_event` | A tábla `ttlMs` értéke 60 másodperc, az olvasás mégis friss adatot adott vissza. Az SDK kiürítette a gyorsítótárazott táblát, mielőtt átadta volna az eseményt. |
| `import_progress` | `[done, total]` párok a következőtől: `notifications/progress`. Ezek a `import_tasks` híváshoz tartoznak, nem az előfizetéshez. |
| `import_event` | A köteg egy változási eseményt eredményezett a figyelő adatfolyamon. |
| `first_stream_end` | A ciklus hiba nélkül ért véget, tehát a szerver szándékosan zárta le az adatfolyamot. |
| `cached_board_revision` | A negyedik feladatot akkor adták hozzá, amikor senki sem figyelt. Nem érkezett esemény, ezért a gyorsítótárban továbbra is a 3. revízió szerepel. |
| `refetched_board` | Az újbóli feliratkozás után végzett új lekérés visszaadja az elmulasztott változást. |

## A figyelő adatfolyam és a hívási adatfolyam megkülönböztetése

Az előfizetés és a folyamatjelentést küldő hívás külön kérés, és mindegyiknek
saját üzenetei vannak. Ne keverd össze őket:

| Ezt szeretnéd tudni | Kérj így | Az üzenetek ezt tartalmazzák |
| --- | --- | --- |
| „Értesíts, ha megváltozik a tábla” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`megegyezik a figyelő kérés azonosítójával |
| „Mondd el, hogyan halad ez a kérés” | Bármely kérés, amely tartalmazza ezt: `_meta.progressToken` | `params.progressToken`megegyezik a kérés által küldött tokennel |

Rögzítsd a tényleges forgalmat, és nézd meg. `--record` a szervert a következő mögött futtatja:
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), egy stdio-proxy mögött, amely
minden üzenethez egy-egy JSON-objektumot ír ki:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Ez a rögzített futásból származó részlet azt mutatja, ahogy a két adatfolyam egyetlen
stdio-kapcsolaton összefonódik, üzenetenként egy sorra sűrítve:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

Az ellenőrző hibásnak jelöli a nyomvonalat, ha a következőn kívüli kérés `server/discover` nem tartalmazza a
protokollverziót `2026-07-28`, ha a visszaigazolásból hiányzik az előfizetésazonosító, ha
egy frissítés nincs a figyelő kéréshez rendelve, ha a folyamatjelentést küldő
hívás újra felhasználja a figyelő azonosítóját, ha a folyamatjelentés előfizetés-azonosítót tartalmaz, vagy ha a
hívás nem ad vissza eredményt. A teljes nyomvonal utolsó sora gyakran egy hiba
a nyitott `listen-2` kérésre vonatkozóan, `-32000 Connection closed`: a kliens lezárta
a kapcsolatot anélkül, hogy előbb befejezte volna a figyelést.

A rögzítő bármilyen nyelvvel használható. Tedd a szerverparancs elé,
amelyet a kliensed elindít:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Elveszett írás újrapróbálása duplikálás nélkül

A 2026-07-28-as átviteli módok nem folytatják az elveszett válaszokat. Ha nem
érkezik meg a válasz, a kliens csak újra elküldheti a kérést, az újrapróbálás pedig egy **új
kérés lesz, új JSON-RPC-azonosítóval**. A protokoll nem tudja megmondani a kliensnek, hogy
az első próbálkozás lefutott-e már. Olvasásnál ez ártalmatlan. Írásnál viszont
kétszer is végrehajthatja a módosítást.

`add_task` egy opcionális `operation_key` 8–128 karakteres értéket fogad el. A
kliens minden egyes tervezett módosításhoz létrehoz egy kulcsot, és ugyanazt a kulcsot küldi el
a módosítás minden újrapróbálásakor. A szerver minden kulcshoz eltárolja az eredményt. Az ismételt kérés
ugyanazt az eredményt adja vissza, `Already applied: <original message>` és nem írja meg, illetve nem
teszi közzé újra.

A tesztek egy elveszett választ szimulálnak: a rögzítő átjátszó eldobja az első
`add_task` választ, ezért a kliens egy másodperc után időtúllépést jelez a következővel:
`MCPError(-32001, "Request 'tools/call' timed out")`, az SDK pedig elküldi a következőt:
`notifications/cancelled`. Az írás már megtörtént. A kliens ezután újrapróbálkozik:

| Újrapróbálás | A tábla ezután | Vezetéken küldött frissítések | Az újrapróbálás válasza |
| --- | --- | --- | --- |
| Kulccsal `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Kulcs nélkül | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> A Python SDK összevonja az azonos, még el nem olvasott eseményeket, ezért a
> figyelő adatfolyam mindkét futásban **egyetlen** eseményt adott át, noha a szerver kulcs nélkül kettőt küldött
> . Tekints az eseményre úgy, mint egy újralekérést jelző jelzésre, ne pedig változásnaplóra.
> A változásokat az adatokból vagy a vezetéken mért forgalomból számold, soha ne az átadott eseményekből.

Ezek mérnöki gyakorlatok, nem protokollszabályok:

- Az időtúllépés és a megszakadt kapcsolat után ugyanazzal a kulccsal próbálkozz újra. Ne
  próbáld meg csendben újra a hitelesítési vagy jogosultsági hibákat. Ha az eszköz eredménye
  `isError: true` értéket tartalmaz, a hívás lefutott; ne próbáld meg vakon újra.
- A megszakítás kérés, nem garancia. Előfordulhat, hogy a szerver befejezi az írást,
  mielőtt észleli a megszakítási kérést. `notifications/cancelled`.
- Ennek a táblának egyetlen felhasználója van, ezért a kulcsok táblaszintűek. Egy valódi szolgáltatás a kulcsokat a hívóhoz és az eszközhöz rendeli, megőrzési idő után lejáratja őket, és
  minden kulcsot az írással azonos tranzakcióban tárol el.
  minden kulcsot az írással azonos tranzakcióban tárol el.

## Az adatfolyamok mindenféle lezárásának kezelése

Az eseményeket soha nem játssza le újra a rendszer, ezért minden lezárás ugyanahhoz a helyreállításhoz vezet: iratkozz fel
újra, majd kérdezz le újra mindent, amire támaszkodsz, megkerülve a gyorsítótárazott példányt. A különbség
csak abban van, hogyan értesülsz az adatfolyam végéről.

| Hogyan ér véget | Mit tesz a Python SDK | Mit teszel te |
| --- | --- | --- |
| Szabályos lezárás: a szerver egy `complete` eredményt küld | A `async for` ciklus szabályosan véget ér | Ha készen állsz, iratkozz fel újra, majd kérdezd le ismét az adatokat |
| Megszakadt adatfolyam: a kapcsolat eredmény nélkül hibásodik meg | A ciklus hibát jelez `SubscriptionLost` | Szükség esetén csatlakozz újra, iratkozz fel, majd kérdezd le az adatokat |
| A kód kilép a `async with` blokkból | Az SDK megszakítja a `subscriptions/listen` kérést | Semmit, kivéve ha továbbra is szükséged van az eseményekre |
| Több mint 1024 olvasatlan esemény | Az SDK elveszettként zárja le az adatfolyamot, és hibát jelez `SubscriptionLost` | Olvasd el időben az eseményeket; iratkozz fel újra, és kérdezd le ismét az adatokat |

Ne hívd ismételten a következőt: `listen()` ha a kliens lekapcsolódott. A
[megszakadt kapcsolatot vizsgáló teszt](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) bemutatja
a helyreállítás lépéseit:

1. Észleld, amikor `SubscriptionLost` a szerver átviteli kimenete bezárul, és nem érkezik végső
   eredmény. `subscriptions/listen` nélkül.
2. Lépj ki a régi előfizetés és kliens kontextusából, hogy a hozzájuk tartozó feladatok felszabaduljanak.
3. Nyiss meg egy **új átviteli kapcsolatot és klienst**. A megosztott válasz-gyorsítótárban továbbra is lehet
   frissnek látszó, de elavult tábla; az újracsatlakozás nem teszi aktuálissá.
4. Küldd el újra a `subscriptions/listen` kérést, majd ellenőrizd az új visszaigazolást és szűrőt.
5. Olvasd be a táblát a következővel: `cache_mode="refresh"` az elmulasztott változások összeegyeztetéséhez.
6. A további eseményeket a szokásos módon kezeld. Az SDK minden esemény átadása előtt kiüríti a hozzá tartozó bejegyzést, ezért az ilyen olvasásokhoz nincs szükség
   erre. `refresh`.

A teszt a kapcsolat lecserélése közben memóriában tartja a táblát. EOF előidézéséhez bezár
egy SDK-memóriaadatfolyam-átvitelt, ahelyett hogy közvetlenül beiktatná a
`SubscriptionLost` vagy az első adatfolyamon a szabályos leürítési eszközt hívná meg.
Ezután módosítást hajt végre, miközben a kapcsolat megszakadt, bizonyítja, hogy az elmulasztott eseményeket nem játssza le újra a rendszer, majd helyreállítás után új frissítést kap. Ez egy determinisztikus
átviteli veszteséget vizsgáló teszt, nem TCP-hiba vagy alfolyamat-újraindításának tesztje.
átviteli veszteséget vizsgáló teszt, nem TCP-hiba vagy alfolyamat-újraindításának tesztje.

Éles helyreállítási ciklus esetén jelezd a kapcsolat megszakadását, alkalmazz korlátozott
visszalépést véletlenszerű késleltetéssel, és vedd figyelembe a megszakítást. Ne próbáld meg csendben újra a hitelesítési
vagy jogosultsági hibákat. Megosztott gyorsítótár újrafelhasználása előtt érvényesítsd újra a jogosultsági környezetet; a
gyorsítótár-particionálás [újracsatlakozás után is érvényes.](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
újracsatlakozás után is érvényes.

> [!TIP]
> Kérdezd le újra az adatokat *azután, hogy* az új adatfolyamot visszaigazolták, ne előtte. Ellenkező esetben előfordulhat, hogy egy változás
> a lekérés és a visszaigazolás között történik, és így elvész.

## A szerver megismerése

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) az alacsony szintű `Server` megoldást használja, így
hivatkozást tarthat fenn a figyelő kezelőjére:

- `InMemorySubscriptionBus` eseményeket továbbít egy folyamaton belül. `add_task`
  Közzéteszi a `ResourceUpdated(uri="board://tasks")` eseményt rajta, miután megváltoztatja a
  táblát.
- `ListenHandler(bus)` Kezeli a `subscriptions/listen`kérést. Elküldi a
  visszaigazolást, adatfolyamonként szűri az eseményeket, és minden kerethez hozzáadja
  az előfizetésazonosítót. `drain_subscriptions` Meghívja a `close()` metódust, amely
  elindítja az összes adatfolyam szabályos lezárását, de nem várja meg, amíg azok befejeződnek.
- A tábla eredménye ennyi ideig `ttlMs: 60000`. A kézbesített frissítési események lejárat előtt érvénytelenítik az ügyfél
  másolatát, de az elmulasztott események ezt nem teszik meg. Az újrahallgatás után frissíts.

`MCPServer` buszt és kezelőt hoz létre neked. Egy eszközből a következővel tehetsz közzé
`await ctx.notify_resource_updated(uri)` vagy
`await ctx.notify_tools_changed()`. Add át a `subscriptions=False` értéket a
`subscriptions/listen` kikapcsolásához.

A tábla és a busz memóriában van: a példaalfolyamat újraindításakor elvesznek a
feladatok. Használj tartós alkalmazástárolót, ha vissza kell állítanod az állapotot egy
szerver újraindítása után; az újbóli csatlakozás önmagában nem teszi tartóssá az adatokat.

A memóriabeli busz csak az ugyanahhoz a folyamathoz csatlakozó ügyfeleket éri el. Ha
több replikát futtatsz terheléselosztó mögött, adj át `MCPServer` vagy
`ListenHandler` egy `SubscriptionBus` közös közzététel-feliratkozásra épülő
szolgáltatást, hogy minden replika minden eseményt lásson.

## A működés ellenőrzése

A [`solution/python`](solution/python/README.md)könyvtárból futtasd a
`test_subscriptions.py`mappában található 14 tesztet. Valódi SDK-ügyfeleket használnak, és ellenőrzik, hogy:

- A nyugtázás tartalmazza a feliratkozás azonosítóját és a kért szűrőt.
- A frissítési esemény érvényteleníti a gyorsítótárazott táblát, ezért a következő olvasás már a szervert éri el.
- Feliratkozás nélkül a gyorsítótárazott tábla elavult marad, amíg le nem jár a TTL-je
  vagy frissíted.
- Az esemény csak azokra az adatfolyamokra jut el, amelyek szűrője illeszkedik rá.
- A szabályos lezárás hiba nélkül befejezi a ciklust; a második figyelés új
  azonosítót kap, az újbóli lekérés pedig visszaadja az elmulasztott módosítást.
- A transport EOF kivételt vált ki: `SubscriptionLost`. Egy új ügyfél és transport
  friss azonosítóval újra feliratkozik, frissíti a továbbra is gyorsítótárazott táblát, nem kapja meg az elmulasztott események visszajátszását,
  a későbbi frissítéseket pedig a szokásos módon megkapja.
- A `import_tasks` által közvetített előrehaladás tartalmazza a hívás előrehaladási tokenjét, de nem tartalmaz
  feliratkozási azonosítót, miközben a módosítási esemény a figyelési adatfolyamon érkezik.
- Az elveszett válasz utáni újrapróbálkozás új JSON-RPC-azonosítót használ. Műveleti kulccsal a
  táblán egy feladat szerepel, a vezetéken pedig egy frissítés halad át. Kulcs nélkül a
  táblán két feladat szerepel, a vezetéken pedig két frissítés halad át.
- A nyomkövetés-ellenőrző elutasítja az össze nem kapcsolt frissítést, a feliratkozási
  azonosítót tartalmazó előrehaladási üzenetet, valamint azt a kérést, amely megadja a `2025-11-25`.
- `add_task` elutasítja az üres címet és a nyolc karakternél rövidebb műveleti kulcsot; a
  karakternél rövidebb műveleti kulcsot; `import_tasks` elutasítja az üres köteget.
- A dokumentált ügyfél kiírja a korábban bemutatott kimenetet, a rögzített
  stdio-nyomkövetése pedig átmegy az ellenőrzőn.

## Mit vált fel

`subscriptions/listen` felváltja a `resources/subscribe`,
`resources/unsubscribe`és az önálló HTTP GET-eseményadatfolyamot. HTTP-n
minden figyelési kérés saját válaszadatfolyamot kap, az ügyfél pedig annak
lezárásával szakítja meg a kapcsolatot. Olyan kapcsolaton, amely egy korábbi protokollverzióban állapodott meg, a
Python SDK kivételt dob: `ListenNotSupportedError` és a régebbi
`subscribe_resource()` API-t ajánlja. Lásd a
[2026-07-28-as változásnaplót](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
és [a 2026-07-28-i változások leírását](../../01-CoreConcepts/mcp-2026-07-28.md).

## Források eredete

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, valamint
  `src/mcp/server/mcpserver/context.py`.
- A transportvesztést szimuláló tesztadat a következőt használja:
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Feliratkozások specifikációja](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Vissza a [modul tanulási útvonalához](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->