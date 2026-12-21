# Bearbeta realtidsdata via MCP

> Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Körbara exempel använder Python **3.13.17** och `mcp` **2.3.0** från
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Steg 5 · Avancerad · Beräknad tid 60–120 minuter**, exklusive installation, nedladdningar
och molnkonfiguration. Slutför [Modul 09](../../09-CaseStudy/README.md)
och förbered [den lokala testmiljön](../README.md#run-and-validate).
En broker är en tjänst som tar emot och distribuerar händelser mellan applikationer.
En Pulsar-prenumeration anger hur konsumenter delar på och bekräftar meddelanden.
Server-Sent Events (SSE) är ett sätt för en server att skicka händelser över HTTP.

## Lärandemål

- Skilj mellan dataströmning via broker och MCP-svarsströmning.
- Bearbeta en avgränsad händelsebatch med förfrågningsspecifik förloppsrapportering.
- Tillämpa principer för baktryck, avbrytning, ordning och återuppspelning.
- Välj mellan ett aktivitets-ID, en prenumeration och förloppsrapportering för en förfrågan, och
  återhämta dig från respektive felsituation.
- Utforma en Kafka/-/Pulsar-integrering bakom en interoperabel MCP-slutpunkt.

## Kör exemplet

Börja med `stream_observations` i
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Det bearbetar 1–10
syntetiska observationer, rapporterar förloppet efter var och en och returnerar ett slutligt
strukturerat resultat. De syntetiska värdena är uttryckliga testdata, inte en
produktionsreservlösning när en broker slutar fungera.

Från `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Testet anropar via den officiella SDK:n, verifierar observationsordningen och de
tre förloppsuppdateringarna och kontrollerar det slutliga `resultType: "complete"`.
Leta efter ett resultat i klientutdata som innehåller tre observationer med
sekvensvärdena `0`, `1`, och `2`. Om Python-importen misslyckas aktiverar du
miljön från [modulens installationsguide](../README.md#run-and-validate).
Köadaptern [köadaptern](../../../../05-AdvancedTopics/samples/queue_transport.py) med begränsad kapacitet
enmeddelandeköer och deterministisk rensning av transporten.

## Tre olika strömmar

| Ström | Syfte | Livslängd |
| --- | --- | --- |
| Broker-ämne | Beständiga händelser och kontrollpunkter | Oberoende av MCP |
| Verktygssvar/förlopp | Rapportera arbetet för en operation | Den förfrågan |
| `subscriptions/listen` | Ändringsaviseringar som klienten valt att ta emot | En POST-ström |

Skicka inte godtycklig telemetri som ändringsaviseringar för MCP-resurser och håll inte
en verktygsförfrågan öppen för alltid som en allmän broker-prenumeration. Exponera avgränsade
frågor, ögonblicksbilder eller serverutfärdade markör-ID:n som passar
applikationen. ID:n måste löpa ut, kunna återkallas och behörighetskontrolleras vid varje användning.

MCP har ingen anslutningsövergripande initiering eller protokollsession. En bruten
svarsström gör att den pågående förfrågan går förlorad; aktuell Streamable HTTP
återupptas inte via SSE-händelse-ID:n eller `Last-Event-ID`. En applikationsmarkör kan
stödja avsiktlig återuppspelning, men det innebär inte att transporten kan återupptas.

## Fråga igen senare, tala om när det ändras eller berätta hur det går

När en klient inte bara kan vänta på ett svar ställer den en av tre
frågor. MCP 2026-07-28 besvarar var och en med en annan mekanism, och de
fungerar olika vid fel. Välj utifrån frågan du ställer, inte utifrån ordet
”strömning”:

| Mönster | MCP-mekanism | Ström den använder | Vem som startar den | Vad som händer vid fel | Vad klienten gör härnäst | Laboration |
| --- | --- | --- | --- | --- | --- | --- |
| **Fråga igen senare** | Tasks-tillägget, `io.modelcontextprotocol/tasks`. Det är ett betatillägg som du väljer att använda, inte en del av kärnprotokollet. Ett anrop returnerar ett aktivitets-ID; därefter använder du `tasks/get`, `tasks/update`, och `tasks/cancel`. | Ingen hålls öppen. Varje avfrågning är en kort förfrågan med ett eget svar. | Klienten anger tillägget. Servern avgör, per förfrågan, om ett ID ska returneras. | En annan anropares `tasks/get` får `-32602`. En `tasks/cancel` bekräftas medan aktiviteten fortfarande `working`. | Spara aktivitets-ID:t i beständig lagring och avfråga med `pollIntervalMs` tills aktiviteten når ett terminalt tillstånd. | [Laboration om Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Tala om för mig när katalogen ändras** | Kärna `subscriptions/listen`, med filter som `toolsListChanged` eller `resourceSubscriptions`, en bekräftelse och aviseringar märkta med prenumerations-ID:t. | Lyssningsförfrågans egen långlivade svarsström. | Klienten, genom att ange vilka aviseringstyper den vill ha. | Strömmen avslutas utan något `subscriptions/listen` resultat. En ändring som gjordes medan den var nere spelas inte upp igen. | Lyssna igen med ett nytt förfrågnings-ID, invänta den nya bekräftelsen och läs sedan om det du behöver. | [Laboration om prenumerationer](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Tala om hur den här förfrågan går** | Kärna `notifications/progress`, kopplat till det `progressToken` som förfrågan skickade i `_meta`. | Svarsströmmen för just den förfrågan. | Klienten genom att skicka en `progressToken`. Servern avgör om den ska rapportera. | Svaret går förlorat efter att förloppet nått 2 av 2. Inget återupptar strömmen eller levererar svaret på nytt. | Läs om för att ta reda på utfallet, eller skicka en ny förfrågan med ett nytt förfrågnings-ID. Skicka med en operationsnyckel vid skrivning. | [Laboration om prenumerationer, anropsström](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Du kan använda dem tillsammans. Laborationen om prenumerationer håller en lyssningsström öppen
samtidigt som den anropar ett verktyg som rapporterar förlopp, och klienten skiljer de två
åt med `subscriptionId` och `progressToken`.

### Samla in och granska spårningarna

Varje felspårning nedan kommer från en faktisk körning av laborationernas egen serverkod,
inte från ett handskrivet exempel. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) kör
varje scenario i en separat Python-process, registrerar varje meddelande och simulerar
ett fel. Kör från `05-AdvancedTopics/mcp-realtimestreaming/traces`:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` kör båda laborationerna igen och jämför en ny insamling med de sparade
testdatafilerna. Skriptet skriver ut `Checked 3 fixtures: a fresh capture of each lab matches.`
Kör skriptet utan `--check` för att skriva om testdatafilerna efter en ändring i en laboration.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) läser endast de sparade testdatafilerna, så det
behöver ingen nätverksanslutning. Det avslutas med `Ran 19 tests` och `OK`, och varje test är
namngivet efter påståendet det kontrollerar, till exempel
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Varje utdrag är komprimerat till en rad per meddelande:

- `->` är klient till server, `<-` är server till klient och `XX` är ett servermeddelande
  som testreläet tappade.
- `#` rader visar vad klientappen såg eller ett steg som laborationen utförde.
- Utdragen utelämnar `jsonrpc`, protokollversionen per förfrågan, `_meta` (klientinformation och funktioner
  klientinformation och funktioner), cachetips, TTL-värden, aktivitetsstämplar,
  `isError: false`, innehåll `type`och en resurs `uri` och `mimeType` i
  läsresultat. De utelämnar även `server/discover` och `tools/list`
  utbyten. De innehåller `progressToken` och prenumerations-ID:t. Testdatafilerna
  innehåller alla meddelanden, och `test_readme_excerpts_come_from_the_fixtures`
  kontrollerar varje utdragsrad mot dem.

### Felspårning: fråga igen senare

Källa: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
insamlad från [Python-laborationen om Tasks](../mcp-tasks/solution/python/README.md)
via Streamable HTTP i minnet. Varje `->` och `<-` par består av ett POST-anrop och dess
HTTP-svar. Alice och Bob är separata klienter med egna bearer-token,
så båda börjar med förfrågnings-ID 1. De `server/discover`. `<taskId>`
ersätter det slumpmässiga aktivitets-ID:t, och testdatafilen registrerar aldrig `Authorization`
huvudet.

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

**Vad den visar:** ett aktivitets-ID är ingen autentiseringsuppgift, och en avbrytnings
bekräftelse innebär inte att arbetet är avslutat. Bob nekas åtkomst och Alices aktivitet
förblir `working` tills en senare avfrågning visar `cancelled`.

I ett `tasks/get` svar `resultType: "complete"` beskriver svaret i sig,
och `status` beskriver aktiviteten. Dessa regler kommer från
[Tasks-specifikationen](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Avbrytning av aktivitet](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  ”Vid framgång **MÅSTE** servern bekräfta förfrågan med ett tomt
  resultat.” Aktivitetens observerbara status "**KAN** förbli `working` (eller någon annan
  status som inte är terminal) efter bekräftelsen.” ”Avbrytning är
  **samarbetsbaserad**: Förfrågan signalerar en avsikt, och servern avgör om
  och när den ska tillmötesgås.”
- [Säkerhetsaspekter](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  ”Servrar **MÅSTE** utföra autentiserings- och behörighetskontroller för varje
  aktivitetsrelaterad förfrågan för att säkerställa att klienten har behörighet att komma åt en
  aktivitet.”
- [Avfrågning av aktivitet](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  ”Klienter **BÖR** spara aktivitets-ID:n i beständig lagring så att avfrågningen kan
  återupptas efter en krasch eller omstart.”

För ett ”ogiltigt eller obefintligt `taskId`” säger specifikationens
[protokollfel](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
att ”servrar **MÅSTE** returnera det här felet för `tasks/get`”, det vill säga `-32602`. Specifikationen
definierar inget fel för en annan anropares aktivitet. Att returnera samma
`-32602` är laboratoriets
[praxis](../mcp-tasks/README.md#practice-in-this-lab), så en anropare kan inte
ta reda på om någon annans aktivitet finns. Specifikationen låter också klienten sluta
avfråga när den anropar `tasks/cancel`. Om utfallet är viktigt för dig ska du fortsätta
avfråga: arbetet kan fortfarande slutföras som `completed`.

### Felspårning: tala om för mig när katalogen ändras

Källa:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
insamlad från [laborationen om prenumerationer](../../03-GettingStarted/19-subscriptions/README.md)
via den officiella SDK:ns dataströmmar i minnet, som förmedlar samma meddelanden som
stdio. `A`, `writer`, och `B` är tre klientanslutningar till en server och
en tavla. Förfrågnings-ID:na kommer från SDK:n och ingenting maskeras.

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

**Vad den visar:** den nya lyssningsströmmen får ett nytt ID och en ny
bekräftelse, men inte den ändring den missade. Klienten får reda på
`Missed during disconnect` den endast genom att läsa om tavlan, som gick från
revision 0 till revision 1.

Dessa regler kommer från sidan
[Prenumerationer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Bekräftelse](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  ”Servern **MÅSTE** skicka `notifications/subscriptions/acknowledged` som det
  första meddelandet som innehåller prenumerationens ID i `_meta` under
  `io.modelcontextprotocol/subscriptionId`".
- [Avslut på ett smidigt sätt](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  en transport som stängs utan slutresultatet ”indikerar en
  oväntad frånkoppling, vilket klienten **KAN** behandla som en signal att
  återansluta.” På stdio ”MÅSTE klienten **MÅSTE** skicka på nytt `subscriptions/listen` för att
  återupprätta sina prenumerationer — servern behåller inget prenumerationstillstånd
  mellan återanslutningar.”

Ingenting på den nya strömmen levererar den missade ändringen igen, så genom att läsa om efter
den nya bekräftelsen kan klienten komma ikapp. Laborationen prenumererar på uppdateringar för en
resurs. Filtren `toolsListChanged`, `promptsListChanged`, och
`resourcesListChanged` använder samma lyssningsström, bekräftelse och
återhämtning, men den här spårningen testar dem inte.

### Felspårning: tala om hur den här förfrågan går

Källa: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
insamlad från laborationens `import_tasks` och `add_task` verktyg via
samma dataströmmar i minnet. Anslutning `C` har redan en öppen lyssningsström. Reläet tappar två svar:
`listen-1` resultatet efter `import_tasks` båda förloppsaviseringarna och svaret på en nyckelbaserad
förfrågan. `add_task`SDK:ns
en sekund långa tidsgräns rapporterar då `-32001`.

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

**Vad den visar:** förloppet nådde 2 av 2, men svaret kom aldrig
förloppsaviseringar talade om för klienten att arbete pågick, inte hur det slutade. Klienten
får veta hur importen gick genom att läsa av svaret och försöker igen med skrivningen som en ny begäran
(ID 4, inte 3) med samma operationsnyckel, som servern inte tillämpar
två gånger.

De här reglerna kommer från specifikationen:

- [Ändringslogg, större ändring 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Begärningsspecifika aviseringar som `notifications/progress` och
  `notifications/message` fortsätter att skickas på svarströmmen för
  den begäran de hör till, inte `subscriptions/listen` strömmen".
- [Ändringslogg, större ändring 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "En bruten svarström gör att den pågående begäran går förlorad; klienter **MÅSTE**
  skicka den på nytt som en ny begäran med ett nytt begärans-ID".
- [Förlopp](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "Förloppsaviseringar **MÅSTE** upphöra efter slutförandet".
- [Avbrytande](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  på stdio, "Klienten **MÅSTE** skicka en `notifications/cancelled`
  avisering som hänvisar till begärans-ID:t." På Streamable HTTP är "Att stänga
  SSE-svarströmmen avbrytningssignalen."

I de här strömmarna i minnet delar lyssningsuppdateringen och förloppsaviseringarna
en kanal; `subscriptionId` och `progressToken` håll dem åtskilda. På
Streamable HTTP skulle förloppsaviseringarna skickas på `tools/call` POST-begärans egen SSE-
svarsström. `-32001` är Python SDK:ts timeoutkod, inte ett specifikationsfel:
ändringsloggen lämnar `-32000` åt `-32019` implementationen att avgöra. Argumentet med
`operation_key` är laboratoriets tekniska praxis, inte en protokollfunktion; se
se [tillförlitlighets-sidecarer](../../08-BestPractices/reliability-sidecars/README.md).

## Anslut Kafka eller Pulsar bakom ett verktyg

Behåll MCP-standardservern som offentligt gränssnitt och använd en meddelandeköskonsument internt. För Kafka definierar du behörighet för ämne
konsument internt. För Kafka definierar du behörighet för ämne/partitioner,
ägarskap för konsumentgrupper, bekräftelse av offsetvärden och hantering av dubbletter. För Pulsar definierar du
prenumerationstyp, bekräftelser, negativa bekräftelser och
policy för återleverans. Låt inte en modell ange ett ämne eller en prenumeration för att kringgå
en tillåtelselista.

Begränsa storleken på interna köer och använd mottryck i stället för obegränsad minnesanvändning.
Vidarebefordra tidsgränser och avbrytanden, och stäng konsumenter vid
rensning av livscykelresurser. Skilj bekräftelse på mottagning från lyckad bearbetning.
Registrera en säker kontrollpunkt först när programmets invariant är uppfylld.
Varken MCP eller en meddelandekö garanterar automatiskt att bieffekter sker exakt en gång.

För IoT bör du använda händelsetid och tåla sena avläsningar. För finansiella eller operativa
beslut bör du inte likställa låg latens med korrekthet; definiera policyer för inaktuella data och
händelser i fel ordning. För analys bör du skilja arbetsbelastningar för/omspelning/återfyllnad från
interaktiva begäranden och skydda delade kvoter.

## Testa och redovisa begränsningar

Ersätt den syntetiska observationsproducenten med en meddelandekö som du kontrollerar, och behåll
det avgränsade verktygsgränssnittet. Testa dubbletter och händelser i fel ordning, konsumentfel,
en utgången markör, avbrytande och en full intern kö. Mät
händelsernas ålder från början till slut, liksom begärans latens.

Det lokala exemplet testar MCP-gränsen; det visar inte att det finns aktiv
Kafka/Pulsar-anslutning, beständig uppspelning, molndistribution, genomströmning eller en
fullständig händelsebehandlingsplattform. Testa detta med driftsatta meddelandeköer.

Felspåren använder transporter i minnet och en simulerad klocka. De visar inte
ett verkligt nätverksavbrott, en Streamable HTTP-svarström som bryts mitt under
förloppsaviseringar eller C# Tasks-labbet.

## Kontrollera och sammanfatta

Är förloppsströmmen från ett verktygsanrop en beständig prenumeration på en meddelandekö?
Nej. Den hör till den begäran; beständig uppspelning och kontrollpunkter är separata
frågor för applikationen och meddelandekön. Det lokala exemplet bearbetar en begränsad
syntetisk batch, inte aktiva händelser.

Servern har bekräftat din `tasks/cancel`. Har arbetet upphört? Inte
nödvändigtvis. Avbrytande sker genom samarbete, så fortsätt att fråga efter status om resultatet
är viktigt. Och om lyssningsströmmen bryts, börja lyssna igen och läs om: den nya
strömmen spelar inte upp det du missade.

## Nästa steg

**Föregående:** [webbsökning](../web-search-mcp/README.md) ·
**Nästa:** [webbsökning i realtid](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->