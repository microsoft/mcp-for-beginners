# Изпълнете едно и също извикване на две реални реплики

> Този урок е насочен към [спецификацията MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Това избираемо занятие надгражда [лабораторно упражнение 10 за стратегиите за внедряване](../README.md). Ще стартирате
два MCP сървъра като отделни процеси на операционната система, ще поставите прокси с редуване на заявките
отпред и ще им предоставите общо хранилище. След това умишлено ще повредите единия
от тях и ще проверите дали клиентът ви ще забележи.

Представете си гардероб с двама служители и една стойка. Номерът на билета ви е
на стойката, а не в паметта на служителя, така че всеки от двамата може да вземе
палто ви. Служителят обаче проверява дали билетът е ваш. Ако единият служител
излезе в почивка, другият продължава да работи от същата стойка.

Отделете 45–60 минути за локалната част. Частта за Azure е по избор.

## Какво ще научите

- Защо сървър от 2026-07-28 не се нуждае от прилепване на сесиите и какво го заменя.
- Как създаденият от сървъра идентификатор остава обвързан с клиента, който го е създал, на
  всяка реплика.
- Как безопасно да повторите опита, ако реплика се прекъсне след записването: нов JSON-RPC
  `id`, същият ключ за операцията в приложението и без дублиране на страничния ефект.
- Как W3C `traceparent` в `_meta` ви позволява да обединявате трасировки от различни
  реплики.
- Как да измервате латентността при студен и топъл старт, броя извиквания за всяка реплика и операциите с хранилището, а след това да преобразувате броя им в
  разходите и да направите *оценка*.
- Защо дълъг `subscriptions/listen` поток и ограниченията във времето на безсървърните среди водят в
  различни посоки.

## Предварителни изисквания

- Преминете [към безсъстоятелните заявки и явните идентификатори](../../../03-GettingStarted/17-stateless-core/README.md).
  В това упражнение репликите от процеса ви ще бъдат преместени в реални процеси.
- Прочетете [за абонаментите и събитията при промяна](../../../03-GettingStarted/19-subscriptions/README.md)
  за таблицата за сравнение по-нататък в това упражнение.
- CPython 3.13.17 (целевата версия в курса) и `mcp==2.3.0`. Записаните резултати
  по-долу са получени с CPython 3.13.14 в Windows.
- За локалната част не са нужни Docker, облачен акаунт, API за модел или идентификационни данни.

## Как е свързана тестовата среда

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
| `server.py` | Една реплика. Безсъстоятелен Streamable HTTP `MCPServer` с JSON отговори. Инструменти `create_basket`, `add_item`и `view_basket`. Свързва токен за носител с главен потребител, добавя `x-replica` и `x-replica-pid` заглавки на отговорите и предоставя `/healthz`. |
| `balancer.py` | Малък обратен прокси с редуване на заявките. Той никога не закрепва клиента към дадена реплика. Ако не може да се свърже, опитва следващата реплика. Ако дадена реплика се прекъсне след изпращането на заявката, връща `502` с `x-upstream-error: after-send`, защото не може да знае дали инструментът е извършил записването. |
| `fleet.py` | Стартира двете реплики и балансьора на временни loopback портове, изчаква `/healthz` със зададен краен срок и прекратява или рестартира реплика. |
| `client.py` | Изпълнява сценария, записва коя реплика е обработила всяка заявка, безопасно повтаря опитите и извежда измерванията. |
| `cost_estimate.py` | Преобразува измерените стойности в означена оценка на разходите. |
| `test_two_replicas.py` | Седем теста, които доказват инвариантите. |
| `Dockerfile`, `../infra/` | Незадължително внедряване в Azure Container Apps. Авторите на курса не са го изпълнявали. |

Балансьорът е отделен процес, а не балансьор с редуване на заявките от страна на клиента. Един
цикъл от страна на клиента би могъл сам да избира реплики, но тогава клиентът ви би знаел
за репликите, а това е точно онова, което реалният балансьор на натоварването скрива. С прокси
клиентът вижда един URL, както би било и в Azure.

## Изпълнение

От основната директория на хранилището:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

В macOS или Linux използвайте `python3` ако `python` не е в пътя ви за търсене.

### Очакван резултат

Идентификаторите на процесите, портовете, идентификаторите на трасировките и времетраенето са различни при всяко изпълнение. Редът на репликите
може да започне с `B`. Ето резултат от записано изпълнение:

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

Всяка `[A#9:502 -> B#10:200]` следа съдържа репликата, JSON-RPC `id`и
състоянието HTTP за всеки опит. В Windows кодът за изход на прекратен процес е
`1`. Кодът за изход `70` идва от тестовата кука, която прекъсва реплика след като тя
извърши записването.

## Защо не е необходимо прилепване на сесиите

Спецификацията прави MCP протокол без състояние. В
[сървърите без състояние](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
НЕ ТРЯБВА **да изискват от клиента да използва повторно същата връзка или** процес, а състоянието, което обхваща няколко заявки,
ТРЯБВА **да се посочва чрез изричен** идентификатор, който клиентът изпраща с всяка заявка. Транспортът
Streamable HTTP
[премахна сесиите на ниво протокол, така че няма](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
за маршрутизиране. `Mcp-Session-Id` Така за кода ви остават две задачи:

Дръжте състоянието извън процеса:

1. **И двете реплики отварят един и същ SQLite файл..** Всяко извикване на инструмент отваря собствена кратка транзакция, а при записване се използва
   , така че двата процеса никога не преплитат незавършени записи.
   `BEGIN IMMEDIATE`Оторизирайте всяко използване на идентификатор
2. **връща.** `create_basket` непредсказуем
   , а хранилището записва главния потребител, на когото принадлежи `basket_id`той.
   и `view_basket` търсят кошницата `add_item` и *собственика. bob* получава същия
   отговор за чужда кошница, както и за `Basket unavailable` несъществуваща кошница, така че грешката не потвърждава, че идентификаторът е
   валиден.
   Тъй като и двете задачи се изпълняват в кода и данните, настройката на Azure Container Apps за

прилепване на сесиите
[остава със стойността си по подразбиране,](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
Рециклирайте реплика и запазете състоянието `none`.

## завършва процеса на реплика A. Опитът за свързване на балансьора

`fleet.kill("A")` се проваля, затова той изпраща заявката към B, която прочита кошницата от хранилището.
стартира нов процес с нов идентификатор на процес и нов
`fleet.restart("A")` порт, а балансьорът получава новия адрес. След рестартирането A обслужва
кошница, чието създаване тя не е наблюдавала. Това е свойството за хоризонтално мащабиране: нито една реплика
не притежава нищо.
Повторете опита без дублиране на страничен ефект

## Опасен е случаят, когато реплика извърши записването и след това прекъсне работата си, преди да

отговори. Тестовата кука прави точно това при извикването
: `cheese` Повторението е безопасно благодарение на две правила:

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

Нов JSON-RPC

- **за всеки опит `id` Поле.** свързва отговор единствено `id` със заявката си. Спецификацията изисква то да е различно от всеки номер на заявка,
  на който подателят все още чака отговор, но не указва дали действието
  вече е извършено. SDK заделя нов
  за всеки опит, затова не използвайте `id` за откриване на дубликати.
  Един и същ ключ за операцията при едно и също намерение `id` и
- **изисквайте.** `add_item` . Хранилището записва всеки ключ за всеки
  `create_basket` главен потребител, заедно с отпечатък на аргументите и резултата, в същата `operation_key`транзакция, в която се извършва промяната. При повторение със същите аргументи се връща
  записаният резултат с
  . Повторение с
  различни `replayed: true`аргументи се *отхвърля с* Повторните опити са разрешени само за инструменти само за четене или за извиквания с ключ за операция.
  Ключовете и кошниците изтичат, така че размерът на хранилището остава ограничен. `Operation key already used for a different request`.

`client.py` Повторни опити се правят само за инструменти само за четене или за извиквания с ключ за операция.
Свързвайте трасировките между репликите

## Спецификацията запазва

, както и `traceparent`, `tracestate`ключовете `baggage` в
за W3C Trace Context. [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
изпраща един идентификатор на трасировка за цялата `client.py` операция и нов идентификатор на спан за всеки опит: `cheese`
Балансьорът записва идентификатора на трасировка, който е препратил, а всяка реплика записва JSON

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

ред в журнала с
`tool_call` , и `trace_id`, `parent_span_id`, `jsonrpc_id`. В очаквания резултат реплика A е записала извършения
`operation_key`опит, а реплика B — повторението, и двете под идентификатора на трасировка
. Потърсете този идентификатор и ще получите и двата спана.
`ba68082fee58d280957fa593d06a6a0d`Неправилно форматиран
се игнорира и репликата започва нова трасировка. `traceparent` В това упражнение се записват редове в журнал, а не се експортират спанове на OpenTelemetry, така че можете

да ги прочетете без колектор. Имената на полетата съответстват на тези, които
би изпратил експортер.
Измервайте латентността, извикванията и операциите с хранилището

## В таблицата за латентността има по един ред за всеки процес на реплика

отделно *така че след рестартиране на дадена реплика*, се добавя нов ред:
Стартиране, мс

- **от стартирането на процеса до състоянието му на готовност**: Студен старт, мс `/healthz`.
- **първата MCP заявка, обслужена от този процес.**: Топъл старт, p50, мс
- **медианата от останалите заявки.**: Заявки
- **и** операции с хранилището **броени от клиента, поотделно за всяка**: маршрутизация на репликата
  и редовете в журнала. Тестовете проверяват дали `/stats` и трите стойности съвпадат.
  Това са измервания през loopback на една машина. Те показват за какво се изразходва времето,

например за стартиране на интерпретатора, но не отразяват латентността в облака. Тестовете проверяват
инвариантите, а не прагове за времетраене: заявките са обслужени от двете реплики и състоянието се е запазило.
Оценете разходите въз основа на измерванията

## е

`cost_estimate.py` оценка **с обозначение „инженерна практика“. Това**, не е сметка, ценоразпис или изискване на протокола:
В курса няма цени, защото те се променят и зависят от региона и

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

валутата. Копирайте
във `prices.example.json` , попълнете единичните `prices.json`цени от свързаните страници с цените на Azure и изпълнете:
Оценката използва размери на vCPU и памет, които съответстват на

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

. От `infra/main.bicep`не се приспада безплатната месечна квота, защото тя се споделя от всички
приложения във вашия абонамент. Линейното мащабиране надценява изчислителните разходи при натоварено приложение и
ги подценява, когато
оставя неактивни реплики да работят; ако внедрите приложението, сравнете оценката `minReplicas` с реалните стойности.
Дълготрайни потоци спрямо ограниченията на хостинг средите

## Кратките извиквания на инструменти са подходящи за почти всеки хост. Един

поток е `subscriptions/listen` различен: това е една заявка, чийто отговор остава отворен.
Въпрос

| протокол | `subscriptions/listen` (Azure Container Apps) | Azure Functions, HTTP trigger | Колко дълго може да продължи една заявка? |
| --- | --- | --- | --- |
| Няма максимална продължителност на ниво протокол. Потокът остава отворен, докато клиентът не го откаже, сървърът не го прекрати или транспортът не се затвори. | Входящият трафик | времевото ограничение за заявка е 240 секунди [. Входящият трафик за Premium, който се изпълнява в профил на натоварване със специално таксуване, добавя](https://learn.microsoft.com/azure/container-apps/ingress-overview)времево ограничение от 4–30 минути за неактивни заявки [(по подразбиране 4](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) ()). | HTTP функцията, задействана от заявка, трябва да отговори в рамките на [230 секунди](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) при всеки план. След това клиентът получава `502` , а функцията продължава да работи. |
| Отделно ограничение за изпълнение | Няма. | Няма ограничение за заявка освен това за входящия трафик. Репликите работят, докато не бъдат намалени при мащабиране. | Времево ограничение за функцията: за Consumption по подразбиране 5 минути, максимум 10. За Flex Consumption, Premium и Dedicated — по подразбиране 30 минути. |
| Какво се случва, когато потокът завърши неочаквано? | Транспортът [се затваря без резултат за завършване](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Клиентът може да се свърже отново, трябва да изпрати `subscriptions/listen` отново и трябва да извлече текущото състояние, защото пропуснатите известия не се изпращат повторно. | Същите правила на протокола. Намаляването на мащаба или нова версия също могат да прекратят отворени потоци. | Същите правила на протокола, но това се случва много по-често. |
| Подходящо ли е за това упражнение? | Не се използва. Инструментите в това упражнение са кратки извиквания. | Подходящо за кратки извиквания. Дългите потоци изискват клиент, който да се свързва отново и да извлича състоянието. | Кратките извиквания са подходящи. Дълготраен поток за прослушване не се вписва във времевото ограничение на HTTP. |

Ограниченията на хостинга са характеристики на платформата. Дали да се приемат честите повторни свързвания е
инженерна практика, а не изискване на протокола. Не е проверено дали ограничението от 240 секунди в
Container Apps прекъсва поток, който продължава да изпраща събития
тук. Изпробвайте го в собственото си внедряване, преди да разчитате на него.

## По избор: внедрете в Azure Container Apps с ограничен бюджет

> [!IMPORTANT]
> **ВНЕДРЯВАНЕТО НЕ Е ПРОВЕРЕНО.** Авторите на курса компилираха и провериха с linter
> `infra/main.bicep` с Bicep CLI 0.49.2, но не създадоха образа или
> разгърнете го. Стъпките създават таксувани ресурси: контейнерен регистър Basic
> акаунт за съхранение, работна област Log Analytics и
> приложение за контейнери. Бюджетът изпраща предупреждения, но не спира разходите, а данните за разходите
> може да се забавят с 8–24 часа. Премахнете всички ресурси, когато приключите.

`infra/main.bicep` поддържа разгръщането малко:

- `minReplicas: 0` по подразбиране, така че приложението [намалява броя на репликите до нула](https://learn.microsoft.com/azure/container-apps/scale-app)
  и не генерира такси за използване, докато е неактивно.
- `maxReplicas: 2`, максималната стойност, разрешена от шаблона.
- Афинитет на сесията `none`, режим с единична ревизия и 0,25 vCPU с 0,5 GiB за
  реплика.
- Дневен лимит за приемане на данни в Log Analytics и 30-дневно съхранение.
- Месечен бюджет с предупреждения при 50% и 90% от действителните разходи и при 100% от
  прогнозните разходи.
- Образът се извлича с управлявана самоличност, а случайни bearer токени се предават като
  тайна. Сървърът отказва да стартира извън loopback адреса, ако са зададени тестовите публични
  токени.

> [!WARNING]
> Шаблонът монтира файла SQLite от споделен ресурс Azure Files. Така
> упражнението остава с една променлива, но SQLite през мрежова файлова система е
> безопасен само при ниска степен на паралелизъм, според
> [собствените указания на SQLite](https://www.sqlite.org/useovernet.html). За реален
> трафик използвайте същия договор за съхранение в управлявана база данни.

Разгърнете с PowerShell 7 и Azure CLI. `az acr build` създава образа в
Azure, така че Docker не е необходим:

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

За да измерите студен старт, изчакайте приложението да намали броя на репликите до нула. Намаляването
настъпва след период на изчакване, затова проверете с
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
След това стартирайте клиента отново. Първата му заявка включва стартирането на репликата.

Имената на репликите идват от `CONTAINER_APP_REPLICA_NAME` променливата на средата.
Операциите за съхранение и корелацията на трасетата идват от
[конзолните журнали в Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Измерете действителните разходи в портала на Azure: отворете **Управление на разходите** > **Анализ на разходите
задайте обхвата към групата си ресурси, групирайте по**, Измерител **и използвайте**, дневна детайлност. Сравнете с
резултата и коригирайте `cost_estimate.py` предположенията си. Изчакайте един ден, за да пристигнат данните.
Премахнете всички ресурси:

Втората команда извежда

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

когато изтриването приключи. `false` Проверка

## Стартирайте тестовете от

Очакван резултат: `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

. Всеки тест стартира собствена двойка реплики, така че `7 passed`изпълнението отнема минута-две. Добавете
за да видите таблицата със закъсненията. `-s` Критерий

| Тест | Заявките се редуват между два процеса, а манипулатор от едната реплика работи и в другата без заглавка на сесията |
| --- | --- |
| Друг принципал получава отказ и на двете реплики, а заявка без токен получава | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Спрете репликата, създала манипулатор, продължете работа с другата, рестартирайте я и прочетете същото състояние и в двете; достъпът на bob продължава да бъде отказан `401` | `test_other_principal_is_denied_on_either_replica` |
| Срив след потвърждаване се повтаря с нов JSON-RPC | `test_recycling_a_replica_preserves_authorized_state` |
| и същия ключ на операцията, без дублиране на елемент; повторното използване на ключа с различни аргументи се отхвърля `id` Един идентификатор на трасето свързва балансиращия модул и двете реплики; невалиден | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| започва ново трасе `traceparent` Измерват се студеното и затопленото закъснение, заявките за всяка реплика и операциите за съхранение; те се отчитат по три начина и се включват в оценка с пояснения | `test_traceparent_correlates_spans_across_replicas` |
| Реплика, достъпна извън loopback адреса, отказва тестовите публични токени | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Проверете знанията си: | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Защо балансиращият модул може да превключи при грешка на връзката, но не и след като е

- изпратил заявката?
  Какво би се объркало, ако повторният опит използва същия ключ на операцията, но промени
- елемента?
  Кои числа в таблицата биха се променили в Azure и кои биха останали
- същите?
  Произход на източниците

## Спецификация

Безсъстоянието (2026-07-28):

- [и](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  контекстът на трасето [`_meta` Транспорт Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Абонаменти и отмяна](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

издание `mcp==2.3.0`
([и](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`със `streamable_http_app()` и
  `stateless_http=True` предава клиентския `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` , включително `_meta`и
  `traceparent`: `src/mcp/server/mcpserver/context.py` Нов JSON-RPC
  `src/mcp/server/context.py`.
- за всяка заявка: `id` Грешка `src/mcp/shared/jsonrpc_dispatcher.py`.
- от балансиращия модул се преобразува в `502` с код `MCPError` Azure в Microsoft Learn: `-32603`:
  `src/mcp/client/streamable_http.py`.

Общ преглед на входящия трафик

- [афинитет на сесията](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [и](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  настройки за входящ трафик на средата [Правила за мащабиране и ограничения на репликите](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [проверки на състоянието](https://learn.microsoft.com/azure/container-apps/scale-app),
  [и](https://learn.microsoft.com/azure/container-apps/health-probes),
  монтиране на хранилище Azure Files [Таксуване и безплатен кредит](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [и](https://learn.microsoft.com/azure/container-apps/billing)
  вградени променливи на средата [Изчакванията на Azure Functions](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [и](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  ограниченията на HTTP тригера [Създаване на бюджети](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [и](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  дневен лимит на Log Analytics [Цени:](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Container Apps [Azure Files](https://azure.microsoft.com/pricing/details/container-apps/),
  [, и](https://azure.microsoft.com/pricing/details/storage/files/)Azure Monitor
  [Авторите на курса компилираха и провериха с линтер](https://azure.microsoft.com/pricing/details/monitor/)

Bicep CLI 0.49.2, `infra/main.bicep` (без предупреждения
и анализираха) без грешки. Не са проверени: `infra/deploy.ps1` разгръщането на шаблона, създаването на образа, изпълнението на скрипта за разгръщане,
заключването на SQLite в Azure Files, изтриването на бюджета, KQL заявките, действителните разходи
и поведението на Container Apps или Functions при дълъг
поток. `subscriptions/listen`
Какво следва

## Върнете се към

лабораторно упражнение 10, стратегии за разгръщане [, или прочетете](../README.md)мащабиране на приложение MCP без състояние
[за модели за продукционна среда.](../../../05-AdvancedTopics/mcp-scaling/README.md)
)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->