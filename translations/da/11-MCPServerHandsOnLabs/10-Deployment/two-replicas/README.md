# Kør det samme kald på to rigtige replikaer

> Denne lektion retter sig mod [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette valgfag bygger videre på [lab 10, udrulningsstrategier](../README.md). Du starter
to MCP-servere som separate processer i operativsystemet, placerer en round-robin-proxy
foran dem og giver dem ét fælles lager. Derefter får du med vilje den ene til at fejle
og kontrollerer, at din klient ikke bemærker det.

Forestil dig en garderobe med to garderobepersonaler og ét bøjlestativ. Dit nummer står
på stativet, ikke i et garderobepersonales hukommelse, så hvem som helst af dem kan hente din
frakke. Garderobepersonalet kontrollerer stadig, at nummeret er dit. Hvis den ene holder
pause, kan den anden fortsætte med at arbejde ud fra det samme stativ.

Afsæt 45–60 minutter til den lokale del. Azure-delen er valgfri.

## Det lærer du

- Hvorfor en server fra 2026-07-28 ikke behøver sessionsaffinitet, og hvad der erstatter den.
- Hvordan et håndtag, som serveren udsteder, forbliver knyttet til den klient, der oprettede det, på
  hver replika.
- Sådan prøver du sikkert igen, når en replika dør efter at have gennemført sin ændring: et nyt JSON-RPC
  `id`, den samme nøgle til applikationshandlingen og ingen dubleret sideeffekt.
- Hvordan en W3C `traceparent` -kontekst i `_meta` gør det muligt at samle spans fra forskellige
  replikaer.
- Sådan måler du kold og varm latenstid, kald pr. replika og lager-
  handlinger og derefter omdanner optællingerne til et omkostnings- *estimat*.
- Hvorfor en lang `subscriptions/listen` stream og serverløse tidsgrænser trækker i
  hver sin retning.

## Forudsætninger

- Gennemfør [tilstandsløse forespørgsler og eksplicitte håndtag](../../../03-GettingStarted/17-stateless-core/README.md).
  Dette lab flytter replikaerne fra processer i samme program til rigtige processer.
- Læs [abonnementer og ændringshændelser](../../../03-GettingStarted/19-subscriptions/README.md)
  for at se sammenligningstabellen senere i dette lab.
- CPython 3.13.17 (kursusmålet) og `mcp==2.3.0`. De registrerede kørsler
  nedenfor brugte CPython 3.13.14 på Windows.
- Ingen Docker, cloudkonto, model-API eller legitimationsoplysninger er nødvendige til den lokale del.

## Sådan hænger testopsætningen sammen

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

| Fil | Rolle |
| --- | --- |
| `server.py` | Én replika. Tilstandsløs Streamable HTTP `MCPServer` med JSON-svar. Værktøjer `create_basket`, `add_item`, og `view_basket`knytter et bearer-token til en principal, tilføjer `x-replica` og `x-replica-pid` svarheadere og eksponerer `/healthz`. |
| `balancer.py` | En lille round-robin-reverseproxy. Den knytter aldrig en klient til en bestemt replika. Hvis den ikke kan oprette forbindelse, prøver den den næste replika. Hvis en replika dør, efter at forespørgslen er sendt, returnerer den `502` med `x-upstream-error: after-send`, fordi den ikke kan vide, om værktøjet gennemførte sin handling. |
| `fleet.py` | Starter begge replikaer og load balanceren på dynamisk tildelte loopback-porte, venter på `/healthz` med en tidsfrist og stopper eller genstarter en replika. |
| `client.py` | Kører scenariet, registrerer, hvilken replika der håndterede hver forespørgsel, prøver sikkert igen og udskriver målingerne. |
| `cost_estimate.py` | Omdanner de målte optællinger til et mærket omkostningsestimat. |
| `test_two_replicas.py` | Syv tests, der beviser invarianterne. |
| `Dockerfile`, `../infra/` | Valgfri udrulning til Azure Container Apps. Ikke kørt af kursusforfatterne. |

Load balanceren er en separat proces i stedet for en round-robin-løkke på klientsiden. En
løkke på klientsiden kunne selv vælge replikaer, men så ville klienten kende til
replikaerne, hvilket netop er det, en rigtig load balancer skjuler. Med en proxy
ser klienten én URL, sådan som den ville gøre i Azure.

## Kør det

Fra roden af repositoryet:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

På macOS eller Linux skal du bruge `python3` hvis `python` ikke er i din PATH.

### Forventet output

Proces-id'er, porte, trace-id'er og tidsmålinger varierer fra kørsel til kørsel. Replika-
rækkefølgen kan begynde med `B`. Dette er fra en registreret kørsel:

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

Hvert `[A#9:502 -> B#10:200]` forløb viser replikaen, JSON-RPC- `id`og HTTP-statussen for hvert forsøg. Windows-afslutningskoden for en stoppet proces er
. Afslutningskoden
`1`kommer fra testkrogen, der får en replika til at gå ned, efter at den `70` har
gennemført sin ændring.

## Hvorfor sessionsaffinitet ikke er nødvendig

Specifikationen gør MCP til en tilstandsløs protokol. I
[Tilstandsløshed](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
bør servere **IKKE** kræve, at en klient genbruger den samme forbindelse eller
proces, og tilstand, der strækker sig over flere forespørgsler, **SKAL** refereres til med en eksplicit
identifikator, som klienten sender med hver forespørgsel. Transporten
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
fjernede sessions på protokolniveau, så der er ingen `Mcp-Session-Id` at route efter.

Dermed er der to opgaver, din kode skal klare:

1. **Opbevar tilstand uden for processen.** Begge replikaer åbner den samme SQLite-fil.
   Hvert værktøjskald åbner sin egen korte transaktion, og skrivninger bruger
   `BEGIN IMMEDIATE`, så de to processer aldrig fletter dele af en skrivning sammen.
2. **Godkend hver brug af et håndtag.** `create_basket` returnerer et
   uforudsigeligt `basket_id`, og lageret registrerer den principal, der ejer
   det. `view_basket` og `add_item` slår kurven *og* ejeren op. bob
   får det samme `Basket unavailable` svar for en andens kurv som for en
   kurv, der ikke findes, så fejlen bekræfter ikke, at et håndtag
   er gyldigt.

Fordi begge opgaver håndteres i kode og data,
[forbliver indstillingen for sessionsaffinitet](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
i Azure Container Apps på standardværdien, `none`.

## Genbrug en replika, og bevar tilstanden

`fleet.kill("A")` afslutter processen for replika A. Load balancerens forbindelsesforsøg
mislykkes, så den sender forespørgslen til B, som læser kurven fra lageret.
`fleet.restart("A")` starter en ny proces med et nyt proces-id og en ny
port, og load balanceren får besked om den nye adresse. Den genstartede A håndterer derefter en
kurv, som den aldrig så blive oprettet. Det er egenskaben ved horisontal skalering: ingen replika
ejer noget.

## Prøv igen uden en dubleret sideeffekt

Den farlige fejl opstår, når en replika gennemfører ændringen og derefter dør, før den
svarer. Testkrogen gør netop dette for `cheese` kaldet:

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

To regler gør det sikkert at prøve igen:

- **Et nyt JSON-RPC `id` for hvert forsøg.** Id'et `id` knytter kun et svar
  til dets forespørgsel. Specifikationen kræver, at det er forskelligt fra alle forespørgsler,
  som afsenderen stadig venter på svar på, og siger intet om, hvorvidt arbejdet
  allerede er udført. SDK'et tildeler et nyt `id` for hvert forsøg, så brug ikke
  til at registrere dubletter. `id` Den samme handlingsnøgle for den samme hensigt
- **og.** `add_item` kræv en
  `create_basket` . Lageret gemmer hver nøgle pr. `operation_key`principal sammen med et fingeraftryk af argumenterne og resultatet i den samme
  transaktion som ændringen. En gentagelse med de samme argumenter returnerer det
  gemte resultat med
  . En gentagelse med `replayed: true`andre *argumenter* afvises med
  . `Operation key already used for a different request`.

`client.py` prøver kun læsebeskyttede værktøjer eller kald med en handlingsnøgle igen.
Nøgler og kurve udløber, så lageret forbliver af begrænset størrelse.

## Knyt spor sammen på tværs af replikaer

Specifikationen reserverer `traceparent`, `tracestate`, og `baggage` nøgler
i [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
til W3C Trace Context. `client.py` sender ét trace-id for hele `cheese`
handlingen og et nyt span-id for hvert forsøg:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Load balanceren logger det trace-id, den videresendte, og hver replika skriver en JSON
`tool_call` loglinje med `trace_id`, `parent_span_id`, `jsonrpc_id`, og
`operation_key`. I det forventede output loggede replika A det gennemførte
forsøg, og replika B loggede gentagelsen; begge under trace
`ba68082fee58d280957fa593d06a6a0d`. Søg efter det id, så får du begge spans.
Et fejlformet `traceparent` ignoreres, og replikaen starter et nyt trace.

Dette lab skriver loglinjer i stedet for at eksportere OpenTelemetry-spans, så du
kan læse dem uden en collector. Feltnavnene svarer til det, en
eksportør ville sende.

## Mål latenstid, kald og lagerhandlinger

Latenstabellen har én række pr. replika- *proces*, så en genstartet replika
får en ny række:

- **Opstart ms**: fra processen startes, til den er sund og `/healthz`.
- **Kold ms**: den første MCP-forespørgsel, processen håndterede.
- **Varm p50 ms**: medianen af de resterende.
- **Forespørgsler** og **lagerhandlinger**: optalt af klienten, af hver replika, efter
  rute, og ud fra loglinjerne. Testene kontrollerer, at `/stats` de
  tre stemmer overens.

Dette er loopback-målinger på én maskine. De viser, hvor tiden går,
f.eks. til opstart af fortolkeren, men de er ikke cloud-latenstid. Testene kontrollerer
invarianter, ikke tidsgrænser: Begge replikaer håndterede forespørgsler, og tilstanden blev bevaret.

## Anslå omkostninger ud fra det, du målte

`cost_estimate.py` er et **estimat**, mærket som teknisk praksis. Det
er ikke en regning, en prisliste eller et protokolkrav:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Kurset indeholder ikke priser, fordi de ændrer sig og afhænger af region og
valuta. Kopiér `prices.example.json` til `prices.json`, udfyld enhedspriserne fra de tilknyttede Azure-prissider, og kør:
Estimatet bruger vCPU- og hukommelsesstørrelser, der svarer til

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

. Det `infra/main.bicep`trækker ikke den månedlige gratis kvote fra, fordi den deles af alle
apps i dit abonnement. Lineær skalering overvurderer beregningsomkostningerne for en travl app og
undervurderer dem, når
holder inaktive replikaer kørende, så sammenlign estimatet `minReplicas` med de faktiske tal, hvis du udruller.
Langlivede streams kontra hostinggrænser

## Korte værktøjskald passer til næsten enhver vært. En

stream er `subscriptions/listen` anderledes: Det er én forespørgsel, hvis svar forbliver åbent.
Spørgsmål

| Protokol | `subscriptions/listen` (Azure Container Apps) | Azure Functions, HTTP-trigger | Hvor længe kan én forespørgsel vare? |
| --- | --- | --- | --- |
| Ingen protokolmaksimum. Streamen forbliver åben, indtil klienten annullerer, serveren afslutter den, eller transporten lukkes. | Ingress | forespørgslens timeout er 240 sekunder [. Premium-ingress, der kører på en dedikeret arbejdsbelastningsprofil med betaling, tilføjer en](https://learn.microsoft.com/azure/container-apps/ingress-overview)timeout for inaktive forespørgsler på 4–30 minutter [standardindstillingen er 4](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (En HTTP-triggerfunktion skal svare inden for). | 230 sekunder [på alle planer. Derefter får klienten](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) mens funktionen fortsætter med at køre. `502` Separat kørselsgrænse |
| Ingen. | Ingen pr. forespørgsel ud over ingress. Replikaer kører, indtil de skaleres ind. | Funktions-timeout: Consumption har 5 minutter som standard og 10 minutter som maksimum. Flex Consumption, Premium og Dedicated har 30 minutter som standard. | Hvad sker der, når streamen afsluttes uventet? |
| Transporten | lukkes uden et afslutningsresultat [. Klienten kan genoprette forbindelsen, skal sende](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)igen og bør hente den aktuelle tilstand, fordi mistede notifikationer ikke afspilles igen. `subscriptions/listen` Samme protokolregler. En skalering ind eller en ny revision kan også afslutte åbne streams. | Samme protokolregler, men det sker langt oftere. | Egnethed til dette lab |
| Bruges ikke. Værktøjerne i dette lab er korte kald. | Velegnet til korte kald. Lange streams kræver en klient, der genopretter forbindelsen og henter data igen. | Korte kald fungerer. En langvarig lyttestream passer ikke til HTTP-grænsen. | Hostinggrænser er fakta om platformen. Om hyppige genoprettelser af forbindelsen er acceptable, er |

teknisk praksis, ikke et protokolkrav. Om grænsen på 240 sekunder i
Container Apps afbryder en stream, der fortsætter med at sende hændelser, er ikke bekræftet
her. Test det i din egen udrulning, før du baserer dig på det.
Valgfrit: Udrul til Azure Container Apps på et budget

## UVERIFICERET udrulning

> [!IMPORTANT]
> **Kursusforfatterne kompilerede og lintede.** med Bicep CLI 0.49.2, men byggede ikke imaget eller
> `infra/main.bicep` kørte udrulningen.
> implementér det. Trinnene opretter fakturerbare ressourcer: et Basic
> containerregister, en lagerkonto, et Log Analytics-arbejdsområde og en
> containerapp. Et budget sender advarsler, men stopper ikke forbruget, og omkostnings
> data kan være 8–24 timer forsinkede. Slet alle ressourcer, når du er færdig.

`infra/main.bicep` holder implementeringen lille:

- `minReplicas: 0` som standard, så appen [skalerer ned til nul](https://learn.microsoft.com/azure/container-apps/scale-app)
  og ikke har nogen forbrugsomkostninger, når den er inaktiv.
- `maxReplicas: 2`, det maksimale antal, skabelonen tillader.
- Sessionsaffinitet `none`, tilstand med én revision og 0,25 vCPU med 0,5 GiB pr.
  replika.
- En daglig grænse for indlæsning til Log Analytics og 30 dages opbevaring.
- Et månedligt budget med advarsler ved 50 % og 90 % af de faktiske omkostninger og ved 100 % af
  de forventede omkostninger.
- Et image, der hentes med en administreret identitet, og tilfældige bearer-tokens, der sendes som
  en hemmelighed. Serveren nægter at starte uden for loopback med de offentlige
  testtokens.

> [!WARNING]
> Skabelonen monterer SQLite-filen fra en Azure Files-deling. Det holder
> øvelsen til én bevægelig del, men SQLite over et netværksfilsystem er
> kun sikkert ved lav samtidighed, ifølge
> [SQLite's egen vejledning](https://www.sqlite.org/useovernet.html). Ved reel
> trafik skal den samme lagerkontrakt placeres i en administreret database.

Implementér med PowerShell 7 og Azure CLI. `az acr build` opbygger imaget i
Azure, så du behøver ikke Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Scriptet udskriver MCP-URL'en og angiver `TWO_REPLICAS_TOKEN` og
`TWO_REPLICAS_BOB_TOKEN` i din PowerShell-session uden at udskrive dem.

Hvis du vil måle to varme replikaer, skal du kun hæve minimumsantallet, mens du måler:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Hvis du vil måle en kold start, skal du vente, indtil appen er skaleret ned til nul. Nedskalering
sker efter en afkølingsperiode, så kontrollér med
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Kør derefter klienten igen. Den første anmodning omfatter opstart af replikaen.

Replikanavne hentes fra `CONTAINER_APP_REPLICA_NAME` miljøvariablen.
Lagerhandlinger og sporkorrelation kommer fra
[konsollogfiler i Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Mål de faktiske omkostninger i Azure-portalen: åbn **Cost Management** > **Cost
analysis**, angiv din ressourcegruppe som omfang, gruppér efter **Meter**, og brug
daglig granularitet. Sammenlign med dit `cost_estimate.py` output, og justér
dine antagelser. Vent en dag på, at dataene bliver tilgængelige.

Slet alle ressourcer:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Den anden kommando udskriver `false` når sletningen er fuldført.

## Bekræft

Kør testene fra `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Forventet resultat: `7 passed`. Hver test starter sit eget par replikaer, så
testsuiten tager et minut eller to. Tilføj `-s` for at få vist latenstabellen.

| Kriterium | Test |
| --- | --- |
| Kald skifter mellem to processer, og et handle fra den ene replika fungerer på den anden uden en sessionsheader | `test_calls_alternate_and_handle_works_on_both_replicas` |
| En anden principal afvises på begge replikaer, og en anmodning uden token får `401` | `test_other_principal_is_denied_on_either_replica` |
| Afslut den replika, der oprettede et handle, fortsæt arbejdet på den anden, genstart den, og læs den samme tilstand på begge; bob afvises stadig | `test_recycling_a_replica_preserves_authorized_state` |
| Et nedbrud efter commit forsøges igen med en ny JSON-RPC `id` og den samme operationsnøgle uden et dubleret element; genbrug af nøglen med andre argumenter afvises | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Ét sporings-id forbinder balanceren og begge replikaer; en ugyldig `traceparent` starter et nyt spor | `test_traceparent_correlates_spans_across_replicas` |
| Kold og varm latenstid, anmodninger pr. replika og lagerhandlinger måles, tælles på tre måder og indgår i et estimat med tydelige mærkater | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| En replika, der er bundet uden for loopback, afviser de offentlige testtokens | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Test dig selv:

- Hvorfor kan balanceren skifte over ved en forbindelsesfejl, men ikke efter at den har
  sendt anmodningen?
- Hvad ville gå galt, hvis forsøget igen brugte den samme operationsnøgle, men ændrede
  elementet?
- Hvilke tal i tabellen ville ændre sig på Azure, og hvilke ville forblive
  de samme?

## Kildens oprindelse

Specifikation (2026-07-28):

- [Tilstandsløshed](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  og [`_meta` sporingskontekst](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Abonnementer og annullering](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([udgivelse](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, og `streamable_http_app()` med
  `stateless_http=True` og `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` videregiver klientens `_meta`, herunder
  `traceparent`: `src/mcp/server/mcpserver/context.py` og
  `src/mcp/server/context.py`.
- En ny JSON-RPC `id` pr. anmodning: `src/mcp/shared/jsonrpc_dispatcher.py`.
- En `502` fra balanceren vises som `MCPError` med koden `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure på Microsoft Learn:

- [Oversigt over indgående trafik](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [sessionsaffinitet](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  og [indstillinger for indgående trafik i miljøet](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Skaleringsregler og replika-grænser](https://learn.microsoft.com/azure/container-apps/scale-app),
  [tilstandskontroller](https://learn.microsoft.com/azure/container-apps/health-probes),
  og [Azure Files-lagermonteringer](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Fakturering og gratis tilskud](https://learn.microsoft.com/azure/container-apps/billing)
  og [indbyggede miljøvariabler](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Tidsgrænser for Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  og [grænser for HTTP-udløsere](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Opret budgetter](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  og [daglig grænse for Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Priser: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), og
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Kursusforfatterne kompilerede og lintede `infra/main.bicep` (Bicep CLI 0.49.2,
uden advarsler) og fortolkede `infra/deploy.ps1` uden fejl. Ikke verificeret: en
implementering af skabelonen, opbygningen af imaget, en kørsel af implementeringsscriptet,
SQLite-låsning på Azure Files, sletning af budgetter, KQL-forespørgslerne, de faktiske omkostninger
og hvordan Container Apps eller Functions håndterer en lang `subscriptions/listen`
strøm.

## Hvad er det næste?

Gå tilbage til [lab 10, implementeringsstrategier](../README.md), eller læs
[skalering af en tilstandsløs MCP-applikation](../../../05-AdvancedTopics/mcp-scaling/README.md)
for produktionsmønstre.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->