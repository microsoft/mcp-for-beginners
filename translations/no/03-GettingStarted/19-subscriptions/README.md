# Abonnementer og endringshendelser

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær å få beskjed om endringer i stedet for å spørre gjentatte ganger. En klient åpner en
`subscriptions/listen` strøm, angir hvilke endringer den er interessert i, og henter
data på nytt bare når serveren rapporterer en endring. Du lærer også hva du skal gjøre når
strømmen avsluttes, fordi hendelser du går glipp av, aldri spilles av på nytt.

Tenk på et abonnement som et leveringsvarsel. Du sjekker ikke
trappen hele tiden. Du venter på meldingen, og går så ut for å hente pakken. Hvis
telefonen var avslått, sjekker du trappen én gang når du slår den på igjen.

## Læringsmål

- Åpne en `subscriptions/listen` strøm med et varslingsfilter.
- Kontroller det bekreftede filteret og abonnements-ID-en.
- Hent en ressurs på nytt når en `ResourceUpdated` hendelse kommer, og forstå hvorfor
  SDK-et fjerner den bufrede kopien først.
- Skille mellom en kontrollert avslutning og en brutt strøm.
- Lytt på nytt og hent data på nytt etter at en strøm avsluttes.
- Skille lyttestrømmen fra et separat kall som rapporterer fremdrift,
  ved hjelp av en registrert trafikksporing.
- Prøv en skriveoperasjon på nytt hvis svaret gikk tapt, uten å utføre den to ganger, ved hjelp av en
  operasjonsnøkkel på applikasjonsnivå.

## Forutsetninger

Fullfør [klientleksjonen](../02-client/README.md) og
[tilstandsløse forespørsler](../17-stateless-core/README.md).
[bufringslaboratoriet](../../04-PracticalImplementation/caching/README.md) forklarer
`ttlMs` og `cache_mode`, som brukes i denne leksjonen.

| Språk | Kjøretid | Festet SDK-versjon | Instruksjoner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-løsning](solution/python/README.md) |

Det kreves ingen skyressurser eller modelllegitimasjon. Laboratoriet bruker bare
stdio-transporten. TypeScript- og C# versjonene er ikke implementert her;
fraværet deres er ikke bevis på en begrensning i SDK-et.

## Slik fungerer et abonnement

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

Klienten velger hendelsene den ønsker med disse filterfeltene. Alle er
valgfrie; hvis du utelater et felt, mottar du ikke den aktuelle hendelsen.

| Filterfelt | Hendelse klienten mottar |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` for de oppførte URI-ene |

Abonnements [spesifikasjonen](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
fastsetter disse reglene:

- Serveren **må ikke** sende en varslingstype klienten ikke har bedt om.
- Serveren **må** sende `notifications/subscriptions/acknowledged` først.
  Filteret er delmengden serveren har godtatt å følge. Klienten **bør**
  sammenligne det med det den ba om.
- Hver melding på strømmen inneholder
  `io.modelcontextprotocol/subscriptionId` i `_meta`. Verdien er
  JSON-RPC-ID-en til `subscriptions/listen` forespørselen. Med stdio må klienter
  **bruke** den til å knytte varsler til abonnementet sitt.
- En klient **kan** ha flere abonnementer samtidig.
- En server som avslutter et abonnement selv, **bør** svare på den opprinnelige
  `subscriptions/listen` forespørselen med et `complete` resultat. Det er en kontrollert
  avslutning.
- Med stdio må klienten **sende** på nytt etter en ny tilkobling. Serveren beholder ingen abonnementstilstand.
  `subscriptions/listen` på nytt etter en ny tilkobling. Serveren beholder ingen abonnementstilstand.

## Kjør laboratoriet

Følg [README-filen for Python-løsningen](solution/python/README.md). Klienten
starter serveren som en underprosess og gjør deretter følgende:

1. Leser det tomme brettet.
2. Lytter etter oppdateringer av `board://tasks`.
3. Legger til en oppgave, venter på hendelsen og leser brettet på nytt.
4. Kaller `import_tasks` med en tilbakeringingsfunksjon for fremdrift, mens lyttestrømmen forblir
   åpen. Fremdriften kommer med kallet; én endringshendelse kommer på
   lyttestrømmen.
5. Kaller `drain_subscriptions`, som får serveren til å avslutte alle åpne
   strømmer kontrollert, slik den for eksempel kan gjøre under en utrulling.
6. Legger til en ny oppgave mens ingen lytter.
7. Lytter på nytt og leser deretter brettet to ganger: én gang fra hurtigbufferen og én gang
   med `cache_mode="refresh"`.

Forventet resultat, med komprimert mellomrom. Et bretts `revision` er antallet oppgaver
det har:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Resultat | Hva det viser |
| --- | --- |
| `honored` | Serveren godtok hele filteret. Sammenlign det med forespørselen din. |
| `board_after_event` | Brettets `ttlMs` er 60 sekunder, men lesingen returnerte likevel ferske data. SDK-et fjernet det bufrede brettet før det ga deg hendelsen. |
| `import_progress` | `[done, total]` par fra `notifications/progress`. De tilhører `import_tasks` kallet, ikke abonnementet. |
| `import_event` | Samlingen ga én endringshendelse på lyttestrømmen. |
| `first_stream_end` | Løkken ble avsluttet uten feil, så serveren lukket strømmen med hensikt. |
| `cached_board_revision` | Den fjerde oppgaven ble lagt til mens ingen lyttet. Ingen hendelse kom, så hurtigbufferen inneholder fortsatt revisjon 3. |
| `refetched_board` | Når du henter på nytt etter at du begynner å lytte igjen, får du endringen du gikk glipp av. |

## Skill lyttestrømmen fra kallstrømmen

Et abonnement og et kall som rapporterer fremdrift, er separate forespørsler, og hvert
av dem har egne meldinger. Ikke forveksle dem:

| Du vil vite | Send forespørsel med | Meldingene inneholder |
| --- | --- | --- |
| «Si fra når brettet endres» | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, lik ID-en til lytteforespørselen |
| «Si fra hvordan denne forespørselen går» | Enhver forespørsel med `_meta.progressToken` | `params.progressToken`, lik tokenet forespørselen sendte |

Registrer den faktiske trafikken for å se dette. `--record` kjører serveren bak
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), en stdio-proxy som
skriver ett JSON-objekt per melding:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Dette utdraget fra en registrert kjøring viser de to strømningene flettet sammen på én
stdio-tilkobling, komprimert til én linje per melding:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

Kontrollprogrammet avviser sporingen hvis en annen forespørsel enn `server/discover` mangler
protokollversjon `2026-07-28`, hvis bekreftelsen mangler en abonnements-ID, hvis
en oppdatering ikke er knyttet til lytteforespørselen, hvis fremdriftskallet
bruker lytte-ID-en på nytt, hvis fremdriften inneholder en abonnements-ID, eller hvis
kallet aldri returnerer et resultat. Den siste linjen i en fullstendig sporing er ofte en feil
for den åpne `listen-2` forespørselen, `-32000 Connection closed`: klienten lukket
tilkoblingen uten først å avslutte lyttingen.

Opptakeren fungerer med alle språk. Sett den foran serverkommandoen
klienten starter:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Prøv en tapt skriveoperasjon på nytt uten å duplisere den

Transportene i 2026-07-28 gjenopptar ikke et tapt svar. Når et svar aldri
kommer, kan klienten bare sende forespørselen på nytt, og et nytt forsøk er en **ny
forespørsel med en ny JSON-RPC-ID**. Protokollen kan ikke fortelle klienten om
det første forsøket allerede ble utført. For en lesing er det ufarlig. For en skriveoperasjon kan den
utføre endringen to ganger.

`add_task` godtar en valgfri `operation_key` på 8 til 128 tegn. Klienten
oppretter én nøkkel for hver endring den planlegger å utføre, og sender den samme nøkkelen ved
hvert nytt forsøk på endringen. Serveren lagrer resultatet for hver nøkkel. En
gjentakelse returnerer `Already applied: <original message>` og skriver ikke eller
publiserer på nytt.

Testene simulerer et tapt svar: opptaksreléet forkaster det første
`add_task` svaret, slik at klienten får tidsavbrudd etter ett sekund med
`MCPError(-32001, "Request 'tools/call' timed out")`, og SDK-et sender
`notifications/cancelled`. Skriveoperasjonen er allerede utført. Klienten prøver deretter på nytt:

| Nytt forsøk | Brettet etterpå | Oppdateringer på ledningen | Svaret på nytt forsøk |
| --- | --- | --- | --- |
| Med `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Uten nøkkel | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python-SDK-et slår sammen identiske hendelser du ennå ikke har lest, så
> lyttestrømmen leverte én hendelse i **begge** kjøringene, selv om serveren sendte to
> uten nøkkel. Se på en hendelse som et hint om å hente data på nytt, ikke som en endringslogg.
> Tell endringer ut fra dataene eller trafikken på ledningen, aldri ut fra leverte hendelser.

Dette er tekniske anbefalinger, ikke protokollregler:

- Prøv tidsavbrudd og brutte tilkoblinger på nytt med samme nøkkel. Ikke prøv autentiserings- eller autorisasjonsfeil
  på nytt i stillhet. Et verktøyresultat med
  `isError: true` betyr at kallet ble utført; ikke prøv det blindt på nytt.
- Avbryting er en forespørsel, ikke en garanti. Serveren kan fullføre skriveoperasjonen
  før den mottar `notifications/cancelled`.
- Dette brettet har én bruker, så nøklene gjelder hele brettet. En reell tjeneste avgrenser
  nøkler til innringeren og verktøyet, lar dem utløpe etter en oppbevaringsperiode og
  lagrer hver nøkkel i samme transaksjon som skriveoperasjonen.

## Håndter alle måter en strøm kan avsluttes på

Hendelser spilles aldri av på nytt, så alle avslutninger fører til samme gjenoppretting: lytt
på nytt, og hent deretter alt du er avhengig av på nytt uten å bruke en bufret kopi. Den
eneste forskjellen er hvordan du får vite at strømmen ble avsluttet.

| Slik avsluttes den | Dette gjør Python-SDK-et | Dette gjør du |
| --- | --- | --- |
| Kontrollert avslutning: serveren sender et `complete` resultat | Lytte `async for` løkken avsluttes normalt | Lytt på nytt når du er klar, og hent data på nytt |
| Brutt strøm: tilkoblingen svikter uten et resultat | Løkken utløser `SubscriptionLost` | Koble til på nytt ved behov, lytt på nytt og hent data på nytt |
| Koden går ut av `async with` blokken | SDK-et avbryter `subscriptions/listen` forespørselen | Ingenting, med mindre du fortsatt trenger hendelser |
| Mer enn 1 024 uleste hendelser | SDK-et avslutter strømmen som tapt og utløser `SubscriptionLost` | Les hendelsene raskt; lytt på nytt og hent data på nytt |

Ikke kall `listen()` gjentatte ganger på en frakoblet klient. Testen for
[brutt tilkobling](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) demonstrerer
gjenopprettingssekvensen:

1. Registrer `SubscriptionLost` når serverens transportutdata lukkes uten
   et endelig `subscriptions/listen` resultat.
2. Forlat de gamle abonnements- og klientkontekstene, slik at oppgavene deres ryddes opp.
3. Åpne en **ny transport og klient**. En delt svarbuffer kan fortsatt inneholde
   et tilsynelatende ferskt, men utdatert brett; en ny tilkobling gjør det ikke oppdatert.
4. Send `subscriptions/listen` på nytt, og kontroller den nye bekreftelsen og filteret.
5. Les brettet med `cache_mode="refresh"` for å innhente endringer du gikk glipp av.
6. Håndter senere hendelser som vanlig. SDK-et fjerner den samsvarende oppføringen før
   det gir deg hver hendelse, så disse lesingene trenger ikke `refresh`.

Testen holder brettet i minnet mens tilkoblingen byttes ut. Den lukker
en minnestrømtransport fra SDK-et for å produsere EOF, i stedet for å injisere
`SubscriptionLost` eller kalle verktøyet for kontrollert avvikling på den første strømmen.
Deretter gjør den en endring mens klienten er frakoblet, beviser at ingen hendelse du gikk glipp av
spilles av på nytt, og mottar en ny oppdatering etter gjenopprettingen. Dette er en deterministisk
test av transporttap, ikke en test av TCP-feil eller omstart av underprosesser.

En gjenopprettingsløkke i produksjon bør rapportere frakoblingen, bruke begrenset
eksponentiell ventetid med jitter og ta hensyn til avbryting. Ikke prøv autentiserings- eller autorisasjonsfeil
på nytt i stillhet. Valider autorisasjonskonteksten på nytt før du bruker
en delt hurtigbuffer på nytt; [inndeling av hurtigbufferen](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
gjelder fortsatt etter en ny tilkobling.

> [!TIP]
> Hent data på nytt *etter* at den nye strømmen er bekreftet, ikke før. En endring som gjøres
> mellom ny henting og bekreftelsen, ville ellers gått tapt.

## Forstå serveren

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) bruker API-et på lavt nivå `Server` slik at den kan
beholde en referanse til lyttebehandleren:

- `InMemorySubscriptionBus` bærer hendelser innenfor én prosess. `add_task`
  publiserer `ResourceUpdated(uri="board://tasks")` til den etter at
  brettet
- `ListenHandler(bus)` leverer `subscriptions/listen`. Den sender
  bekreftelsen, filtrerer hendelser per strøm og merker hver ramme med
  abonnements-ID-en. `drain_subscriptions` kaller sin `close()` metode, som
  starter en kontrollert avslutning av hver strøm uten å vente på at de skal bli ferdige.
- Tavleresultatet har `ttlMs: 60000`. Levererte oppdateringshendelser fjerner klientens
  kopi før utløp, men tapte hendelser kan ikke gjøre det. Oppdater etter at du har lyttet på nytt.

`MCPServer` oppretter en buss og en behandler for deg. Publiser fra et verktøy med
`await ctx.notify_resource_updated(uri)` eller
`await ctx.notify_tools_changed()`. Send `subscriptions=False` for å slå
`subscriptions/listen` av.

Tavlen og bussen ligger i minnet: Hvis du starter eksempelunderprosessen på nytt, mister du
oppgavene. Bruk vedvarende programlagring hvis du trenger å gjenopprette tilstanden etter en
omstart av serveren; det gjør ikke dataene varige å koble til på nytt alene.

En buss i minnet når bare klienter som er koblet til samme prosess. Hvis du
kjører flere replikaer bak en lastbalanserer, sender du `MCPServer` eller
`ListenHandler` en `SubscriptionBus` som støttes av en delt publiserings- og abonnements
tjeneste, slik at hver replika ser hver hendelse.

## Bekreft atferden

Kjør [`solution/python`](solution/python/README.md)de 14 testene i
`test_subscriptions.py`. De bruker ekte SDK-klienter og bekrefter at:

- Bekreftelsen inneholder en abonnements-ID og det forespurte filteret.
- En oppdateringshendelse fjerner den bufrede tavlen, slik at neste lesing hentes fra serveren.
- Uten et abonnement forblir den bufrede tavlen utdatert til TTL-en utløper
  eller du oppdaterer den.
- En hendelse når bare strømmer med et filter som samsvarer med den.
- En kontrollert lukking avslutter løkken uten feil; en ny lytting får en ny
  ID, og ny henting returnerer den tapte endringen.
- En transport-EOF utløser `SubscriptionLost`. En ny klient og transport
  lytter på nytt med en ny ID, oppdaterer den fortsatt bufrede tavlen, mottar ingen avspilling av tapte hendelser
  og mottar påfølgende oppdateringer som normalt.
- Fremdrift fra `import_tasks` inneholder fremdriftstokenet for kallet og ingen
  abonnements-ID, mens endringshendelsen kommer på lyttestrømmen.
- Et nytt forsøk etter et tapt svar bruker en ny JSON-RPC-ID. Med en operasjonsnøkkel inneholder
  tavlen én oppgave, og overføringen inneholder én oppdatering. Uten en nøkkel inneholder
  tavlen to oppgaver, og overføringen inneholder to oppdateringer.
- Sporingskontrollen avviser en ukorrelert oppdatering, fremdrift som inneholder en
  abonnements-ID, og en forespørsel som angir `2025-11-25`.
- `add_task` avviser en tom tittel og en operasjonsnøkkel som er kortere enn åtte
  tegn; `import_tasks` avviser en tom batch.
- Den dokumenterte klienten skriver ut resultatet som ble vist tidligere, og den registrerte
  stdio-sporingen består kontrollen.

## Hva dette erstatter

`subscriptions/listen` erstatter `resources/subscribe`,
`resources/unsubscribe`, og den frittstående HTTP GET-hendelsesstrømmen. Med HTTP
får hver lytteforespørsel sin egen svarstrøm, og klienten avbryter ved å
lukke den. På en tilkobling som forhandlet fram en eldre protokollversjon, utløser
Python SDK-et `ListenNotSupportedError` og viser til det eldre
`subscribe_resource()` API-et. Se
[endringsloggen for 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
og [hva som ble endret 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Kildeopphav

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, og
  `src/mcp/server/mcpserver/context.py`.
- Transporttap-fixturen bruker
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [spesifikasjonen for abonnementer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Gå tilbake til [læringsløypen for modulen](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->