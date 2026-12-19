# Tekeleza mwito uleule kwenye nakala halisi mbili

> Somo hili linalenga [Maalum ya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Somo hili la hiari linaendeleza [maabara ya 10, mikakati ya uwekaji](../README.md). Unaanza
seva mbili za MCP kama michakato tofauti ya mfumo wa uendeshaji, unaweka proksi ya mzunguko wa zamu
mbele yake, na kuzipa hifadhi moja ya pamoja. Kisha unaharibu moja kimakusudi
na kuthibitisha kwamba mtumaji wako wa maombi hagundui.

Fikiria huduma ya kuhifadhi makoti yenye wahudumu wawili na rafu moja. Nambari ya tiketi yako iko
kwenye rafu, si kwenye kumbukumbu ya mhudumu, kwa hiyo mhudumu yeyote anaweza kuchukua
koti lako. Hata hivyo, mhudumu huthibitisha kwamba tiketi ni yako. Mhudumu mmoja
akienda mapumzikoni, mwingine huendelea kufanya kazi akitumia rafu hiyo hiyo.

Tenga dakika 45–60 kwa sehemu ya ndani ya kompyuta. Sehemu ya Azure ni ya hiari.

## Utajifunza nini

- Kwa nini seva ya 2026-07-28 haihitaji uelekezaji wa kudumu wa kipindi, na nini huchukua nafasi yake.
- Jinsi kishikio kinachotolewa na seva kinavyofungamanishwa na mtumaji wa ombi aliyekiunda, kwenye
  kila nakala.
- Jinsi ya kujaribu tena kwa usalama nakala inapokufa baada ya kutekeleza mabadiliko: ombi jipya la JSON-RPC
  `id`, ufunguo uleule wa operesheni ya programu, na hakuna athari ya upande inayojirudia.
- Jinsi `traceparent` ya W3C `_meta` inavyokuwezesha kuunganisha vipindi vya ufuatiliaji kutoka
  nakala mbalimbali.
- Jinsi ya kupima ucheleweshaji wa kuanza na wa kawaida, miito kwa kila nakala, na operesheni za hifadhi, kisha kubadilisha hesabu hizo kuwa
  makadirio ya gharama *ya*.
- Kwa nini mtiririko mrefu `subscriptions/listen` na vikomo vya muda vya huduma zisizo na seva vinavuta
  pande tofauti.

## Mahitaji ya awali

- Kamilisha [maombi yasiyo na hali na vishikio dhahiri](../../../03-GettingStarted/17-stateless-core/README.md).
  Maabara hii huhamisha nakala zake za ndani ya mchakato hadi kwenye michakato halisi.
- Soma [usajili na matukio ya mabadiliko](../../../03-GettingStarted/19-subscriptions/README.md)
  ili kuona jedwali la kulinganisha baadaye katika maabara hii.
- CPython 3.13.17 (toleo lengwa la kozi) na `mcp==2.3.0`. Uendeshaji uliorekodiwa
  hapa chini ulitumia CPython 3.13.14 kwenye Windows.
- Hakuna Docker, akaunti ya wingu, API ya modeli, wala vitambulisho vinavyohitajika kwa sehemu ya ndani ya kompyuta.

## Jinsi vipengele vya jaribio vinavyoungana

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

| Faili | Jukumu |
| --- | --- |
| `server.py` | Nakala moja. HTTP ya Streamable isiyo na hali `MCPServer` yenye majibu ya JSON. Zana `create_basket`, `add_item`, na `view_basket`. Huhusisha tokeni ya bearer na principal, huongeza vichwa vya `x-replica` na `x-replica-pid` majibu, na hutoa `/healthz`. |
| `balancer.py` | Proksi ndogo ya reverse inayotumia mzunguko wa zamu. Haiwafungii watumaji wa maombi kwenye nakala fulani. Ikishindwa kuunganisha, hujaribu nakala inayofuata. Nakala ikifa baada ya ombi kutumwa, hurejesha `502` pamoja na `x-upstream-error: after-send`, kwa sababu haiwezi kujua ikiwa zana ilitekeleza mabadiliko. |
| `fleet.py` | Huanzisha nakala zote mbili na kisawazishi kwenye milango ya ndani ya muda mfupi, husubiri `/healthz` kwa kikomo cha muda, na kusimamisha au kuwasha upya nakala. |
| `client.py` | Huendesha hali, hurekodi ni nakala ipi iliyohudumia kila ombi, hujaribu tena kwa usalama, na kuchapisha vipimo. |
| `cost_estimate.py` | Hubadilisha hesabu zilizopimwa kuwa makadirio ya gharama yaliyo na lebo. |
| `test_two_replicas.py` | Majaribio saba yanayothibitisha kanuni zisizobadilika. |
| `Dockerfile`, `../infra/` | Uwekaji wa hiari kwenye Azure Container Apps. Waandishi wa kozi hawakuutekeleza. |

Kisawazishi ni mchakato tofauti badala ya mzunguko wa zamu upande wa mteja. Mzunguko
upande wa mteja ungeweza kuchagua nakala wenyewe, lakini hapo mteja wako ungejua
kuhusu nakala, jambo ambalo ndilo hasa kisawazishi halisi cha upakiaji huficha. Ukiwa na proksi,
mteja huona URL moja, kama ambavyo angeona kwenye Azure.

## Kuiendesha

Kutoka kwenye mzizi wa hazina:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Kwenye macOS au Linux, tumia `python3` ikiwa `python` haipo kwenye njia yako ya mfumo.

### Matokeo yanayotarajiwa

Vitambulisho vya michakato, milango, vitambulisho vya ufuatiliaji na muda hutofautiana kila uendeshaji. Mpangilio wa nakala
unaweza kuanza na `B`. Haya ni matokeo kutoka kwenye uendeshaji uliorekodiwa:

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

Kila `[A#9:502 -> B#10:200]` mfuatano huorodhesha nakala, ombi la JSON-RPC `id`, na
hali ya HTTP kwa kila jaribio. Msimbo wa kutoka wa Windows kwa mchakato uliosimamishwa ni
`1`. Msimbo wa kutoka `70` hutokana na ndoano ya jaribio inayoharibu nakala baada ya
kutekeleza mabadiliko.

## Kwa nini uelekezaji wa kudumu wa kipindi hauhitajiki

Maelezo rasmi hufanya MCP kuwa itifaki isiyo na hali. Katika
[Kutokuwa na hali](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
seva **HAZINAPASWI** kuhitaji mteja atumie tena muunganisho au
mchakato uleule, na hali inayovuka maombi **LAZIMA** irejelewe kwa kutumia kitambulisho dhahiri ambacho mteja hutuma kwenye kila ombi. Usafirishaji wa
maombi
[wa Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
uliondoa vipindi vya kiwango cha itifaki, kwa hiyo hakuna `Mcp-Session-Id` ya kuelekeza kwa kutumia.

Hivyo basi, msimbo wako una majukumu mawili:

1. **Weka hali nje ya mchakato.** Nakala zote mbili hufungua faili ileile ya SQLite.
   Kila mwito wa zana hufungua muamala wake mfupi, na maandishi hutumia
   `BEGIN IMMEDIATE`, ili michakato hiyo miwili isiingiliane katikati ya uandishi.
2. **Idhinisha kila matumizi ya kishikio.** `create_basket` hurejesha
   isiyotabirika `basket_id`, na hifadhi huhifadhi principal anayeimiliki
   . `view_basket` na `add_item` hutafuta kikapu *na* mmiliki. bob
   hupata `Basket unavailable` jibu lilelile kwa kikapu cha mtu mwingine kama kwa
   kikapu ambacho hakipo, kwa hiyo hitilafu haithibitishi kwamba kishikio hicho ni
   halisi.

Kwa kuwa majukumu yote mawili yanatekelezwa na msimbo na data, mpangilio wa Azure Container Apps wa
[uaminifu wa kipindi](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
hubaki kwenye thamani yake chaguomsingi, `none`.

## Washa upya nakala na uhifadhi hali

`fleet.kill("A")` hukomesha mchakato wa nakala A. Jaribio la muunganisho la kisawazishi
hushindwa, kwa hiyo hutuma ombi kwa B, ambayo husoma kikapu kutoka kwenye hifadhi.
`fleet.restart("A")` huanzisha mchakato mpya wenye kitambulisho kipya cha mchakato na
mlango mpya, kisha kisawazishi hupewa anwani mpya. A iliyoanzishwa upya huhudumia
kikapu ambacho haikuwahi kushuhudia kikiumbwa. Hiyo ndiyo sifa ya kuongeza nakala: hakuna nakala
inayomiliki chochote.

## Jaribu tena bila kurudia athari ya upande

Hitilafu hatari ni pale nakala inapotekeleza mabadiliko kisha kufa kabla haija
jibu. Ndoano ya jaribio hufanya hivyo hasa kwa mwito wa `cheese` :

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

Kanuni mbili hufanya jaribio tena kuwa salama:

- **Kitambulisho kipya cha JSON-RPC `id` kwa kila jaribio.** Kitambulisho `id` huhusisha tu jibu
  na ombi lake. Maelezo rasmi yanahitaji kitofautiane na kitambulisho chochote cha ombi
  ambalo mtumaji bado anasubiri jibu lake, na hayasemi chochote kuhusu ikiwa kazi
  tayari ilifanyika. SDK hutenga `id` kipya kwa kila jaribio, kwa hiyo usitumie
  kitambulisho `id` kutambua nakala rudufu.
- **Ufunguo uleule wa operesheni kwa nia ileile.** `add_item` na
  `create_basket` utake `operation_key`. Hifadhi huhifadhi kila ufunguo, kwa kila
  principal, pamoja na alama ya vidole ya hoja na matokeo, katika muamala uleule
  na mabadiliko. Kurudia kwa hoja zilezile hurejesha
  matokeo yaliyohifadhiwa pamoja na `replayed: true`. Kurudia kwa hoja *tofauti* hukataa
  kwa `Operation key already used for a different request`.

`client.py` hujaribu tena zana za kusoma tu au miito iliyo na ufunguo wa operesheni.
Funguo na vikapu huisha muda wake, kwa hiyo hifadhi hubaki na ukubwa unaodhibitika.

## Husisha ufuatiliaji kwenye nakala mbalimbali

Maelezo rasmi yanahifadhi `traceparent`, `tracestate`, na `baggage` funguo
katika [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
kwa W3C Trace Context. `client.py` hutuma kitambulisho kimoja cha ufuatiliaji kwa operesheni nzima `cheese`
na kitambulisho kipya cha kipindi kwa kila jaribio:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Kisawazishi huandika kwenye kumbukumbu kitambulisho cha ufuatiliaji kilichosambaza, na kila nakala huandika mstari wa kumbukumbu wa JSON
`tool_call` wenye `trace_id`, `parent_span_id`, `jsonrpc_id`, na
`operation_key`. Katika matokeo yanayotarajiwa, nakala A iliandika jaribio lililotekeleza mabadiliko
na nakala B iliandika jaribio lililorudia, zote zikiwa chini ya ufuatiliaji
`ba68082fee58d280957fa593d06a6a0d`. Tafuta kitambulisho hicho ili upate vipindi vyote viwili.
iliyoharibika `traceparent` hupuuzwa, na nakala huanzisha ufuatiliaji mpya.

Maabara hii huandika mistari ya kumbukumbu badala ya kusafirisha vipindi vya OpenTelemetry, kwa hiyo unaweza
kuvisoma bila mkusanyaji. Majina ya sehemu yanafanana na yale ambayo
msafirishaji angetuma.

## Pima ucheleweshaji, miito na operesheni za hifadhi

Jedwali la ucheleweshaji lina safu moja kwa kila mchakato wa nakala *uliotekelezwa*, kwa hiyo nakala iliyoanzishwa upya
hupata safu mpya:

- **Muda wa kuanza kwa ms**: kuanzia kuzindua mchakato hadi kuwa na afya `/healthz`.
- **Muda wa baridi kwa ms**: ombi la kwanza la MCP lililohudumiwa na mchakato huo.
- **p50 ya kawaida kwa ms**: thamani ya kati ya maombi yaliyosalia.
- **Maombi** na **operesheni za hifadhi**: zilizohesabiwa na mteja, na kila
  njia ya nakala `/stats` , na mistari ya kumbukumbu. Majaribio hukagua kwamba
  hesabu hizo tatu zinakubaliana.

Hivi ni vipimo vya loopback kwenye mashine moja. Huonyesha mahali muda unapotumika,
kama vile kuwasha mkalimani, lakini si ucheleweshaji wa wingu. Majaribio hukagua
kanuni zisizobadilika, si viwango vya muda: nakala zote mbili zilihudumia maombi, na hali ilidumu.

## Kadiria gharama kutokana na vipimo ulivyokusanya

`cost_estimate.py` ni **makadirio**, yaliyowekwa lebo kuwa ni desturi ya uhandisi. Haya
si bili, orodha ya bei, wala sharti la itifaki:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Kozi haitoi bei, kwa sababu hubadilika na hutegemea eneo na
sarafu. Nakili `prices.example.json` kwenye `prices.json`, jaza bei za kila kipimo kutoka kwenye kurasa za bei za Azure zilizounganishwa, kisha endesha:
Makadirio hutumia ukubwa wa vCPU na kumbukumbu unaolingana na

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

. Hayatoi `infra/main.bicep`punguzo la mgao wa bure wa kila mwezi, kwa sababu mgao huo hushirikiwa na kila
programu katika usajili wako. Kukadiria kwa uwiano wa moja kwa moja huzidisha gharama ya kompyuta kwa programu yenye shughuli nyingi na
hukadiria chini gharama wakati
huacha nakala zisizo na shughuli zikiendelea kufanya kazi, kwa hiyo linganisha `minReplicas` na nambari halisi ukiweka programu kwenye mazingira ya uzalishaji.
ikiwa utaiweka.

## Mtiririko wa muda mrefu dhidi ya vikomo vya upangishaji

Miito mifupi ya zana hufaa kwa karibu mazingira yoyote ya upangishaji. Mtiririko wa `subscriptions/listen` ni
tofauti: ni ombi moja ambalo jibu lake hubaki wazi.

| Swali | `subscriptions/listen` (itifaki) | Azure Container Apps | Azure Functions, kichochezi cha HTTP |
| --- | --- | --- | --- |
| Ombi moja linaweza kudumu kwa muda gani? | Hakuna kikomo cha itifaki. Mtiririko hubaki wazi hadi mteja ughairi, seva iumalize, au usafirishaji ufunge muunganisho. | Muda wa kuisha kwa ombi kwenye [ingress ni sekunde 240](https://learn.microsoft.com/azure/container-apps/ingress-overview). Ingress ya Premium, inayotumia wasifu maalumu wa mzigo unaotozwa, huongeza [muda wa kuisha kwa ombi lisilo na shughuli wa dakika 4–30](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (chaguomsingi ni 4). | Lazima chaguzi cha HTTP kijibu ndani ya [sekunde 230](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) kwenye kila mpango. Baada ya hapo mpigaji hupokea `502` huku chaguzi ikiendelea kufanya kazi. |
| Kikomo tofauti cha utekelezaji | Hakuna. | Hakuna kwa kila ombi zaidi ya ingress. Nakala huendelea hadi zipunguzwe kwa kuongeza au kupunguza idadi. | Kikomo cha muda cha chaguzi: Consumption dakika 5 kwa chaguomsingi, dakika 10 upeo. Flex Consumption, Premium na Dedicated: dakika 30 kwa chaguomsingi. |
| Nini hutokea mtiririko ukiisha bila kutarajiwa? | Usafirishaji [hufunga muunganisho bila matokeo ya kukamilika](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Mteja anaweza kuunganisha tena, lazima atume `subscriptions/listen` tena, na anapaswa kupata hali ya sasa, kwa sababu arifa zilizokosekana hazichezwi tena. | Kanuni zilezile za itifaki. Kupunguza nakala au toleo jipya kunaweza pia kumaliza mitiririko iliyo wazi. | Kanuni zilezile za itifaki, lakini hali hii hutokea mara nyingi zaidi. |
| Inafaa kwa maabara hii | Haitumiki. Zana za maabara hii ni miito mifupi. | Inafaa kwa miito mifupi. Mitiririko mirefu inahitaji mteja anayeunganisha tena na kupata data upya. | Miito mifupi inafaa. Mtiririko wa kusikiliza wa muda mrefu hauendani na kikomo cha HTTP. |

Vikomo vya upangishaji ni ukweli wa jukwaa. Kukubali au kutokubali kuunganisha tena mara kwa mara ni
desturi ya uhandisi, si sharti la itifaki. Haijathibitishwa hapa ikiwa kikomo cha sekunde 240 cha
Container Apps hukatiza mtiririko unaoendelea kutuma matukio
. Ujaribu kwenye uwekaji wako mwenyewe kabla ya kuutegemea.

## Hiari: weka kwenye Azure Container Apps kwa gharama nafuu

> [!IMPORTANT]
> **UWEKAJI HAUJATHIBITISHWA.** Waandishi wa kozi walikusanya na kukagua makosa ya sintaksia ya
> `infra/main.bicep` kwa Bicep CLI 0.49.2, lakini hawakuunda picha wala
> Ipeleke. Hatua hizi huunda rasilimali zinazotozwa: sajili ya kontena ya Basic
> akaunti ya hifadhi, nafasi ya kazi ya Log Analytics, na programu ya kontena. Bajeti hutuma arifa lakini haisitishi matumizi, na data ya gharama
> inaweza kuchelewa kwa saa 8–24. Ondoa kila kitu ukimaliza.
> Hakikisha umeondoa kila kitu ukimaliza.

`infra/main.bicep` hufanya upelekaji uwe mdogo:

- `minReplicas: 0` kwa chaguomsingi, ili programu [ishuke hadi sufuri](https://learn.microsoft.com/azure/container-apps/scale-app)
  na isiwe na gharama za matumizi ikiwa haitumiki.
- `maxReplicas: 2`, kiwango cha juu kinachoruhusiwa na kiolezo.
- Ushikamanifu wa kipindi `none`, hali ya marekebisho moja, na 0.25 vCPU pamoja na 0.5 GiB kwa kila
  nakala.
- Kikomo cha kila siku cha uingizaji wa Log Analytics na uhifadhi wa siku 30.
- Bajeti ya kila mwezi yenye arifa za 50% na 90% ya gharama halisi na 100% ya
  gharama iliyokadiriwa.
- Picha inayovutwa kwa kutumia utambulisho unaodhibitiwa, na tokeni nasibu za bearer zinazopitishwa kama
  siri. Seva hukataa kuanza ikiwa imefungwa nje ya loopback huku tokeni za majaribio za umma zikiwa
  zinatumika.

> [!WARNING]
> Kiolezo huweka faili ya SQLite kwenye hifadhi ya Azure Files. Hilo hufanya
> zoezi hili liwe na kipengele kimoja tu kinachobadilika, lakini SQLite kwenye mfumo wa faili wa mtandao ni
> salama tu kwa matumizi machache sambamba, kulingana na
> [mwongozo wa SQLite wenyewe](https://www.sqlite.org/useovernet.html). Kwa
> trafiki halisi, weka mkataba huohuo wa hifadhi kwenye hifadhidata inayodhibitiwa.

Tekeleza kwa kutumia PowerShell 7 na Azure CLI. `az acr build` huunda picha ndani ya
Azure, kwa hiyo huhitaji Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Hati huchapisha URL ya MCP na kuweka `TWO_REPLICAS_TOKEN` na
`TWO_REPLICAS_BOB_TOKEN` katika kipindi chako cha PowerShell bila kuvichapisha.

Ili kupima nakala mbili zilizo tayari, ongeza kiwango cha chini kwa muda wa kupima tu:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Ili kupima uanzishaji baridi, subiri hadi programu ishuke hadi sufuri. Kupunguza kiwango
hufanyika baada ya muda wa kusubiri, kwa hiyo hakikisha kwa kutumia
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Kisha endesha mteja tena. Ombi lake la kwanza linajumuisha uanzishaji wa nakala.

Majina ya nakala hutokana na kigezo cha mazingira cha `CONTAINER_APP_REPLICA_NAME` .
Utendakazi wa hifadhi na ulinganishaji wa ufuatiliaji hutokana na
[kumbukumbu za kiweko katika Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Pima gharama halisi katika lango la Azure: fungua **Usimamizi wa Gharama** > **Uchanganuzi wa
Gharama**, weka wigo kuwa kikundi chako cha rasilimali, panga kwa **Kipimo**, na utumie
ubainifu wa kila siku. Linganisha na matokeo ya `cost_estimate.py` na urekebishe
makadirio yako. Ruhusu siku moja ili data ifike.

Ondoa kila kitu:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Amri ya pili huchapisha `false` ufutaji unapokamilika.

## Thibitisha

Endesha majaribio kutoka kwenye `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Matokeo yanayotarajiwa: `7 passed`. Kila jaribio huanzisha jozi yake ya nakala, kwa hiyo
seti huchukua dakika moja au mbili. Ongeza `-s` ili kuona jedwali la ucheleweshaji.

| Kigezo | Jaribio |
| --- | --- |
| Simu hubadilishana kati ya michakato miwili, na kishikio kutoka kwenye nakala moja hufanya kazi kwenye nyingine bila kichwa cha kipindi | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Mhusika mwingine anakatazwa kwenye nakala zote mbili, na ombi lisilo na tokeni hupata `401` | `test_other_principal_is_denied_on_either_replica` |
| Simamisha nakala iliyounda kishikio, endelea kufanya kazi kwenye nyingine, iwashe upya, na usome hali ileile kwenye zote mbili; bob bado amekataliwa | `test_recycling_a_replica_preserves_authorized_state` |
| Kuvurugika baada ya kuhifadhiwa kunajaribiwa tena kwa kutumia JSON-RPC mpya `id` na ufunguo uleule wa operesheni, bila kipengee kurudiwa; kutumia tena ufunguo huo kwa hoja tofauti hukataliwa | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Kitambulisho kimoja cha ufuatiliaji huunganisha kisawazisha na nakala zote mbili; ombi lisilo sahihi la `traceparent` huanzisha ufuatiliaji mpya | `test_traceparent_correlates_spans_across_replicas` |
| Ucheleweshaji wa kuanza kwa baridi na kwa hali ya joto, maombi kwa kila nakala, na utendakazi wa hifadhi hupimwa, huhesabiwa kwa njia tatu, na kuingizwa kwenye makadirio yenye lebo | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Nakala iliyofungwa nje ya loopback hukataa tokeni za majaribio za umma | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Jipime:

- Kwa nini kisawazisha kinaweza kuhamishia ombi kwa nakala nyingine hitilafu ya muunganisho inapotokea, lakini si baada ya kuwa
  kimekwisha kutuma ombi?
- Nini kingeenda vibaya ikiwa jaribio tena lingetumia ufunguo uleule wa operesheni lakini kubadilisha
  kipengee?
- Ni namba zipi kwenye jedwali zingebadilika kwenye Azure, na zipi zingebaki
  vilevile?

## Chanzo cha maelezo

Vipimo (2026-07-28):

- [Kutokuwa na hali](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  na [`_meta` muktadha wa ufuatiliaji](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Usafirishaji wa HTTP unaotiririshwa](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Usajili na kughairi](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK ya Python `mcp==2.3.0`
([toleo](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, na `streamable_http_app()` kwa kutumia
  `stateless_http=True` na `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` hubeba ya mteja `_meta`, ikijumuisha
  `traceparent`: `src/mcp/server/mcpserver/context.py` na
  `src/mcp/server/context.py`.
- JSON-RPC mpya `id` kwa kila ombi: `src/mcp/shared/jsonrpc_dispatcher.py`.
- A `502` kutoka kwa kisawazisha hujitokeza kama `MCPError` yenye msimbo `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, kwenye Microsoft Learn:

- [Muhtasari wa ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [ushikamanifu wa kipindi](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  na [mipangilio ya ingress ya mazingira](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Kanuni za kuongeza ukubwa na vikomo vya nakala](https://learn.microsoft.com/azure/container-apps/scale-app),
  [uchunguzi wa afya](https://learn.microsoft.com/azure/container-apps/health-probes),
  na [milima ya hifadhi ya Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Malipo na ruzuku ya bila malipo](https://learn.microsoft.com/azure/container-apps/billing)
  na [vigezo vya mazingira vilivyojengewa ndani](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Muda wa mwisho wa Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  na [vikomo vya vichochezi vya HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Unda bajeti](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  na [kikomo cha kila siku cha Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Bei: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), na
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Waandishi wa kozi walikusanya na kukagua sintaksia ya `infra/main.bicep` (Bicep CLI 0.49.2,
bila maonyo) na kuchanganua `infra/deploy.ps1` bila makosa. Haikuthibitishwa:
upelekaji wa kiolezo, uundaji wa picha, uendeshaji wa hati ya upelekaji,
ufungaji wa SQLite kwenye Azure Files, ufutaji wa bajeti, hoja za KQL, gharama halisi,
na jinsi Container Apps au Functions zinavyoshughulikia `subscriptions/listen`
mtiririko mrefu.

## Kinachofuata

Rudi kwenye [maabara ya 10, mikakati ya upelekaji](../README.md), au soma
[kuongeza ukubwa wa programu ya MCP isiyo na hali](../../../05-AdvancedTopics/mcp-scaling/README.md)
kwa mifumo ya uzalishaji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->