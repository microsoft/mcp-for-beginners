# Valós idejű adatok feldolgozása MCP-n keresztül

> Ez a lecke a következőket veszi célba: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

A futtatható példák Pythonban készültek **3.13.17** és `mcp` **2.3.0** a
[requirements.txt fájlból](../../../../05-AdvancedTopics/requirements.txt).

**5. szakasz · Haladó · Becsült idő: 60–120 perc**, a beállítás, letöltések
és a felhő kiépítése nélkül. Végezze el a következőt: [09. modul](../../09-CaseStudy/README.md)
és készítse elő a [helyi tesztkörnyezetet](../README.md#run-and-validate).
Az üzenetközvetítő olyan szolgáltatás, amely eseményeket fogad és továbbít az alkalmazások között.
A Pulsar-előfizetés határozza meg, hogyan osztják meg a fogyasztók az üzeneteket, és hogyan nyugtázzák azokat.
A szerver által küldött események ((SSE)) lehetővé teszik, hogy a szerver eseményeket küldjön HTTP-n keresztül.

## Tanulási célok

- Különböztesse meg az üzenetközvetítő adatfolyamát az MCP-válasz adatfolyamától.
- Dolgozzon fel egy korlátozott eseményköteget kéréshez kötött előrehaladás-jelentéssel.
- Alkalmazzon visszanyomási, megszakítási, sorrendezési és visszajátszási szabályzatokat.
- Válasszon egy feladatkezelő, egy előfizetés és a kérés előrehaladás-jelentése közül, és
  állítsa helyre mindegyiket hiba esetén.
- Tervezzen Kafka-/Pulsar-integrációt egy együttműködő MCP-végpont mögött.

## A példa futtatása

Kezdje ezzel: `stream_observations` a
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Ez 1–10
szintetikus megfigyelést dolgoz fel, mindegyik után jelenti az előrehaladást, majd visszaad egy végső
strukturált eredményt. A szintetikus értékek explicit tesztadatok, nem pedig
éles környezetben használt tartalékmegoldások arra az esetre, ha az üzenetközvetítő meghibásodik.

A következőtől: `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

A teszt a hivatalos SDK-n keresztül hívja meg a kódot, ellenőrzi a megfigyelések sorrendjét és a
három előrehaladási frissítést, továbbá ellenőrzi a végső `resultType: "complete"`.
A kliens kimenetében keressen egy eredményt, amely három megfigyelést tartalmaz
sorozatértékekkel `0`, `1`, valamint `2`. Ha a Python-importálás sikertelen, aktiválja a
környezetet a [modul beállítása](../README.md#run-and-validate).
A [várólista-adapter](../../../../05-AdvancedTopics/samples/queue_transport.py) korlátozott méretű
egyelemű várólistákat és determinisztikus átviteli erőforrás-felszabadítást mutat be.

## Három különböző adatfolyam

| Adatfolyam | Cél | Élettartam |
| --- | --- | --- |
| Üzenetközvetítő témája | Tartós események és ellenőrzőpontok | Az MCP-től független |
| Eszközválasz/előrehaladás-jelentése | Egy művelet munkájának jelentése | Az adott kérés |
| `subscriptions/listen` | Kifejezetten kért változásértesítések | Egyetlen POST-adatfolyam |

Ne küldjön tetszőleges telemetriai adatokat MCP-erőforrás-változási értesítésként, és ne tartson
nyitva örökké egy eszközkérést általános üzenetközvetítő-előfizetésként. Tegyen közzé korlátozott
lekérdezéseket, pillanatfelvételeket vagy a szerver által létrehozott kurzorkezelőket, amelyek megfelelnek az
alkalmazásnak. A kezelőknek le kell járniuk, visszavonhatóknak kell lenniük, és minden használatkor engedélyezni kell őket.

Az MCP-ben nincs kapcsolatszintű inicializálás vagy protokoll-munkamenet. Ha megszakad egy
válaszadatfolyam, elveszik a folyamatban lévő kérés; a jelenlegi Streamable HTTP nem folytatja
az adatfolyamot SSE-eseményazonosítókkal vagy `Last-Event-ID`segítségével. Az alkalmazáskurzor lehetővé teheti a szándékos visszajátszást,
de ez nem jelenti az átviteli kapcsolat folytathatóságát.

## Kérdezz rá később, szólj, ha változik, vagy mondd el, hogyan halad

Ha a kliens nem tud egyszerűen megvárni egy választ, akkor háromféle
kérdést tehet fel. Az MCP 2026-07-28 mindegyikre más mechanizmussal válaszol, és mindegyik
másképp hibásodik meg. A kérdés alapján válasszon, ne a
„adatfolyam” szó alapján:

| Minta | MCP-mechanizmus | Használt adatfolyam | Ki indítja el | Mi történik hiba esetén | Mi a kliens következő lépése | Gyakorlat |
| --- | --- | --- | --- | --- | --- | --- |
| **Kérdezz rá később** | A Tasks-bővítmény, `io.modelcontextprotocol/tasks`. Ez egy béta bővítmény, amelyet külön engedélyezni kell, nem része az alapprotokollnak. Egy hívás feladatkezelőt ad vissza; ezután használja a következőket: `tasks/get`, `tasks/update`, és `tasks/cancel`. | Egyik sincs nyitva tartva. Minden lekérdezés rövid kérés, saját válasszal. | A kliens deklarálja a bővítményt. A szerver kérésenként dönti el, hogy visszaad-e kezelőt. | Egy másik hívó `tasks/get` értéke `-32602`. Egy `tasks/cancel` nyugtázása akkor történik meg, amikor a feladat még `working`. | A feladatazonosítót tartós tárhelyen tárolja, és kérdezzen le `pollIntervalMs` gyakorisággal, amíg a feladat el nem ér egy végállapotot. | [Tasks-gyakorlat](../mcp-tasks/README.md#run-the-lab) |
| **Szólj, ha megváltozik a katalógus** | Alapvető `subscriptions/listen`, például a következő szűrőkkel: `toolsListChanged` vagy `resourceSubscriptions`, nyugtázással és az előfizetés-azonosítóval megjelölt értesítésekkel. | A figyelési kérés saját, hosszú élettartamú válaszadatfolyama. | A kliens az általa kért értesítéstípusok megadásával. | Az adatfolyam egy `subscriptions/listen` eredmény nélkül ér véget. A leállás alatt bekövetkezett változásokat nem játssza vissza a rendszer. | Kezdje újra a figyelést új kérésazonosítóval, várja meg az új nyugtázást, majd olvassa be újra a szükséges adatokat. | [Előfizetési gyakorlat](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Mondd el, hogyan halad ez a kérés** | Alapvető `notifications/progress`, amelyet a kérés által küldött `progressToken` értékkel párosít a rendszer a `_meta`. | kérés egyetlen válaszadatfolyamában. | A kliens egy `progressToken`küldésével. A szerver dönti el, hogy jelent-e előrehaladást. | A válasz elveszik, miután az előrehaladás elérte a 2/2-t. Semmi sem folytatja az adatfolyamot, és a válasz sem érkezik meg újra. | Olvassa be újra az eredmény megismeréséhez, vagy küldjön új kérést új kérésazonosítóval. Írási művelethez küldjön műveletkulcsot. | [Előfizetési gyakorlat, hívás adatfolyama](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Ezeket együtt is használhatja. Az előfizetési gyakorlat nyitva tart egy figyelési adatfolyamot,
miközben olyan eszközt hív, amely előrehaladást jelent; a kliens pedig megkülönbözteti a kettőt
a következők alapján: `subscriptionId` és `progressToken`.

### A nyomkövetések rögzítése és ellenőrzése

Az alábbi hibanyomkövetések a gyakorlatok saját szerverkódjának valódi futtatásaiból származnak,
nem kézzel írt példák. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) külön Python-folyamatban futtatja
az egyes forgatókönyveket, rögzít minden üzenetet, és egy hibát idéz elő. A következőtől:
, futtassa: `05-AdvancedTopics/mcp-realtimestreaming/traces`parancsot:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` újra lefuttatja mindkét gyakorlatot, és összehasonlítja az új rögzítést a mentett
tesztadatokkal. A következőket írja ki: `Checked 3 fixtures: a fresh capture of each lab matches.`
Futtassa a parancsfájlt `--check` nélkül, ha nem akarja frissíteni a tesztadatokat a gyakorlat módosítása után.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) csak a mentett tesztadatokat olvassa be, így
nem igényel hálózatot. A végén ezt írja ki: `Ran 19 tests` és `OK`, továbbá minden teszt
az általa ellenőrzött állításról kapta a nevét, például
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Minden részlet egy sorra tömörítve jeleníti meg az üzeneteket:

- `->` a kliens-szerver irányt jelöli, `<-` a szerver-kliens irányt jelöli, `XX` pedig olyan szerverüzenet,
  amelyet a tesztátjátszó eldobott.
- `#` A sorok azt mutatják, mit látott a kliensalkalmazás, vagy milyen lépést tett a gyakorlat.
- A részletekből kimarad `jsonrpc`, a kérésenkénti `_meta` (protokollverzió,
  a kliens adatai és képességei), a gyorsítótárra vonatkozó tippek, a TTL-ek, a feladat időbélyegei,
  `isError: false`, a tartalom `type`, valamint az erőforrás `uri` és `mimeType` mezője
  az olvasási eredményekben. Kimaradnak továbbá a `server/discover` és `tools/list`
  üzenetváltások is. Megmarad viszont `progressToken` és az előfizetés-azonosító. A tesztadatok
  minden üzenetet tartalmaznak, az `test_readme_excerpts_come_from_the_fixtures`
  pedig minden részletsort ellenőriz velük szemben.

### Hibanyomkövetés: kérdezz rá később

Forrás: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
rögzítve a [Python Tasks-gyakorlatból](../mcp-tasks/solution/python/README.md)
memórián belüli Streamable HTTP-n keresztül. Minden `->` és `<-` pár egy POST-kérésből és annak
HTTP-válaszából áll. Alice és Bob különálló kliensek saját bearer
tokenekkel, ezért mindkettő az 1-es kérésazonosítóval kezd, a `server/discover`. `<taskId>`
helyettesíti a véletlenszerű feladatazonosítót, a tesztadatok pedig soha nem rögzítik az `Authorization`
fejlécet.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**Amit bemutat:** a feladatkezelő nem hitelesítő adat, és a megszakítás
nyugtázása nem jelenti a munka végét. Bob kérése elutasításra kerül, Alice feladata pedig
marad, `working` amíg egy későbbi lekérdezés nem mutatja a következőt: `cancelled`.

Egy `tasks/get` válaszban a `resultType: "complete"` magát a választ írja le,
a `status` pedig a feladatot. Ezek a szabályok a következőből származnak:
[Tasks-specifikáció](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Feladat megszakítása](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  „Siker esetén a szerver **KÖTELES** üres
  eredménnyel nyugtázni a kérést.” A feladat megfigyelhető állapota "**MARADHAT** a `working` (vagy valamely másik
  nem végleges állapotban) a nyugtázást követően.” „A megszakítás
  **együttműködésen alapul.**: A kérés jelzi a szándékot, a szerver pedig eldönti, hogy
  mikor teljesíti azt.”
- [Biztonsági megfontolások](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  „A szerverek **KÖTELESEK** minden, feladattal kapcsolatos kérésnél elvégezni a hitelesítési és engedélyezési
  ellenőrzéseket, hogy megbizonyosodjanak arról, a kliens hozzáférhet-e az adott
  feladathoz.”
- [Feladat lekérdezése](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  „Az ügyfeleknek **AJÁNLOTT** a feladatazonosítókat tartós tárhelyen tárolniuk, hogy a lekérdezés
  összeomlás vagy újraindítás után is folytatható legyen.”

Érvénytelen vagy nem létező `taskId`esetén a specifikáció
[protokollhibái](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
szerint „a szerverek **KÖTELESEK** ezt a hibát visszaadni erre: `tasks/get`”, vagyis `-32602`. A
specifikáció nem határoz meg hibát arra az esetre, ha másik hívó feladatáról van szó. Ugyanezt a
`-32602` hibaértéket visszaadni a gyakorlat
[bevált módszere,](../mcp-tasks/README.md#practice-in-this-lab)így a hívó nem tudja
megállapítani, létezik-e másvalaki feladata. A specifikáció azt is lehetővé teszi, hogy a kliens abbahagyja a
lekérdezést, amint meghívja a következőt: `tasks/cancel`. Ha fontos az eredmény, folytassa a
lekérdezést: a munka ettől még befejeződhet `completed`.

### Hibanyomkövetés: szólj, ha megváltozik a katalógus

Forrás:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
rögzítve a [Subscriptions-gyakorlatból](../../03-GettingStarted/19-subscriptions/README.md)
a hivatalos SDK memórián belüli adatfolyamain keresztül, amelyek ugyanazokat az üzeneteket továbbítják, mint a
stdio. `A`, `writer`, valamint `B` három klienskapcsolat ugyanahhoz a szerverhez és
egy táblához tartozik. A kérésazonosítókat maga az SDK adja, semmi sincs maszkolva.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Amit bemutat:** az új figyelési adatfolyam új azonosítót és új
nyugtázást kap, de nem kapja meg a kimaradt változást. A kliens csak
`Missed during disconnect` a tábla újbóli beolvasásával értesül róla; a tábla
verziója 0-ról 1-re változott.

Ezek a szabályok a következő oldalról származnak:
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
oldal:

- [Nyugtázás](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  „A szervernek **KÖTELEZŐ** elküldenie `notifications/subscriptions/acknowledged` az előfizetés azonosítóját tartalmazó első üzenetként
  a `_meta` alatt
  `io.modelcontextprotocol/subscriptionId`".
- [Szabályos lezárás](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  az olyan átviteli kapcsolat, amely a befejező eredmény nélkül zárul le, „váratlan kapcsolatmegszakadást jelez, amelyet a kliens
  KIVÁLTHAT **a következő műveletet:** újracsatlakozás.” stdio esetén „a kliensnek
  KÖTELEZŐ **újraküldenie a** kérést az `subscriptions/listen` alatt,
  hogy újra létrehozza az előfizetéseit – a szerver nem őriz meg előfizetési állapotot
  az újracsatlakozások között.”

Az új adatfolyamban semmi sem kézbesíti újra a kimaradt változást, ezért a kliens az új
nyugtázás után az adatok újbóli beolvasásával zárkózik fel. A gyakorlat egyetlen erőforrás
frissítéseire iratkozik fel. A `toolsListChanged`, `promptsListChanged`, valamint a
`resourcesListChanged` szűrők ugyanazt a figyelési adatfolyamot, nyugtázást és
helyreállítást használják, de ez a nyomkövetés nem vizsgálja őket.

### Hibanyomkövetés: mondd el, hogyan halad ez a kérés

Forrás: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
rögzítve a Subscriptions-gyakorlat `import_tasks` és `add_task` eszközeiből
ugyanazokon a memórián belüli adatfolyamokon keresztül. A `C` kapcsolaton már nyitva van a figyelési adatfolyam. A
`listen-1` átjátszó két választ dob el: a `import_tasks` utáni
eredményt, miután mindkét előrehaladási értesítés megérkezett, valamint a kulccsal ellátott `add_task`válaszát. Az SDK
egy másodperces időkorlátja ekkor a következőt jelenti: `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Amit bemutat:** az előrehaladás elérte a 2/2-t, de a válasz soha nem érkezett meg, ezért
a folyamatjelzés azt mondta az ügyfélnek, hogy a munka folyamatban van, nem pedig azt, hogyan végződött. Az ügyfél
az importálás eredményét az olvasással tudja meg, az írást pedig új kérésként próbálja megismételni
(a 4-es azonosítóval, nem a 3-assal) ugyanazzal a műveleti kulccsal, amelyet a szerver nem alkalmaz
kétszer.

Ezek a szabályok a specifikációból származnak:

- [Változásnapló, 4. jelentős változtatás](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „A kérésekhez kötött értesítések, például a `notifications/progress` és a
  `notifications/message` továbbra is az ahhoz a
  kéréshez tartozó válaszfolyamon továbbítódnak, nem pedig az `subscriptions/listen` adatfolyamon.”
- [Változásnapló, 9. jelentős változtatás](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „A megszakadt válaszfolyam miatt elvész a folyamatban lévő kérés; az ügyfeleknek **KELL**
  újraküldeniük azt új kérésként, új kérésazonosítóval.”
- [Folyamatjelzés](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „A folyamatjelzéseket **KELL** leállítani a befejezés után.”
- [Megszakítás](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio esetén: „Az ügyfélnek **KELL** küldenie egy `notifications/cancelled`
  értesítést, amely a kérésazonosítóra hivatkozik.” Streamable HTTP esetén: „Az
  SSE-válaszfolyam lezárása jelzi a megszakítást.”

Ezeken a memóriabeli adatfolyamokon – ahogy a stdio esetén is – a figyelési frissítés és a folyamatjelzés
közös csatornát használ; `subscriptionId` ezért `progressToken` tartsd őket külön. A
Streamable HTTP esetén a folyamatjelzés a `tools/call` POST saját SSE
válaszfolyamán haladna. `-32001` a Python SDK időtúllépési kódja, nem specifikációs hiba: a
változásnapló a `-32000` értékét `-32019` a megvalósításra bízza. A
`operation_key` argumentum a labor mérnöki gyakorlata, nem protokoll
funkció; lásd a [megbízhatósági kiegészítőket](../../08-BestPractices/reliability-sidecars/README.md).

## Kafka vagy Pulsar csatlakoztatása egy eszköz mögé

Tartsd meg a szabványos MCP-szervert nyilvános felületként, és használj belsőleg egy üzenetközvetítő
fogyasztót. Kafka esetén határozd meg a témakör/partícióinak jogosultságkezelését,
a fogyasztói csoportok tulajdonjogát, az eltolásértékek véglegesítését és a duplikátumok kezelését. Pulsar esetén
határozd meg a feliratkozás típusát, a nyugtázásokat, a negatív nyugtázásokat és az
újrakézbesítési szabályzatot. Ne engedd, hogy a modell által megadott témakörrel vagy feliratkozással megkerüljék
az engedélyezési listát.

Korlátozd a belső sorok méretét, és korlátlan memóriahasználat helyett alkalmazz visszanyomást.
Továbbítsd a határidőket és a megszakítást, az életciklus
lezárásakor pedig zárd be a fogyasztókat. Különítsd el az üzenet átvételének nyugtázását a sikeres feldolgozástól.
Csak akkor rögzíts biztonságos ellenőrzőpontot, ha az alkalmazás invariánsa teljesült.
Sem az MCP, sem az üzenetközvetítő nem garantálja automatikusan a mellékhatások pontosan egyszeri végrehajtását.

IoT esetén használd az esemény idejét, és számolj a későn érkező mérésekkel. Pénzügyi vagy működési
döntéseknél ne tekintsd a kis késleltetést a helyesség bizonyítékának; határozd meg az elavult adatokra és a
nem időrendben érkező adatokra vonatkozó szabályokat. Az elemzési feladatoknál különítsd el az újrajátszási/és visszatöltési munkaterhelést az
interaktív kérésektől, és védd a megosztott kvótákat.

## Korlátok tesztelése és bizonyítékok

Cseréld le a szintetikus megfigyeléseket előállító komponenst egy általad felügyelt üzenetközvetítőre, miközben megtartod
a korlátozott eszközfelületet. Teszteld a duplikált és nem időrendben érkező eseményeket, a fogyasztó
hibáját, a lejárt kurzort, a megszakítást és a megtelt belső sort. Mérd meg
a végpontok közötti eseménykort is, ne csak a kérés késleltetését.

A helyi példa az MCP határfelületét teszteli; nem bizonyítja az élő
Kafka- vagy/Pulsar-kapcsolatot, a tartós újrajátszást, a felhőbeli telepítést, az átviteli sebességet vagy egy
teljes eseményfeldolgozó platformot. Ezeket kiépített üzenetközvetítőkkel teszteld.

A hibanyomok memóriabeli átviteli csatornákat és hamis órát használnak. Nem mutatnak be
valódi hálózati megszakadást, a Streamable HTTP válaszfolyamának részleges
megszakadását a folyamatjelzés során, vagy a C# Tasks-labort.

## Ellenőrzés és összefoglalás

Egy eszközhívás folyamatjelző adatfolyama tartós üzenetközvetítő-feliratkozás?
Nem. Az az adott kéréshez tartozik; a tartós újrajátszás és az ellenőrzőpontok külön
alkalmazási és üzenetközvetítői kérdések. A helyi példa korlátozott méretű
szintetikus köteget dolgoz fel, nem élő eseményeket.

A szerver nyugtázta a `tasks/cancel`üzenetet. Leállt a munka? Nem
feltétlenül. A megszakítás együttműködésen alapul, ezért ha fontos az eredmény, folytasd a lekérdezést. Ha pedig megszakad a figyelési
adatfolyamod, indítsd újra a figyelést és olvasd be ismét az adatokat: az új
adatfolyam nem játssza újra azt, amiről lemaradtál.

## Mi következik

**Előző:** [webes keresés](../web-search-mcp/README.md) ·
**Következő:** [valós idejű webes keresés](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->