# Zaženite isti klic v dveh dejanskih replikah

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta izbirna lekcija nadgrajuje [laboratorijsko vajo 10, strategije uvajanja](../README.md). Začeli boste z
dvema strežnikoma MCP kot ločenima procesoma operacijskega sistema, prednju postavili
round-robin posredniški strežnik in jima dodelili skupno shrambo. Nato enega od njiju
namerno pokvarite in preverite, ali klicatelj to opazi.

Predstavljajte si garderobo z dvema uslužbencema in enim stojalom. Številka vašega listka je
na stojalu, ne v spominu uslužbenca, zato lahko vaš plašč prevzame katerikoli od njiju.
Uslužbenec vseeno preveri, ali je listek vaš. Če gre eden od uslužbencev
na odmor, drugi nadaljuje z delom pri istem stojalu.

Za lokalni del si vzemite 45–60 minut. Del z Azure je neobvezen.

## Kaj se boste naučili

- Zakaj strežnik po specifikaciji 2026-07-28 ne potrebuje lepljivosti seje in kaj jo nadomešča.
- Kako ročica, ki jo izda strežnik, ostane vezana na klicatelja, ki jo je ustvaril,
  na vsaki repliki.
- Kako varno ponoviti zahtevo, če replika odpove po potrditvi: nov JSON-RPC
  `id`, isti ključ operacije aplikacije in brez podvojenega stranskega učinka.
- Kako glava W3C `traceparent` v `_meta` omogoča povezovanje razponov iz različnih
  replik.
- Kako izmeriti zakasnitev pri hladnem in toplem zagonu, število klicev na repliko in operacije shrambe,
  nato pa števce pretvoriti v oceno *stroškov*.
- Zakaj dolgotrajni `subscriptions/listen` tok in omejitve časa izvajanja brezstrežniških storitev vlečejo v
  različne smeri.

## Predpogoji

- Dokončajte lekcijo [zahteve brez stanja in eksplicitne ročice](../../../03-GettingStarted/17-stateless-core/README.md).
  V tej laboratorijski vaji boste replike iz procesa preselili v dejanske procese.
- Preberite lekcijo [naročnine in dogodki sprememb](../../../03-GettingStarted/19-subscriptions/README.md)
  za primerjalno tabelo pozneje v tej laboratorijski vaji.
- CPython 3.13.17 (različica, ki jo uporablja tečaj) in `mcp==2.3.0`. Zabeleženi preizkusi
  so bili spodaj izvedeni s CPython 3.13.14 v sistemu Windows.
- Za lokalni del ne potrebujete Dockerja, računa v oblaku, API-ja modela ali poverilnic.

## Kako so povezani sestavni deli preizkusnega okolja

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

| Datoteka | Vloga |
| --- | --- |
| `server.py` | Ena replika. Streamable HTTP brez stanja `MCPServer` z odgovori JSON. Orodja `create_basket`, `add_item`, in `view_basket`. Preslika žeton bearer v identiteto uporabnika, doda `x-replica` in `x-replica-pid` glave odgovora ter razkriva `/healthz`. |
| `balancer.py` | Majhen povratni posredniški strežnik round-robin. Klicatelja nikoli ne pripne na določeno repliko. Če se ne more povezati, poskusi naslednjo repliko. Če replika odpove po pošiljanju zahteve, vrne `502` z `x-upstream-error: after-send`, ker ne more vedeti, ali je bilo orodje uspešno izvedeno. |
| `fleet.py` | Zažene obe repliki in izravnalnik obremenitve na začasnih vratih loopback, počaka na `/healthz` z rokom ter ustavi ali znova zažene repliko. |
| `client.py` | Izvede scenarij, zabeleži, katera replika je obdelala posamezno zahtevo, varno ponovi zahteve in izpiše meritve. |
| `cost_estimate.py` | Iz izmerjenih števcev pripravi označeno oceno stroškov. |
| `test_two_replicas.py` | Sedem preizkusov, ki potrjujejo nespremenljivosti. |
| `Dockerfile`, `../infra/` | Neobvezna uvedba v Azure Container Apps. Avtorji tečaja je niso izvedli. |

Izravnalnik obremenitve je ločen proces, ne round-robin v odjemalcu. Zanka na strani
odjemalca bi lahko sama izbirala replike, vendar bi potem vaš odjemalec vedel
za replike, kar je ravno tisto, kar pravi izravnalnik obremenitve skrije. S posredniškim strežnikom
odjemalec vidi en sam URL, tako kot bi ga v Azure.

## Zaženite

V korenski mapi repozitorija:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

V sistemu macOS ali Linux uporabite `python3` če `python` ni v vaši poti PATH.

### Pričakovani izpis

ID-ji procesov, vrata, ID-ji sledi in časi se pri vsakem zagonu razlikujejo. Vrstni red replik
se lahko začne z `B`. To je izpis zabeleženega zagona:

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

Vsaka `[A#9:502 -> B#10:200]` sled navaja repliko, JSON-RPC `id`in
stanje HTTP za vsak poskus. Izhodna koda sistema Windows za ustavljen proces je
`1`. Izhodna koda `70` je določena s preizkusnim kavlom, ki sesuje repliko, potem ko ta
potrdi spremembo.

## Zakaj lepljivost seje ni potrebna

Specifikacija določa MCP kot protokol brez stanja. V razdelku
[Brezstanjskost](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
strežniki **NE SMEJO** zahtevati, da odjemalec znova uporabi isto povezavo ali
proces, stanje, ki sega čez več zahtev, pa **MORA** biti navedeno z izrecnim
identifikatorjem, ki ga odjemalec pošlje pri vsaki zahtevi. Prenos
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
je odstranil seje na ravni protokola, zato ni `Mcp-Session-Id` po katerem bi bilo mogoče usmerjati.

Vaša koda mora zato opraviti dve nalogi:

1. **Stanje hranite zunaj procesa.** Obe repliki odpreta isto datoteko SQLite.
   Vsak klic orodja odpre svojo kratko transakcijo, pri zapisovanju pa se uporablja
   `BEGIN IMMEDIATE`, zato se zapisi obeh procesov nikoli ne prepletajo delno.
2. **Ob vsaki uporabi ročice preverite pooblastila.** `create_basket` vrne
   nepredvidljivo `basket_id`, shramba pa zabeleži uporabnika, ki ji je lastnik
   . `view_basket` in `add_item` poiščeta košarico *in* lastnika. Uporabnik bob
   dobi enak `Basket unavailable` odgovor za tujo košarico kot za košarico, ki ne obstaja, zato napaka ne potrjuje, da je ročica
   dejanska.
   Ročica torej ni razkrita.

Ker sta obe nalogi zagotovljeni s kodo in podatki, je nastavitev Azure Container Apps za
[lepljivost seje](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
lahko privzeta: `none`.

## Znova zaženite repliko, stanje pa ohranite

`fleet.kill("A")` zaključi proces replike A. Poskus povezave izravnalnika obremenitve
spodleti, zato zahtevo pošlje repliki B, ki prebere košarico iz shrambe.
`fleet.restart("A")` zažene nov proces z novim ID-jem procesa in novimi
vrati, izravnalnik obremenitve pa dobi novi naslov. Znova zagnana replika A nato streže
košarico, za katero ni nikoli videla, da je bila ustvarjena. To je lastnost vodoravnega povečevanja: nobena replika
ni lastnica česarkoli.

## Ponovite zahtevo brez podvojenega stranskega učinka

Nevarna napaka nastopi, ko replika potrdi spremembo in nato odpove, preden
odgovori. Preizkusni kavelj to naredi prav za klic `cheese` :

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

Ponovitev zahteve je varna zaradi dveh pravil:

- **Nov JSON-RPC `id` za vsak poskus.** Polje `id` poveže samo odgovor
  z njegovo zahtevo. Specifikacija zahteva, da se razlikuje od vseh zahtev,
  na katere pošiljatelj še čaka, ne pove pa, ali je bilo delo
  že opravljeno. SDK za vsak poskus dodeli nov `id` , zato za zaznavanje podvojitev ne
  uporabljajte `id` .
- **Isti ključ operacije za isti namen.** `add_item` in
  `create_basket` zahtevata ključ `operation_key`. Shramba shrani vsak ključ za posameznega
  uporabnika skupaj s prstnim odtisom argumentov in rezultatom, in sicer v isti
  transakciji kot spremembo. Ponovitev z enakimi argumenti vrne
  shranjeni rezultat z `replayed: true`. Ponovitev z *drugačnimi* argumenti je
  zavrnjena z `Operation key already used for a different request`.

`client.py` ponavlja samo klice orodij, ki so samo za branje, ali klice s ključem operacije.
Ključi in košarice potečejo, zato je velikost shrambe omejena.

## Povežite sledi med replikami

Specifikacija rezervira polji `traceparent`, `tracestate`, in `baggage` za glave
v [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
za kontekst sledi W3C. `client.py` pošlje en ID sledi za celotno `cheese`
operacijo in nov ID razpona za vsak poskus:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Izravnalnik obremenitve zabeleži posredovani ID sledi, vsaka replika pa zapiše vrstico JSON
`tool_call` z `trace_id`, `parent_span_id`, `jsonrpc_id`, in
`operation_key`. V pričakovanem izpisu je replika A zabeležila potrjeni
poskus, replika B pa ponovitev, oboje pod sledjo
`ba68082fee58d280957fa593d06a6a0d`. Poiščite ta ID in našli boste oba razpona.
Nepravilno oblikovana glava `traceparent` je prezrta, replika pa začne novo sled.

Ta laboratorijska vaja zapisuje vrstice dnevnika namesto izvoza razponov OpenTelemetry, zato jih
lahko berete brez zbiralnika. Imena polj se ujemajo s tistimi, ki bi jih poslal
izvoznik.

## Izmerite zakasnitev, klice in operacije shrambe

Tabela zakasnitev vsebuje eno vrstico za vsak proces *replike*, , zato ima znova zagnana replika
novo vrstico:

- **Zagon v ms**: od zagona procesa do delujoče `/healthz`.
- **Hladni zagon v ms**: prva zahteva MCP, ki jo je obdelal ta proces.
- **Topli p50 v ms**: mediana preostalih zahtev.
- **Zahteve** in **operacije shrambe**: preštejejo odjemalec, posamezna
  pot replike `/stats` in vrstice dnevnika. Preizkusi preverijo, ali se
  vse tri vrednosti ujemajo.

To so meritve loopback na enem računalniku. Pokažejo, kam gre čas,
na primer za zagon tolmača, niso pa zakasnitve v oblaku. Preizkusi preverjajo
nespremenljivosti, ne časovnih pragov: obe repliki sta obdelali zahteve, stanje pa se je ohranilo.

## Ocenite stroške na podlagi meritev

`cost_estimate.py` je **ocena**, stroškov, označena kot inženirska praksa. To
ni račun, cenik ali zahteva protokola:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Tečaj ne vključuje cen, ker se spreminjajo in so odvisne od regije in
valute. Kopirajte `prices.example.json` v `prices.json`, vnesite cene enot s povezanih strani s cenami Azure in zaženite:
Ocena uporablja velikosti vCPU in pomnilnika, ki ustrezajo

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

. Ne `infra/main.bicep`odšteje mesečne brezplačne kvote, saj si to kvoto delijo vse
aplikacije v vaši naročnini. Linearno povečevanje preceni računske vire pri obremenjeni aplikaciji in
jih podceni, kadar
ohranja nedejavne replike, zato oceno primerjajte `minReplicas` z dejanskimi številkami, če uvedete aplikacijo.
Primerjava z dejanskimi meritvami je nujna.

## Dolgotrajni tokovi in omejitve gostovanja

Kratki klici orodij ustrezajo skoraj vsakemu gostitelju. Tok `subscriptions/listen` pa je
drugačen: gre za eno zahtevo, katere odgovor ostane odprt.

| Vprašanje | `subscriptions/listen` (protokol) | Azure Container Apps | Azure Functions, sprožilec HTTP |
| --- | --- | --- | --- |
| Kako dolgo lahko traja posamezna zahteva? | Protokol ne določa najdaljšega trajanja. Tok ostane odprt, dokler ga odjemalec ne prekliče, strežnik ne zaključi ali se prenos ne zapre. | Časovna omejitev zahtev za [vhodni promet je 240 sekund](https://learn.microsoft.com/azure/container-apps/ingress-overview). Vhodni promet Premium, ki se izvaja na namenskem profilu delovne obremenitve z obračunavanjem, omogoča [časovno omejitev nedejavne zahteve od 4 do 30 minut](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (privzeto 4). | Funkcija, ki jo sproži HTTP, mora odgovoriti v [230 sekundah](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) pri vseh paketih. Nato klicatelj prejme `502` , funkcija pa še naprej deluje. |
| Ločena omejitev izvajanja | Brez. | Za posamezne zahteve ni omejitve, razen omejitve vhodnega prometa. Replike delujejo, dokler se njihovo število ne zmanjša. | Časovna omejitev funkcije: pri paketu Consumption je privzeto 5 minut, največ pa 10. Pri paketih Flex Consumption, Premium in Dedicated je privzeto 30 minut. |
| Kaj se zgodi, če se tok nepričakovano konča? | Prenos [se zapre brez rezultata zaključka](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Odjemalec se lahko znova poveže, mora znova poslati `subscriptions/listen` in pridobiti trenutno stanje, saj se zgrešena obvestila ne predvajajo znova. | Veljajo ista pravila protokola. Zmanjšanje števila replik ali nova revizija lahko prav tako zaključi odprte tokove. | Veljajo ista pravila protokola, vendar se to zgodi veliko pogosteje. |
| Primernost za to laboratorijsko vajo | Ni uporabljeno. Orodja v tej laboratorijski vaji izvajajo kratke klice. | Primerno za kratke klice. Za dolge tokove odjemalec potrebuje možnost ponovne povezave in ponovnega pridobivanja podatkov. | Kratki klici so primerni. Dolgotrajni tok za poslušanje ne ustreza omejitvi HTTP. |

Omejitve gostovanja so dejstva o platformi. Odločitev, ali sprejeti pogoste ponovne povezave, je
inženirska praksa, ne zahteva protokola. Ni preverjeno, ali 240-sekundna omejitev
za Container Apps prekine tok, ki še naprej pošilja dogodke.
To preizkusite v lastni uvedbi, preden se zanesete na to.

## Neobvezno: uvedba v Azure Container Apps z omejenim proračunom

> [!IMPORTANT]
> **NEPREVERJENA uvedba.** Avtorji tečaja so prevedli in preverili skladnjo datoteke
> `infra/main.bicep` z Bicep CLI 0.49.2, vendar niso zgradili slike ali
> uvedite ga. Koraki ustvarijo vire, za katere se zaračunava uporaba: register vsebnikov Basic
> račun za shranjevanje, delovni prostor Log Analytics in
> aplikacijo za vsebnike. Proračun pošilja opozorila, vendar ne ustavi porabe, podatki o stroških
> pa lahko zaostajajo od 8 do 24 ur. Ko končate, vse odstranite.

`infra/main.bicep` ohranja uvedbo majhno:

- `minReplicas: 0` privzeto je nastavljeno tako, da se aplikacija [skalira na nič](https://learn.microsoft.com/azure/container-apps/scale-app)
  in v mirovanju ne povzroča stroškov uporabe.
- `maxReplicas: 2`, največ, kar dovoljuje predloga.
- Lepljivost seje `none`, enorežimski način revizij ter 0,25 vCPU in 0,5 GiB na
  repliko.
- Dnevna omejitev vnosa v Log Analytics in 30-dnevno hranjenje podatkov.
- Mesečni proračun z opozorili pri 50 % in 90 % dejanskih stroškov ter pri 100 %
  napovedanih stroškov.
- Slika, prenesena z upravljano identiteto, in naključni žetoni nosilca, posredovani kot
  skrivnost. Strežnik se ne zažene, če ni vezan na povratno zanko, kadar so uporabljeni javni vzorčni
  žetoni.

> [!WARNING]
> Predloga priklopi datoteko SQLite iz skupne rabe Azure Files. Tako ta vaja ostane
> omejena na en premični del, vendar je SQLite v omrežnem datotečnem sistemu
> varen le pri majhni sočasnosti; glejte
> [lastna priporočila SQLite](https://www.sqlite.org/useovernet.html). Za resničen
> promet uporabite isto pogodbo shrambe v upravljani zbirki podatkov.

Uvedite z lupino PowerShell 7 in Azure CLI. `az acr build` zgradi sliko v
Azure, zato ne potrebujete Dockerja:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Skript izpiše URL MCP in nastavi `TWO_REPLICAS_TOKEN` ter
`TWO_REPLICAS_BOB_TOKEN` v vaši seji PowerShell, ne da bi ju izpisal.

Če želite izmeriti dve ogreti repliki, med meritvijo zvišajte najmanjše število replik:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Če želite izmeriti hladen zagon, počakajte, da se aplikacija skalira na nič. Zmanjšanje števila replik
se zgodi po obdobju ohlajanja, zato preverite z
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Nato znova zaženite odjemalca. Njegova prva zahteva vključuje zagon replike.

Imena replik izvirajo iz spremenljivke okolja `CONTAINER_APP_REPLICA_NAME` .
Operacije shrambe in korelacija sledi izvirajo iz
[dnevniških zapisov konzole v Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Dejanske stroške izmerite na portalu Azure: odprite **Upravljanje stroškov** > **Analiza
stroškov**, , obseg nastavite na svojo skupino virov, združujte po **merilu**, in uporabite
dnevno podrobnost. Primerjajte rezultat z izpisom `cost_estimate.py` in prilagodite
svoje predpostavke. Počakajte en dan, da bodo podatki na voljo.

Odstranite vse vire:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Drugi ukaz po končanem brisanju izpiše `false` .

## Preverjanje

Teste zaženite iz `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Pričakovani rezultat: `7 passed`. Vsak preizkus zažene svoj par replik, zato
izvajanje zbirke traja minuto ali dve. Dodajte `-s` za prikaz tabele zakasnitev.

| Merilo | Preizkus |
| --- | --- |
| Klici se izmenjujejo med dvema procesoma, identifikator, pridobljen v eni repliki, pa deluje tudi v drugi brez glave seje | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Drugemu subjektu sta dostop zavrnili obe repliki, zahteva brez žetona pa prejme `401` | `test_other_principal_is_denied_on_either_replica` |
| Ustavite repliko, ki je ustvarila identifikator, nadaljujte delo v drugi, znova zaženite ustavljeno in preberite isto stanje v obeh; dostop je uporabniku bob še vedno zavrnjen | `test_recycling_a_replica_preserves_authorized_state` |
| Po potrditvi spremembe se zrušitev ponovi z novim sporočilom JSON-RPC `id` in istim ključem operacije, pri čemer se ne ustvari podvojeni element; ponovna uporaba ključa z drugačnimi argumenti je zavrnjena | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| En ID sledi povezuje izravnalnik obremenitve in obe repliki; neveljavno sporočilo `traceparent` začne novo sled | `test_traceparent_correlates_spans_across_replicas` |
| Izmerijo in trikrat preštejejo hladno in toplo zakasnitev, število zahtev na repliko ter operacije shrambe, nato pa te podatke uporabijo za označeno oceno | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Replika, vezana zunaj povratne zanke, zavrne javne vzorčne žetone | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Preverite svoje razumevanje:

- Zakaj lahko izravnalnik obremenitve preklopi ob napaki povezave, ne pa potem, ko je že
  poslal zahtevo?
- Kaj bi šlo narobe, če bi pri ponovnem poskusu znova uporabili ključ operacije, spremenili pa
  element?
- Katere številke v tabeli bi se v Azure spremenile in katere bi ostale
  enake?

## Izvor virov

Specifikacija (2026-07-28):

- [Brezstanjskost](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  in [`_meta` kontekst sledi](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Prenos Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Naročnine in preklic](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK za Python `mcp==2.3.0`
([izdaja](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, in `streamable_http_app()` z
  `stateless_http=True` in `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` vsebuje odjemalčev `_meta`, vključno z
  `traceparent`: `src/mcp/server/mcpserver/context.py` in
  `src/mcp/server/context.py`.
- Novo sporočilo JSON-RPC `id` na zahtevo: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Napaka `502` iz izravnalnika obremenitve se prikaže kot `MCPError` s kodo `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure v dokumentaciji Microsoft Learn:

- [Pregled vhodnega prometa](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [lepljivost seje](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  in [nastavitve vhodnega prometa okolja](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Pravila skaliranja in omejitve replik](https://learn.microsoft.com/azure/container-apps/scale-app),
  [sonde stanja](https://learn.microsoft.com/azure/container-apps/health-probes),
  in [priklopi shrambe Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Obračunavanje in brezplačna dobroimetja](https://learn.microsoft.com/azure/container-apps/billing)
  ter [vgrajene spremenljivke okolja](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [časovne omejitve Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  in [omejitve sprožilcev HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Ustvarjanje proračunov](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  in [dnevna omejitev za Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Cene: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), in
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Avtorji tečaja so prevedli in preverili skladnjo datotek `infra/main.bicep` (z Bicep CLI 0.49.2,
brez opozoril) ter jih razčlenili `infra/deploy.ps1` brez napak. Ni bilo preverjeno:
uvedba predloge, izdelava slike, zagon skripta za uvedbo,
zaklepanje SQLite v Azure Files, brisanje proračuna, poizvedbe KQL, dejanski stroški
in način, kako Container Apps ali Functions obravnavajo dolgotrajen `subscriptions/listen`
tok.

## Kaj sledi

Vrnite se na [vajo 10 o strategijah uvajanja](../README.md), ali pa preberite, kako
[skalirati brezstanjskostno aplikacijo MCP](../../../05-AdvancedTopics/mcp-scaling/README.md)
za vzorce, primerne za produkcijo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->