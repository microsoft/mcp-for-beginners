# Покрените исти позив на две стварне реплике

> Ова лекција прати [спецификацију MCP-а 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ова изборна лекција надовезује се на [лабораторијску вежбу 10, стратегије примене](../README.md). Покренућете
два MCP сервера као засебне процесе оперативног система, испред њих поставити
прокси са расподелом захтева по принципу round-robin и дати им заједничко складиште. Затим ћете намерно
изазвати квар на једном серверу и проверити да позивалац то не примети.

Замислите гардеробу са два гардеробера и једним сталком. Број ваше картице је
на сталку, а не у памћењу гардеробера, па било који од њих може да вам донесе
капут. Гардеробер ипак проверава да ли је картица ваша. Ако један гардеробер
направи паузу, други наставља да ради са истог сталка.

За локални део издвојте 45–60 минута. Azure део је опционалан.

## Шта ћете научити

- Зашто серверу у верзији 2026-07-28 није потребно лепљење сесије и шта га замењује.
- Како идентификатор који издаје сервер остаје везан за позиваоца који га је креирао на
  свакој реплици.
- Како безбедно поновити захтев ако реплика откаже након потврде промене: нови JSON-RPC
  `id`, исти кључ операције у апликацији и без дуплираног споредног ефекта.
- Како заглавље `traceparent` у `_meta` W3C Trace Context
  омогућава спајање распона са различитих реплика.
- Како измерити латенцију при хладном и топлом старту, број позива по реплици и операције складишта,
  па затим претворити те бројеве у процену *трошкова*.
- Зашто дугачак `subscriptions/listen` ток и серверлес временска ограничења
  воде у различитим правцима.

## Предуслови

- Завршите вежбу [захтеви без стања и експлицитни идентификатори](../../../03-GettingStarted/17-stateless-core/README.md).
  У овој лабораторијској вежби премештају се реплике из истог процеса у засебне процесе.
- Прочитајте о [претплатама и догађајима промена](../../../03-GettingStarted/19-subscriptions/README.md)
  ради упоредне табеле касније у овој лабораторијској вежби.
- CPython 3.13.17 (верзија која се користи у курсу) и `mcp==2.3.0`. Забележена покретања
  испод користила су CPython 3.13.14 на Windows-у.
- За локални део нису потребни Docker, налог за облак, API модела ни акредитиви.

## Како се уклапају компоненте тестног окружења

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

| Датотека | Улога |
| --- | --- |
| `server.py` | Једна реплика. Stateless Streamable HTTP `MCPServer` са JSON одговорима. Алатке `create_basket`, `add_item`, и `view_basket`. Повезује токен носиоца са главним лицем, додаје `x-replica` и `x-replica-pid` заглавља одговора и излаже `/healthz`. |
| `balancer.py` | Мали обрнути прокси са расподелом захтева по принципу round-robin. Никада не везује позиваоца за одређену реплику. Ако не може да се повеже, покушава са следећом репликом. Ако реплика откаже након слања захтева, враћа `502` са `x-upstream-error: after-send`, јер не може да зна да ли је алатка потврдила промену. |
| `fleet.py` | Покреће обе реплике и балансер на привременим loopback портовима, чека да `/healthz` са временским ограничењем, па гаси или поново покреће реплику. |
| `client.py` | Покреће сценарио, бележи која је реплика обрадила сваки захтев, безбедно покушава поново и исписује мерења. |
| `cost_estimate.py` | Претвара измерене бројеве у означену процену трошкова. |
| `test_two_replicas.py` | Седам тестова који доказују инваријанте. |
| `Dockerfile`, `../infra/` | Опционално постављање у Azure Container Apps. Аутори курса га нису покренули. |

Балансер је засебан процес, а не round-robin логика на страни клијента. Клијентска
петља би могла сама да бира реплике, али би тада клијент знао
за реплике, што је управо оно што прави балансер опслуживања скрива. Уз прокси
клијент види један URL, као што би га видео у Azure-у.

## Покрените је

Из основног директоријума репозиторијума:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

На macOS-у или Linux-у користите `python3` ако `python` није у вашој путањи.

### Очекивани излаз

ИД-ови процеса, портови, ИД-ови трагова и времена разликују се при сваком покретању. Редослед реплика
може почети са `B`. Ово је из забележеног покретања:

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

Сваки `[A#9:502 -> B#10:200]` траг приказује реплику, JSON-RPC `id`и
HTTP статус за сваки покушај. Windows излазни код угашеног процеса је
`1`. Излазни код `70` долази од тестне удице која обара реплику након што она
потврди промену.

## Зашто није потребно лепљење сесије

Спецификација дефинише MCP као протокол без стања. У складу са
[одсуством стања](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
сервери **НЕ БИ ТРЕБАЛО ДА** захтевају да клијент поново користи исту везу или
процес, а стање које обухвата више захтева **МОРА** да буде наведено експлицитним
идентификатором који клијент прослеђује уз сваки захтев. Транспорт
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
уклонио је сесије на нивоу протокола, тако да нема `Mcp-Session-Id` по коме би се захтеви усмеравали.

То оставља два задатка вашем коду:

1. **Чувајте стање изван процеса.** Обе реплике отварају исту SQLite датотеку.
   Сваки позив алатке отвара засебну кратку трансакцију, а за уписе се користи
   `BEGIN IMMEDIATE`, тако да се два процеса никада не преплићу усред уписа.
2. **Овластите свако коришћење идентификатора.** `create_basket` враћа непредвидив
   идентификатор `basket_id`, а складиште бележи главно лице које га поседује.
   га. `view_basket` и `add_item` потражите корпу *и* власника. bob
   добија исти `Basket unavailable` одговор за туђу корпу као и за корпу која
   не постоји, па грешка не потврђује да је идентификатор
   стварно важећи.

Пошто су оба задатка решена у коду и подацима, поставка Azure Container Apps за
[лепљење сесије](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
остаје на подразумеваној вредности, `none`.

## Поново покрените реплику и сачувајте стање

`fleet.kill("A")` завршава процес реплике A. Покушај повезивања балансера
не успева, па се захтев шаље реплици B, која чита корпу из складишта.
`fleet.restart("A")` покреће нови процес са новим ИД-ом процеса и новим
портом, а балансеру се јавља нова адреса. Поново покренута реплика A затим опслужује
корпу чије креирање није ни видела. То је својство хоризонталног скалирања: ниједна реплика
није власник ничега.

## Поновите захтев без дуплираног споредног ефекта

Опасан је случај када реплика потврди промену, а затим откаже пре него што
одговори. Тестна удица управо то ради за позив `cheese` :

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

Два правила чине поновни покушај безбедним:

- **Нови JSON-RPC `id` за сваки покушај.** Поље `id` повезује само одговор
  са његовим захтевом. Спецификација налаже да се оно разликује од поља у сваком захтеву
  на који пошиљалац још чека, али не говори ништа о томе да ли је посао
  већ обављен. SDK додељује нови `id` за сваки покушај, зато немојте
  користити `id` за откривање дупликата.
- **Исти кључ операције за исту намеру.** `add_item` и
  `create_basket` захтевају `operation_key`. Складиште чува сваки кључ, за свако
  главно лице, заједно са отиском аргумената и резултата, у истој
  трансакцији као и промена. Поновљени захтев са истим аргументима враћа
  сачувани резултат са `replayed: true`. Поновљени захтев са *другачијим* аргументима се
  одбија са `Operation key already used for a different request`.

`client.py` Поновне покушаје ради само за алатке које само читају или за позиве који носе кључ операције.
Кључеви и корпе истичу, тако да величина складишта остаје ограничена.

## Повежите трагове са различитих реплика

Спецификација резервише `traceparent`, `tracestate`, а `baggage` кључеве
у [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
заглављима `client.py` шаље један ИД трага за целу `cheese`
операцију и нови ИД распона за сваки покушај:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Балансер бележи ИД трага који је проследио, а свака реплика уписује JSON
`tool_call` ред евиденције са `trace_id`, `parent_span_id`, `jsonrpc_id`, и
`operation_key`. У очекиваном излазу, реплика A је забележила потврђени
покушај, а реплика B поновљену обраду, оба под трагом
`ba68082fee58d280957fa593d06a6a0d`. Потражите тај ИД и добићете оба распона.
Неисправан `traceparent` се занемарује, а реплика започиње нови траг.

Ова лабораторијска вежба уписује редове евиденције уместо да извози OpenTelemetry распоне, па
можете да их читате без колектора. Називи поља одговарају онима које би
извозник послао.

## Измерите латенцију, позиве и операције складишта

Табела латенције има по један ред за сваки процес *реплике*, тако да поново покренута реплика
добија нови ред:

- **Време покретања у ms**: од покретања процеса до здравог `/healthz`.
- **Хладни старт у ms**: првог MCP захтева који је тај процес обрадио.
- **Топли p50 у ms**: медијане преосталих захтева.
- **Захтеви** и **операције складишта**: које броје клијент, рута сваке
  реплике `/stats` и редови евиденције. Тестови проверавају да се
  сва три броја слажу.

Ово су мерења преко loopback-а на једном рачунару. Показују где одлази време,
на пример на покретање интерпретатора, али не представљају латенцију у облаку. Тестови проверавају
инваријанте, а не временске прагове: обе реплике су опслуживале захтеве и стање је опстало.

## Процените трошкове на основу измерених вредности

`cost_estimate.py` је **процена**, означена као инжењерска пракса. То
није рачун, ценовник нити захтев протокола:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Курс не испоручује цене, јер се оне мењају и зависе од региона и
валуте. Копирајте `prices.example.json` у `prices.json`, унесите јединичне
цене са повезаних страница са ценама Azure-а и покрените:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Процена користи величине vCPU-а и меморије које одговарају `infra/main.bicep`. Она
не одузима месечну бесплатну квоту, јер је та квота заједничка за све
апликације у вашој претплати. Линеарно скалирање прецењује рачунарске ресурсе за оптерећену апликацију, а
потцењује их када `minReplicas` одржава неактивне реплике покренутим, зато поредите процену
са стварним бројевима ако примените апликацију.

## Дуготрајни токови и ограничења окружења за хостовање

Кратки позиви алаткама одговарају скоро сваком хосту. Ток `subscriptions/listen` је
другачији: то је један захтев чији одговор остаје отворен.

| Питање | `subscriptions/listen` (протокол) | Azure Container Apps | Azure Functions, HTTP окидач |
| --- | --- | --- | --- |
| Колико дуго може да траје један захтев? | Протокол не поставља максимално трајање. Ток остаје отворен док га клијент не откаже, сервер га не заврши или се транспорт не затвори. | Временско ограничење захтева за [улазни саобраћај је 240 секунди](https://learn.microsoft.com/azure/container-apps/ingress-overview). Улазни саобраћај Premium нивоа, који ради на наменском профилу оптерећења који се наплаћује, додаје [временско ограничење неактивног захтева од 4–30 минута](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (подразумевано 4). | Функција која се покреће HTTP захтевом мора да одговори у року од [230 секунди](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) на сваком плану. После тога позивалац добија `502` док функција наставља да ради. |
| Засебно ограничење извршавања | Нема га. | Нема ограничења по захтеву осим улазног саобраћаја. Реплике раде док се не смањи број инстанци. | Временско ограничење функције: Consumption подразумевано 5 минута, највише 10. Flex Consumption, Premium и Dedicated: подразумевано 30 минута. |
| Шта се дешава када се ток неочекивано заврши? | Транспорт [се затвара без резултата о завршетку](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Клијент може поново да се повеже, мора поново да пошаље `subscriptions/listen` и требало би да преузме тренутно стање, јер се пропуштена обавештења не репродукују. | Иста правила протокола. Смањење броја инстанци или нова ревизија такође могу да прекину отворене токове. | Иста правила протокола, али се то дешава много чешће. |
| Погодност за ову лабораторијску вежбу | Не користи се. Алатке у овој лабораторијској вежби обављају кратке позиве. | Добро одговара кратким позивима. За дуге токове потребан је клијент који се поново повезује и поново преузима податке. | Кратки позиви одговарају. Дуготрајни ток за ослушкивање не уклапа се у HTTP ограничење. |

Ограничења хостовања су чињенице о платформи. Одлука о томе да ли су прихватљива честа поновна повезивања је
инжењерска пракса, а не захтев протокола. Није проверено да ли ограничење од 240 секунди у
Container Apps прекида ток који непрестано шаље догађаје
у овом окружењу. Тестирајте га на сопственој примени пре него што се ослоните на њега.

## Опционално: примените у Azure Container Apps уз мали буџет

> [!IMPORTANT]
> **НЕВЕРИФИКОВАНА примена.** Аутори курса су компајлирали и проверили линтовањем
> `infra/main.bicep` помоћу Bicep CLI 0.49.2, али нису направили слику нити
> распоредите га. Ови кораци креирају ресурсе који се наплаћују: основни
> регистар контејнера, налог за складиштење, радни простор Log Analytics и
> апликацију контејнера. Буџет шаље упозорења, али не зауставља потрошњу, а подаци о трошковима
> могу каснити 8–24 сата. Када завршите, уклоните све ресурсе.

`infra/main.bicep` одржава распоређивање малим:

- `minReplicas: 0` подразумевано, тако да се апликација [скалира на нулу](https://learn.microsoft.com/azure/container-apps/scale-app)
  и не ствара трошкове за коришћење док мирује.
- `maxReplicas: 2`највише што шаблон дозвољава.
- Афинитет сесије `none`, режим једне ревизије и 0,25 vCPU са 0,5 GiB по
  реплици.
- Дневно ограничење уноса података у Log Analytics и задржавање у трајању од 30 дана.
- Месечни буџет са упозорењима на 50% и 90% стварних трошкова и на 100%
  прогнозираних трошкова.
- Слика се преузима помоћу управљаног идентитета, а насумични bearer токени се прослеђују као
  тајна. Сервер одбија да се покрене ван loopback интерфејса ако су присутни јавни тестни
  токени.

> [!WARNING]
> Шаблон монтира SQLite датотеку са Azure Files дељеног ресурса. То своди
> ову вежбу на један покретни део, али SQLite преко мрежног система датотека
> безбедан је само при малом броју истовремених захтева, према
> [сопственим смерницама за SQLite](https://www.sqlite.org/useovernet.html). За стварни
> саобраћај, користите исти уговор складишта у управљаној бази података.

Распоредите помоћу PowerShell 7 и Azure CLI-ја. `az acr build` прави слику у
Azure-у, тако да вам Docker није потребан:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Скрипта исписује MCP URL и поставља `TWO_REPLICAS_TOKEN` и
`TWO_REPLICAS_BOB_TOKEN` у вашој PowerShell сесији, а да их не исписује.

Да бисте измерили две загрејане реплике, повећајте минимални број реплика само током мерења:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Да бисте измерили хладно покретање, сачекајте да се апликација скалира на нулу. Смањивање броја реплика
дешава се након периода хлађења, зато проверите помоћу
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Затим поново покрените клијента. Његов први захтев обухвата покретање реплике.

Имена реплика потичу из променљиве окружења `CONTAINER_APP_REPLICA_NAME` променљиве окружења.
Операције складишта и корелација трагова потичу из
[конзолних евиденција у Log Analytics-у](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Измерите стварне трошкове на Azure порталу: отворите **Управљање трошковима** > **анализу
трошкова**, подесите опсег на своју групу ресурса, групишите по **мерачу**, и изаберите
дневну грануларност. Упоредите је са својим `cost_estimate.py` излазом и прилагодите
своје претпоставке. Сачекајте један дан да подаци стигну.

Уклоните све ресурсе:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Друга команда исписује `false` када се брисање заврши.

## Провера

Покрените тестове из `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Очекивани резултат: `7 passed`. Сваки тест покреће сопствени пар реплика, па
извршавање пакета тестова траје минут или два. Додајте `-s` да бисте видели табелу кашњења.

| Критеријум | Тест |
| --- | --- |
| Позиви се наизменично упућују двама процесима, а ручица са једне реплике функционише на другој без заглавља сесије | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Други главни субјект се одбија на обе реплике, а захтев без токена добија `401` | `test_other_principal_is_denied_on_either_replica` |
| Угасите реплику која је креирала ручицу, наставите рад на другој, поново је покрените и прочитајте исто стање на обе; bob је и даље одбијен | `test_recycling_a_replica_preserves_authorized_state` |
| Пад након потврде трансакције поново се покушава са новим JSON-RPC `id` и истим кључем операције, без дуплирања ставке; поновна употреба кључа са другачијим аргументима се одбија | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Један ID трага повезује балансер и обе реплике; неисправан `traceparent` започиње нови траг | `test_traceparent_correlates_spans_across_replicas` |
| Мере се хладно и топло кашњење, захтеви по реплици и операције складишта, броје се на три начина и уносе у процену са ознакама | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Реплика везана ван loopback интерфејса одбија јавне тестне токене | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Проверите своје знање:

- Зашто балансер може да преусмери захтев након грешке везе, али не и након што је
  послао захтев?
- Шта би пошло наопако када би се при поновном покушају користио исти кључ операције, али би се променила
  ставка?
- Који бројеви у табели би се променили на Azure-у, а који би остали
  исти?

## Порекло извора

Спецификација (2026-07-28):

- [Без стања](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  и [`_meta` контекст трага](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Транспорт Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Претплате и отказивање](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([издање](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, и `streamable_http_app()` са
  `stateless_http=True` и `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` преноси клијентов `_meta`, укључујући
  `traceparent`: `src/mcp/server/mcpserver/context.py` и
  `src/mcp/server/context.py`.
- Нови JSON-RPC `id` по захтеву: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Грешка `502` коју прикаже балансер, постаје `MCPError` са кодом `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure документација на Microsoft Learn-у:

- [Преглед улазног саобраћаја](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [афинитет сесије](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  и [поставке улазног саобраћаја окружења](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Правила скалирања и ограничења броја реплика](https://learn.microsoft.com/azure/container-apps/scale-app),
  [здравствене пробе](https://learn.microsoft.com/azure/container-apps/health-probes),
  и [монтирање Azure Files складишта](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Наплата и бесплатни кредит](https://learn.microsoft.com/azure/container-apps/billing)
  и [уграђене променљиве окружења](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [временска ограничења Azure Functions-а](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  и [ограничења HTTP окидача](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Креирање буџета](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  и [дневно ограничење за Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Цене: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), и
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Аутори курса су компајлирали и проверили линтером `infra/main.bicep` (Bicep CLI 0.49.2,
без упозорења) и обрадили `infra/deploy.ps1` без грешака. Није проверено:
распоређивање шаблона, прављење слике, покретање скрипте за распоређивање,
SQLite закључавање у Azure Files-у, брисање буџета, KQL упити, стварни трошкови,
као ни начин на који Container Apps или Functions обрађују дугачак `subscriptions/listen`
ток.

## Шта следи

Вратите се на [лабораторијску вежбу 10, стратегије распоређивања](../README.md), или прочитајте како да
[скалирате MCP апликацију без стања](../../../05-AdvancedTopics/mcp-scaling/README.md)
за обрасце примене у продукцији.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->