# Изпълнете същото извикване върху две реални реплики

> Този урок е насочен към [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Този избираем модул надгражда [лабораторно упражнение 10, стратегии за внедряване](../README.md). Започвате с
два MCP сървъра като отделни процеси на операционната система, поставяте балансьор с алгоритъм round-robin
пред тях и им давате едно общо хранилище. След това умишлено повреждате единия
и проверявате дали извикващият ви не забелязва.

Представете си гардероб с двама служители и една стойка. Номерът на билета ви е
на стойката, а не в паметта на служителя, така че всеки от тях може да вземе
палтото ви. Служителят все пак проверява дали билетът е ваш. Ако единият излезе
в почивка, другият продължава работа със същата стойка.

Отделете 45–60 минути за локалната част. Частта за Azure е незадължителна.

## Какво ще научите

- Защо сървър от 2026-07-28 не се нуждае от афинитет на сесиите и какво го замества.
- Как генериран от сървъра маркер остава обвързан с извикващия, който го е създал, във
  всяка реплика.
- Как безопасно да повторите опита, когато реплика се повреди след записването: ново JSON-RPC
  `id`, същият ключ на операцията в приложението и без дублиране на страничния ефект.
- Как W3C `traceparent` в `_meta` ви позволява да свързвате следи от различни
  реплики.
- Как да измервате латентността при студен и топъл старт, броя извиквания на реплика и операциите с хранилището, а след това да превърнете тези стойности в
  оценка на разходите *оценка*.
- Защо дълъг `subscriptions/listen` потокът и ограниченията във времето за безсървърно изпълнение са в
  различни посоки.

## Предварителни изисквания

- Завършете [безсъстоянийните заявки и изричните маркери](../../../03-GettingStarted/17-stateless-core/README.md).
  В това упражнение репликите от един процес се преместват в реални процеси.
- Прочетете [абонаментите и събитията при промяна](../../../03-GettingStarted/19-subscriptions/README.md)
  за сравнителната таблица по-нататък в това упражнение.
- CPython 3.13.17 (целта на курса) и `mcp==2.3.0`. Записаните изпълнения
  по-долу са направени с CPython 3.13.14 под Windows.
- За локалната част не са нужни Docker, облачен акаунт, API за модел или идентификационни данни.

## Как е устроен наборът от компоненти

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

| Файл | Предназначение |
| --- | --- |
| `server.py` | Една реплика. Безсъстоятелен Streamable HTTP `MCPServer` с JSON отговори. Инструменти `create_basket`, `add_item`, и `view_basket`. Свързва bearer token с principal, добавя `x-replica` и `x-replica-pid` заглавки на отговорите и предоставя `/healthz`. |
| `balancer.py` | Малък обратен балансьор с алгоритъм round-robin. Той никога не прикрепя извикващ към определена реплика. Ако не може да се свърже, опитва следващата реплика. Ако реплика се повреди след изпращането на заявката, връща `502` с `x-upstream-error: after-send`, защото не може да знае дали инструментът е извършил записването. |
| `fleet.py` | Стартира двете реплики и балансьора на временни loopback портове, изчаква `/healthz` със зададен краен срок и прекратява или рестартира реплика. |
| `client.py` | Изпълнява сценария, записва коя реплика е обработила всяка заявка, повтаря опитите безопасно и отпечатва измерванията. |
| `cost_estimate.py` | Превръща измерените стойности в обозначена оценка на разходите. |
| `test_two_replicas.py` | Седем теста, които доказват инвариантите. |
| `Dockerfile`, `../infra/` | Незадължително внедряване в Azure Container Apps. Авторите на курса не са го изпълнявали. |

Балансьорът е отделен процес, а не round-robin логика от страната на клиента. Цикъл
от страната на клиента би могъл сам да избира реплики, но тогава клиентът ви би знаел
за репликите — точно това, което истинският балансьор на натоварването скрива. С прокси
клиентът вижда един URL, както би било в Azure.

## Изпълнение

От главната директория на хранилището:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Под macOS или Linux използвайте `python3` ако `python` не е в пътя за търсене.

### Очакван изход

Идентификаторите на процесите, портовете, trace ID и времената се различават при всяко изпълнение. Редът на репликите
може да започне с `B`. Това е от записано изпълнение:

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

Всеки `[A#9:502 -> B#10:200]` журнал изброява репликата и JSON-RPC `id`, както и
HTTP състоянието при всеки опит. Кодът за изход на Windows при прекратен процес е
`1`. Кодът за изход `70` идва от тестовата кука, която прекратява реплика, след като тя
извърши записването.

## Защо не е нужен афинитет на сесиите

Спецификацията определя MCP като безсъстоятелен протокол. В
[Безсъстоятелност](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
сървърите **НЕ ТРЯБВА** да изискват клиентът да използва повторно същата връзка или
процес, а състоянието, което обхваща няколко заявки, **ТРЯБВА** да се посочва чрез изричен
идентификатор, който клиентът подава във всяка заявка. Транспортът
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
премахна сесиите на ниво протокол, така че няма `Mcp-Session-Id` по какво да се маршрутизира.

Така на вашия код остават две задачи:

1. **Съхранявайте състоянието извън процеса.** Двете реплики отварят един и същ SQLite файл.
   Всяко извикване на инструмент отваря собствена кратка транзакция, а при записите се използва
   `BEGIN IMMEDIATE`, така че двата процеса никога не застъпват частично изпълнени записи.
2. **Упълномощавайте всяко използване на маркер.** `create_basket` връща
   непредвидим `basket_id`, а хранилището записва principal, който го притежава
   . `view_basket` и `add_item` проверяват кошницата *и* собственика. bob
   получава същия `Basket unavailable` отговор за чужда кошница, както и за
   несъществуваща кошница, така че грешката не потвърждава, че маркерът
   е истински.

Тъй като и двете задачи се изпълняват в кода и данните, настройката за Azure Container Apps за
[афинитет на сесиите](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
остава на стойността си по подразбиране, `none`.

## Рестартирайте реплика, без да губите състоянието

`fleet.kill("A")` прекратява процеса на реплика A. Опитът за свързване на балансьора
се проваля, затова той изпраща заявката към B, която прочита кошницата от хранилището.
`fleet.restart("A")` стартира нов процес с нов идентификатор на процеса и нов
порт, а балансьорът получава новия адрес. След това рестартираната A обслужва
кошница, чието създаване не е видяла. Това е свойството за мащабиране навън: нито една реплика
не притежава нищо.

## Повторете опита без дублиране на страничния ефект

Опасната ситуация е, когато реплика извърши записването и след това се повреди, преди да
отговори. Тестовата кука прави точно това при извикването `cheese` :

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

Две правила правят повторния опит безопасен:

- **Нов JSON-RPC `id` за всеки опит.** Полето `id` свързва отговора единствено
  със заявката му. Спецификацията изисква то да се различава от всички заявки,
  за които изпращачът все още чака отговор, но не казва нищо за това дали операцията
  вече е изпълнена. SDK разпределя ново `id` за всеки опит, затова не
  използвайте `id` за откриване на дублирания.
- **Един и същ ключ на операцията за едно и също намерение.** `add_item` и
  `create_basket` изискват `operation_key`. Хранилището записва всеки ключ за съответния
  principal, заедно с отпечатък на аргументите и резултата, в същата
  транзакция като промяната. При повторение със същите аргументи се връща
  съхраненият резултат със `replayed: true`. Повторение с *различни* аргументи се
  отхвърля с `Operation key already used for a different request`.

`client.py` повтаря опитите само за инструменти, достъпни само за четене, или за извиквания с ключ на операцията.
Ключовете и кошниците изтичат, така че размерът на хранилището остава ограничен.

## Свързвайте следите между репликите

Спецификацията запазва `traceparent`, `tracestate`, а `baggage` ключовете
в [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
за W3C Trace Context. `client.py` изпраща един trace ID за цялата `cheese`
операция и нов span ID за всеки опит:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Балансьорът записва trace ID, който е препратил, а всяка реплика записва JSON
`tool_call` ред в журнала с `trace_id`, `parent_span_id`, `jsonrpc_id`, и
`operation_key`. В очаквания изход реплика A е записала извършения
опит, а реплика B — повторното възпроизвеждане; и двата са под trace
`ba68082fee58d280957fa593d06a6a0d`. Потърсете този ID и ще получите и двата span-а.
Неправилно оформен `traceparent` се игнорира и репликата започва нов trace.

В това упражнение се записват редове в журнал, а не се експортират span-ове на OpenTelemetry, така че можете
да ги прочетете без колектор. Имената на полетата съответстват на тези, които
би изпратил експортер.

## Измерете латентността, извикванията и операциите с хранилището

В таблицата за латентността има по един ред за всеки процес *на реплика*, така че рестартираната реплика
получава нов ред:

- **Стартиране, ms**: от създаването на процеса до състояние на готовност `/healthz`.
- **Студено стартиране, ms**: първата MCP заявка, обслужена от този процес.
- **Топло p50, ms**: медианата на останалите.
- **Заявки** и **операции с хранилището**: броят се от клиента, от всяка
  маршрутна точка на репликата `/stats` и от редовете в журнала. Тестовете проверяват дали
  тези три стойности съвпадат.

Това са измервания през loopback на една машина. Те показват къде отива времето,
например при стартиране на интерпретатора, но не представят латентността в облака. Тестовете проверяват
инварианти, а не прагове за време: и двете реплики са обслужвали заявки и състоянието се е запазило.

## Оценете разходите въз основа на измереното

`cost_estimate.py` е **оценка**, с етикет, указващ, че това е инженерна практика. Тя
не е сметка, ценоразпис или изискване на протокола:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

В курса не са включени цени, защото те се променят и зависят от региона и
валутата. Копирайте `prices.example.json` в `prices.json`, попълнете единичните
цени от свързаните страници с цени на Azure и изпълнете:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Оценката използва размери на vCPU и памет, съответстващи на `infra/main.bicep`. Тя
не изважда месечния безплатен лимит, защото той се споделя от всяко
приложение във вашия абонамент. Линейното мащабиране надценява изчислителните разходи за натоварено приложение и
ги подценява, когато `minReplicas` поддържа неактивните реплики в работен режим, затова сравнете оценката
с реалните стойности, ако внедрите приложението.

## Дълготрайни потоци и ограниченията на хостинг средата

Кратките извиквания на инструменти са подходящи за почти всяка хостинг среда. Един `subscriptions/listen` поток е
различен: това е една заявка, чийто отговор остава отворен.

| Въпрос | `subscriptions/listen` (протокол) | Azure Container Apps | Azure Functions, HTTP trigger |
| --- | --- | --- | --- |
| Колко дълго може да продължи една заявка? | Няма максимална продължителност в протокола. Потокът остава отворен, докато клиентът не го отмени, сървърът не го прекрати или транспортът не се затвори. | Входящият трафик: [таймаутът на заявка е 240 секунди](https://learn.microsoft.com/azure/container-apps/ingress-overview). Входящият трафик Premium, който работи в профил на натоварване с таксуване, добавя [таймаут за неактивна заявка от 4–30 минути](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (по подразбиране 4). | Функция, задействана от HTTP, трябва да отговори в рамките на [230 секунди](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) при всеки план. След това извикващият получава `502` докато функцията продължава да работи. |
| Отделно ограничение за изпълнението | Няма. | Няма ограничение за заявка извън това за входящия трафик. Репликите работят, докато не бъдат мащабирани надолу. | Таймаут на функцията: Consumption — 5 минути по подразбиране, максимум 10. Flex Consumption, Premium и Dedicated — 30 минути по подразбиране. |
| Какво става, когато потокът прекъсне неочаквано? | Транспортът [се затваря, без резултат за завършване](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Клиентът може да се свърже отново, трябва отново да изпрати `subscriptions/listen` и трябва да извлече текущото състояние, защото пропуснатите известия не се възпроизвеждат. | Същите правила на протокола. Мащабиране надолу или нова версия също могат да прекратят отворени потоци. | Същите правила на протокола, но това се случва много по-често. |
| Подходящо ли е за това упражнение | Не се използва. Инструментите в това упражнение са кратки извиквания. | Подходящо за кратки извиквания. Дългите потоци изискват клиент, който се свързва отново и извлича данните повторно. | Кратките извиквания са подходящи. Дълготраен поток за слушане не се вписва в HTTP ограничението. |

Ограниченията на хостинг средата са факти за платформата. Дали приемането на чести повторни свързвания е
инженерна практика, а не изискване на протокола. Не е проверено дали ограничението от 240 секунди в
Container Apps прекъсва поток, който продължава да изпраща събития
в това упражнение. Изпробвайте го в собственото си внедряване, преди да разчитате на него.

## По избор: внедряване в Azure Container Apps с ограничен бюджет

> [!IMPORTANT]
> **НЕПРОВЕРЕНО внедряване.** Авторите на курса компилираха и провериха с линтер
> `infra/main.bicep` с Bicep CLI 0.49.2, но не създадоха образа или
> разположите. Стъпките създават таксуеми ресурси: Basic
> регистър на контейнери, акаунт за съхранение, работна област на Log Analytics и
> приложение за контейнери. Бюджетът изпраща предупреждения, но не спира разходите, а данните за разходите
> може да закъснеят с 8–24 часа. Изтрийте всичко, когато приключите.

`infra/main.bicep` ограничава внедряването:

- `minReplicas: 0` по подразбиране, така че приложението [се мащабира до нула](https://learn.microsoft.com/azure/container-apps/scale-app)
  и не генерира такси за използване, когато е неактивно.
- `maxReplicas: 2`, максималното, разрешено от шаблона.
- Прикрепване към сесия `none`, режим с една ревизия и 0.25 vCPU с 0.5 GiB за всяка
  реплика.
- Дневен лимит за приемане на данни в Log Analytics и 30-дневно съхранение.
- Месечен бюджет с предупреждения при 50% и 90% от действителните разходи и при 100% от
  прогнозните разходи.
- Изображението се изтегля с управлявана самоличност, а произволни bearer токени се предават като
  тайна. Сървърът отказва да стартира извън loopback интерфейса с публичните тестови
  токени.

> [!WARNING]
> Шаблонът монтира файла SQLite от споделен ресурс Azure Files. Така упражнението
> остава с една променлива, но SQLite върху мрежова файлова система е
> безопасен само при ниска конкурентност, според
> [собствените указания на SQLite](https://www.sqlite.org/useovernet.html). За истински
> трафик поставете същия договор за съхранение в управлявана база данни.

Разположете с PowerShell 7 и Azure CLI. `az acr build` създава образа в
Azure, така че не ви е необходим Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Скриптът извежда MCP URL и задава `TWO_REPLICAS_TOKEN` и
`TWO_REPLICAS_BOB_TOKEN` в сесията ви на PowerShell, без да ги извежда.

За да измерите две затоплени реплики, увеличете минималния брой само докато измервате:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

За да измерите студено стартиране, изчакайте, докато приложението се мащабира до нула. Намаляването на мащаба
настъпва след период на изчакване, затова проверете с
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
След това стартирайте клиента отново. Първата му заявка включва стартирането на репликата.

Имената на репликите се получават от променливата на `CONTAINER_APP_REPLICA_NAME` средата.
Операциите със хранилището и корелацията на следите се получават от
[конзолните регистрационни файлове в Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Измерете действителните разходи в портала на Azure: отворете **Управление на разходите** > **Разходи
анализ**, задайте обхвата на групата си ресурси, групирайте по **Измерител**, и използвайте
дневната детайлност. Сравнете я с `cost_estimate.py` резултата и коригирайте
предположенията си. Изчакайте един ден, докато данните пристигнат.

Изтрийте всичко:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Втората команда извежда `false` след приключване на изтриването.

## Проверка

Стартирайте тестовете от `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Очакван резултат: `7 passed`. Всеки тест стартира собствена двойка реплики, така че
пакетът отнема минута-две. Добавете `-s` за да видите таблицата със закъсненията.

| Критерий | Тест |
| --- | --- |
| Заявките се редуват между два процеса, а манипулатор от едната реплика работи и в другата без заглавка за сесия | `test_calls_alternate_and_handle_works_on_both_replicas` |
| На друг принципал се отказва достъп и в двете реплики, а заявка без токен получава `401` | `test_other_principal_is_denied_on_either_replica` |
| Спрете репликата, създала манипулатор, продължете да работите с другата, рестартирайте я и прочетете същото състояние и в двете; достъпът на bob все още е отказан | `test_recycling_a_replica_preserves_authorized_state` |
| Срив след потвърждаване се повтаря с нов JSON-RPC `id` и същия ключ за операция, без дублиран елемент; повторното използване на ключа с различни аргументи се отказва | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Един идентификатор на следа свързва балансьора и двете реплики; неправилно форматиран `traceparent` стартира нова следа | `test_traceparent_correlates_spans_across_replicas` |
| Измерват се студеното и топлото закъснение, заявките за всяка реплика и операциите със хранилището; броят им се отчита по три начина и се включва в оценка с етикет | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Реплика, достъпна извън loopback интерфейса, отказва публичните тестови токени | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Проверете знанията си:

- Защо балансьорът може да премине към друга реплика при грешка на връзката, но не и след като е
  изпратил заявката?
- Какво би се объркало, ако при повторния опит се използва същият ключ за операция, но се промени
  елементът?
- Кои числа в таблицата биха се променили в Azure и кои биха останали
  същите?

## Произход на източниците

Спецификация (2026-07-28):

- [Липса на състояние](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  и [`_meta` контекст на следата](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Транспорт Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Абонаменти и анулиране](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([издание](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, и `streamable_http_app()` с
  `stateless_http=True` и `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` предава клиентския `_meta`, включително
  `traceparent`: `src/mcp/server/mcpserver/context.py` и
  `src/mcp/server/context.py`.
- Нов JSON-RPC `id` за всяка заявка: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Грешка `502` от балансьора се показва като `MCPError` с код `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, в Microsoft Learn:

- [Общ преглед на входящия трафик](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [прикрепване към сесия](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  и [настройки за входящия трафик в средата](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Правила за мащабиране и ограничения за репликите](https://learn.microsoft.com/azure/container-apps/scale-app),
  [проверки за състоянието](https://learn.microsoft.com/azure/container-apps/health-probes),
  и [монтиране на хранилище Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [таксуване и безплатен кредит](https://learn.microsoft.com/azure/container-apps/billing)
  и [вградени променливи на средата](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [времеви ограничения на Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  и [ограничения за HTTP тригери](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Създаване на бюджети](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  и [дневен лимит на Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Цени: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), и
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Авторите на курса компилираха и провериха `infra/main.bicep` (Bicep CLI 0.49.2,
без предупреждения) и анализираха `infra/deploy.ps1` без грешки. Непроверени са:
разполагането на шаблона, компилацията на образа, изпълнението на скрипта за разполагане,
заключването на SQLite в Azure Files, изтриването на бюджета, KQL заявките, действителните разходи,
как Container Apps или Functions обработват дълъг `subscriptions/listen`
поток.

## Какво следва

Върнете се към [лабораторно упражнение 10 — стратегии за разполагане](../README.md), или прочетете
[мащабиране на приложение MCP без състояние](../../../05-AdvancedTopics/mcp-scaling/README.md)
за шаблони за продукционна среда.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->