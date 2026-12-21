# Rulați același apel pe două replici reale

> Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Acest modul opțional extinde [laboratorul 10, strategii de implementare](../README.md). Începeți
două servere MCP ca procese separate ale sistemului de operare, puneți un proxy round-robin
în fața lor și le oferiți un depozit comun. Apoi defectați intenționat unul dintre ele
și verificați că apelantul nu observă.

Gândiți-vă la un garderobă cu doi însoțitori și un singur suport. Numărul de pe tichet este
pe suport, nu în memoria unui însoțitor, așa că oricare dintre ei vă poate lua
haina. Însoțitorul verifică totuși că tichetul vă aparține. Dacă unul dintre ei
ia o pauză, celălalt continuă să lucreze de la același suport.

Rezervați 45–60 de minute pentru partea locală. Partea Azure este opțională.

## Ce veți învăța

- De ce un server din 2026-07-28 nu are nevoie de afinitate de sesiune și ce o înlocuiește.
- Cum un identificator emis de server rămâne asociat apelantului care l-a creat, pe
  fiecare replică.
- Cum să reîncercați în siguranță când o replică se oprește după ce confirmă tranzacția: un nou mesaj JSON-RPC
  `id`, aceeași cheie de operație a aplicației și niciun efect secundar duplicat.
- Cum un `traceparent` W3C `_meta` permite reunirea span-urilor din diferite
  replici.
- Cum să măsurați latența la rece și la cald, apelurile per replică și operațiile
  din depozit, apoi să transformați numărătorile într-o estimare a *costului*.
- De ce un `subscriptions/listen` flux de lungă durată și limitele de timp pentru serverless trag în
  direcții diferite.

## Cerințe preliminare

- Parcurgeți [cererile fără stare și identificatorii expliciți](../../../03-GettingStarted/17-stateless-core/README.md).
  Acest laborator mută replicile dintr-un singur proces în procese reale.
- Citiți [abonamente și evenimente de modificare](../../../03-GettingStarted/19-subscriptions/README.md)
  pentru tabelul comparativ de mai târziu din acest laborator.
- CPython 3.13.17 (versiunea țintă a cursului) și `mcp==2.3.0`. Rulările înregistrate
  de mai jos au folosit CPython 3.13.14 pe Windows.
- Nu sunt necesare Docker, un cont cloud, un API de model sau date de autentificare pentru partea locală.

## Cum se îmbină componentele dispozitivului de testare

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
| `server.py` | O replică. HTTP Streamable fără stare `MCPServer` cu răspunsuri JSON. Instrumentele `create_basket`, `add_item`, și `view_basket`. Asociază un token bearer unui principal, adaugă `x-replica` și `x-replica-pid` antetele răspunsului și expune `/healthz`. |
| `balancer.py` | Un proxy invers mic, de tip round-robin. Nu fixează niciodată un apelant la o replică. Dacă nu se poate conecta, încearcă următoarea replică. Dacă o replică se oprește după trimiterea cererii, returnează `502` cu `x-upstream-error: after-send`, deoarece nu poate ști dacă instrumentul a confirmat tranzacția. |
| `fleet.py` | Pornește ambele replici și echilibrorul de sarcină pe porturi loopback efemere, așteaptă `/healthz` cu o limită de timp și oprește sau repornește o replică. |
| `client.py` | Rulează scenariul, înregistrează ce replică a gestionat fiecare cerere, reîncearcă în siguranță și afișează măsurătorile. |
| `cost_estimate.py` | Transformă numărătorile măsurate într-o estimare a costurilor, cu etichete. |
| `test_two_replicas.py` | Șapte teste care demonstrează invariantele. |
| `Dockerfile`, `../infra/` | Implementare opțională în Azure Container Apps. Nu a fost rulată de autorii cursului. |

Echilibrorul de sarcină este un proces separat, nu un mecanism round-robin de partea clientului. O
buclă de partea clientului ar putea selecta singură replicile, dar atunci clientul
ar cunoaște replicile, iar tocmai acest lucru este ascuns de un echilibror real de sarcină. Cu un proxy,
clientul vede un singur URL, la fel ca în Azure.

## Rulați

Din rădăcina depozitului:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Pe macOS sau Linux, folosiți `python3` dacă `python` nu se află în calea de căutare.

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

Fiecare `[A#9:502 -> B#10:200]` jurnal de parcurs enumeră replica, mesajul JSON-RPC `id`și
starea HTTP pentru fiecare încercare. Codul de ieșire Windows pentru un proces oprit este
`1`. Codul de ieșire `70` provine din cârligul de testare care blochează o replică după ce aceasta
confirmă tranzacția.

## De ce nu este necesară afinitatea de sesiune

Specificația definește MCP ca protocol fără stare. În
[Statelessness](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
serverele **NU AR TREBUI SĂ** solicite unui client să reutilizeze aceeași conexiune sau același
proces, iar starea care se extinde peste mai multe cereri **TREBUIE** să fie referită printr-un
identificator explicit pe care clientul îl trimite la fiecare cerere. Transportul
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
a eliminat sesiunile la nivel de protocol, așa că nu există niciun `Mcp-Session-Id` după care să se poată face rutarea.

Astfel, codul dvs. are două sarcini:

1. **Păstrați starea în afara procesului.** Ambele replici deschid același fișier SQLite.
   Fiecare apel de instrument deschide propria tranzacție scurtă, iar scrierile folosesc
   `BEGIN IMMEDIATE`, astfel încât cele două procese să nu intercaleze niciodată o scriere pe jumătate.
2. **Autorizați fiecare utilizare a unui identificator.** `create_basket` returnează un
   imprevizibil `basket_id`, iar depozitul înregistrează principalul căruia îi aparține
   acesta. `view_basket` și `add_item` caută coșul *și* proprietarul. bob
   primește același `Basket unavailable` răspuns pentru coșul altcuiva ca pentru un
   coș care nu există, astfel încât eroarea nu confirmă că identificatorul este
   real.

Deoarece ambele sarcini sunt gestionate de cod și date, setarea Azure Container Apps pentru
[afinitatea de sesiune](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
rămâne la valoarea implicită, `none`.

## Reciclați o replică și păstrați starea

`fleet.kill("A")` încheie procesul replicii A. Încercarea de conectare a echilibrorului de sarcină
eșuează, așa că acesta trimite cererea către B, care citește coșul din depozit.
`fleet.restart("A")` pornește un proces nou cu un ID de proces nou și un
port nou, iar echilibrorul de sarcină primește noua adresă. A repornită deservește apoi un
coș a cărui creare nu a văzut-o niciodată. Aceasta este proprietatea de scalare orizontală: nicio replică
nu deține nimic.

## Reîncercați fără a duplica efectele secundare

Defecțiunea periculoasă apare când o replică confirmă tranzacția, apoi se oprește înainte să
răspundă. Cârligul de testare face exact acest lucru pentru apelul `cheese` :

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

- **Un mesaj JSON-RPC nou `id` pentru fiecare încercare.** Câmpul `id` asociază doar un răspuns
  cu cererea sa. Specificația impune ca acesta să fie diferit de orice cerere
  pentru care expeditorul încă așteaptă un răspuns și nu spune nimic despre faptul că operația
  a avut deja loc. SDK-ul alocă un `id` nou la fiecare încercare, așadar nu
  folosiți `id` pentru a detecta duplicatele.
- **Aceeași cheie de operație pentru aceeași intenție.** `add_item` și
  `create_basket` impuneți o `operation_key`. Depozitul salvează fiecare cheie, pentru fiecare
  principal, împreună cu o amprentă a argumentelor și a rezultatului, în aceeași
  tranzacție cu modificarea. O repetare cu aceleași argumente returnează
  rezultatul salvat cu `replayed: true`. O repetare cu *argumente* diferite este
  refuzată cu `Operation key already used for a different request`.

`client.py` Reîncercările se aplică numai instrumentelor cu acces doar pentru citire sau apelurilor care au o cheie de operație.
Cheile și coșurile expiră, astfel încât depozitul rămâne limitat ca dimensiune.

## Corelați trasările între replici

Specificația rezervă `traceparent`, `tracestate`, iar `baggage` cheile
din [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
pentru W3C Trace Context. `client.py` trimite un singur ID de trasare pentru întreaga `cheese`
operație și un ID de span nou pentru fiecare încercare:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Echilibrorul de sarcină înregistrează ID-ul de trasare pe care l-a redirecționat, iar fiecare replică scrie o linie de jurnal JSON
`tool_call` cu `trace_id`, `parent_span_id`, `jsonrpc_id`, și
`operation_key`. În rezultatul așteptat, replica A a înregistrat încercarea confirmată
iar replica B a înregistrat reluarea, ambele sub trasarea
`ba68082fee58d280957fa593d06a6a0d`. Căutați acel ID și veți găsi ambele span-uri.
Un `traceparent` malformat este ignorat, iar replica începe o trasare nouă.

Acest laborator scrie linii de jurnal în loc să exporte span-uri OpenTelemetry, astfel încât le puteți
citi fără un colector. Numele câmpurilor corespund celor pe care le-ar trimite un
exportator.

## Măsurați latența, apelurile și operațiile din depozit

Tabelul latenței are câte un rând pentru fiecare proces al *replicii*, astfel încât o replică repornită
primește un rând nou:

- **Pornire, ms**: de la lansarea procesului până când acesta devine `/healthz`.
- **La rece, ms**: prima cerere MCP gestionată de procesul respectiv.
- **P50 la cald, ms**: mediana celorlalte.
- **Cereri** și **operații din depozit**: numărate de client, de fiecare
  rută a replicii `/stats` și de liniile de jurnal. Testele verifică dacă cele
  trei valori coincid.

Acestea sunt măsurători loopback efectuate pe un singur computer. Arată unde se consumă timpul,
de exemplu la pornirea interpretorului, dar nu reprezintă latența din cloud. Testele verifică
invariantele, nu pragurile de timp: ambele replici au gestionat cereri, iar starea s-a păstrat.

## Estimați costul pe baza măsurătorilor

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
monedă. Copiați `prices.example.json` în `prices.json`, completați prețurile unitare
din paginile de prețuri Azure asociate și rulați:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Estimarea folosește dimensiuni vCPU și de memorie care corespund cu `infra/main.bicep`. Nu
scade alocația gratuită lunară, deoarece aceasta este partajată de toate aplicațiile
din abonamentul dvs. Scalarea liniară supraestimează resursele de calcul pentru o aplicație ocupată și
le subestimează atunci când `minReplicas` menține în funcțiune replici inactive, așadar comparați estimarea
cu valori reale dacă faceți implementarea.

## Fluxuri de lungă durată și limitele de găzduire

Apelurile scurte de instrumente se potrivesc aproape oricărei gazde. Un `subscriptions/listen` flux
este diferit: este o singură cerere al cărei răspuns rămâne deschis.

| Întrebare | `subscriptions/listen` (Protocol) | Azure Container Apps | Azure Functions, declanșator HTTP |
| --- | --- | --- | --- |
| Cât poate dura o singură cerere? | Protocolul nu impune o durată maximă. Fluxul rămâne deschis până când clientul îl anulează, serverul îl încheie sau transportul se închide. | Timpul de expirare al cererii pentru [ingress este de 240 de secunde](https://learn.microsoft.com/azure/container-apps/ingress-overview). Ingress-ul Premium, care rulează pe un profil de încărcare dedicat cu tarifare, adaugă un [timp de expirare a cererii inactive de 4–30 de minute](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (implicit 4). | O funcție cu declanșator HTTP trebuie să răspundă în [230 de secunde](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) în orice plan. După aceea, apelantul primește `502` în timp ce funcția continuă să ruleze. |
| Limită de execuție separată | Niciuna. | Niciuna per cerere, în afară de ingress. Replicile rulează până când sunt reduse la zero. | Timpul de expirare al funcției: Consumption, 5 minute în mod implicit și maximum 10. Flex Consumption, Premium și Dedicated: 30 de minute în mod implicit. |
| Ce se întâmplă când fluxul se încheie pe neașteptate? | Transportul [se închide fără un rezultat de finalizare](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Clientul se poate reconecta, trebuie să trimită `subscriptions/listen` din nou și ar trebui să preia starea curentă, deoarece notificările omise nu sunt retransmise. | Aceleași reguli de protocol. Și reducerea la zero sau o revizie nouă poate încheia fluxurile deschise. | Aceleași reguli de protocol, întâlnite mult mai des. |
| Potrivire pentru acest laborator | Nu este folosit. Instrumentele acestui laborator sunt apeluri scurte. | Potrivit pentru apeluri scurte. Fluxurile lungi necesită un client care se reconectează și preia din nou starea. | Apelurile scurte se potrivesc. Un flux de ascultare de lungă durată nu se încadrează în limita HTTP. |

Limitele de găzduire sunt caracteristici ale platformei. Decizia de a accepta reconectări frecvente este
o practică inginerească, nu o cerință de protocol. Nu este verificat aici dacă limita de 240 de secunde din
Container Apps întrerupe un flux care continuă să trimită evenimente.
Testați acest lucru în propria implementare înainte de a vă baza pe el.

## Opțional: implementați în Azure Container Apps cu un buget limitat

> [!IMPORTANT]
> **IMPLEMENTARE NEVERIFICATĂ.** Autorii cursului au compilat și au verificat lint-ul pentru
> `infra/main.bicep` cu Bicep CLI 0.49.2, dar nu au creat imaginea și nu au
> implementați-l. Pașii creează resurse facturabile: un registru de containere Basic,
> un cont de stocare, un spațiu de lucru Log Analytics și o aplicație container.
> Un buget trimite alerte, dar nu oprește cheltuielile, iar datele despre costuri
> pot întârzia cu 8–24 de ore. Ștergeți toate resursele când terminați.

`infra/main.bicep` menține implementarea restrânsă:

- `minReplicas: 0` în mod implicit, astfel încât aplicația [se scalează la zero](https://learn.microsoft.com/azure/container-apps/scale-app)
  și nu generează costuri de utilizare când este inactivă.
- `maxReplicas: 2`, maximul permis de șablon.
- Afinitatea sesiunii `none`, modul cu o singură revizie și 0,25 vCPU cu 0,5 GiB per
  replică.
- O limită zilnică de ingestie Log Analytics și o perioadă de păstrare de 30 de zile.
- Un buget lunar, cu alerte la 50% și 90% din costul real și la 100% din costul
  estimat.
- Imaginea descărcată folosind o identitate gestionată și tokenurile bearer aleatorii transmise ca
  secret. Serverul refuză să pornească în afara loopback-ului cu tokenurile fixture publice
  ale fixture-ului.

> [!WARNING]
> Șablonul montează fișierul SQLite dintr-o partajare Azure Files. Astfel,
> exercițiul are o singură componentă mobilă, însă SQLite peste un sistem de fișiere de rețea este
> sigur doar pentru concurență redusă, conform
> [recomandărilor proprii SQLite](https://www.sqlite.org/useovernet.html). Pentru
> trafic real, puneți același contract de stocare într-o bază de date gestionată.

Implementați cu PowerShell 7 și Azure CLI. `az acr build` construiește imaginea în
Azure, așa că nu aveți nevoie de Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Scriptul afișează URL-ul MCP și setează `TWO_REPLICAS_TOKEN` și
`TWO_REPLICAS_BOB_TOKEN` în sesiunea PowerShell, fără să le afișeze.

Pentru a măsura două replici active, măriți valoarea minimă doar pe durata măsurătorilor:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Pentru a măsura o pornire la rece, așteptați până când aplicația s-a scalat la zero. Scalarea în jos
are loc după o perioadă de așteptare, așa că verificați cu
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Apoi rulați din nou clientul. Prima sa solicitare include pornirea replicii.

Numele replicilor provin din variabila de `CONTAINER_APP_REPLICA_NAME` mediu.
Operațiile de stocare și corelarea urmăririi provin din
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
costurilor**, setați domeniul de aplicare la grupul de resurse, grupați după **contor**, și utilizați
granularitatea zilnică. Comparați cu rezultatul `cost_estimate.py` și ajustați
ipotezele. Așteptați o zi până când sosesc datele.

Ștergeți toate resursele:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

A doua comandă afișează `false` când ștergerea se încheie.

## Verificare

Rulați testele din `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Rezultatul așteptat: `7 passed`. Fiecare test pornește propria pereche de replici, așa că
suita durează un minut sau două. Adăugați `-s` pentru a vedea tabelul latențelor.

| Criteriu | Test |
| --- | --- |
| Apelurile alternează între două procese, iar un handle de la o replică funcționează pe cealaltă fără antet de sesiune | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Un alt principal este refuzat pe ambele replici, iar o solicitare fără token primește `401` | `test_other_principal_is_denied_on_either_replica` |
| Opriți replica ce a creat un handle, continuați să lucrați pe cealaltă, reporniți-o și citiți aceeași stare pe ambele; bob este în continuare refuzat | `test_recycling_a_replica_preserves_authorized_state` |
| O cădere după commit este reîncercată cu un nou JSON-RPC `id` și aceeași cheie de operație, fără element duplicat; reutilizarea cheii cu argumente diferite este refuzată | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Un singur ID de urmărire leagă balancerul și ambele replici; o solicitare `traceparent` malformată începe o urmărire nouă | `test_traceparent_correlates_spans_across_replicas` |
| Latența la rece și la cald, solicitările per replică și operațiile de stocare sunt măsurate, numărate în trei moduri și incluse într-o estimare etichetată | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| O replică legată în afara loopback-ului refuză tokenurile fixture publice | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Verificați-vă cunoștințele:

- De ce poate balancerul să comute la o eroare de conexiune, dar nu și după ce a
  trimis solicitarea?
- Ce ar merge prost dacă reîncercarea ar reutiliza cheia de operație, dar ar schimba
  elementul?
- Care valori din tabel s-ar schimba în Azure și care ar rămâne
  la fel?

## Proveniența surselor

Specificație (2026-07-28):

- [Fără stare](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  și [`_meta` contextul urmăririi](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Transport HTTP cu streaming](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Abonamente și anulare](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK Python `mcp==2.3.0`
([versiune](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, și `streamable_http_app()` cu
  `stateless_http=True` și `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` conține informațiile de `_meta`ale clientului, inclusiv
  `traceparent`: `src/mcp/server/mcpserver/context.py` și
  `src/mcp/server/context.py`.
- Un nou mesaj JSON-RPC `id` pentru fiecare solicitare: `src/mcp/shared/jsonrpc_dispatcher.py`.
- O `502` de la balancer este transmisă ca `MCPError` cu codul `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, în Microsoft Learn:

- [Prezentare generală a intrării](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [afinitate de sesiune](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  și [setări de intrare pentru mediu](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Reguli de scalare și limite pentru replici](https://learn.microsoft.com/azure/container-apps/scale-app),
  [sonde de stare](https://learn.microsoft.com/azure/container-apps/health-probes),
  și [montări de stocare Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Facturare și credit gratuit](https://learn.microsoft.com/azure/container-apps/billing)
  și [variabile de mediu încorporate](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Limitele de timp pentru Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  și [limitele declanșatoarelor HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Crearea bugetelor](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  și [limita zilnică Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Prețuri: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), și
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Autorii cursului au compilat și au verificat cu linterul `infra/main.bicep` (Bicep CLI 0.49.2,
fără avertismente) și au analizat `infra/deploy.ps1` fără erori. Nu au fost verificate: o
implementare a șablonului, construirea imaginii, rularea scriptului de implementare,
blocarea SQLite pe Azure Files, ștergerea bugetului, interogările KQL, costul real
și modul în care Container Apps sau Functions gestionează un `subscriptions/listen`
flux de date de durată.

## Ce urmează

Reveniți la [laboratorul 10, strategii de implementare](../README.md), sau citiți despre
[scalarea unei aplicații MCP fără stare](../../../05-AdvancedTopics/mcp-scaling/README.md)
pentru modele de producție.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->