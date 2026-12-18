# Patakbuhin ang parehong tawag sa dalawang aktuwal na replica

> Tinutukan ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pinalalawak ng elektibong ito ang [lab 10, mga estratehiya sa deployment](../README.md). Magsisimula ka sa
dalawang MCP server bilang magkakahiwalay na proseso ng operating system, maglalagay ng round-robin proxy
sa harap ng mga ito, at bibigyan ang mga ito ng iisang shared store. Pagkatapos, sinasadya mong patigilin ang isa
sa mga ito at titingnan kung hindi ito mapapansin ng tumatawag sa iyo.

Isipin ang isang tagasabit ng coat na may dalawang attendant at iisang rack. Nasa rack ang numero ng iyong ticket,
hindi sa memorya ng isang attendant, kaya maaaring kunin ng alinman sa kanila ang iyong
coat. Tinitiyak pa rin ng attendant na sa iyo ang ticket. Kapag nagpahinga ang isang attendant,
patuloy na gagana ang isa pa gamit ang iisang rack.

Maglaan ng 45–60 minuto para sa lokal na bahagi. Opsyonal ang bahagi sa Azure.

## Mga matututuhan mo

- Bakit hindi kailangan ng 2026-07-28 server ang session affinity, at ano ang pumapalit dito.
- Paano nananatiling nakatali sa tumawag dito ang handle na ibinigay ng server, sa
  bawat replica.
- Paano ligtas na mag-retry kapag namatay ang replica pagkaraang mag-commit ito: bagong JSON-RPC
  `id`, iisang application operation key, at walang dobleng side effect.
- Paano nagbibigay-daan ang isang W3C `traceparent` sa `_meta` pagsasama-sama ng mga span mula sa magkakaibang
  replica.
- Paano sukatin ang cold at warm latency, mga tawag sa bawat replica, at mga operasyon sa store, at gawing pagtatantiya ng
  gastos ang mga bilang *ng pagtatantiya*.
- Bakit magkasalungat ang direksiyon ng isang mahabang `subscriptions/listen` stream at ang mga limitasyon ng oras ng serverless
  .

## Mga paunang kailangan

- Kumpletuhin ang [mga stateless na request at tahasang handle](../../../03-GettingStarted/17-stateless-core/README.md).
  Inililipat ng lab na ito ang mga replica na nasa iisang proseso tungo sa mga aktuwal na proseso.
- Basahin ang [mga subscription at event ng pagbabago](../../../03-GettingStarted/19-subscriptions/README.md)
  para sa talahanayan ng paghahambing sa bandang huli ng lab na ito.
- CPython 3.13.17 (ang target ng kurso) at `mcp==2.3.0`. Ginamit sa mga naitalang pagpapatakbo ang
  CPython 3.13.14 sa Windows.
- Walang Docker, cloud account, model API, o mga kredensiyal na kailangan para sa lokal na bahagi.

## Paano magkakaugnay ang mga bahagi ng fixture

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

| File | Gampanin |
| --- | --- |
| `server.py` | Isang replica. Stateless na Streamable HTTP `MCPServer` na may mga JSON response. Mga tool `create_basket`, `add_item`, at `view_basket`. Itinatapat ang bearer token sa isang principal, nagdaragdag ng `x-replica` at `x-replica-pid` mga header ng response, at nagbibigay ng `/healthz`. |
| `balancer.py` | Isang maliit na round-robin reverse proxy. Hindi nito itinatali ang tumatawag sa isang replica. Kung hindi ito makakakonekta, susubukan nito ang susunod na replica. Kung mamatay ang isang replica pagkaraang maipadala ang request, ibinabalik nito ang `502` kasama ang `x-upstream-error: after-send`, dahil hindi nito malalaman kung nag-commit ang tool. |
| `fleet.py` | Sinisimulan ang dalawang replica at ang balancer sa mga loopback port na pansamantala, naghihintay sa `/healthz` nang may deadline, at pumapatay o nagre-restart ng replica. |
| `client.py` | Pinapatakbo ang senaryo, itinatala kung aling replica ang nagsilbi sa bawat request, ligtas na nagre-retry, at ipinapakita ang mga sukat. |
| `cost_estimate.py` | Ginagawang pagtatantiya ng gastos na may mga label ang mga nasukat na bilang. |
| `test_two_replicas.py` | Pitong test na nagpapatunay sa mga invariant. |
| `Dockerfile`, `../infra/` | Opsyonal na deployment sa Azure Container Apps. Hindi ito pinatakbo ng mga may-akda ng kurso. |

Hiwalay na proseso ang balancer sa halip na round robin sa panig ng client. Maaaring
pumili mismo ng mga replica ang isang loop sa panig ng client, pero malalaman ng client mo
ang tungkol sa mga replica, samantalang iyon mismo ang itinatago ng isang tunay na load balancer. Sa proxy,
iisang URL lang ang nakikita ng client, gaya ng mangyayari sa Azure.

## Patakbuhin ito

Mula sa root ng repository:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Sa macOS o Linux, gamitin ang `python3` kung `python` wala sa iyong path.

### Inaasahang output

Nag-iiba ang mga process ID, port, trace ID, at oras sa bawat pagpapatakbo. Maaaring magsimula ang pagkakasunod-sunod ng mga replica sa
. `B`Mula ito sa isang naitalang pagpapatakbo:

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

Inililista ng bawat `[A#9:502 -> B#10:200]` trail ang replica, ang JSON-RPC `id`, at
ang HTTP status sa bawat pagsubok. Ang exit code sa Windows para sa napatay na proseso ay
`1`. Ang exit code `70` ay nagmumula sa test hook na nagpapabagsak sa replica pagkaraang mag-
commit ito.

## Bakit hindi kailangan ang session affinity

Ginagawang stateless na protocol ng specification ang MCP. Sa
[Statelessness](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
ang mga server **AY HINDI DAPAT** mangailangan na gamitin muli ng client ang parehong koneksiyon o
proseso, at ang estadong umaabot sa maraming request **AY DAPAT** tinutukoy ng tahasang
identifier na ipinapasa ng client sa bawat request. Inalis ng
[Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
ang mga session sa antas ng protocol, kaya walang `Mcp-Session-Id` na pagbabatayan sa pagruruta.

Dahil dito, dalawang gawain ang kailangang gawin ng code mo:

1. **Panatilihin ang estado sa labas ng proseso.** Binubuksan ng dalawang replica ang iisang SQLite file.
   Nagbubukas ang bawat tawag sa tool ng sarili nitong maikling transaction, at ginagamit sa mga pagsulat ang
   `BEGIN IMMEDIATE`, kaya hindi nagsasabay ang dalawang proseso sa kalagitnaan ng pagsulat.
2. **Pahintulutan ang bawat paggamit ng handle.** `create_basket` nagbabalik ng
   hindi mahuhulaang `basket_id`, at itinatala ng store kung aling principal ang nagmamay-ari
   nito. `view_basket` at `add_item` hinahanap ang basket *at* ang may-ari. Nakakakuha si bob ng
   kaparehong `Basket unavailable` sagot para sa basket ng iba gaya ng sagot para sa isang
   basket na hindi umiiral, kaya hindi kinukumpirma ng error na tunay ang isang
   handle.

Dahil nasa code at data ang dalawang gawaing ito,
[session affinity](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
sa setting ng Azure Container Apps ay nananatili sa default nitong `none`.

## Mag-recycle ng replica at panatilihin ang estado

`fleet.kill("A")` winawakasan ang proseso ng replica A. Nabibigo ang pagtatangkang kumonekta ng balancer,
kaya ipinapadala nito ang request kay B, na nagbabasa ng basket mula sa store.
`fleet.restart("A")` nagsisimula ng bagong proseso na may bagong process ID at bagong
port, at ipinapaalam sa balancer ang bagong address. Pagkatapos, nagsisilbi ang na-restart na A ng
basket na hindi nito nasaksihang nilikha. Iyan ang katangian ng scale-out: walang replica
ang nagmamay-ari ng anuman.

## Mag-retry nang walang dobleng side effect

Ang mapanganib na pagkabigo ay kapag nag-commit ang replica pero namatay bago ito
sumagot. Eksaktong ginagawa ito ng test hook para sa tawag na `cheese` :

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

Dalawang tuntunin ang nagpapaligtas sa pag-retry:

- **Bagong JSON-RPC `id` sa bawat pagsubok.** Ang `id` lang ang nag-uugnay ng response
  sa request nito. Inaatasan ng specification na iba ito sa anumang request
  na hinihintay pa ng nagpadala, at wala itong sinasabi kung
  naganap na ang gawain. Naglalaan ang SDK ng bagong `id` sa bawat pagsubok, kaya huwag
  gamitin ang `id` para tumukoy ng mga duplicate.
- **Parehong operation key para sa iisang layunin.** `add_item` at
  `create_basket` nangangailangan ng `operation_key`. Sine-save ng store ang bawat key, ayon sa
  principal, kasama ang fingerprint ng mga argumento at resulta, sa parehong
  transaction ng pagbabago. Kapag inulit ito gamit ang parehong argumento, ibinabalik ang
  nakaimbak na resulta kasama ang `replayed: true`. Kapag inulit ito gamit ang *magkakaibang* argumento,
  tinatanggihan ito sa pamamagitan ng `Operation key already used for a different request`.

`client.py` mga read-only na tool o tawag lang na may operation key ang muling sinusubukan.
Nag-e-expire ang mga key at basket, kaya nananatiling may hangganan ang laki ng store.

## Iugnay ang mga trace sa iba’t ibang replica

Inilalaan ng specification ang `traceparent`, `tracestate`, at `baggage` mga key
sa [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
para sa W3C Trace Context. `client.py` ay nagpapadala ng iisang trace ID para sa buong `cheese`
operasyon at bagong span ID para sa bawat pagsubok:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Itinatala ng balancer ang trace ID na ipinasa nito, at nagsusulat ang bawat replica ng JSON
`tool_call` log line na may `trace_id`, `parent_span_id`, `jsonrpc_id`, at
`operation_key`. Sa inaasahang output, itinala ng replica A ang na-commit na
pagsubok at itinala ng replica B ang replay, kapwa nasa ilalim ng trace na
`ba68082fee58d280957fa593d06a6a0d`. Hanapin ang ID na iyon at makikita mo ang parehong span.
Ang maling anyo ng `traceparent` ay binabalewala, at nagsisimula ng bagong trace ang replica.

Mga log line ang isinusulat ng lab na ito sa halip na mag-export ng mga OpenTelemetry span, kaya
mababasa mo ang mga ito nang walang collector. Tumutugma ang mga pangalan ng field sa mga
ipapadala ng isang exporter.

## Sukatin ang latency, mga tawag, at mga operasyon sa store

May isang row sa talahanayan ng latency para sa bawat proseso ng *replica*, kaya ang isang na-restart na replica
ay magkakaroon ng bagong row:

- **Oras ng startup, ms**: mula sa pagsisimula ng proseso hanggang maging handa ito `/healthz`.
- **Cold, ms**: ang unang MCP request na sinilbihan ng prosesong iyon.
- **Warm p50, ms**: ang median ng mga natitira.
- **Mga request** at **mga operasyon sa store**: na binibilang ng client, ng bawat
  ruta ng replica, `/stats` at ng mga log line. Sinusuri ng mga test kung
  nagtutugma ang tatlo.

Mga loopback na sukat ito sa iisang makina. Ipinakikita ng mga ito kung saan napupunta ang oras,
gaya ng pagsisimula ng interpreter, pero hindi ito latency sa cloud. Mga invariant ang sinusuri
ng mga test, hindi mga hangganan ng oras: nagsilbi ang dalawang replica, at nanatili ang estado.

## Tantiyahin ang gastos batay sa mga sinukat mo

`cost_estimate.py` ay isang **pagtatantiya**, na nilagyan ng label bilang kasanayan sa engineering. Hindi ito
singil, talaan ng presyo, o kinakailangan ng protocol:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Walang kasamang presyo ang kurso dahil nagbabago ang mga ito at nakadepende sa rehiyon at
salapi. Kopyahin ang `prices.example.json` papunta sa `prices.json`, ilagay ang mga presyong kada yunit
mula sa mga naka-link na pahina ng pagpepresyo ng Azure, at patakbuhin ang:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Gumagamit ang pagtatantiya ng mga sukat ng vCPU at memory na katugma ng `infra/main.bicep`. Hindi nito
ibinabawas ang buwanang libreng allowance dahil pinagsasaluhan ito ng bawat
app sa iyong subscription. Sobra ang pagtatantiya ng linear scaling sa compute para sa abalang app at
kulang naman kapag `minReplicas` pinananatiling tumatakbo ang mga idle replica, kaya ihambing ito
sa mga aktuwal na bilang kung magde-deploy ka.

## Mga stream na matagal na bukas kumpara sa mga limitasyon ng hosting

Halos anumang host ay kayang humawak ng maiikling tawag sa tool. Iba ang isang `subscriptions/listen` stream: isa itong
request na nananatiling bukas ang response.

| Tanong | `subscriptions/listen` (protocol) | Azure Container Apps | Azure Functions, HTTP trigger |
| --- | --- | --- | --- |
| Gaano katagal maaaring tumagal ang isang request? | Walang pinakamahabang tagal sa protocol. Nananatiling bukas ang stream hanggang kanselahin ito ng client, tapusin ng server, o isara ng transport. | Ang [timeout ng ingress request ay 240 segundo](https://learn.microsoft.com/azure/container-apps/ingress-overview). Nagdaragdag ang Premium ingress, na tumatakbo sa dedikadong workload profile na may bayad, ng [idle request timeout na 4–30 minuto](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (default na 4). | Dapat sumagot ang isang HTTP-triggered function sa loob ng [230 segundo](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) sa lahat ng plan. Pagkalipas nito, matatanggap ng tumatawag ang `502` habang patuloy na tumatakbo ang function. |
| Hiwalay na limitasyon sa execution | Wala. | Walang limitasyon sa bawat request bukod sa ingress. Tumatakbo ang mga replica hanggang mag-scale in ang mga ito. | Timeout ng function: 5 minuto ang default ng Consumption, at 10 minuto ang maximum. 30 minuto ang default ng Flex Consumption, Premium, at Dedicated. |
| Ano ang nangyayari kapag hindi inaasahang natapos ang stream? | Isinasara ng [transport ang koneksiyon nang walang resulta ng pagkumpleto](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Maaaring muling kumonekta ang client, kailangang ipadala nitong muli ang `subscriptions/listen` at kunin ang kasalukuyang estado, dahil hindi muling ipinapadala ang mga napalampas na notification. | Pareho ang mga tuntunin ng protocol. Maaari ring tapusin ng scale-in o bagong revision ang mga bukas na stream. | Pareho ang mga tuntunin ng protocol, pero mas madalas itong mangyari. |
| Angkop para sa lab na ito | Hindi ginagamit. Maiikli ang mga tawag sa tool ng lab na ito. | Angkop para sa maiikling tawag. Kailangan ng client para sa mahahabang stream ng muling pagkonekta at muling pagkuha ng data. | Angkop ang maiikling tawag. Hindi pasok sa limitasyon ng HTTP ang matagal na listen stream. |

Mga katotohanan tungkol sa platform ang mga limitasyon sa hosting. Kasanayan sa engineering,
hindi kinakailangan ng protocol, ang pagpapasya kung katanggap-tanggap ang madalas na muling pagkonekta. Hindi pa napatutunayan dito
kung pinuputol ng 240 segundong limitasyon ng Container Apps ang stream na patuloy na nagpapadala ng mga event.
Subukan ito sa sarili mong deployment bago ka umasa rito.

## Opsyonal: mag-deploy sa Azure Container Apps nang matipid

> [!IMPORTANT]
> **DEPLOYMENT NA HINDI NAPATUNAYAN.** Kinompile at nilint ng mga may-akda ng kurso ang
> `infra/main.bicep` gamit ang Bicep CLI 0.49.2, pero hindi nila binuo ang image o
> i-deploy ito. Lumilikha ang mga hakbang ng mga mapagkukunang may bayad: isang Basic
> container registry, storage account, workspace ng Log Analytics, at isang
> container app. Nagpapadala ng mga alerto ang badyet pero hindi nito pinipigilan ang paggastos, at maaaring mahuli nang 8–24 na oras ang datos ng gastos.
> Burahin ang lahat kapag tapos ka na.

`infra/main.bicep` pinananatiling maliit ang deployment:

- `minReplicas: 0` bilang default, kaya ang app [ay nag-i-scale pababa sa zero](https://learn.microsoft.com/azure/container-apps/scale-app)
  at walang singil sa paggamit kapag walang aktibidad.
- `maxReplicas: 2`, ang pinakamataas na pinapayagan ng template.
- Pagkakaugnay ng session `none`, single revision mode, at 0.25 vCPU na may 0.5 GiB bawat
  replica.
- Limitasyon sa pang-araw-araw na pag-ingest ng Log Analytics at 30-araw na pagpapanatili.
- Buwanang badyet na may mga alerto sa 50% at 90% ng aktuwal na gastos at sa 100% ng
  inaasahang gastos.
- Kinukuha ang image gamit ang managed identity, at ipinapasa ang mga random na bearer token bilang
  secret. Tumatangging magsimula ang server sa labas ng loopback kapag ginagamit ang mga pampublikong fixture
  token.

> [!WARNING]
> Ikinakabit ng template ang SQLite file mula sa isang Azure Files share. Dahil dito, iisa lang ang gumagalaw na bahagi sa
> pagsasanay na ito, pero ligtas lang gamitin ang SQLite sa network file system kapag kaunti ang sabayang paggamit, ayon sa
> gabay para sa mababang sabayang paggamit ng
> [sariling gabay ng SQLite](https://www.sqlite.org/useovernet.html). Para sa totoong
> trapiko, ilagay ang parehong kontrata ng store sa isang managed database.

Mag-deploy gamit ang PowerShell 7 at Azure CLI. `az acr build` binu-build ang image sa
Azure, kaya hindi mo kailangan ng Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Ipinapakita ng script ang MCP URL at itinatakda ang `TWO_REPLICAS_TOKEN` at
`TWO_REPLICAS_BOB_TOKEN` sa iyong PowerShell session nang hindi ipinapakita ang mga ito.

Para sukatin ang dalawang warm replica, itaas lang ang pinakamababang bilang habang nagsusukat ka:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Para sukatin ang cold start, maghintay hanggang mag-scale pababa sa zero ang app. Nagaganap ang scale-in
pagkaraan ng cooldown, kaya tingnan gamit ang
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Pagkatapos, patakbuhin ulit ang client. Kasama sa unang request nito ang pagsisimula ng replica.

Nagmula ang mga pangalan ng replica sa `CONTAINER_APP_REPLICA_NAME` environment variable.
Nagmula ang mga pagpapatakbo ng store at trace correlation sa
[mga console log sa Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Sukatin ang aktuwal na gastos sa Azure portal: buksan ang **Cost Management** > **Cost
analysis**, itakda ang saklaw sa iyong resource group, at igrupo ayon sa **Meter**, at gamitin ang
pang-araw-araw na granularity. Ihambing ito sa iyong `cost_estimate.py` output at isaayos ang
iyong mga palagay. Maglaan ng isang araw bago dumating ang datos.

Burahin ang lahat:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Ipinapakita ng ikalawang command ang `false` kapag kumpleto na ang pagtanggal.

## Beripikahin

Patakbuhin ang mga test mula sa `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Inaasahang resulta: `7 passed`. Nagsisimula ang bawat test ng sarili nitong pares ng mga replica, kaya tumatagal ng isa o dalawang minuto ang
suite. Idagdag ang `-s` para makita ang talahanayan ng latency.

| Pamantayan | Pagsubok |
| --- | --- |
| Salit-salitang tumatanggap ng mga tawag ang dalawang proseso, at gumagana sa kabilang replica ang handle mula sa isang replica kahit walang session header | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Tinatanggihan ang isa pang principal sa parehong replica, at ang request na walang token ay nakakakuha ng `401` | `test_other_principal_is_denied_on_either_replica` |
| Patayin ang replica na lumikha ng handle, magpatuloy sa paggamit ng isa pa, i-restart ito, at basahin ang parehong estado sa dalawa; tinatanggihan pa rin si bob | `test_recycling_a_replica_preserves_authorized_state` |
| Muling sinusubukan ang pag-crash pagkatapos ng commit gamit ang bagong JSON-RPC `id` at parehong operation key, nang walang nadodobleng item; tinatanggihan ang muling paggamit ng key para sa ibang mga argumento | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Nag-uugnay ang iisang trace ID sa balancer at sa parehong replica; ang maling pagkakabuo ng `traceparent` ay nagsisimula ng bagong trace | `test_traceparent_correlates_spans_across_replicas` |
| Sinusukat ang cold at warm latency, mga request sa bawat replica, at mga pagpapatakbo ng store; binibilang ang mga ito sa tatlong paraan at ginagamit sa isang pagtatantiyang may label | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Tumatanggi ang replica na nakatali lampas sa loopback sa mga pampublikong fixture token | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Subukan ang sarili:

- Bakit maaaring mag-fail over ang balancer kapag nagkaroon ng error sa koneksyon pero hindi pagkatapos nitong
  ipadala ang request?
- Ano ang magiging problema kung muling gagamitin ng retry ang operation key pero papalitan ang
  item?
- Aling mga numero sa talahanayan ang magbabago sa Azure, at alin ang mananatiling
  pareho?

## Pinagmulan ng mga detalye

Espesipikasyon (2026-07-28):

- [Walang state](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  at [`_meta` konteksto ng trace](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Mga subscription at pagkansela](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, at `streamable_http_app()` gamit ang
  `stateless_http=True` at `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` nagdadala ng `_meta`, kasama ang
  `traceparent`: `src/mcp/server/mcpserver/context.py` at
  `src/mcp/server/context.py`.
- Bagong JSON-RPC `id` sa bawat request: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Isang `502` mula sa balancer ay lumalabas bilang `MCPError` na may code `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, sa Microsoft Learn:

- [Pangkalahatang-ideya ng ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [pagkakaugnay ng session](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  at [mga setting ng ingress ng environment](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Mga panuntunan sa pag-scale at limitasyon ng mga replica](https://learn.microsoft.com/azure/container-apps/scale-app),
  [mga health probe](https://learn.microsoft.com/azure/container-apps/health-probes),
  at [mga storage mount ng Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Pagsingil at libreng allowance](https://learn.microsoft.com/azure/container-apps/billing)
  at [mga built-in na environment variable](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Mga timeout ng Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  at [mga limitasyon ng HTTP trigger](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Gumawa ng mga badyet](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  at [pang-araw-araw na limitasyon ng Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Mga presyo: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), at
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Pinagsama-sama at sinuri ng mga may-akda ng kurso gamit ang linter ang `infra/main.bicep` (Bicep CLI 0.49.2,
walang babala) at na-parse ang mga ito `infra/deploy.ps1` nang walang error. Hindi napatunayan ang isang
deployment ng template, pagbuo ng image, pagpapatakbo ng deployment script,
pagla-lock ng SQLite sa Azure Files, pagtanggal ng badyet, mga KQL query, aktuwal na gastos,
at kung paano pinangangasiwaan ng Container Apps o Functions ang isang mahabang `subscriptions/listen`
stream.

## Ano ang susunod

Bumalik sa [lab 10, mga estratehiya sa deployment](../README.md), o basahin ang
[pag-scale ng isang stateless na MCP application](../../../05-AdvancedTopics/mcp-scaling/README.md)
para sa mga pattern na pang-produksyon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->