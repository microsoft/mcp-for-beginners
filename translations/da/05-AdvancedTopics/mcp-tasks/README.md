# Tasks-udvidelse: returnér en task, ikke et løfte

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nogle værktøjskald tager længere tid, end en klient bør vente. Med Tasks-
udvidelsen kan en server svare på et `tools/call` med et task-handle i stedet for
et resultat. Din klient gemmer dette handle, afbryder forbindelsen og spørger igen senere.
Den kan også spørge igen, efter at den er startet på ny.

Tænk på en task som en garderobebillet. Du afleverer din frakke og får en
billet i stedet for at vente ved skranken. Du kan gå, komme tilbage med kun
billetten og spørge, om din frakke er klar. Billetten beviser dog ikke, at
frakken er din, så personalet kontrollerer stadig, hvem du er.

> [!IMPORTANT]
> Tasks er en officiel MCP- **udvidelse**, og ikke en del af kerneprotokollen. Oversigten over
> [udvidelser](https://modelcontextprotocol.io/extensions/overview)
> angiver den som **Beta**, på vej mod Core (kontrolleret 2026-12-04; siden
> angiver ingen dato for stadiet). Klienter og servere bruger den kun, efter at
> de har forhandlet den. Python SDK 2.3.0 har ingen indbygget Tasks-implementering.
> Dens eneste task-typer er de ældre eksperimentelle typer fra 2025-11-25. Dette lab
> implementerer selv udvidelsens wire-kontrakt ved hjælp af SDK'ets udvidelses-
> hooks: `Extension` og `MethodBinding` på serveren samt `ClientExtension`
> og `ResultClaim` på klienten.

## Læringsmål

- Tilmeld dig `io.modelcontextprotocol/tasks` for hver anmodning, og vis, at en
  server aldrig bruger Tasks for en klient, der ikke har tilmeldt sig.
- Håndtér begge resultatformer fra ét værktøj: et øjeblikkeligt `CallToolResult` og et
  med en `CreateTaskResult` med `resultType: "task"`.
- Gem et task-handle, genstart klienten og serveren, og afvent samme
  handle til afslutning med `tasks/get`.
- Overhold serverens foreslåede `pollIntervalMs`, og brug eksponentiel ventetid
  med jitter, når serveren ikke foreslår et interval.
- Besvar en tasks anmodning om input undervejs med `tasks/update`.
- Læs terminalresultater og fejl, og behandl `tasks/cancel` som en anmodning
  snarere end en garanti.
- Afvis et task-handle over for en anden kalder.
- Anvend de generelle regler for forhandling af udvidelser fra SEP-2133 på enhver
  udvidelse, ikke kun Tasks.

## Forudsætninger

Gennemfør [tilstandsløse anmodninger](../../03-GettingStarted/17-stateless-core/README.md),
[anmodninger med flere rundrejser](../../03-GettingStarted/18-multi-round-trip/README.md),
og [avancerede protokolfunktioner](../mcp-protocol-features/README.md). Lektionen om
anmodninger med flere rundrejser forklarer `inputRequests` og `inputResponses`, som
Tasks genbruger.

| Sprog | Runtime | Fastlåst SDK | Vejledning |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-løsning](solution/python/README.md) |

Der kræves ingen cloudressourcer eller modellegitimationsoplysninger. Demonstrationen bruger
stdio-transporten. Testene kører også serveren over Streamable HTTP, i
hukommelsen, med to demokaldere. Afsæt cirka 60 til 75 minutter.

## Vid, hvornår du skal bruge en task

Flere MCP-funktioner handler om "det tager et stykke tid". De besvarer forskellige
spørgsmål.

| Mekanisme | Spørgsmålet, den besvarer | Hvor længe den varer |
| --- | --- | --- |
| Statusmeddelelser | "Hvordan går det med denne anmodning?" | Kun mens anmodningens svarstream er åben. Se [avancerede protokolfunktioner](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Abonnementer | "Fortæl mig, når kataloget ændres." | Kun mens en `subscriptions/listen` stream er åben. Se [abonnementer](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "Jeg spørger igen senere." | Serveren opbevarer taskens tilstand, så den overlever en afbrydelse, indtil dens TTL udløber. |
| Idempotensnøgle eller operationsnøgle | "Har du allerede gjort dette?" | Så længe din applikation gemmer den. Det er et valg i applikationsdesignet, ikke en MCP-funktion. |

En idempotensnøgle forhindrer, at et gentaget kald gentager en sideeffekt. Et job-
ID, som et værktøj returnerer som tekst, er blot indhold i et almindeligt resultat. I begge
tilfælde kan en generisk MCP-klient ikke afvente resultatet, og serveren
returnerer aldrig `resultType: "task"`. Med Tasks definerer selve protokollen
handlet, afventningsmetoden, inputudvekslingen og terminaltilstandene, så
enhver klient, der understøtter udvidelsen, kan følge tasken.

## Forhandl en udvidelse

Udvidelser følger de samme regler, uanset hvilken du bruger. Siden om
[versionsstyring](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
siger:

- Udvidelsesidentifikatorer **SKAL** følge `_meta` reglerne for nøglenavne med et
  obligatorisk præfiks. En identifikator som `tasks` alene er ikke gyldig.
- Hvis den ene part understøtter en udvidelse, og den anden ikke gør, skal den part, der understøtter den,
  enten **SKAL** falde tilbage til kerneprotokollens adfærd eller afvise
  anmodningen med en passende fejl.
- Udvidelser **BØR** dokumentere deres forventede reserveadfærd.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) tilføjer, at
leverandørpræfikset **BØR** være et omvendt domænenavn, f.eks.
`io.modelcontextprotocol` eller `com.example`. Officielle udvidelser bruger
`io.modelcontextprotocol` præfikset.

I 2026-07-28 findes der intet håndtryk, så forhandlingen foregår ved hver anmodning.
En klient angiver udvidelsen i anmodningens `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Serveren annoncerer den samme identifikator under `capabilities.extensions` i
sit `server/discover` resultat. Værdien `{}` betyder "understøttet, ingen indstillinger".

Dette lab dokumenterer reserveadfærden således:

| Klienten angiver ikke Tasks og kalder... | Serveren... | Hvorfor |
| --- | --- | --- |
| `generate_report` | Kører rapporten synkront og returnerer et almindeligt, fuldført resultat. | Det fungerer at falde tilbage til kerneadfærd, så serveren håndterer manglende understøttelse på en smidig måde. |
| `generate_report` med `require_approval: true` | Returnerer fejlen `-32021` med `data.requiredCapabilities.extensions`. | Godkendelse undervejs kræver en task, så serveren skal afvise anmodningen. |
| `tasks/get`, `tasks/update`, eller `tasks/cancel` | Returnerer fejlen `-32021`. | Tasks-specifikationen kræver dette for klienter, der ikke har angivet udvidelsen. |

SDK'et håndhæver også præfiksreglen. Hvis man definerer en `Extension` underklasse med
en identifikator uden præfiks, udløses en `TypeError` så snart Python læser
klassen.

## Sådan fungerer en task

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

En task er altid i én af fem tilstande.

| Status | Terminal | Hvad `tasks/get` omfatter |
| --- | --- | --- |
| `working` | Nej | `pollIntervalMs` når serveren foreslår et |
| `input_required` | Nej | `inputRequests`, som indeholder alle udestående anmodninger |
| `completed` | Ja | `result`, den oprindelige anmodnings resultat, også når det har `isError: true` |
| `failed` | Ja | `error`, JSON-RPC-fejlen, der afsluttede tasken |
| `cancelled` | Ja | Intet ekstra |

## Kør labbet

Konfigurér [Python-løsningen](solution/python/README.md), og kør derefter dette fra
`solution/python`:

```powershell
python -W error client.py
```

Klienten starter tre separate serverprocesser over stdio. Alle tre bruger
den samme SQLite-fil. Du får et output som dette:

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

| Output | Hvad det viser |
| --- | --- |
| `protocolVersion` | Klienten og serveren brugte 2026-07-28. |
| `withoutExtension` | Uden tilmelding returnerede det samme værktøj et almindeligt resultat. Der blev ikke oprettet nogen task. |
| `approvalWithoutExtension` | Et kald, der ikke kan fuldføres uden en task, blev afvist med `-32021`. |
| `handle` | Efter tilmelding returnerede serveren et task-handle. Klienten gemte det og afbrød forbindelsen. |
| `input requested` | En ny klient, der kommunikerede med en ny serverproces, afventede det gemte handle og fandt ud af, at tasken krævede godkendelse. |
| `resumed` | Efter godkendelsen blev tasken fuldført med den samme rapporttekst. |

### Læs wire-sporet

En kørsel over Streamable HTTP er gemt i
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Det viser otte udvekslinger: `server/discover`, den `tools/call` der returnerer en
task, fire `tasks/get` afventninger, en `tasks/update`, og den endelige `tasks/get`.
Hver anmodning indeholder `io.modelcontextprotocol/protocolVersion: 2026-07-28`
i `_meta`. Task-id'er erstattes med `<taskId>`. Her er afventningen, der finder
tasken i ventetilstand for input:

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

Dette uddrag udelader nogle få felter, f.eks. `createdAt`, `ttlMs`, forespørgslens
, og serverens `requestedSchema`. Bemærk, at `_meta`resultatet bruger
`tasks/get` . Kun `resultType: "complete"`fra `CreateTaskResult`
bruger `tools/call` For at kontrollere det indtjekkede spor skal du køre `"task"`.

fra `python -W error wire_trace.py --check`
Vær bekendt med reglerne `solution/python`.

## Disse regler kommer fra

Tasks-specifikationen
[medmindre tabellen siger noget andet. Nøgleordene svarer nøjagtigt til specifikationens.](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
Regel

| Nøgleord | Hvor du ser det i labbet | Kilde | En server returnerer |
| --- | --- | --- | --- |
| til en klient, der ikke inkluderede udvidelsen i den pågældende anmodning `CreateTaskResult` MÅ IKKE | **kontrollerer først anmodningens angivne udvidelser.** | `intercept_tool_call` Kapabilitetsforhandling | [En server returnerer][spec-negotiation] |
| efter eget skøn for hver anmodning `CreateTaskResult` MÅ | **svarer altid straks.** | `word_count` returnerer en task. `generate_report` Kapabilitetsforhandling | [En klient, der angiver udvidelsen, er forberedt på at håndtere enten][spec-negotiation] |
| eller `CallToolResult` SKAL `CreateTaskResult` | **angiver** | `TasksClientExtension` Kapabilitetsforhandling `resultType: "task"`. | [En server, der ikke kan betjene en klient uden tilmelding uden en task, returnerer][spec-negotiation] |
| og angiver udvidelsen `-32021` SKAL | **uden tilmelding** | `require_approval` Kapabilitetsforhandling | [er][spec-negotiation] |
| `resultType` på `"task"` og aldrig på noget andet resultat `CreateTaskResult` SKAL | **MÅ IKKE**, **Handles bruger** | resultater bruger `"task"`. `tasks/*` Polymorfe resultater `"complete"`. | [En server returnerer][spec-polymorphic] |
| først efter tasken er oprettet på en varig måde `CreateTaskResult` MÅ IKKE | **SQLite-insertionen gennemføres, før handlet returneres.** | Oprettelse af task | [Klienter respekterer][spec-creation] |
| , som kan ændre sig under en task `pollIntervalMs`BØR | **MÅ**, **bruger det seneste interval: 250 ms under behandling, 1000 ms mens der ventes på input.** | `TaskClient.wait` Afventning af task | [Klienter gemmer task-id'er, så afventningen kan fortsætte efter en genstart][spec-polling] |
| BØR | **og** | `save_handle` Afventning af task `load_handle` | [For][spec-polling] |
| indeholder alle udestående anmodninger `input_required`, `inputRequests` SKAL | **returnerer** | `tasks/get` indtil den er besvaret. `approval-1` Afventning af task | [Klienter behandler hver][spec-polling] |
| post på samme måde som den tilsvarende selvstændige anmodning `inputRequests` SKAL | **Standardpolitikken for svar,** | , afviser alt, som en person ikke har gennemgået. `decline_all`Anmodninger om taskopdatering | [Hver][spec-update] |
| nøgle er unik i hele taskens levetid `inputRequests` SKAL | **udstedes én gang. Klienten besvarer hver nøgle én gang.** | `approval-1` Anmodninger om taskopdatering | [Anmodninger om taskopdatering][spec-update] |
| En server kvitterer `tasks/update` med et tomt resultat og ignorerer nøgler, der ikke er udestående | **SKAL**, **BØR** | Ukendte og gentagne nøgler kvitteres, men har ingen virkning. | [Anmodninger om opdatering af opgaver][spec-update] |
| Annullering bruger `tasks/cancel`, aldrig `notifications/cancelled` | **MÅ IKKE** | `TaskClient.cancel` | [Annullering af opgaver][spec-cancel] |
| Efter en annulleringskvittering kan status forblive `working` og kan ende i en anden tilstand end `cancelled` | **KAN** | En igangværende opgave stopper ved næste trin. En fuldført opgave forbliver `completed`. | [Annullering af opgaver][spec-cancel] |
| `failed` bruges aldrig til et værktøjsresultat med `isError: true`. En mislykket opgave indeholder `error`, og bør indeholde `statusMessage` | **MÅ IKKE**, **SKAL**, **BØR** | En afvist godkendelse er `completed` med `isError`. En rendererfejl er `failed` med `-32603`. | [Fejl under udførelse af opgaver][spec-exec-errors] |
| På Streamable HTTP angiver klienten `Mcp-Name` til `params.taskId` for `tasks/get`, `tasks/update`, og `tasks/cancel` | **SKAL** | Anmodningsmodellerne angiver `name_param = "taskId"`, så SDK'et udfylder headeren. | [Routingheadere][spec-routing] |
| En ugyldig eller ukendt `taskId` returnerer `-32602` | **SKAL** for `tasks/get`, **BØR** for opdatering og annullering | Alle tre metoder returnerer `-32602` "Failed to retrieve task: Task not found". | [Protokolfejl][spec-protocol-errors] |
| En klient, der ikke erklærer udvidelsen, og som sender `tasks/get`, `tasks/update`, eller `tasks/cancel` får `-32021` | **SKAL** | `_load` kalder SDK'ets `require_client_extension`. | [Protokolfejl][spec-protocol-errors] |
| Opgave-id'er har tilstrækkelig entropi til, at en tredjepart ikke kan gætte dem | **SKAL** | `secrets.token_urlsafe(32)` | [Sikkerhedsovervejelser][spec-security] |
| En server autentificerer og autoriserer hver anmodning om en opgave | **SKAL** | Hver opgave gemmes sammen med sin ejer og indlæses kun for den pågældende ejer. | [Sikkerhedsovervejelser][spec-security] |
| Efter TTL-perioden kan en server markere en opgave som `failed` og slette den | **KAN** | Labbet sletter en udløbet opgave og returnerer `-32602` "Task has expired". | [Polling af opgaver][spec-polling] |
| Via HTTP afviser en server en `Mcp-Name` header, der ikke stemmer overens med brødteksten, med HTTP 400, og `-32020` | **SKAL** (kerne) | `check_routing_header` | [validering af Streamable HTTP-server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Praksis i dette lab

Disse valg er ikke krav i specifikationen. De er teknisk praksis, som
gør labbet sikrere eller nemmere at følge.

- **Samme fejl for en anden brugers opgave.** Specifikationen kræver et
  autorisationstjek for hver anmodning om en opgave, men definerer ikke en fejl for en
  forkert bruger. Labbet returnerer den samme fejl `-32602` "Task not found" som
  ved en manglende opgave, så en bruger ikke kan finde ud af, om en andens opgave
  findes.
- **Backoff med jitter.** Når serveren foreslår et interval,
  venter klienten så længe plus op til 10 % tilfældig jitter, hvilket spreder belastningen fra mange
  klienter. Uden et forslag øges ventetiden fra 1 sekund til højst 30
  sekunder.
- **`Mcp-Name` validering af `tasks/*`.** Kernens headertabel angiver
  `Mcp-Name` kun for `tools/call`, `resources/read`, og `prompts/get`, og
  SDK'et kontrollerer kun disse metoder. Da Tasks-specifikationen kræver, at klienter
  sender `Mcp-Name` til routing, anvender labbet kernens regel for servervalidering
  også på `tasks/*` , så en router og serveren aldrig er uenige om,
  hvilken opgave en anmodning gælder.
- **En doven arbejder.** Den simulerede rapport går ét trin frem, hver gang
  opgaven indlæses, baseret på uret. Det gør testene deterministiske.
  En rigtig server kører arbejdet i baggrunden eller i en kø.
- **SQLite-lagring.** SQLite er nok til at bevise, at en opgave overlever en
  genstart. En installation med flere serverinstanser kræver delt lagring
  eller routing efter `Mcp-Name` til den instans, der har opgaven.
- **En lokal principal via stdio.** Stdio har ingen autentificering, så hver
  stdio-opgave tilhører den lokale bruger. Via HTTP tilhører opgaver den
  autentificerede bruger.
- **Faste demotokens.** HTTP-testene accepterer `alice-token` og
  `bob-token`. En rigtig server validerer tokens, som en autorisationsserver
  udsteder.

> [!WARNING]
> Et opgave-id er ikke bevis på, at brugeren har tilladelse til at se opgaven. Specifikationen
> tillader en server at behandle opgave-id'er som bearer-tokens for dens egen lagrede tilstand, men
> kræver stadig autentificering og autorisation for hver anmodning om en opgave.
> Knyt hver opgave til den bruger, der oprettede den.

## Forstå serveren

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) definerer én udvidelsesklasse.
`intercept_tool_call` kører før SDK'ets normale værktøjshåndtering, så den kan
vælge resultatets form:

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

`methods()` registrerer `tasks/get`, `tasks/update`, og `tasks/cancel` som
`MethodBinding` objekter, som SDK'et kun betjener ved protokolversion
2026-07-28. Hver opgavemetode indlæser opgaven på samme måde og i denne rækkefølge:

1. Kontrollér, at `Mcp-Name` stemmer overens med `params.taskId` via HTTP.
2. Kontrollér, at denne anmodning erklærede udvidelsen.
3. Indlæs kun opgaven for den bruger, der ejer den.
4. Slet opgaven, og returnér en fejl, hvis dens TTL er udløbet.
5. Før det simulerede arbejde frem til det aktuelle tidspunkt.

`tasks/cancel` registrerer kun hensigten. En igangværende opgave stopper ved næste
trin-grænse. En opgave, der venter på input, har intet arbejde i gang, så den bliver
annulleret med det samme. En opgave, der allerede er afsluttet, beholder sin terminaltilstand.

Labbet implementerer ikke `tasks/result` eller `tasks/list`. De hører til
den ældre eksperimentelle Tasks-API og findes ikke i udvidelsen.

## Forstå klienten

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) giver dig to måder at bruge en opgave på.

- **Gennemsigtig.** `TasksClientExtension` erklærer udvidelsen og anmoder om
  resultater med `resultType: "task"`. `Client.call_tool` og poller derefter opgaven
  for dig og returnerer det endelige `CallToolResult`, så din kode ser ud på samme måde
  som et kald, der aldrig brugte en opgave.
- **Eksplicit.** `session.call_tool(..., allow_claimed=True)` returnerer det rå
  handle. Gem det, og giv det senere videre til `TaskClient.wait`, som poller, besvarer
  hver inputanmodning én gang og returnerer terminaltilstanden.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` omdanner en terminal opgave til det, som `tools/call` ville være blevet
returneret. Den udløser `MCPError` for `failed` og `TaskCancelledError` for
`cancelled`.

> [!NOTE]
> Demoen godkender inputanmodningen automatisk, så den kan køre uden
> dig. I en rigtig host skal du vise eliciteringen til en person, ligesom du ville gøre med en direkte
> anmodning. En opgave er ikke en kanal med højere tillid. `elicitation/create` En opgave er ikke en kanal med højere tillid.

## Kontrollér funktionsmåden

Fra [`solution/python`](solution/python/README.md), kør de 21 test i
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

De fleste test kontrollerer også et negativt tilfælde, så de fejler af den rigtige grund, hvis
funktionsmåden bryder sammen.

| Test | Hvad den beviser |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Uden tilvalg returnerer kaldet et komplet resultat, og opgavelageret forbliver tomt. Det samme kald med tilvalg opretter én opgave. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, og `tasks/cancel` fra en klient, der ikke erklærer udvidelsen, returnerer `-32021` og angiver udvidelsen. Den afviste annullering har ingen virkning. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Et kald, der ikke kan køres uden en opgave, afvises, og der oprettes ingen opgave. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` annoncerer udvidelsen ved 2026-07-28. En identifikator uden præfiks afvises. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | En klient med tilvalg får et øjeblikkeligt resultat fra `word_count` og en opgave fra `generate_report`. Ugyldige argumenter returnerer en værktøjsfejl, ikke en opgave. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` returnerer en opgaves endelige resultat. |
| `test_task_survives_client_and_server_restart` | En ny server og en ny klient på den samme SQLite-fil genoptager det gemte handle og fuldfører opgaven. Det gemte handle indeholder ingen ejer. Et tomt lager returnerer "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Når jitter er slået fra, og der bruges et falsk ur, venter klienten præcis de foreslåede intervaller (250 ms og derefter 1000 ms, mens den venter på input). Hver `tasks/*` anmodning indeholder sit opgave-id i `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Praksis: Jitter føjer kun tid til og holder sig under 10 %. Uden et forslag fordobles forsinkelsen op til 30 sekunder. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | En forkert eller manglende `Mcp-Name` returnerer HTTP 400 og `-32020`. Den korrekte returnerer opgaven. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` besvarer `approval-1`, hvorefter opgaven genoptages og fuldføres. Ukendte og gentagne nøgler ignoreres. |
| `test_declined_input_completes_with_tool_error_not_failed` | En afvist godkendelse afsluttes som `completed` med `isError: true`, ikke `failed`. |
| `test_completed_task_carries_the_tool_result` | En fuldført opgave indeholder værktøjsresultatet. En igangværende opgave har endnu intet resultat. |
| `test_failed_task_carries_the_json_rpc_error` | En mislykket opgave indeholder `-32603` og en statusmeddelelse. `final_result` udløser den. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Efter annulleringskvitteringen er opgaven stadig `working`. Den er `cancelled` først efter sit næste trin. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Annullering af en afsluttet opgave lader den forblive `completed`. En opgave, der venter på input, annulleres med det samme. |
| `test_different_principal_is_denied_the_handle` | En anden bruger med det korrekte opgave-id får "Task not found" fra alle tre opgavemetoder. Ejerens opgave fuldføres stadig. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Ukendte og udløbne opgave-id'er returnerer `-32602`, og en udløbet opgave slettes. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Det gemte spor sendte 2026-07-28 i hver anmodning. En nedgraderet version eller en manglende `Mcp-Name` registreres. |
| `test_fresh_capture_matches_the_committed_trace` | En ny optagelse stemmer overens med det gemte spor. |
| `test_documented_client_resumes_in_new_processes` | `client.py` kører i rigtige underprocesser, udskriver rapporten vist tidligere og fjerner sin tilstandskatalog. |

## Fejlfinding

| Symptom | Årsag og løsning |
| --- | --- |
| `-32021` "Client did not declare required extension" | Anmodningen erklærede ikke `io.modelcontextprotocol/tasks`. Videregiv `extensions=[TasksClientExtension()]` til `Client`. Erklæringen gælder pr. anmodning, så hver opgaveanmodning skal indeholde den. |
| `-32602` "Failed to retrieve task: Task not found" | Id'et er forkert, opgaven tilhører en anden bruger, eller serveren blev startet med en anden `--db` fil. |
| `-32602` "Failed to retrieve task: Task has expired" | Opgavens TTL på 15 minutter er udløbet. Start en ny opgave. |
| HTTP 400 med `-32020` | `Mcp-Name` stemmer ikke overens med `params.taskId`. Send opgaveanmodningsmodellerne fra `client.py`, som angiver headeren for dig. |
| `UnexpectedClaimedResult` | Du kaldte `session.call_tool` på et opgaveresultat uden `allow_claimed=True`. Brug `Client.call_tool`, eller videregiv `allow_claimed=True` og håndtér selv handle. |
| `test_fresh_capture_matches_the_committed_trace` fejler efter en SDK-opgradering | Sporet registrerer SDK'ets klientnavn og version. Generér det igen med `python -W error wire_trace.py` og gennemgå diffen. |

## Hvad dette erstatter

Specifikationen fra 2025-11-25 havde et eksperimentelt
[tasks-værktøj](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
i kerneprotokollen. Det brugte en `task` parameter i anmodningen, en blokerende
`tasks/result` metode og `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) flyttede
tasks ind i denne udvidelse og ændrede designet:

- Serveren beslutter for hver anmodning, om den skal returnere en opgave. Klienten erklærer blot
  at den kan håndtere en.
- `tasks/get` returnerer det endelige resultat direkte, så der ikke er nogen `tasks/result`.
- Der er ingen `tasks/list`, så én kalder ikke kan finde en anden kalders
  tasks.
- Input undervejs bruger `inputRequests` og `tasks/update`, de samme former
  som anmodninger med flere rundrejser.

Udvidelsen er ikke kompatibel på wire-niveau med den eksperimentelle version. Kopiér ikke
ældre `tasks/result` eller `tasks/list` eksempler ind i en aktuel
implementering. Serveren i dette lab besvarer begge metoder med `-32601` ikke fundet.
Dette lab er den praktiske opfølgning på afsnittet Tasks i

Dette lab er den praktiske opfølgning på afsnittet Tasks i
[avancerede protokolfunktioner](../mcp-protocol-features/README.md#logging-and-extensions),
som bevidst ikke reklamerer for Tasks. Se
[Beta-udvidelser](../mcp-beta-extensions/README.md).

## Begrænsninger

Disse dele blev ikke afprøvet. Betragt dem som **IKKE VERIFICERET**.

- Andre sprog. Kun Python-løsningen er dokumenteret her.
- Rigtig OAuth, TLS og netværkslyttere. HTTP-testene bruger en in-memory
  ASGI-transport og faste demotokens.
- `notifications/tasks` over `subscriptions/listen`. En server **KAN** sende
  opgavestatus på denne måde, men dette lab bruger kun polling.
- Begrænsning af hastigheden på serversiden for klienter, der poller hurtigere end
  `pollIntervalMs`.
- Routing efter `Mcp-Name` på tværs af flere serverinstanser.
- Svarene `-32601` svarene for `tasks/result` og `tasks/list` blev kontrolleret
  med en manuel anmodning, ikke med en test.

## Kildegrundlag

- [Oversigt over Tasks-udvidelsen](https://modelcontextprotocol.io/extensions/tasks/overview)
  og [oversigt over udvidelser](https://modelcontextprotocol.io/extensions/overview),
  som angiver betastadiet. Stadierne er defineret af
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks-specifikationen og skemaet, fastlåst til `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  og
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks-udvidelse](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  og [SEP-2133: Udvidelser](https://modelcontextprotocol.io/seps/2133-extensions).
- Core-sider fra 2026-07-28:
  [forhandling af udvidelser](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [fejlkoder](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  og [validering af Streamable HTTP-server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (installeret wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` håndtering),
  `mcp/server/request_state.py` (`authenticated_principal`), og
  `mcp_types/_types.py` (opgavetyper, der kun findes i versionen fra 2025-11-25).

Vend tilbage til [læringsforløbet for modulet](../README.md#lessons-and-sample-projects).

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
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->