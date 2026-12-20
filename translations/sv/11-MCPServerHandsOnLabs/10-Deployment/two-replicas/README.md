# Kör samma anrop mot två riktiga repliker

> Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Den här valfria fördjupningen bygger vidare på [labb 10, distributionsstrategier](../README.md). Du startar
två MCP-servrar som separata operativsystemsprocesser, placerar en round-robin-proxy
framför dem och ger dem ett gemensamt datalager. Sedan kraschar du en av dem med
flit och kontrollerar att anroparen inte märker något.

Tänk dig en garderob med två garderobiärer och en gemensam klädhängare. Ditt nummer finns
på klädhängaren, inte i garderobiarens minne, så vem som helst av dem kan hämta din
jacka. Garderobiären kontrollerar ändå att numret tillhör dig. Om en garderobiär
tar rast fortsätter den andra att arbeta utifrån samma klädhängare.

Avsätt 45–60 minuter för den lokala delen. Azure-delen är valfri.

## Det här får du lära dig

- Varför en server från 2026-07-28 inte behöver sessionsaffinitet och vad som ersätter den.
- Hur ett serverutfärdat handtag förblir knutet till anroparen som skapade det, på
  varje replik.
- Hur du försöker igen säkert när en replik dör efter att den har genomfört ändringen: ett nytt JSON-RPC
  `id`, samma nyckel för programåtgärden och inga duplicerade sidoeffekter.
- Hur ett W3C `traceparent` i `_meta` gör det möjligt att sammanfoga spann från olika
  repliker.
- Hur du mäter kall och varm latens, anrop per replik och datalager-
  operationer och sedan omvandlar antalen till en kostnads *uppskattning*.
- Varför en lång `subscriptions/listen` ström och serverlösa tidsgränser drar åt
  olika håll.

## Förkunskaper

- Slutför [tillståndslösa förfrågningar och explicita handtag](../../../03-GettingStarted/17-stateless-core/README.md).
  I den här labben flyttar du replikerna från en process till separata processer.
- Läs om [prenumerationer och ändringshändelser](../../../03-GettingStarted/19-subscriptions/README.md)
  för jämförelsetabellen senare i den här labben.
- CPython 3.13.17 (kursens målversion) och `mcp==2.3.0`. De dokumenterade körningarna
  nedan använde CPython 3.13.14 på Windows.
- Ingen Docker, molnkontohantering, modell-API eller några autentiseringsuppgifter behövs för den lokala delen.

## Så hänger testmiljön ihop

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

| Fil | Roll |
| --- | --- |
| `server.py` | En replik. Tillståndslös Streamable HTTP `MCPServer` med JSON-svar. Verktygen `create_basket`, `add_item`, och `view_basket`. Mappar en bearer-token till en principal, lägger till `x-replica` och `x-replica-pid` svarsrubriker och exponerar `/healthz`. |
| `balancer.py` | En liten round-robin-reverseproxy. Den låser aldrig en anropare till en replik. Om den inte kan ansluta försöker den med nästa replik. Om en replik dör efter att förfrågan har skickats returnerar den `502` med `x-upstream-error: after-send`, eftersom den inte kan veta om verktyget genomförde ändringen. |
| `fleet.py` | Startar båda replikerna och lastbalanseraren på tillfälliga loopback-portar, väntar på `/healthz` med en tidsgräns och avslutar eller startar om en replik. |
| `client.py` | Kör scenariot, registrerar vilken replik som hanterade varje förfrågan, försöker igen säkert och skriver ut mätvärdena. |
| `cost_estimate.py` | Omvandlar uppmätta antal till en kostnadsuppskattning märkt som uppskattning. |
| `test_two_replicas.py` | Sju tester som bevisar invarianten. |
| `Dockerfile`, `../infra/` | Valfri distribution till Azure Container Apps. Inte körd av kursens författare. |

Lastbalanseraren är en separat process i stället för en round-robin-lösning på klientsidan. En
loop på klientsidan skulle kunna välja repliker själv, men då skulle klienten känna till
replikerna, vilket är precis vad en riktig lastbalanserare döljer. Med en proxy
ser klienten en enda URL, precis som i Azure.

## Kör den

Från lagringsplatsens rotkatalog:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

På macOS eller Linux använder du `python3` om `python` inte finns i din sökväg.

### Förväntad utdata

Process-ID:n, portar, spårnings-ID:n och tidsmätningar skiljer sig åt vid varje körning. Replikernas
ordning kan börja med `B`. Det här är från en dokumenterad körning:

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

Varje `[A#9:502 -> B#10:200]` försöksspår listar repliken, JSON-RPC `id`och
HTTP-statusen för varje försök. Windows-slutkoden för en avslutad process är
`1`. Slutkoden `70` kommer från testkroken som kraschar en replik efter att den
har genomfört ändringen.

## Varför sessionsaffinitet inte behövs

Specifikationen gör MCP till ett tillståndslöst protokoll. I
[Tillståndslöshet](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
bör servrar **INTE** kräva att en klient återanvänder samma anslutning eller
process, och tillstånd som sträcker sig över flera förfrågningar **MÅSTE** refereras till med en explicit
identifierare som klienten skickar med varje förfrågan. Den
[transporten Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
tog bort protokollsessioner, så det finns ingen `Mcp-Session-Id` att dirigera efter.

Då återstår två uppgifter för din kod:

1. **Håll tillståndet utanför processen.** Båda replikerna öppnar samma SQLite-fil.
   Varje verktygsanrop öppnar en egen kort transaktion och skrivningar använder
   `BEGIN IMMEDIATE`, så de två processerna sammanflätar aldrig delar av en skrivning.
2. **Auktorisera varje användning av ett handtag.** `create_basket` returnerar en
   oförutsägbar `basket_id`, och datalagret registrerar vilken principal som äger
   det. `view_basket` och `add_item` slår upp varukorgen *och* ägaren. bob
   får samma `Basket unavailable` svar för någon annans varukorg som för en
   varukorg som inte finns, så felet bekräftar inte att ett handtag är
   giltigt.

Eftersom båda uppgifterna hanteras av kod och data förblir inställningen för
[sessionsaffinitet](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
i Azure Container Apps kvar på standardvärdet, `none`.

## Starta om en replik och behåll tillståndet

`fleet.kill("A")` avslutar processen för replik A. Lastbalanserarens anslutningsförsök
misslyckas, så den skickar förfrågan till B, som läser varukorgen från datalagret.
`fleet.restart("A")` startar en ny process med ett nytt process-ID och en ny
port, och lastbalanseraren får den nya adressen. Den omstartade A hanterar sedan en
varukorg som den aldrig såg skapas. Det är egenskapen som gör horisontell skalning möjlig: ingen replik
äger något.

## Försök igen utan duplicerade sidoeffekter

Det farliga felet är när en replik genomför ändringen och sedan dör innan den
svarar. Testkroken gör precis det för anropet `cheese` :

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

Två regler gör återförsöket säkert:

- **Ett nytt JSON-RPC `id` för varje försök.** Fältet `id` kopplar endast ett svar
  till dess förfrågan. Specifikationen kräver att det skiljer sig från alla förfrågningar
  som avsändaren fortfarande väntar på, och den säger inget om huruvida arbetet
  redan har utförts. SDK:t tilldelar ett nytt `id` för varje försök, så använd inte
  för att `id` upptäcka dubbletter.
- **Samma åtgärdsnyckel för samma avsikt.** `add_item` och
  `create_basket` kräv en `operation_key`. Datalagret sparar varje nyckel per
  principal, tillsammans med ett fingeravtryck av argumenten och resultatet, i samma
  transaktion som ändringen. En upprepning med samma argument returnerar det
  lagrade resultatet med `replayed: true`. En upprepning med *andra* argument
  avvisas med `Operation key already used for a different request`.

`client.py` återförsök görs endast för skrivskyddade verktyg eller anrop som innehåller en åtgärdsnyckel.
Nycklar och varukorgar upphör att gälla, så datalagret förblir begränsat i storlek.

## Samordna spår över repliker

Specifikationen reserverar `traceparent`, `tracestate`, och `baggage` nycklarna
i [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
för W3C Trace Context. `client.py` skickar ett spårnings-ID för hela `cheese`
åtgärden och ett nytt spann-ID för varje försök:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Lastbalanseraren loggar spårnings-ID:t som den vidarebefordrade, och varje replik skriver en JSON-
`tool_call` loggrad med `trace_id`, `parent_span_id`, `jsonrpc_id`, och
`operation_key`. I den förväntade utdatan loggade replik A det genomförda
försöket och replik B återspelningen, båda med spårnings-ID:t
`ba68082fee58d280957fa593d06a6a0d`. Sök efter det ID:t så får du båda spannen.
Ett felaktigt formaterat `traceparent` ignoreras, och repliken startar ett nytt spår.

Den här labben skriver loggrader i stället för att exportera OpenTelemetry-spann, så du
kan läsa dem utan en collector. Fältnamnen stämmer överens med det som en
exportör skulle skicka.

## Mät latens, anrop och datalageroperationer

Latens-tabellen har en rad per replik *process*, så en omstartad replik
får en ny rad:

- **Starttid i ms**: från att processen startas till att den är frisk `/healthz`.
- **Kall ms**: det första MCP-anropet som processen hanterade.
- **Varm p50 i ms**: medianen för de återstående anropen.
- **Förfrågningar** och **datalageroperationer**: som räknats av klienten, av varje repliks
  rutt `/stats` och av loggraderna. Testerna kontrollerar att
  de tre stämmer överens.

Det här är loopback-mätningar på en och samma dator. De visar var tiden går åt,
till exempel vid tolkstart, men de motsvarar inte latens i molnet. Testerna kontrollerar
invarianter, inte tidsgränser: båda replikerna hanterade anrop och tillståndet bevarades.

## Uppskatta kostnaden utifrån det du mätte

`cost_estimate.py` är en **uppskattning**, som är märkt som teknisk praxis. Den
är inte en faktura, en prislista eller ett protokollkrav:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Kursen innehåller inga priser, eftersom de ändras och beror på region och
valuta. Kopiera `prices.example.json` till `prices.json`, fyll i enhets
priserna från de länkade Azure-prissidorna och kör:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Uppskattningen använder vCPU- och minnesstorlekar som motsvarar `infra/main.bicep`. Den
drar inte av den månatliga kostnadsfria kvoten, eftersom den kvoten delas av alla
appar i din prenumeration. Linjär skalning överskattar beräkningskostnaden för en belastad app och
underskattar den när `minReplicas` behåller inaktiva repliker igång, så jämför uppskattningen
med verkliga siffror om du distribuerar appen.

## Långlivade strömmar kontra värdplattformens gränser

Korta verktygsanrop passar nästan alla värdplattformar. En `subscriptions/listen` ström är
annorlunda: det är en enda förfrågan vars svar förblir öppet.

| Fråga | `subscriptions/listen` (protokoll) | Azure Container Apps | Azure Functions, HTTP-utlösare |
| --- | --- | --- | --- |
| Hur länge kan en enskild förfrågan pågå? | Ingen protokollgräns. Strömmen förblir öppen tills klienten avbryter, servern avslutar den eller transporten stängs. | Ingressens [tidsgräns för förfrågningar är 240 sekunder](https://learn.microsoft.com/azure/container-apps/ingress-overview). Premium-ingress, som körs på en fakturerad, dedikerad arbetsbelastningsprofil, har en [tidsgräns på 4–30 minuter för inaktiva förfrågningar](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (standardvärde: 4). | En HTTP-utlöst funktion måste svara inom [230 sekunder](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) på alla planer. Därefter får anroparen `502` medan funktionen fortsätter att köras. |
| Separat körningsgräns | Ingen. | Ingen per förfrågan utöver ingressen. Repliker körs tills de skalas in. | Tidsgräns för funktioner: Consumption, 5 minuter som standard och högst 10. Flex Consumption, Premium och Dedicated: 30 minuter som standard. |
| Vad händer när strömmen avslutas oväntat? | Transporten [stängs utan ett slutresultat](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Klienten kan återansluta, måste skicka `subscriptions/listen` igen och bör hämta aktuellt tillstånd, eftersom missade aviseringar inte spelas upp igen. | Samma protokollregler. En nedskalning eller en ny revision kan också avsluta öppna strömmar. | Samma protokollregler, men det inträffar mycket oftare. |
| Lämplighet för den här labben | Används inte. Verktygen i den här labben är korta anrop. | Passar bra för korta anrop. Långa strömmar kräver en klient som återansluter och hämtar data på nytt. | Korta anrop passar. En långlivad lyssningsström ryms inte inom HTTP-gränsen. |

Värdplattformens gränser är plattformsfakta. Huruvida täta återanslutningar är acceptabla är
teknisk praxis, inte ett protokollkrav. Huruvida gränsen på 240 sekunder för
Container Apps avbryter en ström som fortsätter att skicka händelser har inte verifierats
här. Testa i din egen distribution innan du förlitar dig på det.

## Valfritt: distribuera till Azure Container Apps med en begränsad budget

> [!IMPORTANT]
> **DISTRIBUTIONEN ÄR INTE VERIFIERAD.** Kursens författare kompilerade och lintade
> `infra/main.bicep` med Bicep CLI 0.49.2, men byggde inte avbildningen eller
> distribuera den. Stegen skapar fakturerbara resurser: ett Basic
> containerregister, ett lagringskonto, en Log Analytics-arbetsyta och en
> containerapp. En budget skickar aviseringar men stoppar inte utgifterna, och kostnads
> data kan släpa efter med 8–24 timmar. Ta bort allt när du är klar.

`infra/main.bicep` håller distributionen liten:

- `minReplicas: 0` som standard, så appen [skalar ned till noll](https://learn.microsoft.com/azure/container-apps/scale-app)
  och inte medför några användningsavgifter när den är inaktiv.
- `maxReplicas: 2`, det högsta som mallen tillåter.
- Sessionsaffinitet `none`, enlägesläge för revisioner och 0,25 vCPU med 0,5 GiB per
  replik.
- En daglig gräns för inmatning i Log Analytics och 30 dagars lagring.
- En månadsbudget med aviseringar vid 50 % och 90 % av den faktiska kostnaden samt vid 100 % av
  den prognostiserade kostnaden.
- Avbildningen hämtas med en hanterad identitet, och slumpmässiga bearer-token skickas som
  en hemlighet. Servern vägrar att starta utanför loopback med de offentliga testfixtur-
  tokenen.

> [!WARNING]
> Mallen monterar SQLite-filen från en Azure Files-resurs. Det begränsar
> den här övningen till en enda rörlig del, men SQLite över ett nätverksfilsystem är
> bara säkert vid låg samtidighet, enligt
> [SQLite:s egna riktlinjer](https://www.sqlite.org/useovernet.html). För verklig
> trafik placerar du samma lagringskontrakt i en hanterad databas.

Distribuera med PowerShell 7 och Azure CLI. `az acr build` bygger avbildningen i
Azure, så du behöver inte Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Skriptet skriver ut MCP-URL:en och anger `TWO_REPLICAS_TOKEN` och
`TWO_REPLICAS_BOB_TOKEN` i din PowerShell-session utan att skriva ut dem.

Om du vill mäta två varma repliker höjer du miniminivån bara medan du mäter:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Om du vill mäta en kallstart väntar du tills appen har skalats ned till noll. Nedskalning
sker efter en nedkylningsperiod, så kontrollera med
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Kör sedan klienten igen. Den första begäran omfattar replikstarten.

Repliknamnen hämtas från `CONTAINER_APP_REPLICA_NAME` miljövariabeln.
Lagringsåtgärder och spårkorrelation hämtas från
[konsolloggar i Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Mät den faktiska kostnaden i Azure-portalen: öppna **Kostnadshantering** > **Kostnads
analys**, ange resursgruppen som omfång, gruppera efter **Mätare**, och använd
daglig granularitet. Jämför med resultatet från `cost_estimate.py` och justera
dina antaganden. Räkna med en dag innan data blir tillgängliga.

Ta bort allt:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Det andra kommandot skriver ut `false` när borttagningen är klar.

## Verifiera

Kör testerna från `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Förväntat resultat: `7 passed`. Varje test startar ett eget par repliker, så
testsviten tar en minut eller två. Lägg till `-s` om du vill se latenssammanställningen.

| Kriterium | Test |
| --- | --- |
| Anropen växlar mellan två processer, och ett handtag från en replik fungerar på den andra utan någon sessionsrubrik | `test_calls_alternate_and_handle_works_on_both_replicas` |
| En annan huvudidentitet nekas åtkomst på båda replikerna, och en begäran utan token får `401` | `test_other_principal_is_denied_on_either_replica` |
| Avsluta repliken som skapade ett handtag, fortsätt arbeta på den andra, starta om den och läs samma tillstånd på båda; bob nekas fortfarande åtkomst | `test_recycling_a_replica_preserves_authorized_state` |
| En krasch efter incheckning gör att begäran skickas om med en ny JSON-RPC `id` och samma åtgärdsnyckel, utan dubblettobjekt; om nyckeln återanvänds med andra argument nekas begäran | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Ett spår-ID kopplar samman lastbalanseraren och båda replikerna; en felaktig `traceparent` startar ett nytt spår | `test_traceparent_correlates_spans_across_replicas` |
| Kall och varm latens, begäranden per replik och lagringsåtgärder mäts, räknas på tre sätt och används i en märkt uppskattning | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| En replik som är bunden utanför loopback avvisar de offentliga testfixtur-tokenen | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Testa dig själv:

- Varför kan lastbalanseraren växla till en annan instans vid ett anslutningsfel, men inte efter att den har
  skickat begäran?
- Vad skulle gå fel om omförsöket återanvände åtgärdsnyckeln men ändrade
  objektet?
- Vilka värden i tabellen skulle ändras i Azure, och vilka skulle förbli
  desamma?

## Källor och ursprung

Specifikation (2026-07-28):

- [Tillståndslöshet](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  och [`_meta` spårkontext](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Transport med strömmande HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Prenumerationer och avbrytning](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([version](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, och `streamable_http_app()` med
  `stateless_http=True` och `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` förmedlar klientens `_meta`, inklusive
  `traceparent`: `src/mcp/server/mcpserver/context.py` och
  `src/mcp/server/context.py`.
- En ny JSON-RPC `id` per begäran: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Ett `502` från lastbalanseraren visas som `MCPError` med koden `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, i Microsoft Learn:

- [Översikt över inkommande trafik](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [sessionsaffinitet](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  och [inställningar för inkommande trafik i miljön](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Skalningsregler och replikgränser](https://learn.microsoft.com/azure/container-apps/scale-app),
  [hälsokontroller](https://learn.microsoft.com/azure/container-apps/health-probes),
  och [Azure Files-lagringsmonteringar](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Fakturering och kostnadsfria krediter](https://learn.microsoft.com/azure/container-apps/billing)
  och [inbyggda miljövariabler](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Tidsgränser för Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  och [gränser för HTTP-utlösare](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Skapa budgetar](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  och [daglig gräns för Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Priser: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), och
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Kursens författare kompilerade och lintade `infra/main.bicep` (Bicep CLI 0.49.2,
utan varningar) och parsade `infra/deploy.ps1` utan fel. Inte verifierat: en
distribution av mallen, avbildningsbygget, körning av distributionsskriptet,
SQLite-låsning på Azure Files, borttagning av budgetar, KQL-frågorna, faktiska kostnader
och hur Container Apps eller Functions hanterar en lång `subscriptions/listen`
ström.

## Nästa steg

Gå tillbaka till [labb 10, distributionsstrategier](../README.md), eller läs
[skala en tillståndslös MCP-applikation](../../../05-AdvancedTopics/mcp-scaling/README.md)
för produktionsmönster.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->