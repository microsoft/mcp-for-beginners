# Voer dezelfde aanroep uit op twee echte replica's

> Deze les is bedoeld voor [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dit keuzeonderdeel bouwt voort op [lab 10, implementatiestrategieën](../README.md). Je start
twee MCP-servers als afzonderlijke processen van het besturingssysteem, zet er een round-robin-proxy
voor en geeft ze één gedeelde opslag. Vervolgens laat je er één opzettelijk
uitvallen en controleer je of je aanroeper dat niet merkt.

Denk aan een garderobe met twee medewerkers en één rek. Je ticketnummer ligt
op het rek, niet in het geheugen van een medewerker, dus elke medewerker kan je
jas ophalen. De medewerker controleert nog steeds of het ticket van jou is. Als één medewerker
pauze neemt, blijft de ander vanaf hetzelfde rek werken.

Trek 45–60 minuten uit voor het lokale deel. Het Azure-deel is optioneel.

## Wat je leert

- Waarom een server van 2026-07-28 geen sessieaffiniteit nodig heeft en wat daarvoor in de plaats komt.
- Hoe een door de server uitgegeven handle gekoppeld blijft aan de aanroeper die deze heeft aangemaakt, op
  elke replica.
- Hoe je veilig opnieuw probeert wanneer een replica uitvalt nadat deze de wijziging heeft vastgelegd: een nieuwe JSON-RPC
  `id`, dezelfde sleutel voor de toepassingsbewerking en geen dubbel neveneffect.
- Hoe een W3C `traceparent` in `_meta` je spans van verschillende
  replica's kunt samenvoegen.
- Hoe je koude en warme latentie, aanroepen per replica en opslag-
  bewerkingen meet en de aantallen vervolgens omzet in een kosten- *raming*.
- Waarom een lange `subscriptions/listen` stream en serverless-tijdslimieten
  in tegengestelde richtingen trekken.

## Vereisten

- Voltooi [staatloze verzoeken en expliciete handles](../../../03-GettingStarted/17-stateless-core/README.md).
  Dit lab verplaatst de replica's in hetzelfde proces naar echte processen.
- Lees [abonnementen en wijzigingsgebeurtenissen](../../../03-GettingStarted/19-subscriptions/README.md)
  voor de vergelijkingstabel verderop in dit lab.
- CPython 3.13.17 (het doel van de cursus) en `mcp==2.3.0`. De vastgelegde uitvoeringen
  hieronder gebruikten CPython 3.13.14 op Windows.
- Geen Docker, cloudaccount, model-API of inloggegevens nodig voor het lokale deel.

## Hoe de fixture in elkaar zit

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| Bestand | Rol |
| --- | --- |
| `server.py` | Eén replica. Staatloze Streamable HTTP `MCPServer` met JSON-antwoorden. Tools `create_basket`, `add_item`, en `view_basket`. Koppelt een bearer-token aan een principal, voegt `x-replica` en `x-replica-pid` responsheaders toe en stelt beschikbaar `/healthz`. |
| `balancer.py` | Een kleine round-robin-reverseproxy. Deze koppelt een aanroeper nooit aan één replica. Als er geen verbinding mee kan worden gemaakt, probeert deze de volgende replica. Als een replica uitvalt nadat het verzoek is verzonden, retourneert deze `502` met `x-upstream-error: after-send`, omdat deze niet kan weten of de tool de wijziging heeft vastgelegd. |
| `fleet.py` | Start beide replica's en de load balancer op tijdelijke loopback-poorten, wacht op `/healthz` met een deadline en beëindigt of herstart een replica. |
| `client.py` | Voert het scenario uit, registreert welke replica elk verzoek heeft afgehandeld, probeert het veilig opnieuw en drukt de metingen af. |
| `cost_estimate.py` | Zet gemeten aantallen om in een als zodanig aangeduide kostenraming. |
| `test_two_replicas.py` | Zeven tests die de invarianten bewijzen. |
| `Dockerfile`, `../infra/` | Optionele implementatie op Azure Container Apps. Niet uitgevoerd door de auteurs van de cursus. |

De load balancer is een afzonderlijk proces, geen round-robin aan de clientzijde. Een
loop aan de clientzijde zou zelf replica's kunnen kiezen, maar dan zou je client kennis hebben van
replica's, precies wat een echte load balancer verbergt. Met een proxy
ziet de client één URL, net zoals in Azure.

## Uitvoeren

Vanuit de hoofdmap van de repository:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Gebruik op macOS of Linux `python3` als `python` niet in je pad staat.

### Verwachte uitvoer

Proces-ID's, poorten, trace-ID's en tijden verschillen bij elke uitvoering. De volgorde van replica's
kan beginnen met `B`. Dit is van een vastgelegde uitvoering:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

Elk `[A#9:502 -> B#10:200]` spoor vermeldt de replica, de JSON-RPC `id`, en
de HTTP-status voor elke poging. De Windows-exitcode voor een beëindigd proces is
`1`. Exitcode `70` is afkomstig van de testhook die een replica laat crashen nadat deze
de wijziging heeft vastgelegd.

## Waarom sessieaffiniteit niet nodig is

De specificatie maakt van MCP een staatloos protocol. In
[Staatloosheid](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
servers **MOETEN NIET** vereisen dat een client dezelfde verbinding of hetzelfde
proces hergebruikt, en bepalen dat status die meerdere verzoeken omvat **MOET** worden aangeduid met een expliciete
identifier die de client bij elk verzoek meestuurt. Het
[Streamable HTTP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
heeft sessies op protocolniveau verwijderd, dus er is geen `Mcp-Session-Id` om op te routeren.

Dan blijven er twee taken over voor je code:

1. **Houd status buiten het proces.** Beide replica's openen hetzelfde SQLite-bestand.
   Elke toolaanroep opent zijn eigen korte transactie en schrijfbewerkingen gebruiken
   `BEGIN IMMEDIATE`, zodat de twee processen geen gedeeltelijke schrijfbewerkingen door elkaar heen uitvoeren.
2. **Autoriseer elk gebruik van een handle.** `create_basket` retourneert een
   onvoorspelbare `basket_id`, en de opslag registreert welke principal er eigenaar van is
   . `view_basket` en `add_item` zoeken de winkelmand op *en* de eigenaar. bob
   krijgt hetzelfde `Basket unavailable` antwoord voor de winkelmand van iemand anders als voor een
   winkelmand die niet bestaat, zodat de fout niet bevestigt dat een handle
   echt is.

Omdat beide taken in code en gegevens zijn ondergebracht, blijft de Azure Container Apps-instelling voor
[sessieaffiniteit](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
op de standaardwaarde staan, `none`.

## Een replica opnieuw starten en status behouden

`fleet.kill("A")` beëindigt het proces van replica A. De verbindingspoging van de load balancer
mislukt, dus stuurt deze het verzoek naar B, die de winkelmand uit de opslag leest.
`fleet.restart("A")` start een nieuw proces met een nieuwe proces-ID en een nieuwe
poort, en de load balancer krijgt het nieuwe adres door. De opnieuw gestarte A verwerkt vervolgens een
winkelmand waarvan deze de aanmaak nooit heeft gezien. Dat is de schaaluitbreidingseigenschap: geen enkele replica
is ergens eigenaar van.

## Opnieuw proberen zonder dubbel neveneffect

De gevaarlijke fout is een replica die de wijziging vastlegt en vervolgens uitvalt voordat deze
antwoordt. De testhook doet dit precies voor de `cheese` aanroep:

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

Twee regels maken de nieuwe poging veilig:

- **Een nieuwe JSON-RPC `id` voor elke poging.** De `id` koppelt een antwoord
  alleen aan het bijbehorende verzoek. De specificatie vereist dat deze verschilt van elk verzoek
  waarop de afzender nog wacht, en zegt niets over de vraag of het werk
  al heeft plaatsgevonden. De SDK wijst voor elke poging een nieuwe `id` toe, dus gebruik niet
  de `id` om duplicaten te detecteren.
- **Dezelfde bewerkingssleutel voor dezelfde intentie.** `add_item` en
  `create_basket` vereisen een `operation_key`. De opslag bewaart elke sleutel, per
  principal, met een vingerafdruk van de argumenten en het resultaat, in dezelfde
  transactie als de wijziging. Een herhaling met dezelfde argumenten retourneert het
  opgeslagen resultaat met `replayed: true`. Een herhaling met *andere* argumenten wordt
  geweigerd met `Operation key already used for a different request`.

`client.py` probeert het alleen opnieuw bij alleen-lezen tools of aanroepen die een bewerkingssleutel bevatten.
Sleutels en winkelmanden verlopen, zodat de opslag begrensd blijft.

## Traces over replica's heen correleren

De specificatie reserveert de `traceparent`, `tracestate`, en `baggage` sleutels
in [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
voor W3C Trace Context. `client.py` stuurt één trace-ID voor de hele `cheese`
bewerking en een nieuwe span-ID voor elke poging:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

De load balancer registreert de trace-ID die deze heeft doorgestuurd, en elke replica schrijft één JSON-
`tool_call` logregel met `trace_id`, `parent_span_id`, `jsonrpc_id`, en
`operation_key`. In de verwachte uitvoer registreerde replica A de vastgelegde
poging en replica B de herhaling, beide onder trace
`ba68082fee58d280957fa593d06a6a0d`. Zoek op die ID en je vindt beide spans.
Een ongeldige `traceparent` wordt genegeerd en de replica begint een nieuwe trace.

Dit lab schrijft logregels in plaats van OpenTelemetry-spans te exporteren, zodat je
ze zonder collector kunt lezen. De veldnamen komen overeen met wat een
exporter zou verzenden.

## Latentie, aanroepen en opslagbewerkingen meten

De latentietabel heeft één rij per replicaproces *proces*, zodat een opnieuw gestarte replica
een nieuwe rij krijgt:

- **Opstarttijd in ms**: vanaf het starten van het proces tot een gezonde `/healthz`.
- **Koude tijd in ms**: het eerste MCP-verzoek dat dit proces heeft afgehandeld.
- **Warme p50 in ms**: de mediaan van de rest.
- **Verzoeken** en **opslagbewerkingen**: geteld door de client, per
  route van de replica `/stats` en door de logregels. De tests controleren of de
  drie overeenkomen.

Dit zijn loopback-metingen op één machine. Ze laten zien waar de tijd naartoe gaat,
zoals het opstarten van de interpreter, maar het zijn geen cloudlatenties. De tests controleren
invarianten, geen tijdsdrempels: beide replica's hebben verzoeken afgehandeld en de status is behouden.

## Kosten ramen op basis van wat je hebt gemeten

`cost_estimate.py` is een **raming**, die wordt aangeduid als engineeringpraktijk. Het
is geen factuur, prijslijst of protocolvereiste:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

De cursus bevat geen prijzen, omdat die veranderen en afhangen van regio en
valuta. Kopieer `prices.example.json` naar `prices.json`, vul de eenheids-
prijzen in vanaf de gekoppelde Azure-prijspagina's en voer uit:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

De raming gebruikt vCPU- en geheugengrootten die overeenkomen met `infra/main.bicep`. Er
wordt geen rekening gehouden met de maandelijkse gratis hoeveelheid, omdat die wordt gedeeld door elke
app in je abonnement. Lineair schalen overschat de rekenkracht voor een drukke app en
onderschat deze wanneer `minReplicas` inactieve replica's actief houdt; vergelijk de raming daarom
met echte cijfers als je implementeert.

## Langlopende streams versus hostinglimieten

Korte toolaanroepen passen op bijna elke host. Een `subscriptions/listen` stream is
anders: het is één verzoek waarvan het antwoord open blijft.

| Vraag | `subscriptions/listen` (protocol) | Azure Container Apps | Azure Functions, HTTP-trigger |
| --- | --- | --- | --- |
| Hoe lang kan één verzoek duren? | Geen protocolmaximum. De stream blijft open totdat de client annuleert, de server deze beëindigt of het transport wordt gesloten. | Ingress- [aanvraagtime-out is 240 seconden](https://learn.microsoft.com/azure/container-apps/ingress-overview). Premium-ingress, dat op een gefactureerd, toegewezen workloadprofiel draait, voegt een [inactieve aanvraagtime-out van 4–30 minuten toe](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (standaard: 4). | Een HTTP-triggerfunctie moet binnen [230 seconden](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) reageren op elk plan. Daarna krijgt de aanroeper `502` terwijl de functie blijft draaien. |
| Afzonderlijke uitvoeringslimiet | Geen. | Geen per aanvraag buiten ingress. Replica's blijven draaien totdat ze worden afgeschaald. | Functietime-out: Consumption standaard 5 minuten, maximaal 10. Flex Consumption, Premium en Dedicated: standaard 30 minuten. |
| Wat gebeurt er wanneer de stream onverwacht eindigt? | Het [transport sluit zonder voltooiingsresultaat](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). De client kan opnieuw verbinding maken, moet `subscriptions/listen` opnieuw verzenden en moet de actuele status ophalen, omdat gemiste meldingen niet opnieuw worden afgespeeld. | Dezelfde protocolregels. Een schaal-in of een nieuwe revisie kan ook open streams beëindigen. | Dezelfde protocolregels, maar dit gebeurt veel vaker. |
| Geschikt voor dit lab | Niet gebruikt. De tools in dit lab zijn korte aanroepen. | Goede keuze voor korte aanroepen. Voor lange streams is een client nodig die opnieuw verbinding maakt en de status opnieuw ophaalt. | Korte aanroepen passen. Een langlopende luisterstream past niet binnen de HTTP-limiet. |

Hostinglimieten zijn platformfeiten. Of je frequente nieuwe verbindingen accepteert, is
engineeringpraktijk, geen protocolvereiste. Of de limiet van 240 seconden van
Container Apps een stream afbreekt die gebeurtenissen blijft verzenden, is hier niet gecontroleerd.
Test dit op je eigen implementatie voordat je erop vertrouwt.

## Optioneel: implementeren op Azure Container Apps met een beperkt budget

> [!IMPORTANT]
> **NIET-GEVERIFIEERDE implementatie.** De auteurs van de cursus hebben
> `infra/main.bicep` gecompileerd en gelint met Bicep CLI 0.49.2, maar hebben de image niet gebouwd of
> deploy it. De stappen maken resources waarvoor kosten in rekening worden gebracht: een Basic
> containerregister, een opslagaccount, een Log Analytics-werkruimte en een
> containerapp. Een budget verstuurt waarschuwingen, maar stopt de uitgaven niet, en kostengegevens kunnen 8–24 uur achterlopen. Ruim alles op zodra je klaar bent.
> Ruim alles op zodra je klaar bent.

`infra/main.bicep` houdt de implementatie klein:

- `minReplicas: 0` standaard, zodat de app [schaalt naar nul](https://learn.microsoft.com/azure/container-apps/scale-app)
  en geen gebruikskosten heeft wanneer deze inactief is.
- `maxReplicas: 2`, het maximum dat de template toestaat.
- Sessieaffiniteit `none`, modus met één revisie en 0,25 vCPU met 0,5 GiB per
  replica.
- Een dagelijkse limiet voor gegevensopname in Log Analytics en een bewaartermijn van 30 dagen.
- Een maandbudget met waarschuwingen bij 50% en 90% van de werkelijke kosten en bij 100% van de
  geraamde kosten.
- De image wordt opgehaald met een beheerde identiteit, en willekeurige bearer-tokens worden doorgegeven als
  een geheim. De server weigert te starten buiten loopback met de openbare fixture-
  tokens.

> [!WARNING]
> De template koppelt het SQLite-bestand vanuit een Azure Files-share. Daardoor blijft
> deze oefening beperkt tot één bewegend onderdeel, maar SQLite via een netwerkbestandssysteem is
> alleen veilig bij weinig gelijktijdigheid, aldus
> [de eigen richtlijnen van SQLite](https://www.sqlite.org/useovernet.html). Voor echt
> verkeer plaats je hetzelfde store-contract in een beheerde database.

Implementeer met PowerShell 7 en de Azure CLI. `az acr build` bouwt de image in
Azure, dus je hebt Docker niet nodig:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Het script toont de MCP-URL en stelt `TWO_REPLICAS_TOKEN` en
`TWO_REPLICAS_BOB_TOKEN` in je PowerShell-sessie in zonder ze af te drukken.

Om twee warme replica's te meten, verhoog je de ondergrens alleen tijdens de meting:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Om een koude start te meten, wacht je totdat de app naar nul is geschaald. Het schalen
naar beneden gebeurt na een afkoelperiode, dus controleer met
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Voer de client daarna opnieuw uit. Het eerste verzoek omvat het opstarten van de replica.

Replicanamen komen uit de `CONTAINER_APP_REPLICA_NAME` omgevingsvariabele.
Store-bewerkingen en tracecorrelatie komen uit
[consolelogboeken in Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Meet de werkelijke kosten in de Azure-portal: open **Cost Management** > **Cost
analysis**, stel het bereik in op je resourcegroep, groepeer op **Meter**, en gebruik
dagelijkse granulariteit. Vergelijk dit met je `cost_estimate.py` uitvoer en pas
je aannames aan. Houd rekening met een dag voordat de gegevens binnenkomen.

Ruim alles op:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

De tweede opdracht toont `false` wanneer het verwijderen is voltooid.

## Verifiëren

Voer de tests uit vanuit `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Verwacht resultaat: `7 passed`. Elke test start een eigen paar replica's, dus de
suite duurt een minuut of twee. Voeg `-s` toe om de latentietabel te zien.

| Criterium | Test |
| --- | --- |
| Aanroepen wisselen af tussen twee processen, en een handle van de ene replica werkt op de andere zonder sessieheader | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Een andere principal wordt op beide replica's geweigerd, en een verzoek zonder token krijgt `401` | `test_other_principal_is_denied_on_either_replica` |
| Beëindig de replica die een handle heeft aangemaakt, blijf op de andere werken, start de eerste opnieuw en lees op beide dezelfde status; bob wordt nog steeds geweigerd | `test_recycling_a_replica_preserves_authorized_state` |
| Een crash na de commit wordt opnieuw geprobeerd met een nieuwe JSON-RPC `id` en dezelfde bewerkingssleutel, zonder dubbel item; hergebruik van de sleutel met andere argumenten wordt geweigerd | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Eén trace-ID verbindt de load balancer en beide replica's; een ongeldige `traceparent` start een nieuwe trace | `test_traceparent_correlates_spans_across_replicas` |
| Koude en warme latentie, verzoeken per replica en store-bewerkingen worden gemeten, op drie manieren geteld en verwerkt in een schatting met labels | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Een replica die buiten loopback is gebonden, weigert de openbare fixture-tokens | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Test jezelf:

- Waarom kan de load balancer bij een verbindingsfout overschakelen, maar niet nadat deze
  het verzoek heeft verzonden?
- Wat zou er misgaan als de nieuwe poging dezelfde bewerkingssleutel gebruikte, maar het
  item wijzigde?
- Welke getallen in de tabel zouden veranderen op Azure en welke zouden
  hetzelfde blijven?

## Herkomst van de bronnen

Specificatie (2026-07-28):

- [Statelessness](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  en [`_meta` tracecontext](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Abonnementen en annulering](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, en `streamable_http_app()` met
  `stateless_http=True` en `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` geeft de client door `_meta`, inclusief
  `traceparent`: `src/mcp/server/mcpserver/context.py` en
  `src/mcp/server/context.py`.
- Een nieuwe JSON-RPC `id` per verzoek: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Een `502` van de load balancer wordt weergegeven als `MCPError` met code `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, op Microsoft Learn:

- [Overzicht van inkomend verkeer](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [sessieaffiniteit](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  en [instellingen voor inkomend verkeer van de omgeving](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Schaalregels en replicalimieten](https://learn.microsoft.com/azure/container-apps/scale-app),
  [statuscontroles](https://learn.microsoft.com/azure/container-apps/health-probes),
  en [Azure Files-opslagkoppelingen](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Facturering en gratis tegoed](https://learn.microsoft.com/azure/container-apps/billing)
  en [ingebouwde omgevingsvariabelen](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [time-outs van Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  en [limieten voor HTTP-triggers](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Budgetten maken](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  en [dagelijkse limiet van Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Prijzen: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), en
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

De cursusmakers hebben `infra/main.bicep` (Bicep CLI 0.49.2,
zonder waarschuwingen) gecompileerd en gelint, en `infra/deploy.ps1` zonder fouten geparseerd. Niet geverifieerd: een
implementatie van de template, het bouwen van de image, het uitvoeren van het implementatiescript,
SQLite-vergrendeling op Azure Files, het verwijderen van het budget, de KQL-query's, de werkelijke kosten,
en hoe Container Apps of Functions omgaan met een lange `subscriptions/listen`
stream.

## Wat nu

Ga terug naar [lab 10, implementatiestrategieën](../README.md), of lees
[een stateless MCP-toepassing schalen](../../../05-AdvancedTopics/mcp-scaling/README.md)
voor productiepatronen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->