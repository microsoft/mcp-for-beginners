# Sikre nye forsøk for MCP-verktøy: Et mønster med en sidecar for pålitelighet

Manglende svar betyr ikke at handlingen mangler. Et verktøy for støttehenvendelser
kan opprette en henvendelse `T-0001` og deretter miste forbindelsen før klienten ser
resultatet. Hvis klienten prøver på nytt uten videre, kan den opprette `T-0002`.

Denne leksjonen viser hvordan du gjenkjenner dette usikre utfallet, beholder én stabil
identitet for den tiltenkte handlingen og kontrollerer supportsystemet før du prøver
på nytt. Den tilhørende Python-øvelsen kjøres lokalt med standardbiblioteket
og SQLite.

> Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels. **Tid:** 60–120 minutter, utenom oppsett og nedlastinger.
Denne valgfrie grenen følger [beste praksis for MCP-utvikling](../README.md);
fullføre dokumentoppslaget først. Du bør være komfortabel med å lese Python,
kjøre kommandoer og kjenne igjen MCP-verktøy og JSON-objekter. Du trenger ingen skykonto
eller API-nøkkel for en modell.

## Læringsmål

Etter denne leksjonen kan du:

- Forklare hvorfor et tapt svar ikke beviser at en skriveoperasjon mislyktes.
- Skille en operasjonsnøkkel fra en forespørsels-, oppgave- eller henvendelses-ID.
- Bruke de medfølgende testene til å sammenligne et blindt nytt forsøk med et beskyttet nytt forsøk.
- Avgjøre når du skal avstemme et resultat, og når du skal stoppe i stedet for å prøve på nytt.
- Skille protokollgjenoppretting for oppgaver, abonnementer og fremdrift fra
  din egen gjenoppretting med en sidecar.

## Hvorfor et tidsavbrudd betyr «ukjent utfall»

Anta at klienten kaller `create_support_ticket` med operasjonsnøkkelen
`op-login-ticket-0001`. En operasjonsnøkkel er en stabil identifikator for én
tiltenkt handling, som brukes på nytt hvis handlingen må forsøkes igjen:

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

Forbindelsen svikter etter at henvendelsen er lagret, men før resultatet kommer fram.
Klienten vet bare at svaret mangler. Den vet ikke om
henvendelsen mangler. Ved å bruke operasjonsnøkkelen på nytt kan verktøyet finne og returnere
`T-0001` i stedet for å opprette `T-0002`.

## Hva en sidecar for pålitelighet gjør

En sidecar for pålitelighet er programkode som oppbevarer gjenopprettingstilstand rundt et
verktøy. Den kan være et bibliotek, mellomvare, en databasestøttet tjeneste eller ganske enkelt
en del av verktøyimplementasjonen. Den trenger ikke å være en egen prosess,
og den er ikke en funksjon i MCP-protokollen.

Sidecaren har fire oppgaver:

1. lagre den tiltenkte handlingen før det eksterne systemet kalles;
2. la bare én arbeider gjøre krav på handlingen;
3. huske nok tilstand til å gjenopprette etter et krasj; og
4. kontrollere det eksterne systemet når utfallet er usikkert.

I MCP `2026-07-28`, har MCP ingen
økt på protokollnivå, så operasjonsnøkkelen er et vanlig verktøyargument
som støttes av varig programtilstand. Det samme mønsteret fungerer også med tidligere
MCP-versjoner.

## Fire ID-er som løser ulike problemer

Disse identifikatorene henger sammen, men kan ikke brukes om hverandre:

| Identifikator | Hva den identifiserer | Bevares ved nytt forsøk? |
| --- | --- | --- |
| JSON-RPC-ID | Én forespørsel og ett svar | Nei; bruk en ny forespørsels-ID |
| MCP-oppgave-ID | Én langvarig oppgave | Ja; behold den for statusforespørsler |
| Operasjonsnøkkel | Én tiltenkt handling | Ja; bruk den samme for handlingen |
| Henvendelses-ID | Det lagrede resultatet | Ja; returner den etter verifisering |

Fremdriftsvarsler og sporingskontekst hjelper deg med å observere en forespørsel.
Avbrytelse ber arbeidet om å stoppe. Ingen av disse forhindrer en duplikat-henvendelse.

## Bygg beskyttelsen

Opprett operasjonsnøkkelen før det første verktøykallet, og lagre den sammen med
arbeidsflyten. Hvert forsøk på å opprette den samme tiltenkte henvendelsen bruker den samme nøkkelen:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

En annen tiltenkt henvendelse får en ny nøkkel. I produksjon bør du generere en ugjennomsiktig,
umulig å gjette-verdi i stedet for å legge kundedata i nøkkelen.

Her er et forslag til en MCP-verktøydefinisjon for en adapter rundt hjelpefunksjonen.
Øvelsen nedenfor kaller vanlige Python-metoder: den registrerer ikke denne
definisjonen, validerer ikke disse skjemaene og tilbyr ikke et MCP-endepunkt på ledningen.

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

Identiteten til den autentiserte kalleren kommer fra serverkonteksten, ikke fra
verktøyinndata levert av modellen. Avgrens hver lagrede operasjon til:

- den kalleren, leietakeren eller tjenestekontoen;
- verktøynavnet og -versjonen; og
- en hash av de normaliserte inndataene som definerer den eksterne handlingen.

Inndatahashet besvarer et enkelt spørsmål: «Ber dette nye forsøket om den samme
henvendelsen?» Hvis nøkkelen allerede tilhører en annen tittel, avvis kallet.
Hvis du returnerer et tidligere resultat for endrede inndata, skjuler du en kontraktfeil.

Lagre kravet med én atomisk databaseoperasjon. «Atomisk» betyr at to arbeidere
ikke begge kan observere en tom post og begge bli eier. En lås som bare gjelder prosessen,
er ikke nok når en annen serverinstans kan motta det nye forsøket.

Arbeidsflyten oppretter nøkkelen mens handlingen er `planned`. Eksempelet
lagrer deretter disse tilstandene:

- `claimed`: én arbeider har reservert operasjonen;
- `completed`: supportsystemet returnerte et resultat; og
- `verified`: en lesing fra supportsystemet bekrefter resultatet.

Et krasj kan etterlate den lagrede tilstanden som `claimed` selv etter at henvendelsen er
opprettet. Behandle alle krav som ikke er terminale, som usikre inntil eksterne bevis
avklarer dem. Ikke anta at `claimed` betyr «ingenting skjedde».

## Gjenopprett før du prøver på nytt

Når et verktøykall mislykkes, må du avgjøre hva du vet før du sender enda en ekstern
skriveoperasjon:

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

Validering som mislykkes før API-et for henvendelser kalles, er en kjent feil.
Ikke prøv på nytt med de samme ugyldige inndataene: rett dem først. Hvis rettingen endrer
den tiltenkte henvendelsen, oppretter du en ny nøkkel for den nye handlingen.

Hvis forespørselen kan ha nådd supportsystemet, må du avstemme den først.
Avstemming betyr å sammenligne det lagrede kravet med den autoritative
henvendelsesposten. Returner den eksisterende henvendelsen når nøyaktig én samsvarende post finnes.
Prøv på nytt bare når det er sikkert at henvendelsen mangler, og kontrakten for nedstrømssystemet
gjør et nytt forsøk trygt.

«Ikke funnet» er ikke alltid sikkert. En leverandør med søk som blir konsistent etter hvert,
kan kreve en begrenset ventetid og en ny kontroll. Hvis systemet ikke kan
søkes i, gir motstridende resultater eller ikke trygt kan deduplisere enda et
forsøk, må du stoppe og rapportere `outcome unknown`. Å stoppe her kalles noen ganger
«å feile lukket»: arbeidsflyten nekter å gjette.

## Bevis, Tasks og avbrytelse

Et verktøysvar forteller hva verktøyet rapporterte. Et lagret kontrollpunkt forteller hva
arbeidsflyten registrerte. De sterkeste bevisene kommer fra systemet som eier
resultatet: i dette eksempelet en lesing fra supportsystemet som finner nøyaktig én
samsvarende henvendelse.

Tilpass bevisene til risikoen. En meldings-ID fra leverandøren kan være nok for et
varsel med lav risiko. Betalinger, utrullinger og destruktive handlinger kan
kreve status fra leverandøren, hovedbokbevis eller manuell gjennomgang.

MCP-utvidelsen Tasks utfyller dette mønsteret for langvarig arbeid. En oppgave-
ID lar klienten fortsette statusforespørsler etter et brudd, men identifiserer eller
dedupliserer ikke selve henvendelsen. Når Tasks brukes, henger identitetene sammen
slik:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Avbrytelse er samarbeidende, ikke en tilbakerulling. Henvendelsen kan fortsatt bli opprettet
etter at avbrytelsen er bekreftet, så et usikkert resultat må fortsatt
avstemmes.

## Gjenoppretting for hver måte å vente på

En sidecar besvarer ett spørsmål: Skjedde skriveoperasjonen min? MCP 2026-07-28 gir en
klient tre andre måter å vente på arbeid på, og hver av dem kan feile forskjellig. Ingen
av dem besvarer dette spørsmålet for deg:

| Mønster | MCP-mekanisme | Strømmen den bruker | Hvem starter den | Hva som skjer ved feil | Hva klienten gjør videre | Øvelse |
| --- | --- | --- | --- | --- | --- | --- |
| **Spør igjen senere** | Utvidelsen Tasks, `io.modelcontextprotocol/tasks`: en beta-utvidelse du velger å bruke, ikke en del av kjerneprotokollen. Et kall returnerer en oppgave-ID du kan spørre om med `tasks/get`. | Ingen holdes åpen. Hver statusforespørsel er sin egen forespørsel. | Klienten erklærer utvidelsen. Serveren avgjør for hver forespørsel om den skal returnere en oppgave. | En `tasks/cancel` bekreftes mens oppgaven fortsatt `working`. | Oppbevar oppgave-ID-en sammen med operasjonsnøkkelen. Etter avbrytelse må du avstemme før du skriver på nytt. | [Tasks-øvelse](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Fortell meg når katalogen endres** | Kjerneprotokoll `subscriptions/listen`. | Den langvarige svarstrømmen fra lytteforespørselen. | Klienten, ved å angi hvilke varslingstyper den ønsker. | Strømmen avsluttes uten et resultat. En endring som skjedde mens den var nede, spilles ikke av på nytt. | Lytt på nytt med en ny forespørsels-ID, og les deretter posten du er avhengig av, på nytt. | [Abonnementsøvelse](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Fortell meg hvordan denne forespørselen går** | Kjerneprotokoll `notifications/progress` for forespørselen `progressToken`. | Svarstrømmen for den forespørselen. | Klienten, ved å sende en `progressToken`. Serveren avgjør om den skal rapportere. | Svaret går tapt etter at skriveoperasjonen er utført. | Send en ny forespørsel med en ny forespørsels-ID og den **samme** operasjonsnøkkelen. | [Abonnementsøvelse](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Hold de to lagene adskilt:

- **Protokollmekanismer** avgjør hvilken forespørsel, strøm eller referanse du bruker videre.
  Et tapt svar kan ikke gjenopptas: «En brutt svarstrøm mister forespørselen som er under behandling; klienter
  MÅ **sende den på nytt som en ny forespørsel med en ny forespørsels-** ID»
  endringsloggen ([For å fortsette å motta endringer etter at en lytterstrøm faller ut, åpner du en ny,](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  og en oppgave-ID lar deg spørre på nytt.
  Gjenoppretting med en lokal sidecar
- **er en utviklingspraksis: operasjonsnøkkelen, det** atomiske kravet, avstemming med kildesystemet og det å stoppe når
  utfallet er ukjent. Bare dette laget hindrer et nytt forsøk i å opprette
  . Det kjører i koden din, uansett hva protokollen gjør.
  `T-0002`Sporene nedenfor kommer fra faktiske kjøringer av øvelsene via transport i minnet, så

de viser ikke et reelt nettverksbrudd. Leksjonen om
sanntidsstrømming
[viser hver enkelt i sin helhet, med kommandoene som fanger opp og kontrollerer dem.](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
Hvert utdrag viser én linje per melding, med
for klient til server, `->` for server til klient, `<-`
for et svar som testreléet forkastet, og `XX` for det `#` klientappen så. Utdragene utelater
, metadata for forespørselen og `jsonrpc`noen resultatfelt; den leksjonen viser alle utelatelsene.
Bekreftelse på avbrytelse er ikke en tilbakerulling

### Fra

tasks-ask-again-later.json [der](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
skjuler en tilfeldig ID: `<taskId>` Hva det viser

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**serveren bekreftet avbrytelsen, og den neste statusforespørselen viste fortsatt:** .
Spesifikasjonen for Tasks `working`sier at statusen
[KAN](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
forbli "**eller ha en annen status som ikke er terminal** etter bekreftelsen, og at den `working` (KAN)
til slutt nå en annen terminalstatus enn **hvis arbeidet ble fullført før avbrytelsen kunne tre i kraft.» Hvis** arbeidet hadde vært en skriveoperasjon for en henvendelse, måtte du fortsatt ha avstemt.
`cancelled` En oversett endring spilles ikke av på nytt
Fra

### subscriptions-catalog-changes.json

etter at forbindelsen [sin lytterstrøm](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
ble brutt: `A`Hva det viser `listen-1` den nye strømmen har en ny ID og en ny bekreftelse, men

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**skriveoperasjonen som fant sted mens ingen strøm var åpen, kommer fram bare gjennom lesingen.:** Behandle et varsel som et hint om å lese kildesystemet, ikke som en endringslogg.
Et tapt svar krever den samme operasjonsnøkkelen
Fra
progress-request-status.json

### der testreléet forkaster svaret på en nøkkelbasert

Hva det viser [dette er](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
forløpet i ekte MCP-meldinger. Skriveoperasjonen `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**ble utført før svaret gikk tapt. Det nye forsøket er en ny forespørsels-ID:** 4 `T-0001` med den samme
operasjonsnøkkelen, så serveren returnerer det opprinnelige utfallet i stedet for å legge til en (andre oppgave.) er Python-SDK-ens egen kode for tidsavbrudd, ikke en spesifikasjonsfeil.
Kjør øvelsen med feilinjeksjon
Eksempelet bruker to SQLite-filer: den ene representerer operasjonslageret, og den `-32001` andre representerer det eksterne supportsystemet. Ingen transaksjon omfatter

## begge filene. Feilen injiseres etter at henvendelsen er lagret, men før

sidecaren registrerer fullføring.
Den direkte Python-metoden godtar
som erstatning for den autentiserte
serverkonteksten. Ikke legg til

i den modellstyrte MCP-inndata- `caller_id` skjemaet.
Forutsi resultatet før du kjører testene: `caller_id` Forløp
Resultat etter nytt forsøk

Antall henvendelser

| Blindt nytt forsøk | Oppretter | etter at svaret går tapt for den |
| --- | --- | --- |
| Stabilt nytt forsøk | Bruk samme operasjonsnøkkel `T-0002` Behold identiteten for handlingen `T-0001` | 2 |
| Beskyttet nytt forsøk | Finner og returnerer `T-0001` | 1 |

Installer Python 3.13 med standard `sqlite3` modul. Kjør følgende fra repositoriets
rotkatalog:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

På Windows fungerer de samme kommandoene i PowerShell; bytt om nødvendig ut
`python` med `py -3.13`. Kommandoen avsluttes med `Ran 6 tests` og `OK`.
Den oppretter midlertidige SQLite-filer og fjerner dem etter testene.

Hvis Python ikke blir funnet, installerer du Python 3.13 og åpner terminalen på nytt. Hvis
kommandoen rapporterer `No module named 'sqlite3'`, bruker du en Python-installasjon som
inkluderer SQLite. Hvis ingen tester blir funnet, kontrollerer du at gjeldende katalog er
`08-BestPractices/reliability-sidecars/python` og kjører kommandoen på nytt.

De seks testene viser at:

1. et blindt nytt forsøk oppretter et duplikat;
2. tap av svar etterfulgt av en omstart gjenoppretter én billett fra et varig krav;
3. et verifisert nytt forsøk bruker det lagrede resultatet på nytt;
4. endret inndata eller motstridende eksterne bevis avvises;
5. et eksisterende krav uten eksterne bevis stopper på en trygg måte; og
6. samtidige krav slipper til én eier uten å tilbakeføre et verifisert resultat.

Åpne eksemplet:

- [Python-implementasjon](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministiske tester](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Spor `test_guarded_retry_reconciles_after_response_loss` i testfilen:
finn ut hvor det første kallet mister svaret, hvor den omstartede sidecar-en
bruker nøkkelen på nytt, og påstandene for billettantallet og sluttstatusen. Sammenlign
det med `test_naive_retry_repeats_a_committed_effect`. Forklar deretter hvorfor en ny
nøkkel for samme handling ville satt beskyttelsen ut av spill.

Kontroller forklaringen din: Det første kallet etterlater en varig `claimed` oppføring
etter at billetten er opprettet. Den omstartede sidecar-en finner billetten med
samme nøkkel, returnerer `T-0001`og registrerer `verified`; billettantallet forblir
én. En ny nøkkel identifiserer en annen operasjon og kan ikke gjenopprette dette kravet.

Spor nå `test_existing_claim_without_evidence_does_not_repeat_effect` og
`test_same_key_with_different_input_is_rejected`. For hvert tilfelle noterer du deg
lagret status eller endret inndata, hvilket unntak som oppstår, og om en ny
billett opprettes. Sammenlign notatene dine med påstandene: Et usikkert krav
utløser `OperationInProgress`, endret inndata utløser `OperationKeyConflict`,
og ingen av tilfellene gir grunnlag for å opprette en ny billett. Konflikttesten
kontrollerer også at motstridende eksterne bevis utløser `ReconciliationConflict`.

Til slutt skisserer du hvordan din egen skriveoperasjon kan slå opp destinasjonens
oppføring ved hjelp av en operasjonsnøkkel. Hvis destinasjonen ikke kan fastslå om den
utførte handlingen, beskriver du hvordan du vil vise det usikre utfallet til en
operatør i stedet for å gjette.

Eksemplet utelater med hensikt leieavtaler for foreldede krav. En policy for overtakelse i
produksjon trenger en tidsbegrenset leieavtale, atomisk overføring av eierskap og en ny
ekstern kontroll før utføring.

## Valgfri implementasjon fra fellesskapet

Agent Enhancer Utilities er én implementasjon av dette mønsteret på
applikasjonsnivå fra fellesskapet. Planleggeren velger en gjenopprettingsmetode, mens
kontrollpunktet registrerer krav og tilstander med usikkert resultat. Domenets verktøy eller MCP
server utfører og verifiserer fortsatt den faktiske handlingen. Denne tjenesten er ikke en del
av MCP-spesifikasjonen og er ikke nødvendig for denne leksjonen.

| Leksjonskonsept | Agent Enhancer-komponent | Viktig begrensning |
| --- | --- | --- |
| Gjenopprettingsplan | `workflow-guard-planner` | Kaller ikke domenets verktøy |
| Krav og gjenoppretting | `workflow-checkpoint` | `external_proof` forblir `false` |
| Nøyaktig avspilling fra sidecar | `lab.invoke_tool` | Bruker en separat idempotensnøkkel |
| Verifiser den faktiske handlingen | Søk i destinasjonen/les tilbake | Håndteres av domenets MCP |

For et nøyaktig nytt forsøk på ett sidecar-kall `lab.invoke_tool` godtar
`idempotency_key`. Denne nøkkelen identifiserer sidecar-kallet; den er ikke
forretnings- `operation_key` som brukes for billetten.

Den merkede offentlige kontrakten og et valgfritt nettverkseksempel er tilgjengelige
her:

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Eksempel med planlegger og simulerte domenedata](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Disse lenkene illustrerer applikasjonsmønsteret. De hevder ikke at den
vertsbaserte tjenesten er i samsvar med MCP `2026-07-28`, og tilstanden i kontrollpunktet regnes aldri
som eksternt bevis for billetten.

## Sjekkliste for produksjon

- [ ] Opprett og lagre operasjonsnøkkelen før det første eksterne forsøket.
- [ ] Knytt nøkkelen til kalleren, verktøyversjonen og en hash av normaliserte inndata.
- [ ] Avvis endrede inndata når en eksisterende nøkkel brukes.
- [ ] Slipp til én eier med en atomisk operasjon på et delt lager.
- [ ] Send nøkkelen videre til leverandøren nedstrøms når den støtter idempotens.
- [ ] Avklar usikre utfall før en ny skriving.
- [ ] Behold verifiserte resultater og bevis gjennom hele perioden for nye forsøk.
- [ ] Stopp for gjennomgang når det eksterne utfallet ikke kan fastslås på en trygg måte.

## Oppsummering og neste steg

Et tidsavbrudd gjør utfallet av en skriving ukjent. Behold operasjonsnøkkelen uendret,
verifiser destinasjonens oppføring, og stopp hvis bevis mangler eller er
motstridende. Det lokale eksemplet demonstrerer gjenoppretting på applikasjonsnivå, ikke et MCP-
endepunkt eller en fullstendig produksjonsimplementasjon.

Forrige: [Beste praksis for MCP-utvikling](../README.md).
Neste: [Kasusstudier](../../09-CaseStudy/README.md).

## Referanser

- [MCP-spesifikasjonen `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` veiledning for verktøy](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks-utvidelsen](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` abonnementer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` avbryting](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` endringslogg](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0-spesifikasjonen](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->