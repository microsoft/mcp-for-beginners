# Rozšíření Tasks: vraťte úlohu, ne příslib

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Některá volání nástrojů trvají déle, než by měl klient čekat. Pomocí rozšíření Tasks
může server odpovědět na `tools/call` pomocí identifikátoru úlohy namísto
výsledku. Klient tento identifikátor uloží, odpojí se a později se znovu zeptá.
Může se zeptat i po restartu.

Úlohu si představte jako lístek z šatny. Odevzdáte kabát a dostanete
lístek, místo abyste čekali u pultu. Můžete odejít, vrátit se jen s
lístkem a zeptat se, zda už je kabát připravený. Lístek ale nedokazuje, že
je kabát váš, takže obsluha stále ověřuje, kdo jste.

> [!IMPORTANT]
> Tasks je oficiální **rozšíření**, které není součástí základního protokolu. Přehled
> [rozšíření](https://modelcontextprotocol.io/extensions/overview)
> jej označuje jako **beta**, na cestě k základnímu protokolu (ověřeno 2026-12-04; stránka
> neuvádí datum přechodu do této fáze). Klienti a servery jej používají pouze po
> vzájemném vyjednání. Python SDK 2.3.0 nemá vestavěnou implementaci Tasks.
> Jedinými typy úloh jsou starší experimentální typy z verze 2025-11-25. Tato laboratoř
> implementuje samotný drátový kontrakt rozšíření pomocí rozšiřujících
> háčků SDK: `Extension` a `MethodBinding` na straně serveru a `ClientExtension`
> a `ResultClaim` na straně klienta.

## Cíle výuky

- Výslovně povolit `io.modelcontextprotocol/tasks` pro každý požadavek a ukázat, že
  server nikdy nepoužije Tasks pro klienta, který tuto možnost nepovolil.
- Zpracovat obě podoby výsledku jednoho nástroje: okamžitý `CallToolResult` výsledek
  a `CreateTaskResult` úlohu s `resultType: "task"`.
- Uložit identifikátor úlohy, restartovat klienta i server a dotazovat se na stejný
  identifikátor až do dokončení pomocí `tasks/get`.
- Respektovat serverem navržený `pollIntervalMs`interval a při absenci návrhu serveru použít exponenciální prodlevy
  s náhodným rozptylem.
- Odpovědět na požadavek na vstup v průběhu úlohy pomocí `tasks/update`.
- Číst konečné výsledky a chyby a považovat `tasks/cancel` za požadavek,
  nikoli za záruku.
- Odmítnout identifikátor úlohy jinému volajícímu.
- Uplatnit obecná pravidla vyjednávání rozšíření ze SEP-2133 pro jakékoli
  rozšíření, nejen Tasks.

## Předpoklady

Dokončete lekce [bezstavových požadavků](../../03-GettingStarted/17-stateless-core/README.md),
[požadavků s více koly](../../03-GettingStarted/18-multi-round-trip/README.md),
a [pokročilých funkcí protokolu](../mcp-protocol-features/README.md). Lekce o
požadavcích s více koly vysvětluje `inputRequests` a `inputResponses`, které
Tasks znovu využívá.

| Jazyk | Runtime | Připnutá verze SDK | Pokyny |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [řešení v Pythonu](solution/python/README.md) |

Nejsou potřeba žádné cloudové prostředky ani přihlašovací údaje k modelu. Ukázka používá
transport stdio. Testy také spouštějí server přes Streamable HTTP, v
paměti a se dvěma ukázkovými volajícími. Vyhraďte si přibližně 60 až 75 minut.

## Kdy použít úlohu

Několik funkcí MCP se zabývá tím, že „to chvíli potrvá“. Každá odpovídá na jinou
otázku.

| Mechanismus | Otázka, na kterou odpovídá | Jak dlouho trvá |
| --- | --- | --- |
| Oznámení o průběhu | „Jak tento požadavek pokračuje?“ | Pouze po dobu, kdy je otevřený proud odpovědi na požadavek. Viz [pokročilé funkce protokolu](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Odběry | „Dejte mi vědět, až se katalog změní.“ | Pouze po dobu, kdy je otevřený `subscriptions/listen` proud. Viz [odběry](../../03-GettingStarted/19-subscriptions/README.md). |
| Úlohy | „Zeptám se znovu později.“ | Server uchovává stav úlohy, který přetrvá odpojení, dokud nevyprší její TTL. |
| Idempotentní klíč nebo klíč operace | „Provedli jste to už?“ | Dokud jej ukládá vaše aplikace. Jde o rozhodnutí při návrhu aplikace, nikoli o funkci MCP. |

Idempotentní klíč zabrání tomu, aby opakované volání zopakovalo vedlejší efekt. ID úlohy
vrácené nástrojem jako text je jen obsah běžného výsledku. V obou
případech nemůže obecný klient MCP zjišťovat výsledek a server nikdy
nevrací `resultType: "task"`. U Tasks samotný protokol definuje
identifikátor, metodu dotazování, výměnu vstupu a konečné stavy, takže
úlohu může sledovat jakýkoli klient podporující toto rozšíření.

## Vyjednání rozšíření

Pravidla pro rozšíření jsou stejná bez ohledu na to, které z nich používáte. Stránka
[o verzování](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
uvádí:

- Identifikátory rozšíření **MUSÍ** dodržovat pravidla pojmenování `_meta` klíčů s
  povinným prefixem. Identifikátor jako `tasks` samostatně není platný.
- Pokud jedna strana rozšíření podporuje a druhá ne, podporující
  strana **MUSÍ** buď přejít zpět na chování základního protokolu, nebo odmítnout
  požadavek odpovídající chybou.
- Rozšíření **BY MĚLA** dokumentovat očekávané chování při návratu k základnímu protokolu.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) doplňuje, že
prefix dodavatele **BY MĚL** být obráceným názvem domény, například
`io.modelcontextprotocol` nebo `com.example`. Oficiální rozšíření používají prefix
`io.modelcontextprotocol` .

Ve verzi 2026-07-28 není žádné navazování spojení, takže k vyjednání dochází při každém požadavku.
Klient deklaruje rozšíření v poli požadavku `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Server inzeruje tentýž identifikátor pod `capabilities.extensions` v
jeho `server/discover` výsledku. Hodnota `{}` znamená „podporováno, bez nastavení“.

Tato laboratoř popisuje chování při návratu k základnímu protokolu takto:

| Klient nedeklaruje Tasks a zavolá... | Server... | Důvod |
| --- | --- | --- |
| `generate_report` | Spustí sestavu synchronně a vrátí běžný dokončený výsledek. | Návrat k základnímu chování funguje, takže server se elegantně přizpůsobí. |
| `generate_report` s `require_approval: true` | Vrátí chybu `-32021` s `data.requiredCapabilities.extensions`. | Schválení v průběhu vyžaduje úlohu, takže server musí požadavek odmítnout. |
| `tasks/get`, `tasks/update`nebo `tasks/cancel` | Vrátí chybu `-32021`. | Specifikace Tasks to vyžaduje u klientů, kteří rozšíření nedeklarovali. |

SDK také vynucuje pravidlo prefixu. Definování podtřídy `Extension` s identifikátorem
bez prefixu vyvolá chybu `TypeError` jakmile Python načte
třídu.

## Jak úloha funguje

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

Úloha je vždy v jednom z pěti stavů.

| Stav | Konečný | Co `tasks/get` obsahuje |
| --- | --- | --- |
| `working` | Ne | `pollIntervalMs` pokud jej server navrhne |
| `input_required` | Ne | `inputRequests`, obsahující každý nevyřízený požadavek |
| `completed` | Ano | `result`, výsledek původního požadavku, i když obsahuje `isError: true` |
| `failed` | Ano | `error`, chyba JSON-RPC, která úlohu ukončila |
| `cancelled` | Ano | Nic navíc |

## Spuštění laboratoře

Nastavte [řešení v Pythonu](solution/python/README.md)a spusťte následující příkaz z
`solution/python`:

```powershell
python -W error client.py
```

Klient spustí tři samostatné procesy serveru přes stdio. Všechny tři používají
stejný soubor SQLite. Zobrazí se výstup podobný tomuto:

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

| Výstup | Co ukazuje |
| --- | --- |
| `protocolVersion` | Klient a server použili verzi 2026-07-28. |
| `withoutExtension` | Bez výslovného povolení vrátil stejné volání nástroje běžný výsledek. Žádná úloha nebyla vytvořena. |
| `approvalWithoutExtension` | Volání, které nelze dokončit bez úlohy, bylo odmítnuto chybou `-32021`. |
| `handle` | Po povolení rozšíření server vrátil identifikátor úlohy. Klient jej uložil a odpojil se. |
| `input requested` | Nový klient komunikující s novým procesem serveru se dotázal na uložený identifikátor a zjistil, že úloha čeká na schválení. |
| `resumed` | Po schválení byla úloha dokončena se stejným textem sestavy. |

### Prohlédněte si záznam komunikace

Běh přes Streamable HTTP je uložen v souboru
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Ukazuje osm výměn: `server/discover`, `tools/call` které vrátí
úlohu, čtyři `tasks/get` dotazy, `tasks/update`a konečné `tasks/get`.
Každý požadavek obsahuje `io.modelcontextprotocol/protocolVersion: 2026-07-28`
v `_meta`. ID úloh jsou nahrazena hodnotou `<taskId>`. Zde je dotaz, který zjistí, že
úloha čeká na vstup:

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

V tomto výňatku chybí několik polí, například `createdAt`, `ttlMs`,
vlastní `requestedSchema`a serverové `_meta`. Všimněte si, že
`tasks/get` výsledek používá `resultType: "complete"`. Pouze `CreateTaskResult`
z `tools/call` používá `"task"`.

Záznam v repozitáři ověříte spuštěním příkazu `python -W error wire_trace.py --check`
z `solution/python`.

## Seznamte se s pravidly

Tato pravidla vycházejí ze
[specifikace Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
pokud tabulka neuvádí jinak. Klíčová slova přesně odpovídají specifikaci.

| Pravidlo | Klíčové slovo | Kde je uvidíte v laboratoři | Zdroj |
| --- | --- | --- | --- |
| Server vrací `CreateTaskResult` klientovi, který v daném požadavku rozšíření neuvedl | **NESMÍ** | `intercept_tool_call` nejprve kontroluje deklarovaná rozšíření požadavku. | [Vyjednávání schopností][spec-negotiation] |
| Server vrací `CreateTaskResult` podle vlastního uvážení, pro každý požadavek zvlášť | **MŮŽE** | `word_count` vždy odpovídá okamžitě. `generate_report` vrací úlohu. | [Vyjednávání schopností][spec-negotiation] |
| Klient, který rozšíření deklaruje, je připraven zpracovat buď `CallToolResult` nebo `CreateTaskResult` | **MUSÍ** | `TasksClientExtension` uvádí `resultType: "task"`. | [Vyjednávání schopností][spec-negotiation] |
| Server, který nemůže obsloužit klienta bez deklarace jinak než pomocí úlohy, vrací `-32021` a uvádí název rozšíření | **MUSÍ** | `require_approval` bez výslovného povolení | [Vyjednávání schopností][spec-negotiation] |
| `resultType` je `"task"` v `CreateTaskResult` a nikdy v žádném jiném výsledku | **MUSÍ**, **NESMÍ** | Identifikátory používají `"task"`. `tasks/*` výsledky používají `"complete"`. | [Polymorfní výsledky][spec-polymorphic] |
| Server vrací `CreateTaskResult` pouze po trvalém vytvoření úlohy | **NESMÍ** | Vložení do SQLite se potvrdí před vrácením identifikátoru. | [Vytvoření úlohy][spec-creation] |
| Klienti respektují `pollIntervalMs`, která se může během úlohy změnit | **MĚLI BY**, **MOHOU** | `TaskClient.wait` používá nejnovější interval: 250 ms při práci, 1000 ms při čekání na vstup. | [Dotazování na úlohu][spec-polling] |
| Klienti ukládají ID úloh, aby bylo možné po restartu pokračovat v dotazování | **MĚLI BY** | `save_handle` a `load_handle` | [Dotazování na úlohu][spec-polling] |
| Pro `input_required`, `inputRequests` obsahuje každý nevyřízený požadavek | **MUSÍ** | `tasks/get` vrací `approval-1` dokud na něj někdo neodpoví. | [Dotazování na úlohu][spec-polling] |
| Klienti považují každý záznam `inputRequests` za ekvivalent samostatného požadavku | **MUSÍ** | Výchozí zásada odpovídání, `decline_all`, odmítá vše, co člověk nezkontroloval. | [Požadavky na aktualizaci úlohy][spec-update] |
| Každý klíč `inputRequests` je během životnosti úlohy jedinečný | **MUSÍ** | `approval-1` se vydává jednou. Klient na každý klíč odpoví jednou. | [Požadavky na aktualizaci úlohy][spec-update] |
| Server potvrdí `tasks/update` prázdným výsledkem a ignoruje klíče, které nejsou nevyřízené | **MUSÍ**, **MĚL BY** | Neznámé a opakované klíče se potvrdí, ale nemají žádný účinek. | [požadavky na aktualizaci úlohy][spec-update] |
| Zrušení používá `tasks/cancel`, nikdy `notifications/cancelled` | **NESMÍ** | `TaskClient.cancel` | [zrušení úlohy][spec-cancel] |
| Po potvrzení zrušení může stav zůstat `working` a může skončit ve stavu jiném než `cancelled` | **MŮŽE** | Probíhající úloha se zastaví při dalším kroku. Dokončená úloha zůstane `completed`. | [zrušení úlohy][spec-cancel] |
| `failed` se nikdy nepoužívá pro výsledek nástroje s `isError: true`. Neúspěšná úloha obsahuje `error`a měla by obsahovat `statusMessage` | **NESMÍ**, **MUSÍ**, **MĚL BY** | Zamítnuté schválení je `completed` s `isError`. Chyba rendereru je `failed` s `-32603`. | [chyby při provádění úlohy][spec-exec-errors] |
| V případě Streamable HTTP klient nastaví `Mcp-Name` na `params.taskId` pro `tasks/get`, `tasks/update`a `tasks/cancel` | **MUSÍ** | Modely požadavků nastavují `name_param = "taskId"`, takže SDK doplní hlavičku. | [směrovací hlavičky][spec-routing] |
| Neplatný nebo neznámý `taskId` vrátí `-32602` | **MUSÍ** pro `tasks/get`, **MĚL BY** pro aktualizaci a zrušení | Všechny tři metody vracejí `-32602` „Nepodařilo se načíst úlohu: Úloha nebyla nalezena“. | [chyby protokolu][spec-protocol-errors] |
| Klient, který rozšíření nedeklaroval a odešle `tasks/get`, `tasks/update`nebo `tasks/cancel` obdrží `-32021` | **MUSÍ** | `_load` volá SDK `require_client_extension`. | [chyby protokolu][spec-protocol-errors] |
| ID úloh mají dostatek entropie, aby je třetí strana nemohla uhodnout | **MUSÍ** | `secrets.token_urlsafe(32)` | [bezpečnostní aspekty][spec-security] |
| Server ověřuje a autorizuje každý požadavek na úlohu | **MUSÍ** | Každá úloha se ukládá spolu se svým vlastníkem a načítá se pouze pro tohoto vlastníka. | [bezpečnostní aspekty][spec-security] |
| Po uplynutí TTL může server označit úlohu jako `failed` a odstranit ji | **MŮŽE** | Laboratoř odstraní úlohu, jejíž platnost vypršela, a vrátí `-32602` „Platnost úlohy vypršela“. | [dotazování na stav úlohy][spec-polling] |
| V případě HTTP server odmítne `Mcp-Name` hlavičku, která neodpovídá tělu požadavku, s HTTP 400 a `-32020` | **MUSÍ** (základní) | `check_routing_header` | [ověření Streamable HTTP serveru](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Praktické postupy v této laboratoři

Tato rozhodnutí nejsou požadavky specifikace. Jde o postupy při vývoji, které
zvyšují bezpečnost laboratoře nebo usnadňují její pochopení.

- **Stejná chyba pro úlohu jiného volajícího.** Specifikace vyžaduje
  kontrolu autorizace u každého požadavku na úlohu, ale nedefinuje chybu pro
  nesprávného volajícího. Laboratoř vrací stejnou chybu `-32602` „Úloha nebyla nalezena“ jako v případě
  chybějící úlohy, takže volající nezjistí, zda úloha někoho jiného
  existuje.
- **Prodleva s náhodnou odchylkou.** Když server navrhne interval, klient
  čeká po tuto dobu plus až 10 % náhodné odchylky, což rozloží zátěž mezi mnoho
  klientů. Není-li interval navržen, prodleva se prodlužuje z 1 sekundy až na nejvýše 30
  sekund.
- **`Mcp-Name` ověření pro `tasks/*`.** Tabulka hlaviček jádra specifikace uvádí
  `Mcp-Name` pouze pro `tools/call`, `resources/read`, a `prompts/get`, a
  SDK kontroluje pouze tyto metody. Protože specifikace Tasks vyžaduje, aby klienti
  odesílali `Mcp-Name` pro směrování, laboratoř používá pravidlo ověření serveru z jádra specifikace
  také pro `tasks/*` , aby se směrovač a server nikdy neshodly v tom,
  pro kterou úlohu požadavek je.
- **Odložené zpracování.** Simulovaná zpráva o průběhu se při každém načtení
  úlohy posune o jeden krok podle hodin. Díky tomu jsou testy deterministické.
  Skutečný server provádí práci na pozadí nebo ve frontě.
- **Úložiště SQLite.** SQLite stačí k ověření, že úloha přetrvá
  restart. Nasazení s několika instancemi serveru potřebuje sdílené úložiště
  nebo směrování pomocí `Mcp-Name` do instance, která úlohu uchovává.
- **Lokální identita v stdio.** Protokol stdio nemá ověřování, takže každá
  úloha přes stdio patří místnímu uživateli. Přes HTTP patří úlohy
  ověřenému volajícímu.
- **Pevně dané demonstrační tokeny.** Testy HTTP přijímají `alice-token` a
  `bob-token`. Skutečný server ověřuje tokeny vydané autorizačním
  serverem.

> [!WARNING]
> ID úlohy nedokazuje, že má volající oprávnění úlohu zobrazit. Specifikace
> umožňuje serveru považovat ID úloh za nosné tokeny pro stav uložený na serveru, ale
> stále vyžaduje ověření a autorizaci u každého požadavku na
> úlohu. Navažte každou úlohu na volajícího, který ji vytvořil.

## Pochopení serveru

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) definuje jednu třídu rozšíření.
`intercept_tool_call` se spustí před běžným zpracováním nástrojů v SDK, takže může
zvolit podobu výsledku:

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

`methods()` registruje `tasks/get`, `tasks/update`a `tasks/cancel` jako
`MethodBinding` objekty, které SDK obsluhuje pouze ve verzi protokolu
2026-07-28. Každá metoda úlohy načítá úlohu stejným způsobem, v tomto pořadí:

1. Ověřte, zda `Mcp-Name` odpovídá `params.taskId` přes HTTP.
2. Ověřte, zda tento požadavek deklaroval rozšíření.
3. Načtěte úlohu pouze pro volajícího, který ji vlastní.
4. Pokud vypršela její TTL, úlohu odstraňte a vraťte chybu.
5. Posuňte simulovanou práci na aktuální čas.

`tasks/cancel` zaznamená pouze záměr. Probíhající úloha se zastaví na hranici dalšího
kroku. Úloha čekající na vstup nemá žádnou práci rozpracovanou, takže se
zruší okamžitě. Úloha, která už skončila, si zachová svůj konečný stav.

Laboratoř neimplementuje `tasks/result` ani `tasks/list`. Patří do
staršího experimentálního API úloh a v tomto rozšíření nejsou k dispozici.

## Pochopení klienta

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) nabízí dva způsoby práce s úlohou.

- **Transparentní režim.** `TasksClientExtension` deklaruje rozšíření a požaduje
  výsledky pomocí `resultType: "task"`. `Client.call_tool` a poté za vás úlohu průběžně dotazuje
  a vrátí konečný `CallToolResult`, takže váš kód vypadá stejně
  jako volání, které úlohu nepoužívá.
- **Explicitní režim.** `session.call_tool(..., allow_claimed=True)` vrací nezpracovaný
  objekt. Uložte ho a později ho předejte `TaskClient.wait`, která úlohu průběžně dotazuje, jednou zodpoví
  každý požadavek na vstup a vrátí konečný stav.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` převede konečnou úlohu na to, co `tools/call` by
vrátilo. Vyvolá výjimku `MCPError` pro `failed` a `TaskCancelledError` pro
`cancelled`.

> [!NOTE]
> Demo automaticky schvaluje požadavek na vstup, aby mohlo běžet bez
> vaší účasti. Ve skutečném hostiteli požadavek na vyžádání vstupu zobrazte člověku stejně jako
> přímý `elicitation/create` požadavek. Úloha není kanál s vyšší úrovní důvěry.

## Ověření chování

V adresáři [`solution/python`](solution/python/README.md), spusťte 21 testů v
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Většina testů ověřuje i negativní případ, takže při poruše selžou ze správného důvodu.
chování.

| Test | Co ověřuje |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Bez výslovného souhlasu volání vrátí úplný výsledek a úložiště úloh zůstane prázdné. Stejné volání se souhlasem vytvoří jednu úlohu. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`a `tasks/cancel` od klienta, který je nedeklaroval, vrátí `-32021` a uvedou název rozšíření. Zamítnuté zrušení nemá žádný účinek. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Volání, které nelze provést bez úlohy, je odmítnuto a žádná úloha se nevytvoří. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` oznamuje rozšíření ve verzi 2026-07-28. Identifikátor bez předpony je odmítnut. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Klient se souhlasem dostane okamžitý výsledek z `word_count` a úlohu z `generate_report`. Neplatné argumenty vrátí chybu nástroje, nikoli úlohu. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` vrátí konečný výsledek úlohy. |
| `test_task_survives_client_and_server_restart` | Nový server a nový klient používající tentýž soubor SQLite obnoví uložený objekt a dokončí úlohu. Uložený objekt neobsahuje vlastníka. Prázdné úložiště vrátí „Úloha nebyla nalezena“. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Při vypnuté náhodné odchylce a falešných hodinách klient čeká přesně navržené intervaly (250 ms, potom 1000 ms při čekání na vstup). Každý `tasks/*` požadavek nese ID úlohy v `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Praktický postup: náhodná odchylka pouze prodlužuje čekání a nepřesahuje 10 %. Bez navrženého intervalu se prodleva zdvojnásobuje až na 30 sekund. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Nesprávná nebo chybějící `Mcp-Name` vrátí HTTP 400 a `-32020`. Správná hlavička vrátí úlohu. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` zodpoví `approval-1`, a úloha se obnoví a dokončí. Neznámé a opakované klíče se ignorují. |
| `test_declined_input_completes_with_tool_error_not_failed` | Zamítnuté schválení skončí jako `completed` s `isError: true`, nikoli jako `failed`. |
| `test_completed_task_carries_the_tool_result` | Dokončená úloha obsahuje výsledek nástroje. Probíhající úloha zatím žádný výsledek nemá. |
| `test_failed_task_carries_the_json_rpc_error` | Neúspěšná úloha obsahuje `-32603` a zprávu o stavu. `final_result` vyvolá tuto výjimku. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Po potvrzení zrušení je úloha stále `working`. Zruší se `cancelled` až po dalším kroku. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Zrušení dokončené úlohy ponechá její stav jako `completed`. Úloha čekající na vstup se zruší okamžitě. |
| `test_different_principal_is_denied_the_handle` | Jiný volající se správným ID úlohy obdrží od všech tří metod úloh odpověď „Úloha nebyla nalezena“. Úloha vlastníka se přesto dokončí. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Neznámá a prošlá ID úloh vrátí `-32602`, přičemž úloha s prošlou platností se odstraní. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | V potvrzené stopě bylo při každém požadavku odesláno 2026-07-28. Je zjištěna starší verze nebo chybějící `Mcp-Name` . |
| `test_fresh_capture_matches_the_committed_trace` | Nový záznam odpovídá potvrzené stopě. |
| `test_documented_client_resumes_in_new_processes` | `client.py` se spouští ve skutečných podprocesech, vypíše dříve uvedenou zprávu a odstraní svůj stavový adresář. |

## Řešení problémů

| Příznak | Příčina a řešení |
| --- | --- |
| `-32021` „Klient nedeklaroval požadované rozšíření“ | Požadavek nedeklaroval `io.modelcontextprotocol/tasks`. Předejte `extensions=[TasksClientExtension()]` do `Client`. Deklarace platí pro jednotlivý požadavek, proto ji musí obsahovat každý požadavek na úlohu. |
| `-32602` „Nepodařilo se načíst úlohu: Úloha nebyla nalezena“ | ID je nesprávné, úloha patří jinému volajícímu nebo byl server spuštěn s jiným `--db` souborem. |
| `-32602` „Nepodařilo se načíst úlohu: Platnost úlohy vypršela“ | Platnost úlohy vypršela po 15 minutách. Spusťte novou úlohu. |
| HTTP 400, protože `-32020` | `Mcp-Name` neodpovídá `params.taskId`. Odesílejte modely požadavků úloh z `client.py`, které za vás nastaví hlavičku. |
| `UnexpectedClaimedResult` | Bylo zavoláno `session.call_tool` pro výsledek úlohy bez `allow_claimed=True`. Použijte `Client.call_tool`, nebo předejte `allow_claimed=True` a pracujte s objektem sami. |
| `test_fresh_capture_matches_the_committed_trace` selže po upgradu SDK | Trasování zaznamenává název a verzi klienta SDK. Znovu ho vygenerujte pomocí `python -W error wire_trace.py` a zkontrolujte rozdíly. |

## Co toto nahrazuje

Specifikace z 2025-11-25 obsahovala experimentální
[utilitu tasks](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
v základním protokolu. Používala `task` parametr v požadavku, blokující
`tasks/result` metodu a `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) přesunul
tasks do tohoto rozšíření a změnil návrh:

- Server rozhoduje pro každý požadavek, zda vrátí úlohu. Klient pouze
  uvádí, že ji dokáže obsloužit.
- `tasks/get` vrací konečný výsledek přímo, takže není potřeba `tasks/result`.
- Neexistuje `tasks/list`, takže jeden volající nemůže zjistit, jaké má jiný volající
  úlohy.
- Vstup během běhu používá `inputRequests` a `tasks/update`, tedy stejné tvary
  jako požadavky s více výměnami.

Toto rozšíření není kompatibilní na úrovni přenosu s experimentální verzí. Nekopírujte
starší `tasks/result` ani `tasks/list` příklady do aktuální
implementace. Server tohoto cvičení odpovídá na obě metody chybou `-32601` Metoda
nenalezena.

Toto cvičení je praktickým pokračováním odstavce Tasks v
[pokročilých funkcích protokolu](../mcp-protocol-features/README.md#logging-and-extensions),
který záměrně neuvádí Tasks. Další rozšíření Beta najdete v
[Rozšíření Beta](../mcp-beta-extensions/README.md).

## Omezení

Tyto části nebyly ověřeny. Považujte je za **NEOVĚŘENO**.

- Jiné jazyky. Zdokumentováno je pouze řešení v Pythonu.
- Skutečné OAuth, TLS a síťové naslouchací služby. Testy HTTP používají
  transport ASGI v paměti a pevně dané demonstrační tokeny.
- `notifications/tasks` přes `subscriptions/listen`. Server **MŮŽE** odesílat
  stav úlohy tímto způsobem, ale toto cvičení pouze dotazuje.
- Omezování rychlosti na straně serveru u klientů, kteří dotazují rychleji než
  `pollIntervalMs`.
- Směrování podle `Mcp-Name` napříč několika instancemi serveru.
- Odpovědi `-32601` pro `tasks/result` a `tasks/list` byly ověřeny
  ručním požadavkem, nikoli testem.

## Původ zdrojů

- [Přehled rozšíření Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  a [přehled rozšíření](https://modelcontextprotocol.io/extensions/overview),
  který uvádí fázi Beta. Fáze jsou definovány v
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Specifikace Tasks a schéma, připnuté na `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  a
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: rozšíření Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  a [SEP-2133: Rozšíření](https://modelcontextprotocol.io/seps/2133-extensions).
- Stránky Core z 2026-07-28:
  [vyjednávání rozšíření](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [chybové kódy](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  a [ověření serveru Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (nainstalovaný wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` zpracování),
  `mcp/server/request_state.py` (`authenticated_principal`), a
  `mcp_types/_types.py` (typy úloh pouze z 2025-11-25).

Vraťte se na [výukovou cestu modulu](../README.md#lessons-and-sample-projects).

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
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->