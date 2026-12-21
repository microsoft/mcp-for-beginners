# Behandl realtidsdata via MCP

> Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kørbare eksempler bruger Python **3.13.17** og `mcp` **2.3.0** fra
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trin 5 · Avanceret · Anslået 60–120 minutter**, eksklusive opsætning, downloads
og klargøring af cloudmiljø. Gennemfør [Modul 09](../../09-CaseStudy/README.md)
og klargør [det lokale testmiljø](../README.md#run-and-validate).
En broker er en tjeneste, der modtager og distribuerer hændelser mellem applikationer.
Et Pulsar-abonnement definerer, hvordan forbrugere deler og bekræfter meddelelser.
Server-Sent Events (SSE) er en måde, hvorpå en server kan sende hændelser over HTTP.

## Læringsmål

- Skeln mellem datastreaming fra en broker og streaming af MCP-svar.
- Behandl en afgrænset hændelsesbatch med statusopdateringer, der er knyttet til anmodningen.
- Anvend politikker for backpressure, annullering, rækkefølge og genafspilning.
- Vælg mellem et opgave-id, et abonnement og status for anmodningen, og
  håndter fejl for hver af dem.
- Design en Kafka/Pulsar-integration bag et interoperabelt MCP-endepunkt.

## Kør eksemplet

Begynd med `stream_observations` i
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Den behandler 1-10
syntetiske observationer, rapporterer status efter hver enkelt og returnerer et endeligt
struktureret resultat. De syntetiske værdier er eksplicitte testdata, ikke en
produktionsmæssig reserve, når en broker svigter.

Fra `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Testen kalder via det officielle SDK, bekræfter observationsrækkefølgen og de
tre statusopdateringer og kontrollerer det endelige `resultType: "complete"`.
I klientoutputtet skal du se efter et resultat med tre observationer med
sekvensværdier `0`, `1`og `2`. Hvis Python-importen mislykkes, skal du aktivere
miljøet fra [modulets opsætning](../README.md#run-and-validate).
Den [køadapter](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstrerer afgrænsede
enkeltmeddelelseskøer og deterministisk oprydning af transporten.

## Tre forskellige streams

| Stream | Formål | Levetid |
| --- | --- | --- |
| Broker-emne | Varige hændelser og kontrolpunkter | Uafhængig af MCP |
| Værktøjssvar/status | Rapportér arbejde for én handling | Den anmodning |
| `subscriptions/listen` | Valgfrie ændringsmeddelelser | Én POST-stream |

Send ikke vilkårlige telemetridata som MCP-meddelelser om ressourceændringer, og hold heller ikke
en værktøjsanmodning åben for evigt som et generisk broker-abonnement. Eksponér afgrænsede
forespørgsler, snapshots eller markør-id'er udstedt af serveren, som passer til
applikationen. Id'er skal udløbe, kunne tilbagekaldes og autoriseres ved hver brug.

MCP har ingen forbindelsesdækkende initialisering eller protokolsession. En afbrudt
svarstream mister sin igangværende anmodning; den aktuelle Streamable HTTP
genoptager ikke via SSE-hændelses-id'er eller `Last-Event-ID`. En applikationsmarkør kan
understøtte bevidst genafspilning, men den gør ikke transporten genoptagelig.

## Spørg igen senere, fortæl mig, når det ændrer sig, eller fortæl mig, hvordan det går

Når en klient ikke bare kan vente på et svar, stiller den et af tre
spørgsmål. MCP 2026-07-28 besvarer hvert spørgsmål med en forskellig mekanisme, og hver
mekanisme fejler på sin egen måde. Vælg ud fra det spørgsmål, du stiller, ikke ud fra ordet
»streaming«:

| Mønster | MCP-mekanisme | Stream, der bruges | Hvem starter den | Hvad sker der ved fejl | Hvad klienten gør bagefter | Øvelse |
| --- | --- | --- | --- | --- | --- | --- |
| **Spørg igen senere** | Tasks-udvidelsen, `io.modelcontextprotocol/tasks`. Det er en betaudvidelse, som du tilvælger, ikke en del af kerneprotokollen. Et kald returnerer et opgave-id; derefter bruger du `tasks/get`, `tasks/update`, og `tasks/cancel`. | Ingen holdes åben. Hver afstemning er en kort anmodning med sit eget svar. | Klienten angiver udvidelsen. Serveren afgør for hver anmodning, om den skal returnere et id. | En anden kalenders `tasks/get` får `-32602`. En `tasks/cancel` bekræftes, mens opgaven stadig er `working`. | Gem opgave-id'et i varig lagring, og afstem med `pollIntervalMs` indtil opgaven når en terminalstatus. | [Tasks-øvelse](../mcp-tasks/README.md#run-the-lab) |
| **Fortæl mig, når kataloget ændres** | Kernefunktion `subscriptions/listen`, med filtre såsom `toolsListChanged` eller `resourceSubscriptions`, en bekræftelse og meddelelser mærket med abonnements-id'et. | Lytteanmodningens egen langvarige svarstream. | Klienten ved at angive de meddelelsestyper, den ønsker. | Streamen afsluttes uden et `subscriptions/listen` resultat. En ændring, der skete, mens forbindelsen var nede, afspilles ikke igen. | Lyt igen med et nyt anmodnings-id, afvent den nye bekræftelse, og genlæs derefter det, du er afhængig af. | [Abonnementsøvelse](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Fortæl mig, hvordan denne anmodning går** | Kernefunktion `notifications/progress`, sammenholdt med den `progressToken` anmodning, der blev sendt i `_meta`. | Svarstreamen for den ene anmodning. | Klienten ved at sende en `progressToken`. Serveren vælger, om den vil rapportere. | Svaret går tabt, efter at status er nået til 2 af 2. Intet genoptager streamen eller leverer svaret igen. | Læs igen for at finde ud af udfaldet, eller send en ny anmodning med et nyt anmodnings-id. Medtag en handlingsnøgle ved skrivning. | [Abonnementsøvelse, kald-stream](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Du kan bruge dem sammen. Abonnementsøvelsen holder en lyttestream åben
samtidig med, at den kalder et værktøj, der rapporterer status, og klienten skelner mellem de to
ved hjælp af `subscriptionId` og `progressToken`.

### Indsaml og kontrollér sporene

Hvert fejlspor nedenfor stammer fra en faktisk kørsel af øvelsernes egen serverkode,
ikke fra et håndskrevet eksempel. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) kører
hvert scenarie i en separat Python-proces, registrerer alle meddelelser og fremkalder
én fejl. Kør `05-AdvancedTopics/mcp-realtimestreaming/traces`:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` kører begge øvelser igen og sammenligner en ny indsamling med de gemte
testdata. Den udskriver `Checked 3 fixtures: a fresh capture of each lab matches.`
Kør scriptet uden `--check` for at omskrive testdataene, når en øvelse ændres.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) læser kun de gemte testdata, så den
behøver ikke netværksadgang. Den afsluttes med `Ran 19 tests` og `OK`, og hver test er
navngivet efter den påstand, den kontrollerer, såsom
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Hvert uddrag er forkortet til én linje pr. meddelelse:

- `->` er klient til server, `<-` er server til klient, og `XX` er en server
  meddelelse, som testrelæet kasserede.
- `#` linjer viser, hvad klientappen så, eller et trin, som øvelsen udførte.
- Uddragene udelader `jsonrpc`, den anmodningsspecifikke `_meta` (protokolversion,
  klientoplysninger og funktioner), cachetip, TTL'er, opgavetidsstempler,
  `isError: false`, indhold `type`og en ressources `uri` og `mimeType` i
  læseresultater. De udelader også `server/discover` og `tools/list`
  udvekslinger. De bevarer `progressToken` og abonnements-id'et. Testdataene
  indeholder alle meddelelser, og `test_readme_excerpts_come_from_the_fixtures`
  kontrollerer hver uddragslinje mod dem.

### Fejlspor: spørg igen senere

Kilde: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
indsamlet fra [Python Tasks-øvelsen](../mcp-tasks/solution/python/README.md)
via Streamable HTTP i hukommelsen. Hvert `->` og `<-` par består af én POST og dens
HTTP-svar. Alice og Bob er separate klienter med hver deres bearer
tokens, så de starter begge med anmodnings-id 1, og `server/discover`. `<taskId>`
erstatter det tilfældige opgave-id, så testdataene aldrig registrerer `Authorization`
headeren.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**Hvad det viser:** et opgave-id er ikke en adgangskode, og en annullerings-
bekræftelse betyder ikke, at arbejdet er slut. Bob afvises, og Alices opgave
forbliver `working` indtil en senere afstemning viser `cancelled`.

I et `tasks/get` svar `resultType: "complete"` beskriver svaret selv,
og `status` beskriver opgaven. Disse regler stammer fra
[Tasks-specifikationen](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Annullering af opgaver](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  »Ved succes **SKAL** serveren bekræfte anmodningen med et tomt
  resultat.« Opgavens observerbare status "**KAN** forblive `working` (eller en anden
  ikke-terminal status) efter bekræftelsen.« »Annullering er
  **kooperativ**: Anmodningen signalerer hensigten, og serveren beslutter, om
  og hvornår den vil efterkomme den.«
- [Sikkerhedshensyn](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  »Servere **SKAL** udføre godkendelses- og autorisationstjek for hver
  opgaverelateret anmodning for at sikre, at klienten har tilladelse til at få adgang til en
  opgave.«
- [Afstemning af opgaver](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  »Klienter **BØR** gemme opgave-id'er i varig lagring, så afstemning kan
  genoptages efter et nedbrud eller en genstart.«

For et »Ugyldigt eller ikke-eksisterende `taskId`« siger specifikationens
[protokolfejl](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
»Servere **SKAL** returnere denne fejl for `tasks/get`«, hvilket betyder `-32602`.
Specifikationen definerer ikke en fejl for en anden opkalders opgave. At returnere samme
`-32602` er øvelsens
[praksis](../mcp-tasks/README.md#practice-in-this-lab), så en opkalder ikke kan
finde ud af, om en andens opgave findes. Specifikationen tillader også en klient at stoppe
afstemningen, når den kalder `tasks/cancel`. Hvis udfaldet er vigtigt for dig, skal du fortsætte
afstemningen: arbejdet kan stadig blive færdigt som `completed`.

### Fejlspor: fortæl mig, når kataloget ændres

Kilde:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
indsamlet fra [abonnementsøvelsen](../../03-GettingStarted/19-subscriptions/README.md)
via det officielle SDK's streams i hukommelsen, som indeholder de samme meddelelser som
stdio. `A`, `writer`, og `B` er tre klientforbindelser til én server og
én tavle. Anmodnings-id'erne er SDK'ets egne, og intet er sløret.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Hvad det viser:** den nye lyttestream får et nyt id og en ny
bekræftelse, men ikke den ændring, den gik glip af. Klienten får kun kendskab til
`Missed during disconnect` ved at genlæse tavlen, som gik fra
revision 0 til revision 1.

Disse regler stammer fra siden
[Abonnementer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Bekræftelse](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  »Serveren **SKAL** sende `notifications/subscriptions/acknowledged` som den første meddelelse med abonnementets id i
  under `_meta` Gradvis lukning
  `io.modelcontextprotocol/subscriptionId`".
- [en transport, der lukker uden afslutningsresultatet, »angiver en](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  uventet afbrydelse, som klienten
  KAN **behandle som en grund til at** genoprette forbindelsen.« På stdio »SKAL klienten
  sende **igen** for at `subscriptions/listen` genoprette sine abonnementer — serveren bevarer ingen abonnementstilstand
  på tværs af genforbindelser.«
  Intet på den nye stream leverer den oversprungne ændring igen, så genlæsning efter

den nye bekræftelse er måden, klienten indhenter det forsømte på. Øvelsen abonnerer på én
ressources opdateringer. Filtrene
og `toolsListChanged`, `promptsListChanged`bruger den samme lyttestream, bekræftelse og
`resourcesListChanged` gendannelse, men dette spor afprøver dem ikke.
Fejlspor: fortæl mig, hvordan denne anmodning går

### Kilde:

progress-request-status.json [indsamlet fra abonnementsøvelsens](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
og `import_tasks` værktøjer via `add_task` de samme streams i hukommelsen. Forbindelse
har allerede lyttestreamen `C` åben. Relæet kasserer to svar:
`listen-1` resultatet efter `import_tasks` begge statusmeddelelser og svaret på en nøglebaseret
. SDK'ets `add_task`timeout på ét sekund rapporterer derefter
Hvad det viser `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**status nåede 2 af 2, men svaret kom aldrig, så:** Svarformatet er ugyldigt.
fremskridtene fortalte klienten, at arbejdet var i gang, ikke hvordan det endte. Klienten
finder ud af, hvordan importen gik, ved at læse resultatet og gentager skrivningen som en ny anmodning
(ID 4, ikke 3) med den samme operationsnøgle, som serveren ikke anvender
to gange.

Disse regler stammer fra specifikationen:

- [Ændringslog, større ændring 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Anmodningsafgrænsede notifikationer såsom `notifications/progress` og
  `notifications/message` fortsætter med at blive sendt på svarstreamen for den
  anmodning, de vedrører, ikke den `subscriptions/listen` stream."
- [Ændringslog, større ændring 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Hvis en svarstream afbrydes, går den igangværende anmodning tabt; klienter **SKAL**
  sende den igen som en ny anmodning med et nyt anmodnings-id".
- [Fremskridt](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "Fremskridtsnotifikationer **SKAL** stoppe efter fuldførelse".
- [Annullering](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  på stdio: "Klienten **SKAL** sende en `notifications/cancelled`
  notifikation, der henviser til anmodnings-id'et." På Streamable HTTP er "Lukning af
  SSE-svarstreamen annulleringssignalet."

På disse streams i hukommelsen deler listen-opdateringen og fremskridtsnotifikationerne, ligesom på stdio,
én kanal; `subscriptionId` og `progressToken` hold dem adskilt. På
Streamable HTTP ville fremskridtsmeddelelserne blive sendt på `tools/call` POST-anmodningens egen SSE
svarstream. `-32001` er Python SDK'ets timeoutkode, ikke en fejl i specifikationen:
ændringsloggen overlader `-32000` til `-32019` at blive defineret af implementeringen. Argumentet for
`operation_key` er laboratoriets tekniske praksis, ikke en protokolfunktion; se
funktionen; se [reliability sidecars](../../08-BestPractices/reliability-sidecars/README.md).

## Forbind Kafka eller Pulsar bag et værktøj

Behold MCP-standardserveren som den offentlige grænseflade, og brug en brokerforbruger internt. For Kafka skal du definere topic
partitionstilladelser,/ejerskab af consumer-grupper, offset-commit, håndtering af dubletter. For Pulsar skal du
definere abonnementstype, kvitteringer, negative kvitteringer og
politik for genlevering. Brug ikke et emne eller abonnement angivet af en model til at omgå
en tilladelsesliste.
en tilladelsesliste.

Begræns interne køer, og brug backpressure i stedet for ubegrænset hukommelse.
Videregiv deadlines og annullering, og luk forbrugere under oprydning
ved livscyklusafslutning. Adskil kvittering for modtagelse fra vellykket behandling.
Registrer et sikkert checkpoint først, når din applikationsinvariant er opfyldt.
Hverken MCP eller en broker sikrer automatisk, at en bivirkning udføres præcis én gang.

For IoT skal du bruge hændelsestid og tolerere forsinkede målinger. Ved finansielle eller operationelle
beslutninger må du ikke sidestille lav latenstid med korrekthed; fastlæg politikker for forældede data og
hændelser i forkert rækkefølge. Til analyser skal du adskille genafspilnings-/og backfill-arbejdsbelastninger fra
interaktive anmodninger og beskytte delte kvoter.

## Afprøvning og evidensens begrænsninger

Erstat den syntetiske observationsproducent med en broker, du selv styrer, mens du beholder
den afgrænsede værktøjsgrænseflade. Test dubletter og hændelser i forkert rækkefølge, forbruger-
fejl, en udløbet markør, annullering og en fuld intern kø. Mål
hændelsernes alder fra start til slut samt anmodningernes latenstid.

Det lokale eksempel afprøver MCP-grænsen; det dokumenterer ikke liveforbindelse til
Kafka/Pulsar, holdbar genafspilning, cloud-udrulning, gennemløb eller en
komplet platform til hændelsesbehandling. Test dette med klargjorte brokers.

Fejlsporene bruger transport i hukommelsen og et falsk ur. De viser ikke
et reelt netværksudfald, en Streamable HTTP-svarstream, der afbrydes midt i fremskridtsmeddelelserne,
eller# Tasks-laboratoriet.

## Tjek og opsummer

Er fremskridtsstreamen fra ét værktøjskald et holdbart brokerabonnement?
Nej. Den hører til den pågældende anmodning; holdbar genafspilning og checkpoints er særskilte
anliggender for applikationen og brokeren. Det lokale eksempel behandler et afgrænset
syntetisk batch, ikke livehændelser.

En server har kvitteret for din `tasks/cancel`. Er arbejdet stoppet? Ikke
nødvendigvis. Annullering er samarbejdsbaseret, så fortsæt med at spørge, hvis resultatet
er vigtigt. Og hvis din listen-stream afbrydes, så lyt igen og læs igen: Den nye
stream afspiller ikke det, du gik glip af.

## Hvad er det næste?

**Forrige:** [websøgning](../web-search-mcp/README.md) ·
**Næste:** [websøgning i realtid](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->