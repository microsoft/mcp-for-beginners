# Kjør samme kall mot to ekte replikaer

> Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette valgfaget bygger videre på [lab 10, utrullingsstrategier](../README.md). Du starter
to MCP-servere som separate operativsystemprosesser, setter en round-robin-proxy
foran dem og gir dem ett delt lager. Deretter krasjer du én av dem med
vilje og kontrollerer at kalleren din ikke merker det.

Tenk på en garderobe med to betjenter og ett stativ. Billettnummeret ditt ligger
på stativet, ikke i minnet til en betjent, så begge betjentene kan hente
jakken din. Betjenten sjekker likevel at billetten er din. Hvis én betjent
tar pause, fortsetter den andre å jobbe fra det samme stativet.

Sett av 45–60 minutter til den lokale delen. Azure-delen er valgfri.

## Dette lærer du

- Hvorfor en server fra 2026-07-28 ikke trenger sesjonsaffinitet, og hva som erstatter den.
- Hvordan et serverutstedt håndtak forblir knyttet til kalleren som opprettet det, på
  hver replika.
- Hvordan du trygt prøver på nytt når en replika dør etter at den har fullført commit: en ny JSON-RPC
  `id`, den samme operasjonsnøkkelen for applikasjonen og ingen dupliserte bivirkninger.
- Hvordan en W3C `traceparent` i `_meta` lar deg slå sammen spans fra ulike
  replikaer.
- Hvordan du måler kald og varm ventetid, kall per replika og lager-
  operasjoner, og deretter gjør tellingene om til et kostnads- *estimat*.
- Hvorfor en lang `subscriptions/listen` strøm og serverløse tidsgrenser trekker i
  ulike retninger.

## Forutsetninger

- Fullfør [tilstandsløse forespørsler og eksplisitte håndtak](../../../03-GettingStarted/17-stateless-core/README.md).
  Denne laben flytter replikaene fra å kjøre i samme prosess til separate prosesser.
- Les om [abonnementer og endringshendelser](../../../03-GettingStarted/19-subscriptions/README.md)
  for sammenligningstabellen senere i denne laben.
- CPython 3.13.17 (kursmålet) og `mcp==2.3.0`. De registrerte kjøringene
  nedenfor brukte CPython 3.13.14 på Windows.
- Ingen Docker, skykonto, modell-API eller påloggingsinformasjon trengs for den lokale delen.

## Slik henger testoppsettet sammen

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
| `server.py` | Én replika. Tilstandsløs Streamable HTTP `MCPServer` med JSON-svar. Verktøy `create_basket`, `add_item`, og `view_basket`. Tilordner et bearer-token til en principal, legger til `x-replica` og `x-replica-pid` svarheadere og eksponerer `/healthz`. |
| `balancer.py` | En liten round-robin-reversproxy. Den låser aldri en kallende part til én replika. Hvis den ikke får koblet til, prøver den neste replika. Hvis en replika dør etter at forespørselen er sendt, returnerer den `502` med `x-upstream-error: after-send`, fordi den ikke kan vite om verktøyet fullførte commit. |
| `fleet.py` | Starter begge replikaene og lastbalansereren på midlertidige loopback-porter, venter på `/healthz` med en tidsfrist og avslutter eller starter en replika på nytt. |
| `client.py` | Kjører scenarioet, registrerer hvilken replika som håndterte hver forespørsel, prøver trygt på nytt og skriver ut målingene. |
| `cost_estimate.py` | Gjør målte tellinger om til et merket kostnadsestimat. |
| `test_two_replicas.py` | Sju tester som beviser invariantene. |
| `Dockerfile`, `../infra/` | Valgfri utrulling til Azure Container Apps. Ikke kjørt av kursforfatterne. |

Lastbalansereren er en separat prosess i stedet for en round robin på klientsiden. En
løkke på klientsiden kunne valgt replikaer selv, men da ville klienten din kjent
til replikaene, som er nettopp det en ekte lastbalanserer skjuler. Med en proxy
ser klienten én URL, slik den ville gjort i Azure.

## Kjør det

Fra rotmappen i repositoriet:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

På macOS eller Linux bruker du `python3` hvis `python` ikke finnes i søkebanen din.

### Forventet utdata

Prosess-ID-er, porter, sporings-ID-er og tidsmålinger varierer fra kjøring til kjøring. Rekkefølgen på replikaene
kan starte med `B`. Dette er fra en registrert kjøring:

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

Hvert `[A#9:502 -> B#10:200]` spor viser replikaen, JSON-RPC `id`og
HTTP-statusen for hvert forsøk. Windows-avslutningskoden for en drept prosess er
`1`. Avslutningskoden `70` kommer fra testkroken som krasjer en replika etter at den
har fullført commit.

## Hvorfor sesjonsaffinitet ikke er nødvendig

Spesifikasjonen gjør MCP til en tilstandsløs protokoll. I
[Tilstandsløshet](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
servere **BØR IKKE** kreve at en klient bruker den samme tilkoblingen eller
prosessen, og tilstand som går på tvers av forespørsler **MÅ** refereres til med en eksplisitt
identifikator som klienten sender med hver forespørsel. Den
[Streamable HTTP-transporten](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
fjernet øktinformasjon på protokollnivå, så det finnes ingen `Mcp-Session-Id` å rute etter.

Dermed gjenstår to oppgaver for koden din:

1. **Oppbevar tilstanden utenfor prosessen.** Begge replikaene åpner den samme SQLite-filen.
   Hvert verktøykall åpner sin egen korte transaksjon, og skrivinger bruker
   `BEGIN IMMEDIATE`, slik at de to prosessene aldri fletter sammen deler av en skriving.
2. **Autoriser hver bruk av et håndtak.** `create_basket` returnerer en
   uforutsigbar `basket_id`, og lageret registrerer hvilken principal som eier
   det. `view_basket` og `add_item` slå opp handlekurven *og* eieren. bob
   får det samme `Basket unavailable` svaret for noen andres handlekurv som for en
   handlekurv som ikke finnes, så feilen bekrefter ikke at et håndtak er
   ekte.

Fordi begge oppgavene håndteres av kode og data, står innstillingen for
[sesjonsaffinitet](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
i Azure Container Apps fortsatt på standardverdien sin, `none`.

## Start en replika på nytt, og behold tilstanden

`fleet.kill("A")` avslutter prosessen til replika A. Lastbalansererens tilkoblingsforsøk
mislykkes, så den sender forespørselen til B, som leser handlekurven fra lageret.
`fleet.restart("A")` starter en ny prosess med en ny prosess-ID og en ny
port, og lastbalansereren får beskjed om den nye adressen. Den omstartede A håndterer deretter en
handlekurv den aldri så bli opprettet. Det er egenskapen ved skalering ut: Ingen replika
eier noe.

## Prøv på nytt uten å duplisere bivirkninger

Den farlige feilen er at en replika fullfører commit og deretter dør før den
svarer. Testkroken gjør nettopp dette for `cheese` kallet:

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

To regler gjør forsøket på nytt trygt:

- **En ny JSON-RPC `id` for hvert forsøk.** Den `id` kobler bare et svar
  til forespørselen sin. Spesifikasjonen krever at den skiller seg fra alle forespørsler
  avsenderen fortsatt venter på, og sier ingenting om hvorvidt arbeidet
  allerede er utført. SDK-et oppretter en ny `id` for hvert forsøk, så ikke
  bruk `id` til å oppdage duplikater.
- **Samme operasjonsnøkkel for samme hensikt.** `add_item` og
  `create_basket` kreve en `operation_key`. Lageret lagrer hver nøkkel per
  principal, med et fingeravtrykk av argumentene og resultatet, i samme
  transaksjon som endringen. En gjentakelse med de samme argumentene returnerer
  det lagrede resultatet med `replayed: true`. En gjentakelse med *andre* argumenter blir
  avvist med `Operation key already used for a different request`.

`client.py` prøver bare på nytt skrivebeskyttede verktøy eller kall som har en operasjonsnøkkel.
Nøkler og handlekurver utløper, slik at lageret holder seg av begrenset størrelse.

## Korreler spor på tvers av replikaer

Spesifikasjonen reserverer `traceparent`, `tracestate`og `baggage` nøklene
i [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
for W3C Trace Context. `client.py` sender én sporings-ID for hele `cheese`
operasjonen og en ny span-ID for hvert forsøk:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Lastbalansereren logger sporings-ID-en den videresendte, og hver replika skriver en JSON-
`tool_call` logglinje med `trace_id`, `parent_span_id`, `jsonrpc_id`og
`operation_key`. I forventet utdata logget replika A forsøket som fullførte commit,
og replika B logget avspillingen, begge under sporingen
`ba68082fee58d280957fa593d06a6a0d`. Søk etter denne ID-en for å finne begge spanene.
En feilformet `traceparent` ignoreres, og replikaen starter et nytt spor.

Denne laben skriver logglinjer i stedet for å eksportere OpenTelemetry-spans, slik at du
kan lese dem uten en collector. Feltnavnene samsvarer med det en
eksportør ville sendt.

## Mål ventetid, kall og lageroperasjoner

Ventetidstabellen har én rad per replika *prosess*, slik at en omstartet replika
får en ny rad:

- **Oppstart ms**: fra prosessen startes til den er frisk `/healthz`.
- **Kald ms**: den første MCP-forespørselen prosessen håndterte.
- **Varm p50 ms**: medianen av resten.
- **Forespørsler** og **lageroperasjoner**: talt av klienten, av hver replika-
  rute og av logglinjene. Testene kontrollerer at de `/stats` tre
  tallene stemmer overens.

Dette er loopback-målinger på én maskin. De viser hvor tiden går,
for eksempel til oppstart av tolken, men er ikke skytjenesteforsinkelse. Testene kontrollerer
invarianter, ikke terskler for tidsmålinger: Begge replikaene håndterte forespørsler, og tilstanden overlevde.

## Beregn kostnader ut fra det du målte

`cost_estimate.py` er et **estimat**, merket som teknisk praksis. Det
er ikke en faktura, en prisliste eller et protokollkrav:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Kurset inkluderer ikke priser, fordi de endres og avhenger av region og
valuta. Kopier `prices.example.json` til `prices.json`, fyll inn enhets-
prisene fra de lenkede Azure-prissidene, og kjør:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Estimatet bruker vCPU- og minnestørrelser som samsvarer med `infra/main.bicep`. Det
trekker ikke fra den månedlige gratiskvoten, fordi den deles av alle
appene i abonnementet ditt. Lineær skalering overvurderer beregningsressursene for en travel app og
undervurderer dem når `minReplicas` holder inaktive replikaer i gang, så sammenlign estimatet
med faktiske tall hvis du distribuerer.

## Langvarige strømmer kontra vertsgrenser

Korte verktøykall passer på nesten alle verter. En `subscriptions/listen` strøm er
annerledes: Det er én forespørsel der svaret forblir åpent.

| Spørsmål | `subscriptions/listen` (protokoll) | Azure Container Apps | Azure Functions, HTTP-utløser |
| --- | --- | --- | --- |
| Hvor lenge kan én forespørsel vare? | Ingen maksimal varighet fastsatt av protokollen. Strømmen forblir åpen til klienten avbryter, serveren avslutter den eller transporten lukkes. | Ingress- [tidsavbruddet for forespørsler er 240 sekunder](https://learn.microsoft.com/azure/container-apps/ingress-overview). Premium-ingress, som kjører på en fakturert, dedikert arbeidsbelastningsprofil, gir et [tidsavbrudd for inaktive forespørsler på 4–30 minutter](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (standardverdien er 4). | En HTTP-utløst funksjon må svare innen [230 sekunder](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) på alle planer. Etter dette får kalleren `502` mens funksjonen fortsetter å kjøre. |
| Separat grense for kjøring | Ingen. | Ingen per forespørsel utover ingress. Replikaer kjører til de skaleres inn. | Tidsavbrudd for funksjoner: Consumption har 5 minutter som standard og 10 minutter som maksimum. Flex Consumption, Premium og Dedicated: 30 minutter som standard. |
| Hva skjer når strømmen avsluttes uventet? | Transporten [lukkes uten et fullføringsresultat](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Klienten kan koble til på nytt, må sende `subscriptions/listen` igjen og bør hente gjeldende tilstand, fordi varsler som ikke ble mottatt, ikke spilles av på nytt. | Samme protokollregler. En nedskalering eller en ny revisjon kan også avslutte åpne strømmer. | Samme protokollregler, men dette skjer langt oftere. |
| Egnethet for denne laben | Brukes ikke. Verktøyene i denne laben er korte kall. | Godt egnet for korte kall. Lange strømmer krever en klient som kobler til på nytt og henter tilstanden igjen. | Korte kall passer. En langvarig lytte-strøm passer ikke innenfor HTTP-grensen. |

Vertsgrenser er fakta om plattformen. Om det er akseptabelt med hyppige nye tilkoblinger, er
teknisk praksis, ikke et protokollkrav. Om grensen på 240 sekunder for
Container Apps avbryter en strøm som fortsetter å sende hendelser, er ikke bekreftet
her. Test dette i din egen utrulling før du baserer deg på det.

## Valgfritt: Distribuer til Azure Container Apps på et begrenset budsjett

> [!IMPORTANT]
> **UBEKREFTET utrulling.** Kursforfatterne kompilerte og lintet
> `infra/main.bicep` med Bicep CLI 0.49.2, men bygde ikke avbildningen eller
> distribuer det. Trinnene oppretter fakturerbare ressurser: et Basic
> containerregister, en lagringskonto, et Log Analytics-arbeidsområde og en
> containerapp. Et budsjett sender varsler, men stopper ikke utgiftene, og kostnadsdata
> kan være forsinket med 8–24 timer. Fjern alle ressursene når du er ferdig.

`infra/main.bicep` holder utrullingen liten:

- `minReplicas: 0` som standard, slik at appen [skaleres ned til null](https://learn.microsoft.com/azure/container-apps/scale-app)
  og ikke påløper bruksavgifter når den er inaktiv.
- `maxReplicas: 2`, det høyeste malen tillater.
- Øktfesting `none`, enkeltversjonsmodus og 0,25 vCPU med 0,5 GiB per
  replika.
- En daglig grense for inntak i Log Analytics og 30 dagers oppbevaring.
- Et månedlig budsjett med varsler ved 50 % og 90 % av faktiske kostnader og ved 100 % av
  prognostiserte kostnader.
- Avbildningen hentes med en administrert identitet, og tilfeldige bearer-tokener sendes som
  en hemmelighet. Serveren nekter å starte utenfor loopback med de offentlige test
  tokenene.

> [!WARNING]
> Malen monterer SQLite-filen fra en Azure Files-fildeling. Det begrenser
> denne øvelsen til én bevegelig del, men SQLite over et nettverksfilsystem er
> bare trygt ved lav samtidighet, ifølge
> [veiledningen fra SQLite selv](https://www.sqlite.org/useovernet.html). For reell
> trafikk bør du legge den samme lagringskontrakten i en administrert database.

Distribuer med PowerShell 7 og Azure CLI. `az acr build` bygger avbildningen i
Azure, så du trenger ikke Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Skriptet skriver ut MCP-URL-en og setter `TWO_REPLICAS_TOKEN` og
`TWO_REPLICAS_BOB_TOKEN` i PowerShell-økten uten å skrive dem ut.

Hvis du vil måle to oppvarmede replikaer, øker du minimumsantallet bare mens du måler:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Hvis du vil måle en kaldstart, venter du til appen er skalert ned til null. Nedskalering
skjer etter en nedkjølingsperiode, så sjekk med
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Kjør deretter klienten på nytt. Den første forespørselen inkluderer oppstart av replikaen.

Replikanavnene kommer fra miljøvariabelen `CONTAINER_APP_REPLICA_NAME` .
Lagringsoperasjoner og sporkorrelasjon kommer fra
[konsolllogger i Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Mål de faktiske kostnadene i Azure-portalen: åpne **Kostnadsstyring** > **Kostnads
analyse**, angi ressursgruppen som omfang, grupper etter **måler**, og bruk
daglig granularitet. Sammenlign med utdataene fra `cost_estimate.py` og juster
antakelsene dine. Beregn en dag før dataene blir tilgjengelige.

Fjern alle ressursene:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Den andre kommandoen skriver ut `false` når slettingen er fullført.

## Bekreft

Kjør testene fra `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Forventet resultat: `7 passed`. Hver test starter sitt eget par replikaer, så
testpakken tar et minutt eller to. Legg til `-s` for å se latenstabellen.

| Kriterium | Test |
| --- | --- |
| Kallene veksler mellom to prosesser, og et håndtak fra én replika fungerer på den andre uten en økthode | `test_calls_alternate_and_handle_works_on_both_replicas` |
| En annen identitet nektes tilgang på begge replikaene, og en forespørsel uten token får `401` | `test_other_principal_is_denied_on_either_replica` |
| Avslutt replikaen som opprettet et håndtak, fortsett arbeidet på den andre, start den på nytt, og les den samme tilstanden på begge; bob nektes fortsatt tilgang | `test_recycling_a_replica_preserves_authorized_state` |
| Et krasj etter en commit forsøkes på nytt med en ny JSON-RPC `id` og den samme operasjonsnøkkelen, uten duplikate elementer; gjenbruk av nøkkelen med andre argumenter avvises | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Én sporings-ID knytter sammen lastbalansereren og begge replikaene; en ugyldig `traceparent` starter et nytt spor | `test_traceparent_correlates_spans_across_replicas` |
| Kald og varm latenstid, forespørsler per replika og lagringsoperasjoner måles, telles på tre måter og brukes i et merket estimat | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| En replika som er bundet utenfor loopback, avviser de offentlige testtokenene | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Test deg selv:

- Hvorfor kan lastbalansereren gå over til en annen replika ved en tilkoblingsfeil, men ikke etter at den har
  sendt forespørselen?
- Hva ville gått galt hvis forsøket på nytt brukte samme operasjonsnøkkel, men endret
  elementet?
- Hvilke tall i tabellen ville endret seg på Azure, og hvilke ville forblitt
  de samme?

## Kildegrunnlag

Spesifikasjon (2026-07-28):

- [Tilstandsløshet](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  og [`_meta` sporkontekst](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Abonnementer og avbryting](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([utgivelse](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, og `streamable_http_app()` med
  `stateless_http=True` og `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` inneholder klientens `_meta`, inkludert
  `traceparent`: `src/mcp/server/mcpserver/context.py` og
  `src/mcp/server/context.py`.
- En ny JSON-RPC `id` per forespørsel: `src/mcp/shared/jsonrpc_dispatcher.py`.
- En `502` fra lastbalansereren vises som `MCPError` med kode `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure-dokumentasjon på Microsoft Learn:

- [Oversikt over inngående trafikk](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [øktfesting](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  og [innstillinger for inngående trafikk i miljøet](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Skaleringsregler og replikaantallsgrenser](https://learn.microsoft.com/azure/container-apps/scale-app),
  [helsesonder](https://learn.microsoft.com/azure/container-apps/health-probes),
  og [montering av Azure Files-lagring](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Fakturering og gratis kvote](https://learn.microsoft.com/azure/container-apps/billing)
  og [innebygde miljøvariabler](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Tidsavbrudd i Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  og [grenser for HTTP-utløsere](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Opprett budsjetter](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  og [daglig grense for Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Priser: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), og
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Kursforfatterne kompilerte og lintet `infra/main.bicep` (Bicep CLI 0.49.2,
uten advarsler) og analyserte `infra/deploy.ps1` uten feil. Ikke verifisert: en
utrulling av malen, bygging av avbildningen, kjøring av utrullingsskriptet,
SQLite-låsing på Azure Files, sletting av budsjett, KQL-spørringene, faktiske kostnader
og hvordan Container Apps eller Functions håndterer en lang `subscriptions/listen`
strøm.

## Hva nå

Gå tilbake til [lab 10, utrullingsstrategier](../README.md), eller les
[skaler en tilstandsløs MCP-applikasjon](../../../05-AdvancedTopics/mcp-scaling/README.md)
for produksjonsmønstre.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->