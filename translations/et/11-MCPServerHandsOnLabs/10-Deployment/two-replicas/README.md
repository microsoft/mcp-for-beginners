# Käivita sama päring kahel päris replikaal

> See õppetund käsitleb [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See valikaine laiendab [laborit 10 „Juurutusstrateegiad“](../README.md). Alustad
kahe MCP-serveriga, mis töötavad eraldi operatsioonisüsteemi protsessidena, seadistad nende ette round-robin-puhverserveri
ja annad neile ühise andmesalvesti. Seejärel peatad ühe neist
tahtlikult ja kontrollid, et päringu tegija seda ei märkaks.

Mõtle riidehoidule, kus on kaks teenindajat ja üks nagi. Sinu numbriga sedel on
nagi küljes, mitte teenindaja mälus, nii et kumbki teenindaja saab su
mantli kätte anda. Teenindaja kontrollib siiski, et sedel kuulub sulle. Kui üks teenindaja
läheb pausile, jätkab teine tööd sama nagi juures.

Arvesta kohaliku osa jaoks 45–60 minutiga. Azure'i osa on valikuline.

## Mida õpid

- Miks 2026-07-28 server ei vaja seansiafiinsust ja mis selle asemel kasutusel on.
- Kuidas serveri väljastatud tunnus jääb seotuks selle loonud päringu tegijaga
  igas replikaas.
- Kuidas ohutult uuesti proovida, kui replika sureb pärast toimingu kinnitamist: uus JSON-RPC
  `id`, sama rakenduse toimingu võti ja kõrvalmõju dubleerimise vältimine.
- Kuidas W3C `traceparent` päises `_meta` saab ühendada eri
  replikate span'e.
- Kuidas mõõta külma ja sooja latentsust, päringuid replika kohta ja andmesalvesti
  toiminguid ning teisendada loendused kulu *hinnanguks*.
- Miks pika `subscriptions/listen` voo ja serverless-keskkonna ajalimiidid tõmbavad
  eri suundades.

## Eeldused

- Läbi [olekuta päringute ja selgesõnaliste tunnuste](../../../03-GettingStarted/17-stateless-core/README.md).
  Selles laboris viiakse protsessisisesed replikad eraldi päris protsessidesse.
- Loe läbi [tellimused ja muudatuste sündmused](../../../03-GettingStarted/19-subscriptions/README.md)
  võrdlustabeli jaoks, mis on selles laboris hiljem.
- CPython 3.13.17 (kursuse sihtversioon) ja `mcp==2.3.0`. Salvestatud käivitused
  kasutasid allpool Windowsis CPython 3.13.14.
- Kohaliku osa jaoks pole vaja Dockerit, pilvekontot, mudeli API-t ega mandaate.

## Kuidas testkeskkond kokku sobib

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

| Fail | Roll |
| --- | --- |
| `server.py` | Üks replika. Olekuta Streamable HTTP `MCPServer` JSON-vastustega. Tööriistad `create_basket`, `add_item`, ja `view_basket`. Seob bearer-tokeni principaliga, lisab `x-replica` ja `x-replica-pid` vastuse päiseid ning pakub `/healthz`. |
| `balancer.py` | Väike round-robin-pöördpuhverserver. See ei seo päringu tegijat kunagi kindla replikaga. Kui ühenduse loomine ei õnnestu, proovib see järgmist replikat. Kui replika sureb pärast päringu saatmist, tagastab see `502` koos `x-upstream-error: after-send`-ga, sest see ei saa teada, kas tööriist jõudis toimingu kinnitada. |
| `fleet.py` | Käivitab mõlemad replikad ja koormusjaoturi ajutistel loopback-portidel, ootab `/healthz` tähtajaga ning lõpetab või taaskäivitab replika. |
| `client.py` | Käivitab stsenaariumi, salvestab, milline replika iga päringu teenindas, proovib ohutult uuesti ja prindib mõõtmistulemused. |
| `cost_estimate.py` | Teisendab mõõdetud loendused märgistatud kuluhinnanguks. |
| `test_two_replicas.py` | Seitse testi, mis tõestavad invariandid. |
| `Dockerfile`, `../infra/` | Valikuline Azure Container Appsi juurutus. Kursuse autorid seda ei käivitanud. |

Koormusjaotur on eraldi protsess, mitte kliendipoolne round-robin. Kliendipoolne
tsükkel võiks replikad ise valida, kuid siis teaks klient replikatest,
mida päris koormusjaotur just varjab. Puhverserveriga näeb klient
ühte URL-i, nagu Azure'is.

## Käivita

hoidla juurkataloogist:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS-is või Linuxis kasuta käsku `python3` kui `python` pole sinu PATH-is.

### Oodatav väljund

Protsessi ID-d, pordid, trace ID-d ja ajad on igal käivitusel erinevad. Replika
järjekord võib alata väärtusega `B`. See on salvestatud käivitusest:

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

Iga `[A#9:502 -> B#10:200]` jälg loetleb replika, JSON-RPC `id`ja
iga katse HTTP-oleku. Windowsis on lõpetatud protsessi väljumiskood
`1`. Väljumiskood `70` pärineb testikonksust, mis paneb replika pärast toimingu
kinnitamist kokku jooksma.

## Miks seansiafiinsust pole vaja

Spetsifikatsioon määratleb MCP olekuta protokollina. Jaotises
[Olekutus](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
serverid **EI TOHIKS** nõuda, et klient kasutaks uuesti sama ühendust või
protsessi, ning päringute vahel püsiv olek **PEAB** olema viidatud selgesõnalise
tunnusega, mille klient igas päringus kaasa saadab. Protokolli
[Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
eemaldas protokollitaseme seansid, seega pole marsruutimiseks vaja `Mcp-Session-Id` tunnust.

Sinu kood peab seega tegema kaks asja:

1. **Hoia olek väljaspool protsessi.** Mõlemad replikad avavad sama SQLite-faili.
   Iga tööriistakutse avab oma lühikese tehingu ja kirjutamisel kasutatakse
   `BEGIN IMMEDIATE`, nii et kaks protsessi ei saa kunagi kirjutamise poolikuid osi vaheldumisi teha.
2. **Autoriseeri tunnuse iga kasutuskord.** `create_basket` tagastab ettearvamatu
   tunnuse `basket_id`ning andmesalvesti talletab selle omaniku principal'i
   . `view_basket` ja `add_item` otsivad korvi *ja* omaniku. bob
   saab sama `Basket unavailable` vastuse kellegi teise korvi kohta nagu sellise
   korvi kohta, mida pole olemas, nii et veateade ei kinnita, kas tunnus on
   päris.

Kuna mõlemad ülesanded on lahendatud koodis ja andmetes, jääb Azure Container Appsi seade
[seansiafiinsus](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
vaikeväärtusele, `none`.

## Taaskäivita replika ja säilita olek

`fleet.kill("A")` lõpetab replika A protsessi. Koormusjaoturi ühenduskatse
ebaõnnestub, mistõttu saadab see päringu B-le, mis loeb korvi andmesalvestist.
`fleet.restart("A")` käivitab uue protsessi uue protsessi ID ja uue
pordiga ning koormusjaoturile antakse teada uus aadress. Taaskäivitatud A teenindab seejärel
korvi, mille loomist ta ise ei näinud. See on skaleerimise omadus: ükski replika
ei oma midagi.

## Proovi uuesti ilma kõrvalmõju dubleerimata

Ohtlik rike tekib siis, kui replika kinnitab toimingu, kuid sureb enne, kui
vastab. Testikonks teeb seda täpselt `cheese` kutse puhul:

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

Kaks reeglit muudavad uuesti proovimise ohutuks:

- **Uus JSON-RPC `id` iga katse jaoks.** Väli `id` seob vastuse üksnes
  selle päringuga. Spetsifikatsioon nõuab, et see erineks kõigist päringutest, millele
  saatja veel vastust ootab, kuid see ei ütle midagi selle kohta, kas töö
  on juba tehtud. SDK eraldab igaks katseks uue `id` väärtuse, seega ära
  kasuta `id` dubleerimise tuvastamiseks.
- **Sama toimingu võti sama kavatsuse jaoks.** `add_item` ja
  `create_basket` nõuavad `operation_key`toimingu võtit. Andmesalvesti salvestab iga võtme principal'i kohta koos
  argumentide sõrmejälje ja tulemusega, muudatusega samas
  tehingus. Korduspäring samade argumentidega tagastab
  salvestatud tulemuse, millel on `replayed: true`. Korduspäring *teistsuguste* argumentidega
  lükatakse tagasi veaga `Operation key already used for a different request`.

`client.py` Proovib uuesti ainult kirjutuskaitstud tööriistu või toimingu võtmega kutseid.
Võtmed ja korvid aeguvad, nii et andmesalvesti maht jääb piiratuks.

## Seosta jäljed eri replikate vahel

Spetsifikatsioon reserveerib `traceparent`, `tracestate`ja `baggage` võtmed
jaotises [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Contexti jaoks. `client.py` saadab kogu `cheese`
toimingu jaoks ühe trace ID ja iga katse jaoks uue span ID:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Koormusjaotur logib edastatud trace ID ning iga replika kirjutab JSON-
`tool_call` logirea koos `trace_id`, `parent_span_id`, `jsonrpc_id`ja
`operation_key`-ga. Oodatavas väljundis logis replika A kinnitatud
katse ja replika B taasesituse sama trace'i all
`ba68082fee58d280957fa593d06a6a0d`. Otsi seda ID-d ja leiad mõlemad span'id.
Vigane `traceparent` ignoreeritakse ning replika alustab uut trace'i.

See labor kirjutab logiridu, mitte ei ekspordi OpenTelemetry span'e, nii et neid
saab lugeda ilma kogujata. Väljade nimed vastavad sellele, mida
eksportija saadaks.

## Mõõda latentsust, päringuid ja andmesalvesti toiminguid

Latentsustabelis on iga replika *protsessi*, kohta üks rida, nii et taaskäivitatud replika
saab uue rea:

- **Käivitusaeg ms**: protsessi käivitamisest kuni terve `/healthz`.
- **Külm ms**: esimese selle protsessi teenindatud MCP-päringuni.
- **Soe p50 ms**: ülejäänud päringute mediaan.
- **Päringud** ja **andmesalvesti toimingud**: loendab klient, iga replika
  marsruut `/stats` ja logiread. Testid kontrollivad, et kõik
  kolm loendust kattuvad.

Need on ühe masina loopback-mõõtmised. Need näitavad, kuhu aeg kulub,
näiteks interpretaatori käivitamisele, kuid ei mõõda pilve latentsust. Testid kontrollivad
invariante, mitte ajapiiranguid: mõlemad replikad teenindasid päringuid ja olek säilis.

## Hinda kulu mõõtmistulemuste põhjal

`cost_estimate.py` on **hinnang**, mis on märgistatud inseneripraktikana. See
ei ole arve, hinnakiri ega protokollinõue:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Kursus ei sisalda hindu, sest need muutuvad ja sõltuvad piirkonnast ning
valuutast. Kopeeri `prices.example.json` faili `prices.json`, sisesta ühiku
hinnad lingitud Azure'i hinnakirjade lehtedelt ja käivita:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Hinnangus kasutatakse vCPU ja mälu suurusi, mis vastavad `infra/main.bicep`-le. See
ei lahuta igakuist tasuta kasutusmahtu, sest see kehtib kõigi sinu
tellimuse rakenduste peale ühiselt. Lineaarne skaleerimine hindab hõivatud rakenduse arvutusressursikulu üle ja
hindab seda liiga väikeseks, kui `minReplicas` hoiab jõudeolevaid replikasid töös, seega võrdle hinnangut
juurutamise korral tegelike näitajatega.

## Pikaajalised vood ja majutuskeskkonna piirangud

Lühikesed tööriistakutsed sobivad peaaegu igale majutuskeskkonnale. Voog `subscriptions/listen` on
teistsugune: see on üks päring, mille vastus jääb avatuks.

| Küsimus | `subscriptions/listen` (protokoll) | Azure Container Apps | Azure Functions, HTTP-päästik |
| --- | --- | --- | --- |
| Kui kaua võib üks päring kesta? | Protokoll ei sea ülempiiri. Voog jääb avatuks, kuni klient tühistab päringu, server lõpetab selle või transport sulgub. | Sissetuleva liikluse [päringu ajalimiit on 240 sekundit](https://learn.microsoft.com/azure/container-apps/ingress-overview). Tasuline spetsiaalne töökoormusprofiil kasutab Premium-sissetulevat liiklust, mis lisab [jõudeoleva päringu ajalimiidiks 4–30 minutit](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) ((vaikimisi 4)). | HTTP-päästikuga funktsioon peab vastama [230 sekundi jooksul](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) mis tahes plaani korral. Pärast seda saab päringu tegija `502` vea, kuigi funktsioon jätkab töötamist. |
| Eraldi käivitamislimiit | Puudub. | Sissetuleva liikluse limiidist kaugemale pole päringu kohta piirangut. Replikad töötavad, kuni neid vähendatakse. | Funktsiooni ajalimiit: Consumptioni korral vaikimisi 5 minutit, maksimaalselt 10. Flex Consumptioni, Premiumi ja Dedicatedi korral vaikimisi 30 minutit. |
| Mis juhtub, kui voog ootamatult lõpeb? | Transport [sulgub ilma lõpetamistulemuseta](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Klient võib uuesti ühenduda, peab uuesti saatma `subscriptions/listen` päringu ja küsima praeguse oleku, sest vahele jäänud teavitusi uuesti ei saadeta. | Samad protokollireeglid. Skaleerimine või uus versioon võib samuti avatud vood lõpetada. | Samad protokollireeglid, kuid seda juhtub palju sagedamini. |
| Sobivus selle laboriga | Ei kasutata. Selle labori tööriistakutsed on lühikesed. | Sobib hästi lühikesteks kutseteks. Pikad vood vajavad uuesti ühenduvat ja olekut uuesti küsivat klienti. | Lühikesed kutsed sobivad. Pikaajaline kuulamisvoog ei mahu HTTP ajalimiidi sisse. |

Majutuspiirangud on platvormi omadused. See, kas sagedasi taasühendamisi aktsepteerida, on
inseneripraktika, mitte protokollinõue. Pole kontrollitud, kas 240-sekundiline
Container Appsi piirang katkestab voo, mis saadab pidevalt sündmusi
siin. Enne sellele tuginemist testi seda oma juurutuses.

## Valikuline: juuruta Azure Container Appsi väikese eelarvega

> [!IMPORTANT]
> **KONTROLLIMATA juurutus.** Kursuse autorid kompileerisid ja kontrollisid lintimisega faili
> `infra/main.bicep` Bicep CLI 0.49.2 abil, kuid ei koostanud tõmmist ega
> juurutada. Järgmised sammud loovad tasulisi ressursse: Basic-taseme
> konteineriregistri, salvestuskonto, Log Analyticsi tööruumi ja
> konteinerirakenduse. Eelarve saadab hoiatusi, kuid ei peata kulutamist, ning kuluandmed
> võivad hilineda 8–24 tundi. Kui oled lõpetanud, kustuta kõik ressursid.

`infra/main.bicep` hoiab juurutuse väiksena:

- `minReplicas: 0` vaikimisi, nii et rakendus [skaleerub nullini](https://learn.microsoft.com/azure/container-apps/scale-app)
  ja jõudeoleku ajal kasutustasusid ei kaasne.
- `maxReplicas: 2`— mallis lubatud maksimum.
- Seansiafiinsus `none`, ühe revisjoni režiim ning 0,25 vCPU-d ja 0,5 GiB iga
  koopia kohta.
- Log Analyticsi päevane andmete vastuvõtupiirang ja 30-päevane säilitusaeg.
- Igakuine eelarve hoiatustega, kui tegelikud kulud jõuavad 50% ja 90% ning prognoositavad kulud
  100%ni.
- Tõmmis laaditakse alla hallatava identiteediga ja juhuslikud kandjatõendid edastatakse
  saladusena. Server keeldub käivitumast, kui see ei kuula loopback-liidesel ja kasutusel on avalikud näidistõendid
  .

> [!WARNING]
> Mall ühendab SQLite'i faili Azure Filesi ühiskasutusega. See hoiab
> selle harjutuse ühe muutuja piires, kuid SQLite'i kasutamine võrgufailisüsteemis on
> ohutu ainult vähese samaaegse koormuse korral, vt
> [SQLite'i enda juhiseid](https://www.sqlite.org/useovernet.html). Päris
> liikluse jaoks paiguta sama salvestusleping hallatavasse andmebaasi.

Juuruta PowerShell 7 ja Azure CLI abil. `az acr build` koostab tõmmise
Azure'is, nii et sul pole Dockerit vaja:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Skript väljastab MCP URL-i ja määrab `TWO_REPLICAS_TOKEN` ja
`TWO_REPLICAS_BOB_TOKEN` sinu PowerShelli seansis, neid väljastamata.

Kahe soojana hoitava koopia mõõtmiseks tõsta miinimumtaset ainult mõõtmise ajaks:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Külmkäivituse mõõtmiseks oota, kuni rakendus on skaleerunud nullini. Sisse skaleerimine
toimub pärast ooteaega, seega kontrolli käsuga
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Seejärel käivita klient uuesti. Esimene päring sisaldab koopia käivitusaega.

Koopiate nimed pärinevad `CONTAINER_APP_REPLICA_NAME` keskkonnamuutujast.
Salvestustoimingud ja jälgede korrelatsioon pärinevad
[Log Analyticsi konsoolilogidest](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Mõõda tegelikku kulu Azure'i portaalis: ava **kuluhaldus** > **kulu
analüüs**, määra ulatuseks oma ressursirühm, rühmita välja **mõõdik**, järgi
päevane detailsus. Võrdle seda oma `cost_estimate.py` väljundiga ja kohanda
oma eeldusi. Andmete saabumiseks varu üks päev.

Kustuta kõik ressursid:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Teine käsk väljastab `false` kui kustutamine on lõppenud.

## Kontrollimine

Käivita testid asukohast `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Oodatav tulemus: `7 passed`. Iga test käivitab omaette koopiate paari, seega
testikomplekti käivitamine võtab minuti või paar. Lisa `-s` latentsustabeli kuvamiseks.

| Kriteerium | Test |
| --- | --- |
| Päringud vahelduvad kahe protsessi vahel ja ühes koopias saadud käepide töötab teises ilma seansipäiseta | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Teisele põhimõttele juurdepääs keelatakse mõlemas koopias ning tokenita päring saab vastuseks `401` | `test_other_principal_is_denied_on_either_replica` |
| Peata käepideme loonud koopia, jätka tööd teises, käivita see uuesti ja loe mõlemas sama olekut; bobile keeldutakse endiselt juurdepääsust | `test_recycling_a_replica_preserves_authorized_state` |
| Pärast kinnitamist toimunud krahhile tehakse uus katse uue JSON-RPC-ga `id` ja sama toimingu võtmega, nii et duplikaatüksust ei teki; võtme taaskasutamine teistsuguste argumentidega lükatakse tagasi | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Üks jälje ID seob koormusjaoturi ja mõlemad koopiad; vigane `traceparent` alustab uut jälge | `test_traceparent_correlates_spans_across_replicas` |
| Mõõdetakse külma ja sooja päringu latentsust, päringuid koopia kohta ning salvestustoiminguid; neid loendatakse kolmel viisil ja kasutatakse sildistatud hinnangus | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Loopback-liidesest väljapoole seotud koopia keeldub avalikest näidistõenditest | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Pane oma teadmised proovile:

- Miks saab koormusjaotur ühenduse vea korral teisele koopiale üle minna, kuid mitte pärast seda, kui see on päringu
  saatnud?
- Mis läheks valesti, kui korduskatsel kasutataks sama toimingu võtit, kuid muudetaks
  üksust?
- Millised tabeli arvud muutuksid Azure'is ja millised jääksid
  samaks?

## Allikate päritolu

Spetsifikatsioon (2026-07-28):

- [Olekutus](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  ja [`_meta` jälje kontekst](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Voogedastatav HTTP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Tellimused ja tühistamine](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Pythoni SDK `mcp==2.3.0`
([väljalase](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, ning `streamable_http_app()` koos
  `stateless_http=True` ja `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` edastab kliendi `_meta`, sealhulgas
  `traceparent`: `src/mcp/server/mcpserver/context.py` ja
  `src/mcp/server/context.py`.
- Uus JSON-RPC `id` iga päringu kohta: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Koormusjaoturi `502` tõrge kuvatakse kujul `MCPError` koodiga `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure'i kohta Microsoft Learnis:

- [Sissetuleva liikluse ülevaade](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [seansiafiinsus](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  ja [keskkonna sissetuleva liikluse sätted](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Skaleerimisreeglid ja koopiate piirangud](https://learn.microsoft.com/azure/container-apps/scale-app),
  [terviseproovid](https://learn.microsoft.com/azure/container-apps/health-probes),
  ja [Azure Filesi salvestusruumi ühendused](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Arveldamine ja tasuta krediit](https://learn.microsoft.com/azure/container-apps/billing)
  ning [sisseehitatud keskkonnamuutujad](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functionsi ajalõpud](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  ja [HTTP-päästiku piirangud](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Loo eelarveid](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  ja [Log Analyticsi päevane piirang](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Hinnad: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), ja
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Kursuse autorid kompileerisid ja kontrollisid lintimisega `infra/main.bicep` (Bicep CLI 0.49.2 abil,
hoiatusi ei olnud) ning parsisid `infra/deploy.ps1` vigadeta. Kontrollimata jäid: malli
juurutamine, tõmmise koostamine, juurutusskripti käivitamine,
SQLite'i lukustamine Azure Filesis, eelarve kustutamine, KQL-päringud, tegelik kulu
ning see, kuidas Container Apps või Functions käsitlevad pikka `subscriptions/listen`
voogu.

## Mis edasi

Mine tagasi [laborisse 10 „Juurutusstrateegiad“](../README.md)või loe
[olekuta MCP-rakenduse skaleerimine](../../../05-AdvancedTopics/mcp-scaling/README.md)
tootmiskeskkonna mustrite kohta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->