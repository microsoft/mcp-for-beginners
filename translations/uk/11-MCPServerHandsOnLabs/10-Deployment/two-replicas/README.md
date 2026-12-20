# Запустіть той самий виклик на двох справжніх репліках

> Цей урок присвячено [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Цей факультатив розвиває матеріал із [лабораторної роботи 10 про стратегії розгортання](../README.md). Ви запустите
два сервери MCP як окремі процеси операційної системи, розмістите перед ними проксі з розподілом запитів по черзі
і під’єднаєте їх до спільного сховища. Потім навмисно виведете один із них із ладу
і перевірите, що клієнт цього не помітить.

Уявіть гардероб із двома працівниками та однією стійкою. Номер вашого жетона
зберігається на стійці, а не в пам’яті працівника, тож будь-хто з них може видати вам
пальто. Працівник усе одно перевіряє, чи ваш це жетон. Якщо один працівник
піде на перерву, інший продовжить працювати з тією самою стійкою.

На локальну частину відведіть 45–60 хвилин. Частина про Azure необов’язкова.

## Чого ви навчитеся

- Чому серверу 2026-07-28 не потрібне закріплення сеансу і що його замінює.
- Як виданий сервером дескриптор залишається прив’язаним до клієнта, який його створив, на
  кожній репліці.
- Як безпечно повторити запит, якщо репліка завершує операцію після її фіксації: новий JSON-RPC
  `id`, той самий ключ операції застосунку й відсутність дубльованого побічного ефекту.
- Як заголовок W3C `traceparent` в `_meta` дає змогу об’єднувати проміжки трасування з різних
  реплік.
- Як вимірювати затримку під час холодного та теплого запуску, кількість викликів на репліку й операції зі
  сховищем, а потім перетворювати ці підрахунки на *оцінку*.
- Чому довготривалий `subscriptions/listen` потік і обмеження часу безсерверного середовища суперечать
  одне одному.

## Попередні вимоги

- Пройдіть [урок про запити без збереження стану й явні дескриптори](../../../03-GettingStarted/17-stateless-core/README.md).
  У цій лабораторній роботі репліки з одного процесу переносяться в окремі процеси.
- Прочитайте [урок про підписки та події змін](../../../03-GettingStarted/19-subscriptions/README.md)
  — порівняльна таблиця знадобиться пізніше в цій лабораторній роботі.
- CPython 3.13.17 (цільова версія курсу) і `mcp==2.3.0`. У записаних запусках
  нижче використовувався CPython 3.13.14 у Windows.
- Для локальної частини не потрібні Docker, обліковий запис у хмарі, API моделі чи облікові дані.

## Як влаштований тестовий стенд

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

| Файл | Призначення |
| --- | --- |
| `server.py` | Одна репліка. Stateless Streamable HTTP `MCPServer` із відповідями JSON. Інструменти `create_basket`, `add_item`, і `view_basket`. Зіставляє токен Bearer із суб’єктом, додає `x-replica` та `x-replica-pid` заголовки відповіді й надає доступ до `/healthz`. |
| `balancer.py` | Невеликий проксі з розподілом запитів по черзі. Він не закріплює клієнта за реплікою. Якщо не вдається під’єднатися, він пробує наступну репліку. Якщо репліка завершує роботу після надсилання запиту, проксі повертає `502` з `x-upstream-error: after-send`, оскільки не може знати, чи інструмент зафіксував результат. |
| `fleet.py` | Запускає обидві репліки й балансувальник на тимчасових портах loopback, очікує на `/healthz` з обмеженням часу й завершує роботу або перезапускає репліку. |
| `client.py` | Запускає сценарій, записує, яка репліка обробила кожен запит, безпечно повторює запити й виводить вимірювання. |
| `cost_estimate.py` | Перетворює виміряні показники на оцінку вартості з відповідними позначками. |
| `test_two_replicas.py` | Сім тестів, що підтверджують інваріанти. |
| `Dockerfile`, `../infra/` | Необов’язкове розгортання в Azure Container Apps. Автори курсу його не запускали. |

Балансувальник — це окремий процес, а не розподіл запитів на боці клієнта. Цикл
на боці клієнта міг би сам вибирати репліки, але тоді клієнт знав би
про репліки, а саме це й приховує справжній балансувальник навантаження. З проксі
клієнт бачить одну URL-адресу, як і в Azure.

## Запуск

Із кореневої папки репозиторію виконайте:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

У macOS або Linux використовуйте `python3` якщо `python` немає у вашому шляху пошуку.

### Очікуваний результат

Ідентифікатори процесів, порти, ідентифікатори трасування й тривалість змінюються під час кожного запуску. Першою може запуститися
репліка `B`. Ось результат із записаного запуску:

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

Кожен `[A#9:502 -> B#10:200]` слід містить репліку, JSON-RPC `id`і
стан HTTP для кожної спроби. Код завершення процесу Windows після примусового завершення —
`1`. Код завершення `70` надходить від тестового перехоплювача, який аварійно завершує репліку після того, як вона
фіксує результат.

## Чому закріплення сеансу не потрібне

Специфікація визначає MCP як протокол без збереження стану. У
[режимі без збереження стану](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
сервери **НЕ МАЮТЬ** вимагати від клієнта повторного використання того самого з’єднання або
процесу, а стан, що зберігається між запитами, **МАЄ** позначатися явним
ідентифікатором, який клієнт передає з кожним запитом. Транспорт
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
усунув сеанси на рівні протоколу, тож маршрутизувати за `Mcp-Session-Id` немає потреби.

Отже, вашому коду залишаються два завдання:

1. **Зберігати стан поза процесом.** Обидві репліки відкривають той самий файл SQLite.
   Кожен виклик інструмента відкриває власну коротку транзакцію, а для запису використовується
   `BEGIN IMMEDIATE`, тож два процеси ніколи не перемежовують частини одного запису.
2. **Авторизувати кожне використання дескриптора.** `create_basket` повертає
   непередбачуваний `basket_id`, а сховище записує суб’єкта, якому він належить
   . `view_basket` і `add_item` шукають кошик *і* його власника. bob
   отримує ту саму `Basket unavailable` відповідь про чужий кошик, що й про кошик, якого
   не існує, тому помилка не підтверджує, що дескриптор
   справжній.

Оскільки обидва завдання розв’язуються в коді й даних, параметр Azure Container Apps для
[закріплення сеансу](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
залишається зі значенням за замовчуванням, `none`.

## Перезапустіть репліку, зберігши стан

`fleet.kill("A")` завершує процес репліки A. Спроба підключення балансувальника
завершується помилкою, тож він надсилає запит репліці B, яка читає кошик зі сховища.
`fleet.restart("A")` запускає новий процес із новим ідентифікатором процесу та новим
портом, а балансувальник отримує нову адресу. Після перезапуску репліка A обслуговує
кошик, створення якого вона не бачила. У цьому й полягає властивість горизонтального масштабування: жодна репліка
нічим не володіє.

## Повторіть запит без дубльованого побічного ефекту

Найнебезпечніша помилка — коли репліка фіксує результат, а потім завершує роботу, перш ніж
відповісти. Тестовий перехоплювач робить саме це для виклику `cheese` :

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

Повторення запиту безпечне завдяки двом правилам:

- **Новий JSON-RPC `id` для кожної спроби.** Поле `id` лише зіставляє відповідь
  із запитом. Специфікація вимагає, щоб його значення відрізнялося від усіх запитів, на які
  відправник іще очікує відповіді, і нічого не говорить про те, чи роботу
  вже виконано. SDK виділяє нове значення `id` для кожної спроби, тож не
  використовуйте `id` для виявлення дублікатів.
- **Той самий ключ операції для того самого наміру.** `add_item` та
  `create_basket` вимагайте наявності `operation_key`. Сховище зберігає кожен ключ окремо для
  суб’єкта, разом із відбитком аргументів і результатом, у тій самій
  транзакції, що й зміна. Повтор із тими самими аргументами повертає
  збережений результат із `replayed: true`. Повтор із *іншими* аргументами
  відхиляється з помилкою `Operation key already used for a different request`.

`client.py` повторює лише виклики інструментів без змін або виклики з ключем операції.
Термін дії ключів і кошиків спливає, тож розмір сховища залишається обмеженим.

## Зіставляйте трасування між репліками

Специфікація резервує `traceparent`, `tracestate`, а також `baggage` ключі
у [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
для W3C Trace Context. `client.py` надсилає один ідентифікатор трасування для всієї `cheese`
операції та новий ідентифікатор проміжку для кожної спроби:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Балансувальник записує пересланий ідентифікатор трасування, а кожна репліка записує рядок журналу JSON
`tool_call` з `trace_id`, `parent_span_id`, `jsonrpc_id`і
`operation_key`. В очікуваному результаті репліка A записала спробу з фіксацією результату,
а репліка B — повторне відтворення; обидва записи мають ідентифікатор трасування
`ba68082fee58d280957fa593d06a6a0d`. Знайдіть цей ідентифікатор — і побачите обидва проміжки.
Некоректний `traceparent` ігнорується, і репліка починає нове трасування.

У цій лабораторній роботі рядки записуються в журнал замість експорту проміжків OpenTelemetry, тож їх
можна читати без збирача даних. Назви полів відповідають тим, які
передав би експортер.

## Вимірювання затримки, викликів та операцій зі сховищем

У таблиці затримок є окремий рядок для кожного процесу *репліки*, тому перезапущена репліка
отримує новий рядок:

- **Запуск, мс**: від запуску процесу до готовності `/healthz`.
- **Холодний запуск, мс**: перший запит MCP, який обробив цей процес.
- **Теплий запуск, p50, мс**: медіана решти вимірювань.
- **Запити** та **операції зі сховищем**: підраховані клієнтом, кожною реплікою
  її `/stats` маршруту та рядками журналу. Тести перевіряють, що всі
  три показники збігаються.

Це вимірювання на loopback-інтерфейсі одного комп’ютера. Вони показують, куди йде час,
наприклад на запуск інтерпретатора, але не відображають затримку в хмарі. Тести перевіряють
інваріанти, а не порогові значення часу: обидві репліки обробляли запити, а стан зберігся.

## Оцініть вартість на основі вимірювань

`cost_estimate.py` є **оцінкою**, з позначкою «інженерна практика». Це
не рахунок, не прайс-лист і не вимога протоколу:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

У курсі не наведено цін, адже вони змінюються та залежать від регіону й
валюти. Скопіюйте `prices.example.json` до `prices.json`, укажіть ціни за одиницю з пов’язаних сторінок цін Azure
і запустіть:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Оцінка використовує розміри vCPU та пам’яті, що відповідають `infra/main.bicep`. Вона
не віднімає щомісячний безкоштовний обсяг, адже він спільний для всіх
застосунків у вашій підписці. Лінійне масштабування завищує обчислювальні витрати для навантаженого застосунку й
занижує їх, коли `minReplicas` залишає неактивні репліки запущеними, тож у разі розгортання порівняйте оцінку
з реальними показниками.

## Довготривалі потоки й обмеження середовищ розміщення

Короткі виклики інструментів підтримує майже будь-яке середовище. А `subscriptions/listen` потік — це
інше: один запит, відповідь на який залишається відкритою.

| Запитання | `subscriptions/listen` (протокол) | Azure Container Apps | Azure Functions, тригер HTTP |
| --- | --- | --- | --- |
| Як довго може тривати один запит? | Протокол не встановлює максимального часу. Потік залишається відкритим, доки клієнт не скасує його, сервер не завершить його або транспорт не закриється. | Вхідний трафік [має тайм-аут запиту 240 секунд](https://learn.microsoft.com/azure/container-apps/ingress-overview). Вхідний трафік Premium, що працює на оплачуваному виділеному профілі робочого навантаження, має тайм-аут [неактивного запиту від 4 до 30 хвилин](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (за замовчуванням — 4). | Функція з тригером HTTP має відповісти протягом [230 секунд](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) на будь-якому плані. Після цього клієнт отримує `502` , хоча функція продовжує працювати. |
| Окреме обмеження часу виконання | Немає. | Немає для окремого запиту, окрім обмеження вхідного трафіку. Репліки працюють, доки їх не буде зменшено. | Тайм-аут функції: план Consumption — 5 хвилин за замовчуванням, максимум 10. Flex Consumption, Premium і Dedicated — 30 хвилин за замовчуванням. |
| Що стається, коли потік неочікувано обривається? | Транспорт [закривається без результату завершення](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Клієнт може під’єднатися знову, має надіслати `subscriptions/listen` повторно й отримати поточний стан, оскільки пропущені сповіщення не відтворюються. | Ті самі правила протоколу. Зменшення кількості реплік або нова редакція також можуть завершити відкриті потоки. | Ті самі правила протоколу, але це трапляється набагато частіше. |
| Придатність для цієї лабораторної роботи | Не використовується. Інструменти цієї лабораторної роботи виконують короткі виклики. | Добре підходить для коротких викликів. Для довгих потоків потрібен клієнт, що перепідключається й повторно отримує дані. | Короткі виклики підходять. Довготривалий потік очікування не вкладається в обмеження HTTP. |

Обмеження середовищ розміщення — це властивості платформ. А от чи припустимі часті перепідключення — це
інженерна практика, а не вимога протоколу. Не перевірено, чи обмеження Container Apps у 240 секунд
обриває потік, який продовжує надсилати події.
Перевірте це у власному розгортанні, перш ніж покладатися на таку поведінку.

## Необов’язково: розгортання в Azure Container Apps із бюджетними обмеженнями

> [!IMPORTANT]
> **РОЗГОРТАННЯ НЕ ПЕРЕВІРЕНО.** Автори курсу скомпілювали та перевірили lint-аналізатором
> `infra/main.bicep` за допомогою Bicep CLI 0.49.2, але не збирали образ і
> розгорніть його. Кроки створюють ресурси, за які стягується плата: реєстр контейнерів Basic
> , обліковий запис сховища, робоча область Log Analytics і застосунок-контейнер. Бюджет надсилає сповіщення, але не зупиняє витрати, а дані про вартість можуть надходити із затримкою 8–24 години. Після завершення видаліть усі ресурси.
> а дані про вартість можуть надходити із затримкою 8–24 години. Після завершення видаліть усі ресурси.
> а дані про вартість можуть надходити із затримкою 8–24 години. Після завершення видаліть усі ресурси.

`infra/main.bicep` допомагає зберегти невеликий масштаб розгортання:

- `minReplicas: 0` за замовчуванням, тож застосунок [масштабується до нуля](https://learn.microsoft.com/azure/container-apps/scale-app)
  і не створює витрат за використання, коли простоює.
- `maxReplicas: 2`, максимум, який дозволяє шаблон.
- Закріплення сеансу `none`, режим однієї ревізії та 0,25 vCPU із 0,5 GiB на
  репліку.
- Обмеження на добовий обсяг завантаження даних у Log Analytics і зберігання протягом 30 днів.
- Місячний бюджет зі сповіщеннями на рівні 50% і 90% фактичних витрат та 100% прогнозованих
  витрат.
- Образ завантажується за допомогою керованого посвідчення, а випадкові токени носія передаються як
  секрет. Сервер відмовляється запускатися поза інтерфейсом loopback із загальнодоступними тестовими
  токенами.

> [!WARNING]
> Шаблон підключає файл SQLite зі спільного ресурсу Azure Files. Це зводить
> цю вправу до однієї рухомої частини, але SQLite у мережевій файловій системі
> безпечна лише за низької кількості одночасних запитів; див.
> [власні рекомендації SQLite](https://www.sqlite.org/useovernet.html). Для реального
> навантаження розмістіть сховище з тим самим контрактом у керованій базі даних.

Розгорніть за допомогою PowerShell 7 і Azure CLI. `az acr build` збирає образ в
Azure, тож Docker вам не потрібен:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Скрипт виводить URL MCP і встановлює `TWO_REPLICAS_TOKEN` та
`TWO_REPLICAS_BOB_TOKEN` у сеансі PowerShell, не виводячи їх.

Щоб виміряти роботу двох прогрітих реплік, збільшуйте мінімальну кількість лише на час вимірювання:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Щоб виміряти холодний запуск, дочекайтеся, поки застосунок масштабується до нуля. Зменшення масштабу
відбувається після періоду очікування, тому перевірте за допомогою
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Потім запустіть клієнт знову. Перший запит містить запуск репліки.

Назви реплік беруться зі змінної середовища `CONTAINER_APP_REPLICA_NAME` .
Операції зі сховищем і кореляція трасувань надходять із
[журналів консолі в Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Виміряйте фактичні витрати на порталі Azure: відкрийте **Керування витратами** > **Аналіз
витрат**, задайте область для групи ресурсів, згрупуйте за **лічильником**, і виберіть
добову деталізацію. Порівняйте її з `cost_estimate.py` виведеними результатами й скоригуйте
свої припущення. Дайте даним добу, щоб надійти.

Видаліть усі ресурси:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Друга команда виводить `false` після завершення видалення.

## Перевірка

Запустіть тести з `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Очікуваний результат: `7 passed`. Кожен тест запускає власну пару реплік, тому
весь набір тестів триває хвилину чи дві. Додайте `-s` щоб побачити таблицю затримок.

| Критерій | Тест |
| --- | --- |
| Виклики чергуються між двома процесами, а дескриптор від однієї репліки працює на іншій без заголовка сеансу | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Іншому суб’єкту відмовлено в доступі на обох репліках, а запит без токена отримує `401` | `test_other_principal_is_denied_on_either_replica` |
| Завершіть роботу репліки, що створила дескриптор, продовжуйте роботу на іншій, перезапустіть її та прочитайте той самий стан на обох; bob і далі отримує відмову в доступі | `test_recycling_a_replica_preserves_authorized_state` |
| Збій після фіксації транзакції призводить до повторної спроби з новим JSON-RPC `id` і тим самим ключем операції, без дублювання елемента; повторне використання ключа з іншими аргументами відхиляється | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Один ідентифікатор трасування пов’язує балансувальник і обидві репліки; некоректний `traceparent` починає нове трасування | `test_traceparent_correlates_spans_across_replicas` |
| Вимірюються холодна й тепла затримки, кількість запитів на репліку та операції зі сховищем; їх підраховують трьома способами й використовують для оцінки з поясненнями | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Репліка, прив’язана за межами loopback, відмовляється приймати загальнодоступні тестові токени | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Перевірте себе:

- Чому балансувальник може переключитися на іншу репліку після помилки з’єднання, але не після того, як уже
  надіслав запит?
- Що піде не так, якщо під час повторної спроби використати той самий ключ операції, але змінити
  елемент?
- Які числа в таблиці зміняться в Azure, а які залишаться
  незмінними?

## Походження джерел

Специфікація (2026-07-28):

- [Відсутність стану](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  і [`_meta` контекст трасування](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Транспорт Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Підписки та скасування](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK Python `mcp==2.3.0`
([випуск](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, а також `streamable_http_app()` із
  `stateless_http=True` і `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` містить дані клієнта `_meta`, зокрема
  `traceparent`: `src/mcp/server/mcpserver/context.py` і
  `src/mcp/server/context.py`.
- Новий запит JSON-RPC `id` для кожного запиту: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Помилка `502` від балансувальника відображається як `MCPError` із кодом `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure у Microsoft Learn:

- [Огляд вхідного трафіку](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [закріплення сеансу](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  і [параметри вхідного трафіку середовища](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Правила масштабування та обмеження кількості реплік](https://learn.microsoft.com/azure/container-apps/scale-app),
  [перевірки працездатності](https://learn.microsoft.com/azure/container-apps/health-probes),
  і [підключення сховища Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Оплата та безкоштовний кредит](https://learn.microsoft.com/azure/container-apps/billing)
  і [вбудовані змінні середовища](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Час очікування Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  і [обмеження тригерів HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Створення бюджетів](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  і [добове обмеження Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Ціни: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), а також
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Автори курсу зібрали та перевірили за допомогою лінтера `infra/main.bicep` (Bicep CLI 0.49.2,
попереджень не було) і виконали розбір `infra/deploy.ps1` без помилок. Не перевірялися:
розгортання шаблону, збирання образу, виконання скрипту розгортання,
блокування SQLite в Azure Files, видалення бюджету, запити KQL, фактичні витрати
і те, як Container Apps або Functions обробляють довгий `subscriptions/listen`
потік.

## Що далі

Поверніться до [лабораторної роботи 10 про стратегії розгортання](../README.md), або прочитайте про
[масштабування MCP-застосунку без збереження стану](../../../05-AdvancedTopics/mcp-scaling/README.md)
і практики для виробничого середовища.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->