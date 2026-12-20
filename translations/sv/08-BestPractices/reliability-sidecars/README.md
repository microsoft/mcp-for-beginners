# Säkra återförsök för MCP-verktyg: ett mönster med en tillförlitlighets-sidecar

Ett uteblivet svar betyder inte att åtgärden uteblev. Ett verktyg för supportärenden
kan skapa ett supportärende `T-0001` och sedan tappa anslutningen innan klienten får se
resultatet. Om klienten gör ett blint återförsök kan den skapa `T-0002`.

Den här lektionen visar hur du känner igen ett osäkert utfall, behåller en stabil
identitet för den avsedda åtgärden och kontrollerar ärendesystemet innan du försöker
igen. Den tillhörande Python-övningen körs lokalt med standardbiblioteket
och SQLite.

> Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medelsvår. **Tid:** 60–120 minuter, exklusive installation och nedladdningar.
Den här valfria grenen följer [bästa praxis för MCP-utveckling](../README.md);
och slutför först dokumentsökningen. Du bör vara van vid att läsa Python,
köra kommandon och känna igen MCP-verktyg och JSON-objekt. Inget molnkonto
eller någon API-nyckel till en modell behövs.

## Lärandemål

Efter den här lektionen kan du:

- Förklara varför ett förlorat svar inte bevisar att en skrivning misslyckades.
- Skilja en operationsnyckel från ett förfrågnings-, uppgifts- eller ärende-ID.
- Använda de medföljande testerna för att jämföra ett blint återförsök med ett skyddat återförsök.
- Avgöra när du ska stämma av ett resultat och när du ska sluta i stället för att försöka igen.
- Skilja protokollåterhämtning för uppgifter, prenumerationer och förlopp från
  din egen återhämtning med en sidecar.

## Varför en timeout betyder ”okänt utfall”

Anta att klienten anropar `create_support_ticket` med operationsnyckeln
`op-login-ticket-0001`. En operationsnyckel är en stabil identifierare för en
avsedd åtgärd som återanvänds om åtgärden måste göras om:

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

Anslutningen bryts efter att supportärendet har skapats, men innan resultatet kommer fram.
Klienten vet bara att svaret saknas. Den vet inte om
ärendet saknas. Om operationsnyckeln återanvänds kan verktyget hitta och returnera
`T-0001` i stället för att skapa `T-0002`.

## Vad en tillförlitlighets-sidecar gör

En tillförlitlighets-sidecar är programkod som bevarar återhämtningstillstånd runt ett
verktyg. Det kan vara ett bibliotek, middleware, en databastjänst eller helt enkelt
en del av verktygsimplementeringen. Den behöver inte vara en separat process
och är inte en funktion i MCP-protokollet.

Sidecaren har fyra uppgifter:

1. spara den avsedda åtgärden innan det externa systemet anropas;
2. låta endast en arbetare ta åtgärden i anspråk;
3. komma ihåg tillräckligt med tillstånd för att återhämta sig efter en krasch; och
4. kontrollera det externa systemet när utfallet är osäkert.

I MCP `2026-07-28`, MCP har ingen
session på protokollnivå, så operationsnyckeln är ett vanligt verktygsargument
som stöds av beständigt programtillstånd. Samma mönster fungerar också med tidigare
MCP-versioner.

## Fyra ID:n som löser olika problem

De här identifierarna hänger ihop, men kan inte ersätta varandra:

| Identifierare | Vad den identifierar | Överlever ett återförsök? |
| --- | --- | --- |
| JSON-RPC-ID | En förfrågan och ett svar | Nej; använd ett nytt förfrågnings-ID |
| MCP Task-ID | En långvarig uppgift | Ja; behåll det för avfrågning |
| Operationsnyckel | En avsedd åtgärd | Ja; återanvänd den för den åtgärden |
| Ärende-ID | Det lagrade resultatet | Ja; returnera det efter verifiering |

Förloppsaviseringar och spårningskontext hjälper dig att övervaka en förfrågan.
Avbrytning ber arbetet att upphöra. Inget av detta förhindrar att ett ärende skapas två gånger.

## Bygg skyddet

Skapa operationsnyckeln före det första verktygsanropet och spara den med
arbetsflödet. Varje försök att skapa samma avsedda ärende använder samma nyckel:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Ett annat avsett ärende får en ny nyckel. I produktion ska du generera ett ogenomskinligt,
svårgissat värde i stället för att lägga kunddata i nyckeln.

Här är ett förslag till MCP-verktygsdefinition för en adapter runt hjälpfunktionen.
Övningen nedan anropar vanliga Python-metoder: den registrerar inte den här
definitionen, validerar inte dessa scheman och exponerar inte någon MCP-ändpunkt för meddelanden.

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

Den autentiserade anroparens identitet hämtas från serverkontexten, inte från
verktygsindata som modellen tillhandahåller. Begränsa varje lagrad operation till:

- den anroparen, klientorganisationen eller tjänstekontot;
- verktygsnamnet och versionen; samt
- en hash av de normaliserade indata som definierar den externa åtgärden.

Indatahashen besvarar en enkel fråga: ”Gäller det här återförsöket samma
ärende?” Om nyckeln redan hör till en annan titel ska anropet avvisas.
Om ett tidigare resultat returneras för ändrade indata döljs ett kontraktsfel.

Spara anspråket med en enda atomär databasåtgärd. ”Atomär” betyder att två arbetare
inte båda kan se en tom post och bli ägare. Ett lås som bara gäller inom processen
räcker inte när en annan serverinstans kan ta emot återförsöket.

Arbetsflödet skapar nyckeln medan åtgärden är `planned`. Exemplet
sparar sedan dessa tillstånd:

- `claimed`: en arbetare har reserverat operationen;
- `completed`: ärendesystemet returnerade ett resultat; och
- `verified`: en läsning från ärendesystemet bekräftar resultatet.

En krasch kan lämna det lagrade tillståndet som `claimed` även efter att ärendet har
skapats. Behandla varje anspråk som inte är terminalt som osäkert tills externa belägg
avgör saken. Anta inte att `claimed` betyder ”inget hände”.

## Återhämta dig innan du försöker igen

När ett verktygsanrop misslyckas ska du avgöra vad du vet innan du skickar ytterligare en extern
skrivning:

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

Validering som misslyckas innan ärende-API:t anropas är ett känt fel.
Försök inte igen med samma ogiltiga indata: rätta dem först. Om korrigeringen ändrar
det avsedda ärendet ska du skapa en ny nyckel för den nya åtgärden.

Om förfrågan kan ha nått ärendesystemet ska du först stämma av den.
Avstämning innebär att jämföra det sparade anspråket med den auktoritativa ärendeposten.
Returnera det befintliga ärendet om exakt en matchande post hittas.
Försök igen endast när det är helt säkert att ärendet saknas och det nedströms systemets kontrakt
gör ett nytt försök säkert.

”Hittades inte” är inte alltid ett säkert besked. En leverantör med sökning som blir konsekvent först efter en fördröjning
kan kräva en begränsad väntetid och en ny kontroll. Om det inte går att söka i systemet, om det ger
motstridiga resultat eller om ytterligare ett försök inte säkert kan dedupliceras,
avbryt och rapportera `outcome unknown`. Att avbryta här kallas ibland att
”misslyckas säkert”: arbetsflödet vägrar att gissa.

## Belägg, Tasks och avbrytning

Ett verktygssvar säger vad verktyget rapporterade. En lagrad kontrollpunkt visar vad
arbetsflödet registrerade. De starkaste beläggen kommer från systemet som äger
resultatet: i det här exemplet en läsning från ärendesystemet som hittar exakt ett
matchande ärende.

Anpassa beläggen efter risken. Ett meddelande-ID från en leverantör kan räcka för en
avisering med låg risk. Betalningar, driftsättningar och destruktiva åtgärder kan
kräva belägg från leverantörsstatus, huvudbok eller manuell granskning.

MCP-tillägget Tasks kompletterar det här mönstret för långvarigt arbete. Ett Task-
ID låter klienten återuppta avfrågningen efter ett avbrott, men identifierar inte
eller deduplicerar själva ärendet. När Tasks används kopplas identiteterna ihop
så här:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Avbrytning är samarbetsbaserad, inte en återställning. Ärendet kan fortfarande skapas
efter att avbrytningen har bekräftats, så ett osäkert utfall behöver fortfarande
stämmas av.

## Återhämta dig från varje sätt att vänta

En sidecar besvarar en fråga: genomfördes min skrivning? MCP 2026-07-28 ger
klienten tre andra sätt att vänta på arbete, och vart och ett misslyckas på olika sätt. Inget
av dem besvarar den frågan åt dig:

| Mönster | MCP-mekanism | Ström som används | Vem startar den | Vad händer vid fel | Vad klienten gör härnäst | Laboration |
| --- | --- | --- | --- | --- | --- | --- |
| **Fråga igen senare** | Tillägget Tasks, `io.modelcontextprotocol/tasks`: ett betatillägg som du väljer att använda, inte en del av kärnprotokollet. Ett anrop returnerar ett Task-ID att fråga med `tasks/get`. | Ingen ström hålls öppen. Varje avfrågning är en egen förfrågan. | Klienten deklarerar tillägget. Servern avgör för varje förfrågan om den ska returnera en uppgift. | En `tasks/cancel` bekräftas medan uppgiften fortfarande är `working`. | Behåll Task-ID:t tillsammans med operationsnyckeln. Efter en avbrytning ska du stämma av innan du skriver igen. | [Laboration om Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Berätta när katalogen ändras** | Kärna `subscriptions/listen`. | Lyssningsförfrågans långvariga svarsström. | Klienten, genom att ange vilka aviseringstyper den vill ha. | Strömmen avslutas utan resultat. En ändring som görs medan strömmen är nere spelas inte upp igen. | Börja lyssna igen med ett nytt förfrågnings-ID och läs sedan om posten du är beroende av. | [Laboration om prenumerationer](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Berätta hur den här förfrågan fortskrider** | Kärna `notifications/progress` för förfrågningens `progressToken`. | Den förfrågningens svarsström. | Klienten, genom att skicka en `progressToken`. Servern avgör om den ska rapportera. | Svaret går förlorat efter att skrivningen har körts. | Skicka en ny förfrågan med ett nytt förfrågnings-ID och samma **samma** operationsnyckel. | [Laboration om prenumerationer](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Håll isär de två lagren:

- **Protokollmekanismer** avgör vilken förfrågan, ström eller referens du använder härnäst.
  Ett förlorat svar kan inte återupptas: ”En bruten svarsström innebär att den pågående
  förfrågan går förlorad; klienter **MÅSTE** skicka den igen som en ny förfrågan med ett nytt förfrågnings-
  ID” ([ändringsloggen](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Om du vill fortsätta ta emot ändringar efter att en lyssningsström brutits öppnar du en ny,
  och ett Task-ID låter dig fråga igen.
- **Lokal återhämtning med en sidecar** är en teknisk metod: operationsnyckeln, det
  atomära anspråket, avstämning mot det auktoritativa systemet och att avbryta när
  utfallet är okänt. Bara det här lagret hindrar ett återförsök från att skapa
  `T-0002`. Det körs i din kod, oavsett vad protokollet gör.

Spårningarna nedan kommer från verkliga körningar av laborationerna över minnesbaserade transporter, så
de visar inte ett verkligt nätverksavbrott. Lektionen om
[strömning i realtid](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
visar var och en i sin helhet, med kommandona som fångar och kontrollerar dem.
Varje utdrag visar en rad per meddelande, med `->` för klient till server, `<-`
för server till klient, `XX` för ett svar som testreläet tappade bort och `#` för vad
klientappen såg. Utdragen utelämnar `jsonrpc`, metadata för förfrågan och
vissa resultatfält; den lektionen listar alla utelämnanden.

### En bekräftelse på avbrytning är inte en återställning

Från [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
där `<taskId>` döljer ett slumpmässigt ID:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Vad det visar:** servern bekräftade avbrytningen, och nästa avfrågning visade fortfarande
att `working`. I
[Tasks-specifikationen](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
står det att statusen "**FÅR** förbli `working` (eller vara någon annan status som inte är terminal)
efter bekräftelsen, och **FÅR** i slutänden nå en terminalstatus som inte är
`cancelled` om arbetet blev klart innan avbrytningen hann få effekt.” Om
arbetet hade varit en skrivning av ett ärende skulle du ändå behöva stämma av.

### En missad ändring spelas inte upp igen

Från [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
efter att anslutningen `A`lyssningsströmmen för `listen-1` bröts:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Vad det visar:** den nya strömmen har ett nytt ID och en ny bekräftelse, men
skrivningen som genomfördes medan ingen ström var öppen kommer bara fram genom läsningen.
Behandla en avisering som en signal om att läsa det auktoritativa systemet, inte som en ändrings-
logg.

### Ett förlorat svar kräver samma operationsnyckel

Från [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
där testreläet tappar bort svaret på ett nycklat `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Vad det visar:** det här är `T-0001` förloppet med verkliga MCP-meddelanden. Skrivningen
kördes innan svaret gick förlorat. Återförsöket är en ny förfrågan med (ID 4) och samma
operationsnyckel, så servern returnerar det ursprungliga utfallet i stället för att lägga till en
andra uppgift. `-32001` är Python-SDK:ts egen timeoutkod, inte ett specifikationsfel.

## Kör övningen med felinjektion

Exemplet använder två SQLite-filer: den ena representerar operationslagret och den
andra det externa ärendesystemet. Ingen transaktion omfattar
båda filerna. Felet injiceras efter att ärendet har sparats, men innan
sidecaren registrerar att arbetet är slutfört.

Den direkta Python-metoden accepterar `caller_id` som ersättning för autentiserad
serverkontext. Lägg inte till `caller_id` i MCP-indataschemat som styrs av modellen
.

Förutsäg resultatet innan du kör testerna:

| Väg | Resultat efter återförsök | Antal ärenden |
| --- | --- | --- |
| Blint återförsök | Skapar `T-0002` efter att svaret gått förlorat för `T-0001` | 2 |
| Säkrat återförsök | Hittar och returnerar `T-0001` | 1 |

Installera Python 3.13 med dess standard- `sqlite3` modul. Från arkivets
rotkatalog kör du:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

I Windows fungerar samma kommandon i PowerShell; byt vid behov ut
`python` mot `py -3.13`. Kommandot avslutas med `Ran 6 tests` och `OK`.
Det skapar tillfälliga SQLite-filer och tar bort dem efter testerna.

Om Python inte hittas installerar du Python 3.13 och öppnar terminalen igen. Om
kommandot rapporterar `No module named 'sqlite3'`, använd en Python-installation som
innehåller SQLite. Om inga tester hittas kontrollerar du att den aktuella katalogen är
`08-BestPractices/reliability-sidecars/python` och kör kommandot igen.

De sex testerna visar att:

1. ett blint återförsök skapar en dubblett;
2. förlorat svar plus omstart återställer en biljett från ett beständigt anspråk;
3. ett verifierat återförsök återanvänder det sparade resultatet;
4. ändrad indata eller motstridiga externa belägg avvisas;
5. ett befintligt anspråk utan externa belägg stoppas på ett säkert sätt; och
6. samtidiga anspråk tillåter en ägare utan att ett verifierat resultat går förlorat.

Öppna exemplet:

- [Python-implementation](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministiska tester](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Följ `test_guarded_retry_reconciles_after_response_loss` i testfilen:
hitta var det första anropet förlorar sitt svar, var den omstartade sidecar-processen
återanvänder nyckeln och påståendena för biljettantal och slutligt tillstånd. Jämför
det med `test_naive_retry_repeats_a_committed_effect`. Förklara sedan varför en ny
nyckel för samma åtgärd skulle kringgå skyddet.

Kontrollera din förklaring: det första anropet lämnar en beständig `claimed` post
efter att biljetten har skapats. Den omstartade sidecar-processen hittar biljetten med
samma nyckel, returnerar `T-0001`och registrerar `verified`; biljettantalet förblir
ett. En ny nyckel identifierar en annan åtgärd och kan inte återställa det anspråket.

Följ nu `test_existing_claim_without_evidence_does_not_repeat_effect` och
`test_same_key_with_different_input_is_rejected`. För varje fall antecknar du det
lagrade tillståndet eller den ändrade indatan, vilket undantag som utlöses och om en andra
biljett skapas. Jämför dina anteckningar med påståendena: ett osäkert anspråk
utlöser `OperationInProgress`, ändrad indata utlöser `OperationKeyConflict`,
och inget av fallen motiverar att en ny biljett skapas. Konflikttestet
kontrollerar också att motstridiga externa belägg utlöser `ReconciliationConflict`.

Skissa slutligen på hur din egen skrivåtgärd skulle kunna slå upp målets
post med hjälp av en åtgärdsnyckel. Om målet inte kan fastställa om det
genomförde åtgärden beskriver du hur du ska visa det osäkra utfallet för en
operatör i stället för att gissa.

Exemplet utelämnar avsiktligt tidsbegränsade leases för föråldrade anspråk. En övertagandepolicy i produktion
kräver en tidsbegränsad lease, en atomär ägaröverföring och ytterligare en extern
kontroll före körning.

## Valfri community-implementation

Agent Enhancer Utilities är en community-implementation av det här
mönstret på applikationsnivå. Dess planerare väljer en återhämtningsmetod, medan dess
kontrollpunkt registrerar anspråks- och osäkra resultat-tillstånd. Domänverktyget eller MCP-
servern utför och verifierar fortfarande den verkliga åtgärden. Den här tjänsten är inte en del
av MCP-specifikationen och krävs inte för den här lektionen.

| Lektionskoncept | Agent Enhancer-del | Viktig begränsning |
| --- | --- | --- |
| Återhämtningsplan | `workflow-guard-planner` | Anropar inte domänverktyget |
| Anspråk och återhämtning | `workflow-checkpoint` | `external_proof` förblir `false` |
| Exakt återspelning av sidecar-anrop | `lab.invoke_tool` | Använder en separat idempotensnyckel |
| Verifiera den verkliga åtgärden | Sökning hos målet/tillbakaläsning | Ägs av domänens MCP |

För ett exakt återförsök av ett sidecar-anrop `lab.invoke_tool` accepterar
`idempotency_key`en yttre
affärs `operation_key` som används för biljetten.

Det taggade offentliga kontraktet och ett valfritt nätverksanslutet exempel finns
här:

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Exempel med planerare och simulerad domän](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

De här länkarna illustrerar applikationsmönstret. De hävdar inte att den
hostade tjänsten följer MCP `2026-07-28`, och kontrollpunktens tillstånd räknas aldrig
som externa belägg för biljetten.

## Checklista för produktion

- [ ] Skapa och spara åtgärdsnyckeln före det första externa försöket.
- [ ] Knyt nyckeln till anroparen, verktygsversionen och en hash av normaliserad indata.
- [ ] Avvisa ändrad indata med en befintlig nyckel.
- [ ] Tillåt en ägare med en atomär operation i ett delat lager.
- [ ] Vidarebefordra nyckeln till nedströmsleverantören när den stöder idempotens.
- [ ] Stäm av osäkra utfall innan en ny skrivning görs.
- [ ] Spara verifierade resultat och belägg under hela återförsöksperioden.
- [ ] Stoppa för granskning när det externa utfallet inte kan fastställas på ett säkert sätt.

## Sammanfattning och nästa steg

En timeout gör utfallet av en skrivning okänt. Behåll samma åtgärdsnyckel,
verifiera målets post och stoppa om belägg saknas eller är
motstridiga. Det lokala exemplet visar återhämtning i en applikation, inte en MCP-
slutpunkt eller en fullständig produktionsimplementation.

Föregående: [Bästa praxis för MCP-utveckling](../README.md).
Nästa: [Fallstudier](../../09-CaseStudy/README.md).

## Referenser

- [MCP-specifikationen `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP- `2026-07-28` vägledning för verktyg](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks-tillägget](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP- `2026-07-28` prenumerationer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP- `2026-07-28` avbrytning](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP- `2026-07-28` ändringslogg](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0-specifikationen](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->