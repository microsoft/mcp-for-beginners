# Tasks-bővítmény: feladatot adjon vissza, ne promise-t

Ez a lecke a következőre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Egyes eszközhívások hosszabb ideig tartanak, mint amennyit egy kliensnek várnia kellene. A Tasks
bővítménnyel a szerver egy `tools/call` eredmény helyett egy feladatkezelőt adhat vissza.
A kliens elmenti a kezelőt, bontja a kapcsolatot, majd később újra rákérdez.
Újraindítás után is rákérdezhet.

Gondoljon a feladatra úgy, mint egy ruhatári jegyre. Leadja a kabátját, és kap egy
jegyet ahelyett, hogy a pultnál várna. Elmehet, később visszatérhet, és csak a
jeggyel érdeklődhet, hogy elkészült-e a kabátja. A jegy azonban nem bizonyítja, hogy
a kabát az öné, ezért az alkalmazott azt is ellenőrzi, hogy ki ön.

> [!IMPORTANT]
> A Tasks hivatalos MCP- **bővítmény**, és nem része az alapprotokollnak. A
> [bővítmények áttekintése](https://modelcontextprotocol.io/extensions/overview)
> a következőként sorolja fel: **béta**, a Core felé vezető úton (2026-12-04-i ellenőrzés; az oldal
> nem ad meg dátumot a szakaszhoz). A kliensek és szerverek csak az egyeztetést követően használják.
> A Python SDK 2.3.0 nem tartalmaz beépített Tasks-megvalósítást.
> Csak a régebbi, 2025-11-25-ös kísérleti feladattípusokat támogatja. Ez a labor
> magát a bővítmény vezetékes protokollját valósítja meg az SDK bővítmény-
> hookjainak használatával: `Extension` és `MethodBinding` a szerveren, valamint `ClientExtension`
> és `ResultClaim` a kliensen.

## Tanulási célok

- Iratkozzon fel a `io.modelcontextprotocol/tasks` bővítményre kérésenként, és mutassa meg, hogy egy
  szerver soha nem használja a Taskst olyan kliensnél, amely nem iratkozott fel rá.
- Kezelje egy eszköz mindkét eredményformáját: az azonnali `CallToolResult` eredményt
  és a `CreateTaskResult` eredményt a következővel: `resultType: "task"`.
- Mentsen el egy feladatkezelőt, indítsa újra a klienst és a szervert, majd ugyanazt a
  kezelőt kérdezze le a befejezésig a következővel: `tasks/get`.
- Tartsa tiszteletben a szerver által javasolt `pollIntervalMs`értéket, és használjon exponenciális várakozási időt
  véletlenszerű eltéréssel, ha a szerver nem javasol ilyet.
- Válaszoljon egy feladat futás közben érkező bemeneti kérésére a következővel: `tasks/update`.
- Olvassa be a végállapotú eredményeket és hibákat, és kezelje a `tasks/cancel` értéket kérésként,
  ne garanciaként.
- Tagadja meg egy feladatkezelő hozzáférését egy másik hívótól.
- Alkalmazza a SEP-2133 által meghatározott általános bővítmény-egyeztetési szabályokat bármely
  bővítményre, ne csak a Tasksre.

## Előfeltételek

Végezze el a [állapot nélküli kérések](../../03-GettingStarted/17-stateless-core/README.md),
[több oda-vissza üzenetváltást igénylő kérések](../../03-GettingStarted/18-multi-round-trip/README.md),
és [speciális protokollfunkciók](../mcp-protocol-features/README.md)leckét. A
több oda-vissza üzenetváltást bemutató lecke ismerteti a következőket: `inputRequests` és `inputResponses`, amelyeket a
Tasks is felhasznál.

| Nyelv | Futtatókörnyezet | Rögzített SDK-verzió | Útmutató |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-megoldás](solution/python/README.md) |

Nincs szükség felhő-erőforrásokra vagy modellhitelesítő adatokra. A bemutató a
stdio átvitelt használja. A tesztek a szervert Streamable HTTP-n keresztül, memóriában, két bemutatóhívóval is futtatják.
Szánjon rá körülbelül 60–75 percet.

## Tudja, mikor érdemes feladatot használni

Több MCP-funkció is foglalkozik azzal, hogy „ez eltart egy ideig”. Különböző
kérdésekre adnak választ.

| Mechanizmus | Milyen kérdésre ad választ | Meddig tart |
| --- | --- | --- |
| Folyamatjelzések | „Hogy halad ez a kérés?” | Csak addig, amíg a kérés válaszfolyama nyitva van. Lásd: [speciális protokollfunkciók](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Feliratkozások | „Értesítsen, ha megváltozik a katalógus.” | Csak addig, amíg egy `subscriptions/listen` adatfolyam nyitva van. Lásd: [feliratkozások](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | „Később újra rákérdezek.” | A szerver tárolja a feladat állapotát, így az a kapcsolat megszakadása után is megmarad, amíg le nem jár a TTL. |
| Idempotenciakulcs vagy műveletkulcs | „Ezt már végrehajtotta?” | Amíg az alkalmazás tárolja. Ez alkalmazástervezési döntés, nem MCP-funkció. |

Az idempotenciakulcs megakadályozza, hogy az újrapróbált hívás megismételjen egy mellékhatást. Egy eszköz által szövegként visszaadott
feladatazonosító egyszerű tartalom egy szokásos eredményben. Mindkét
esetben egy általános MCP-kliens nem tudja lekérdezni az eredményt, és a szerver
nem ad vissza `resultType: "task"`értéket. A Tasks esetében maga a protokoll határozza meg a
kezelőt, a lekérdezési módot, a bemenetváltást és a végállapotokat, így
bármely, a bővítményt támogató kliens nyomon követheti a feladatot.

## Bővítmény egyeztetése

A bővítményekre ugyanazok a szabályok vonatkoznak, függetlenül attól, melyiket használja. A
[verziókezelési oldal](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
ezt írja:

- A bővítményazonosítóknak **KÖTELEZŐ** követniük a `_meta` kulcsok elnevezési szabályait, kötelező
  előtaggal. Egy önmagában álló, például `tasks` azonosító érvénytelen.
- Ha az egyik fél támogat egy bővítményt, a másik viszont nem, akkor a támogató
  félnek **KÖTELEZŐ** visszatérnie az alapprotokoll viselkedéséhez, vagy a kérést megfelelő
  hibával elutasítania.
- A bővítményeknek **AJÁNLOTT** dokumentálniuk a várt tartalékviselkedést.

[A SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) hozzáteszi, hogy
a gyártói előtagnak **AJÁNLOTT** fordított tartománynevet használnia, például
`io.modelcontextprotocol` vagy `com.example`. A hivatalos bővítmények a
`io.modelcontextprotocol` előtagot használják.

A 2026-07-28-as verzióban nincs kézfogás, ezért az egyeztetés minden kérésnél megtörténik.
A kliens a kérelem `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

részében hirdeti meg a bővítményt. A szerver ugyanazt az azonosítót hirdeti meg a `capabilities.extensions` következő helyen:
az `server/discover` eredményében. Az érték `{}` jelentése: „támogatott, beállítások nélkül”.

Ez a labor a tartalékviselkedést így dokumentálja:

| A kliens nem jelzi a Taskst, és meghívja a következőt: | A szerver... | Miért |
| --- | --- | --- |
| `generate_report` | Szinkron módon futtatja a jelentést, és egy szokásos, teljes eredményt ad vissza. | Az alapprotokoll szerinti működésre való visszatérés beválik, így a szerver fokozatosan visszavesz a funkcionalitásból. |
| `generate_report` a következővel: `require_approval: true` | A következő hibát adja vissza: `-32021` a következővel: `data.requiredCapabilities.extensions`. | A futás közbeni jóváhagyáshoz feladat szükséges, ezért a szervernek el kell utasítania a kérést. |
| `tasks/get`, `tasks/update`vagy `tasks/cancel` | A következő hibát adja vissza: `-32021`. | A Tasks specifikációja ezt írja elő azoknál a klienseknél, amelyek nem jelezték a bővítményt. |

Az SDK az előtagra vonatkozó szabályt is érvényesíti. Egy `Extension` alosztály definiálása
előtag nélküli azonosítóval `TypeError` hibát okoz, amint a Python beolvassa az
osztályt.

## A feladat működése

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

A feladat mindig az öt állapot egyikében van.

| Állapot | Végállapot | Mit `tasks/get` tartalmaz |
| --- | --- | --- |
| `working` | Nem | `pollIntervalMs` ha a szerver javasol ilyet |
| `input_required` | Nem | `inputRequests`, az összes függőben lévő kérést tárolva |
| `completed` | Igen | `result`, az eredeti kérés eredményét, akkor is, ha az `isError: true` |
| `failed` | Igen | `error`, a feladatot lezáró JSON-RPC-hibát |
| `cancelled` | Igen | Semmi egyebet |

## A labor futtatása

Állítsa be a [Python-megoldást](solution/python/README.md), majd futtassa ezt a parancsot a következő mappából:
`solution/python`:

```powershell
python -W error client.py
```

A kliens három különálló szerverfolyamatot indít stdio-n keresztül. Mindhárom ugyanazt az SQLite-fájlt használja.
Ilyen kimenet jelenik meg:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Kimenet | Mit mutat |
| --- | --- |
| `protocolVersion` | A kliens és a szerver a 2026-07-28-as verziót használta. |
| `withoutExtension` | Feliratkozás nélkül ugyanaz az eszköz szokásos eredményt adott vissza. Nem jött létre feladat. |
| `approvalWithoutExtension` | A feladat nélkül be nem fejezhető hívást a rendszer elutasította a következővel: `-32021`. |
| `handle` | Feliratkozás után a szerver egy feladatkezelőt adott vissza. A kliens elmentette, majd bontotta a kapcsolatot. |
| `input requested` | Egy új kliens, amely egy új szerverfolyamattal kommunikált, lekérdezte az elmentett kezelőt, és megállapította, hogy a feladat jóváhagyásra vár. |
| `resumed` | A jóváhagyás után a feladat ugyanazzal a jelentésszöveggel fejeződött be. |

### A vezetékes protokoll nyomkövetésének áttekintése

A Streamable HTTP-n keresztüli futás mentett változata itt található:
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Nyolc üzenetváltást mutat be: `server/discover`, a `tools/call` részt, amely egy
feladatot ad vissza, négy `tasks/get` lekérdezést, egy `tasks/update`részt, valamint a végső `tasks/get`.
Minden kérés tartalmazza a következőt: `io.modelcontextprotocol/protocolVersion: 2026-07-28`
itt: `_meta`. A feladatazonosítók helyére a következő került: `<taskId>`. Íme a lekérdezés, amely bemenetre váró feladatot talál:
a feladat bemenetre vár:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

Ez a részlet kihagy néhány mezőt, például a következőt: `createdAt`, `ttlMs`, a
bekérési kérés `requestedSchema`mezőjét, valamint a szerver `_meta`mezőjét. Figyelje meg, hogy az
`tasks/get` eredmény a következőt használja: `resultType: "complete"`. Csak a `CreateTaskResult`
mező a `tools/call` résznél használja a következőt: `"task"`.

A véglegesített nyomkövetés ellenőrzéséhez futtassa ezt: `python -W error wire_trace.py --check`
a következőből: `solution/python`.

## Ismerje meg a szabályokat

Ezek a szabályok a
[Tasks specifikációjából](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
származnak, kivéve, ha a táblázat mást jelez. A kulcsszavak pontosan megegyeznek a specifikációban szereplőkkel.

| Szabály | Kulcsszó | A laborban itt látható | Forrás |
| --- | --- | --- | --- |
| A szerver a következőt adja vissza: `CreateTaskResult` olyan kliensnek, amely az adott kérésben nem jelezte a bővítményt | **NEM SZABAD** | `intercept_tool_call` előbb ellenőrzi a kérésben megadott bővítményeket. | [Képességegyeztetés][spec-negotiation] |
| A szerver a következőt adja vissza: `CreateTaskResult` saját döntése szerint, kérésenként | **MEGTEHETI** | `word_count` mindig azonnal válaszol. `generate_report` feladatot ad vissza. | [Képességegyeztetés][spec-negotiation] |
| A bővítményt jelző kliens készen áll mindkét lehetőség kezelésére: `CallToolResult` vagy `CreateTaskResult` | **KÖTELEZŐ** | `TasksClientExtension` értéket ad meg `resultType: "task"`. | [Képességegyeztetés][spec-negotiation] |
| Az a szerver, amely nem tud feladat nélkül kiszolgálni egy bővítményt nem jelző klienst, a következőt adja vissza: `-32021` és megnevezi a bővítményt | **KÖTELEZŐ** | `require_approval` feliratkozás nélkül | [Képességegyeztetés][spec-negotiation] |
| `resultType` a `"task"` részen szerepel `CreateTaskResult` és semmilyen más eredményben nem | **KÖTELEZŐ**, **NEM SZABAD** | A kezelők a következőt használják: `"task"`. `tasks/*` az eredmények pedig a következőt: `"complete"`. | [Polimorf eredmények][spec-polymorphic] |
| A szerver a következőt adja vissza: `CreateTaskResult` csak azután, hogy a feladat tartósan létrejött | **NEM SZABAD** | Az SQLite-beszúrás véglegesítése megelőzi a kezelő visszaadását. | [Feladat létrehozása][spec-creation] |
| A kliensek figyelembe veszik a `pollIntervalMs`értéket, amely a feladat során változhat | **AJÁNLOTT**, **MEGTEHETI** | `TaskClient.wait` a legfrissebb időközt használja: munka közben 250 ms-ot, bemenetre váráskor 1000 ms-ot. | [Feladat lekérdezése][spec-polling] |
| A kliensek elmentik a feladatazonosítókat, hogy újraindítás után folytathassák a lekérdezést | **AJÁNLOTT** | `save_handle` és `load_handle` | [Feladat lekérdezése][spec-polling] |
| A `input_required`, `inputRequests` az összes függőben lévő kérést tartalmazza | **KÖTELEZŐ** | `tasks/get` értéket ad vissza `approval-1` a megválaszolásáig. | [Feladat lekérdezése][spec-polling] |
| A kliensek minden egyes `inputRequests` bejegyzést a vele egyenértékű önálló kérésnek megfelelően kezelnek | **KÖTELEZŐ** | Az alapértelmezett válaszadási szabály, a `decline_all`, elutasít mindent, amit egy személy még nem ellenőrzött. | [Feladatfrissítési kérések][spec-update] |
| Minden egyes `inputRequests` kulcs egyedi a feladat teljes élettartama alatt | **KÖTELEZŐ** | `approval-1` egyszer kerül kiadásra. A kliens minden kulcsra egyszer válaszol. | [Feladatfrissítési kérések][spec-update] |
| A kiszolgáló nyugtázza `tasks/update` üres eredménnyel, és figyelmen kívül hagyja azokat a kulcsokat, amelyekhez nincs függőben lévő kérés | **KÖTELEZŐ**, **AJÁNLOTT** | Az ismeretlen és ismétlődő kulcsokat nyugtázza, de nincs hatásuk. | [Feladatfrissítési kérések][spec-update] |
| A megszakítás a következőt használja: `tasks/cancel`soha nem `notifications/cancelled` | **TILOS** | `TaskClient.cancel` | [Feladat megszakítása][spec-cancel] |
| A megszakítás nyugtázása után az állapot maradhat `working` és végződhet a következőtől eltérő állapotban: `cancelled` | **MEGENGEDETT** | A folyamatban lévő feladat a következő lépésénél leáll. A befejezett feladat állapota változatlan marad. `completed`. | [Feladat megszakítása][spec-cancel] |
| `failed` soha nem használatos olyan eszközeredményhez, amelynek állapota `isError: true`. Egy sikertelen feladat tartalmazza a következőt: `error`, és ajánlott tartalmaznia a következőt is: `statusMessage` | **TILOS**, **KÖTELEZŐ**, **AJÁNLOTT** | Az elutasított jóváhagyás állapota `completed` állapotú `isError`. A megjelenítő hibájának állapota `failed` állapotú `-32603`. | [Feladat-végrehajtási hibák][spec-exec-errors] |
| Streamable HTTP esetén a kliens ezt állítja be: `Mcp-Name` értékre `params.taskId` a következőhöz: `tasks/get`, `tasks/update`, és `tasks/cancel` | **KÖTELEZŐ** | A kérésmodell beállítja a következőt: `name_param = "taskId"`, ezért az SDK kitölti a fejlécet. | [Útválasztási fejlécek][spec-routing] |
| Érvénytelen vagy ismeretlen `taskId` a következővel tér vissza: `-32602` | **KÖTELEZŐ** a következőnél: `tasks/get`, **AJÁNLOTT** frissítési és megszakítási kéréseknél | Mindhárom metódus a következővel tér vissza: `-32602` "Failed to retrieve task: Task not found". | [Protokollhibák][spec-protocol-errors] |
| Az a kliens, amely nem deklarálja a bővítményt, de ezt küldi: `tasks/get`, `tasks/update`, vagy `tasks/cancel` ezt kapja: `-32021` | **KÖTELEZŐ** | `_load` az SDK következő hívásait `require_client_extension`. | [Protokollhibák][spec-protocol-errors] |
| A feladatazonosítók kellő entrópiájúak ahhoz, hogy egy harmadik fél ne tudja kitalálni őket | **KÖTELEZŐ** | `secrets.token_urlsafe(32)` | [Biztonsági megfontolások][spec-security] |
| A kiszolgáló minden feladatkérésnél hitelesíti és engedélyezi a kérést küldő felet | **KÖTELEZŐ** | Minden feladatot a tulajdonosával együtt tárol, és csak a tulajdonos számára tölt be. | [Biztonsági megfontolások][spec-security] |
| A TTL lejárta után a kiszolgáló megjelölheti a feladatot `failed` és törölheti | **MEGENGEDETT** | A labor törli a lejárt feladatot, és ezt adja vissza: `-32602` "Task has expired". | [Feladatlekérdezés][spec-polling] |
| HTTP esetén a kiszolgáló elutasítja azt `Mcp-Name` fejlécet, amely nem egyezik a törzsben szereplővel; válasza HTTP 400, valamint `-32020` | **KÖTELEZŐ** (alapvető) | `check_routing_header` | [Streamable HTTP-kiszolgáló ellenőrzése](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Gyakorlat ebben a laborban

Ezek nem a specifikáció követelményei. Olyan mérnöki gyakorlatok, amelyek
biztonságosabbá vagy könnyebben követhetővé teszik a labort.

- **Azonos hiba másik hívó feladatánál.** A specifikáció előírja a
  jogosultság ellenőrzését minden feladatkérésnél, de nem határoz meg hibát arra az esetre, ha
  nem megfelelő a hívó. A labor ugyanazt a `-32602` "Task not found" hibát adja vissza, mint
  hiányzó feladat esetén, így a hívó nem tudhatja meg, hogy létezik-e valaki más feladata.
  létezik.
- **Véletlen ingadozással kiegészített visszalépés.** Ha a kiszolgáló időközt javasol, a kliens
  annyi ideig vár, plusz legfeljebb 10% véletlenszerű ingadozással, ami elosztja a terhelést a sok
  kliens között. Javaslat hiányában 1 másodpercről indulva növeli a várakozást, legfeljebb 30
  másodpercig.
- **`Mcp-Name` ellenőrzés a következőhöz: `tasks/*`.** Az alapvető fejléc-táblázat felsorolja
  `Mcp-Name` csak a következőhöz: `tools/call`, `resources/read`, és `prompts/get`, az SDK pedig csak ezeket a metódusokat ellenőrzi. Mivel a Tasks specifikáció előírja, hogy a kliensek
  küldjék a következőt:
  az útválasztáshoz, a labor az alapvető kiszolgáló-ellenőrzési `Mcp-Name` szabályt erre is alkalmazza:
  is, így az útválasztó és a kiszolgáló mindig egyetért abban, `tasks/*` hogy melyik feladatot érinti a kérés.
  melyik feladatot érinti a kérés.
- **Lusta feldolgozó.** A szimulált jelentés minden alkalommal egy lépéssel halad előre, amikor a
  feladatot betöltik; a lépést az óra alapján számítja ki. Így a tesztek determinisztikusak maradnak.
  Egy valódi kiszolgáló háttérben vagy várólistán dolgozza fel a feladatot.
- **SQLite-tárolás.** Az SQLite elegendő annak bizonyítására, hogy egy feladat túléli a
  újraindítást. Több kiszolgálópéldányt futtató telepítéshez megosztott tároló szükséges,
  vagy az útválasztásnak a következő alapján kell történnie: `Mcp-Name` arra a példányra, amely a feladatot tárolja.
- **Helyi principal stdio esetén.** A stdio nem használ hitelesítést, ezért minden
  stdio-feladat a helyi felhasználóhoz tartozik. HTTP-n keresztül a feladatok a hitelesített
  hívóhoz tartoznak.
- **Rögzített bemutatótokenek.** A HTTP-tesztek elfogadják a következőket: `alice-token` és
  `bob-token`. Egy valódi kiszolgáló az engedélyezési kiszolgáló által
  kiadott tokeneket ellenőrzi.

> [!WARNING]
> A feladatazonosító nem bizonyítja, hogy a hívó jogosult látni a feladatot. A specifikáció
> lehetővé teszi, hogy a kiszolgáló a feladatazonosítókat a saját tárolt állapotához használható bearer tokenként kezelje, de
> ettől még minden feladatkérésnél megköveteli a hitelesítést és a jogosultság ellenőrzését.
> Minden feladatot ahhoz a hívóhoz kell kötni, aki létrehozta.

## A kiszolgáló működésének megértése

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) egy bővítményosztályt definiál.
`intercept_tool_call` az SDK szokásos eszközkezelése előtt fut le, így kiválaszthatja az eredmény alakját:
eredményalakot:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` regisztrálja `tasks/get`, `tasks/update`, és `tasks/cancel` objektumként
`MethodBinding` az SDK csak a következő protokollverzió esetén szolgálja ki az objektumokat:
2026-07-28. Minden feladatmetódus ugyanabban a sorrendben tölti be a feladatot:

1. Ellenőrzi, hogy a következő: `Mcp-Name` megfelel-e a következőnek: `params.taskId` HTTP esetén.
2. Ellenőrzi, hogy a kérés deklarálta-e a bővítményt.
3. A feladatot csak a tulajdonosához tartozó hívó számára tölti be.
4. Törli a feladatot, és hibát ad vissza, ha lejárt a TTL-je.
5. A szimulált feldolgozást az aktuális időpontra lépteti előre.

`tasks/cancel` csak rögzíti a megszakítási szándékot. A folyamatban lévő feladat a következő
lépés határánál leáll. A bemenetre váró feladatnak nincs folyamatban lévő munkája, ezért azonnal
megszakad. A már befejeződött feladat megőrzi terminális állapotát.

A labor nem valósítja meg a következőket: `tasks/result` vagy `tasks/list`. Ezek a
régebbi, kísérleti feladat-API-hoz tartoznak, a bővítményben nincsenek jelen.

## A kliens működésének megértése

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) kétféle módot kínál a feladat használatára.

- **Átlátszó.** `TasksClientExtension` deklarálja a bővítményt, és a következőként kezeli
  az eredményeket ezzel: `resultType: "task"`. `Client.call_tool` majd lekérdezi a feladatot
  helyetted, és visszaadja a végső `CallToolResult`értéket, így a kódod ugyanúgy néz ki,
  mint egy feladatot nem használó hívás esetén.
- **Explicit.** `session.call_tool(..., allow_claimed=True)` a nyers
  fogantyút adja vissza. Mentsd el, majd később add át ennek: `TaskClient.wait`, amely lekérdezi a feladatot, minden bemeneti kérést egyszer megválaszol, és visszaadja
  a terminális állapotot.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` a terminális feladatot azzá alakítja, amit `tools/call` visszaadott volna. Hibát dob ezzel:
kivételt dob a következő esetben: `MCPError` esetén `failed` és `TaskCancelledError` esetén
`cancelled`.

> [!NOTE]
> A bemutató automatikusan jóváhagyja a bemeneti kérést, hogy emberi beavatkozás nélkül
> futhasson. Valódi host esetén jelenítsd meg az elicitation kérést egy személynek, ahogyan egy közvetlen
> kérést `elicitation/create` is megjelenítenél. A feladat nem jelent magasabb bizalmi szintű csatornát.

## A működés ellenőrzése

A következő könyvtárból: [`solution/python`](solution/python/README.md), futtasd le a 21 tesztet itt:
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

A legtöbb teszt negatív esetet is ellenőriz, így ha a működés hibás, a megfelelő okból vall kudarcot.
a működés hibás.

| Teszt | Mit bizonyít |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Kifejezett engedély nélkül a hívás teljes eredményt ad vissza, a feladattároló pedig üres marad. Ugyanez a hívás engedéllyel egy feladatot hoz létre. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, és `tasks/cancel` nem deklaráló kliens esetén ezt adják vissza: `-32021` és megnevezik a bővítményt. Az elutasított megszakításnak nincs hatása. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Azt a hívást, amely feladat nélkül nem futtatható, elutasítja, és nem hoz létre feladatot. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` a bővítményt 2026-07-28 dátummal hirdeti meg. Az előtag nélküli azonosítót elutasítja. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Az engedélyezett kliens azonnali eredményt kap a következőtől: `word_count` és feladatot a következőtől: `generate_report`. Az érvénytelen argumentum eszközhibát ad vissza, nem feladatot. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` a feladat végső eredményét adja vissza. |
| `test_task_survives_client_and_server_restart` | Egy új kiszolgáló és egy új kliens ugyanazon SQLite-fájllal folytatja a mentett fogantyú feldolgozását annak befejezéséig. A mentett fogantyú nem tárol tulajdonost. Üres tároló esetén ez az eredmény: "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Kikapcsolt ingadozás és hamis óra mellett a kliens pontosan a javasolt időközökig vár (250 ms-ig, majd bemenetre várakozáskor 1000 ms-ig). Minden `tasks/*` kérés magával viszi a feladatazonosítóját ebben: `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Gyakorlat: az ingadozás csak növeli a várakozási időt, legfeljebb 10%-kal. Javaslat hiányában a késleltetés megduplázódik, legfeljebb 30 másodpercig. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | A hibás vagy hiányzó `Mcp-Name` HTTP 400 választ eredményez ezzel: `-32020`. A megfelelő érték a feladatot adja vissza. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` megválaszolja a következőt: `approval-1`, a feladat pedig folytatódik és befejeződik. Az ismeretlen és ismétlődő kulcsokat figyelmen kívül hagyja. |
| `test_declined_input_completes_with_tool_error_not_failed` | Az elutasított jóváhagyás állapota `completed` értékű, ezzel: `isError: true`, nem pedig ezzel: `failed`. |
| `test_completed_task_carries_the_tool_result` | A befejezett feladat tartalmazza az eszköz eredményét. A folyamatban lévő feladatnak még nincs eredménye. |
| `test_failed_task_carries_the_json_rpc_error` | tartalmazza a következőt: `-32603` és egy állapotüzenetet. `final_result` ezt a hibát dobja. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | A megszakítás nyugtázása után a feladat továbbra is `working`állapotú. Csak `cancelled` a következő lépésénél szakad meg. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | A befejezett feladat megszakításakor az állapota `completed`marad. A bemenetre váró feladat azonnal megszakad. |
| `test_different_principal_is_denied_the_handle` | Egy másik hívó, aki ismeri a helyes feladatazonosítót, mindhárom feladatmetódustól a "Task not found" választ kapja. A tulajdonos feladata ettől még befejeződik. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | az ismeretlen és lejárt feladatazonosítók esetén ezt adja vissza: `-32602`, a lejárt feladatot pedig törli. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | A rögzített nyomvonalon minden kérés 2026-07-28 értéket küldött. Az alacsonyabb verzióra visszalépés vagy a hiányzó `Mcp-Name` felismerhető. |
| `test_fresh_capture_matches_the_committed_trace` | Az új rögzítés megegyezik a rögzített nyomvonallal. |
| `test_documented_client_resumes_in_new_processes` | `client.py` valódi alfolyamatokban fut, kiírja a korábban bemutatott jelentést, és eltávolítja az állapotkönyvtárát. |

## Hibaelhárítás

| Jelenség | Ok és megoldás |
| --- | --- |
| `-32021` "Client did not declare required extension" | A kérés nem deklarálta ezt: `io.modelcontextprotocol/tasks`. Add át ezt: `extensions=[TasksClientExtension()]` a következőnek: `Client`. A deklaráció kérésenként szükséges, ezért minden feladatkérésnek tartalmaznia kell. |
| `-32602` "Failed to retrieve task: Task not found" | Az azonosító hibás, a feladat egy másik hívóhoz tartozik, vagy a kiszolgálót egy másik `--db` fájllal indították el. |
| `-32602` "Failed to retrieve task: Task has expired" | Lejárt a feladat 15 perces TTL-je. Indíts új feladatot. |
| HTTP 400 ezzel: `-32020` | `Mcp-Name` nem egyezik ezzel: `params.taskId`. A feladatkérés-modellt innen küldd: `client.py`, amely beállítja helyetted a fejlécet. |
| `UnexpectedClaimedResult` | Ezt hívtad meg: `session.call_tool` olyan feladateredményen, amely nem tartalmazza ezt: `allow_claimed=True`. Használd ezt: `Client.call_tool`, vagy add át ezt: `allow_claimed=True` és kezeld magad a fogantyút. |
| `test_fresh_capture_matches_the_committed_trace` SDK-frissítés után hibát jelez | A nyomvonal rögzíti az SDK ügyfélnevét és verzióját. Generáld újra ezzel: `python -W error wire_trace.py` és ellenőrizd a diffet. |

## Mit vált le

A 2025-11-25-ös specifikációban szerepelt egy kísérleti
[feladatkezelő segédprogram](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
az alapvető protokollban. A kérés egy `task` paramétert használt, egy blokkoló
`tasks/result` metódust, és `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) áthelyezte
a feladatokat ebbe a kiterjesztésbe, és módosította a kialakítást:

- A kiszolgáló kérésenként dönti el, hogy visszaad-e egy feladatot. Az ügyfél csak
  jelzi, hogy képes kezelni egyet.
- `tasks/get` a végső eredményt közvetlenül adja vissza, így nincs szükség `tasks/result`.
- Nincs `tasks/list`, ezért az egyik hívó nem tudja felfedezni egy másik hívó
  feladatait.
- A folyamat közbeni bemenet a `inputRequests` és a `tasks/update`formátumait használja,
  akárcsak a több oda-vissza fordulós kérések.

A kiterjesztés vezeték szinten nem kompatibilis a kísérleti verzióval. Ne
másolj régebbi `tasks/result` vagy `tasks/list` példákat egy aktuális
implementációba. Ennek a labornak a kiszolgálója mindkét metódusra a `-32601` Metódus
nem található választ adja.

Ez a labor gyakorlati folytatása a Tasks bekezdésnek a
[speciális protokollfunkciók](../mcp-protocol-features/README.md#logging-and-extensions),
részben, amely szándékosan nem hirdeti meg a Tasks funkciót. Más béta kiterjesztésekért lásd a
[Béta kiterjesztések](../mcp-beta-extensions/README.md).

## Korlátozások

Ezeket a részeket nem teszteltük. Kezeld őket úgy, mint **NEM ELLENŐRZÖTT**.

- Más programozási nyelvek. Itt csak a Python-megoldás dokumentációja található.
- Valódi OAuth, TLS és hálózati figyelők. A HTTP-tesztek memóriabeli
  ASGI-átvitelt és rögzített demótokeneket használnak.
- `notifications/tasks` keresztül `subscriptions/listen`A kiszolgáló **KÜLDHET** feladatállapotot ilyen módon, de ez a labor csak lekérdezést használ.
  a feladat állapotát ilyen módon, de ez a labor csak lekérdezést használ.
- Azoknak a klienseknek a szerveroldali sebességkorlátozása, amelyek gyorsabban kérdeznek le, mint
  `pollIntervalMs`.
- Útválasztás `Mcp-Name` alapján több kiszolgálópéldány között.
- A `-32601` válaszokat a következőkhöz: `tasks/result` és `tasks/list` kézi kéréssel ellenőriztük, nem teszttel.
  kézi kéréssel ellenőriztük, nem teszttel.

## Források eredete

- [A Tasks kiterjesztés áttekintése](https://modelcontextprotocol.io/extensions/tasks/overview)
  és [a kiterjesztések áttekintése](https://modelcontextprotocol.io/extensions/overview),
  adja meg a béta szakaszt. A szakaszok meghatározása itt található:
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- A Tasks specifikációja és sémája, ehhez a commithez rögzítve: `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  és
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks kiterjesztés](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  és [SEP-2133: Kiterjesztések](https://modelcontextprotocol.io/seps/2133-extensions).
- A Core 2026-07-28 oldalai:
  [kiterjesztés-egyeztetés](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [hibakódok](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  és [Streamable HTTP-kiszolgáló ellenőrzése](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (telepített wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` kezelése),
  `mcp/server/request_state.py` (`authenticated_principal`)és
  `mcp_types/_types.py` (a kizárólag a 2025-11-25-ös változatban szereplő feladattípusok).

Vissza a [modulok tanulási útvonalára](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->