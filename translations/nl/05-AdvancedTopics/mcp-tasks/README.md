# Tasks-extensie: geef een taak terug, geen promise

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sommige toolaanroepen duren langer dan een client zou moeten wachten. Met de
extensie kan een server antwoorden met een `tools/call` met een taakhendel in plaats van
een resultaat. Je client slaat die hendel op, verbreekt de verbinding en vraagt later opnieuw. Hij kan dit ook doen nadat hij opnieuw is opgestart.
Hij kan ook na een herstart opnieuw vragen.

Zie een taak als een garderobebon. Je geeft je jas af en krijgt een
bon in plaats van bij de balie te wachten. Je kunt weggaan, later terugkomen met alleen
de bon en vragen of je jas klaar is. De bon bewijst echter niet dat
de jas van jou is, dus de medewerker controleert nog steeds wie je bent.

> [!IMPORTANT]
> Tasks is een officiële MCP- **extensie**, en maakt geen deel uit van het kernprotocol. Het
> [overzicht van extensies](https://modelcontextprotocol.io/extensions/overview)
> vermeldt deze als **bèta**, op weg naar Core (gecontroleerd op 2026-12-04; de pagina
> vermeldt geen datum voor de fase). Clients en servers gebruiken deze alleen nadat
> ze erover hebben onderhandeld. Python SDK 2.3.0 heeft geen ingebouwde implementatie van Tasks.
> De enige taaktypen zijn de oudere experimentele varianten van 2025-11-25. Dit lab
> implementeert zelf het wire-contract van de extensie, met behulp van de extensie-
> hooks van de SDK: `Extension` en `MethodBinding` op de server, en `ClientExtension`
> en `ResultClaim` op de client.

## Leerdoelen

- Kies per aanvraag voor `io.modelcontextprotocol/tasks` en toon aan dat een
  server nooit Tasks gebruikt voor een client die zich niet heeft aangemeld.
- Verwerk beide resultaatvormen van één tool: een onmiddellijk `CallToolResult` resultaat
  en een `CreateTaskResult` met `resultType: "task"`.
- Sla een taakhendel op, start de client en server opnieuw en poll dezelfde
  hendel tot deze is voltooid met `tasks/get`.
- Houd rekening met de door de server voorgestelde `pollIntervalMs`en gebruik een exponentiële wachttijd met jitter als de server er geen voorstelt
  met jitter als de server er geen voorstelt.
- Beantwoord een invoerverzoek tijdens een taak met `tasks/update`.
- Lees terminale resultaten en fouten, en behandel `tasks/cancel` als een verzoek
  in plaats van een garantie.
- Weiger een taakhendel aan een andere aanroeper.
- Pas de algemene regels voor extensieonderhandeling uit SEP-2133 toe op elke
  extensie, niet alleen op Tasks.

## Vereisten

Voltooi [stateless aanvragen](../../03-GettingStarted/17-stateless-core/README.md),
[aanvragen met meerdere heen-en-teruguitwisselingen](../../03-GettingStarted/18-multi-round-trip/README.md),
en [geavanceerde protocolfuncties](../mcp-protocol-features/README.md). De
les over aanvragen met meerdere heen-en-teruguitwisselingen legt `inputRequests` en `inputResponses`uit, die
Tasks opnieuw gebruikt.

| Taal | Runtime | Vastgezette SDK | Instructies |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-oplossing](solution/python/README.md) |

Er zijn geen cloudresources of modelreferenties nodig. De demo gebruikt het
stdio-transport. De tests voeren de server ook uit via Streamable HTTP, in
het geheugen, met twee demo-aanroepers. Reken op ongeveer 60 tot 75 minuten.

## Wanneer gebruik je een taak?

Verschillende MCP-functies gaan over 'dit duurt even'. Ze beantwoorden verschillende
vragen.

| Mechanisme | De vraag die het beantwoordt | Hoe lang het duurt |
| --- | --- | --- |
| Voortgangsmeldingen | 'Hoe verloopt deze aanvraag?' | Alleen zolang de antwoordstream van de aanvraag open is. Zie [geavanceerde protocolfuncties](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Abonnementen | 'Laat me weten wanneer de catalogus verandert.' | Alleen zolang een `subscriptions/listen` stream open is. Zie [abonnementen](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | 'Ik vraag het later opnieuw.' | De server bewaart de status van de taak, zodat deze een verbroken verbinding overleeft, totdat de TTL verloopt. |
| Idempotentiesleutel of bewerkingssleutel | 'Heb je dit al gedaan?' | Zolang je toepassing deze opslaat. Dit is een ontwerpkeuze voor de toepassing, geen MCP-functie. |

Een idempotentiesleutel voorkomt dat een opnieuw verzonden aanroep een neveneffect herhaalt. Een taak-
ID die een tool als tekst teruggeeft, is gewoon inhoud in een normaal resultaat. In beide
gevallen kan een generieke MCP-client de uitkomst niet pollen en geeft de server nooit
terug `resultType: "task"`. Met Tasks definieert het protocol zelf de
hendel, de pollmethode, de gegevensuitwisseling en de terminale statussen, zodat
elke client die de extensie ondersteunt de taak kan volgen.

## Een extensie onderhandelen

Extensies volgen dezelfde regels, ongeacht welke je gebruikt. De pagina over
[versiebeheer](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
zegt:

- Extensie-identificatoren **MOETEN** de `_meta` naamgevingsregels voor sleutels volgen, met een
  verplicht voorvoegsel. Een identificator zoals `tasks` is op zichzelf niet geldig.
- Als de ene partij een extensie ondersteunt en de andere niet, moet de ondersteunende
  partij **OFWEL** terugvallen op het gedrag van het kernprotocol, OFWEL de
  aanvraag afwijzen met een passende foutmelding.
- Extensies **BEHOREN** hun verwachte terugvalgedrag te documenteren.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) voegt daaraan toe dat
het leveranciersvoorvoegsel **BEHOORT** een omgekeerde domeinnaam te zijn, zoals
`io.modelcontextprotocol` of `com.example`. Officiële extensies gebruiken het
`io.modelcontextprotocol` voorvoegsel.

In 2026-07-28 is er geen handshake, dus vindt onderhandeling bij elke aanvraag plaats.
Een client declareert de extensie in de aanvraag- `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

De server adverteert dezelfde identificator onder `capabilities.extensions` in
zijn `server/discover` resultaat. De waarde `{}` betekent 'ondersteund, geen instellingen'.

Dit lab documenteert de terugval als volgt:

| De client declareert Tasks niet en roept ... aan | De server ... | Waarom |
| --- | --- | --- |
| `generate_report` | Voert het rapport synchroon uit en geeft een normaal, voltooid resultaat terug. | Terugvallen op het kernprotocol werkt, dus de server blijft zich correct gedragen. |
| `generate_report` met `require_approval: true` | Geeft fout `-32021` met `data.requiredCapabilities.extensions`. | Voor goedkeuring tijdens de uitvoering is een taak nodig, dus moet de server de aanvraag afwijzen. |
| `tasks/get`, `tasks/update`, of `tasks/cancel` | Geeft fout `-32021`. | De Tasks-specificatie vereist dit voor clients die de extensie niet hebben gedeclareerd. |

De SDK handhaaft ook de regel voor voorvoegsels. Een `Extension` subklasse definiëren met een
identificator zonder voorvoegsel veroorzaakt een `TypeError` zodra Python de
klasse inleest.

## Hoe een taak werkt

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

Een taak heeft altijd een van vijf statussen.

| Status | Terminal | Wat `tasks/get` bevat |
| --- | --- | --- |
| `working` | Nee | `pollIntervalMs` wanneer de server er een voorstelt |
| `input_required` | Nee | `inputRequests`, met elk uitstaand verzoek |
| `completed` | Ja | `result`, het resultaat van de oorspronkelijke aanvraag, ook wanneer dit `isError: true` |
| `failed` | Ja | `error`, de JSON-RPC-fout die de taak heeft beëindigd |
| `cancelled` | Ja | Niets extra's |

## Het lab uitvoeren

Stel de [Python-oplossing](solution/python/README.md)in en voer dit vervolgens uit vanuit
`solution/python`:

```powershell
python -W error client.py
```

De client start drie afzonderlijke serverprocessen via stdio. Alle drie gebruiken
hetzelfde SQLite-bestand. Je ziet uitvoer zoals deze:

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

| Uitvoer | Wat het laat zien |
| --- | --- |
| `protocolVersion` | De client en server gebruikten 2026-07-28. |
| `withoutExtension` | Zonder aanmelding gaf dezelfde tool een normaal resultaat terug. Er werd geen taak aangemaakt. |
| `approvalWithoutExtension` | Een aanroep die niet kan worden voltooid zonder taak werd afgewezen met `-32021`. |
| `handle` | Na aanmelding gaf de server een taakhendel terug. De client sloeg deze op en verbrak de verbinding. |
| `input requested` | Een nieuwe client, in verbinding met een nieuw serverproces, pollde de opgeslagen hendel en ontdekte dat de taak goedkeuring nodig had. |
| `resumed` | Na de goedkeuring werd de taak voltooid met dezelfde rapporttekst. |

### Het wire-trace lezen

Een uitvoering via Streamable HTTP is opgeslagen in
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Het toont acht uitwisselingen: `server/discover`, de `tools/call` die een
taak teruggeeft, vier `tasks/get` polls, een `tasks/update`en de uiteindelijke `tasks/get`.
Elke aanvraag bevat `io.modelcontextprotocol/protocolVersion: 2026-07-28`
in `_meta`. Taak-ID's zijn vervangen door `<taskId>`. Dit is de poll waarbij wordt ontdekt dat
de taak op invoer wacht:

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

Dit fragment laat enkele velden weg, zoals `createdAt`, `ttlMs`, de
van de elicitation `requestedSchema`en de `_meta`van de server. Merk op dat het
`tasks/get` resultaat `resultType: "complete"`gebruikt. Alleen de `CreateTaskResult`
van `tools/call` gebruikt `"task"`.

Voer uit om het vastgelegde trace te controleren `python -W error wire_trace.py --check`
vanuit `solution/python`.

## Ken de regels

Deze regels komen uit de
[Tasks-specificatie](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
tenzij de tabel iets anders vermeldt. De sleutelwoorden komen exact overeen met de specificatie.

| Regel | Sleutelwoord | Waar je dit in het lab ziet | Bron |
| --- | --- | --- | --- |
| Een server geeft `CreateTaskResult` terug aan een client die de extensie niet voor die aanvraag heeft opgenomen | **MAG NIET** | `intercept_tool_call` controleert eerst de gedeclareerde extensies van de aanvraag. | [Capaciteitsonderhandeling][spec-negotiation] |
| Een server geeft `CreateTaskResult` naar eigen inzicht, per aanvraag terug | **MAG** | `word_count` antwoordt altijd direct. `generate_report` geeft een taak terug. | [Capaciteitsonderhandeling][spec-negotiation] |
| Een client die de extensie declareert, is voorbereid op zowel `CallToolResult` als `CreateTaskResult` | **MOET** | `TasksClientExtension` claimt `resultType: "task"`. | [Capaciteitsonderhandeling][spec-negotiation] |
| Een server die een client zonder declaratie niet kan bedienen zonder taak, geeft `-32021` terug en noemt de extensie | **MOET** | `require_approval` zonder aanmelding | [Capaciteitsonderhandeling][spec-negotiation] |
| `resultType` staat `"task"` op `CreateTaskResult` en nooit op een ander resultaat | **MOET**, **MAG NIET** | Hendels gebruiken `"task"`. `tasks/*` resultaten gebruiken `"complete"`. | [Polymorfe resultaten][spec-polymorphic] |
| Een server geeft `CreateTaskResult` alleen terug nadat de taak duurzaam is aangemaakt | **MAG NIET** | De SQLite-invoeging wordt vastgelegd voordat de hendel wordt teruggegeven. | [Taak aanmaken][spec-creation] |
| Clients respecteren `pollIntervalMs`, die tijdens een taak kan veranderen | **BEHOORT**, **MAG** | `TaskClient.wait` gebruikt het nieuwste interval: 250 ms tijdens verwerking, 1000 ms tijdens wachten op invoer. | [Taak pollen][spec-polling] |
| Clients bewaren taak-ID's zodat het pollen na een herstart kan worden hervat | **BEHOORT** | `save_handle` en `load_handle` | [Taak pollen][spec-polling] |
| Voor `input_required`, `inputRequests` bevat elk uitstaand verzoek | **MOET** | `tasks/get` geeft `approval-1` terug totdat het is beantwoord. | [Taak pollen][spec-polling] |
| Clients behandelen elke `inputRequests` vermelding als het overeenkomstige zelfstandige verzoek | **MOET** | Het standaardantwoordbeleid, `decline_all`weigert alles wat een persoon niet heeft gecontroleerd. | [Taakupdateverzoeken][spec-update] |
| Elke `inputRequests` sleutel is uniek gedurende de levensduur van de taak | **MOET** | `approval-1` wordt eenmaal uitgegeven. De client beantwoordt elke sleutel één keer. | [Taakupdateverzoeken][spec-update] |
| Een server bevestigt `tasks/update` met een leeg resultaat en negeert sleutels die niet openstaan | **MOET**, **ZOU MOETEN** | Onbekende en herhaalde sleutels worden bevestigd maar hebben geen effect. | [Verzoeken voor taakupdates][spec-update] |
| Annulering gebruikt `tasks/cancel`, nooit `notifications/cancelled` | **MAG NIET** | `TaskClient.cancel` | [Taakannulering][spec-cancel] |
| Na een annuleringsbevestiging kan de status `working` blijven en kan deze eindigen in een andere status dan `cancelled` | **MAG** | Een actieve taak stopt bij de volgende stap. Een voltooide taak blijft `completed`. | [Taakannulering][spec-cancel] |
| `failed` wordt nooit gebruikt voor een toolresultaat met `isError: true`. Een mislukte taak bevat `error`, en zou moeten bevatten `statusMessage` | **MAG NIET**, **MOET**, **ZOU MOETEN** | Een afgewezen goedkeuring is `completed` met `isError`. Een rendererfout is `failed` met `-32603`. | [Fouten bij taakuitvoering][spec-exec-errors] |
| Bij Streamable HTTP stelt de client `Mcp-Name` in op `params.taskId` voor `tasks/get`, `tasks/update`, en `tasks/cancel` | **MOET** | De requestmodellen stellen `name_param = "taskId"`in, zodat de SDK de header invult. | [Routeringsheaders][spec-routing] |
| Een ongeldige of onbekende `taskId` geeft `-32602` | **MOET** voor `tasks/get`, **ZOU MOETEN** voor update en annulering | Alle drie methoden geven terug `-32602` "Failed to retrieve task: Task not found". | [Protocolfouten][spec-protocol-errors] |
| Een client die de extensie niet heeft gedeclareerd en `tasks/get`, `tasks/update`, of `tasks/cancel` verstuurd, krijgt `-32021` | **MOET** | `_load` roept de `require_client_extension`. | [Protocolfouten][spec-protocol-errors] |
| Taak-ID's hebben voldoende entropie zodat een derde ze niet kan raden | **MOET** | `secrets.token_urlsafe(32)` | [Beveiligingsoverwegingen][spec-security] |
| Een server verifieert en autoriseert elk taakverzoek | **MOET** | Elke taak wordt opgeslagen met de eigenaar ervan en alleen voor die eigenaar geladen. | [Beveiligingsoverwegingen][spec-security] |
| Na de TTL kan een server een taak markeren als `failed` en deze verwijderen | **MAG** | Het lab verwijdert een verlopen taak en geeft terug `-32602` "Task has expired". | [Taakpolling][spec-polling] |
| Bij HTTP weigert een server een `Mcp-Name` header die niet overeenkomt met de body met HTTP 400 en `-32020` | **MOET** (core) | `check_routing_header` | [Validatie van Streamable HTTP-server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Oefenen in dit lab

Deze keuzes zijn geen vereisten van de specificatie. Het zijn technische werkwijzen die
het lab veiliger maken of makkelijker te volgen.

- **Dezelfde fout voor de taak van een andere aanroeper.** De specificatie vereist een
  autorisatiecontrole bij elk taakverzoek, maar definieert geen fout voor een
  verkeerde aanroeper. Het lab geeft dezelfde `-32602` fout "Task not found" terug als
  voor een ontbrekende taak, zodat een aanroeper niet kan ontdekken of de taak van iemand anders
  bestaat.
- **Exponentiële wachttijd met jitter.** Wanneer de server een interval voorstelt, wacht de client
  die tijd plus maximaal 10% willekeurige jitter, waardoor veel
  clients gespreid worden. Zonder voorstel verhoogt de wachttijd van 1 seconde tot maximaal 30
  seconden.
- **`Mcp-Name` validatie voor `tasks/*`.** De tabel met core-headers vermeldt
  `Mcp-Name` alleen voor `tools/call`, `resources/read`, en `prompts/get`, en
  de SDK controleert alleen die methoden. Omdat de Tasks-specificatie clients
  laat versturen `Mcp-Name` voor routering, past het lab de core Server Validation-regel
  ook toe op `tasks/*` , zodat een router en de server het nooit oneens zijn over
  voor welke taak een verzoek is.
- **Een luie worker.** Het gesimuleerde rapport gaat telkens één stap vooruit wanneer de
  taak wordt geladen, op basis van de klok. Zo blijven de tests deterministisch.
  Een echte server voert het werk op de achtergrond of in een wachtrij uit.
- **SQLite-opslag.** SQLite volstaat om aan te tonen dat een taak een
  herstart overleeft. Een implementatie met meerdere serverinstanties heeft gedeelde opslag nodig,
  of routering op basis van `Mcp-Name` naar de instantie die de taak bevat.
- **Een lokale principal via stdio.** Stdio heeft geen authenticatie, dus elke
  stdio-taak behoort toe aan de lokale gebruiker. Via HTTP behoren taken toe aan de
  geauthenticeerde aanroeper.
- **Vaste demotokens.** De HTTP-tests accepteren `alice-token` en
  `bob-token`. Een echte server valideert tokens die een
  autorisatieserver verstrekt.

> [!WARNING]
> Een taak-ID bewijst niet dat de aanroeper de taak mag bekijken. De specificatie
> staat een server toe taak-ID's te behandelen als bearer tokens voor de eigen opgeslagen status, maar
> vereist nog steeds een authenticatie- en autorisatiecontrole bij elk taak-
> verzoek. Koppel elke taak aan de aanroeper die deze heeft aangemaakt.

## De server begrijpen

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) definieert één extensieklasse.
`intercept_tool_call` wordt uitgevoerd vóór de normale toolafhandeling van de SDK, zodat deze
de resultaatvorm kan kiezen:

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

`methods()` registreert `tasks/get`, `tasks/update`, en `tasks/cancel` als
`MethodBinding` objecten die de SDK alleen aanbiedt bij protocolversie
2026-07-28. Elke taakmethode laadt de taak op dezelfde manier, in deze volgorde:

1. Controleer of `Mcp-Name` overeenkomt met `params.taskId` via HTTP.
2. Controleer of dit verzoek de extensie heeft gedeclareerd.
3. Laad de taak alleen voor de aanroeper die eigenaar is.
4. Verwijder de taak en geef een fout terug als de TTL is verstreken.
5. Breng het gesimuleerde werk vooruit tot de huidige tijd.

`tasks/cancel` registreert alleen de intentie. Een actieve taak stopt bij de volgende
stapgrens. Een taak die op invoer wacht, heeft geen werk in uitvoering, dus wordt deze
meteen geannuleerd. Een taak die al is beëindigd, behoudt de terminale status.

Het lab implementeert `tasks/result` of `tasks/list`niet. Die horen bij de
oudere experimentele Tasks-API en bestaan niet in de extensie.

## De client begrijpen

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) biedt twee manieren om een taak te gebruiken.

- **Transparant.** `TasksClientExtension` declareert de extensie en claimt
  resultaten met `resultType: "task"`. `Client.call_tool` pollt vervolgens de taak
  voor je en geeft het uiteindelijke `CallToolResult`terug, zodat je code er hetzelfde uitziet
  als een aanroep zonder taak.
- **Expliciet.** `session.call_tool(..., allow_claimed=True)` geeft de ruwe
  handle terug. Sla deze op en geef hem later door aan `TaskClient.wait`, die pollt, elke invoeraanvraag eenmaal beantwoordt en
  de terminale status teruggeeft.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` zet een terminale taak om in wat `tools/call` zou zijn
teruggegeven. Het werpt `MCPError` voor `failed` en `TaskCancelledError` voor
`cancelled`.

> [!NOTE]
> De demo keurt het invoerverzoek automatisch goed, zodat deze zonder
> jou kan worden uitgevoerd. Toon in een echte host de elicitation aan een persoon, net zoals je dat zou doen bij een
> directe `elicitation/create` aanvraag. Een taak is geen kanaal met een hoger vertrouwensniveau.

## Het gedrag verifiëren

Voer vanuit [`solution/python`](solution/python/README.md)de 21 tests in uit
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

De meeste tests controleren ook een negatief geval, zodat ze om de juiste reden mislukken als
het gedrag niet werkt.

| Test | Wat dit aantoont |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Zonder opt-in geeft de aanroep een volledig resultaat terug en blijft de taakopslag leeg. Dezelfde aanroep met opt-in maakt één taak aan. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, en `tasks/cancel` van een client die de extensie niet heeft gedeclareerd geven terug `-32021` en noemen de extensie. De geweigerde annulering heeft geen effect. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Een aanroep die niet zonder een taak kan worden uitgevoerd, wordt geweigerd en er wordt geen taak aangemaakt. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` adverteert de extensie op 2026-07-28. Een identifier zonder prefix wordt geweigerd. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Een client die zich heeft aangemeld, krijgt onmiddellijk een resultaat van `word_count` en een taak van `generate_report`. Ongeldige argumenten geven een toolfout terug, geen taak. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` geeft het eindresultaat van een taak terug. |
| `test_task_survives_client_and_server_restart` | Een nieuwe server en een nieuwe client op hetzelfde SQLite-bestand hervatten de opgeslagen handle tot voltooiing. De opgeslagen handle bevat geen eigenaar. Een lege opslag geeft "Task not found" terug. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Met jitter uitgeschakeld en een nepklok wacht de client precies de voorgestelde intervallen (250 ms en vervolgens 1000 ms tijdens het wachten op invoer). Elk `tasks/*` verzoek bevat de taak-ID in `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Werkwijze: jitter voegt alleen tijd toe en blijft onder 10%. Zonder voorstel verdubbelt de vertraging tot maximaal 30 seconden. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Een onjuiste of ontbrekende `Mcp-Name` geeft HTTP 400 en `-32020`. De juiste geeft de taak terug. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` beantwoordt `approval-1`, waarna de taak wordt hervat en voltooid. Onbekende en herhaalde sleutels worden genegeerd. |
| `test_declined_input_completes_with_tool_error_not_failed` | Een afgewezen goedkeuring eindigt als `completed` met `isError: true`, niet als `failed`. |
| `test_completed_task_carries_the_tool_result` | Een voltooide taak bevat het toolresultaat. Een actieve taak heeft nog geen resultaat. |
| `test_failed_task_carries_the_json_rpc_error` | Een mislukte taak bevat `-32603` en een statusbericht. `final_result` werpt deze op. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Na de annuleringsbevestiging is de taak nog steeds `working`. Pas `cancelled` na de volgende stap. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Het annuleren van een voltooide taak laat deze `completed`. Een taak die op invoer wacht, wordt meteen geannuleerd. |
| `test_different_principal_is_denied_the_handle` | Een andere aanroeper met de juiste taak-ID krijgt "Task not found" van alle drie taakmethoden. De taak van de eigenaar wordt nog steeds voltooid. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Onbekende en verlopen taak-ID's geven terug `-32602`, en een verlopen taak wordt verwijderd. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | De vastgelegde trace stuurde 2026-07-28 mee bij elk verzoek. Een verlaagde versie of een ontbrekende `Mcp-Name` wordt gedetecteerd. |
| `test_fresh_capture_matches_the_committed_trace` | Een nieuwe capture komt overeen met de vastgelegde trace. |
| `test_documented_client_resumes_in_new_processes` | `client.py` wordt uitgevoerd in echte subprocessen, drukt het eerder getoonde rapport af en verwijdert de statusmap. |

## Problemen oplossen

| Symptoom | Oorzaak en oplossing |
| --- | --- |
| `-32021` "Client did not declare required extension" | Het verzoek heeft niet gedeclareerd `io.modelcontextprotocol/tasks`. Geef `extensions=[TasksClientExtension()]` door aan `Client`. De declaratie geldt per verzoek, dus elk taakverzoek moet deze bevatten. |
| `-32602` "Failed to retrieve task: Task not found" | De ID is onjuist, de taak behoort toe aan een andere aanroeper of de server is gestart met een ander `--db` bestand. |
| `-32602` "Failed to retrieve task: Task has expired" | De TTL van 15 minuten van de taak is verstreken. Start een nieuwe taak. |
| HTTP 400 met `-32020` | `Mcp-Name` komt niet overeen met `params.taskId`. Verstuur de taakrequestmodellen uit `client.py`, die de header voor je instellen. |
| `UnexpectedClaimedResult` | Je hebt aangeroepen `session.call_tool` op een taakresultaat zonder `allow_claimed=True`. Gebruik `Client.call_tool`, of geef `allow_claimed=True` door en verwerk de handle zelf. |
| `test_fresh_capture_matches_the_committed_trace` mislukt na een SDK-upgrade | De trace registreert de clientnaam en versie van de SDK. Genereer deze opnieuw met `python -W error wire_trace.py` en controleer de diff. |

## Wat dit vervangt

De specificatie van 2025-11-25 bevatte een experimenteel
[hulpprogramma voor tasks](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
in het kernprotocol. Het gebruikte een `task` parameter in het verzoek, een blokkerende
`tasks/result` methode, en `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) verplaatste
tasks naar deze extensie en wijzigde het ontwerp:

- De server bepaalt per verzoek of er een taak wordt teruggegeven. De client geeft alleen
  aan dat deze er een kan afhandelen.
- `tasks/get` retourneert het eindresultaat inline, dus er is geen `tasks/result`.
- Er is geen `tasks/list`, zodat de ene aanroeper de
  taken van een andere kan ontdekken.
- Invoer tijdens de uitvoering gebruikt `inputRequests` en `tasks/update`, dezelfde vormen
  als verzoeken met meerdere roundtrips.

De extensie is niet wire-compatible met de experimentele versie. Kopieer geen
oudere `tasks/result` of `tasks/list` voorbeelden naar een actuele
implementatie. De server van dit lab beantwoordt beide methoden met `-32601` Methode
niet gevonden.

Dit lab is de praktische opvolger van de alinea over Tasks in
[geavanceerde protocolfuncties](../mcp-protocol-features/README.md#logging-and-extensions),
waarin Tasks bewust niet wordt aangekondigd. Zie voor andere Beta-extensies
[Beta-extensies](../mcp-beta-extensions/README.md).

## Beperkingen

Deze onderdelen zijn niet getest. Beschouw ze als **NIET GEVERIFIEERD**.

- Andere talen. Alleen de Python-oplossing is hier gedocumenteerd.
- Echte OAuth, TLS en netwerklisteners. De HTTP-tests gebruiken een in-memory
  ASGI-transport en vaste demotokens.
- `notifications/tasks` via `subscriptions/listen`. Een server **MAG** pushen
  de taakstatus op deze manier, maar dit lab pollt alleen.
- Beperking door de server van clients die vaker pollen dan
  `pollIntervalMs`.
- Routering op `Mcp-Name` over meerdere serverinstanties.
- De `-32601` reacties voor `tasks/result` en `tasks/list` zijn gecontroleerd
  met een handmatig verzoek, niet met een test.

## Herkomst van de bron

- [Overzicht van de Tasks-extensie](https://modelcontextprotocol.io/extensions/tasks/overview)
  en [overzicht van extensies](https://modelcontextprotocol.io/extensions/overview),
  dat de Beta-fase aangeeft. Fasen zijn gedefinieerd door
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks-specificatie en schema, vastgezet op `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  en
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks-extensie](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  en [SEP-2133: Extensies](https://modelcontextprotocol.io/seps/2133-extensions).
- Core-pagina's van 2026-07-28:
  [onderhandeling over extensies](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [foutcodes](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  en [validatie van de Streamable HTTP-server](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (geïnstalleerde wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` afhandeling),
  `mcp/server/request_state.py` (`authenticated_principal`), en
  `mcp_types/_types.py` (de taaktypen die alleen in 2025-11-25 voorkwamen).

Terug naar het [leertraject van de module](../README.md#lessons-and-sample-projects).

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
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->