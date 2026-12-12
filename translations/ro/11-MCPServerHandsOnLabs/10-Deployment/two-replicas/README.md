# Rulează același apel pe două replici reale

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acest modul opțional extinde [laboratorul 10, strategii de implementare](../README.md). Vei porni
două servere MCP ca procese separate ale sistemului de operare, vei plasa un proxy round-robin
în fața lor și le vei conecta la un depozit comun. Apoi vei opri intenționat unul dintre servere și vei verifica dacă apelantul tău observă acest lucru.
în mod intenționat și vei verifica dacă apelantul tău observă acest lucru.

Imaginează-ți un garderobă cu doi însoțitori și un singur suport. Numărul de pe tichetul tău este
pe suport, nu în memoria vreunui însoțitor, așa că oricare dintre ei îți poate aduce
haina. Însoțitorul verifică totuși dacă tichetul îți aparține. Dacă unul dintre ei
ia o pauză, celălalt continuă să lucreze folosind același suport.

Rezervă 45–60 de minute pentru partea locală. Partea Azure este opțională.

## Ce vei învăța

- De ce un server din 2026-07-28 nu are nevoie de afinitate de sesiune și ce o înlocuiește.
- Cum rămâne un identificator emis de server asociat apelantului care l-a creat, pe
  fiecare replică.
- Cum să reîncerci în siguranță dacă o replică se oprește după ce efectuează operația: un nou JSON-RPC
  `id`, aceeași cheie de operație a aplicației și niciun efect secundar duplicat.
- Cum un `traceparent` W3C `_meta` îți permite să corelezi spanuri din replici diferite.
  replici.
- Cum să măsori latența la pornire la rece și la cald, apelurile per replică și operațiile
  din depozit, apoi să transformi valorile numărate într-o estimare a costului *estimare*.
- De ce un flux `subscriptions/listen` de lungă durată și limitele de timp ale serverless-ului trag în
  direcții diferite.

## Cerințe preliminare

- Finalizează [cererile fără stare și identificatorii expliciți](../../../03-GettingStarted/17-stateless-core/README.md).
  În acest laborator, replicile din proces sunt mutate în procese reale.
- Citește [abonamentele și evenimentele de modificare](../../../03-GettingStarted/19-subscriptions/README.md)
  pentru tabelul comparativ de mai târziu din acest laborator.
- CPython 3.13.17 (versiunea-țintă a cursului) și `mcp==2.3.0`. Rulările înregistrate
  de mai jos au folosit CPython 3.13.14 pe Windows.
- Pentru partea locală nu ai nevoie de Docker, de un cont cloud, de un API de model sau de acreditări.

## Cum se îmbină componentele instalației de testare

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

| Fișier | Rol |
| --- | --- |
| `server.py` | O replică. HTTP Streamable fără stare `MCPServer` cu răspunsuri JSON. Instrumentele `create_basket`, `add_item`, și `view_basket`. Asociază un token bearer cu un principal, adaugă `x-replica` și `x-replica-pid` antete de răspuns și expune `/healthz`. |
| `balancer.py` | Un proxy invers simplu, round-robin. Nu fixează un apelant pe o anumită replică. Dacă nu se poate conecta, încearcă următoarea replică. Dacă o replică se oprește după trimiterea cererii, returnează `502` cu `x-upstream-error: after-send`, deoarece nu poate ști dacă instrumentul a efectuat operația. |
| `fleet.py` | Pornește ambele replici și distribuitorul de trafic pe porturi loopback efemere, așteaptă `/healthz` cu un termen-limită și oprește sau repornește o replică. |
| `client.py` | Rulează scenariul, înregistrează ce replică a procesat fiecare cerere, reîncearcă în siguranță și afișează măsurătorile. |
| `cost_estimate.py` | Transformă valorile măsurate într-o estimare a costului, cu etichete. |
| `test_two_replicas.py` | Șapte teste care verifică invariantele. |
| `Dockerfile`, `../infra/` | Implementare opțională în Azure Container Apps. Neefectuată de autorii cursului. |

Distribuitorul de trafic este un proces separat, nu o buclă round-robin pe partea clientului. O
buclă pe partea clientului ar putea selecta singură replicile, dar atunci clientul tău ar ști
despre replici, exact ceea ce un distribuitor de trafic real ascunde. Cu un proxy,
clientul vede un singur URL, așa cum s-ar întâmpla în Azure.

## Rulează-l

Din rădăcina depozitului:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Pe macOS sau Linux, folosește `python3` dacă `python` nu se află în calea de căutare.

### Rezultatul așteptat

ID-urile proceselor, porturile, ID-urile de trasare și timpii diferă la fiecare rulare. Ordinea replicilor
poate începe cu `B`. Acesta este rezultatul unei rulări înregistrate:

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

Fiecare `[A#9:502 -> B#10:200]` urmărire enumeră replica, cererea JSON-RPC `id`și
starea HTTP pentru fiecare încercare. Codul de ieșire Windows pentru un proces oprit este
`1`. Codul de ieșire `70` provine de la mecanismul de testare care provoacă oprirea unei replici după ce aceasta
efectuează operația.

## De ce nu este necesară afinitatea de sesiune

Specificația face din MCP un protocol fără stare. În
[Lipsa stării](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
serverele **NU AR TREBUI** să ceară clientului să reutilizeze aceeași conexiune sau
același proces, iar starea care persistă între cereri **TREBUIE** să fie referită printr-un
identificator explicit pe care clientul îl trimite la fiecare cerere. Transportul
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
a eliminat sesiunile la nivel de protocol, deci nu există niciun `Mcp-Session-Id` pe baza căruia să se facă rutarea.

Asta lasă două sarcini pentru codul tău:

1. **Păstrează starea în afara procesului.** Ambele replici deschid același fișier SQLite.
   Fiecare apel de instrument deschide propria tranzacție scurtă, iar scrierile folosesc
   `BEGIN IMMEDIATE`, astfel încât cele două procese să nu intercaleze scrieri parțiale.
2. **Autorizează fiecare utilizare a unui identificator.** `create_basket` returnează un
   imprevizibil `basket_id`, iar depozitul înregistrează principalul căruia îi aparține
   acesta. `view_basket` și `add_item` caută coșul *și* proprietarul. bob
   primește același `Basket unavailable` răspuns pentru coșul altcuiva ca pentru un
   coș care nu există, astfel încât eroarea nu confirmă că identificatorul
   este real.

Deoarece ambele sarcini sunt gestionate de cod și date, setarea Azure Container Apps pentru
[afinitatea de sesiune](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
rămâne la valoarea implicită, `none`.

## Repornește o replică și păstrează starea

`fleet.kill("A")` încheie procesul replicii A. Încercarea de conectare a distribuitorului de trafic
eșuează, așa că acesta trimite cererea către B, care citește coșul din depozit.
`fleet.restart("A")` pornește un proces nou, cu un ID de proces nou și un
port nou, iar distribuitorul de trafic primește noua adresă. Replica A repornită deservește apoi un
coș pe care nu l-a văzut niciodată fiind creat. Aceasta este proprietatea de scalare orizontală: nicio replică
nu deține nimic.

## Reîncearcă fără a duplica efectul secundar

Defecțiunea periculoasă este situația în care o replică efectuează operația și apoi se oprește înainte să
răspundă. Mecanismul de testare face exact acest lucru pentru apelul `cheese` :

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

Două reguli fac reîncercarea sigură:

- **Un nou JSON-RPC `id` la fiecare încercare.** Câmpul `id` asociază un răspuns doar
  cu cererea sa. Specificația impune ca valoarea să fie diferită de cea a oricărei cereri
  la care expeditorul încă așteaptă un răspuns și nu spune nimic despre faptul că operația
  a fost deja efectuată. SDK-ul alocă un `id` nou pentru fiecare încercare, așa că nu
  folosi `id` pentru a detecta duplicatele.
- **Aceeași cheie de operație pentru aceeași intenție.** `add_item` și
  `create_basket` impune o cheie de `operation_key`. Depozitul salvează fiecare cheie, per
  principal, împreună cu o amprentă a argumentelor și rezultatul, în aceeași
  tranzacție ca modificarea. O repetare cu aceleași argumente returnează rezultatul
  stocat cu `replayed: true`. O repetare cu *argumente* diferite este
  refuzată cu `Operation key already used for a different request`.

`client.py` Reîncercările sunt permise doar pentru instrumente cu acces doar la citire sau apeluri care poartă o cheie de operație.
Cheile și coșurile expiră, astfel încât depozitul rămâne limitat ca dimensiune.

## Corelează trasările între replici

Specificația rezervă câmpurile `traceparent`, `tracestate`, precum și `baggage` cheile
din [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
pentru W3C Trace Context. `client.py` trimite un singur ID de trasare pentru întreaga `cheese`
operație și un ID de span nou pentru fiecare încercare:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Distribuitorul de trafic înregistrează ID-ul de trasare pe care l-a redirecționat, iar fiecare replică scrie o linie
`tool_call` de jurnal JSON cu `trace_id`, `parent_span_id`, `jsonrpc_id`și
`operation_key`. În rezultatul așteptat, replica A a înregistrat încercarea care a efectuat operația,
iar replica B a înregistrat reluarea, ambele sub ID-ul de trasare
`ba68082fee58d280957fa593d06a6a0d`. Caută acel ID și vei găsi ambele spanuri.
Un `traceparent` malformat este ignorat, iar replica începe o trasare nouă.

Acest laborator scrie linii de jurnal în loc să exporte spanuri OpenTelemetry, astfel încât le
poți citi fără un colector. Numele câmpurilor corespund celor pe care le-ar
trimite un exportator.

## Măsoară latența, apelurile și operațiile din depozit

Tabelul latenței are câte un rând pentru fiecare proces al *replicii*, astfel încât o replică repornită
primește un rând nou:

- **Pornire, ms**: de la lansarea procesului până când acesta devine sănătos `/healthz`.
- **La rece, ms**: pentru prima cerere MCP procesată de acel proces.
- **La cald, p50 ms**: mediana celorlalte valori.
- **Cereri** și **operații în depozit**: numărate de client, de fiecare
  rută a replicii `/stats` și de liniile de jurnal. Testele verifică dacă toate cele
  trei valori coincid.

Acestea sunt măsurători loopback pe o singură mașină. Arată unde se consumă timpul,
de exemplu la pornirea interpretorului, dar nu reprezintă latența în cloud. Testele verifică
invariantele, nu pragurile de timp: ambele replici au procesat cereri, iar starea s-a păstrat.

## Estimează costul pe baza măsurătorilor

`cost_estimate.py` este o **estimare**, etichetată drept practică inginerească. Nu
este o factură, o listă de prețuri sau o cerință de protocol:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Cursul nu include prețuri, deoarece acestea se schimbă și depind de regiune și
monedă. Copiază `prices.example.json` în `prices.json`, completează prețurile unitare
de pe paginile de prețuri Azure menționate și rulează:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Estimarea folosește dimensiuni de vCPU și memorie care corespund `infra/main.bicep`. Aceasta
nu scade alocația lunară gratuită, deoarece aceasta este comună tuturor
aplicațiilor din abonamentul tău. Scalarea liniară supraestimează resursele de calcul pentru o aplicație ocupată și
le subestimează atunci când `minReplicas` menține replicile inactive pornite, așa că, dacă implementezi aplicația, compară estimarea
cu valorile reale.

## Fluxuri de lungă durată versus limitele platformelor de găzduire

Apelurile scurte de instrument se potrivesc pe aproape orice platformă de găzduire. Un `subscriptions/listen` flux este
diferit: este o singură cerere al cărei răspuns rămâne deschis.

| Întrebare | `subscriptions/listen` (Protocol) | Azure Container Apps | Azure Functions, declanșator HTTP |
| --- | --- | --- | --- |
| Cât poate dura o singură cerere? | Nu există o limită maximă la nivel de protocol. Fluxul rămâne deschis până când clientul îl anulează, serverul îl încheie sau transportul se închide. | Timpul-limită al cererii pentru [ingress este de 240 de secunde](https://learn.microsoft.com/azure/container-apps/ingress-overview). Ingress-ul Premium, care rulează pe un profil de încărcare dedicat facturat, adaugă un [timp-limită de inactivitate a cererii de 4–30 de minute](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (implicit 4). | O funcție cu declanșator HTTP trebuie să răspundă în [230 de secunde](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) în orice plan. După aceea, apelantul primește `502` în timp ce funcția continuă să ruleze. |
| Limită separată de execuție | Niciuna. | Nu există o limită per cerere în afara ingress-ului. Replicile rulează până când se reduc la zero. | Timp-limită pentru funcții: Consumption, 5 minute implicit și maximum 10. Flex Consumption, Premium și Dedicated: 30 de minute implicit. |
| Ce se întâmplă când fluxul se încheie în mod neașteptat? | Transportul [se închide fără un rezultat de finalizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Clientul se poate reconecta, trebuie să trimită din nou `subscriptions/listen` și ar trebui să preia starea curentă, deoarece notificările pierdute nu sunt redate. | Se aplică aceleași reguli de protocol. Reducerea numărului de replici sau o revizie nouă poate încheia și fluxurile deschise. | Se aplică aceleași reguli de protocol, dar situația apare mult mai des. |
| Potrivire pentru acest laborator | Nu este folosit. Instrumentele acestui laborator sunt apeluri scurte. | Potrivită pentru apeluri scurte. Fluxurile lungi necesită un client care se reconectează și preia din nou datele. | Apelurile scurte sunt potrivite. Un flux de ascultare de lungă durată nu se încadrează în limita HTTP. |

Limitele platformei de găzduire sunt fapte tehnice. Decizia de a accepta reconectări frecvente este o
practică inginerească, nu o cerință de protocol. Nu s-a verificat dacă limita de 240 de secunde pentru
Container Apps întrerupe un flux care continuă să trimită evenimente
în acest caz. Testează în propria implementare înainte de a te baza pe acest comportament.

## Opțional: implementează în Azure Container Apps cu un buget limitat

> [!IMPORTANT]
> **IMPLEMENTARE NEVERIFICATĂ.** Autorii cursului au compilat și au verificat lint-ul pentru
> `infra/main.bicep` cu Bicep CLI 0.49.2, dar nu au construit imaginea și nici nu au
> implementați-l. Pașii creează resurse facturabile: un registru Basic de
> containere, un cont de stocare și un
> spațiu de lucru Log Analytics și o aplicație container. Un buget trimite alerte, dar nu oprește cheltuielile, iar datele privind costurile
> pot avea o întârziere de 8–24 de ore. Ștergeți toate resursele când terminați.

`infra/main.bicep` menține implementarea la o scară redusă:

- `minReplicas: 0` în mod implicit, astfel încât aplicația [se scalează la zero](https://learn.microsoft.com/azure/container-apps/scale-app)
  și nu generează costuri de utilizare când este inactivă.
- `maxReplicas: 2`, maximul permis de șablon.
- Afinitatea sesiunii `none`, modul cu o singură revizie și 0,25 vCPU cu 0,5 GiB per
  replică.
- O limită zilnică pentru ingerarea datelor în Log Analytics și o perioadă de păstrare de 30 de zile.
- Un buget lunar cu alerte la 50% și 90% din costul real și la 100% din
  costul estimat.
- Imaginea preluată folosind o identitate gestionată și tokenuri bearer aleatorii transmise ca
  secret. Serverul refuză să pornească în afara adresei loopback cu tokenurile
  fixture publice.

> [!WARNING]
> Șablonul montează fișierul SQLite dintr-o partajare Azure Files. Astfel,
> exercițiul are o singură componentă mobilă, însă SQLite pe un sistem de fișiere de rețea este
> sigur doar în condiții de concurență redusă, conform
> [propriilor recomandări SQLite](https://www.sqlite.org/useovernet.html). Pentru trafic
> real, utilizați același contract de stocare într-o bază de date gestionată.

Implementați cu PowerShell 7 și Azure CLI. `az acr build` creează imaginea în
Azure, deci nu aveți nevoie de Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Scriptul afișează URL-ul MCP și setează `TWO_REPLICAS_TOKEN` și
`TWO_REPLICAS_BOB_TOKEN` în sesiunea PowerShell, fără să le afișeze.

Pentru a măsura două replici calde, măriți limita minimă doar pe durata măsurătorilor:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Pentru a măsura o pornire la rece, așteptați până când aplicația s-a scalat la zero. Scalarea în jos
are loc după o perioadă de răcire, așa că verificați cu
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Apoi rulați din nou clientul. Prima sa solicitare include pornirea replicii.

Numele replicilor provin din variabila de `CONTAINER_APP_REPLICA_NAME` mediu.
Operațiunile de stocare și corelarea urmelor provin din
[jurnalele consolei din Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Măsurați costul real în portalul Azure: deschideți **Gestionarea costurilor** > **Analiza
costurilor**, setați domeniul la grupul de resurse, grupați după **Contor**, și utilizați
granularitatea zilnică. Comparați rezultatul cu `cost_estimate.py` rezultatul și ajustați
ipotezele. Așteptați o zi pentru ca datele să ajungă.

Ștergeți toate resursele:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

A doua comandă afișează `false` după finalizarea ștergerii.

## Verificare

Rulați testele din `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Rezultatul așteptat: `7 passed`. Fiecare test pornește propria pereche de replici, astfel încât
suita durează un minut sau două. Adăugați `-s` pentru a vedea tabelul latențelor.

| Criteriu | Test |
| --- | --- |
| Apelurile alternează între două procese, iar un handle de la o replică funcționează pe cealaltă fără antet de sesiune | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Un alt principal este refuzat pe ambele replici, iar o solicitare fără token primește `401` | `test_other_principal_is_denied_on_either_replica` |
| Opriți replica ce a creat un handle, continuați pe cealaltă, reporniți-o și citiți aceeași stare pe ambele; accesul lui bob este în continuare refuzat | `test_recycling_a_replica_preserves_authorized_state` |
| O cădere după confirmarea tranzacției este reîncercată cu un nou mesaj JSON-RPC `id` și aceeași cheie de operațiune, fără elemente duplicate; reutilizarea cheii cu argumente diferite este refuzată | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Un singur ID de urmă leagă echilibratorul de încărcare și ambele replici; o solicitare malformată `traceparent` începe o urmă nouă | `test_traceparent_correlates_spans_across_replicas` |
| Latențele la rece și la cald, solicitările per replică și operațiunile de stocare sunt măsurate, numărate în trei moduri și incluse într-o estimare etichetată | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| O replică legată la o adresă din afara loopback refuză tokenurile fixture publice | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Verificați-vă cunoștințele:

- De ce poate echilibratorul de încărcare să comute la o altă replică în cazul unei erori de conexiune, dar nu după ce a
  trimis solicitarea?
- Ce ar putea merge prost dacă reîncercarea ar reutiliza cheia de operațiune, dar ar schimba
  elementul?
- Care valori din tabel s-ar schimba în Azure și care ar rămâne
  aceleași?

## Proveniența surselor

Specificație (2026-07-28):

- [Caracterul fără stare](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  și [`_meta` contextul urmei](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Transport HTTP cu streaming](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Abonamente și anulare](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK-ul Python `mcp==2.3.0`
([versiune](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, și `streamable_http_app()` cu
  `stateless_http=True` și `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` transmite `_meta`, inclusiv
  `traceparent`: `src/mcp/server/mcpserver/context.py` și
  `src/mcp/server/context.py`.
- Un nou mesaj JSON-RPC `id` pentru fiecare solicitare: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Un `502` de la echilibratorul de încărcare apare ca `MCPError` cu codul `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, pe Microsoft Learn:

- [Prezentare generală a intrării](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [afinitatea sesiunii](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  și [setările de intrare ale mediului](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Reguli de scalare și limite pentru replici](https://learn.microsoft.com/azure/container-apps/scale-app),
  [sonde de verificare a stării de sănătate](https://learn.microsoft.com/azure/container-apps/health-probes),
  și [montări de stocare Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Facturare și alocație gratuită](https://learn.microsoft.com/azure/container-apps/billing)
  și [variabile de mediu integrate](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Limite de timp pentru Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  și [limite pentru declanșatoarele HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Creați bugete](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  și [limita zilnică Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Prețuri: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), și
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Autorii cursului au compilat și verificat cu linterul `infra/main.bicep` (Bicep CLI 0.49.2,
fără avertismente) și au analizat `infra/deploy.ps1` fără erori. Nu au fost verificate: o
implementare a șablonului, compilarea imaginii, executarea scriptului de implementare,
blocarea SQLite pe Azure Files, ștergerea bugetului, interogările KQL, costul real
și modul în care Container Apps sau Functions gestionează un flux `subscriptions/listen`
de lungă durată.

## Ce urmează

Reveniți la [laboratorul 10, strategii de implementare](../README.md), sau citiți
[scalarea unei aplicații MCP fără stare](../../../05-AdvancedTopics/mcp-scaling/README.md)
pentru modele de utilizare în producție.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->