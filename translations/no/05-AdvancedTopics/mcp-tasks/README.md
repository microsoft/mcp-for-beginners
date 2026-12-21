# Tasks-utvidelsen: returner en oppgave, ikke et promise

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Noen verktøykall tar lengre tid enn en klient bør vente. Med Tasks
kan en server svare med en `tools/call` med en oppgavehandle i stedet for
et resultat. Klienten lagrer denne handle-en, kobler fra og spør på nytt senere.
Den kan fortsatt spørre etter at den starter på nytt.

Tenk på en oppgave som en garderobebillett. Du leverer inn frakken og får en
billett i stedet for å vente ved skranken. Du kan gå, komme tilbake med bare
billetten og spørre om frakken er klar. Billetten beviser likevel ikke at
frakken er din, så garderobevakten kontrollerer fortsatt hvem du er.

> [!IMPORTANT]
> Tasks er en offisiell MCP- **utvidelse**, og ikke en del av kjerneprotokollen. Oversikten over
> [utvidelser](https://modelcontextprotocol.io/extensions/overview)
> oppgir den som **Beta**, på vei mot Core (sist kontrollert 2026-12-04; siden
> oppgir ingen dato for dette stadiet). Klienter og servere bruker den bare etter at
> de har forhandlet om den. Python SDK 2.3.0 har ingen innebygd Tasks-implementasjon.
> De eneste oppgavetypene er de eldre eksperimentelle typene fra 2025-11-25. Denne laben
> implementerer utvidelsens wire-kontrakt direkte ved hjelp av SDK-ens utvidelses-
> hooks: `Extension` og `MethodBinding` på serveren, og `ClientExtension`
> og `ResultClaim` på klienten.

## Læringsmål

- Aktiver `io.modelcontextprotocol/tasks` per forespørsel, og vis at en
  server aldri bruker Tasks for en klient som ikke har aktivert det.
- Håndter begge resultatformatene fra ett verktøy: et umiddelbart `CallToolResult` og
  et `CreateTaskResult` med `resultType: "task"`.
- Lagre en oppgavehandle, start klienten og serveren på nytt, og spør den samme
  handlen til oppgaven er fullført med `tasks/get`.
- Følg serverens foreslåtte `pollIntervalMs`, og bruk backoff
  med jitter når serveren ikke foreslår et intervall.
- Svar på en oppgaves forespørsel om inndata underveis med `tasks/update`.
- Les terminalresultater og feil, og behandle `tasks/cancel` som en forespørsel
  snarere enn en garanti.
- Avvis en oppgavehandle for en annen bruker.
- Bruk de generelle reglene for forhandling om utvidelser fra SEP-2133 på enhver
  utvidelse, ikke bare Tasks.

## Forkunnskaper

Fullfør [tilstandsløse forespørsler](../../03-GettingStarted/17-stateless-core/README.md),
[forespørsler med flere rundreiser](../../03-GettingStarted/18-multi-round-trip/README.md),
og [avanserte protokollfunksjoner](../mcp-protocol-features/README.md). Leksjonen om
forespørsler med flere rundreiser forklarer `inputRequests` og `inputResponses`, som
Tasks bruker på nytt.

| Språk | Kjøretid | Fastlåst SDK-versjon | Instruksjoner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-løsning](solution/python/README.md) |

Ingen skyeressurser eller modelllegitimasjon er nødvendig. Demonstrasjonen bruker
stdio-transporten. Testene kjører også serveren over Streamable HTTP, i
minnet, med to demonstrasjonsklienter. Beregn omtrent 60 til 75 minutter.

## Vit når du bør bruke en oppgave

Flere MCP-funksjoner handler om «dette tar en stund». De besvarer ulike
spørsmål.

| Mekanisme | Spørsmålet den besvarer | Hvor lenge den varer |
| --- | --- | --- |
| Fremdriftsvarsler | «Hvordan går det med denne forespørselen?» | Bare mens svarstrømmen for forespørselen er åpen. Se [avanserte protokollfunksjoner](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Abonnementer | «Si fra når katalogen endres.» | Bare mens en `subscriptions/listen` strøm er åpen. Se [abonnementer](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | «Jeg spør igjen senere.» | Serveren beholder oppgavens tilstand, slik at den overlever en frakobling, til TTL-en utløper. |
| Idempotensnøkkel eller operasjonsnøkkel | «Har du allerede gjort dette?» | Så lenge applikasjonen lagrer den. Dette er et valg i applikasjonsdesignet, ikke en MCP-funksjon. |

En idempotensnøkkel hindrer at et gjentatt kall gjentar en sideeffekt. En jobb-
ID som et verktøy returnerer som tekst, er bare innhold i et vanlig resultat. I begge
tilfellene kan ikke en generell MCP-klient spørre etter utfallet, og serveren
returnerer aldri `resultType: "task"`. Med Tasks definerer selve protokollen
handlen, spørremetoden, utvekslingen av inndata og terminaltilstandene, slik at
enhver klient som støtter utvidelsen, kan følge oppgaven.

## Forhandle om en utvidelse

Utvidelser følger de samme reglene uansett hvilken du bruker. Siden om
[versjonering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
sier:

- Utvidelsesidentifikatorer **MÅ** følge `_meta` reglene for nøkkelnavn, med et
  obligatorisk prefiks. En identifikator som `tasks` alene er ikke gyldig.
- Hvis den ene parten støtter en utvidelse og den andre ikke gjør det, må parten
  som støtter den, **MÅ** enten gå tilbake til kjerneprotokollens oppførsel eller avvise
  forespørselen med en passende feil.
- Utvidelser **BØR** dokumentere forventet reserveoppførsel.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) legger til at
leverandørprefikset **BØR** være et omvendt domenenavn, for eksempel
`io.modelcontextprotocol` eller `com.example`. Offisielle utvidelser bruker
`io.modelcontextprotocol` prefikset.

I 2026-07-28 finnes det ingen håndtrykking, så forhandling skjer ved hver forespørsel.
En klient erklærer utvidelsen i forespørselens `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Serveren annonserer samme identifikator under `capabilities.extensions` i
sitt `server/discover` resultat. Verdien `{}` betyr «støttes, ingen innstillinger».

Denne laben dokumenterer reserveoppførselen slik:

| Klienten erklærer ikke Tasks og kaller ... | Serveren ... | Hvorfor |
| --- | --- | --- |
| `generate_report` | Kjører rapporten synkront og returnerer et vanlig, fullført resultat. | Det fungerer å gå tilbake til kjerneprotokollen, så serveren håndterer dette på en smidig måte. |
| `generate_report` med `require_approval: true` | Returnerer feilen `-32021` med `data.requiredCapabilities.extensions`. | Godkjenning underveis krever en oppgave, så serveren må avvise forespørselen. |
| `tasks/get`, `tasks/update`, eller `tasks/cancel` | Returnerer feilen `-32021`. | Tasks-spesifikasjonen krever dette for klienter som ikke har erklært utvidelsen. |

SDK-en håndhever også prefiksregelen. Hvis du definerer en `Extension` underklasse med
en identifikator uten prefiks, utløses en `TypeError` så snart Python leser
klassen.

## Slik fungerer en oppgave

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

En oppgave er alltid i én av fem tilstander.

| Status | Terminal | Hva `tasks/get` inneholder |
| --- | --- | --- |
| `working` | Nei | `pollIntervalMs` når serveren foreslår et intervall |
| `input_required` | Nei | `inputRequests`, som inneholder alle utestående forespørsler |
| `completed` | Ja | `result`, resultatet av den opprinnelige forespørselen, også når det har `isError: true` |
| `failed` | Ja | `error`, JSON-RPC-feilen som avsluttet oppgaven |
| `cancelled` | Ja | Ingenting ekstra |

## Kjør laben

Konfigurer [Python-løsningen](solution/python/README.md), og kjør deretter dette fra
`solution/python`:

```powershell
python -W error client.py
```

Klienten starter tre separate serverprosesser over stdio. Alle tre bruker
den samme SQLite-filen. Du får utdata som dette:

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

| Utdata | Hva det viser |
| --- | --- |
| `protocolVersion` | Klienten og serveren brukte 2026-07-28. |
| `withoutExtension` | Uten aktivering returnerte det samme verktøyet et vanlig resultat. Ingen oppgave ble opprettet. |
| `approvalWithoutExtension` | Et kall som ikke kan fullføres uten en oppgave, ble avvist med `-32021`. |
| `handle` | Etter aktivering returnerte serveren en oppgavehandle. Klienten lagret den og koblet fra. |
| `input requested` | En ny klient, som kommuniserte med en ny serverprosess, spurte etter den lagrede handlen og fant ut at oppgaven krevde godkjenning. |
| `resumed` | Etter godkjenningen ble oppgaven fullført med den samme rapportteksten. |

### Les wire-sporet

En kjøring over Streamable HTTP er lagret i
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Det viser åtte utvekslinger: `server/discover`, den `tools/call` som returnerer en
oppgave, fire `tasks/get` forespørsler, en `tasks/update`og den endelige `tasks/get`.
Hver forespørsel inneholder `io.modelcontextprotocol/protocolVersion: 2026-07-28`
i `_meta`. Oppgave-ID-er er erstattet med `<taskId>`. Her er forespørselen som finner
oppgaven ventende på inndata:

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

Dette utdraget utelater noen felt, for eksempel `createdAt`, `ttlMs`,
forespørselens `requestedSchema`og serverens `_meta`. Legg merke til at
`tasks/get` resultatet bruker `resultType: "complete"`. Bare `CreateTaskResult`
fra `tools/call` bruker `"task"`.

Kjør `python -W error wire_trace.py --check`
fra `solution/python`.

## Kjenn reglene

Disse reglene kommer fra
[Tasks-spesifikasjonen](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
med mindre tabellen sier noe annet. Nøkkelordene samsvarer nøyaktig med spesifikasjonen.

| Regel | Nøkkelord | Hvor du ser det i laben | Kilde |
| --- | --- | --- | --- |
| En server returnerer `CreateTaskResult` til en klient som ikke inkluderte utvidelsen i den forespørselen | **MÅ IKKE** | `intercept_tool_call` kontrollerer først de erklærte utvidelsene i forespørselen. | [Kapasitetsforhandling][spec-negotiation] |
| En server returnerer `CreateTaskResult` etter eget skjønn, per forespørsel | **KAN** | `word_count` svarer alltid umiddelbart. `generate_report` returnerer en oppgave. | [Kapasitetsforhandling][spec-negotiation] |
| En klient som erklærer utvidelsen, er forberedt på å håndtere enten `CallToolResult` eller `CreateTaskResult` | **MÅ** | `TasksClientExtension` lover `resultType: "task"`. | [Kapasitetsforhandling][spec-negotiation] |
| En server som ikke kan betjene en klient som ikke erklærer utvidelsen, uten en oppgave, returnerer `-32021` og oppgir utvidelsen | **MÅ** | `require_approval` uten aktivering | [Kapasitetsforhandling][spec-negotiation] |
| `resultType` er `"task"` på `CreateTaskResult` og aldri på noe annet resultat | **MÅ**, **MÅ IKKE** | Handlene bruker `"task"`. `tasks/*` resultatene bruker `"complete"`. | [Polymorfe resultater][spec-polymorphic] |
| En server returnerer `CreateTaskResult` bare etter at oppgaven er opprettet varig | **MÅ IKKE** | SQLite-innsettingen bekreftes før handlen returneres. | [Opprettelse av oppgave][spec-creation] |
| Klienter følger `pollIntervalMs`, som kan endres mens en oppgave pågår | **BØR**, **KAN** | `TaskClient.wait` bruker det nyeste intervallet: 250 ms under arbeid, 1000 ms mens den venter på inndata. | [Oppgaveforespørsler][spec-polling] |
| Klienter lagrer oppgave-ID-er slik at forespørsler kan fortsette etter en omstart | **BØR** | `save_handle` og `load_handle` | [Oppgaveforespørsler][spec-polling] |
| For `input_required`, `inputRequests` inneholder alle utestående forespørsler | **MÅ** | `tasks/get` returnerer `approval-1` til den blir besvart. | [Oppgaveforespørsler][spec-polling] |
| Klienter behandler hver `inputRequests` oppføring som den tilsvarende frittstående forespørselen | **MÅ** | Standardpolicyen for svar, `decline_all`, avviser alt som en person ikke har gjennomgått. | [Forespørsler om oppgaveoppdatering][spec-update] |
| Hver `inputRequests` nøkkel er unik gjennom hele oppgavens levetid | **MÅ** | `approval-1` utstedes én gang. Klienten besvarer hver nøkkel én gang. | [Forespørsler om oppgaveoppdatering][spec-update] |
| En server bekrefter `tasks/update` med et tomt resultat og ignorerer nøkler som ikke er utestående | **MÅ**, **BØR** | Ukjente og gjentatte nøkler bekreftes, men har ingen effekt. | [Forespørsler om oppdatering av oppgaver][spec-update] |
| Kansellering bruker `tasks/cancel`, aldri `notifications/cancelled` | **MÅ IKKE** | `TaskClient.cancel` | [Kansellering av oppgaver][spec-cancel] |
| Etter en kanselleringsbekreftelse kan statusen fortsatt være `working` og kan ende i en annen tilstand enn `cancelled` | **KAN** | En oppgave som kjører, stopper ved neste trinn. En fullført oppgave forblir `completed`. | [Kansellering av oppgaver][spec-cancel] |
| `failed` brukes aldri for et verktøyresultat med `isError: true`. En mislykket oppgave inkluderer `error`, og bør inkludere `statusMessage` | **MÅ IKKE**, **MÅ**, **BØR** | En avslått godkjenning er `completed` med `isError`. En gjengivelsesfeil er `failed` med `-32603`. | [Feil under oppgavekjøring][spec-exec-errors] |
| Med Streamable HTTP angir klienten `Mcp-Name` til `params.taskId` for `tasks/get`, `tasks/update`, og `tasks/cancel` | **MÅ** | Forespørselsmodellene angir `name_param = "taskId"`, slik at SDK-en fyller ut headeren. | [Rutingheadere][spec-routing] |
| En ugyldig eller ukjent `taskId` returnerer `-32602` | **MÅ** for `tasks/get`, **BØR** for oppdatering og kansellering | Alle de tre metodene returnerer `-32602` «Failed to retrieve task: Task not found». | [Protokollfeil][spec-protocol-errors] |
| En klient som ikke har deklarert utvidelsen, og som sender `tasks/get`, `tasks/update`, eller `tasks/cancel` får `-32021` | **MÅ** | `_load` kaller SDK-ens `require_client_extension`. | [Protokollfeil][spec-protocol-errors] |
| Oppgave-ID-er har nok entropi til at en tredjepart ikke kan gjette dem | **MÅ** | `secrets.token_urlsafe(32)` | [Sikkerhetshensyn][spec-security] |
| En server autentiserer og autoriserer hver forespørsel om en oppgave | **MÅ** | Hver oppgave lagres med eieren sin og lastes bare inn for denne eieren. | [Sikkerhetshensyn][spec-security] |
| Etter TTL-en kan en server markere en oppgave som `failed` og slette den | **KAN** | Labben sletter en utløpt oppgave og returnerer `-32602` «Task has expired». | [Polling av oppgaver][spec-polling] |
| Over HTTP avviser en server en `Mcp-Name` header som ikke samsvarer med brødteksten, med HTTP 400 og `-32020` | **MÅ** (kjerne-) | `check_routing_header` | [Validering av Streamable HTTP-server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Praksis i denne labben

Disse valgene er ikke krav i spesifikasjonen. De er teknisk praksis som
gjør labben tryggere eller enklere å følge.

- **Samme feil for en annen innringers oppgave.** Spesifikasjonen krever en
  autorisasjonssjekk for hver forespørsel om en oppgave, men definerer ingen feil for en
  feil innringer. Labben returnerer den samme `-32602` «Task not found»-feilen som
  for en manglende oppgave, slik at en innringer ikke kan finne ut om en annens oppgave
  finnes.
- **Ventetid med jitter.** Når serveren foreslår et intervall,
  venter klienten så lenge pluss opptil 10 % tilfeldig jitter, noe som fordeler belastningen fra mange
  klienter. Uten et forslag øker ventetiden fra 1 sekund til maksimalt 30
  sekunder.
- **`Mcp-Name` validering for `tasks/*`.** Kjerneheader-tabellen angir
  `Mcp-Name` bare for `tools/call`, `resources/read`, og `prompts/get`, og
  SDK-en sjekker bare disse metodene. Siden Tasks-spesifikasjonen krever at klienter
  sender `Mcp-Name` for ruting, bruker labben regelen for validering av kjerne-Server
  også på `tasks/*` , slik at en ruter og serveren aldri er uenige om
  hvilken oppgave en forespørsel gjelder.
- **En lat arbeider.** Den simulerte rapporten går videre ett trinn hver gang
  oppgaven lastes inn, basert på klokken. Dette gjør testene deterministiske.
  En ekte server kjører arbeidet i bakgrunnen eller i en kø.
- **SQLite-lagring.** SQLite er nok til å bevise at en oppgave overlever en
  omstart. En utrulling med flere serverinstanser trenger delt lagring,
  eller ruting etter `Mcp-Name` til instansen som har oppgaven.
- **En lokal principal over stdio.** Stdio har ingen autentisering, så alle
  stdio-oppgaver tilhører den lokale brukeren. Over HTTP tilhører oppgaver den
  autentiserte innringeren.
- **Fastlåste demotoken.** HTTP-testene godtar `alice-token` og
  `bob-token`. En ekte server validerer tokenene som en autorisasjonsserver
  utsteder.

> [!WARNING]
> En oppgave-ID er ikke bevis på at innringeren har tillatelse til å se oppgaven. Spesifikasjonen
> lar en server behandle oppgave-ID-er som bærertoken for sin egen lagrede tilstand, men
> den krever fortsatt autentisering og autorisasjon for hver forespørsel om en oppgave.
> Knytt hver oppgave til innringeren som opprettet den.

## Forstå serveren

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) definerer én utvidelsesklasse.
`intercept_tool_call` kjører før SDK-ens vanlige verktøybehandling, slik at den kan
velge resultatformatet:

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
`MethodBinding` objekter som SDK-en bare tilbyr ved protokollversjon
2026-07-28. Alle oppgavemetodene laster inn oppgaven på samme måte, i denne rekkefølgen:

1. Kontroller at `Mcp-Name` samsvarer med `params.taskId` over HTTP.
2. Kontroller at denne forespørselen har deklarert utvidelsen.
3. Last bare inn oppgaven for innringeren som eier den.
4. Slett oppgaven og returner en feil hvis TTL-en er utløpt.
5. La det simulerte arbeidet gå frem til gjeldende tidspunkt.

`tasks/cancel` registrerer bare hensikten. En oppgave som kjører, stopper ved neste
trinngrense. En oppgave som venter på inndata, har ikke noe arbeid på gang, så den blir
kansellert umiddelbart. En oppgave som allerede er avsluttet, beholder terminaltilstanden sin.

Labben implementerer ikke `tasks/result` eller `tasks/list`. De tilhører
det eldre eksperimentelle Tasks-API-et og finnes ikke i utvidelsen.

## Forstå klienten

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) gir deg to måter å bruke en oppgave på.

- **Transparent.** `TasksClientExtension` deklarerer utvidelsen og henter
  resultater med `resultType: "task"`. `Client.call_tool` og poller deretter oppgaven
  for deg og returnerer det endelige `CallToolResult`, slik at koden din ser lik ut
  som et kall som ikke brukte en oppgave.
- **Eksplisitt.** `session.call_tool(..., allow_claimed=True)` returnerer den rå
  referansen. Lagre den, og send den senere til `TaskClient.wait`, som poller, besvarer
  hver inndataforespørsel én gang og returnerer terminaltilstanden.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` konverterer en terminal oppgave til det som `tools/call` ville blitt
returnert. Den utløser `MCPError` for `failed` og `TaskCancelledError` for
`cancelled`.

> [!NOTE]
> Demoen godkjenner inndataforespørselen automatisk, slik at den kan kjøres uten
> deg. I en ekte vert viser du forespørselen om informasjon til en person, akkurat som du ville gjort med en
> direkte `elicitation/create` forespørsel. En oppgave er ikke en kanal med høyere tillit.

## Kontroller oppførselen

Fra [`solution/python`](solution/python/README.md), kjør de 21 testene i
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

De fleste testene kontrollerer også et negativt tilfelle, slik at de feiler av riktig grunn hvis
oppførselen endres.

| Test | Hva den beviser |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Uten opt-in returnerer kallet et fullstendig resultat, og oppgavelageret forblir tomt. Det samme kallet med opt-in oppretter én oppgave. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, og `tasks/cancel` fra en klient som ikke har deklarert utvidelsen, returnerer `-32021` og oppgir utvidelsen. Den avviste kanselleringen har ingen effekt. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Et kall som ikke kan kjøres uten en oppgave, avvises, og ingen oppgave opprettes. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` annonserer utvidelsen ved 2026-07-28. En identifikator uten prefiks avvises. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | En klient som har valgt dette, får et umiddelbart resultat fra `word_count` og en oppgave fra `generate_report`. Ugyldige argumenter gir en verktøyfeil, ikke en oppgave. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` returnerer det endelige resultatet av en oppgave. |
| `test_task_survives_client_and_server_restart` | En ny server og en ny klient på samme SQLite-fil gjenopptar den lagrede referansen og fullfører oppgaven. Den lagrede referansen inneholder ingen eier. Et tomt lager returnerer «Task not found». |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Når jitter er slått av og en falsk klokke brukes, venter klienten nøyaktig de foreslåtte intervallene (250 ms, deretter 1000 ms mens den venter på inndata). Hver `tasks/*` forespørsel inneholder oppgave-ID-en i `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Praksis: jitter legger bare til tid og holder seg under 10 %. Uten et forslag dobles forsinkelsen opp til 30 sekunder. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | En feil eller manglende `Mcp-Name` gir HTTP 400 og `-32020`. Den riktige gir oppgaven. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` besvarer `approval-1`, og oppgaven gjenopptas og fullføres. Ukjente og gjentatte nøkler ignoreres. |
| `test_declined_input_completes_with_tool_error_not_failed` | En avslått godkjenning ender som `completed` med `isError: true`, ikke `failed`. |
| `test_completed_task_carries_the_tool_result` | En fullført oppgave inneholder verktøyresultatet. En oppgave som kjører, har ennå ikke noe resultat. |
| `test_failed_task_carries_the_json_rpc_error` | En mislykket oppgave inneholder `-32603` og en statusmelding. `final_result` utløser den. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Etter kanselleringsbekreftelsen er oppgaven fortsatt `working`. Den blir `cancelled` først kansellert etter neste trinn. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Kansellering av en avsluttet oppgave lar den forbli `completed`. En oppgave som venter på inndata, kanselleres umiddelbart. |
| `test_different_principal_is_denied_the_handle` | En annen innringer med riktig oppgave-ID får «Task not found» fra alle de tre oppgavemetodene. Eierens oppgave fullføres fortsatt. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Ukjente og utløpte oppgave-ID-er returnerer `-32602`, og en utløpt oppgave slettes. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Den registrerte sporingen sendte 2026-07-28 i hver forespørsel. En nedgradert versjon eller manglende `Mcp-Name` oppdages. |
| `test_fresh_capture_matches_the_committed_trace` | En ny innsamling samsvarer med den registrerte sporingen. |
| `test_documented_client_resumes_in_new_processes` | `client.py` kjører i ekte underprosesser, skriver ut rapporten som vises tidligere, og fjerner tilstandskatalogen sin. |

## Feilsøking

| Symptom | Årsak og løsning |
| --- | --- |
| `-32021` «Client did not declare required extension» | Forespørselen deklarerte ikke `io.modelcontextprotocol/tasks`. Send `extensions=[TasksClientExtension()]` til `Client`. Deklarasjonen gjelder per forespørsel, så hver oppgaveforespørsel må inkludere den. |
| `-32602` «Failed to retrieve task: Task not found» | ID-en er feil, oppgaven tilhører en annen innringer, eller serveren ble startet med en annen `--db` fil. |
| `-32602` «Failed to retrieve task: Task has expired» | Oppgavens TTL på 15 minutter har utløpt. Start en ny oppgave. |
| HTTP 400 med `-32020` | `Mcp-Name` samsvarer ikke med `params.taskId`. Send oppgaveforespørselsmodellene fra `client.py`, som angir headeren for deg. |
| `UnexpectedClaimedResult` | Du kalte `session.call_tool` på et oppgaveresultat uten `allow_claimed=True`. Bruk `Client.call_tool`, eller send `allow_claimed=True` og håndter referansen selv. |
| `test_fresh_capture_matches_the_committed_trace` mislykkes etter en SDK-oppgradering | Sporet registrerer SDK-ens klientnavn og versjon. Generer det på nytt med `python -W error wire_trace.py` og se gjennom diffen. |

## Hva dette erstatter

Spesifikasjonen fra 2025-11-25 hadde et eksperimentelt
[oppgaveverktøy](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
i kjerneprotokollen. Det brukte en `task` parameter i forespørselen, en blokkerende
`tasks/result` metode, og `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) flyttet
oppgaver inn i denne utvidelsen og endret utformingen:

- Serveren avgjør for hver forespørsel om den skal returnere en oppgave. Klienten bare
  oppgir at den kan håndtere en.
- `tasks/get` returnerer det endelige resultatet direkte, så det finnes ingen `tasks/result`.
- Det finnes ingen `tasks/list`, så én anroper kan ikke oppdage en annen anropers
  oppgaver.
- Inndata underveis bruker `inputRequests` og `tasks/update`, de samme formene
  som forespørsler med flere utvekslinger.

Utvidelsen er ikke trådkompatibel med den eksperimentelle versjonen. Ikke
kopier eldre `tasks/result` eller `tasks/list` eksempler inn i en gjeldende
implementasjon. Serveren i dette laboratoriet svarer på begge metodene med `-32601` Method
not found.

Dette laboratoriet er den praktiske oppfølgingen av avsnittet om Tasks i
[avanserte protokollfunksjoner](../mcp-protocol-features/README.md#logging-and-extensions),
som med hensikt ikke omtaler Tasks. For andre betautvidelser kan du se
[betautvidelser](../mcp-beta-extensions/README.md).

## Begrensninger

Disse delene ble ikke testet. Behandle dem som **UNVERIFIED**.

- Andre språk. Her er bare Python-løsningen dokumentert.
- Ekte OAuth, TLS og nettverkslyttere. HTTP-testene bruker en minnebasert
  ASGI-transport og faste demotoken.
- `notifications/tasks` via `subscriptions/listen`. En server **MAY** sende
  oppgavestatus på denne måten, men dette laboratoriet bruker bare polling.
- Begrensning av forespørselsfrekvens på serversiden for klienter som spør oftere enn
  `pollIntervalMs`.
- Ruting etter `Mcp-Name` på tvers av flere serverinstanser.
- Svarene `-32601` for `tasks/result` og `tasks/list` ble kontrollert
  med en manuell forespørsel, ikke med en test.

## Kildeproveniens

- [Oversikt over Tasks-utvidelsen](https://modelcontextprotocol.io/extensions/tasks/overview)
  og [oversikt over utvidelser](https://modelcontextprotocol.io/extensions/overview),
  som angir betastadiet. Stadiene er definert i
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks-spesifikasjonen og skjemaet, låst til `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  og
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks-utvidelsen](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  og [SEP-2133: Utvidelser](https://modelcontextprotocol.io/seps/2133-extensions).
- Core-sider fra 2026-07-28:
  [forhandling om utvidelser](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [feilkoder](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  og [validering av Streamable HTTP-server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (installert wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` håndtering),
  `mcp/server/request_state.py` (`authenticated_principal`), og
  `mcp_types/_types.py` (oppgavetypene som bare fantes 2025-11-25).

Gå tilbake til [læringsløypen for modulen](../README.md#lessons-and-sample-projects).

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
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->