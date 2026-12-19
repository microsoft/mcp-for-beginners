# Verwerk realtimegegevens via MCP

> Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uitvoerbare voorbeelden gebruiken Python **3.13.17** en `mcp` **2.3.0** uit
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Geavanceerd · Geschatte duur 60–120 minuten**, exclusief installatie, downloads
en cloudinrichting. Voltooi [Module 09](../../09-CaseStudy/README.md)
en bereid de [lokale testomgeving](../README.md#run-and-validate).
Een broker is een service die gebeurtenissen tussen applicaties ontvangt en distribueert.
Een Pulsar-abonnement bepaalt hoe consumenten berichten delen en bevestigen.
Server-sent events (SSE) zijn een manier waarop een server gebeurtenissen via HTTP kan verzenden.

## Leerdoelen

- Maak onderscheid tussen gegevensstreaming via een broker en streaming van MCP-antwoorden.
- Verwerk een begrensde gebeurtenisbatch met voortgang die aan een verzoek is gekoppeld.
- Pas beleid toe voor backpressure, annulering, volgorde en opnieuw afspelen.
- Kies tussen een taakhandle, een abonnement en voortgang van een verzoek, en
  herstel van de fouten van elk daarvan.
- Ontwerp een Kafka-/Pulsar-integratie achter een interoperabel MCP-eindpunt.

## Het voorbeeld uitvoeren

Begin met `stream_observations` in
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Het verwerkt 1-10
synthetische waarnemingen, rapporteert na elke waarneming de voortgang en retourneert een definitief
gestructureerd resultaat. De synthetische waarden zijn expliciete testgegevens, geen
productieterugvaloptie wanneer een broker uitvalt.

Van `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

De test gebruikt de officiële SDK, controleert de volgorde van waarnemingen en de
drie voortgangsupdates, en controleert het uiteindelijke `resultType: "complete"`.
Zoek in de clientuitvoer naar een resultaat met drie waarnemingen met
reekswaarden `0`, `1`, en `2`. Als de Python-import mislukt, activeer dan de
omgeving uit de [module-installatie](../README.md#run-and-validate).
De [queue-adapter](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstreert begrensde
wachtrijen met één bericht en deterministische transportopruiming.

## Drie verschillende streams

| Stream | Doel | Levensduur |
| --- | --- | --- |
| Broker-topic | Duurzame gebeurtenissen en controlepunten | Onafhankelijk van MCP |
| Voortgang van toolantwoord/voortgang | Werk voor één bewerking rapporteren | Dat verzoek |
| `subscriptions/listen` | Meldingen over wijzigingen waarvoor is aangemeld | Eén POST-stream |

Verstuur geen willekeurige telemetrie als MCP-meldingen over resourcewijzigingen en houd
een toolverzoek niet voor onbepaalde tijd open als generiek brokerabonnement. Bied begrensde
query's, momentopnamen of door de server aangemaakte cursortokens aan die geschikt zijn voor de
toepassing. Tokens moeten verlopen en kunnen worden ingetrokken, en bij elk gebruik moet de autorisatie worden gecontroleerd.

MCP heeft geen initialisatie of protocolsessie die voor de hele verbinding geldt. Bij een verbroken
antwoordstream gaat het verzoek dat op dat moment wordt verwerkt verloren; de huidige Streamable HTTP
hervat niet via SSE-gebeurtenis-ID's of `Last-Event-ID`. Een toepassingscursor kan
bewust opnieuw afspelen ondersteunen, maar biedt geen hervatbaarheid van het transport.

## Vraag het later opnieuw, vertel me wanneer het verandert of vertel me hoe het gaat

Wanneer een client niet gewoon op een antwoord kan wachten, stelt die een van drie
vragen. MCP 2026-07-28 beantwoordt elke vraag met een ander mechanisme, en elk
mechanisme faalt op een andere manier. Kies op basis van de vraag die je stelt, niet op basis van het woord
"streaming":

| Patroon | MCP-mechanisme | Gebruikte stream | Wie start deze | Wat gebeurt er bij een fout | Wat de client vervolgens doet | Practicum |
| --- | --- | --- | --- | --- | --- | --- |
| **Vraag het later opnieuw** | De Tasks-extensie, `io.modelcontextprotocol/tasks`. Dit is een Beta-extensie waarvoor je je moet aanmelden, geen onderdeel van het kernprotocol. Een aanroep retourneert een taakhandle; daarna gebruik je `tasks/get`, `tasks/update`, en `tasks/cancel`. | Er wordt geen stream opengehouden. Elke pollingaanvraag is een kort verzoek met een eigen antwoord. | De client declareert de extensie. De server bepaalt per verzoek of er een handle wordt geretourneerd. | De `tasks/get` van een andere aanroeper krijgt `-32602`. Een `tasks/cancel` wordt bevestigd terwijl de taak nog `working`. | Bewaar de taak-ID in duurzame opslag en voer polling uit met `pollIntervalMs` totdat de taak een eindstatus bereikt. | [Practica over Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Vertel me wanneer de catalogus verandert** | Kernprotocol `subscriptions/listen`, met filters zoals `toolsListChanged` of `resourceSubscriptions`, een bevestiging en meldingen met de abonnements-ID als label. | De eigen, langdurige antwoordstream van het luisterverzoek. | De client, door de gewenste meldingstypen op te geven. | De stream eindigt zonder een `subscriptions/listen` resultaat. Een wijziging die plaatsvond terwijl de verbinding was verbroken, wordt niet opnieuw afgespeeld. | Luister opnieuw met een nieuwe verzoek-ID, wacht op de nieuwe bevestiging en lees daarna opnieuw wat je nodig hebt. | [Practica over abonnementen](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Vertel me hoe dit verzoek verloopt** | Kernprotocol `notifications/progress`, gekoppeld aan de `progressToken` die het verzoek heeft verzonden in `_meta`. | De antwoordstream van dat ene verzoek. | De client, door een `progressToken`te verzenden. De server kiest of hij erover rapporteert. | Het antwoord gaat verloren nadat de voortgang 2 van 2 heeft bereikt. Niets hervat de stream of levert het antwoord opnieuw af. | Lees opnieuw om de uitkomst te achterhalen, of stuur een nieuw verzoek met een nieuwe verzoek-ID. Voeg bij een schrijfbewerking een bewerkingssleutel toe. | [Practica over abonnementen, aanroepstream](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Je kunt ze samen gebruiken. In het practicum over abonnementen blijft een luisterstream open
terwijl de tool wordt aangeroepen die voortgang rapporteert, en de client de twee onderscheidt
aan de hand van `subscriptionId` en `progressToken`.

### De traces vastleggen en controleren

Elke fouttrace hieronder komt van een echte uitvoering van de eigen servercode van de practica,
niet van een met de hand geschreven voorbeeld. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) voert
elk scenario in een afzonderlijk Python-proces uit, registreert elk bericht en injecteert
één fout. Voer vanuit `05-AdvancedTopics/mcp-realtimestreaming/traces`het volgende uit:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` voert beide practica opnieuw uit en vergelijkt een nieuwe vastlegging met de opgeslagen
testgegevens. Het geeft `Checked 3 fixtures: a fresh capture of each lab matches.`
Voer het script uit zonder `--check` om de testgegevens bij te werken nadat een practicum is gewijzigd.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) leest alleen de opgeslagen testgegevens, dus
heeft geen netwerk nodig. Het eindigt met `Ran 19 tests` en `OK`, en elke test is
genoemd naar de bewering die deze controleert, zoals
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Elk fragment is ingekort tot één regel per bericht:

- `->` is van client naar server, `<-` is van server naar client en `XX` is een server
  bericht dat door de testrelay is gedropt.
- `#` regels tonen wat de clientapp heeft waargenomen, of een stap die het practicum heeft uitgevoerd.
- De fragmenten laten `jsonrpc`weg, de protocolversie per verzoek, `_meta` (clientgegevens en mogelijkheden
  ; cachehints, TTL's, tijdstempels van taken,), inhoud
  `isError: false`en de `type`van een resource `uri` en `mimeType` in
  leesresultaten. Ook de uitwisselingen voor `server/discover` en `tools/list`
  worden weggelaten. Ze behouden `progressToken` en de abonnements-ID. De testgegevens
  bevatten elk bericht, en `test_readme_excerpts_come_from_the_fixtures`
  controleert elke regel van de fragmenten aan de hand daarvan.

### Fouttrace: vraag het later opnieuw

Bron: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
vastgelegd vanuit het [Python-practicum over Tasks](../mcp-tasks/solution/python/README.md)
via Streamable HTTP in het geheugen. Elk `->` - en `<-` -paar bestaat uit één POST en het bijbehorende
HTTP-antwoord. Alice en Bob zijn afzonderlijke clients met hun eigen bearer
tokens, dus elk begint bij verzoek-ID 1 met `server/discover`. `<taskId>`
vervangt de willekeurige taak-ID, en de testgegevens leggen de `Authorization`
header niet vast.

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

**Wat dit laat zien:** een taakhandle is geen inloggegeven en een annuleringsbevestiging betekent niet dat het werk is afgelopen. Bob wordt geweigerd en de taak van Alice
blijft
totdat een latere pollingaanvraag `working` laat zien `cancelled`.

In een `tasks/get` antwoord `resultType: "complete"` beschrijft
het antwoord zelf, `status` en beschrijft de taak. Deze regels komen uit de
[Tasks-specificatie](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Taak annuleren](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  "Bij succes **MOET** de server het verzoek bevestigen met een leeg
  resultaat." De waarneembare status van de taak "**MAG** blijven `working` (of een andere
  niet-terminale status hebben) na de bevestiging." "Annulering is
  **coöperatief**: Het verzoek geeft aan dat annulering wordt gewenst, en de server bepaalt
  of en wanneer daaraan gehoor wordt gegeven."
- [Beveiligingsoverwegingen](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  "Servers **MOETEN** bij elk taakgerelateerd verzoek
  authenticatie- en autorisatiecontroles uitvoeren om te waarborgen dat de client toestemming heeft om toegang te krijgen tot een
  taak."
- [Polling van taken](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  "Clients **BEHOREN** taak-ID's op te slaan in duurzame opslag, zodat het pollen kan
  worden hervat na een crash of herstart."

Voor een "Ongeldige of niet-bestaande `taskId`", stellen de
[protocolfouten](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
van de specificatie: "Servers **MOETEN** deze fout retourneren voor `tasks/get`", oftewel `-32602`. De
specificatie definieert geen fout voor de taak van een andere aanroeper. Dezelfde fout retourneren
`-32602` is de
[werkwijze van het practicum](../mcp-tasks/README.md#practice-in-this-lab), zodat een aanroeper niet kan
achterhalen of de taak van iemand anders bestaat. De specificatie staat een client ook toe te stoppen met
pollen zodra deze `tasks/cancel`aanroept. Als de uitkomst belangrijk voor je is, blijf dan
pollen: het werk kan nog steeds eindigen als `completed`.

### Fouttrace: vertel me wanneer de catalogus verandert

Bron:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
vastgelegd vanuit het [practicum over abonnementen](../../03-GettingStarted/19-subscriptions/README.md)
via de streams in het geheugen van de officiële SDK, die dezelfde berichten doorgeven als
stdio. `A`, `writer`, en `B` zijn drie clientverbindingen met één server en
één bord. De verzoek-ID's zijn die van de SDK zelf en niets is gemaskeerd.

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

**Wat dit laat zien:** de nieuwe luisterstream krijgt een nieuwe ID en een nieuwe
bevestiging, maar niet de wijziging die deze heeft gemist. De client ontdekt de wijziging
`Missed during disconnect` alleen door het bord opnieuw te lezen, dat van
revisie 0 naar revisie 1 is gegaan.

Deze regels komen van de pagina
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Bevestiging](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  "De server **MOET** verzenden `notifications/subscriptions/acknowledged` als het
  eerste bericht dat de abonnements-ID bevat in `_meta` onder
  `io.modelcontextprotocol/subscriptionId`".
- [Gecontroleerd afsluiten](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  een transport dat wordt afgesloten zonder het voltooiingsresultaat "duidt op een
  onverwachte verbreking, die de client **MAG** behandelen als aanleiding om
  opnieuw verbinding te maken." Bij stdio "MOET de client **opnieuw** verzenden `subscriptions/listen` om
  de abonnementen te herstellen — de server bewaart geen abonnementsstatus
  tussen verbindingen."

Niets op de nieuwe stream levert de gemiste wijziging opnieuw af, dus door na
de nieuwe bevestiging opnieuw te lezen, kan de client de achterstand inhalen. Het practicum abonneert zich op updates van één
resource. De `toolsListChanged`, `promptsListChanged`, en
`resourcesListChanged` filters gebruiken dezelfde luisterstream, bevestiging en
herstel, maar deze trace test ze niet.

### Fouttrace: vertel me hoe dit verzoek verloopt

Bron: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
vastgelegd vanuit de `import_tasks` en `add_task` tools van het practicum over abonnementen via
dezelfde streams in het geheugen. Verbinding `C` heeft al een luisterstream
`listen-1` open. De relay laat twee antwoorden vallen: het `import_tasks` resultaat na
beide voortgangsmeldingen, en het antwoord op een verzoek met een sleutel `add_task`. De
time-out van één seconde van de SDK meldt vervolgens `-32001`.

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

**Wat dit laat zien:** de voortgang bereikte 2 van 2, maar het antwoord kwam nooit aan, dus
voortgang vertelde de client dat er werk werd uitgevoerd, niet hoe het afliep. De client
verneemt de uitkomst van de import door deze te lezen, en probeert de schrijfactie opnieuw als een nieuw verzoek met
(aanvraag-ID 4, niet 3) dezelfde bewerkingssleutel, die de server niet
twee keer toepast.

Deze regels komen uit de specificatie:

- [Changelog, belangrijke wijziging 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Aanvraaggebonden meldingen zoals `notifications/progress` en
  `notifications/message` blijven stromen op de responsstream van het
  verzoek waarop ze betrekking hebben, niet op de `subscriptions/listen` stream".
- [Changelog, belangrijke wijziging 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Bij een verbroken responsstream gaat het verzoek dat nog in behandeling is verloren; clients **MUST**
  moeten het opnieuw indienen als een nieuw verzoek met een nieuwe aanvraag-ID".
- [Voortgang](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "Voortgangsmeldingen **MUST** stoppen na voltooiing".
- [Annulering](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  bij stdio moet "de client **MUST** een `notifications/cancelled`
  melding versturen met daarin de aanvraag-ID." Bij Streamable HTTP is "het sluiten van de
  SSE-responsstream het annuleringssignaal."

Op deze in-memory streams delen de luisterupdate en de voortgang, net als bij stdio,
één kanaal; `subscriptionId` en `progressToken` houden ze die gescheiden. Bij
Streamable HTTP zou de voortgang via de eigen SSE van de `tools/call` POST
-responsstream lopen. `-32001` is de time-outcode van de Python SDK, geen fout in de specificatie: de
changelog laat `-32000` over aan `-32019` de implementatie. Het
`operation_key` argument is de technische praktijk van het lab, geen protocolfunctie; zie
de [betrouwbaarheidsmodules](../../08-BestPractices/reliability-sidecars/README.md).

## Koppel Kafka of Pulsar achter een tool

Behoud de standaard MCP-server als openbare interface en gebruik intern een brokerconsumer. Definieer voor Kafka de
topic/partitionautorisatie,
eigenaarschap van consumentengroepen, offset-commits en afhandeling van duplicaten. Definieer voor Pulsar het type abonnement, bevestigingen, negatieve bevestigingen en het
beleid voor opnieuw bezorgen. Gebruik geen door een model opgegeven topic of abonnement om aan een
toelatingslijst
te ontsnappen.

Beperk interne wachtrijen en gebruik backpressure in plaats van onbeperkt geheugen.
Geef deadlines en annulering door, en sluit consumers af tijdens het opruimen van de levenscyclus.
Maak onderscheid tussen ontvangstbevestiging en succesvolle verwerking.
Leg pas een veilig checkpoint vast nadat aan de invariant van je applicatie is voldaan.
Noch MCP, noch een broker garandeert automatisch exact-eenmalige uitvoering van een neveneffect.

Gebruik voor IoT de gebeurtenistijd en houd rekening met late metingen. Stel voor financiële of operationele
beslissingen lage latentie niet gelijk aan correctheid; definieer beleid voor verouderde gegevens en
voor replay/backfill-workloads, en scheid die van
interactieve verzoeken; bescherm gedeelde quota's.

## Testen en grenzen van het bewijs

Vervang de synthetische observatieproducent door een broker die je beheert, met behoud van
de begrensde toolinterface. Test dubbele en niet-op-volgorde binnenkomende gebeurtenissen, uitval van consumers,
een verlopen cursor, annulering en een volle interne wachtrij. Meet
zowel de end-to-end-leeftijd van gebeurtenissen als de latentie van verzoeken.

Het lokale voorbeeld test de MCP-grens; het toont geen live
Kafka/Pulsar-connectiviteit, duurzame replay, cloudimplementatie, doorvoer of een
volledig platform voor gebeurtenisverwerking aan. Test die zaken met ingerichte brokers.

De fouttraces gebruiken in-memory transports en een nepklok. Ze tonen geen
echte netwerkonderbreking, geen Streamable HTTP-responsstream die halverwege
de voortgang wordt onderbroken, en evenmin het C# Tasks-lab.

## Controleren en samenvatten

Is de voortgangsstream van één toolaanroep een duurzame brokerabonnementsstream?
Nee. Die hoort bij dat verzoek; duurzame replay en checkpoints zijn afzonderlijke
aangelegenheden van de applicatie en de broker. Het lokale voorbeeld verwerkt een begrensde
synthetische batch, geen live gebeurtenissen.

Een server heeft je `tasks/cancel`bevestigd. Is het werk gestopt? Niet
noodzakelijkerwijs. Annulering gebeurt coöperatief, dus blijf pollen als de uitkomst
belangrijk is. En als je luisterstream wegvalt, luister dan opnieuw en lees opnieuw: de nieuwe
stream speelt niet af wat je hebt gemist.

## Wat nu

**Vorige:** [web zoeken](../web-search-mcp/README.md) ·
**Volgende:** [realtime zoeken op het web](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->