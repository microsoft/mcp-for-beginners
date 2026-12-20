# Rozšírenie Tasks: vráťte úlohu, nie prísľub

Táto lekcia vychádza zo špecifikácie [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Niektoré volania nástrojov trvajú dlhšie, než by mal klient čakať. Pomocou rozšírenia Tasks
môže server odpovedať `tools/call` správou o úlohe namiesto
výsledku. Klient si uloží túto správu, odpojí sa a neskôr sa opýta znova.
Môže sa opýtať aj po reštarte.

Predstavte si úlohu ako lístok z úschovne kabátov. Odovzdáte kabát a dostanete
lístok namiesto čakania pri pulte. Môžete odísť, vrátiť sa len s
lístkom a opýtať sa, či je kabát pripravený. Lístok však nedokazuje, že
kabát patrí vám, takže obsluha aj tak overí vašu totožnosť.

> [!IMPORTANT]
> Tasks je oficiálne rozšírenie MCP, **nie je však**, súčasťou základného protokolu. Prehľad
> [rozšírení](https://modelcontextprotocol.io/extensions/overview)
> ho uvádza ako **beta verziu**, na ceste k zaradeniu do jadra (stav overený 2026-12-04; stránka
> neuvádza dátum prechodu do tejto fázy). Klienti a servery ho používajú až po
> vyjednaní podpory. Python SDK 2.3.0 nemá zabudovanú implementáciu Tasks.
> Podporuje iba staršie experimentálne typy úloh z verzie 2025-11-25. Toto laboratórne cvičenie
> implementuje samotný wire kontrakt rozšírenia pomocou rozširujúcich
> háčikov SDK: `Extension` a `MethodBinding` na strane servera a `ClientExtension`
> a `ResultClaim` na strane klienta.

## Ciele výučby

- Zapnúť podporu pre `io.modelcontextprotocol/tasks` každú požiadavku a ukázať, že
  server nikdy nepoužije Tasks pre klienta, ktorý podporu nezapol.
- Spracovať oba tvary výsledku jedného nástroja: okamžitý `CallToolResult` výsledok
  a `CreateTaskResult` výsledok s `resultType: "task"`.
- Uložiť identifikátor úlohy, reštartovať klienta aj server a opýtať sa na stav toho istého
  identifikátora až do dokončenia pomocou `tasks/get`.
- Rešpektovať navrhovanú hodnotu `pollIntervalMs`a použiť exponenciálne čakanie s
  náhodným rozptylom, keď server hodnotu nenavrhne.
- Odpovedať na požiadavku na vstup počas vykonávania úlohy pomocou `tasks/update`.
- Čítať konečné výsledky a chyby a považovať `tasks/cancel` za požiadavku,
  nie za záruku.
- Odmietnuť identifikátor úlohy inému volajúcemu.
- Uplatňovať všeobecné pravidlá vyjednávania podpory rozšírení podľa SEP-2133 na každé
  rozšírenie, nielen na Tasks.

## Predpoklady

Dokončite lekcie [bezstavových požiadaviek](../../03-GettingStarted/17-stateless-core/README.md),
[požiadaviek s viacerými výmenami](../../03-GettingStarted/18-multi-round-trip/README.md),
a [pokročilých funkcií protokolu](../mcp-protocol-features/README.md). Lekcia o
požiadavkách s viacerými výmenami vysvetľuje `inputRequests` a `inputResponses`, ktoré
Tasks opakovane používa.

| Jazyk | Runtime | Uzamknutá verzia SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Riešenie v jazyku Python](solution/python/README.md) |

Nie sú potrebné cloudové prostriedky ani prihlasovacie údaje modelu. Ukážka používa
prenos stdio. Testy tiež spúšťajú server cez Streamable HTTP, v
pamäti, s dvoma ukážkovými volajúcimi. Vyhraďte si približne 60 až 75 minút.

## Vedieť, kedy použiť úlohu

Viaceré funkcie MCP riešia situáciu „toto chvíľu potrvá“. Odpovedajú na rôzne
otázky.

| Mechanizmus | Otázka, na ktorú odpovedá | Ako dlho trvá |
| --- | --- | --- |
| Oznámenia o priebehu | „Ako pokračuje táto požiadavka?“ | Len kým je otvorený prúd odpovede na požiadavku. Pozrite si [pokročilé funkcie protokolu](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Odbery | „Dajte mi vedieť, keď sa zmení katalóg.“ | Len kým je otvorený `subscriptions/listen` prúd. Pozrite si [odbery](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | „Opýtam sa znova neskôr.“ | Server uchováva stav úlohy, takže úloha pretrvá aj po odpojení, kým nevyprší jej TTL. |
| Kľúč idempotencie alebo kľúč operácie | „Urobili ste to už?“ | Tak dlho, ako ho vaša aplikácia uchováva. Je to rozhodnutie pri návrhu aplikácie, nie funkcia MCP. |

Kľúč idempotencie zabraňuje opakovaniu vedľajšieho účinku pri opakovanom volaní. ID úlohy
vrátené nástrojom ako text je iba obsah v bežnom výsledku. V oboch
prípadoch všeobecný klient MCP nemôže zisťovať stav výsledku a server nikdy
nevráti `resultType: "task"`. V prípade Tasks protokol sám definuje
identifikátor, metódu zisťovania stavu, výmenu vstupov a konečné stavy, takže
každý klient podporujúci rozšírenie môže úlohu sledovať.

## Vyjednanie podpory rozšírenia

Pre všetky rozšírenia platia rovnaké pravidlá bez ohľadu na to, ktoré použijete. Stránka
[o správe verzií](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
uvádza:

- Identifikátory rozšírení **MUSIA** dodržiavať pravidlá pomenovania `_meta` kľúčov s
  povinnou predponou. Identifikátor ako `tasks` samostatne nie je platný.
- Ak jedna strana podporuje rozšírenie a druhá nie, strana, ktorá ho podporuje,
  MUSÍ **buď** obnoviť správanie základného protokolu, alebo odmietnuť
  požiadavku s príslušnou chybou.
- Rozšírenia **BY MALI** dokumentovať očakávané náhradné správanie.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) dodáva, že
predpona dodávateľa **BY MALA** byť názvom domény v obrátenom poradí, napríklad
`io.modelcontextprotocol` alebo `com.example`. Oficiálne rozšírenia používajú predponu
`io.modelcontextprotocol` .

Vo verzii 2026-07-28 neexistuje nadväzovanie spojenia, preto sa podpora vyjednáva pri každej požiadavke.
Klient deklaruje rozšírenie v poli `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Server uvádza rovnaký identifikátor v poli `capabilities.extensions` vo
svojom `server/discover` výsledku. Hodnota `{}` znamená „podporované, bez nastavení“.

Toto laboratórne cvičenie dokumentuje náhradné správanie takto:

| Klient nedeklaruje Tasks a volá... | Server... | Prečo |
| --- | --- | --- |
| `generate_report` | Spustí zostavu synchrónne a vráti bežný dokončený výsledok. | Návrat k základnému správaniu funguje, takže server sa dokáže prispôsobiť. |
| `generate_report` s `require_approval: true` | Vráti chybu `-32021` s `data.requiredCapabilities.extensions`. | Schválenie počas vykonávania vyžaduje úlohu, takže server musí požiadavku odmietnuť. |
| `tasks/get`, `tasks/update`, alebo `tasks/cancel` | Vráti chybu `-32021`. | Špecifikácia Tasks to vyžaduje pre klientov, ktorí rozšírenie nedeklarovali. |

SDK tiež vynucuje pravidlo predpony. Definovanie podtriedy `Extension` s
identifikátorom bez predpony vyvolá výnimku `TypeError` hneď, ako Python načíta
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

Úloha má vždy jeden z piatich stavov.

| Stav | Konečný | Čo `tasks/get` obsahuje |
| --- | --- | --- |
| `working` | Nie | `pollIntervalMs` keď ho navrhne server |
| `input_required` | Nie | `inputRequests`, obsahuje všetky nevybavené požiadavky |
| `completed` | Áno | `result`, výsledok pôvodnej požiadavky, aj keď obsahuje `isError: true` |
| `failed` | Áno | `error`, chybu JSON-RPC, ktorá ukončila úlohu |
| `cancelled` | Áno | Nič navyše |

## Spustenie laboratórneho cvičenia

Nastavte [riešenie v jazyku Python](solution/python/README.md)a potom spustite tento príkaz z
`solution/python`:

```powershell
python -W error client.py
```

Klient spustí tri samostatné procesy servera cez stdio. Všetky tri používajú
rovnaký súbor SQLite. Zobrazí sa výstup podobný tomuto:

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

| Výstup | Čo zobrazuje |
| --- | --- |
| `protocolVersion` | Klient a server použili verziu 2026-07-28. |
| `withoutExtension` | Bez zapnutia podpory nástroj vrátil bežný výsledok. Nevytvorila sa žiadna úloha. |
| `approvalWithoutExtension` | Volanie, ktoré sa nedá dokončiť bez úlohy, bolo odmietnuté s chybou `-32021`. |
| `handle` | Po zapnutí podpory server vrátil identifikátor úlohy. Klient ho uložil a odpojil sa. |
| `input requested` | Nový klient komunikoval s novým procesom servera, zistil stav uloženej úlohy a zistil, že úloha čaká na schválenie. |
| `resumed` | Po schválení sa úloha dokončila a vrátila rovnaký text zostavy. |

### Čítanie záznamu komunikácie

Záznam behu cez Streamable HTTP je uložený v súbore
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Zobrazuje osem výmen: `server/discover`, `tools/call` ktorá vráti
úlohu, štyri `tasks/get` dopyty na stav, `tasks/update`a konečný `tasks/get`.
Každá požiadavka obsahuje `io.modelcontextprotocol/protocolVersion: 2026-07-28`
v `_meta`. ID úloh sú nahradené reťazcom `<taskId>`. Tu je dopyt na stav, pri ktorom sa zistí, že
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
pole `requestedSchema`a pole `_meta`servera. Všimnite si, že
`tasks/get` výsledok používa `resultType: "complete"`. Iba `CreateTaskResult`
z `tools/call` používa `"task"`.

Ak chcete skontrolovať potvrdený záznam, spustite `python -W error wire_trace.py --check`
z `solution/python`.

## Poznajte pravidlá

Tieto pravidlá pochádzajú zo
[špecifikácie Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
pokiaľ tabuľka neuvádza inak. Kľúčové slová presne zodpovedajú špecifikácii.

| Pravidlo | Kľúčové slovo | Kde sa s tým stretnete v laboratórnom cvičení | Zdroj |
| --- | --- | --- | --- |
| Server vráti `CreateTaskResult` klientovi, ktorý v danej požiadavke nezahrnul rozšírenie | **NESMIE** | `intercept_tool_call` Najprv sa kontrolujú deklarované rozšírenia požiadavky. | [Vyjednávanie schopností][spec-negotiation] |
| Server vráti `CreateTaskResult` podľa vlastného uváženia pri každej požiadavke | **MÔŽE** | `word_count` vždy odpovedá okamžite. `generate_report` vráti úlohu. | [Vyjednávanie schopností][spec-negotiation] |
| Klient, ktorý deklaruje podporu, je pripravený spracovať buď `CallToolResult` alebo `CreateTaskResult` | **MUSÍ** | `TasksClientExtension` uvádza `resultType: "task"`. | [Vyjednávanie schopností][spec-negotiation] |
| Server, ktorý nedokáže obslúžiť klienta bez deklarovanej podpory bez úlohy, vráti `-32021` a uvedie názov rozšírenia | **MUSÍ** | `require_approval` bez zapnutia podpory | [Vyjednávanie schopností][spec-negotiation] |
| `resultType` je `"task"` v `CreateTaskResult` a nikdy nie v inom výsledku | **MUSÍ**, **NESMIE** | Identifikátory používajú `"task"`. `tasks/*` výsledky používajú `"complete"`. | [Polymorfné výsledky][spec-polymorphic] |
| Server vráti `CreateTaskResult` iba po trvalom vytvorení úlohy | **NESMIE** | Záznam SQLite sa potvrdí pred vrátením identifikátora. | [Vytvorenie úlohy][spec-creation] |
| Klienti rešpektujú `pollIntervalMs`, ktorá sa môže počas úlohy zmeniť | **BY MALI**, **MÔŽU** | `TaskClient.wait` používa najnovší interval: 250 ms počas spracovania, 1000 ms počas čakania na vstup. | [Zisťovanie stavu úlohy][spec-polling] |
| Klienti uchovávajú ID úloh, aby bolo možné pokračovať v zisťovaní stavu po reštarte | **BY MALI** | `save_handle` a `load_handle` | [Zisťovanie stavu úlohy][spec-polling] |
| V prípade `input_required`, `inputRequests` obsahuje všetky nevybavené požiadavky | **MUSÍ** | `tasks/get` vracia `approval-1` až do odpovede. | [Zisťovanie stavu úlohy][spec-polling] |
| Klienti považujú každú položku `inputRequests` za rovnocennú samostatnú požiadavku | **MUSIA** | Predvolená politika odpovedí `decline_all`odmieta všetko, čo osoba neskontrolovala. | [Požiadavky na aktualizáciu úlohy][spec-update] |
| Každý kľúč `inputRequests` je jedinečný počas celej životnosti úlohy | **MUSÍ** | `approval-1` sa vydáva iba raz. Klient odpovedá na každý kľúč iba raz. | [Požiadavky na aktualizáciu úlohy][spec-update] |
| Server potvrdí `tasks/update` prázdnym výsledkom a ignoruje kľúče, ktoré nie sú čakajúce | **MUSÍ**, **MALO BY** | Neznáme a opakované kľúče sa potvrdia, ale nemajú žiadny účinok. | [Požiadavky na aktualizáciu úlohy][spec-update] |
| Zrušenie používa `tasks/cancel`, nikdy `notifications/cancelled` | **NESMIE** | `TaskClient.cancel` | [Zrušenie úlohy][spec-cancel] |
| Po potvrdení zrušenia môže stav zostať `working` a môže skončiť v inom stave než `cancelled` | **MÔŽE** | Pracujúca úloha sa zastaví pri ďalšom kroku. Dokončená úloha zostane `completed`. | [Zrušenie úlohy][spec-cancel] |
| `failed` sa nikdy nepoužíva pre výsledok nástroja s `isError: true`. Neúspešná úloha obsahuje `error`, a malo by obsahovať `statusMessage` | **NESMIE**, **MUSÍ**, **MALO BY** | Odmietnuté schválenie je `completed` s `isError`. Chyba vykresľovača je `failed` s `-32603`. | [Chyby pri vykonávaní úlohy][spec-exec-errors] |
| V prípade Streamable HTTP klient nastaví `Mcp-Name` na `params.taskId` pre `tasks/get`, `tasks/update`, a `tasks/cancel` | **MUSÍ** | Modely požiadaviek nastavia `name_param = "taskId"`, takže SDK doplní hlavičku. | [Hlavičky smerovania][spec-routing] |
| Neplatný alebo neznámy `taskId` vráti `-32602` | **MUSÍ** pre `tasks/get`, **MALO BY** pre aktualizáciu a zrušenie | Všetky tri metódy vrátia `-32602` „Nepodarilo sa načítať úlohu: Úloha sa nenašla“. | [Chyby protokolu][spec-protocol-errors] |
| Klient, ktorý nedeklaroval rozšírenie a odošle `tasks/get`, `tasks/update`alebo `tasks/cancel` dostane `-32021` | **MUSÍ** | `_load` volania SDK `require_client_extension`. | [Chyby protokolu][spec-protocol-errors] |
| ID úloh majú dostatočnú entropiu, aby ich tretia strana nemohla uhádnuť | **MUSÍ** | `secrets.token_urlsafe(32)` | [Bezpečnostné aspekty][spec-security] |
| Server overuje a autorizuje každú požiadavku na úlohu | **MUSÍ** | Každá úloha sa ukladá spolu s údajom o vlastníkovi a načíta sa len pre tohto vlastníka. | [Bezpečnostné aspekty][spec-security] |
| Po uplynutí TTL môže server označiť úlohu ako `failed` a odstrániť ju | **MÔŽE** | Laboratórna úloha odstráni úlohu po uplynutí platnosti a vráti `-32602` „Platnosť úlohy vypršala“. | [Prieskum úlohy][spec-polling] |
| V prípade HTTP server odmietne `Mcp-Name` hlavičku, ktorá sa nezhoduje s telom, odpoveďou HTTP 400 a `-32020` | **MUSÍ** (jadrovým) | `check_routing_header` | [Overovanie servera Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Prax v tomto laboratórnom cvičení

Tieto voľby nie sú požiadavkami špecifikácie. Ide o technické postupy, ktoré
zvyšujú bezpečnosť cvičenia alebo uľahčujú jeho sledovanie.

- **Rovnaká chyba pre úlohu iného volajúceho.** Špecifikácia vyžaduje
  overenie autorizácie pri každej požiadavke na úlohu, ale nedefinuje chybu pre
  nesprávneho volajúceho. Cvičenie vracia rovnakú chybu `-32602` „Úloha sa nenašla“ ako
  pri chýbajúcej úlohe, takže volajúci nemôže zistiť, či úloha niekoho iného
  existuje.
- **Spätné čakanie s náhodným rozptylom.** Keď server navrhne interval, klient
  čaká tento čas plus náhodný rozptyl až do 10 %, čím sa rozložia požiadavky mnohých
  klientov. Bez návrhu klient predlžuje čakanie z 1 sekundy až na maximálne 30
  sekúnd.
- **`Mcp-Name` overovanie pre `tasks/*`.** Tabuľka hlavičiek jadra uvádza
  `Mcp-Name` iba pre `tools/call`, `resources/read`, a `prompts/get`, a
  SDK overuje iba tieto metódy. Keďže špecifikácia Tasks vyžaduje, aby klienti
  odosielali `Mcp-Name` na smerovanie, cvičenie uplatňuje pravidlo overovania servera jadra
  aj na `tasks/*` , takže smerovač a server sa nikdy nezhodnú v tom,
  pre ktorú úlohu je požiadavka určená.
- **Pracovník s lenivým vyhodnocovaním.** Simulovaná správa postúpi o jeden krok zakaždým, keď sa
  úloha načíta, podľa hodín. Vďaka tomu sú testy deterministické.
  Skutočný server vykonáva prácu na pozadí alebo vo fronte.
- **Ukladanie SQLite.** SQLite stačí na preukázanie, že úloha prežije
  reštart. Nasadenie s viacerými inštanciami servera potrebuje zdieľané úložisko
  alebo smerovanie podľa `Mcp-Name` na inštanciu, v ktorej je úloha uložená.
- **Lokálny principal pri stdio.** Stdio nemá overovanie, takže každá úloha
  stdio patrí lokálnemu používateľovi. Pri HTTP patria úlohy
  overenému volajúcemu.
- **Pevné demo tokeny.** Testy HTTP akceptujú `alice-token` a
  `bob-token`. Skutočný server overuje tokeny vydané
  autorizačným serverom.

> [!WARNING]
> ID úlohy nedokazuje, že volajúci má oprávnenie úlohu zobraziť. Špecifikácia
> umožňuje serveru považovať ID úloh za nosné tokeny pre jeho uložený stav, ale
> stále vyžaduje overenie a autorizáciu pri každej požiadavke na úlohu.
> Každú úlohu priraďte k volajúcemu, ktorý ju vytvoril.

## Oboznámte sa so serverom

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) definuje jednu triedu rozšírenia.
`intercept_tool_call` sa spúšťa pred bežným spracovaním nástrojov v SDK, takže môže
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
`MethodBinding` objekty, ktoré SDK obsluhuje iba pri verzii protokolu
2026-07-28. Každá metóda úlohy načíta úlohu rovnakým spôsobom a v tomto poradí:

1. Overte, že `Mcp-Name` sa zhoduje s `params.taskId` v prípade HTTP.
2. Overte, že táto požiadavka deklarovala rozšírenie.
3. Načítajte úlohu iba pre volajúceho, ktorý je jej vlastníkom.
4. Odstráňte úlohu a vráťte chybu, ak uplynula jej TTL.
5. Posuňte simulovanú prácu podľa aktuálneho času.

`tasks/cancel` zaznamenáva iba zámer. Pracujúca úloha sa zastaví na hranici ďalšieho
kroku. Úloha čakajúca na vstup nemá rozpracovanú prácu, takže sa
zruší okamžite. Úloha, ktorá sa už skončila, si zachová koncový stav.

Cvičenie neimplementuje `tasks/result` ani `tasks/list`. Patria do
staršieho experimentálneho rozhrania API úloh a v tomto rozšírení neexistujú.

## Oboznámte sa s klientom

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ponúka dva spôsoby použitia úlohy.

- **Transparentné.** `TasksClientExtension` deklaruje rozšírenie a vyžiada si
  výsledky pomocou `resultType: "task"`. `Client.call_tool` a potom za vás zisťuje stav úlohy
  a vracia konečný `CallToolResult`, takže váš kód vyzerá rovnako
  ako volanie, pri ktorom sa úloha nepoužila.
- **Explicitné.** `session.call_tool(..., allow_claimed=True)` vracia nespracované
  označenie. Uložte si ho a neskôr ho odovzdajte do `TaskClient.wait`, ktoré zisťuje stav, raz odpovie
  na každú požiadavku na vstup a vráti koncový stav.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` prevedie terminálnu úlohu na to, čo by `tools/call` vrátilo
. Vyvolá `MCPError` pre `failed` a `TaskCancelledError` pre
`cancelled`.

> [!NOTE]
> Demo automaticky schváli požiadavku na vstup, aby sa mohlo spustiť bez vašej
> účasti. V skutočnom hostiteľskom prostredí zobrazte požiadavku na získanie údajov človeku, rovnako ako by ste to urobili pri
> priamej `elicitation/create` požiadavke. Úloha nepredstavuje kanál s vyššou úrovňou dôvery.

## Overte správanie

V adresári [`solution/python`](solution/python/README.md)spustite 21 testov v
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Väčšina testov overuje aj negatívny prípad, takže pri poruche správania zlyhajú
z toho správneho dôvodu.

| Test | Čo overuje |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Bez výslovného súhlasu volanie vráti úplný výsledok a úložisko úloh zostane prázdne. Rovnaké volanie s výslovným súhlasom vytvorí jednu úlohu. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, a `tasks/cancel` od klienta, ktorý nedeklaroval rozšírenie, vrátia `-32021` a uvedú názov rozšírenia. Odmietnuté zrušenie nemá žiadny účinok. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Volanie, ktoré nemožno vykonať bez úlohy, sa odmietne a nevytvorí sa žiadna úloha. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` inzeruje rozšírenie vo verzii 2026-07-28. Identifikátor bez prefixu sa odmietne. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Klient s výslovným súhlasom dostane okamžitý výsledok z `word_count` a úlohu z `generate_report`. Neplatné argumenty vrátia chybu nástroja, nie úlohu. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` vráti konečný výsledok úlohy. |
| `test_task_survives_client_and_server_restart` | Nový server a nový klient používajúci ten istý súbor SQLite obnovia uložené označenie a dokončia úlohu. Uložené označenie neobsahuje vlastníka. Prázdne úložisko vráti „Úloha sa nenašla“. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Pri vypnutom náhodnom rozptyle a falošných hodinách klient čaká presne navrhnuté intervaly (250 ms a potom 1000 ms počas čakania na vstup). Každá `tasks/*` požiadavka obsahuje ID úlohy v `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Postup v cvičení: náhodný rozptyl iba predlžuje čakanie a neprekročí 10 %. Bez návrhu sa interval zdvojnásobuje až na 30 sekúnd. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Nesprávna alebo chýbajúca `Mcp-Name` vráti HTTP 400 a `-32020`. Správna hlavička vráti úlohu. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` odpovie na `approval-1`, úloha sa obnoví a dokončí. Neznáme a opakované kľúče sa ignorujú. |
| `test_declined_input_completes_with_tool_error_not_failed` | Odmietnuté schválenie skončí ako `completed` s `isError: true`, nie ako `failed`. |
| `test_completed_task_carries_the_tool_result` | Dokončená úloha obsahuje výsledok nástroja. Pracujúca úloha zatiaľ nemá výsledok. |
| `test_failed_task_carries_the_json_rpc_error` | Neúspešná úloha obsahuje `-32603` a stavovú správu. `final_result` vyvolá túto chybu. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Po potvrdení zrušenia je úloha stále v stave `working`. Zruší sa `cancelled` až po jej ďalšom kroku. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Zrušenie dokončenej úlohy ponechá jej stav `completed`. Úloha čakajúca na vstup sa zruší okamžite. |
| `test_different_principal_is_denied_the_handle` | Iný volajúci so správnym ID úlohy dostane „Úloha sa nenašla“ zo všetkých troch metód úloh. Úloha vlastníka sa napriek tomu dokončí. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Neznáme a exspirované ID úloh vrátia `-32602`, pričom exspirovaná úloha sa odstráni. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Potvrdený záznam odoslal pri každej požiadavke 2026-07-28. Zistí sa zníženie verzie alebo chýbajúce `Mcp-Name` . |
| `test_fresh_capture_matches_the_committed_trace` | Nový záznam sa zhoduje s potvrdeným záznamom. |
| `test_documented_client_resumes_in_new_processes` | `client.py` sa spúšťa v skutočných podprocesoch, vypíše správu uvedenú vyššie a odstráni svoj stavový adresár. |

## Riešenie problémov

| Príznak | Príčina a riešenie |
| --- | --- |
| `-32021` „Klient nedeklaroval požadované rozšírenie“ | Požiadavka nedeklarovala `io.modelcontextprotocol/tasks`. Odovzdajte `extensions=[TasksClientExtension()]` do `Client`. Deklarácia sa uvádza pre každú požiadavku zvlášť, takže ju musí obsahovať každá požiadavka na úlohu. |
| `-32602` „Nepodarilo sa načítať úlohu: Úloha sa nenašla“ | ID je nesprávne, úloha patrí inému volajúcemu alebo bol server spustený s iným `--db` súborom. |
| `-32602` „Nepodarilo sa načítať úlohu: Platnosť úlohy vypršala“ | Uplynula 15-minútová TTL úlohy. Spustite novú úlohu. |
| HTTP 400 s `-32020` | `Mcp-Name` sa nezhoduje s `params.taskId`. Odošlite modely požiadaviek na úlohu z `client.py`, ktoré za vás nastavia hlavičku. |
| `UnexpectedClaimedResult` | Zavolali ste `session.call_tool` na výsledku úlohy bez `allow_claimed=True`. Použite `Client.call_tool`, alebo odovzdajte `allow_claimed=True` a obslúžte označenie sami. |
| `test_fresh_capture_matches_the_committed_trace` zlyhá po aktualizácii SDK | Stopa zaznamenáva názov a verziu klienta SDK. Znovu ju vygenerujte pomocou `python -W error wire_trace.py` a skontrolujte rozdiel. |

## Čo toto nahrádza

Špecifikácia z 2025-11-25 obsahovala experimentálny nástroj
[na prácu s úlohami](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
v základnom protokole. Používal `task` parameter v požiadavke, blokujúcu
`tasks/result` metódu a `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) presunulo
úlohy do tohto rozšírenia a zmenilo návrh:

- Server rozhoduje pri každej požiadavke, či vráti úlohu. Klient iba
  deklaruje, že dokáže úlohu spracovať.
- `tasks/get` vracia konečný výsledok priamo, takže neexistuje `tasks/result`.
- Neexistuje `tasks/list`, takže jeden volajúci nemôže u iného volajúceho zistiť
  úlohy.
- Vstup počas spracovania používa `inputRequests` a `tasks/update`, teda rovnaké tvary
  ako požiadavky s viacerými kolami.

Toto rozšírenie nie je kompatibilné na úrovni prenosu s experimentálnou verziou. Nekopírujte
staršie `tasks/result` ani `tasks/list` príklady do aktuálnej
implementácie. Server tohto laboratória odpovedá pri oboch metódach stavom `-32601` Method
not found.

Toto laboratórium je praktickým pokračovaním odseku o úlohách v časti
[pokročilé funkcie protokolu](../mcp-protocol-features/README.md#logging-and-extensions),
ktorá zámerne neuvádza úlohy. Ďalšie rozšírenia Beta nájdete v časti
[Rozšírenia Beta](../mcp-beta-extensions/README.md).

## Obmedzenia

Tieto časti neboli overené. Považujte ich za **NEOVERENÉ**.

- Iné jazyky. Zdokumentované je tu iba riešenie v jazyku Python.
- Skutočné OAuth, TLS a sieťové listenery. Testy HTTP používajú transport ASGI v pamäti
  a pevne nastavené demo tokeny.
- `notifications/tasks` cez `subscriptions/listen`. Server **MÔŽE** odosielať
  stav úlohy týmto spôsobom, ale toto laboratórium ho iba zisťuje pravidelným dotazovaním.
- Obmedzovanie frekvencie na strane servera pre klientov, ktorí odosielajú požiadavky častejšie než
  `pollIntervalMs`.
- Smerovanie podľa `Mcp-Name` naprieč viacerými inštanciami servera.
- Odpovede `-32601` pre `tasks/result` a `tasks/list` boli overené
  pomocou manuálnej požiadavky, nie testom.

## Pôvod zdrojov

- [Prehľad rozšírenia Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  a [prehľad rozšírení](https://modelcontextprotocol.io/extensions/overview),
  ktorý uvádza fázu Beta. Fázy definuje
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Špecifikácia a schéma Tasks, pripnuté ku commitu `modelcontextprotocol/ext-tasks`
  commitu `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  a
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Rozšírenie Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  a [SEP-2133: Rozšírenia](https://modelcontextprotocol.io/seps/2133-extensions).
- Stránky Core z 2026-07-28:
  [vyjednávanie rozšírení](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [kódy chýb](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  a [overenie servera Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (nainštalovaného balíka wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` spracovanie),
  `mcp/server/request_state.py` (`authenticated_principal`)a
  `mcp_types/_types.py` (typy úloh dostupné iba vo verzii z 2025-11-25).

Späť na [študijnú cestu modulu](../README.md#lessons-and-sample-projects).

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