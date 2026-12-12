# Rozšírenie Tasks: vráťte úlohu, nie prísľub

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Niektoré volania nástrojov trvajú dlhšie, než by mal klient čakať. Pomocou rozšírenia Tasks
môže server odpovedať `tools/call` pomocou identifikátora úlohy namiesto
výsledku. Klient si tento identifikátor uloží, odpojí sa a neskôr sa opýta znova.
Môže sa opýtať aj po reštarte.

Predstavte si úlohu ako lístok z úschovne kabátov. Odovzdáte kabát a dostanete
lístok namiesto čakania pri pulte. Môžete odísť, vrátiť sa iba s
lístkom a opýtať sa, či je kabát pripravený. Lístok však nedokazuje, že
kabát je váš, takže obsluha aj tak overí, kto ste.

> [!IMPORTANT]
> Tasks je oficiálne rozšírenie MCP, **ktoré**, nie je súčasťou základného protokolu. Prehľad
> [rozšírení](https://modelcontextprotocol.io/extensions/overview)
> ho uvádza ako **beta**, na ceste k základnému protokolu (stav overený 2026-12-04; stránka
> neuvádza dátum prechodu do tejto fázy). Klienti a servery ho používajú až po
> dohodnutí. Python SDK 2.3.0 nemá vstavanú implementáciu Tasks.
> Obsahuje iba staršie experimentálne typy úloh z verzie 2025-11-25. Toto cvičenie
> implementuje samotný prenosový kontrakt rozšírenia pomocou rozširujúcich
> háčikov SDK: `Extension` a `MethodBinding` na strane servera a `ClientExtension`
> a `ResultClaim` na strane klienta.

## Ciele učenia

- Prihláste sa k `io.modelcontextprotocol/tasks` pre každú požiadavku a preukážte, že
  server nikdy nepoužíva Tasks pre klienta, ktorý sa k nemu neprihlásil.
- Spracujte oba tvary výsledku z jedného nástroja: okamžitý `CallToolResult` výsledok
  a `CreateTaskResult` s `resultType: "task"`.
- Uložte identifikátor úlohy, reštartujte klienta aj server a zisťujte stav toho istého
  identifikátora až do dokončenia pomocou `tasks/get`.
- Dodržte serverom navrhnuté `pollIntervalMs`a pri jeho absencii použite exponenciálne oneskorenie
  s náhodným rozptylom.
- Odpovedzte na požiadavku na vstup uprostred úlohy pomocou `tasks/update`.
- Prečítajte si terminálne výsledky a chyby a považujte `tasks/cancel` za požiadavku,
  nie za záruku.
- Odmietnite odovzdať identifikátor úlohy inému volajúcemu.
- Uplatňujte všeobecné pravidlá dohodnutia rozšírení z SEP-2133 na všetky
  rozšírenia, nielen na Tasks.

## Predpoklady

Dokončite lekcie o [bezstavových požiadavkách](../../03-GettingStarted/17-stateless-core/README.md),
[požiadavkách s viacerými výmenami](../../03-GettingStarted/18-multi-round-trip/README.md),
a [pokročilých funkciách protokolu](../mcp-protocol-features/README.md). Lekcia o
viacerých výmenách vysvetľuje `inputRequests` a `inputResponses`, ktoré
opätovne využíva Tasks.

| Jazyk | Verzia prostredia | Uzamknutá verzia SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Riešenie v jazyku Python](solution/python/README.md) |

Nie sú potrebné cloudové zdroje ani poverenia modelu. Ukážka používa
prenos stdio. Testy spúšťajú server aj cez Streamable HTTP, v
pamäti, s dvoma ukážkovými volajúcimi. Vyhraďte si približne 60 až 75 minút.

## Kedy použiť úlohu

Niekoľko funkcií MCP sa týka situácie „toto chvíľu potrvá“. Odpovedajú na rôzne
otázky.

| Mechanizmus | Na akú otázku odpovedá | Ako dlho trvá |
| --- | --- | --- |
| Oznámenia o priebehu | „Ako pokračuje táto požiadavka?“ | Iba kým je otvorený prúd odpovede na požiadavku. Pozrite si [pokročilé funkcie protokolu](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Odbery | „Upozorni ma, keď sa katalóg zmení.“ | Iba kým je otvorený `subscriptions/listen` prúd. Pozrite si [odbery](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | „Opýtam sa znova neskôr.“ | Server uchováva stav úlohy, takže pretrvá aj po odpojení, kým neuplynie jej TTL. |
| Kľúč idempotencie alebo kľúč operácie | „Už ste to vykonali?“ | Pokiaľ ho vaša aplikácia uchováva. Je to návrhové rozhodnutie aplikácie, nie funkcia MCP. |

Kľúč idempotencie zabraňuje tomu, aby opakované volanie zopakovalo vedľajší účinok. ID úlohy,
ktoré nástroj vráti ako text, je len obsahom bežného výsledku. V oboch
prípadoch všeobecný klient MCP nemôže zisťovať výsledok a server nikdy
nevráti `resultType: "task"`. Pri Tasks samotný protokol definuje
identifikátor, metódu zisťovania stavu, výmenu vstupov a terminálne stavy, takže
úlohu môže sledovať každý klient, ktorý podporuje toto rozšírenie.

## Dohodnutie rozšírenia

Pravidlá pre rozšírenia sú rovnaké bez ohľadu na to, ktoré používate. Stránka
[o správe verzií](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
uvádza:

- Identifikátory rozšírení **MUST** dodržiavať pravidlá pomenúvania `_meta` kľúčov s
  povinnou predponou. Identifikátor ako `tasks` samostatne nie je platný.
- Ak jedna strana podporuje rozšírenie a druhá nie, strana, ktorá ho podporuje,
  MUST **buď sa vrátiť k správaniu základného protokolu, alebo odmietnuť** požiadavku s príslušnou chybou.
  Rozšírenia
- SHOULD **dokumentovať očakávané záložné správanie.** SEP-2133

[dopĺňa, že](https://modelcontextprotocol.io/seps/2133-extensions) predpona dodávateľa
SHOULD **by mala byť obráteným názvom domény, napríklad** alebo
`io.modelcontextprotocol` . Oficiálne rozšírenia používajú predponu `com.example`.
`io.modelcontextprotocol` Vo verzii 2026-07-28 nie je podanie rúk, takže k dohodnutiu dochádza pri každej požiadavke.

Klient deklaruje rozšírenie v poli
požiadavky. Server inzeruje ten istý identifikátor v poli `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

v `capabilities.extensions` svojom
výsledku. Hodnota `server/discover` znamená „podporované, bez nastavení“. `{}` Toto cvičenie opisuje záložné správanie takto:

Klient nedeklaruje Tasks a zavolá...

| Server... | Dôvod | Spustí zostavu synchrónne a vráti bežný dokončený výsledok. |
| --- | --- | --- |
| `generate_report` | Návrat k správaniu základného protokolu funguje, takže server sa dokáže prispôsobiť. | pomocou |
| `generate_report` Vráti chybu `require_approval: true` | s `-32021` Schválenie počas vykonávania vyžaduje úlohu, preto server musí požiadavku odmietnuť. `data.requiredCapabilities.extensions`. | alebo |
| `tasks/get`, `tasks/update`Vráti chybu `tasks/cancel` | Špecifikácia Tasks to vyžaduje pre klientov, ktorí rozšírenie nedeklarovali. `-32021`. | SDK tiež vynucuje pravidlo predpony. Definovanie podtriedy |

rozšírenia `Extension` s
nepredponovaným identifikátorom vyvolá chybu `TypeError` hneď po tom, čo Python načíta
triedu.

## Ako funguje úloha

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

Úloha sa vždy nachádza v jednom z piatich stavov.

| Stav | Terminálny | Čo `tasks/get` obsahuje |
| --- | --- | --- |
| `working` | Nie | `pollIntervalMs` keď ho server navrhne |
| `input_required` | Nie | `inputRequests`, obsahuje každú nevybavenú požiadavku |
| `completed` | Áno | `result`, výsledok pôvodnej požiadavky, aj keď obsahuje `isError: true` |
| `failed` | Áno | `error`, chyba JSON-RPC, ktorá ukončila úlohu |
| `cancelled` | Áno | Nič navyše |

## Spustenie cvičenia

Nastavte [riešenie v jazyku Python](solution/python/README.md)a potom spustite tento príkaz z
`solution/python`:

```powershell
python -W error client.py
```

Klient spustí tri samostatné procesy servera cez stdio. Všetky tri používajú
ten istý súbor SQLite. Zobrazí sa výstup podobný tomuto:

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

| Výstup | Čo ukazuje |
| --- | --- |
| `protocolVersion` | Klient a server použili verziu 2026-07-28. |
| `withoutExtension` | Bez prihlásenia k rozšíreniu ten istý nástroj vrátil bežný výsledok. Nevytvorila sa žiadna úloha. |
| `approvalWithoutExtension` | Volanie, ktoré sa nedá dokončiť bez úlohy, bolo odmietnuté s chybou `-32021`. |
| `handle` | Po prihlásení k rozšíreniu server vrátil identifikátor úlohy. Klient ho uložil a odpojil sa. |
| `input requested` | Nový klient, komunikujúci s novým procesom servera, zisťoval stav uloženého identifikátora a zistil, že úloha čaká na schválenie. |
| `resumed` | Po schválení sa úloha dokončila a vrátila rovnaký text zostavy. |

### Prečítajte si záznam výmen

Spustenie cez Streamable HTTP je uložené v súbore
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Zobrazuje osem výmen: `server/discover`, `tools/call` ktorá vráti
úlohu, štyri `tasks/get` zisťovania stavu, jednu `tasks/update`a konečnú `tasks/get`.
Každá požiadavka obsahuje `io.modelcontextprotocol/protocolVersion: 2026-07-28`
v `_meta`. ID úloh sú nahradené hodnotou `<taskId>`. Tu je zisťovanie stavu, pri ktorom sa zistí, že
úloha čaká na vstup:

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

V tomto úryvku chýba niekoľko polí, napríklad `createdAt`, `ttlMs`,
identifikátor `requestedSchema`vyžiadania vstupu a `_meta`identifikátor servera. Všimnite si, že
`tasks/get` výsledok používa `resultType: "complete"`. Iba `CreateTaskResult`
z `tools/call` používa `"task"`.

Ak chcete overiť potvrdený záznam, spustite `python -W error wire_trace.py --check`
z `solution/python`.

## Poznajte pravidlá

Tieto pravidlá pochádzajú zo
[špecifikácie Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
ak tabuľka neuvádza inak. Kľúčové slová presne zodpovedajú špecifikácii.

| Pravidlo | Kľúčové slovo | Kde ho nájdete v cvičení | Zdroj |
| --- | --- | --- | --- |
| Server vráti `CreateTaskResult` klientovi, ktorý v tejto požiadavke nezahrnul rozšírenie | **MUST NOT** | `intercept_tool_call` najprv skontroluje deklarované rozšírenia požiadavky. | [Dohodnutie schopností][spec-negotiation] |
| Server vráti `CreateTaskResult` podľa vlastného uváženia, pri každej požiadavke | **MAY** | `word_count` vždy odpovie okamžite. `generate_report` vráti úlohu. | [Dohodnutie schopností][spec-negotiation] |
| Klient, ktorý rozšírenie deklaruje, je pripravený spracovať buď `CallToolResult` alebo `CreateTaskResult` | **MUST** | `TasksClientExtension` uvádza `resultType: "task"`. | [Dohodnutie schopností][spec-negotiation] |
| Server, ktorý nedokáže obslúžiť klienta bez deklarácie bez úlohy, vráti `-32021` a uvedie názov rozšírenia | **MUST** | `require_approval` bez prihlásenia k rozšíreniu | [Dohodnutie schopností][spec-negotiation] |
| `resultType` je `"task"` v `CreateTaskResult` a nikdy nie v inom výsledku | **MUST**, **MUST NOT** | Identifikátory používajú `"task"`. `tasks/*` výsledky používajú `"complete"`. | [Polymorfné výsledky][spec-polymorphic] |
| Server vráti `CreateTaskResult` iba po trvalom vytvorení úlohy | **MUST NOT** | Záznam SQLite sa potvrdí pred vrátením identifikátora. | [Vytvorenie úlohy][spec-creation] |
| Klienti rešpektujú `pollIntervalMs`, ktoré sa môže počas úlohy zmeniť | **SHOULD**, **MAY** | `TaskClient.wait` používa najnovší interval: 250 ms počas práce, 1000 ms pri čakaní na vstup. | [Zisťovanie stavu úlohy][spec-polling] |
| Klienti ukladajú ID úloh, aby bolo možné po reštarte pokračovať v zisťovaní stavu | **SHOULD** | `save_handle` a `load_handle` | [Zisťovanie stavu úlohy][spec-polling] |
| Pri `input_required`, `inputRequests` obsahuje každú nevybavenú požiadavku | **MUST** | `tasks/get` vracia `approval-1` až do jej zodpovedania. | [Zisťovanie stavu úlohy][spec-polling] |
| Klienti považujú každú položku `inputRequests` za ekvivalentnú samostatnú požiadavku | **MUST** | Predvolená politika odpovedí, `decline_all`, odmieta všetko, čo osoba neskontrolovala. | [Požiadavky na aktualizáciu úlohy][spec-update] |
| Každý kľúč `inputRequests` je počas životnosti úlohy jedinečný | **MUST** | `approval-1` sa odošle raz. Klient odpovie na každý kľúč raz. | [Požiadavky na aktualizáciu úlohy][spec-update] |
| Server potvrdí `tasks/update` prázdnym výsledkom a ignoruje kľúče, ktoré nie sú čakajúce | **MUSÍ**, **MALO BY** | Neznáme a opakované kľúče sa potvrdia, ale nemajú žiadny účinok. | [Požiadavky na aktualizáciu úlohy][spec-update] |
| Na zrušenie sa používa `tasks/cancel`, nikdy nie `notifications/cancelled` | **NESMIE** | `TaskClient.cancel` | [Zrušenie úlohy][spec-cancel] |
| Po potvrdení zrušenia môže stav zostať `working` a môže skončiť v inom stave než `cancelled` | **MÔŽE** | Prebiehajúca úloha sa zastaví pri nasledujúcom kroku. Dokončená úloha zostane `completed`. | [Zrušenie úlohy][spec-cancel] |
| `failed` sa nikdy nepoužíva pre výsledok nástroja so stavom `isError: true`. Neúspešná úloha obsahuje `error`a mala by obsahovať `statusMessage` | **NESMIE**, **MUSÍ**, **MALO BY** | Odmietnuté schválenie má stav `completed` so stavom `isError`. Chyba vykresľovača má stav `failed` so stavom `-32603`. | [Chyby vykonania úlohy][spec-exec-errors] |
| V protokole Streamable HTTP klient nastaví `Mcp-Name` na `params.taskId` pre `tasks/get`, `tasks/update`, a `tasks/cancel` | **MUSÍ** | Modely požiadaviek nastavujú `name_param = "taskId"`, takže SDK doplní hlavičku. | [Hlavičky smerovania][spec-routing] |
| Neplatný alebo neznámy `taskId` vráti `-32602` | **MUSÍ** pre `tasks/get`, **MALO BY** pre aktualizáciu a zrušenie | Všetky tri metódy vrátia `-32602` „Failed to retrieve task: Task not found“. | [Chyby protokolu][spec-protocol-errors] |
| Klient, ktorý nedeklaruje rozšírenie a odošle `tasks/get`, `tasks/update`, alebo `tasks/cancel` dostane `-32021` | **MUSÍ** | `_load` volá SDK `require_client_extension`. | [Chyby protokolu][spec-protocol-errors] |
| ID úloh majú dostatok entropie, takže ich tretia strana nedokáže uhádnuť | **MUSÍ** | `secrets.token_urlsafe(32)` | [Bezpečnostné aspekty][spec-security] |
| Server overuje a autorizuje každú požiadavku na úlohu | **MUSÍ** | Každá úloha sa ukladá spolu s vlastníkom a načíta sa iba pre tohto vlastníka. | [Bezpečnostné aspekty][spec-security] |
| Po uplynutí TTL môže server označiť úlohu ako `failed` a odstrániť ju | **MÔŽE** | Laboratórne cvičenie odstráni úlohu, ktorej platnosť uplynula, a vráti `-32602` „Task has expired“. | [Priebežné zisťovanie stavu úlohy][spec-polling] |
| V protokole HTTP server odmietne `Mcp-Name` hlavičku, ktorá sa nezhoduje s telom, s HTTP 400 a `-32020` | **MUSÍ** (základná) | `check_routing_header` | [Overenie servera Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Precvičenie v tomto laboratórnom cvičení

Tieto voľby nie sú požiadavkami špecifikácie. Ide o inžinierske postupy, ktoré
zvyšujú bezpečnosť laboratórneho cvičenia alebo uľahčujú jeho pochopenie.

- **Rovnaká chyba pri úlohe iného volajúceho.** Špecifikácia vyžaduje
  kontrolu autorizácie pri každej požiadavke na úlohu, ale nedefinuje chybu pre
  nesprávneho volajúceho. Laboratórne cvičenie vráti rovnakú chybu `-32602` „Task not found“ ako pri
  chýbajúcej úlohe, takže volajúci nemôže zistiť, či úloha niekoho iného
  existuje.
- **Postupné čakanie s náhodným rozptylom.** Keď server navrhne interval, klient
  čaká daný čas plus náhodný rozptyl až do 10 %, čím sa rozloží záťaž mnohých
  klientov. Ak server interval nenavrhne, čakanie sa predlžuje od 1 sekundy až na
  30 sekúnd.
- **`Mcp-Name` overovanie pre `tasks/*`.** Tabuľka hlavičiek základnej špecifikácie uvádza
  `Mcp-Name` iba pre `tools/call`, `resources/read`, a `prompts/get`, a
  SDK kontroluje iba tieto metódy. Keďže špecifikácia Tasks vyžaduje, aby klienti
  odosielali `Mcp-Name` na smerovanie, laboratórne cvičenie uplatňuje pravidlo overovania servera základnej špecifikácie
  aj na `tasks/*` , aby smerovač a server nikdy nemali nezhodu v tom,
  pre ktorú úlohu je požiadavka určená.
- **Odložený pracovník.** Simulovaný report sa pri každom
  načítaní úlohy posunie o jeden krok podľa času. Vďaka tomu sú testy deterministické.
  Skutočný server vykonáva prácu na pozadí alebo vo fronte.
- **Úložisko SQLite.** SQLite stačí na preukázanie, že úloha pretrvá aj po
  reštarte. Nasadenie s viacerými inštanciami servera potrebuje zdieľané úložisko
  alebo smerovanie podľa `Mcp-Name` na inštanciu, ktorá úlohu uchováva.
- **Lokálny principal v protokole stdio.** Protokol stdio nemá autentifikáciu, takže každá
  úloha stdio patrí lokálnemu používateľovi. Cez HTTP patria úlohy
  autentifikovanému volajúcemu.
- **Pevne nastavené ukážkové tokeny.** Testy HTTP akceptujú `alice-token` a
  `bob-token`. Skutočný server overuje tokeny, ktoré vydá autorizačný server
  .

> [!WARNING]
> ID úlohy nedokazuje, že volajúci má oprávnenie úlohu zobraziť. Špecifikácia
> dovoľuje serveru považovať ID úloh za nosné tokeny pre jeho uložený stav, ale
> stále vyžaduje kontrolu autentifikácie a autorizácie pri každej požiadavke na
> úlohu. Priraďte každú úlohu volajúcemu, ktorý ju vytvoril.

## Oboznámenie sa so serverom

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) definuje jednu triedu rozšírenia.
`intercept_tool_call` sa spustí pred bežným spracovaním nástrojov v SDK, takže môže
zvoliť tvar výsledku:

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

`methods()` registruje `tasks/get`, `tasks/update`, a `tasks/cancel` ako
`MethodBinding` objekty, ktoré SDK poskytuje iba pri verzii protokolu
2026-07-28. Každá metóda úlohy načíta úlohu rovnakým spôsobom a v tomto poradí:

1. Skontrolujte, či `Mcp-Name` zodpovedá `params.taskId` cez HTTP.
2. Skontrolujte, či táto požiadavka deklarovala rozšírenie.
3. Načítajte úlohu iba pre volajúceho, ktorý je jej vlastníkom.
4. Ak uplynula platnosť TTL, odstráňte úlohu a vráťte chybu.
5. Posuňte simulovanú prácu na aktuálny čas.

`tasks/cancel` iba zaznamená zámer. Prebiehajúca úloha sa zastaví na hranici nasledujúceho
kroku. Úloha čakajúca na vstup nemá rozpracovanú prácu, takže sa
zruší okamžite. Úloha, ktorá sa už skončila, si ponechá svoj koncový stav.

Laboratórne cvičenie neimplementuje `tasks/result` ani `tasks/list`. Patria do
staršieho experimentálneho rozhrania Tasks API a v tomto rozšírení neexistujú.

## Oboznámenie sa s klientom

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ponúka dva spôsoby používania úlohy.

- **Transparentný.** `TasksClientExtension` deklaruje rozšírenie a získava
  výsledky pomocou `resultType: "task"`. `Client.call_tool` a potom za vás zisťuje stav úlohy
  a vracia konečný `CallToolResult`, takže váš kód vyzerá rovnako
  ako volanie, ktoré úlohu nepoužilo.
- **Explicitný.** `session.call_tool(..., allow_claimed=True)` vráti surový
  identifikátor. Uložte si ho a neskôr ho odovzdajte metóde `TaskClient.wait`, ktorá zisťuje stav, odpovedá
  na každú požiadavku na vstup raz a vracia koncový stav.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` prevádza ukončenú úlohu na to, čo by `tools/call` vrátila
. Vyvolá `MCPError` pre `failed` a `TaskCancelledError` pre
`cancelled`.

> [!NOTE]
> Ukážka automaticky schváli požiadavku na vstup, aby sa dala spustiť bez
> vašej účasti. V skutočnom hostiteľskom prostredí zobrazte požiadavku na vyžiadanie vstupu človeku, rovnako ako pri
> priamej `elicitation/create` požiadavke. Úloha nie je kanálom s vyššou mierou dôvery.

## Overenie správania

V adresári [`solution/python`](solution/python/README.md)spustite 21 testov v
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Väčšina testov kontroluje aj záporný prípad, takže zlyhajú zo správneho dôvodu, ak
sa správanie poruší.

| Test | Čo overuje |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Bez výslovného súhlasu volanie vráti úplný výsledok a úložisko úloh zostane prázdne. Rovnaké volanie s výslovným súhlasom vytvorí jednu úlohu. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, a `tasks/cancel` od klienta, ktorý nedeklaroval rozšírenie, vrátia `-32021` a uvedú názov rozšírenia. Odmietnuté zrušenie nemá žiadny účinok. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Volanie, ktoré nemožno vykonať bez úlohy, sa odmietne a žiadna úloha sa nevytvorí. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` inzeruje rozšírenie vo verzii 2026-07-28. Identifikátor bez predpony sa odmietne. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Klient, ktorý udelil súhlas, dostane okamžitý výsledok z `word_count` a úlohu z `generate_report`. Neplatné argumenty vrátia chybu nástroja, nie úlohu. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` vráti konečný výsledok úlohy. |
| `test_task_survives_client_and_server_restart` | Nový server a nový klient používajúci ten istý súbor SQLite obnovia uložený identifikátor a dokončia úlohu. Uložený identifikátor neobsahuje vlastníka. Prázdne úložisko vráti „Task not found“. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Pri vypnutom náhodnom rozptyle a falošných hodinách klient čaká presne navrhnuté intervaly (250 ms a potom 1000 ms počas čakania na vstup). Každá `tasks/*` požiadavka nesie ID úlohy v `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Precvičenie: náhodný rozptyl iba predlžuje čakanie a zostáva pod 10 %. Ak interval nie je navrhnutý, oneskorenie sa zdvojnásobuje až do 30 sekúnd. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Nesprávna alebo chýbajúca `Mcp-Name` vráti HTTP 400 a `-32020`. Správna vráti úlohu. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` odpovedá `approval-1`, úloha pokračuje a dokončí sa. Neznáme a opakované kľúče sa ignorujú. |
| `test_declined_input_completes_with_tool_error_not_failed` | Odmietnuté schválenie sa skončí so stavom `completed` so stavom `isError: true`, nie so stavom `failed`. |
| `test_completed_task_carries_the_tool_result` | Dokončená úloha obsahuje výsledok nástroja. Prebiehajúca úloha zatiaľ výsledok nemá. |
| `test_failed_task_carries_the_json_rpc_error` | Neúspešná úloha obsahuje `-32603` a správu o stave. `final_result` vyvolá túto chybu. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Po potvrdení zrušenia je úloha stále v stave `working`. Zruší sa `cancelled` až po nasledujúcom kroku. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Zrušenie dokončenej úlohy ponechá jej stav `completed`. Úloha čakajúca na vstup sa zruší okamžite. |
| `test_different_principal_is_denied_the_handle` | Iný volajúci so správnym ID úlohy dostane „Task not found“ zo všetkých troch metód úlohy. Úloha vlastníka sa napriek tomu dokončí. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Neznáme a úlohy, ktorých platnosť uplynula, vrátia `-32602`, a úloha, ktorej platnosť uplynula, sa odstráni. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Potvrdený záznam komunikácie obsahoval pri každej požiadavke hodnotu 2026-07-28. Zníženie verzie alebo chýbajúce `Mcp-Name` sa rozpozná. |
| `test_fresh_capture_matches_the_committed_trace` | Nový záznam komunikácie zodpovedá potvrdenému záznamu. |
| `test_documented_client_resumes_in_new_processes` | `client.py` sa spúšťa v skutočných podprocesoch, vypíše vyššie uvedený report a odstráni svoj adresár so stavom. |

## Riešenie problémov

| Príznak | Príčina a riešenie |
| --- | --- |
| `-32021` „Klient nedeklaroval požadované rozšírenie“ | Požiadavka nedeklarovala `io.modelcontextprotocol/tasks`. Odovzdajte `extensions=[TasksClientExtension()]` do `Client`. Deklarácia platí pre každú požiadavku, preto ju musia obsahovať všetky požiadavky na úlohu. |
| `-32602` „Failed to retrieve task: Task not found“ | ID je nesprávne, úloha patrí inému volajúcemu alebo bol server spustený s iným `--db` súborom. |
| `-32602` „Failed to retrieve task: Task has expired“ | Uplynula 15-minútová platnosť TTL úlohy. Spustite novú úlohu. |
| HTTP 400 s chybou `-32020` | `Mcp-Name` sa nezhoduje s `params.taskId`. Odosielajte modely požiadaviek úlohy z `client.py`, ktoré za vás nastavia hlavičku. |
| `UnexpectedClaimedResult` | Zavolali ste `session.call_tool` na výsledku úlohy bez `allow_claimed=True`. Použite `Client.call_tool`, alebo odovzdajte `allow_claimed=True` a spracujte identifikátor sami. |
| `test_fresh_capture_matches_the_committed_trace` zlyhá po aktualizácii SDK | Záznam trasovania obsahuje názov a verziu klienta v SDK. Znova ho vygenerujte pomocou `python -W error wire_trace.py` a skontrolujte rozdiely. |

## Čo toto nahrádza

Špecifikácia z 25. 11. 2025 obsahovala experimentálny nástroj
[na prácu s úlohami](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
v základnom protokole. Používal `task` parameter
`tasks/result` metódu a `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) presunul
úlohy do tohto rozšírenia a zmenil návrh:

- Server pri každej požiadavke rozhoduje, či vráti úlohu. Klient iba
  deklaruje, že ju dokáže spracovať.
- `tasks/get` vracia konečný výsledok priamo, takže neexistuje `tasks/result`.
- Neexistuje `tasks/list`, takže jeden volajúci nemôže zistiť úlohy iného
  volajúceho.
- Vstup počas spracovania používa `inputRequests` a `tasks/update`, teda rovnaké tvary
  ako požiadavky s viacerými spiatočnými volaniami.

Rozšírenie nie je kompatibilné s experimentálnou verziou na úrovni prenosu. Nekopírujte
staršie `tasks/result` ani `tasks/list` príklady do aktuálnej
implementácie. Server tohto laboratórneho cvičenia odpovedá na obe metódy chybou `-32601` Method
not found.

Toto laboratórne cvičenie nadväzuje praktickou ukážkou na odsek o úlohách v časti
[pokročilé funkcie protokolu](../mcp-protocol-features/README.md#logging-and-extensions),
, ktorá zámerne neuvádza úlohy. Ďalšie rozšírenia Beta nájdete v časti
[Rozšírenia Beta](../mcp-beta-extensions/README.md).

## Obmedzenia

Tieto časti neboli otestované. Považujte ich za **NEOVERENÉ**.

- Iné jazyky. Dokumentované je tu iba riešenie v Pythone.
- Skutočné OAuth, TLS a sieťové poslucháče. Testy HTTP používajú pamäťový
  transport ASGI a pevne nastavené demo tokeny.
- `notifications/tasks` cez `subscriptions/listen`. Server **MAY** odosielať
  stav úlohy týmto spôsobom, ale toto laboratórne cvičenie používa iba dotazovanie.
- Obmedzovanie frekvencie požiadaviek na strane servera pre klientov, ktorí sa dopytujú častejšie než
  `pollIntervalMs`.
- Smerovanie podľa `Mcp-Name` naprieč viacerými inštanciami servera.
- Odpovede `-32601` pre `tasks/result` a `tasks/list` boli overené
  manuálnou požiadavkou, nie testom.

## Pôvod zdrojov

- [Prehľad rozšírenia Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  a [prehľad rozšírení](https://modelcontextprotocol.io/extensions/overview),
  , ktorý uvádza fázu Beta. Fázy sú definované v dokumente
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Špecifikácia a schéma Tasks, pripnuté na `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  a
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Rozšírenie Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  a [SEP-2133: Rozšírenia](https://modelcontextprotocol.io/seps/2133-extensions).
- Stránky základného protokolu z 28. 7. 2026:
  [vyjednávanie o rozšíreniach](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [kódy chýb](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  a [overenie servera Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (nainštalovaný balík wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` spracovanie),
  `mcp/server/request_state.py` (`authenticated_principal`), a
  `mcp_types/_types.py` (typy úloh dostupné iba v špecifikácii z 25. 11. 2025).

Vráťte sa na [študijnú cestu modulu](../README.md#lessons-and-sample-projects).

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
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->