# Pokreni isti poziv na dvije stvarne replike

> Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovaj izborni modul nadograđuje [laboratorijsku vježbu 10, strategije implementacije](../README.md). Pokrećeš
dva MCP poslužitelja kao zasebne procese operacijskog sustava, ispred njih postavljaš round-robin proxy
i daješ im jedno zajedničko spremište. Zatim namjerno rušiš jedan od njih
i provjeravaš primjećuje li to tvoj pozivatelj.

Zamisli garderobu s dva garderobijera i jednim stalkom. Broj tvoje ceduljice nalazi se
na stalku, a ne u sjećanju garderobijera, pa bilo koji od njih može preuzeti tvoj
kaput. Garderobijer i dalje provjerava pripada li ceduljica tebi. Ako jedan od njih
ode na stanku, drugi nastavlja raditi koristeći isti stalak.

Za lokalni dio odvoji 45–60 minuta. Dio za Azure nije obavezan.

## Što ćeš naučiti

- Zašto poslužitelj iz specifikacije 2026-07-28 ne treba afinitet sesije i što ga zamjenjuje.
- Kako ručka koju izdaje poslužitelj ostaje vezana uz pozivatelja koji ju je stvorio, na
  svakoj replici.
- Kako sigurno ponoviti pokušaj ako se replika sruši nakon potvrde: novi JSON-RPC
  `id`, isti ključ operacije aplikacije i bez dupliciranih nuspojava.
- Kako W3C `traceparent` u `_meta` omogućuje povezivanje raspona iz različitih
  replika.
- Kako mjeriti hladno i zagrijano kašnjenje, broj poziva po replici i operacije spremišta, a zatim pretvoriti te brojke u
  procjenu troškova *procjenu*.
- Zašto dugotrajni `subscriptions/listen` tokovi i ograničenja vremena izvođenja bez poslužitelja vuku u
  različitim smjerovima.

## Preduvjeti

- Dovrši [zahtjeve bez stanja i eksplicitne ručke](../../../03-GettingStarted/17-stateless-core/README.md).
  U ovoj se vježbi replike koje su bile unutar procesa premještaju u stvarne procese.
- Pročitaj [pretplate i događaje promjena](../../../03-GettingStarted/19-subscriptions/README.md)
  radi usporedne tablice kasnije u ovoj vježbi.
- CPython 3.13.17 (ciljnu verziju tečaja) i `mcp==2.3.0`. Zabilježena izvođenja
  u nastavku koristila su CPython 3.13.14 u sustavu Windows.
- Za lokalni dio nisu potrebni Docker, račun u oblaku, API modela ni vjerodajnice.

## Kako se dijelovi testnog okruženja uklapaju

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

| Datoteka | Uloga |
| --- | --- |
| `server.py` | Jedna replika. Streamable HTTP bez stanja `MCPServer` s JSON odgovorima. Alati `create_basket`, `add_item`, i `view_basket`. Preslikava bearer token na principal, dodaje `x-replica` i `x-replica-pid` zaglavlja odgovora te izlaže `/healthz`. |
| `balancer.py` | Mali round-robin obrnuti proxy. Nikad ne veže pozivatelja uz određenu repliku. Ako se ne može povezati, pokušava sa sljedećom replikom. Ako se replika sruši nakon slanja zahtjeva, vraća `502` s `x-upstream-error: after-send`, jer ne može znati je li alat izvršio potvrdu. |
| `fleet.py` | Pokreće obje replike i balanser na privremenim loopback priključcima, čeka `/healthz` uz vremensko ograničenje te zaustavlja ili ponovno pokreće repliku. |
| `client.py` | Izvodi scenarij, bilježi koja je replika obradila svaki zahtjev, sigurno ponavlja pokušaje i ispisuje mjerenja. |
| `cost_estimate.py` | Pretvara izmjerene brojke u jasno označenu procjenu troškova. |
| `test_two_replicas.py` | Sedam testova koji potvrđuju invarijante. |
| `Dockerfile`, `../infra/` | Neobavezna implementacija u Azure Container Apps. Autori tečaja je nisu pokrenuli. |

Balanser je zaseban proces, a ne round-robin mehanizam na strani klijenta. Petlja
na strani klijenta mogla bi sama odabrati replike, ali tada bi klijent znao
za replike, što je upravo ono što pravi balanser opterećenja skriva. Uz proxy
klijent vidi jedan URL, kao što bi ga vidio u Azureu.

## Pokreni

Iz korijena repozitorija:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Na macOS-u ili Linuxu upotrijebi `python3` ako `python` nije u tvojoj putanji.

### Očekivani izlaz

ID-ovi procesa, priključci, ID-ovi praćenja i vremena razlikuju se pri svakom pokretanju. Redoslijed replika
može započeti s `B`. Ovo je iz zabilježenog izvođenja:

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

Svaki `[A#9:502 -> B#10:200]` trag navodi repliku, JSON-RPC `id`i
HTTP status za svaki pokušaj. Izlazni kod sustava Windows za zaustavljeni proces jest
`1`. Izlazni kod `70` dolazi iz testne kuke koja ruši repliku nakon što ona izvrši
potvrdu.

## Zašto nije potreban afinitet sesije

Specifikacija MCP-a definira kao protokol bez stanja. U
[protokolu bez stanja](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
poslužitelji **NE BI TREBALI** zahtijevati da klijent ponovno upotrebljava istu vezu ili
proces, a stanje koje obuhvaća više zahtjeva **MORA** se navoditi eksplicitnim
identifikatorom koji klijent šalje uz svaki zahtjev. Prijenos
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
uklonio je sesije na razini protokola, pa nema `Mcp-Session-Id` po čemu bi se usmjeravalo.

Zato tvoj kod ima dva zadatka:

1. **Drži stanje izvan procesa.** Obje replike otvaraju istu SQLite datoteku.
   Svaki poziv alata otvara vlastitu kratku transakciju, a pri upisima se upotrebljava
   `BEGIN IMMEDIATE`, tako da se dva procesa nikad ne isprepliću usred upisa.
2. **Autoriziraj svaku upotrebu ručke.** `create_basket` vraća
   nepredvidiv `basket_id`, a spremište bilježi principala kojem pripada
   ona. `view_basket` i `add_item` traže košaricu *i* vlasnika. bob
   dobiva isti `Basket unavailable` odgovor za tuđu košaricu kao i za
   košaricu koja ne postoji, pa pogreška ne potvrđuje da je ručka
   valjana.

Budući da se oba zadatka rješavaju u kodu i podacima, postavka za Azure Container Apps za
[afinitet sesije](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
ostaje na zadanoj vrijednosti, `none`.

## Ponovno pokreni repliku uz očuvanje stanja

`fleet.kill("A")` završava proces replike A. Pokušaj povezivanja balansera
ne uspijeva, pa on šalje zahtjev replici B, koja čita košaricu iz spremišta.
`fleet.restart("A")` pokreće novi proces s novim ID-om procesa i novim
priključkom, a balanseru se javlja nova adresa. Ponovno pokrenuta replika A zatim poslužuje
košaricu čijem stvaranju nije svjedočila. To je svojstvo skaliranja prema van: nijedna replika
nije ničega vlasnik.

## Ponovi pokušaj bez dupliciranja nuspojava

Opasna je situacija kad replika izvrši potvrdu, a zatim se sruši prije nego što
odgovori. Testna kuka radi upravo to za poziv `cheese` :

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

Dva pravila čine ponavljanje pokušaja sigurnim:

- **Novi JSON-RPC `id` za svaki pokušaj.** ID `id` povezuje samo odgovor
  s njegovim zahtjevom. Specifikacija zahtijeva da se razlikuje od svakog zahtjeva
  na čiji odgovor pošiljatelj još čeka, ali ne govori je li se posao
  već obavio. SDK dodjeljuje novi `id` za svaki pokušaj, zato nemoj
  upotrebljavati `id` za otkrivanje duplikata.
- **Isti ključ operacije za istu namjeru.** `add_item` i
  `create_basket` zahtijevaj `operation_key`. Spremište pohranjuje svaki ključ za svaki
  principal, zajedno s otiskom argumenata i rezultatom, u istoj
  transakciji kao i promjenu. Ponovljeni zahtjev s istim argumentima vraća
  pohranjeni rezultat uz `replayed: true`. Ponovljeni zahtjev s *drukčijim* argumentima
  odbija se uz `Operation key already used for a different request`.

`client.py` ponavlja samo pokušaje alata koji služe samo za čitanje ili pozive koji nose ključ operacije.
Ključevi i košarice istječu, pa veličina spremišta ostaje ograničena.

## Poveži tragove na različitim replikama

Specifikacija rezervira `traceparent`, `tracestate`, a `baggage` ključeve
u [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
za W3C Trace Context. `client.py` šalje jedan ID praćenja za cijelu `cheese`
operaciju i novi ID raspona za svaki pokušaj:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Balanser bilježi ID praćenja koji je proslijedio, a svaka replika zapisuje JSON
`tool_call` redak zapisnika s `trace_id`, `parent_span_id`, `jsonrpc_id`, i
`operation_key`. U očekivanom izlazu replika A bilježi potvrđeni
pokušaj, a replika B bilježi ponovnu obradu, oboje pod tragom
`ba68082fee58d280957fa593d06a6a0d`. Potraži taj ID i pronaći ćeš oba raspona.
Neispravan `traceparent` se zanemaruje, a replika započinje novi trag.

Ova vježba zapisuje retke u zapisnik umjesto da izvozi raspone OpenTelemetry, pa ih
možeš čitati bez kolektora. Nazivi polja odgovaraju onima koje bi
izvoznik poslao.

## Izmjeri kašnjenje, pozive i operacije spremišta

Tablica kašnjenja ima jedan redak po procesu *replike*, pa ponovno pokrenuta replika
dobiva novi redak:

- **Pokretanje u ms**: od pokretanja procesa do ispravnog odgovora `/healthz`.
- **Hladno u ms**: prvi MCP zahtjev koji je taj proces obradio.
- **Topli p50 u ms**: medijan preostalih zahtjeva.
- **Zahtjevi** i **operacije spremišta**: koje su izbrojili klijent, svaka
  ruta replike `/stats` i retci zapisnika. Testovi provjeravaju podudaraju li se
  sva tri izvora.

To su loopback mjerenja na jednom računalu. Pokazuju na što odlazi vrijeme,
primjerice na pokretanje interpretera, ali ne prikazuju kašnjenje u oblaku. Testovi provjeravaju
invarijante, a ne vremenske pragove: obje su replike posluživale zahtjeve, a stanje je sačuvano.

## Procijeni troškove na temelju izmjerenih vrijednosti

`cost_estimate.py` je **procjena**, označena kao inženjerska praksa. Ona
nije račun, cjenik ni zahtjev protokola:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Tečaj ne sadrži cijene jer se mijenjaju i ovise o regiji i
valuti. Kopiraj `prices.example.json` u `prices.json`, unesi jedinične
cijene s povezanih stranica s cijenama za Azure i pokreni:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Procjena upotrebljava veličine vCPU-a i memorije koje odgovaraju `infra/main.bicep`. Ne
odbija se mjesečna besplatna kvota jer je dijele sve
aplikacije u tvojoj pretplati. Linearno skaliranje precjenjuje računalne resurse za aplikaciju s velikim opterećenjem, a
podcjenjuje ih kad `minReplicas` održava neaktivne replike pokrenutima, stoga usporedi procjenu
sa stvarnim brojkama ako je implementiraš.

## Dugotrajni tokovi u odnosu na ograničenja platforme

Kratki pozivi alata odgovaraju gotovo svakom hostu. A `subscriptions/listen` tok je
drukčiji: riječ je o jednom zahtjevu čiji odgovor ostaje otvoren.

| Pitanje | `subscriptions/listen` (protokol) | Azure Container Apps | Azure Functions, HTTP okidač |
| --- | --- | --- | --- |
| Koliko dugo može trajati jedan zahtjev? | Protokol ne postavlja maksimalno trajanje. Tok ostaje otvoren dok ga klijent ne otkaže, poslužitelj ne završi ili se prijenos ne zatvori. | Ulazni promet [vremensko ograničenje zahtjeva iznosi 240 sekundi](https://learn.microsoft.com/azure/container-apps/ingress-overview). Premium ulazni promet, koji se izvodi na naplaćenom namjenskom profilu opterećenja, omogućuje [vremensko ograničenje neaktivnog zahtjeva od 4 do 30 minuta](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (zadana je vrijednost 4). | Funkcija pokrenuta HTTP-om mora odgovoriti u roku od [230 sekundi](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) na svakom planu. Nakon toga pozivatelj dobiva `502` , dok se funkcija nastavlja izvršavati. |
| Zasebno ograničenje izvođenja | Nema ga. | Nema ograničenja po zahtjevu izvan ulaznog prometa. Replike se izvode dok se ne smanje. | Vremensko ograničenje funkcije: plan Consumption ima zadanu vrijednost od 5 minuta, a najviše 10. Flex Consumption, Premium i Dedicated imaju zadanu vrijednost od 30 minuta. |
| Što se događa kad se tok neočekivano završi? | Prijenos [se zatvara bez rezultata dovršetka](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Klijent se može ponovno povezati, mora ponovno poslati `subscriptions/listen` te bi trebao dohvatiti trenutačno stanje jer se propuštene obavijesti ne šalju ponovno. | Ista pravila protokola. Smanjivanje broja replika ili nova revizija također može prekinuti otvorene tokove. | Ista pravila protokola, ali takvi prekidi događaju se mnogo češće. |
| Prikladnost za ovu vježbu | Ne upotrebljava se. Alati u ovoj vježbi služe za kratke pozive. | Prikladno za kratke pozive. Dugotrajni tokovi zahtijevaju klijenta koji se ponovno povezuje i ponovno dohvaća podatke. | Kratki pozivi odgovaraju. Dugotrajni tok slušanja ne stane u HTTP ograničenje. |

Ograničenja hostinga činjenice su o platformi. Odluka o prihvaćanju čestih ponovnih povezivanja
inženjerska je praksa, a ne zahtjev protokola. Nije provjereno prekida li ograničenje od 240 sekundi za
Container Apps tok koji neprestano šalje događaje
ovdje. Isprobaj to u vlastitoj implementaciji prije nego što se na to osloniš.

## Neobavezno: povoljna implementacija u Azure Container Apps

> [!IMPORTANT]
> **IMPLEMENTACIJA NIJE PROVJERENA.** Autori tečaja preveli su i provjerili sintaksu
> `infra/main.bicep` pomoću Bicep CLI-ja 0.49.2, ali nisu izgradili sliku ni
> implementirajte. Koraci stvaraju resurse koji se naplaćuju: registar spremnika Basic
> račun za pohranu, radni prostor Log Analytics i aplikaciju za spremnike. Proračun šalje upozorenja, ali ne zaustavlja potrošnju, a podaci o troškovima
> mogu kasniti 8–24 sata. Uklonite sve resurse kad završite.
> Očistite sve kad završite.

`infra/main.bicep` održava implementaciju malom:

- `minReplicas: 0` prema zadanim postavkama, pa se aplikacija [skalira na nulu](https://learn.microsoft.com/azure/container-apps/scale-app)
  i ne stvara troškove korištenja dok miruje.
- `maxReplicas: 2`, što je najveća vrijednost koju predložak dopušta.
- Afinitet sesije `none`, način rada s jednom revizijom i 0,25 vCPU-a uz 0,5 GiB po
  replikama.
- Ograničenje dnevnog unosa podataka u Log Analytics i zadržavanje podataka od 30 dana.
- Mjesečni proračun s upozorenjima na 50 % i 90 % stvarnog troška te na 100 %
  prognoziranog troška.
- Slika se dohvaća pomoću upravljanog identiteta, a nasumični tokeni nositelja prosljeđuju se kao
  tajna. Poslužitelj odbija pokretanje izvan loopback adrese s javnim testnim
  tokenima.

> [!WARNING]
> Predložak montira datoteku SQLitea iz Azure Files dijeljenog prostora. Time se
> ova vježba svodi na jednu pokretnu komponentu, ali SQLite preko mrežnog datotečnog sustava
> siguran je samo pri maloj istodobnosti, prema
> [vlastitim smjernicama SQLitea](https://www.sqlite.org/useovernet.html). Za stvarni
> promet pohranite iste ugovore spremišta u upravljanu bazu podataka.

Implementirajte pomoću PowerShella 7 i Azure CLI-ja. `az acr build` izrađuje sliku u
Azureu, pa vam Docker nije potreban:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Skripta ispisuje MCP URL i postavlja `TWO_REPLICAS_TOKEN` i
`TWO_REPLICAS_BOB_TOKEN` u vašoj sesiji PowerShella, a da ih ne ispisuje.

Da biste izmjerili dvije zagrijane replike, povisite minimum samo tijekom mjerenja:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Da biste izmjerili hladno pokretanje, pričekajte da se aplikacija skalira na nulu. Smanjivanje broja replika
događa se nakon razdoblja hlađenja, stoga provjerite pomoću
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Zatim ponovno pokrenite klijent. Njegov prvi zahtjev uključuje pokretanje replike.

Nazivi replika dolaze iz varijable okruženja `CONTAINER_APP_REPLICA_NAME` .
Operacije spremišta i korelacija praćenja dolaze iz
[zapisnika konzole u Log Analyticsu](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Izmjerite stvarne troškove na portalu Azure: otvorite **Upravljanje troškovima** > **Analiza troškova
analizu**, postavite opseg na svoju grupu resursa, grupirajte po **mjeraču**, i postavite
dnevnu granularnost. Usporedite je s izlazom `cost_estimate.py` i prilagodite
svoje pretpostavke. Pričekajte jedan dan da podaci stignu.

Uklonite sve resurse:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Druga naredba ispisuje `false` kad se brisanje dovrši.

## Provjera

Pokrenite testove iz `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Očekivani rezultat: `7 passed`. Svaki test pokreće vlastiti par replika, pa
izvođenje paketa traje minutu ili dvije. Dodajte `-s` da biste vidjeli tablicu latencija.

| Kriterij | Test |
| --- | --- |
| Pozivi se izmjenjuju između dvaju procesa, a ručica s jedne replike funkcionira na drugoj bez zaglavlja sesije | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Drugi principal nema dopuštenje na objema replikama, a zahtjev bez tokena dobiva `401` | `test_other_principal_is_denied_on_either_replica` |
| Ukinite repliku koja je stvorila ručicu, nastavite raditi na drugoj, ponovno je pokrenite i očitajte isto stanje na objema; bob i dalje nema dopuštenje | `test_recycling_a_replica_preserves_authorized_state` |
| Ponovno se pokušava izvršiti JSON-RPC zahtjev nakon pada poslije potvrde `id` i s istim ključem operacije, bez duplicirane stavke; ponovna upotreba ključa s drukčijim argumentima odbija se | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Jedan ID praćenja povezuje uravnoteživač opterećenja i obje replike; neispravan `traceparent` započinje novo praćenje | `test_traceparent_correlates_spans_across_replicas` |
| Mjere se hladna i zagrijana latencija, broj zahtjeva po replici i operacije spremišta; broje se na tri načina i koriste u označenoj procjeni | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Replika vezana uz adresu izvan loopbacka odbija javne testne tokene | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Provjerite svoje razumijevanje:

- Zašto uravnoteživač opterećenja može prijeći na drugu repliku nakon pogreške veze, ali ne i nakon što je
  poslao zahtjev?
- Što bi pošlo po zlu kad bi se pri ponovnom pokušaju ponovno upotrijebio ključ operacije, ali promijenila
  stavka?
- Koje bi se vrijednosti u tablici promijenile na Azureu, a koje bi ostale
  iste?

## Podrijetlo izvora

Specifikacija (2026-07-28):

- [Bez pohrane stanja](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  i [`_meta` kontekst praćenja](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Prijenos putem Streamable HTTP-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Pretplate i otkazivanje](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([izdanje](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, i `streamable_http_app()` s
  `stateless_http=True` i `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` prenosi klijentov `_meta`, uključujući
  `traceparent`: `src/mcp/server/mcpserver/context.py` i
  `src/mcp/server/context.py`.
- Novi JSON-RPC zahtjev `id` po zahtjevu: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Pogreška `502` koju vraća uravnoteživač opterećenja prikazuje se kao `MCPError` s kodom `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, na Microsoft Learnu:

- [Pregled ulaznog prometa](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [afinitet sesije](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  i [postavke ulaznog prometa za okruženje](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Pravila skaliranja i ograničenja replika](https://learn.microsoft.com/azure/container-apps/scale-app),
  [sonde stanja](https://learn.microsoft.com/azure/container-apps/health-probes),
  i [montiranja prostora za pohranu Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Naplata i besplatni iznos](https://learn.microsoft.com/azure/container-apps/billing)
  i [ugrađene varijable okruženja](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Vremenska ograničenja Azure Functionsa](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  i [ograničenja HTTP okidača](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Izrada proračuna](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  i [dnevno ograničenje Log Analyticsa](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Cijene: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), i
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Autori tečaja sastavili su i provjerili lintom `infra/main.bicep` (Bicep CLI 0.49.2,
bez upozorenja) i raščlanili `infra/deploy.ps1` bez pogrešaka. Nije provjereno:
implementacija predloška, izrada slike, izvođenje skripte za implementaciju,
zaključavanje SQLitea na Azure Filesu, brisanje proračuna, KQL upiti, stvarni troškovi
te način na koji Container Apps ili Functions obrađuju dugotrajan `subscriptions/listen`
tok.

## Što slijedi

Povratak na [laboratorij 10, strategije implementacije](../README.md), ili pročitajte
[skaliranje aplikacije MCP bez pohrane stanja](../../../05-AdvancedTopics/mcp-scaling/README.md)
za obrasce za produkciju.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->