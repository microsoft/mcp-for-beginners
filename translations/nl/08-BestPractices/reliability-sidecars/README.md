# Veilige nieuwe pogingen voor MCP-tools: een patroon met een betrouwbaarheidszijwagen

Een ontbrekend antwoord betekent niet dat de actie ontbreekt. Een tool voor supporttickets
kan een ticket aanmaken `T-0001` en vervolgens de verbinding verliezen voordat de client
het resultaat ziet. Als de client blind een nieuwe poging doet, kan die `T-0002`.

In deze les leer je hoe je die onzekere uitkomst herkent, één stabiele
identiteit voor de beoogde actie behoudt en het ticketsysteem controleert voordat je het
opnieuw probeert. De bijbehorende Python-oefening draait lokaal met de standaardbibliotheek
en SQLite.

> Deze les is bedoeld voor [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld. **Tijd:** 60–120 minuten, exclusief installatie en downloads.
Deze optionele tak volgt [best practices voor MCP-ontwikkeling](../README.md);
de documentatie eerst volledig door. Je moet Python kunnen lezen,
opdrachten kunnen uitvoeren en MCP-tools en JSON-objecten herkennen. Er is geen cloudaccount
of modelsleutel voor een API nodig.

## Leerdoelen

Na deze les kun je:

- uitleggen waarom een verloren antwoord niet bewijst dat een schrijfactie is mislukt.
- een bewerkingssleutel onderscheiden van een aanvraag-, taak- of ticket-ID.
- de meegeleverde tests gebruiken om een blinde nieuwe poging met een beveiligde nieuwe poging te vergelijken.
- bepalen wanneer je een resultaat moet reconciliëren en wanneer je moet stoppen in plaats van het opnieuw te proberen.
- protocolherstel voor taken, abonnementen en voortgang onderscheiden van
  je eigen herstel via de zijwagen.

## Waarom een time-out betekent: ‘uitkomst onbekend’

Stel dat de client `create_support_ticket` aanroept met bewerkingssleutel
`op-login-ticket-0001`. Een bewerkingssleutel is een stabiele identificatie voor één
beoogde actie, die opnieuw wordt gebruikt als die actie opnieuw moet worden geprobeerd:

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

De verbinding valt weg nadat het ticket is vastgelegd, maar voordat het resultaat binnenkomt.
De client weet alleen dat het antwoord ontbreekt. Hij weet niet of het
ticket ontbreekt. Door de bewerkingssleutel opnieuw te gebruiken kan de tool het ticket vinden en teruggeven
`T-0001` in plaats van het aan te maken `T-0002`.

## Wat een betrouwbaarheidszijwagen doet

Een betrouwbaarheidszijwagen is toepassingscode die herstelstatus rond een
tool bijhoudt. Het kan een bibliotheek, middleware, een databasegestuurde service of gewoon
een onderdeel van de toolimplementatie zijn. Het hoeft geen afzonderlijk proces te zijn,
en is geen functie van het MCP-protocol.

De zijwagen heeft vier taken:

1. de beoogde actie opslaan voordat het externe systeem wordt aangeroepen;
2. ervoor zorgen dat slechts één worker die actie kan claimen;
3. voldoende status onthouden om na een crash te kunnen herstellen; en
4. het externe systeem controleren wanneer de uitkomst onzeker is.

In MCP `2026-07-28`heeft MCP geen
sessie op protocolniveau, dus de bewerkingssleutel is een gewoon toolargument
dat wordt ondersteund door duurzame toepassingsstatus. Hetzelfde patroon werkt ook met eerdere
MCP-versies.

## Vier ID's die verschillende problemen oplossen

Deze identificatiegegevens hangen met elkaar samen, maar zijn niet onderling uitwisselbaar:

| Identificatie | Wat wordt geïdentificeerd | Blijft behouden bij een nieuwe poging? |
| --- | --- | --- |
| JSON-RPC-ID | Eén aanvraag en antwoord | Nee; gebruik een nieuwe aanvraag-ID |
| MCP-taak-ID | Eén langlopende taak | Ja; behoud deze voor het opvragen van de status |
| Bewerkingssleutel | Eén beoogde actie | Ja; gebruik deze opnieuw voor die actie |
| Ticket-ID | Het opgeslagen resultaat | Ja; geef het terug na verificatie |

Voortgangsmeldingen en tracecontext helpen je een aanvraag te observeren.
Annulering vraagt het werk te stoppen. Geen van beide voorkomt een dubbel ticket.

## De beveiliging opbouwen

Maak de bewerkingssleutel aan vóór de eerste toolaanroep en sla deze op bij de
workflow. Bij elke poging om hetzelfde beoogde ticket aan te maken, wordt dezelfde sleutel gebruikt:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Voor een ander beoogd ticket is een nieuwe sleutel nodig. Genereer in productie een ondoorzichtige,
moeilijk te raden waarde in plaats van klantgegevens in de sleutel te zetten.

Hier is een voorgestelde MCP-toold definitie voor een adapter rond de helper.
De onderstaande oefening roept gewone Python-methoden aan: deze registreert deze definitie niet,
valideert deze schema's niet en stelt geen MCP-wire-endpoint beschikbaar.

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

De identiteit van de geauthenticeerde aanroeper komt uit de servercontext, niet uit
toolinvoer die door het model is aangeleverd. Beperk elke opgeslagen bewerking tot:

- die aanroeper, tenant of serviceaccount;
- de toolnaam en -versie; en
- een hash van de genormaliseerde invoer die de externe actie definieert.

De invoerhash beantwoordt een eenvoudige vraag: ‘Vraagt deze nieuwe poging om hetzelfde
ticket?’ Als de sleutel al bij een andere titel hoort, wijs de aanroep dan af.
Een eerder resultaat teruggeven voor gewijzigde invoer zou een contractfout verbergen.

Sla de claim op met één atomaire databasebewerking. ‘Atomair’ betekent dat twee workers
niet allebei een leeg record kunnen zien en allebei eigenaar kunnen worden. Een proceslokale
vergrendeling volstaat niet wanneer een andere serverinstantie de nieuwe poging kan ontvangen.

De workflow maakt de sleutel aan terwijl de actie `planned`is. Het voorbeeld
slaat vervolgens deze statussen op:

- `claimed`: één worker heeft de bewerking gereserveerd;
- `completed`: het ticketsysteem heeft een resultaat teruggegeven; en
- `verified`: een uitlezing uit het ticketsysteem bevestigt het resultaat.

Een crash kan de opgeslagen status op `claimed` laten staan, zelfs nadat het ticket is
aangemaakt. Behandel elke niet-terminale claim als onzeker totdat extern bewijs
de zaak opheldert. Ga er niet van uit dat `claimed` betekent: ‘er is niets gebeurd.’

## Herstel voordat je het opnieuw probeert

Bepaal bij een mislukte toolaanroep wat bekend is voordat je nog een externe
schrijfactie verstuurt:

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

Validatie die mislukt voordat de ticket-API wordt aangeroepen, is een bekende fout.
Probeer dezelfde ongeldige invoer niet opnieuw: corrigeer die eerst. Als de correctie
het beoogde ticket wijzigt, maak dan een nieuwe sleutel aan voor die nieuwe actie.

Als de aanvraag het ticketsysteem mogelijk heeft bereikt, reconcileer dan eerst.
Reconciliatie betekent dat je de opgeslagen claim vergelijkt met het gezaghebbende ticket
record. Geef het bestaande ticket terug wanneer precies één overeenkomend record wordt gevonden.
Probeer het alleen opnieuw wanneer met zekerheid vaststaat dat het ticket ontbreekt en het downstreamcontract
een nieuwe poging veilig maakt.

‘Niet gevonden’ is niet altijd doorslaggevend. Een provider met uiteindelijk consistente
zoekresultaten kan een begrensde wachttijd en een nieuwe controle vereisen. Als het systeem niet kan worden
doorzocht, tegenstrijdige resultaten oplevert of een nieuwe poging niet veilig kan dedupliceren,
stop dan en meld `outcome unknown`. Dit stoppen wordt soms
‘fail closed’ genoemd: de workflow weigert te gissen.

## Bewijs, taken en annulering

Een toolantwoord zegt wat de tool heeft gemeld. Een opgeslagen checkpoint zegt wat de
workflow heeft vastgelegd. Het sterkste bewijs komt van het systeem dat eigenaar is van het
resultaat: in dit voorbeeld een uitlezing uit het ticketsysteem die precies één
overeenkomend ticket vindt.

Stem het bewijs af op het risico. Een bericht-ID van een provider kan volstaan voor een
melding met een laag risico. Voor betalingen, implementaties en destructieve acties is mogelijk
bewijs nodig uit de providerstatus, het grootboek of een handmatige controle.

De MCP Tasks-extensie vormt een aanvulling op dit patroon voor langlopende werkzaamheden. Een taak-
ID laat de client na een verbroken verbinding het opvragen van de status hervatten, maar identificeert
het ticket zelf niet en dedupliceert het evenmin. Wanneer Tasks wordt gebruikt, hangen
de identiteiten als volgt samen:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Annulering is coöperatief, geen terugdraaiing. Het ticket kan nog steeds worden aangemaakt
nadat de annulering is bevestigd, dus een onzekere uitkomst moet nog steeds worden
gereconcilieerd.

## Herstel na elke manier van wachten

Een zijwagen beantwoordt één vraag: is mijn schrijfactie uitgevoerd? MCP 2026-07-28 geeft een
client drie andere manieren om op werk te wachten, en elke manier kan anders misgaan. Geen
daarvan beantwoordt die vraag voor je:

| Patroon | MCP-mechanisme | Gebruikte stream | Wie start deze | Wat gebeurt er bij een fout | Wat doet de client vervolgens | Practicum |
| --- | --- | --- | --- | --- | --- | --- |
| **Vraag het later opnieuw** | De Tasks-extensie, `io.modelcontextprotocol/tasks`: een bèta-extensie waarvoor je je moet aanmelden, geen onderdeel van het kernprotocol. Een aanroep retourneert een taak-ID om mee op te vragen `tasks/get`. | Er wordt geen verbinding opengehouden. Elke statusaanvraag is een eigen aanvraag. | De client kondigt de extensie aan. De server bepaalt per aanvraag of er een taak wordt teruggegeven. | Een `tasks/cancel` wordt bevestigd terwijl de taak nog steeds `working`. | Bewaar de taak-ID naast de bewerkingssleutel. Reconcileer na een annulering voordat je opnieuw schrijft. | [Tasks-practicum](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Laat het me weten wanneer de catalogus verandert** | Kern `subscriptions/listen`. | De langdurige antwoordstream van de luisteraanvraag. | De client, door de gewenste meldingstypen te benoemen. | De stream eindigt zonder resultaat. Een wijziging die plaatsvond terwijl de stream uit stond, wordt niet opnieuw afgespeeld. | Luister opnieuw met een nieuwe aanvraag-ID en lees daarna het record dat je nodig hebt opnieuw uit. | [Abonnementenpracticum](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Laat me weten hoe deze aanvraag verloopt** | Kern `notifications/progress` voor de aanvraag `progressToken`. | De antwoordstream van die aanvraag. | De client, door een `progressToken`te sturen. De server bepaalt of er wordt gerapporteerd. | Het antwoord gaat verloren nadat de schrijfactie is uitgevoerd. | Stuur een nieuwe aanvraag met een nieuwe aanvraag-ID en dezelfde **dezelfde** bewerkingssleutel. | [Abonnementenpracticum](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Houd de twee lagen gescheiden:

- **Protocolmechanismen** bepalen welke aanvraag, stream of handle je vervolgens gebruikt.
  Een verloren antwoord kan niet worden hervat: ‘Een verbroken antwoordstream verliest de aanvraag
  die nog in behandeling is; clients **MOETEN** deze opnieuw indienen als een nieuwe aanvraag met een nieuwe aanvraag-
  ID’ ([changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Om wijzigingen te blijven ontvangen nadat een luisterstream wegvalt, open je een nieuwe
  en kun je opnieuw pollen met een taak-ID.
- **Lokaal herstel via een zijwagen** is een technische praktijk: de bewerkingssleutel, de
  atomaire claim, reconciliatie met het registratiesysteem en stoppen wanneer
  de uitkomst onbekend is. Alleen deze laag voorkomt dat een nieuwe poging
  `T-0002`aanmaakt. Deze laag draait in je code, ongeacht wat het protocol doet.

De traces hieronder zijn afkomstig van echte uitvoeringen van de practica via in-memorytransporten, dus
ze laten geen echte netwerkuitval zien. De les over
[realtime streaming](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
toont ze allemaal volledig, inclusief de opdrachten waarmee je ze vastlegt en controleert.
Elk fragment toont één regel per bericht, met `->` voor client naar server, `<-`
voor server naar client, `XX` voor een antwoord dat door de testrelay is weggevallen, en `#` voor wat
de clientapp heeft gezien. De fragmenten laten `jsonrpc`en aanvraagmetadata weg, evenals
enkele resultaatvelden; in die les worden alle weglatingen opgesomd.

### Een bevestiging van annulering is geen terugdraaiing

Uit [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
waarbij `<taskId>` een willekeurige ID verhult:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Wat dit laat zien:** de server de annulering heeft bevestigd en de volgende statusaanvraag nog steeds
liet zien `working`. De
[Tasks-specificatie](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
zegt dat de status "**MAG** blijven `working` (of een andere niet-terminale status aannemen)
na de bevestiging, en **MAG** uiteindelijk een andere terminale status dan
`cancelled` bereiken ‘als het werk is voltooid voordat de annulering effect kon hebben’. Als
dat werk een ticket zou aanmaken, zou je het resultaat nog steeds moeten reconciliëren.

### Een gemiste wijziging wordt niet opnieuw afgespeeld

Uit [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
nadat de luisterstream van `A`is verbroken: `listen-1` verbinding

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Wat dit laat zien:** de nieuwe stream een nieuwe ID en een nieuwe bevestiging heeft, maar
de schrijfactie die plaatsvond toen er geen stream openstond alleen via de uitlezing binnenkomt.
Behandel een melding als een aanwijzing om het registratiesysteem uit te lezen, niet als een wijzigings-
logboek.

### Voor een verloren antwoord is dezelfde bewerkingssleutel nodig

Uit [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
waarbij de testrelay het antwoord op een aanvraag met een sleutel laat vallen `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Wat dit laat zien:** dit is het `T-0001` verhaal in echte MCP-berichten. De schrijfactie
is uitgevoerd voordat het antwoord verloren ging. De nieuwe poging is een nieuwe aanvraag met (ID 4) en dezelfde
bewerkingssleutel, dus de server geeft de oorspronkelijke uitkomst terug in plaats van een
tweede taak aan te maken. `-32001` is de eigen time-outcode van de Python-SDK, geen specificatiefout.

## Voer de oefening met foutinjectie uit

Het voorbeeld gebruikt twee SQLite-bestanden: het ene stelt de bewerkingsopslag voor en het
andere het externe ticketsysteem. Er is geen transactie die beide bestanden omvat.
De fout wordt geïnjecteerd nadat het ticket is vastgelegd, maar voordat de
zijwagen de voltooiing registreert.

De directe Python-methode accepteert `caller_id` als vervanging voor geauthenticeerde
servercontext. Voeg `caller_id` niet toe aan het door het model beheerde MCP-invoer-
schema.

Voorspel het resultaat voordat je de tests uitvoert:

| Pad | Resultaat na nieuwe poging | Aantal tickets |
| --- | --- | --- |
| Blinde nieuwe poging | Maakt aan `T-0002` na het verlies van het antwoord voor `T-0001` | 2 |
| Beveiligde nieuwe poging | Vindt en retourneert `T-0001` | 1 |

Installeer Python 3.13 met de standaardmodule `sqlite3` module. Voer dit uit vanuit de hoofdmap van de repository:
Voer het volgende uit:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

In Windows werken dezelfde opdrachten in PowerShell; vervang indien nodig
`python` door `py -3.13`. De opdracht eindigt met `Ran 6 tests` en `OK`.
De opdracht maakt tijdelijke SQLite-bestanden aan en verwijdert ze na de tests.

Als Python niet wordt gevonden, installeer dan Python 3.13 en open de terminal opnieuw. Als de
opdracht meldt `No module named 'sqlite3'`, gebruik dan een Python-installatie die
SQLite bevat. Als er geen tests worden gevonden, controleer dan of je huidige map
`08-BestPractices/reliability-sidecars/python` is en voer de opdracht opnieuw uit.

De zes tests laten zien dat:

1. een blinde nieuwe poging een duplicaat maakt;
2. verlies van de respons plus een herstart één ticket herstelt vanuit een duurzame claim;
3. een geverifieerde nieuwe poging het opgeslagen resultaat hergebruikt;
4. gewijzigde invoer of conflicterend extern bewijs wordt afgewezen;
5. een bestaande claim zonder extern bewijs veilig wordt gestopt; en
6. concurrente claims één eigenaar toelaten zonder een geverifieerd resultaat terug te draaien.

Open het voorbeeld:

- [Python-implementatie](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministische tests](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Traceer `test_guarded_retry_reconciles_after_response_loss` in het testbestand:
bepaal waar de respons op de eerste aanroep verloren gaat, waar de herstartte sidecar
de sleutel hergebruikt en welke assertions er zijn voor het aantal tickets en de uiteindelijke status. Vergelijk
dit met `test_naive_retry_repeats_a_committed_effect`. Leg vervolgens uit waarom een nieuwe
sleutel voor dezelfde actie de beveiliging zou ondermijnen.

Controleer je uitleg: de eerste aanroep laat een duurzame `claimed` registratie
achter nadat het ticket is aangemaakt. De herstartte sidecar vindt het ticket met dezelfde
sleutel, retourneert `T-0001`en registreert `verified`; het aantal tickets blijft
één. Een nieuwe sleutel identificeert een andere bewerking en kan die claim niet herstellen.

Traceer nu `test_existing_claim_without_evidence_does_not_repeat_effect` en
`test_same_key_with_different_input_is_rejected`. Noteer voor elk geval de
opgeslagen status of gewijzigde invoer, de opgegooide uitzondering en of er een tweede
ticket wordt aangemaakt. Vergelijk je aantekeningen met de assertions: bij een onzekere claim
wordt `OperationInProgress`opgegooid, bij gewijzigde invoer wordt `OperationKeyConflict`,
opgegooid en in geen van beide gevallen is het gerechtvaardigd om nog een ticket aan te maken. De conflicttest
controleert ook of bij niet-overeenkomend extern bewijs `ReconciliationConflict`.

wordt opgegooid. Schets tot slot hoe je eigen schrijfbewerking de
registratie van de bestemming kan opzoeken aan de hand van een bewerkingssleutel. Als de bestemming niet kan vaststellen of de actie is
uitgevoerd, beschrijf dan hoe je de onzekere uitkomst aan een
beheerder meldt in plaats van te gokken.

Het voorbeeld laat leases voor verouderde claims bewust buiten beschouwing. Een overnamebeleid
voor productie vereist een lease met beperkte duur, een atomaire overdracht van eigenaarschap en nog een externe
controle voordat de bewerking wordt uitgevoerd.

## Optionele implementatie uit de community

Agent Enhancer Utilities is een implementatie uit de community van dit
patroon op applicatieniveau. De planner kiest een herstelmethode, terwijl het
checkpoint de claim- en onzekere-resultaatstatussen registreert. De domeintool of MCP
server voert de echte actie nog steeds uit en verifieert die. Deze service maakt geen
deel uit van de MCP-specificatie en is niet vereist voor deze les.

| Lesconcept | Onderdeel van Agent Enhancer | Belangrijke beperking |
| --- | --- | --- |
| Herstelplan | `workflow-guard-planner` | Roept de domeintool niet aan |
| Claim en herstel | `workflow-checkpoint` | `external_proof` blijft `false` |
| Exact opnieuw afspelen via de sidecar | `lab.invoke_tool` | Gebruikt een afzonderlijke idempotentiesleutel |
| De echte actie verifiëren | Zoeken bij de bestemming/teruglezen | Wordt beheerd door de MCP-domeinserver |

Voor een exacte nieuwe poging van één sidecar-aanroep `lab.invoke_tool` accepteert
`idempotency_key`een externe sleutel. Die sleutel identificeert de sidecar-aanroep; het is niet de
zakelijke `operation_key` sleutel die voor het ticket wordt gebruikt.

Het openbare contract met tags en een optioneel voorbeeld met netwerkverbinding zijn
hier beschikbaar:

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Voorbeeld van planner en gesimuleerd domein](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Deze links illustreren het applicatiepatroon. Ze beweren niet dat de
gehoste service voldoet aan MCP `2026-07-28`, en de checkpointstatus geldt nooit als
extern bewijs van het ticket.

## Checklist voor productie

- [ ] Maak de bewerkingssleutel aan en sla deze op vóór de eerste externe poging.
- [ ] Koppel de sleutel aan de aanroeper, de toolversie en de hash van de genormaliseerde invoer.
- [ ] Wijs gewijzigde invoer onder een bestaande sleutel af.
- [ ] Wijs één eigenaar toe met een atomaire bewerking in een gedeelde opslag.
- [ ] Geef de sleutel door aan de downstreamprovider als die idempotentie ondersteunt.
- [ ] Verwerk onzekere uitkomsten voordat je opnieuw schrijft.
- [ ] Bewaar geverifieerde resultaten en bewijs gedurende de volledige periode waarin nieuwe pogingen mogelijk zijn.
- [ ] Stop voor beoordeling wanneer de externe uitkomst niet veilig kan worden vastgesteld.

## Samenvatting en vervolgstappen

Bij een time-out is de uitkomst van een schrijfbewerking onbekend. Houd de bewerkingssleutel stabiel,
verifieer de registratie bij de bestemming en stop als bewijs ontbreekt of tegenstrijdig is.
Het lokale voorbeeld laat herstel op applicatieniveau zien, geen MCP
endpoint of complete productie-implementatie.

Vorige: [Best practices voor MCP-ontwikkeling](../README.md).
Volgende: [Casestudy's](../../09-CaseStudy/README.md).

## Referenties

- [MCP-specificatie `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` richtlijnen voor tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks-extensie](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` abonnementen](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` annulering](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0-specificatie](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->