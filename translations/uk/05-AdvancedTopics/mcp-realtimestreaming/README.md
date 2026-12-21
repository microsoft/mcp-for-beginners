# Обробляйте дані в реальному часі через MCP

> Цей урок відповідає [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Приклади для запуску використовують Python **3.13.17** і `mcp` **2.3.0** з
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Етап 5 · Просунутий рівень · Орієнтовно 60–120 хвилин**, без урахування налаштування, завантажень
і налаштування хмарного середовища. Пройдіть [Модуль 09](../../09-CaseStudy/README.md)
і підготуйте [локальне тестове середовище](../README.md#run-and-validate).
Брокер — це служба, яка отримує події та розподіляє їх між застосунками.
Підписка Pulsar визначає, як споживачі спільно отримують і підтверджують повідомлення.
Події, надіслані сервером (SSE) — це спосіб надсилання сервером подій через HTTP.

## Цілі навчання

- Розрізняти потокову передачу даних через брокер і потокову передачу відповідей MCP.
- Обробляти обмежену партію подій із прогресом у межах запиту.
- Застосовувати політики зворотного тиску, скасування, впорядкування та повторного відтворення.
- Вибирати між дескриптором завдання, підпискою та прогресом запиту й
  відновлювати роботу після збою кожного з них.
- Спроєктувати інтеграцію Kafka//Pulsar за інтероперабельною кінцевою точкою MCP.

## Запустіть приклад

Почніть із `stream_observations` у
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Він обробляє 1–10
синтетичних спостережень, повідомляє про прогрес після кожного з них і повертає остаточний
структурований результат. Синтетичні значення є явними тестовими даними, а не
резервним варіантом для виробничого середовища в разі збою брокера.

З `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Тест викликає сервер через офіційний SDK, перевіряє порядок спостережень і
три оновлення прогресу, а також перевіряє остаточний `resultType: "complete"`.
У виводі клієнта знайдіть результат із трьома спостереженнями зі значеннями
послідовності `0`, `1`і `2`. Якщо імпорт Python не вдається, активуйте
середовище з [налаштування модуля](../README.md#run-and-validate).
Адаптер [черги](../../../../05-AdvancedTopics/samples/queue_transport.py) демонструє обмежені
черги на одне повідомлення та детерміноване очищення транспорту.

## Три різні потоки

| Потік | Призначення | Тривалість |
| --- | --- | --- |
| Тема брокера | Довговічні події та контрольні точки | Незалежний від MCP |
| Відповідь інструмента/Прогрес | Звіт про роботу однієї операції | Цей запит |
| `subscriptions/listen` | Сповіщення про зміни за підпискою | Один потік POST |

Не надсилайте довільну телеметрію як сповіщення MCP про зміну ресурсу й не тримайте
запит інструмента відкритим безстроково як загальну підписку на брокер. Надавайте обмежені
запити, знімки стану або дескриптори курсорів, створені сервером і придатні для
застосунку. Дескриптори мають мати строк дії, можливість відкликання та перевірку авторизації під час кожного використання.

У MCP немає спільної для всього з’єднання ініціалізації чи сеансу протоколу. Якщо
потік відповіді переривається, поточний запит втрачається; Streamable HTTP наразі не
відновлює його через ідентифікатори подій SSE або `Last-Event-ID`. Курсор застосунку може
підтримувати навмисне повторне відтворення, але це не відновлення транспорту.

## Запитай пізніше, повідом мені про зміни або розкажи, як просувається робота

Коли клієнт не може просто дочекатися відповіді, він ставить одне з трьох
запитань. MCP 2026-07-28 відповідає на кожне окремим механізмом, і кожен із них
має власні режими відмови. Вибирайте механізм відповідно до запитання, а не до слова
«потокова передача»:

| Шаблон | Механізм MCP | Потік, який використовується | Хто ініціює | Що стається в разі збою | Що клієнт робить далі | Практична робота |
| --- | --- | --- | --- | --- | --- | --- |
| **Запитай пізніше** | Розширення Tasks, `io.modelcontextprotocol/tasks`. Це бета-розширення, яке потрібно окремо ввімкнути; воно не є частиною основного протоколу. Виклик повертає дескриптор завдання; далі ви використовуєте `tasks/get`, `tasks/update`, а також `tasks/cancel`. | Немає відкритого потоку. Кожне опитування — це короткий запит із власною відповіддю. | Клієнт оголошує про підтримку розширення. Сервер для кожного запиту вирішує, чи повертати дескриптор. | Виклик іншого клієнта `tasks/get` отримує `-32602`. `tasks/cancel` підтверджується, поки завдання ще `working`. | Зберігайте ID завдання в постійному сховищі та опитуйте `pollIntervalMs` доти, доки завдання не досягне кінцевого стану. | [Практична робота з Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Повідом мені, коли каталог зміниться** | Основний протокол `subscriptions/listen`, із фільтрами, як-от `toolsListChanged` або `resourceSubscriptions`, підтвердженням і сповіщеннями з ідентифікатором підписки. | Власний довготривалий потік відповіді запиту прослуховування. | Клієнт, указуючи потрібні типи сповіщень. | Потік завершується без `subscriptions/listen` результату. Зміни, що відбулися під час його переривання, не відтворюються. | Знову почніть прослуховування з новим ID запиту, дочекайтеся нового підтвердження, а потім перечитайте потрібні вам дані. | [Практична робота з підписками](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Розкажи, як просувається цей запит** | Основний протокол `notifications/progress`, зіставлений із `progressToken` , який запит надіслав у `_meta`. | Потік відповіді саме цього запиту. | Клієнт, надсилаючи `progressToken`. Сервер вирішує, чи повідомляти про прогрес. | Відповідь губиться після того, як прогрес досяг 2 із 2. Потік не відновлюється, а відповідь не надсилається повторно. | Перечитайте дані, щоб дізнатися результат, або надішліть новий запит із новим ID запиту. Для запису передайте ключ операції. | [Практична робота з підписками, потоковий виклик](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Їх можна використовувати разом. У практичній роботі з підписками потік прослуховування залишається відкритим
під час виклику інструмента, який повідомляє про прогрес, а клієнт розрізняє ці два потоки
за допомогою `subscriptionId` і `progressToken`.

### Збирання та перевірка трасувань

Кожне наведене нижче трасування збою отримано під час реального запуску коду сервера з практичних робіт,
а не взято з прикладу, написаного вручну. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) запускає
кожен сценарій в окремому процесі Python, записує кожне повідомлення та імітує
один збій. З `05-AdvancedTopics/mcp-realtimestreaming/traces`виконайте:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` повторно запускає обидві практичні роботи й порівнює нове захоплення зі збереженими
тестовими даними. Скрипт виводить `Checked 3 fixtures: a fresh capture of each lab matches.`
Запустіть скрипт без `--check` , щоб перезаписати тестові дані після змін у практичній роботі.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) читає лише збережені тестові дані, тому
не потребує мережі. Скрипт завершується повідомленням `Ran 19 tests` і `OK`, а кожен тест
має назву відповідно до твердження, яке він перевіряє, наприклад
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Кожен фрагмент скорочено до одного рядка на повідомлення:

- `->` — від клієнта до сервера, `<-` — від сервера до клієнта, а `XX` — це серверне
  повідомлення, яке тестовий ретранслятор відкинув.
- `#` Рядки показують, що побачив застосунок-клієнт, або крок, виконаний у практичній роботі.
- У фрагментах пропущено `jsonrpc`, версію протоколу для кожного запиту, `_meta` (відомості про клієнта
  та його можливості), підказки кешування, строки дії, часові мітки завдань,
  `isError: false`, вміст `type`і `uri` та `mimeType` у результатах читання. Також пропущено обміни
  і `server/discover` . У фрагментах залишено `tools/list`
  та ідентифікатор підписки. У тестових даних `progressToken` є кожне повідомлення, а
  перевіряє кожен рядок фрагмента за ними. `test_readme_excerpts_come_from_the_fixtures`
  Трасування збою: запитай пізніше

### Джерело:

tasks-ask-again-later.json [захоплено з](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
практичної роботи з Python Tasks [через Streamable HTTP у пам’яті. Кожна пара](../mcp-tasks/solution/python/README.md)
і `->` — це один POST-запит і його `<-` HTTP-відповідь. Аліса й Боб — окремі клієнти з власними токенами
носія, тому кожен починає з ID запиту 1, а
замінює випадковий ID завдання; у тестовому наборі ніколи не записується `server/discover`. `<taskId>`
заголовок. `Authorization`
Що це демонструє

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**дескриптор завдання не є обліковими даними, а підтвердження скасування:** не означає завершення роботи. Запит Боба відхилено, а завдання Аліси залишається
у стані
аж поки пізніше опитування не покаже `working` У відповіді `cancelled`.

описує саму відповідь, `tasks/get` а `resultType: "complete"` описує завдання. Ці правила взято зі
специфікації `status` Tasks
[Скасування завдання](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [«У разі успіху сервер](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  ЗОБОВ’ЯЗАНИЙ **підтвердити запит порожнім** результатом». Спостережуваний стан завдання
  МОЖЕ "**залишатися** або мати інший `working` (проміжний стан
  після підтвердження». «Скасування є) кооперативним
  **Сигналізується намір, а сервер вирішує, чи**: і коли його виконати».
  Міркування щодо безпеки
- [«Сервери](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  ЗОБОВ’ЯЗАНІ **перевіряти автентифікацію та авторизацію для кожного** запиту, пов’язаного із завданням, щоб переконатися, що клієнт має дозвіл на доступ до
  завдання».
  Опитування завдання
- [«Клієнтам](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  СЛІД **зберігати ID завдань у постійному сховищі, щоб опитування могло** відновитися після аварії або перезапуску».
  Для помилки «Недійсне або неіснуюче

» у специфікації в розділі `taskId`помилок протоколу
[сказано: «Сервери](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
ЗОБОВ’ЯЗАНІ **повертати цю помилку для** », тобто `tasks/get`. У `-32602`специфікації не визначено помилку для завдання іншого клієнта. Повернення тієї самої
помилки — це підхід, прийнятий у практичній роботі,
`-32602` тож клієнт не може
[дізнатися, чи існує чуже завдання. Специфікація також дозволяє клієнту припинити](../mcp-tasks/README.md#practice-in-this-lab)опитування після виклику
. Якщо результат важливий, продовжуйте
опитування: робота все ще може завершитися зі станом `tasks/cancel`Трасування збою: повідом мені, коли каталог зміниться
Джерело: `completed`.

### subscriptions-catalog-changes.json

захоплено з
[практичної роботи з підписками](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
через потоки SDK у пам’яті, які передають ті самі повідомлення, що й [stdio.](../../03-GettingStarted/19-subscriptions/README.md)
, а також
— це три клієнтські підключення до одного сервера та `A`, `writer`однієї дошки. ID запитів надано самим SDK, нічого не замасковано. `B` Що це демонструє
новий потік прослуховування отримує новий ID і нове

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**підтвердження, але не пропущену зміну. Клієнт дізнається про неї:** лише перечитавши дошку, версія якої змінилася з
0 на 1.
`Missed during disconnect` Ці правила взято зі сторінки
«Підписки»

:
[Підтвердження](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
«Сервер

- [ЗОБОВ’ЯЗАНИЙ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  надіслати **як перше повідомлення з ідентифікатором підписки в** у розділі `notifications/subscriptions/acknowledged` Коректне завершення
  транспорт, який закривається без результату завершення, «свідчить про `_meta` неочікуване відключення, яке клієнт
  `io.modelcontextprotocol/subscriptionId`".
- [МОЖЕ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  розцінити як сигнал для
  повторного підключення». У разі використання stdio «клієнт **ЗОБОВ’ЯЗАНИЙ** повторно надіслати
  для **відновлення підписок — сервер не зберігає стан підписок** після повторного підключення». `subscriptions/listen` У новому потоці не надсилається повторно пропущена зміна, тому перечитування після
  нового підтвердження дає клієнту змогу надолужити пропущене. У практичній роботі оформлено підписку на оновлення одного
  ресурсу. Фільтри

і
використовують той самий потік прослуховування, підтвердження та
відновлення, але в цьому трасуванні вони не перевіряються. `toolsListChanged`, `promptsListChanged`Трасування збою: розкажи, як просувається цей запит
`resourcesListChanged` Джерело:
progress-request-status.json

### захоплено з інструментів практичної роботи з підписками

і [через ті самі потоки в пам’яті. Підключення](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
вже має відкритий потік прослуховування `import_tasks` . Ретранслятор відкидає дві відповіді: `add_task` результат після
обох сповіщень про прогрес і відповідь на запит із ключем `C` . Після цього
`listen-1` односекундний тайм-аут SDK повідомляє `import_tasks` Що це демонструє
прогрес досяг 2 із 2, але відповідь так і не надійшла, отже `add_task`відповідь не отримано,
і роботу не завершено. `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**x:** y
повідомляв клієнту, що робота триває, але не чим вона завершилася. Клієнт
дізнається про результат імпорту, прочитавши повідомлення, і повторює запис як новий запит
(з ID 4, а не 3) з тим самим ключем операції, який сервер не застосовує
двічі.

Ці правила взято зі специфікації:

- [Журнал змін, критична зміна 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Сповіщення, прив’язані до запиту, як-от `notifications/progress` і
  `notifications/message` продовжують надходити в потоці відповіді
  запиту, якого вони стосуються, а не в `subscriptions/listen` потоці».
- [Журнал змін, критична зміна 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Якщо потік відповіді переривається, незавершений запит втрачається; клієнти **ПОВИННІ**
  повторно надіслати його як новий запит із новим ID запиту».
- [Прогрес](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  «Сповіщення про прогрес **ПОВИННІ** припинятися після завершення».
- [Скасування](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  для stdio: «Клієнт **ПОВИНЕН** надіслати `notifications/cancelled`
  сповіщення з ID запиту». Для Streamable HTTP: «Закриття
  потоку відповіді SSE є сигналом скасування».

У цих потоках у пам’яті, як і в stdio, оновлення прослуховування та повідомлення про прогрес
використовують один канал; `subscriptionId` і `progressToken` розділяють їх. У
Streamable HTTP повідомлення про прогрес передавалося б у власному потоці SSE `tools/call` відповіді POST-запиту
. `-32001` — це код тайм-ауту в Python SDK, а не помилка специфікації:
у журналі змін залишено `-32000` на розсуд `-32019` реалізації. Аргумент
`operation_key` — це інженерна практика лабораторної роботи, а не властивість протоколу; див.
допоміжні компоненти для надійності [допоміжні компоненти для надійності](../../08-BestPractices/reliability-sidecars/README.md).

## Підключення Kafka або Pulsar за інструментом

Залиште стандартний сервер MCP публічним інтерфейсом, а брокер використовуйте
внутрішньо як споживач. Для Kafka визначте топік/авторизацію розділів,
керування групами споживачів, фіксацію зсувів і обробку дублікатів. Для Pulsar
визначте тип підписки, підтвердження, негативні підтвердження та
політику повторної доставки. Не дозволяйте моделі вказувати топік або підписку, щоб обійти
список дозволених значень.

Обмежуйте внутрішні черги та застосовуйте зворотний тиск замість використання необмеженої пам’яті.
Передавайте дедлайни й скасування та закривайте споживачів під час
очищення ресурсів. Відокремлюйте підтвердження отримання від успішної обробки.
Фіксуйте безпечну контрольну точку лише після виконання інваріанта вашого застосунку.
Ні MCP, ні брокер автоматично не гарантують виконання побічної дії рівно один раз.

Для IoT використовуйте час події та враховуйте запізнілі показання. Для фінансових чи операційних
рішень не ототожнюйте низьку затримку з правильністю; визначте правила для застарілих даних і
подій, що надходять не за порядком. Для аналітики відокремте повторне відтворення/та завантаження історичних даних від
інтерактивних запитів і захистіть спільні квоти.

## Перевірка обмежень і докази

Замініть генератор синтетичних спостережень на брокер, який контролюєте ви, зберігши
обмежений інтерфейс інструмента. Перевірте дублікати й події, що надходять не за порядком, відмову споживача,
прострочений курсор, скасування та переповнення внутрішньої черги. Вимірюйте
як наскільки давно виникла подія, так і затримку запиту.

Локальний приклад демонструє межу MCP, але не підтверджує наявність робочого
Kafka/чи підключення до Pulsar, надійного повторного відтворення, розгортання в хмарі, пропускної здатності або
повноцінної платформи обробки подій. Перевіряйте це на підготовлених брокерах.

У трасуваннях збоїв використовуються транспорти в пам’яті та фіктивний годинник. Вони не демонструють
реального обриву мережі, часткового переривання потоку відповіді Streamable HTTP
під час передавання прогресу або лабораторну роботу C# Tasks.

## Перевірка та підсумок

Чи є потік прогресу одного виклику інструмента довговічною підпискою на брокер?
Ні. Він належить цьому запиту; довговічне повторне відтворення та контрольні точки — це окремі
питання застосунку й брокера. Локальний приклад обробляє обмежений
синтетичний пакет, а не потік реальних подій.

Сервер підтвердив отримання вашого `tasks/cancel`. Чи припинилася робота? Не
обов’язково. Скасування відбувається за співпраці, тож продовжуйте опитування, якщо результат
важливий. А якщо потік прослуховування перерветься, підпишіться знову й перечитайте дані: новий
потік не відтворить пропущене.

## Що далі

**Назад:** [пошук в інтернеті](../web-search-mcp/README.md) ·
**Далі:** [пошук в інтернеті в реальному часі](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->