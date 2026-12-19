# Выполните тот же вызов на двух реальных репликах

> Этот урок рассчитан на [спецификацию MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Этот факультатив дополняет [лабораторную работу 10 о стратегиях развёртывания](../README.md). Вы запустите
два сервера MCP как отдельные процессы операционной системы, поставите перед ними прокси с балансировкой по кругу
и предоставите им общее хранилище. Затем намеренно выведете один сервер из строя
и проверите, заметит ли это вызывающая сторона.

Представьте гардероб с двумя гардеробщиками и одной вешалкой. Номерок хранится
на вешалке, а не в памяти гардеробщика, поэтому забрать пальто может любой из них.
При этом гардеробщик всё равно проверяет, что номерок ваш. Если один из них
отошёл на перерыв, другой продолжает работать с той же вешалкой.

На локальную часть отведите 45–60 минут. Часть про Azure необязательна.

## Чему вы научитесь

- Почему серверу с датой версии 2026-07-28 не нужно закрепление сессии и что его заменяет.
- Как выданный сервером дескриптор остаётся привязан к вызвавшей стороне, которая его создала,
  на каждой реплике.
- Как безопасно повторить запрос, если реплика завершилась после фиксации изменений: новый JSON-RPC
  `id`, тот же ключ операции приложения и отсутствие повторного побочного эффекта.
- Как трассировка W3C `traceparent` в `_meta` позволяет объединять спаны с разных
  реплик.
- Как измерить задержку при холодном и повторном запуске, число вызовов на реплику и операции
  с хранилищем, а затем преобразовать эти показатели в *оценку затрат*.
- Почему длительный `subscriptions/listen` поток и ограничения на время выполнения бессерверных приложений противоречат
  друг другу.

## Предварительные требования

- Пройдите урок [о запросах без состояния и явных дескрипторах](../../../03-GettingStarted/17-stateless-core/README.md).
  В этой лабораторной работе реплики из одного процесса будут перенесены в реальные процессы.
- Прочитайте урок [о подписках и событиях изменений](../../../03-GettingStarted/19-subscriptions/README.md)
  — к нему вы обратитесь позже в этой лабораторной работе, чтобы посмотреть сравнительную таблицу.
- CPython 3.13.17 (— целевая версия курса) и `mcp==2.3.0`. В записях ниже
  использовалась CPython 3.13.14 на Windows.
- Для локальной части не нужны Docker, учётная запись в облаке, API модели или учётные данные.

## Как устроена тестовая среда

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

| Файл | Назначение |
| --- | --- |
| `server.py` | Одна реплика. Streamable HTTP без состояния `MCPServer` с ответами JSON. Инструменты `create_basket`, `add_item`, а также `view_basket`. Связывает токен Bearer с субъектом, добавляет `x-replica` и `x-replica-pid` заголовки ответа и предоставляет `/healthz`. |
| `balancer.py` | Небольшой обратный прокси с балансировкой по кругу. Он не закрепляет вызывающую сторону за конкретной репликой. Если подключиться не удаётся, он пробует следующую реплику. Если реплика завершилась после отправки запроса, он возвращает `502` с кодом `x-upstream-error: after-send`, поскольку не может определить, зафиксировала ли инструмент изменения. |
| `fleet.py` | Запускает обе реплики и балансировщик на временных портах loopback, ожидает `/healthz` с ограничением по времени, а также останавливает или перезапускает реплику. |
| `client.py` | Выполняет сценарий, записывает, какая реплика обработала каждый запрос, безопасно повторяет запросы и выводит измерения. |
| `cost_estimate.py` | Преобразует измеренные показатели в оценку затрат с явными допущениями. |
| `test_two_replicas.py` | Семь тестов, проверяющих инварианты. |
| `Dockerfile`, `../infra/` | Необязательное развёртывание в Azure Container Apps. Авторы курса его не запускали. |

Балансировщик — отдельный процесс, а не балансировщик по кругу на стороне клиента. Цикл на стороне
клиента мог бы самостоятельно выбирать реплики, но тогда клиенту было бы известно
о репликах, а именно это и скрывает настоящий балансировщик нагрузки. С прокси
клиент видит один URL, как и в Azure.

## Запуск

Из корня репозитория выполните:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

В macOS или Linux используйте `python3` если `python` не находится в PATH.

### Ожидаемый вывод

Идентификаторы процессов, порты, идентификаторы трассировки и время выполнения меняются при каждом запуске. Первой может
запуститься реплика `B`. Вот результат записанного запуска:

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

В каждом `[A#9:502 -> B#10:200]` журнале указаны реплика, запрос JSON-RPC `id`и
код состояния HTTP для каждой попытки. Код завершения Windows для принудительно остановленного процесса —
`1`. Код завершения `70` берётся из тестового обработчика, который аварийно завершает реплику после того, как она
фиксирует изменения.

## Почему закрепление сессии не требуется

Спецификация определяет MCP как протокол без состояния. В
[протоколе без состояния](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
серверы **НЕ ДОЛЖНЫ** требовать от клиента повторного использования того же соединения или
процесса, а состояние, сохраняющееся между запросами, **ДОЛЖНО** указываться явным
идентификатором, который клиент передаёт с каждым запросом. Транспорт
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
отказался от сессий на уровне протокола, поэтому маршрутизировать по `Mcp-Session-Id` нечему.

Таким образом, вашему коду остаются две задачи:

1. **Хранить состояние вне процесса.** Обе реплики открывают один и тот же файл SQLite.
   Каждый вызов инструмента открывает собственную короткую транзакцию, а для записи используется
   `BEGIN IMMEDIATE`, поэтому два процесса никогда не перемешивают части записей.
2. **Авторизовывать каждое использование дескриптора.** `create_basket` возвращает
   непредсказуемый `basket_id`, а хранилище записывает, какому субъекту он принадлежит
   . `view_basket` и `add_item` выполняют поиск корзины *и* её владельца. Для bob
   возвращается одинаковый `Basket unavailable` ответ и для чужой корзины, и для
   несуществующей корзины, поэтому ошибка не подтверждает, что дескриптор
   действителен.

Поскольку обе задачи решаются кодом и данными, параметр Azure Container Apps для
[закрепления сессии](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
остаётся со значением по умолчанию: `none`.

## Перезапустите реплику, сохранив состояние

`fleet.kill("A")` завершает процесс реплики A. Попытка подключения балансировщика
завершается ошибкой, поэтому он отправляет запрос реплике B, которая считывает корзину из хранилища.
`fleet.restart("A")` запускает новый процесс с новым идентификатором процесса и новым
портом, после чего балансировщику сообщают новый адрес. Перезапущенная A затем обслуживает
корзину, создания которой она не видела. В этом и состоит свойство горизонтального масштабирования: ни одна реплика
ничем не владеет.

## Повторите запрос, не создавая дублирующего побочного эффекта

Опасный сценарий сбоя — реплика фиксирует изменения, а затем завершается до того, как
отправит ответ. Тестовый обработчик делает именно это для вызова `cheese` :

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

Безопасность повтора обеспечивают два правила:

- **Новый запрос JSON-RPC `id` для каждой попытки.** Поле `id` связывает ответ только
  с соответствующим запросом. Согласно спецификации, его значение должно отличаться от значений запросов,
  ответов на которые отправитель всё ещё ожидает; при этом поле ничего не говорит о том, была ли
  работа уже выполнена. SDK создаёт новый `id` для каждой попытки, поэтому не
  используйте `id` для обнаружения дубликатов.
- **Один и тот же ключ операции для одного и того же намерения.** `add_item` и
  `create_basket` требуют указать `operation_key`. Хранилище сохраняет каждый ключ для каждого
  субъекта вместе с отпечатком аргументов и результатом в той же
  транзакции, что и изменение. При повторе с теми же аргументами возвращается
  сохранённый результат с `replayed: true`. Повтор с *другими* аргументами
  отклоняется с ошибкой `Operation key already used for a different request`.

`client.py` повторяет только инструменты чтения или вызовы с ключом операции.
Срок действия ключей и корзин истекает, поэтому размер хранилища остаётся ограниченным.

## Свяжите трассировки разных реплик

Спецификация резервирует поля `traceparent`, `tracestate`и `baggage` ключи
в [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
для W3C Trace Context. `client.py` передаёт один идентификатор трассировки для всей `cheese`
операции и новый идентификатор спана для каждой попытки:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Балансировщик записывает в журнал идентификатор трассировки, который он передал дальше, а каждая реплика пишет строку JSON
`tool_call` с `trace_id`, `parent_span_id`, `jsonrpc_id`и
`operation_key`. В ожидаемом выводе реплика A записала в журнал зафиксированную
попытку, а реплика B — повтор, оба с идентификатором трассировки
`ba68082fee58d280957fa593d06a6a0d`. Найдите этот идентификатор, и вы увидите оба спана.
Некорректный `traceparent` игнорируется, и реплика начинает новую трассировку.

В этой лабораторной работе записываются строки журнала, а не экспортируются спаны OpenTelemetry, поэтому их
можно прочитать без коллектора. Имена полей соответствуют тем, которые
передавал бы экспортёр.

## Измерьте задержку, число вызовов и операций с хранилищем

В таблице задержек для каждой реплики *указан отдельный процесс*, поэтому после перезапуска реплики
появляется новая строка:

- **Запуск, мс**: от запуска процесса до готовности `/healthz`.
- **Холодный запуск, мс**: первого запроса MCP, обслуженного этим процессом.
- **Тёплый запуск, p50, мс**: медианное значение для остальных запросов.
- **Запросы** и **операции с хранилищем**: считаются клиентом, каждой репликой
  по её маршруту `/stats` и по строкам журнала. Тесты проверяют, что
  все три значения совпадают.

Это измерения на loopback на одном компьютере. Они показывают, на что уходит время,
например на запуск интерпретатора, но не отражают задержки в облаке. Тесты проверяют
инварианты, а не пороговые значения времени: обе реплики обслуживали запросы, а состояние сохранилось.

## Оцените затраты по результатам измерений

`cost_estimate.py` — это **оценка**, с явной пометкой, что она основана на инженерной практике. Это
не счёт, не прайс-лист и не требование протокола:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

В курсе не приводятся цены, поскольку они меняются и зависят от региона и
валюты. Скопируйте `prices.example.json` в `prices.json`, укажите цены за единицу из связанных страниц с ценами Azure и
запустите:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Для оценки используются размеры vCPU и памяти, соответствующие `infra/main.bicep`. Из неё
не вычитается ежемесячный бесплатный лимит, поскольку он общий для всех
приложений в вашей подписке. Линейное масштабирование завышает расходы на вычисления для приложения с высокой нагрузкой и
занижает их, когда `minReplicas` оставляет простаивающие реплики включёнными, поэтому при развёртывании сравните оценку
с реальными показателями.

## Длительные потоки и ограничения среды размещения

Короткие вызовы инструментов подходят почти для любой среды размещения. Поток `subscriptions/listen` —
это другое: один запрос, ответ на который остаётся открытым.

| Вопрос | `subscriptions/listen` (протокол) | Azure Container Apps | Azure Functions, триггер HTTP |
| --- | --- | --- | --- |
| Как долго может длиться один запрос? | Ограничений протокола нет. Поток остаётся открытым, пока клиент не отменит запрос, сервер не завершит его или транспорт не закроет соединение. | Для входящего трафика [тайм-аут запроса — 240 секунд](https://learn.microsoft.com/azure/container-apps/ingress-overview). Для выделенного профиля рабочей нагрузки с оплатой доступен входящий трафик Premium с [тайм-аутом простоя запроса от 4 до 30 минут](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (по умолчанию — 4 минуты). | Функция с триггером HTTP должна ответить в течение [230 секунд](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) на любом плане. После этого вызывающая сторона получает `502` , хотя функция продолжает работать. |
| Отдельное ограничение времени выполнения | Нет. | Нет ограничений на запрос помимо входящего трафика. Реплики работают, пока не начнётся масштабирование вниз. | Тайм-аут функции: по умолчанию 5 минут и максимум 10 минут для плана Consumption. Для Flex Consumption, Premium и Dedicated по умолчанию — 30 минут. |
| Что происходит при неожиданном завершении потока? | Транспорт [закрывается без результата завершения](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Клиент может переподключиться, должен повторно отправить `subscriptions/listen` и запросить текущее состояние, поскольку пропущенные уведомления не воспроизводятся. | Те же правила протокола. Масштабирование вниз или новая ревизия также могут завершить открытые потоки. | Те же правила протокола, но такие ситуации возникают гораздо чаще. |
| Подходит ли для этой лабораторной работы | Не используется. В этой лабораторной работе инструменты выполняют короткие вызовы. | Хорошо подходит для коротких вызовов. Для длительных потоков клиенту потребуется переподключаться и повторно получать данные. | Для коротких вызовов подходит. Длительный поток прослушивания не укладывается в ограничение HTTP. |

Ограничения среды размещения — это особенности платформы. Решение о том,
приемлемы ли частые переподключения, относится к инженерной практике, а не к требованиям протокола. Не проверено,
прерывает ли ограничение Azure Container Apps в 240 секунд поток, который продолжает отправлять события.
Проверьте это в собственном развёртывании, прежде чем полагаться на такое поведение.

## Необязательно: разверните приложение в Azure Container Apps с ограниченным бюджетом

> [!IMPORTANT]
> **РАЗВЁРТЫВАНИЕ НЕ ПРОВЕРЕНО.** Авторы курса собрали и проверили линтером
> `infra/main.bicep` с помощью Bicep CLI 0.49.2, но не собирали образ и не
> разверните его. При этом создаются платные ресурсы: Basic-
> реестр контейнеров, учетная запись хранения, рабочая область Log Analytics и
> приложение-контейнер. Бюджет отправляет предупреждения, но не останавливает расходы, а данные о затратах
> могут поступать с задержкой 8–24 часа. По завершении удалите все ресурсы.

`infra/main.bicep` позволяет сделать развертывание компактным:

- `minReplicas: 0` по умолчанию, поэтому приложение [масштабируется до нуля](https://learn.microsoft.com/azure/container-apps/scale-app)
  и в простое не тарифицируется.
- `maxReplicas: 2`, максимум, предусмотренный шаблоном.
- Привязка сеанса `none`, режим одной ревизии и 0,25 vCPU с 0,5 GiB на
  реплику.
- Дневной лимит приема данных и срок хранения 30 дней в Log Analytics.
- Ежемесячный бюджет с оповещениями при достижении 50% и 90% фактических затрат, а также 100%
  прогнозируемых затрат.
- Образ загружается с использованием управляемого удостоверения, а случайные токены bearer передаются как
  секрет. Сервер отказывается запускаться вне loopback-интерфейса с общедоступными тестовыми
  токенами.

> [!WARNING]
> Шаблон подключает файл SQLite из общей папки Azure Files. Это позволяет
> ограничить упражнение одним подвижным компонентом, но SQLite в сетевой файловой системе
> безопасен только при низком уровне параллелизма, согласно
> [собственным рекомендациям SQLite](https://www.sqlite.org/useovernet.html). Для реального
> трафика используйте тот же контракт хранилища с управляемой базой данных.

Выполните развертывание с помощью PowerShell 7 и Azure CLI. `az acr build` создает образ в
Azure, поэтому Docker не понадобится:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Скрипт выводит URL MCP и задает `TWO_REPLICAS_TOKEN` и
`TWO_REPLICAS_BOB_TOKEN` в вашем сеансе PowerShell, не выводя их на экран.

Чтобы измерить работу двух прогретых реплик, увеличьте минимальное количество только на время измерений:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Чтобы измерить холодный запуск, дождитесь, пока приложение масштабируется до нуля. Масштабирование вниз
происходит после периода ожидания, поэтому проверьте с помощью
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Затем снова запустите клиент. Первый запрос включает запуск реплики.

Имена реплик берутся из переменной `CONTAINER_APP_REPLICA_NAME` окружения.
Операции хранилища и корреляция трассировок доступны в
[журналах консоли в Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Измерьте фактические затраты на портале Azure: откройте раздел **«Управление затратами»** > **«Анализ
затрат»**, задайте область действия своей группы ресурсов, а группировку выполните по параметру **«Счетчик»**, и используйте
дневную детализацию. Сравните результат с `cost_estimate.py` выводом и скорректируйте
свои предположения. Дождитесь поступления данных — это может занять день.

Удалите все ресурсы:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Вторая команда выведет `false` после завершения удаления.

## Проверка

Запустите тесты из `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Ожидаемый результат: `7 passed`. Каждый тест запускает собственную пару реплик, поэтому
выполнение набора займет минуту или две. Добавьте `-s` , чтобы увидеть таблицу задержек.

| Критерий | Тест |
| --- | --- |
| Вызовы чередуются между двумя процессами; дескриптор, созданный одной репликой, работает на другой без заголовка сеанса | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Другому субъекту отказано в доступе на обеих репликах, а запрос без токена получает `401` | `test_other_principal_is_denied_on_either_replica` |
| Завершите работу реплики, создавшей дескриптор, продолжите работу на другой, перезапустите первую и прочитайте одно и то же состояние на обеих; доступ bob по-прежнему запрещен | `test_recycling_a_replica_preserves_authorized_state` |
| Сбой после фиксации транзакции приводит к повторной отправке нового запроса JSON-RPC `id` с тем же ключом операции, без дублирования элемента; повторное использование ключа с другими аргументами отклоняется | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Один идентификатор трассировки связывает балансировщик и обе реплики; некорректный `traceparent` запрос начинает новую трассировку | `test_traceparent_correlates_spans_across_replicas` |
| Задержки при холодном и теплом запуске, количество запросов на реплику и операции хранилища измеряются, учитываются тремя способами и используются для расчета оценочной стоимости с пояснениями | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Реплика, привязанная не к loopback-интерфейсу, отклоняет общедоступные тестовые токены | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Проверьте себя:

- Почему балансировщик может выполнить переключение при ошибке соединения, но не после того, как он уже
  отправил запрос?
- Что произойдет, если при повторном запросе использовать тот же ключ операции, но изменить
  элемент?
- Какие значения в таблице изменятся в Azure, а какие останутся
  прежними?

## Источники и происхождение

Спецификация (2026-07-28):

- [Отсутствие состояния](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  и [`_meta` контекст трассировки](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Транспорт Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Подписки и отмена](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK для Python `mcp==2.3.0`
([выпуск](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, а также `streamable_http_app()` с помощью
  `stateless_http=True` и `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` передает клиентский `_meta`, включая
  `traceparent`: `src/mcp/server/mcpserver/context.py` и
  `src/mcp/server/context.py`.
- Новый запрос JSON-RPC `id` для каждого запроса: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Ошибка `502` от балансировщика передается как `MCPError` с кодом `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, на Microsoft Learn:

- [Обзор входящего трафика](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [привязка сеанса](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  и [параметры входящего трафика среды](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Правила масштабирования и ограничения числа реплик](https://learn.microsoft.com/azure/container-apps/scale-app),
  [пробы проверки работоспособности](https://learn.microsoft.com/azure/container-apps/health-probes),
  и [подключение хранилища Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Выставление счетов и бесплатный грант](https://learn.microsoft.com/azure/container-apps/billing)
  и [встроенные переменные среды](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Тайм-ауты Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  и [ограничения триггеров HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Создание бюджетов](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  и [дневной лимит Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Цены: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), а также
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Авторы курса собрали и проверили с помощью линтера `infra/main.bicep` (Bicep CLI 0.49.2:
предупреждений нет,) а разбор завершился `infra/deploy.ps1` без ошибок. Не проверялись:
развертывание шаблона, сборка образа, запуск сценария развертывания,
блокировки SQLite в Azure Files, удаление бюджета, запросы KQL, фактическая стоимость,
а также обработка длинного `subscriptions/listen`
потока в Container Apps или Functions.

## Что дальше

Вернитесь к [лабораторной работе 10 о стратегиях развертывания](../README.md)или прочитайте материал
[о масштабировании приложения MCP без сохранения состояния](../../../05-AdvancedTopics/mcp-scaling/README.md)
и практиках для промышленной эксплуатации.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->