# Abonnementer og ændringshændelser

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær at få besked om ændringer i stedet for at forespørge gentagne gange. En klient åbner en
`subscriptions/listen` stream, fortæller hvilke ændringer den er interesseret i, og henter
kun data igen, når serveren rapporterer en ændring. Du lærer også, hvad du skal gøre, når
streamen slutter, for hændelser, du går glip af, bliver aldrig afspillet igen.

Tænk på et abonnement som en leveringsnotifikation. Du tjekker ikke hele tiden
din hoveddør. Du venter på beskeden og henter så pakken. Hvis din
telefon var slukket, tjekker du hoveddøren én gang, når den er tændt igen.

## Læringsmål

- Åbn en `subscriptions/listen` stream med et notifikationsfilter.
- Kontrollér det bekræftede filter og abonnements-id'et.
- Hent en ressource igen, når en `ResourceUpdated` hændelse indtræffer, og forstå, hvorfor
  SDK'et først fjerner den cachelagrede kopi.
- Skeln mellem en ordentlig lukning og en afbrudt stream.
- Lyt igen, og hent data igen, når en stream slutter.
- Skeln mellem lytte-streamen og et separat kald, der rapporterer fremdrift,
  ved hjælp af en optaget wire-trace.
- Prøv igen at udføre en skrivning, hvis svaret gik tabt, uden at anvende den to gange, ved hjælp af en
  nøgle til operationen på applikationsniveau.

## Forudsætninger

Gennemfør [klientlektionen](../02-client/README.md) og
[tilstandsløse anmodninger](../17-stateless-core/README.md).
[Caching-laboratoriet](../../04-PracticalImplementation/caching/README.md) forklarer
`ttlMs` og `cache_mode`, som denne lektion bruger.

| Sprog | Kørselstid | Fastlåst SDK-version | Instruktioner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-løsning](solution/python/README.md) |

Der kræves ingen cloudressourcer eller modellegitimationsoplysninger. Laboratoriet bruger kun
stdio-transporten. TypeScript- og C# versionerne er ikke implementeret her; deres
fravær er ikke tegn på en begrænsning i SDK'et.

## Sådan fungerer et abonnement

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

Klienten vælger de hændelser, den ønsker, med disse filterfelter. Alle er
valgfrie; hvis et felt udelades, modtager du ikke den pågældende hændelse.

| Filterfelt | Hændelse, som klienten modtager |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` for de angivne URI'er |

Specifikationen for [abonnementer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
fastlægger disse regler:

- Serveren **må ikke** sende en notifikationstype, som klienten ikke har anmodet om.
- Serveren **skal** først sende `notifications/subscriptions/acknowledged` .
  Filteret er det delmængde, som serveren har accepteret at overholde. Klienten **bør**
  sammenligne det med det, den anmodede om.
- Hver meddelelse på streamen indeholder
  `io.modelcontextprotocol/subscriptionId` i `_meta`. Værdien er
  JSON-RPC-id'et for `subscriptions/listen` anmodningen. På stdio skal klienter
  **bruge det til at knytte notifikationer til deres abonnement.** bruge det til at knytte notifikationer til deres abonnement.
- En klient **kan** have flere abonnementer på én gang.
- En server, der selv afslutter et abonnement, **bør** besvare den oprindelige
  `subscriptions/listen` anmodning med et `complete` resultat. Det er en ordentlig
  lukning.
- På stdio skal klienten efter en genopkobling **sende** igen. Serveren gemmer ingen abonnementsstatus.
  `subscriptions/listen` igen. Serveren gemmer ingen abonnementsstatus.

## Kør laboratoriet

Følg [README-filen til Python-løsningen](solution/python/README.md). Klienten
starter serveren som en underproces og gør derefter følgende:

1. Læser det tomme bræt.
2. Lytter efter opdateringer til `board://tasks`.
3. Tilføjer en opgave, venter på hændelsen og læser brættet igen.
4. Kalder `import_tasks` med et callback til fremdrift, mens lytte-streamen forbliver
   åben. Fremdrift kommer med kaldet; én ændringshændelse kommer på
   lytte-streamen.
5. Kalder `drain_subscriptions`, hvilket får serveren til at lukke alle åbne
   streams ordentligt, som den måske ville gøre under en udrulning.
6. Tilføjer endnu en opgave, mens ingen lytter.
7. Lytter igen og læser derefter brættet to gange: én gang fra cachen og én gang
   med `cache_mode="refresh"`.

Forventet output med sammenpressede mellemrum. Et bræts `revision` er dets antal
opgaver:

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

| Output | Hvad det viser |
| --- | --- |
| `honored` | Serveren accepterede hele filteret. Sammenlign det med din anmodning. |
| `board_after_event` | Brættets `ttlMs` er 60 sekunder, men læsningen returnerede alligevel friske data. SDK'et fjernede det cachelagrede bræt, før det gav dig hændelsen. |
| `import_progress` | `[done, total]` par fra `notifications/progress`. De hører til `import_tasks` kaldet, ikke abonnementet. |
| `import_event` | Batchen frembragte én ændringshændelse på lytte-streamen. |
| `first_stream_end` | Løkken sluttede uden fejl, så serveren lukkede streamen med vilje. |
| `cached_board_revision` | Den fjerde opgave blev tilføjet, mens ingen lyttede. Der kom ingen hændelse, så cachen indeholder stadig revision 3. |
| `refetched_board` | Når du henter igen efter at have lyttet igen, får du den ændring, du gik glip af. |

## Skeln mellem lytte-streamen og kaldestreamen

Et abonnement og et kald, der rapporterer fremdrift, er separate anmodninger, og hver
har sine egne meddelelser. Forveksl dem ikke:

| Du vil vide | Spørg med | Meddelelser indeholder |
| --- | --- | --- |
| »Fortæl mig, når brættet ændres« | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, lig med lytteanmodningens id |
| »Fortæl mig, hvordan denne anmodning forløber« | Enhver anmodning med `_meta.progressToken` | `params.progressToken`, lig med det token, som anmodningen sendte |

Optag den faktiske trafik for at se det. `--record` kører serveren bag
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), en stdio-proxy, der
skriver ét JSON-objekt pr. meddelelse:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Dette uddrag fra en optaget kørsel viser de to streams flettet sammen på én
stdio-forbindelse, kondenseret til én linje pr. meddelelse:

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

Kontrollen afviser tracen, hvis en anden anmodning end `server/discover` mangler
protokolversion `2026-07-28`, hvis bekræftelsen ikke har et abonnements-id, hvis
en opdatering ikke er knyttet til lytteanmodningen, hvis kaldet, der rapporterer
fremdrift, genbruger lytte-id'et, hvis fremdriften indeholder et abonnements-id, eller hvis
kaldet aldrig returnerer et resultat. Den sidste linje i en fuld trace er ofte en fejl
for den åbne `listen-2` anmodning, `-32000 Connection closed`: klienten lukkede
forbindelsen uden først at afslutte lytningen.

Optageren fungerer med alle sprog. Sæt den foran den serverkommando,
som klienten starter:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Prøv igen at udføre en mistet skrivning uden at duplikere den

Transporterne fra 2026-07-28 genoptager ikke en mistet respons. Når et svar aldrig
ankommer, kan klienten kun sende anmodningen igen, og et nyt forsøg er en **ny
anmodning med et nyt JSON-RPC-id**. Protokollen kan ikke fortælle klienten, om
det første forsøg allerede blev udført. For en læsning er det ufarligt. For en skrivning kan den
anvende ændringen to gange.

`add_task` accepterer en valgfri `operation_key` på 8 til 128 tegn. Klienten
opretter én nøgle for hver ændring, den har til hensigt at udføre, og sender den samme nøgle ved
hvert nyt forsøg på den ændring. Serveren registrerer resultatet for hver nøgle. En
gentagelse returnerer `Already applied: <original message>` og skriver ikke eller
udgiver igen.

Testene simulerer et mistet svar: optagerens relay dropper den første
`add_task` respons, så klienten får timeout efter ét sekund med
`MCPError(-32001, "Request 'tools/call' timed out")`, og SDK'et sender
`notifications/cancelled`. Skrivningen er allerede udført. Klienten prøver derefter igen:

| Nyt forsøg | Brættet bagefter | Opdateringer på ledningen | Svaret på det nye forsøg |
| --- | --- | --- | --- |
| Med `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Uden en nøgle | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python-SDK'et fletter identiske hændelser, som du endnu ikke har læst, så
> lytte-streamen leverede én hændelse i **begge** kørsler, selvom serveren sendte to
> uden en nøgle. Betragt en hændelse som et vink om at hente data igen, ikke som en ændringslog.
> Tæl ændringer ud fra dataene eller trafikken, aldrig ud fra de leverede hændelser.

Dette er tekniske fremgangsmåder, ikke protokolregler:

- Prøv igen efter timeouts og afbrudte forbindelser med den samme nøgle. Forsøg ikke lydløst
  igen efter fejl i godkendelse eller autorisation. Et værktøjsresultat med
  `isError: true` betyder, at kaldet blev udført; prøv ikke blindt igen.
- Annullering er en anmodning, ikke en garanti. Serveren kan nå at udføre skrivningen,
  før den ser `notifications/cancelled`.
- Dette bræt har én bruger, så dets nøgler gælder hele brættet. En rigtig tjeneste afgrænser
  nøgler til den, der kalder, og værktøjet, udløber dem efter en opbevaringsperiode og
  gemmer hver nøgle i samme transaktion som skrivningen.

## Håndtér alle måder, en stream kan slutte på

Hændelser afspilles aldrig igen, så alle afslutninger fører til samme genoprettelse: lyt
igen, og hent derefter alt, du er afhængig af, igen uden at bruge en cachelagret kopi. Den
eneste forskel er, hvordan du opdager, at streamen er slut.

| Sådan slutter den | Hvad Python-SDK'et gør | Hvad du gør |
| --- | --- | --- |
| Ordentlig lukning: serveren sender et `complete` resultat | Løkken `async for` slutter normalt | Lyt igen, når du er klar, og hent derefter data igen |
| Afbrudt stream: forbindelsen fejler uden et resultat | Løkken rejser `SubscriptionLost` | Opret forbindelse igen om nødvendigt, lyt igen, og hent derefter data igen |
| Din kode forlader `async with` blokken | SDK'et annullerer `subscriptions/listen` anmodningen | Intet, medmindre du stadig har brug for hændelser |
| Mere end 1.024 ulæste hændelser | SDK'et afslutter streamen som mistet og rejser `SubscriptionLost` | Læs hændelser hurtigt; lyt igen, og hent data igen |

Kald ikke gentagne gange `listen()` på en klient, der er afbrudt. Testen af
[afbrudt forbindelse](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) demonstrerer
genoprettelsesforløbet:

1. Registrér `SubscriptionLost` når serverens transportoutput lukkes uden et afsluttende
   resultat. `subscriptions/listen` resultat.
2. Forlad konteksterne for det gamle abonnement og den gamle klient, så deres opgaver ryddes op.
3. Åbn en **ny transport og klient**. En delt svarcache kan stadig indeholde
   et tilsyneladende friskt, men forældet bræt; genopkobling gør det ikke aktuelt.
4. Send `subscriptions/listen` igen, og kontrollér den nye bekræftelse og det nye filter.
5. Læs brættet med `cache_mode="refresh"` for at indhente de ændringer, du gik glip af.
6. Håndtér efterfølgende hændelser normalt. SDK'et fjerner den tilsvarende post, før
   det giver dig hver hændelse, så disse læsninger behøver ikke `refresh`.

Testen holder brættet i hukommelsen, mens forbindelsen udskiftes. Den lukker
en SDK-transport med hukommelsesstream for at frembringe EOF i stedet for at indsætte
`SubscriptionLost` eller kalde værktøjet til ordnet afvikling på den første stream.
Derefter foretager den en ændring, mens forbindelsen er afbrudt, beviser, at ingen overset hændelse
afspilles igen, og modtager en ny opdatering efter genoprettelsen. Dette er en deterministisk
test af transporttab, ikke en test af TCP-fejl eller genstart af underproces.

En genoprettelsesløkke i produktion bør rapportere afbrydelsen, anvende begrænset
eksponentiel backoff med jitter og respektere annullering. Forsøg ikke lydløst igen efter fejl i godkendelse
eller autorisation. Genvalidér autorisationskonteksten, før du genbruger
en delt cache; [cachepartitionering](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
gælder stadig efter en genopkobling.

> [!TIP]
> Hent data igen *efter* den nye stream er bekræftet, ikke før. Ellers ville en ændring, der sker
> mellem din genhentning og bekræftelsen, gå tabt.

## Forstå serveren

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) bruger det lavniveau- `Server` så den kan
beholde en reference til sin lyttehåndtering:

- `InMemorySubscriptionBus` bærer hændelser inden for én proces. `add_task`
  udgiver `ResourceUpdated(uri="board://tasks")` på den efter ændring af
  brættet.
- `ListenHandler(bus)` betjener `subscriptions/listen`. Den sender
  bekræftelsen, filtrerer hændelser pr. stream og mærker hver frame med
  abonnements-id'et. `drain_subscriptions` kalder sin `close()` metode, som
  starter en ordentlig lukning af alle streams uden at vente på, at de afsluttes.
- Board-resultatet har `ttlMs: 60000`. Leverede opdateringshændelser fjerner klientens
  kopi før udløb, men oversete hændelser kan ikke gøre det. Opdatér efter at have lyttet igen.

`MCPServer` opretter en bus og en handler for dig. Publicér fra et værktøj med
`await ctx.notify_resource_updated(uri)` eller
`await ctx.notify_tools_changed()`. Angiv `subscriptions=False` for at slå det
`subscriptions/listen` fra.

Boardet og bussen ligger i hukommelsen: Hvis eksemplets underproces genstartes, går dets
opgaver tabt. Brug vedvarende programlagring, hvis du har brug for at gendanne tilstanden efter en
servergenstart; det gør ikke data vedvarende blot at oprette forbindelse igen.

En bus i hukommelsen når kun klienter, der er forbundet til den samme proces. Hvis du
kører flere replikaer bag en belastningsfordeler, skal du angive `MCPServer` eller
`ListenHandler` en `SubscriptionBus` der er understøttet af en delt publicerings-/abonnementstjeneste,
så alle replikaer modtager alle hændelser.

## Bekræft funktionsmåden

Kør [`solution/python`](solution/python/README.md)de 14 tests i
`test_subscriptions.py`. De bruger rigtige SDK-klienter og bekræfter, at:

- Kvitteringen indeholder et abonnements-id og det ønskede filter.
- En opdateringshændelse fjerner det cachelagrede board, så den næste læsning når serveren.
- Uden et abonnement forbliver det cachelagrede board forældet, indtil dets TTL udløber
  eller du opdaterer det.
- En hændelse når kun de streams, hvis filter matcher den.
- En kontrolleret lukning afslutter løkken uden fejl; en ny lytning får et nyt
  id, og en ny hentning returnerer den oversete ændring.
- En EOF i transporten udløser `SubscriptionLost`. En ny klient og transport
  lytter igen med et nyt id, opdaterer det stadig cachelagrede board, modtager ingen genafspilning
  af oversete hændelser og modtager efterfølgende opdateringer som normalt.
- Fremdrift fra `import_tasks` medfører kaldets fremdriftstoken og intet
  abonnements-id, mens dets ændringshændelse ankommer via lytningens stream.
- Et nyt forsøg efter et mistet svar bruger et nyt JSON-RPC-id. Med en operationsnøgle indeholder
  boardet én opgave, og der sendes én opdatering over ledningen. Uden en nøgle indeholder
  boardet to opgaver, og der sendes to opdateringer over ledningen.
- Sporingskontrollen afviser en ikke-korreleret opdatering, fremdrift, der indeholder et
  abonnements-id, og en anmodning, der angiver `2025-11-25`.
- `add_task` afviser en tom titel og en operationsnøgle, der er kortere end otte
  tegn; `import_tasks` afviser en tom batch.
- Den dokumenterede klient udskriver det viste output, og dens registrerede
  stdio-spor består kontrollen.

## Hvad dette erstatter

`subscriptions/listen` erstatter `resources/subscribe`,
`resources/unsubscribe`, og den separate HTTP GET-hændelsesstream. Via HTTP
får hver lytteanmodning sin egen svarstream, og klienten annullerer ved at
lukke den. På en forbindelse, der har forhandlet en tidligere protokolversion,
udløser Python SDK'et `ListenNotSupportedError` og henviser dig til den ældre
`subscribe_resource()` API. Se
[ændringsloggen for 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
og [hvad der ændrede sig den 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Kildeoprindelse

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, og
  `src/mcp/server/mcpserver/context.py`.
- Testfixturen for transporttab bruger
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [specifikationen for abonnementer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Vend tilbage til [læringsforløbet for modulet](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->