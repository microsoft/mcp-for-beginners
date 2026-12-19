# Sikre gentagelser for MCP-værktøjer: Et mønster med et pålidelighedssidevognsmodul

Et manglende svar betyder ikke, at handlingen mangler. Et værktøj til supportsager
kan oprette en sag `T-0001` og derefter miste forbindelsen, før klienten ser
resultatet. Hvis klienten gentager blindt, kan den oprette `T-0002`.

Denne lektion viser, hvordan du genkender dette usikre udfald, bevarer én stabil
identitet for den tilsigtede handling og kontrollerer sagsystemet, før du prøver
igen. Den medfølgende Python-øvelse kører lokalt med standardbiblioteket
og SQLite.

> Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemniveau. **Tid:** 60–120 minutter, eksklusive opsætning og downloads.
Denne valgfrie gren følger [bedste praksis for MCP-udvikling](../README.md);
fuldføre opslaget i dokumentationen først. Du bør være fortrolig med at læse Python,
køre kommandoer og genkende MCP-værktøjer og JSON-objekter. Du behøver ingen cloud-konto
eller API-nøgle til en model.

## Læringsmål

Efter denne lektion kan du:

- Forklare, hvorfor et tabt svar ikke beviser, at en skrivehandling mislykkedes.
- Skelne mellem en operationsnøgle og et anmodnings-, opgave- eller sags-id.
- Bruge de medfølgende tests til at sammenligne en blind gentagelse med en beskyttet gentagelse.
- Afgøre, hvornår et resultat skal afstemmes, og hvornår du i stedet skal stoppe med at gentage.
- Skelne protokolgendannelse for opgaver, abonnementer og statusmeddelelser fra
  din egen gendannelse med et sidevognsmodul.

## Hvorfor et timeout betyder »ukendt udfald«

Antag, at klienten kalder `create_support_ticket` med operationsnøglen
`op-login-ticket-0001`. En operationsnøgle er en stabil identifikator for én
tilsigtet handling, som genbruges, hvis handlingen skal gentages:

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

Forbindelsen afbrydes, efter at sagen er gemt, men før resultatet ankommer.
Klienten ved kun, at svaret mangler. Den ved ikke, om
sagen mangler. Genbrug af operationsnøglen gør det muligt for værktøjet at finde og returnere
`T-0001` i stedet for at oprette `T-0002`.

## Hvad et pålidelighedssidevognsmodul gør

Et pålidelighedssidevognsmodul er programkode, der opbevarer gendannelsestilstand omkring et
værktøj. Det kan være et bibliotek, middleware, en databasebaseret tjeneste eller blot
en del af værktøjets implementering. Det behøver ikke at være en separat proces,
og det er ikke en funktion i MCP-protokollen.

Sidevognsmodulet har fire opgaver:

1. gemme den tilsigtede handling, før der kaldes på det eksterne system;
2. lade kun én arbejder gøre krav på handlingen;
3. huske tilstrækkelig tilstand til at kunne gendanne efter et nedbrud; og
4. kontrollere det eksterne system, når udfaldet er usikkert.

I MCP `2026-07-28`har MCP ingen
protokolsession, så operationsnøglen er et almindeligt værktøjsargument
understøttet af vedvarende applikationstilstand. Det samme mønster fungerer også med tidligere
MCP-versioner.

## Fire id'er, der løser forskellige problemer

Disse identifikatorer hænger sammen, men kan ikke bruges i flæng:

| Identifikator | Hvad den identificerer | Overlever en gentagelse? |
| --- | --- | --- |
| JSON-RPC-id | Én anmodning og ét svar | Nej; brug et nyt anmodnings-id |
| MCP-opgave-id | Én langvarig opgave | Ja; behold det til polling |
| Operationsnøgle | Én tilsigtet handling | Ja; genbrug den til handlingen |
| Sags-id | Det gemte resultat | Ja; returnér det efter verifikation |

Statusmeddelelser og sporingskontekst hjælper dig med at overvåge en anmodning.
Annullering anmoder om, at arbejdet stoppes. Intet af dette forhindrer en dubletsag.

## Byg beskyttelsen

Opret operationsnøglen før det første værktøjskald, og gem den sammen med
arbejdsgangen. Hvert forsøg på at oprette den samme tilsigtede sag bruger den samme nøgle:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

En anden tilsigtet sag får en ny nøgle. I produktion skal du generere en uigennemsigtig,
umulig at gætte værdi i stedet for at placere kundedata i nøglen.

Her er et foreslået MCP-værktøjsdefinition for en adapter omkring hjælperen.
Øvelsen nedenfor kalder almindelige Python-metoder: den registrerer ikke denne
definition, validerer ikke disse skemaer og eksponerer ikke et MCP-wire-endpoint.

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

Den godkendte opkalderidentitet kommer fra serverkontekst, ikke fra
modelleveret værktøjsinput. Afgræns hver gemt operation til:

- den pågældende opkalder, lejer eller tjenestekonto;
- værktøjets navn og version; og
- en hash af de normaliserede input, der definerer den eksterne handling.

Inputhashen besvarer et enkelt spørgsmål: »Anmoder denne gentagelse om den samme
sag?« Hvis nøglen allerede tilhører en anden titel, skal kaldet afvises.
At returnere et tidligere resultat for ændrede input ville skjule en kontraktfejl.

Gem kravet med én atomisk databasehandling. »Atomisk« betyder, at to arbejdere
ikke begge kan observere en tom post og begge blive ejere. En lås, der kun gælder processen,
er ikke nok, når en anden serverinstans kan modtage gentagelsen.

Arbejdsgangen opretter nøglen, mens handlingen er `planned`. Eksemplet
gemmer derefter disse tilstande:

- `claimed`: én arbejder har reserveret operationen;
- `completed`: sagsystemet har returneret et resultat; og
- `verified`: en læsning fra sagsystemet bekræfter resultatet.

Et nedbrud kan efterlade den gemte tilstand som `claimed` selv efter at sagen er blevet
oprettet. Behandl ethvert krav, der ikke er terminalt, som usikkert, indtil eksterne beviser
afklarer det. Antag ikke, at `claimed` betyder »intet skete«.

## Gendan, før du gentager

Når et værktøjskald mislykkes, skal du afgøre, hvad der vides, før du sender endnu en ekstern
skrivehandling:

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

Validering, der mislykkes, før der kaldes på sags-API'et, er en kendt fejl.
Gentag ikke det samme ugyldige input: ret det først. Hvis rettelsen ændrer
den tilsigtede sag, skal du oprette en ny nøgle til den nye handling.

Hvis anmodningen muligvis nåede sagsystemet, skal du først afstemme den.
Afstemning betyder, at det gemte krav sammenlignes med den autoritative sags
post. Returnér den eksisterende sag, når der findes præcis én matchende post.
Gentag kun, når det med sikkerhed kan fastslås, at sagen ikke findes, og kontrakten med nedstrømssystemet
gør et nyt forsøg sikkert.

»Ikke fundet« er ikke altid entydigt. En udbyder med søgning, der bliver konsistent over tid,
kan kræve en afgrænset ventetid og endnu en kontrol. Hvis systemet ikke kan
søges i, giver modstridende resultater eller ikke sikkert kan deduplikere endnu et
forsøg, skal du stoppe og rapportere `outcome unknown`. At stoppe her kaldes undertiden
»at fejle lukket«: arbejdsgangen nægter at gætte.

## Beviser, Tasks og annullering

Et værktøjssvar fortæller, hvad værktøjet rapporterede. Et gemt kontrolpunkt fortæller, hvad
arbejdsgangen registrerede. Det stærkeste bevis kommer fra det system, der ejer
resultatet: i dette eksempel en læsning fra sagsystemet, der finder præcis én
matchende sag.

Tilpas beviserne til risikoen. Et meddelelses-id fra udbyderen kan være nok til en
notifikation med lav risiko. Betalinger, udrulninger og destruktive handlinger kan
kræve bevis fra udbyderens status, hovedbog eller manuel gennemgang.

MCP Tasks-udvidelsen supplerer dette mønster ved langvarigt arbejde. Et Task
ID lader klienten genoptage polling efter en afbrydelse, men identificerer eller
deduplikerer ikke selve sagen. Når Tasks bruges, hænger identiteterne sammen
sådan her:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Annullering sker efter bedste evne, den er ikke en tilbagerulning. Sagen kan stadig blive oprettet
efter at annulleringen er bekræftet, så et usikkert resultat kræver stadig
afstemning.

## Gendan efter hver måde at vente på

Et sidevognsmodul besvarer ét spørgsmål: Blev min skrivehandling udført? MCP 2026-07-28 giver
klienten tre andre måder at vente på arbejde på, og hver af dem fejler forskelligt. Ingen
af dem besvarer spørgsmålet for dig:

| Mønster | MCP-mekanisme | Stream, den bruger | Hvem starter den | Hvad sker der ved fejl | Hvad klienten gør derefter | Øvelse |
| --- | --- | --- | --- | --- | --- | --- |
| **Spørg igen senere** | Tasks-udvidelsen, `io.modelcontextprotocol/tasks`: en Beta-udvidelse, som du aktivt tilvælger, ikke en del af kerneprotokollen. Et kald returnerer et opgave-id, der kan poll'es med `tasks/get`. | Ingen åben forbindelse. Hver polling er sin egen anmodning. | Klienten erklærer udvidelsen. Serveren beslutter for hver anmodning, om den skal returnere en opgave. | En `tasks/cancel` bekræftes, mens opgaven stadig er `working`. | Behold opgave-id'et sammen med operationsnøglen. Efter en annullering skal du afstemme, før du skriver igen. | [Tasks-øvelse](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Fortæl mig, når kataloget ændres** | Kernefunktion `subscriptions/listen`. | Den langvarige svarstream for lytteanmodningen. | Klienten, ved at angive de notifikationstyper, den ønsker. | Streamen afsluttes uden et resultat. En ændring, der sker, mens den er nede, afspilles ikke igen. | Lyt igen med et nyt anmodnings-id, og læs derefter den post, du afhænger af, på ny. | [Abonnementsøvelse](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Fortæl mig, hvordan denne anmodning skrider frem** | Kernefunktion `notifications/progress` for anmodningens `progressToken`. | Svarstreamen for den pågældende anmodning. | Klienten ved at sende en `progressToken`. Serveren vælger, om den vil rapportere. | Svaret går tabt, efter at skrivehandlingen er udført. | Send en ny anmodning med et nyt anmodnings-id og den **samme** operationsnøgle. | [Abonnementsøvelse](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Hold de to lag adskilt:

- **Protokolmekanismer** afgør, hvilken anmodning, stream eller hvilket håndtag du bruger næste gang.
  Et tabt svar kan ikke genoptages: »En afbrudt svarstream mister den igangværende
  anmodning; klienter **SKAL** udsende den igen som en ny anmodning med et nyt anmodnings-
  id« ([ændringsloggen](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Hvis du vil fortsætte med at modtage ændringer, efter at en lyttestream er afbrudt, åbner du en ny,
  og et opgave-id lader dig polle igen.
- **Lokal gendannelse med et sidevognsmodul** er en teknisk praksis: operationsnøglen, det
  atomiske krav, afstemning med registreringssystemet og standsning, når
  udfaldet er ukendt. Kun dette lag forhindrer en gentagelse i at oprette
  `T-0002`. Det kører i din kode, uanset hvad protokollen gør.

Sporene nedenfor stammer fra faktiske kørsler af øvelserne over in-memory-transporter, så
de viser ikke et reelt netværksudfald. Lektionen om
[streaming i realtid](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
viser hver enkelt i sin helhed sammen med kommandoerne, der indsamler og kontrollerer dem.
Hvert uddrag viser én linje pr. meddelelse, med `->` for klient til server, `<-`
for server til klient, `XX` for et svar, som testrelæet tabte, og `#` for det,
klientappen så. Uddragene udelader `jsonrpc`, anmodningsmetadata og
nogle resultatfelter; den lektion opregner alle udeladelser.

### En bekræftelse på annullering er ikke en tilbagerulning

Fra [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
hvor `<taskId>` skjuler et tilfældigt id:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Hvad det viser:** serveren bekræftede annulleringen, og den næste polling viste stadig
status `working`. Tasks-
[specifikationen](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
siger, at status "**MÅ** forblive `working` (eller en anden status, der ikke er terminal,)
efter bekræftelsen, og **MÅ** i sidste ende nå en anden terminal status end
`cancelled` hvis arbejdet blev færdigt, før annulleringen kunne træde i kraft.« Hvis
arbejdet havde været en skrivehandling til en sag, skulle du stadig afstemme.

### En overset ændring afspilles ikke igen

Fra [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
efter forbindelsens `A`lyttestream for `listen-1` blev afbrudt:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Hvad det viser:** den nye stream har et nyt id og en ny bekræftelse, men
skrivehandlingen, der fandt sted, mens ingen stream var åben, kommer kun frem ved læsning.
Behandl en notifikation som et vink om at læse registreringssystemet, ikke som en ændrings
log.

### Et tabt svar kræver den samme operationsnøgle

Fra [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
hvor testrelæet taber svaret på en nøglebaseret `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Hvad det viser:** dette er `T-0001` forløbet i virkelige MCP-meddelelser. Skrivehandlingen
blev udført, før svaret gik tabt. Gentagelsen er en ny anmodning (med id 4) med den samme
operationsnøgle, så serveren returnerer det oprindelige udfald i stedet for at tilføje en
anden opgave. `-32001` er Python-SDK'ets egen timeoutkode, ikke en specifikationsfejl.

## Kør fejlindsprøjtningsøvelsen

Eksemplet bruger to SQLite-filer: den ene repræsenterer operationslageret, og den
anden repræsenterer det eksterne sagsystem. Der er ingen transaktion, der spænder over
begge filer. Fejlen indsprøjtes, efter at sagen er gemt, men før
sidevognsmodulet registrerer fuldførelsen.

Den direkte Python-metode accepterer `caller_id` som erstatning for godkendt
serverkontekst. Føj ikke `caller_id` til det modelstyrede MCP-input
skema.

Forudsig resultatet, før du kører testene:

| Forløb | Resultat efter gentagelse | Antal sager |
| --- | --- | --- |
| Blind gentagelse | Opretter `T-0002` efter at have mistet svaret for `T-0001` | 2 |
| Sikret genforsøg | Finder og returnerer `T-0001` | 1 |

Installér Python 3.13 med standardbibliotekets `sqlite3` -modul.
rodmappen skal du køre:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

På Windows fungerer de samme kommandoer i PowerShell; udskift om nødvendigt
`python` med `py -3.13`. Kommandoen afsluttes med `Ran 6 tests` og `OK`.
Den opretter midlertidige SQLite-filer og fjerner dem, når testene er færdige.

Hvis Python ikke findes, skal du installere Python 3.13 og åbne terminalen igen. Hvis
kommandoen rapporterer `No module named 'sqlite3'`, skal du bruge en Python-installation, der
indeholder SQLite. Hvis der ikke findes nogen test, skal du kontrollere, at din aktuelle mappe er
`08-BestPractices/reliability-sidecars/python` og køre kommandoen igen.

De seks test viser, at:

1. et blindt genforsøg opretter en dublet;
2. tab af svaret efterfulgt af en genstart gendanner én billet ud fra et vedvarende krav;
3. et verificeret genforsøg genbruger det gemte resultat;
4. ændret input eller modstridende eksterne beviser afvises;
5. et eksisterende krav uden eksterne beviser stoppes sikkert; og
6. samtidige krav giver én ejer uden at forringe et verificeret resultat.

Åbn eksemplet:

- [Python-implementering](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministiske test](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Spor `test_guarded_retry_reconciles_after_response_loss` i testfilen:
find ud af, hvor det første kald mister sit svar, hvor den genstartede sidecar
genbruger nøglen, og hvor påstandene om billetantal og sluttilstand findes. Sammenlign
det med `test_naive_retry_repeats_a_committed_effect`. Forklar derefter, hvorfor en ny
nøgle til den samme handling ville sætte beskyttelsen ud af kraft.

Kontrollér din forklaring: Det første kald efterlader en vedvarende `claimed` post
efter at billetten er oprettet. Den genstartede sidecar finder billetten med den
samme nøgle, returnerer `T-0001`og registrerer `verified`; billetantallet forbliver
én. En ny nøgle identificerer en anden handling og kan ikke gendanne det krav.

Spor nu `test_existing_claim_without_evidence_does_not_repeat_effect` og
`test_same_key_with_different_input_is_rejected`. Notér for hver af dem den
gemte tilstand eller det ændrede input, den udløste undtagelse, og om der oprettes en ny
billet. Sammenlign dine noter med påstandene: Et usikkert krav
udløser `OperationInProgress`, ændret input udløser `OperationKeyConflict`,
og ingen af tilfældene berettiger til at oprette endnu en billet. Konflikttesten
kontrollerer også, at modstridende eksterne beviser udløser `ReconciliationConflict`.

Til sidst kan du skitsere, hvordan din egen skrivehandling kan slå destinationens
post op ved hjælp af en handlingsnøgle. Hvis destinationen ikke kan fastslå, om den
har gennemført handlingen, skal du beskrive, hvordan du vil gøre det usikre resultat synligt for en
operatør i stedet for at gætte.

Eksemplet udelader bekræftelser med udløbne krav. En overtagelsespolitik til
produktion kræver en tidsbegrænset lejekontrakt, atomisk overførsel af ejerskab og endnu en ekstern
kontrol før udførelse.

## Valgfri community-implementering

Agent Enhancer Utilities er én community-implementering af dette
mønster på applikationsniveau. Dens planlægger vælger en gendannelsesmetode, mens dens
kontrolpunkt registrerer krav og tilstande med usikre resultater. Domæneværktøjet eller MCP
serveren udfører og verificerer stadig den faktiske handling. Denne tjeneste er ikke en del
af MCP-specifikationen og er ikke påkrævet i denne lektion.

| Lektionsbegreb | Agent Enhancer-komponent | Vigtig begrænsning |
| --- | --- | --- |
| Gendannelsesplan | `workflow-guard-planner` | Kalder ikke domæneværktøjet |
| Krav og gendannelse | `workflow-checkpoint` | `external_proof` forbliver `false` |
| Nøjagtig genafspilning af sidecar-kald | `lab.invoke_tool` | Bruger en separat idempotensnøgle |
| Verificér den faktiske handling | Søgning på destinationen/tilbagesøgning | Domæne-MCP ejer den |

Ved et nøjagtigt genforsøg af ét sidecar-kald `lab.invoke_tool` accepterer
`idempotency_key`. Den nøgle identificerer sidecar-kaldet; den er ikke den
forretningsmæssige nøgle, der `operation_key` bruges til billetten.

Den offentligt tilgængelige kontrakt med mærker og et valgfrit netværkseksempel findes
her:

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Eksempel på planlægger og mock-domæne](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Disse links illustrerer applikationsmønsteret. De hævder ikke, at den
hostede tjeneste overholder MCP `2026-07-28`, og tilstand i kontrolpunkter tæller aldrig
som eksternt bevis på billetten.

## Tjekliste til produktion

- [ ] Opret og gem handlingsnøglen før det første eksterne forsøg.
- [ ] Knyt nøglen til kalderen, værktøjsversionen og en hash af normaliseret input.
- [ ] Afvis ændret input under en eksisterende nøgle.
- [ ] Tildel én ejer med en atomisk handling i et delt lager.
- [ ] Videregiv nøglen til den nedstrøms udbyder, hvis den understøtter idempotens.
- [ ] Afstem usikre resultater, før du foretager endnu en skrivning.
- [ ] Behold verificerede resultater og beviser i hele genforsøgsvinduet.
- [ ] Stop for gennemgang, når det eksterne resultat ikke kan fastslås på sikker vis.

## Opsummering og næste skridt

Et timeout efterlader resultatet af en skrivning ukendt. Behold den samme handlingsnøgle,
verificér destinationens post, og stop, hvis beviser mangler eller er
modstridende. Det lokale eksempel demonstrerer gendannelse på applikationsniveau, ikke et MCP-
endpoint eller en fuldstændig produktionsimplementering.

Forrige: [Bedste praksis for MCP-udvikling](../README.md).
Næste: [Casestudier](../../09-CaseStudy/README.md).

## Referencer

- [MCP-specifikation `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP-vejledning til `2026-07-28` værktøjer](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks-udvidelsen](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP-abonnementer `2026-07-28` abonnementer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP-annullering `2026-07-28` annullering](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP-ændringslog `2026-07-28` ændringslog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0-specifikation](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->