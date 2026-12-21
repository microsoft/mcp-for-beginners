# Tillägget Tasks: returnera en uppgift, inte ett promise

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vissa verktygsanrop tar längre tid än vad en klient bör vänta. Med tillägget Tasks
kan en server svara på ett `tools/call` med ett uppgiftshandtag i stället för
ett resultat. Klienten sparar handtaget, kopplar från och frågar igen senare.
Den kan fråga igen även efter en omstart.

Tänk på en uppgift som en garderobsbricka. Du lämnar in din kappa och får en
bricka i stället för att vänta vid disken. Du kan gå därifrån, komma tillbaka med bara
brickan och fråga om kappan är klar. Brickan bevisar dock inte att
kappan är din, så personalen kontrollerar fortfarande vem du är.

> [!IMPORTANT]
> Tasks är ett officiellt MCP- **tillägg**, och ingår inte i kärnprotokollet. Översikten över
> [tillägg](https://modelcontextprotocol.io/extensions/overview)
> listar det som **Beta**, på väg mot Core (kontrollerad 2026-12-04; sidan
> anger inget datum för steget). Klienter och servrar använder det först efter att
> de har förhandlat om det. Python SDK 2.3.0 har ingen inbyggd implementering av Tasks.
> De enda uppgiftstyperna är de äldre experimentella från 2025-11-25. Den här labben
> implementerar tilläggets wire-kontrakt på egen hand med hjälp av SDK:ns tilläggs-
> hooks: `Extension` och `MethodBinding` på servern, samt `ClientExtension`
> och `ResultClaim` på klienten.

## Lärandemål

- Aktivera `io.modelcontextprotocol/tasks` per begäran och visa att en
  server aldrig använder Tasks för en klient som inte har aktiverat det.
- Hantera båda resultatformerna från ett verktyg: ett omedelbart `CallToolResult` och
  ett `CreateTaskResult` med `resultType: "task"`.
- Spara ett uppgiftshandtag, starta om klienten och servern och polla samma
  handtag till dess att uppgiften är klar med `tasks/get`.
- Följ serverns föreslagna `pollIntervalMs`, och använd exponentiell väntetid med ökande fördröjning
  med jitter när servern inte föreslår någon.
- Besvara en begäran om indata under pågående uppgift med `tasks/update`.
- Läs terminalresultat och fel, och behandla `tasks/cancel` som en begäran
  snarare än en garanti.
- Neka en annan anropare åtkomst till ett uppgiftshandtag.
- Tillämpa de allmänna reglerna för förhandling om tillägg från SEP-2133 på alla
  tillägg, inte bara Tasks.

## Förkunskaper

Slutför [tillståndslösa begäranden](../../03-GettingStarted/17-stateless-core/README.md),
[begäranden med flera turer](../../03-GettingStarted/18-multi-round-trip/README.md),
och [avancerade protokollfunktioner](../mcp-protocol-features/README.md). Lektionen om
begäranden med flera turer förklarar `inputRequests` och `inputResponses`, som
Tasks återanvänder.

| Språk | Körtid | Fastlåst SDK-version | Instruktioner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-lösning](solution/python/README.md) |

Inga molnresurser eller modellautentiseringsuppgifter krävs. Demonstrationen använder
stdio-transporten. Testerna kör också servern över Streamable HTTP, i
minnet, med två demonstrationsklienter. Räkna med cirka 60–75 minuter.

## Veta när en uppgift ska användas

Flera MCP-funktioner hanterar situationen ”det här tar ett tag”. De besvarar olika
frågor.

| Mekanism | Frågan den besvarar | Hur länge den varar |
| --- | --- | --- |
| Förloppsaviseringar | ”Hur går det med den här begäran?” | Bara medan begärans svarström är öppen. Se [avancerade protokollfunktioner](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Prenumerationer | ”Meddela mig när katalogen ändras.” | Bara medan en `subscriptions/listen` ström är öppen. Se [prenumerationer](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | ”Jag frågar igen senare.” | Servern behåller uppgiftens tillstånd, så det överlever en frånkoppling tills dess TTL löper ut. |
| Idempotensnyckel eller åtgärdsnyckel | ”Har du redan gjort det här?” | Så länge programmet lagrar den. Det är ett designval för programmet, inte en MCP-funktion. |

En idempotensnyckel hindrar ett återförsökt anrop från att upprepa en sidoeffekt. Ett jobb-
ID som ett verktyg returnerar som text är bara innehåll i ett vanligt resultat. I båda
fallen kan en generell MCP-klient inte polla efter utfallet, och servern returnerar aldrig
en `resultType: "task"`. Med Tasks definierar själva protokollet
handtaget, pollningsmetoden, utbytet av indata och sluttillstånden, så
alla klienter som stöder tillägget kan följa uppgiften.

## Förhandla om ett tillägg

Tillägg följer samma regler oavsett vilket du använder. Sidan om
[versionshantering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
säger:

- Tilläggsidentifierare **MÅSTE** följa reglerna för namngivning av `_meta` nycklar, med ett
  obligatoriskt prefix. En identifierare som `tasks` ensam är inte giltig.
- Om den ena parten stöder ett tillägg och den andra inte gör det måste parten som stöder det
  antingen **MÅSTE** återgå till kärnprotokollets beteende eller avvisa
  begäran med ett lämpligt fel.
- Tillägg **BÖR** dokumentera vilket reservbeteende de förväntas ha.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) tillägger att
leverantörsprefixet **BÖR** vara ett omvänt domännamn, till exempel
`io.modelcontextprotocol` eller `com.example`. Officiella tillägg använder prefixet
`io.modelcontextprotocol` .

I 2026-07-28 finns ingen handskakning, så förhandling sker vid varje begäran.
En klient anger tillägget i begärans `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Servern annonserar samma identifierare under `capabilities.extensions` i
sitt `server/discover` resultat. Värdet `{}` betyder ”stöds, inga inställningar”.

Den här labben dokumenterar reservbeteendet så här:

| Klienten anger inte Tasks och anropar... | Servern... | Varför |
| --- | --- | --- |
| `generate_report` | Kör rapporten synkront och returnerar ett vanligt, komplett resultat. | Att återgå till kärnfunktionerna fungerar, så servern degraderar graciöst. |
| `generate_report` med `require_approval: true` | Returnerar felet `-32021` med `data.requiredCapabilities.extensions`. | Godkännande under pågående uppgift kräver en uppgift, så servern måste avvisa begäran. |
| `tasks/get`, `tasks/update`, eller `tasks/cancel` | Returnerar felet `-32021`. | Tasks-specifikationen kräver detta för klienter som inte har angett tillägget. |

SDK:n upprätthåller också prefixregeln. Om man definierar en `Extension` underklass med
en identifierare utan prefix utlöses ett `TypeError` så snart Python läser
klassen.

## Så fungerar en uppgift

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

En uppgift har alltid ett av fem tillstånd.

| Status | Terminalt | Vad `tasks/get` innehåller |
| --- | --- | --- |
| `working` | Nej | `pollIntervalMs` när servern föreslår ett |
| `input_required` | Nej | `inputRequests`, med alla väntande begäranden |
| `completed` | Ja | `result`, resultatet från den ursprungliga begäran, även när det har `isError: true` |
| `failed` | Ja | `error`, JSON-RPC-felet som avslutade uppgiften |
| `cancelled` | Ja | Inget extra |

## Kör labben

Konfigurera [Python-lösningen](solution/python/README.md), kör sedan detta från
`solution/python`:

```powershell
python -W error client.py
```

Klienten startar tre separata serverprocesser via stdio. Alla tre använder
samma SQLite-fil. Du ser utdata som dessa:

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

| Utdata | Vad det visar |
| --- | --- |
| `protocolVersion` | Klienten och servern använde 2026-07-28. |
| `withoutExtension` | Utan aktivering returnerade samma verktyg ett vanligt resultat. Ingen uppgift skapades. |
| `approvalWithoutExtension` | Ett anrop som inte kan slutföras utan en uppgift avvisades med `-32021`. |
| `handle` | Efter aktivering returnerade servern ett uppgiftshandtag. Klienten sparade det och kopplade från. |
| `input requested` | En ny klient, som kommunicerade med en ny serverprocess, pollade det sparade handtaget och upptäckte att uppgiften krävde godkännande. |
| `resumed` | Efter godkännandet slutfördes uppgiften med samma rapporttext. |

### Läs wire-spårningen

En körning över Streamable HTTP har sparats i
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Den visar åtta utbyten: `server/discover`, en `tools/call` som returnerar en
uppgift, fyra `tasks/get` pollningar, en `tasks/update`och den slutliga `tasks/get`.
Varje begäran innehåller `io.modelcontextprotocol/protocolVersion: 2026-07-28`
i `_meta`. Uppgifts-ID:n ersätts med `<taskId>`. Här är pollningen som upptäcker
att uppgiften väntar på indata:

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

Det här utdraget utelämnar några fält, till exempel `createdAt`, `ttlMs`, den
begärans `requestedSchema`och serverns `_meta`. Observera att
`tasks/get` resultatet använder `resultType: "complete"`. Endast `CreateTaskResult`
från `tools/call` använder `"task"`.

Kör för att kontrollera den incheckade spårningen `python -W error wire_trace.py --check`
från `solution/python`.

## Känn till reglerna

Reglerna kommer från
[Tasks-specifikationen](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
om inte tabellen säger något annat. Nyckelorden återges exakt som i specifikationen.

| Regel | Nyckelord | Var den förekommer i labben | Källa |
| --- | --- | --- | --- |
| En server returnerar `CreateTaskResult` till en klient som inte inkluderade tillägget i den begäran | **FÅR INTE** | `intercept_tool_call` kontrollerar först de tillägg som angetts i begäran. | [Förhandling om funktioner][spec-negotiation] |
| En server returnerar `CreateTaskResult` efter eget gottfinnande, per begäran | **FÅR** | `word_count` svarar alltid omedelbart. `generate_report` returnerar en uppgift. | [Förhandling om funktioner][spec-negotiation] |
| En klient som anger tillägget är beredd att hantera antingen `CallToolResult` eller `CreateTaskResult` | **MÅSTE** | `TasksClientExtension` anger `resultType: "task"`. | [Förhandling om funktioner][spec-negotiation] |
| En server som inte kan hantera en klient som inte anger tillägget utan en uppgift returnerar `-32021` och anger tillägget | **MÅSTE** | `require_approval` utan aktivering | [Förhandling om funktioner][spec-negotiation] |
| `resultType` finns `"task"` på `CreateTaskResult` och aldrig på något annat resultat | **MÅSTE**, **FÅR INTE** | Handtag använder `"task"`. `tasks/*` resultat använder `"complete"`. | [Polymorfa resultat][spec-polymorphic] |
| En server returnerar `CreateTaskResult` först när uppgiften har skapats beständigt | **FÅR INTE** | SQLite-infogningen genomförs innan handtaget returneras. | [Skapande av uppgift][spec-creation] |
| Klienter följer `pollIntervalMs`, som kan ändras under en uppgift | **BÖR**, **FÅR** | `TaskClient.wait` använder det senaste intervallet: 250 ms under arbete, 1000 ms i väntan på indata. | [Uppgiftspollning][spec-polling] |
| Klienter sparar uppgifts-ID:n så att pollningen kan återupptas efter en omstart | **BÖR** | `save_handle` och `load_handle` | [Uppgiftspollning][spec-polling] |
| För `input_required`, `inputRequests` innehåller alla väntande begäranden | **MÅSTE** | `tasks/get` returnerar `approval-1` tills den besvaras. | [Uppgiftspollning][spec-polling] |
| Klienter behandlar varje `inputRequests` post som motsvarande fristående begäran | **MÅSTE** | Den förvalda svarspolicyn, `decline_all`, avvisar allt som en person inte har granskat. | [Begäranden om uppdatering av uppgifter][spec-update] |
| Varje `inputRequests` nyckel är unik under uppgiftens hela livslängd | **MÅSTE** | `approval-1` skickas en gång. Klienten besvarar varje nyckel en gång. | [Begäranden om uppdatering av uppgifter][spec-update] |
| En server bekräftar `tasks/update` med ett tomt resultat och ignorerar nycklar som inte har någon väntande motsvarighet | **MÅSTE**, **BÖR** | Okända och upprepade nycklar bekräftas men har ingen effekt. | [Begäranden om uppdatering av uppgifter][spec-update] |
| Avbrytning använder `tasks/cancel`aldrig `notifications/cancelled` | **FÅR INTE** | `TaskClient.cancel` | [Avbrytning av uppgift][spec-cancel] |
| Efter en avbrytningsbekräftelse kan statusen förbli `working` och kan sluta i ett annat tillstånd än `cancelled` | **FÅR** | En pågående uppgift stoppas vid nästa steg. En slutförd uppgift förblir `completed`. | [Avbrytning av uppgift][spec-cancel] |
| `failed` används aldrig för ett verktygsresultat med `isError: true`. En misslyckad uppgift innehåller `error`, och bör innehålla `statusMessage` | **FÅR INTE**, **MÅSTE**, **BÖR** | Ett avböjt godkännande är `completed` med `isError`. Ett renderingsfel är `failed` med `-32603`. | [Fel vid körning av uppgifter][spec-exec-errors] |
| Med Streamable HTTP anger klienten `Mcp-Name` till `params.taskId` för `tasks/get`, `tasks/update`, och `tasks/cancel` | **MÅSTE** | Begärandemodellerna anger `name_param = "taskId"`, så SDK:t fyller i huvudet. | [Routningshuvuden][spec-routing] |
| En ogiltig eller okänd `taskId` returnerar `-32602` | **MÅSTE** för `tasks/get`, **BÖR** för uppdatering och avbrytning | Alla tre metoder returnerar `-32602` "Failed to retrieve task: Task not found". | [Protokollfel][spec-protocol-errors] |
| En klient som inte deklarerar utökningen och skickar `tasks/get`, `tasks/update`, eller `tasks/cancel` får `-32021` | **MÅSTE** | `_load` anropar SDK:ts `require_client_extension`. | [Protokollfel][spec-protocol-errors] |
| Uppgifts-ID:n har tillräckligt hög entropi för att en tredje part inte ska kunna gissa dem | **MÅSTE** | `secrets.token_urlsafe(32)` | [Säkerhetsaspekter][spec-security] |
| En server autentiserar och auktoriserar varje uppgiftsbegäran | **MÅSTE** | Varje uppgift lagras med sin ägare och läses endast in för den ägaren. | [Säkerhetsaspekter][spec-security] |
| Efter TTL-perioden kan en server markera en uppgift som `failed` och ta bort den | **FÅR** | Labben tar bort en uppgift som gått ut och returnerar `-32602` "Task has expired". | [Avsökning av uppgifter][spec-polling] |
| Över HTTP avvisar en server ett `Mcp-Name` huvud som inte stämmer med brödtexten, med HTTP 400 och `-32020` | **MÅSTE** (kärnans) | `check_routing_header` | [Validering av Streamable HTTP-server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Övning i den här labben

De här valen är inga krav i specifikationen. De är tekniska lösningar som
gör labben säkrare eller enklare att följa.

- **Samma fel för en annan anrops gör uppgift.** Specifikationen kräver en
  auktoriseringskontroll för varje uppgiftsbegäran men definierar inte något fel för en
  felaktig anropare. Labben returnerar samma `-32602` fel som för
  en saknad uppgift, så en anropare kan inte ta reda på om någon annans uppgift
  finns.
- **Backoff med jitter.** När servern föreslår ett intervall
  väntar klienten den tiden plus upp till 10 % slumpmässig jitter, vilket sprider ut belastningen från många
  klienter. Utan ett förslag ökar väntetiden från 1 sekund till högst 30
  sekunder.
- **`Mcp-Name` validering för `tasks/*`.** Kärnans tabell över huvuden anger
  `Mcp-Name` endast för `tools/call`, `resources/read`, och `prompts/get`, och
  SDK:t kontrollerar endast dessa metoder. Eftersom uppgiftsspecifikationen kräver att klienter
  skickar `Mcp-Name` för routning tillämpar labben kärnans regel för servervalidering
  även på `tasks/*` , så att en router och servern aldrig är oense om
  vilken uppgift en begäran gäller.
- **En lat arbetare.** Den simulerade rapporten går fram ett steg varje gång
  uppgiften läses in, baserat på klockan. Det gör testerna deterministiska.
  En riktig server kör arbetet i bakgrunden eller i en kö.
- **SQLite-lagring.** SQLite räcker för att visa att en uppgift överlever en
  omstart. En driftsättning med flera serverinstanser behöver delad lagring,
  eller routning med `Mcp-Name` till den instans som har uppgiften.
- **En lokal principal över stdio.** Stdio har ingen autentisering, så varje
  stdio-uppgift tillhör den lokala användaren. Över HTTP tillhör uppgifter den
  autentiserade anroparen.
- **Fasta demotoken.** HTTP-testerna godtar `alice-token` och
  `bob-token`. En riktig server validerar token som en auktoriseringsserver
  utfärdar.

> [!WARNING]
> Ett uppgifts-ID bevisar inte att anroparen har rätt att se uppgiften. Specifikationen
> tillåter att en server behandlar uppgifts-ID:n som innehavartoken för sitt eget lagrade tillstånd, men
> kräver ändå autentiserings- och auktoriseringskontroller för varje uppgifts
> begäran. Knyt varje uppgift till anroparen som skapade den.

## Förstå servern

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) definierar en enda utökningsklass.
`intercept_tool_call` körs före SDK:ts vanliga verktygshantering, så den kan
välja resultatets form:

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

`methods()` registrerar `tasks/get`, `tasks/update`, och `tasks/cancel` som
`MethodBinding` objekt som SDK:t endast tillhandahåller vid protokollversion
2026-07-28. Varje uppgiftsmetod läser in uppgiften på samma sätt, i den här ordningen:

1. Kontrollera att `Mcp-Name` matchar `params.taskId` över HTTP.
2. Kontrollera att den här begäran deklarerade utökningen.
3. Läs endast in uppgiften för anroparen som äger den.
4. Ta bort uppgiften och returnera ett fel om dess TTL har löpt ut.
5. För det simulerade arbetet fram till aktuell tid.

`tasks/cancel` registrerar endast avsikten. En pågående uppgift stoppas vid nästa
steggräns. En uppgift som väntar på indata har inget arbete på gång, så den avbryts
omedelbart. En uppgift som redan avslutats behåller sitt terminaltillstånd.

Labben implementerar inte `tasks/result` eller `tasks/list`. De hör till
det äldre experimentella uppgifts-API:t och finns inte i utökningen.

## Förstå klienten

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ger dig två sätt att använda en uppgift.

- **Transparent.** `TasksClientExtension` deklarerar utökningen och hämtar
  resultat med `resultType: "task"`. `Client.call_tool` och avsöker sedan uppgiften
  åt dig och returnerar det slutliga `CallToolResult`, så din kod ser likadan ut
  som ett anrop som inte använde någon uppgift.
- **Explicit.** `session.call_tool(..., allow_claimed=True)` returnerar det råa
  handtaget. Spara det och skicka det senare till `TaskClient.wait`, som avsöker, besvarar
  varje indatabegäran en gång och returnerar terminaltillståndet.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` omvandlar en terminal uppgift till det som `tools/call` skulle ha
returnerat. Den utlöser `MCPError` för `failed` och `TaskCancelledError` för
`cancelled`.

> [!NOTE]
> Demon godkänner indatabegäran automatiskt så att den kan köras utan
> dig. I en riktig värd visar du inhämtningen för en person, precis som du skulle göra med en
> direkt `elicitation/create` begäran. En uppgift är inte en kanal med högre förtroende.

## Verifiera beteendet

Från [`solution/python`](solution/python/README.md), kör de 21 testerna i
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

De flesta tester kontrollerar också ett negativt fall, så de misslyckas av rätt anledning om
beteendet går sönder.

| Test | Vad det bevisar |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Utan opt-in returnerar anropet ett fullständigt resultat och uppgiftslagret förblir tomt. Samma anrop med opt-in skapar en uppgift. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, och `tasks/cancel` från en klient som inte deklarerat utökningen returnerar `-32021` och anger utökningen. Den avvisade avbrytningen har ingen effekt. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Ett anrop som inte kan köras utan en uppgift avvisas, och ingen uppgift skapas. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` annonserar utökningen vid 2026-07-28. En identifierare utan prefix avvisas. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | En klient med opt-in får ett omedelbart resultat från `word_count` och en uppgift från `generate_report`. Ogiltiga argument returnerar ett verktygsfel, inte en uppgift. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` returnerar uppgiftens slutresultat. |
| `test_task_survives_client_and_server_restart` | En ny server och en ny klient på samma SQLite-fil återupptar det sparade handtaget tills uppgiften är klar. Det sparade handtaget innehåller ingen ägare. Ett tomt lager returnerar "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Med jitter avstängt och en låtsasklocka väntar klienten exakt de föreslagna intervallen (250 ms och sedan 1000 ms medan den väntar på indata). Varje `tasks/*` begäran innehåller uppgiftens ID i `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Övning: jitter lägger bara till tid och håller sig under 10 %. Utan ett förslag fördubblas fördröjningen upp till 30 sekunder. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Ett felaktigt eller saknat `Mcp-Name` returnerar HTTP 400 och `-32020`. Rätt värde returnerar uppgiften. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` besvarar `approval-1`, och uppgiften återupptas och slutförs. Okända och upprepade nycklar ignoreras. |
| `test_declined_input_completes_with_tool_error_not_failed` | Ett avböjt godkännande avslutas som `completed` med `isError: true`, inte `failed`. |
| `test_completed_task_carries_the_tool_result` | En slutförd uppgift innehåller verktygsresultatet. En pågående uppgift har ännu inget resultat. |
| `test_failed_task_carries_the_json_rpc_error` | En misslyckad uppgift innehåller `-32603` och ett statusmeddelande. `final_result` utlöser det. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Efter avbrytningsbekräftelsen är uppgiften fortfarande `working`. Den är `cancelled` först efter nästa steg. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Avbrytning av en avslutad uppgift lämnar den `completed`. En uppgift som väntar på indata avbryts omedelbart. |
| `test_different_principal_is_denied_the_handle` | En annan anropare med rätt uppgifts-ID får "Task not found" från alla tre uppgiftsmetoderna. Ägarens uppgift slutförs ändå. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Okända och utgångna uppgifts-ID:n returnerar `-32602`, och en uppgift som gått ut tas bort. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Den incheckade spårningen skickade 2026-07-28 i varje begäran. En nedgraderad version eller en saknad `Mcp-Name` upptäcks. |
| `test_fresh_capture_matches_the_committed_trace` | En ny inspelning stämmer med den incheckade spårningen. |
| `test_documented_client_resumes_in_new_processes` | `client.py` körs i riktiga underprocesser, skriver ut rapporten som visades tidigare och tar bort sin tillståndskatalog. |

## Felsökning

| Symtom | Orsak och åtgärd |
| --- | --- |
| `-32021` "Client did not declare required extension" | Begäran deklarerade inte `io.modelcontextprotocol/tasks`. Skicka `extensions=[TasksClientExtension()]` till `Client`. Deklarationen gäller per begäran, så varje uppgiftsbegäran måste innehålla den. |
| `-32602` "Failed to retrieve task: Task not found" | ID:t är felaktigt, uppgiften tillhör en annan anropare eller så startades servern med en annan `--db` fil. |
| `-32602` "Failed to retrieve task: Task has expired" | Uppgiftens TTL på 15 minuter har löpt ut. Starta en ny uppgift. |
| HTTP 400 med `-32020` | `Mcp-Name` stämmer inte överens med `params.taskId`. Skicka uppgiftsbegärandemodellerna från `client.py`, som anger huvudet åt dig. |
| `UnexpectedClaimedResult` | Du anropade `session.call_tool` på ett uppgiftsresultat utan `allow_claimed=True`. Använd `Client.call_tool`, eller skicka `allow_claimed=True` och hantera handtaget själv. |
| `test_fresh_capture_matches_the_committed_trace` misslyckas efter en SDK-uppgradering | Spårningen registrerar SDK:ns klientnamn och version. Generera om den med `python -W error wire_trace.py` och granska diffen. |

## Vad detta ersätter

experimentell
[verktyg för uppgifter](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
i kärnprotokollet. Det använde en `task` parameter i begäran, en blockerande
`tasks/result` metod, och `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) flyttade
uppgifter till det här tillägget och ändrade utformningen:

- Servern avgör för varje begäran om den ska returnera en uppgift. Klienten behöver bara
  ange att den kan hantera en.
- `tasks/get` returnerar slutresultatet inline, så det finns ingen `tasks/result`.
- Det finns ingen `tasks/list`, så en anropare inte kan upptäcka en annan anropares
  uppgifter.
- Indata under pågående körning använder `inputRequests` och `tasks/update`, samma former
  som begäranden med flera tur- och returslingor.

Tillägget är inte kompatibelt på protokollnivå med den experimentella versionen. Kopiera inte
äldre `tasks/result` eller `tasks/list` exempel till en aktuell
implementation. Servern i den här labben svarar på båda metoderna med `-32601` Method
hittades inte.

Den här labben är den praktiska uppföljningen av stycket om Tasks i
[avancerade protokollfunktioner](../mcp-protocol-features/README.md#logging-and-extensions),
som avsiktligt inte annonserar Tasks. För andra Beta-tillägg, se
[Beta-tillägg](../mcp-beta-extensions/README.md).

## Begränsningar

delarna testades inte. Betrakta dem som **UNVERIFIED**.

- Andra språk. Endast Python-lösningen dokumenteras här.
- Riktiga OAuth-, TLS- och nätverkslyssnare. HTTP-testerna använder en minnesbaserad
  ASGI-transport och fasta demotoken.
- `notifications/tasks` över `subscriptions/listen`En server **MAY** skicka
  uppgiftsstatus på det här sättet, men den här labben använder bara polling.
- Hastighetsbegränsning på serversidan för klienter som pollar oftare än
  `pollIntervalMs`.
- Routning efter `Mcp-Name` mellan flera serverinstanser.
- Svaren `-32601` för `tasks/result` och `tasks/list` kontrollerades
  med en manuell begäran, inte genom ett test.

## Källhänvisningar

- [Översikt över Tasks-tillägget](https://modelcontextprotocol.io/extensions/tasks/overview)
  och [översikten över tillägg](https://modelcontextprotocol.io/extensions/overview),
  som anger Beta-stadiet. Stadierna definieras i
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks-specifikationen och schemat, låsta till `modelcontextprotocol/ext-tasks`
  incheckning `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  och
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks-tillägget](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  och [SEP-2133: Tillägg](https://modelcontextprotocol.io/seps/2133-extensions).
- Core-sidorna från 2026-07-28:
  [förhandling om tillägg](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [felkoder](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  och [validering av Streamable HTTP-server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (installerat wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` hantering),
  `mcp/server/request_state.py` (`authenticated_principal`), och
  `mcp_types/_types.py` (uppgiftstyperna som endast fanns den 2025-11-25).

Gå tillbaka till [modulens lärstig](../README.md#lessons-and-sample-projects).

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
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->