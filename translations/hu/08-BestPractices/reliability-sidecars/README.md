# Biztonságos újrapróbálkozások MCP-eszközöknél: megbízhatósági oldalkocsi-minta

A hiányzó válasz nem jelenti azt, hogy a művelet sem történt meg. Egy támogatási jegyet kezelő eszköz
létrehozhatja a jegyet `T-0001` majd megszakadhat a kapcsolata, mielőtt az ügyfél megkapná
az eredményt. Ha az ügyfél vakon újrapróbálkozik, létrehozhat `T-0002`.

Ez a lecke bemutatja, hogyan ismerd fel ezt a bizonytalan kimenetelt, hogyan tarts fenn egyetlen stabil
azonosítót a tervezett művelethez, és hogyan ellenőrizd a jegyrendszert, mielőtt újra próbálkoznál
A hozzá tartozó Python-gyakorlat helyben, a standard könyvtár
és az SQLite használatával fut.

> Ez a lecke a következőre épül: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó. **Időtartam:** 60–120 perc, a beállítást és a letöltéseket nem számítva.
Ez az opcionális ág követi a következőt: [MCP-fejlesztési ajánlott gyakorlatok](../README.md);
előbb végezd el a dokumentumkeresést. Legyél jártas a Python-kód olvasásában,
a parancsok futtatásában, valamint az MCP-eszközök és JSON-objektumok felismerésében. Nincs szükség felhőfiókra
vagy modell-API-kulcsra.

## Tanulási célok

A lecke után képes leszel:

- Elmagyarázni, miért nem bizonyítja a sikertelen írást az elveszett válasz.
- Megkülönböztetni a műveleti kulcsot a kérés-, feladat- vagy jegyazonosítótól.
- A mellékelt tesztekkel összehasonlítani a vak és az ellenőrzött újrapróbálkozást.
- Eldönteni, mikor kell egyeztetni az eredményt, és mikor kell megállni újrapróbálkozás helyett.
- Megkülönböztetni a feladatokhoz, feliratkozásokhoz és folyamatjelzésekhez tartozó protokollszintű helyreállítást
  a saját oldalkocsi-helyreállításodtól.

## Miért jelent az időtúllépés „ismeretlen kimenetelt”

Tegyük fel, hogy az ügyfél meghívja a következőt: `create_support_ticket` ezzel a műveleti kulccsal:
`op-login-ticket-0001`. A műveleti kulcs egyetlen
tervezett művelet stabil azonosítója, amelyet a művelet újrapróbálásakor újra felhasználunk:

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

A kapcsolat megszakad, miután a jegy véglegesült, de mielőtt az eredmény megérkezik.
Az ügyfél csak annyit tud, hogy hiányzik a válasz. Azt nem tudja, hogy a
jegy hiányzik-e. A műveleti kulcs újrafelhasználásával az eszköz megkeresheti és visszaadhatja
`T-0001` ahelyett, hogy létrehozna egyet. `T-0002`.

## Mit csinál egy megbízhatósági oldalkocsi

A megbízhatósági oldalkocsi olyan alkalmazáskód, amely helyreállítási állapotot tart fenn egy
eszköz körül. Lehet könyvtár, köztesréteg, adatbázis-alapú szolgáltatás, vagy egyszerűen
az eszköz megvalósításának része. Nem kell külön folyamatnak lennie,
és nem MCP-protokollfunkció.

Az oldalkocsinak négy feladata van:

1. a külső rendszer meghívása előtt mentse a tervezett műveletet;
2. egyszerre csak egy munkavégzőnek engedje lefoglalni az adott műveletet;
3. tartson nyilván elegendő állapotot az összeomlás utáni helyreállításhoz; és
4. bizonytalan kimenetel esetén ellenőrizze a külső rendszert.

Az MCP-ben `2026-07-28`, az MCP-nek nincs
protokollszintű munkamenete, ezért a műveleti kulcs egy közönséges eszközargumentum, amelyet tartós alkalmazásállapot támaszt alá
Ugyanez a minta az MCP korábbi verzióival is működik.
A

## Négy azonosító, amelyek különböző problémákat oldanak meg

Ezek az azonosítók összefüggenek, de nem felcserélhetők:

| Azonosító | Mit azonosít | Újrapróbálkozás esetén megmarad? |
| --- | --- | --- |
| JSON-RPC-azonosító | Egyetlen kérést és választ | Nem; használj új kérésazonosítót |
| MCP-feladatazonosító | Egyetlen hosszan futó feladatot | Igen; tartsd meg a lekérdezésekhez |
| Műveleti kulcs | Egyetlen tervezett műveletet | Igen; használd újra ugyanahhoz a művelethez |
| Jegyazonosító | A tárolt eredményt | Igen; ellenőrzés után ezt add vissza |

A folyamatjelzések és a nyomkövetési kontextus segítenek megfigyelni a kérést.
A megszakítás a munka leállítását kéri. Ezek egyike sem akadályozza meg a duplikált jegy létrehozását.

## Az ellenőrző védelem felépítése

Az első eszközhívás előtt hozd létre a műveleti kulcsot, és mentsd el a
munkafolyamattal együtt. Ugyanazon tervezett jegy létrehozására tett minden kísérlet ugyanazt a kulcsot használja:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Egy másik tervezett jegyhez új kulcs tartozik. Éles környezetben átlátszatlan,
kitalálhatatlan értéket hozz létre, ne ügyféladatot tegyél a kulcsba.

Íme egy javasolt MCP-eszközdefiníció a segédfüggvény köré épített adapterhez.
Az alábbi gyakorlat közönséges Python-metódusokat hív meg: nem regisztrálja ezt a
definíciót, nem ellenőrzi ezeket a sémákat, és nem tesz közzé MCP-protokollvégpontot.

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

A hitelesített hívó azonosítója a szerverkontextusból származik, nem a
modell által megadott eszközbemenetből. Minden tárolt művelet hatókörét korlátozd a következőkre:

- az adott hívó, bérlő vagy szolgáltatásfiók;
- az eszköz neve és verziója; valamint
- a külső műveletet meghatározó normalizált bemenetek kivonata.

A bemeneti kivonat egy egyszerű kérdésre ad választ: „Ugyanarról a
jegyről szól ez az újrapróbálkozás?” Ha a kulcs már másik címhez tartozik, utasítsd el a hívást.
Ha megváltozott bemenethez egy korábbi eredményt adnánk vissza, az elfedne egy szerződésszegést.

Egyetlen atomi adatbázis-művelettel mentsd el a lefoglalást. Az „atomi” azt jelenti, hogy két munkavégző
nem figyelhet meg egyszerre üres rekordot, és nem válhat mindkettő tulajdonossá. A folyamaton belüli
zárolás nem elegendő, ha egy másik szerverpéldány is fogadhatja az újrapróbálkozást.

A munkafolyamat akkor hozza létre a kulcsot, amikor a művelet `planned`állapotban van. A példa ezután
elmenti ezeket az állapotokat:

- `claimed`: egy munkavégző lefoglalta a műveletet;
- `completed`: a jegyrendszer visszaadott egy eredményt; és
- `verified`: a jegyrendszerből végzett olvasás megerősíti az eredményt.

Összeomlás esetén a tárolt állapot `claimed` maradhat akkor is, ha a jegy
már létrejött. Minden nem terminális lefoglalást tekints bizonytalannak, amíg külső bizonyíték
nem tisztázza. Ne feltételezd, hogy a `claimed` azt jelenti: „semmi sem történt”.

## Helyreállítás újrapróbálkozás előtt

Ha egy eszközhívás meghiúsul, döntsd el, mi ismert, mielőtt újabb külső
írási műveletet küldenél:

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

A jegy-API meghívása előtt meghiúsuló ellenőrzés ismert hibának számít.
Ne próbáld újra ugyanazt az érvénytelen bemenetet: előbb javítsd ki. Ha a javítás megváltoztatja
a tervezett jegyet, hozz létre új kulcsot az új művelethez.

Ha a kérés eljuthatott a jegyrendszerhez, előbb egyeztesd az állapotot.
Az egyeztetés során összehasonlítjuk a mentett lefoglalást és a mérvadó jegy
rekordját. Ha pontosan egy egyező rekord található, add vissza a meglévő jegyet.
Csak akkor próbálkozz újra, ha bizonyíthatóan nincs jegy, és a további próbálkozást a háttérrendszer szerződése
biztonságossá teszi.

A „nem található” nem mindig jelent bizonyosságot. Egy végső konzisztenciát biztosító
keresést kínáló szolgáltatónál korlátozott ideig várni kell, majd ismét ellenőrizni. Ha a rendszerben nem lehet
keresni, ellentmondó eredményeket ad, vagy nem lehet biztonságosan deduplikálni egy újabb
kísérletet, állj le, és jelezd, hogy `outcome unknown`. Az ilyen leállítást néha úgy nevezik, hogy
„zárt állapotú hibakezelés”: a munkafolyamat nem hajlandó találgatni.

## Bizonyítékok, feladatok és megszakítás

Az eszközválasz azt közli, amit az eszköz jelentett. A tárolt ellenőrzőpont azt mutatja, amit a
munkafolyamat rögzített. A legerősebb bizonyítékot az eredményért felelős
rendszer adja: ebben a példában a jegyrendszerből végzett olvasás, amely pontosan egy
egyező jegyet talál.

A bizonyítékot igazítsd a kockázathoz. Egy szolgáltatói üzenetazonosító elegendő lehet egy
alacsony kockázatú értesítéshez. Fizetésekhez, telepítésekhez és romboló műveletekhez
szükség lehet szolgáltatói állapot, főkönyvi adat vagy kézi felülvizsgálat bizonyítékára.

Az MCP Tasks bővítmény kiegészíti ezt a mintát a hosszan futó munkák esetében. Egy feladatazonosítóval
a kliens a kapcsolat megszakadása után folytathatja a lekérdezést, de ez nem azonosítja
magát a jegyet, és nem deduplikálja azt. Ha a Tasks bővítményt használjuk, az azonosítók
így kapcsolódnak egymáshoz:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

A megszakítás együttműködésen alapul, nem visszagörgetés. A jegy a megszakítás nyugtázása
után is létrejöhet, ezért a bizonytalan eredményt továbbra is
egyeztetni kell.

## Helyreállítás a várakozás különböző módjaiból

Az oldalkocsi egy kérdésre ad választ: megtörtént az írási műveletem? Az MCP 2026-07-28 három másik módot kínál
a kliensnek a munka kivárására, és ezek mindegyike másképp hibásodhat meg. Egyik
sem válaszolja meg helyetted ezt a kérdést:

| Minta | MCP-mechanizmus | Használt adatfolyam | Ki indítja el | Mi történik hiba esetén | Mi a kliens következő lépése | Gyakorlat |
| --- | --- | --- | --- | --- | --- | --- |
| **Kérdezz rá később** | A Tasks bővítmény, `io.modelcontextprotocol/tasks`: egy béta bővítmény, amelyet külön kell engedélyezni, nem része az alapprotokollnak. A hívás egy lekérdezhető feladatazonosítót ad vissza `tasks/get`. | Nincs nyitva tartott adatfolyam. Minden lekérdezés külön kérés. | A kliens deklarálja a bővítményt. A szerver kérésenként dönti el, hogy feladatot ad-e vissza. | Egy `tasks/cancel` nyugtázása akkor történik meg, amikor a feladat még `working`. | Tartsd a feladatazonosítót a műveleti kulcs mellett. Megszakítás után, mielőtt újra írnál, egyeztesd az állapotot. | [Tasks-gyakorlat](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Szólj, ha megváltozik a katalógus** | Alapfunkció `subscriptions/listen`. | A listen kérés hosszan nyitva tartott válaszadatfolyama. | A kliens, a kért értesítéstípusok megadásával. | Az adatfolyam eredmény nélkül véget ér. A kiesés alatt történt változásokat nem játssza vissza. | Iratkozz fel újra új kérésazonosítóval, majd olvasd be újra a szükséges rekordot. | [Feliratkozási gyakorlat](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Mondd meg, hogyan halad ez a kérés** | Alapfunkció `notifications/progress` a kéréshez tartozó `progressToken`. | kérés válaszadatfolyama. | A kliens egy `progressToken`küldésével. A szerver dönti el, hogy jelent-e. | A válasz elveszik, miután az írási művelet lefutott. | Küldj új kérést új kérésazonosítóval, és használd **ugyanazt a** műveleti kulcsot. | [Feliratkozási gyakorlat](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Tartsd külön a két réteget:

- **A protokollmechanizmusok** határozzák meg, melyik kérést, adatfolyamot vagy kezelőt használod legközelebb.
  Az elveszett válasz nem folytatható: „A megszakadt válaszadatfolyam elveszíti a folyamatban lévő
  kérést; a klienseknek **KELL** újraküldeniük azt új kérésként, új
  azonosítóval” ([változásnapló](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Ha a listen adatfolyam megszakadása után is fogadni szeretnéd a változásokat, új adatfolyamot nyitsz,
  a feladatazonosítóval pedig újra lekérdezhetsz.
- **A helyi oldalkocsi-helyreállítás** mérnöki gyakorlat: a műveleti kulcs, az
  atomi lefoglalás, a mérvadó rendszerrel történő egyeztetés, valamint a leállás, ha
  a kimenetel ismeretlen. Csak ez a réteg akadályozza meg, hogy az újrapróbálkozás létrehozzon egy
  `T-0002`. A protokoll működésétől függetlenül a saját kódodban fut.

Az alábbi nyomvonalak a laborok memórián belüli átviteli rétegeken végzett valós futásaiból származnak, ezért
nem mutatnak valódi hálózati megszakadást. A
[valós idejű adatfolyam-kezelési lecke](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
mindegyiket teljes egészében bemutatja, a rögzítésükre és ellenőrzésükre szolgáló parancsokkal együtt.
Minden részlet üzenetenként egy sort mutat, ahol `->` az ügyféltől a szerver felé halad, `<-`
a szervertől az ügyfél felé halad, `XX` egy tesztátjátszó által eldobott választ jelöl, `#` pedig azt mutatja, amit
az ügyfélalkalmazás látott. A részletekből kimarad `jsonrpc`, a kérés metaadatai és
néhány eredménymező; a lecke minden kihagyást felsorol.

### A megszakítás nyugtázása nem visszagörgetés

Innen: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
ahol a `<taskId>` véletlenszerű azonosítót takar el:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Mit mutat:** a szerver nyugtázta a megszakítást, a következő lekérdezés pedig továbbra is
azt mutatta, hogy `working`. A
[Tasks-specifikáció](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
szerint az állapot "**MARADHAT** ilyen `working` (vagy más nem terminális állapotban)
a nyugtázás után, és **VÉGÜL** a
`cancelled` állapottól eltérő terminális állapotba juthat, ha a munka a megszakítás érvénybe lépése előtt befejeződött.” Ha
az a munka jegyírás lett volna, akkor is egyeztetni kellett volna.

### Az elmulasztott változás nem játszódik vissza

Innen: [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
azután, hogy a kapcsolat `A`listen adatfolyama `listen-1` megszakadt:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Mit mutat:** az új adatfolyam új azonosítót és új nyugtázást kap, de
az adatfolyam nyitvatartása alatt végrehajtott írás csak az olvasás során jelenik meg.
Az értesítést tekintsd jelzésnek a mérvadó rendszer beolvasására, ne pedig
változásnaplónak.

### Az elveszett válaszhoz ugyanaz a műveleti kulcs kell

Innen: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
ahol a tesztátjátszó eldobja a kulccsal ellátott `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**válaszát. Ez azt mutatja, hogy:** ez a `T-0001` történet valódi MCP-üzenetekben. Az írási művelet
lefutott, mielőtt a válasz elveszett. Az újrapróbálkozás új kérés (4-es azonosítóval) és ugyanazzal a
műveleti kulccsal történik, ezért a szerver az eredeti kimenetelt adja vissza ahelyett, hogy hozzáadna egy
második feladatot. `-32001` az a Python SDK saját időtúllépési kódja, nem specifikációs hiba.

## A hibainjektálási gyakorlat futtatása

A minta két SQLite-fájlt használ: az egyik a művelettárolót képviseli, a
másik pedig a külső jegyrendszert. A két fájlra nem terjed ki közös tranzakció.
A hibát a jegy véglegesítése után, de azelőtt injektáljuk be, hogy az
oldalkocsi rögzítené a befejezést.

A közvetlen Python-metódus a következőt fogadja el: `caller_id` a hitelesített
szerverkontextus helyettesítőjeként. Ne add hozzá `caller_id` a modell által vezérelt MCP-bemenet
sémájához.

Jósolja meg az eredményt a tesztek futtatása előtt:

| Útvonal | Eredmény újrapróbálkozás után | Jegyek száma |
| --- | --- | --- |
| Vak újrapróbálkozás | Létrehoz `T-0002` elemet a válasz elvesztése után `T-0001` | 2 |
| Védett újrapróbálkozás | Megkeresi és visszaadja `T-0001` | 1 |

Telepítse a Python 3.13-at a szabványos `sqlite3` moduljával. A tároló
gyökeréből futtassa:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Windows alatt ugyanezek a parancsok működnek PowerShellben; szükség esetén cserélje le a
`python` értékre `py -3.13`. `Ran 6 tests` és `OK`.
Ideiglenes SQLite-fájlokat hoz létre, majd a tesztek után eltávolítja őket.

Ha a rendszer nem találja a Pythont, telepítse a Python 3.13-at, majd nyissa meg újra a terminált. Ha a
parancs ezt jelzi: `No module named 'sqlite3'`, használjon olyan Python-telepítést, amely
tartalmazza az SQLite-ot. Ha nem található teszt, ellenőrizze, hogy az aktuális könyvtára
`08-BestPractices/reliability-sidecars/python` megfelelő-e, majd futtassa újra a parancsot.

A hat teszt azt mutatja, hogy:

1. a vak újrapróbálkozás duplikátumot hoz létre;
2. a válasz elvesztése és az újraindítás után egy tartós igénylésből áll helyre a jegy;
3. az ellenőrzött újrapróbálkozás újra felhasználja az elmentett eredményt;
4. a módosított bemenetet vagy az ellentmondó külső bizonyítékot a rendszer elutasítja;
5. a külső bizonyíték nélküli meglévő igénylés biztonságosan leáll; és
6. az egyidejű igénylések közül csak egy kap tulajdonost, miközben az ellenőrzött eredmény nem vész el.

Nyissa meg a példát:

- [Python-megvalósítás](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Determinista tesztek](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Kövesse végig `test_guarded_retry_reconciles_after_response_loss` a tesztfájlban:
azonosítsa, hol veszíti el az első hívás a válaszát, hol használja fel újra az újraindított sidecar a kulcsot, és
keresse meg a jegyek számára és a végső állapotra vonatkozó ellenőrzéseket. Hasonlítsa össze
ezzel: `test_naive_retry_repeats_a_committed_effect`. Ezután magyarázza el, miért hiúsítaná meg a védelmet, ha ugyanahhoz a művelethez új
kulcsot használna.

Ellenőrizze a magyarázatát: az első hívás tartós `claimed` rekordot
hagy hátra a jegy létrehozása után. Az újraindított sidecar ugyanazzal a kulccsal megtalálja a jegyet,
visszaadja `T-0001`az eredményt, és rögzíti `verified`az állapotot; a jegyek száma
egy marad. Egy új kulcs más műveletet azonosít, és nem tudja helyreállítani ezt az igénylést.

Most kövesse végig a `test_existing_claim_without_evidence_does_not_repeat_effect` és a
`test_same_key_with_different_input_is_rejected`részt. Mindegyiknél jegyezze fel a
tárolt állapotot vagy a módosított bemenetet, a kiváltott kivételt, valamint azt, hogy létrejön-e egy második
jegy. Hasonlítsa össze a feljegyzéseit az ellenőrzésekkel: egy bizonytalan igénylés
kivételt vált ki `OperationInProgress`a módosított bemenet pedig ezt váltja ki: `OperationKeyConflict`,
és egyik eset sem indokolja újabb jegy létrehozását. Az ütközést vizsgáló teszt azt is
ellenőrzi, hogy az eltérő külső bizonyíték kivételt vált ki: `ReconciliationConflict`.

Végül vázolja fel, hogyan kereshetné meg a saját írási művelete a célrendszer
rekordját egy műveleti kulcs alapján. Ha a célrendszer nem tudja megállapítani, hogy
véglegesítette-e a műveletet, írja le, hogyan jelezné a bizonytalan kimenetelt egy
kezelőnek ahelyett, hogy találgatna.

A példa szándékosan nem tartalmaz lejárt igénylésekre vonatkozó bérleteket. Az éles környezetben alkalmazott átvételi
szabályzathoz korlátozott időtartamú bérlet, atomi tulajdonosváltás és egy újabb külső
ellenőrzés szükséges a végrehajtás előtt.

## Opcionális közösségi megvalósítás

Az Agent Enhancer Utilities ennek az alkalmazásszintű mintának az egyik közösségi megvalósítása. A
tervezője kiválaszt egy helyreállítási megközelítést, az ellenőrzőpontja pedig rögzíti az igénylés és a bizonytalan eredmény állapotát. A tartományi eszköz vagy az MCP
szerver továbbra is végrehajtja és ellenőrzi a tényleges műveletet. Ez a szolgáltatás nem része az MCP-specifikációnak, és nem szükséges ehhez a leckéhez.
a jegy le van kérdezve
a célrendszer keresése

| A lecke fogalma | Agent Enhancer-elem | Fontos korlátozás |
| --- | --- | --- |
| Helyreállítási terv | `workflow-guard-planner` | Nem hívja meg a tartományi eszközt |
| Igénylés és helyreállítás | `workflow-checkpoint` | `external_proof` megmarad `false` |
| A sidecar pontos visszajátszása | `lab.invoke_tool` | Külön idempotenciakulcsot használ |
| A tényleges művelet ellenőrzése | Keresés a célrendszerben/visszaolvasás | A tartományi MCP felel érte |

Egyetlen sidecar-hívás pontos újrapróbálásához a `lab.invoke_tool` egy külső
`idempotency_key`kulcsot fogad el. Ez a kulcs a sidecar-hívást azonosítja; nem ez az
üzleti `operation_key` kulcs, amelyet a jegyhez használ.

A megjelölt nyilvános szerződés és egy opcionális, hálózaton keresztül elérhető példa itt érhető el:
Itt:

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Tervező és mock-tartományi példa](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Ezek a hivatkozások az alkalmazásszintű mintát szemléltetik. Nem állítják, hogy a
hosztolt szolgáltatás megfelel az MCP-nek `2026-07-28`, és az ellenőrzőpont állapota soha nem számít
a jegy külső bizonyítékának.

## Éles környezetre vonatkozó ellenőrzőlista

- [ ] Az első külső próbálkozás előtt hozza létre és mentse el a műveleti kulcsot.
- [ ] Kösse a kulcsot a hívóhoz, az eszköz verziójához és a normalizált bemenet hashéhez.
- [ ] Utasítsa el a meglévő kulcshoz tartozó módosított bemenetet.
- [ ] Atomi, megosztott tárat használó művelettel biztosítsa, hogy csak egy tulajdonos legyen.
- [ ] Továbbítsa a kulcsot a további szolgáltatónak, ha az támogatja az idempotenciát.
- [ ] Újabb írási művelet előtt egyeztesse a bizonytalan kimeneteleket.
- [ ] Az újrapróbálkozási időszak teljes időtartama alatt őrizze meg az ellenőrzött eredményeket és a bizonyítékokat.
- [ ] Állítsa le a folyamatot felülvizsgálat céljából, ha a külső kimenetel biztonságosan nem állapítható meg.

## Összefoglaló és következő lépések

Az időtúllépés miatt az írási művelet kimenetele ismeretlen marad. Tartsa változatlanul a műveleti kulcsot,
ellenőrizze a célrendszer rekordját, és állítsa le a folyamatot, ha a bizonyíték hiányzik vagy ellentmondásos. A helyi példa az alkalmazásszintű helyreállítást szemlélteti, nem egy MCP
végpontot vagy egy teljes, éles környezetre szánt megvalósítást.
az MCP-végpont vagy a teljes éles megvalósítás helyett.

Előző: [Az MCP-fejlesztés bevált módszerei](../README.md).
Következő: [Esettanulmányok](../../09-CaseStudy/README.md).

## Hivatkozások

- [MCP-specifikáció `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` eszközökre vonatkozó útmutató](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks-bővítmény](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` feliratkozások](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` megszakítás](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` változásnapló](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0-specifikáció](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->