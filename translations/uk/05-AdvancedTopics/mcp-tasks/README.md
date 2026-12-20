# Розширення Tasks: повертайте завдання, а не проміс

Цей урок відповідає [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Деякі виклики інструментів тривають довше, ніж клієнту варто чекати. З
розширенням `tools/call` результату.
Клієнт зберігає цей дескриптор, від’єднується й надсилає запит пізніше.
Він може надіслати запит навіть після перезапуску.

Уявіть завдання як квитанцію з гардероба. Ви здаєте пальто й отримуєте
квитанцію замість того, щоб чекати біля стійки. Ви можете піти, повернутися лише
з квитанцією та запитати, чи готове пальто. Однак квитанція не доводить, що
пальто ваше, тож працівник гардероба все одно перевірить, хто ви.

> [!IMPORTANT]
> Tasks — офіційне **розширення**, а не частина базового протоколу. В
> [огляді розширень](https://modelcontextprotocol.io/extensions/overview)
> воно позначене як **бета-версія**, на шляху до Core (перевірено 2026-12-04; на сторінці
> не вказано дату переходу на наступний етап). Клієнти й сервери використовують його лише після
> узгодження. У Python SDK 2.3.0 немає вбудованої реалізації Tasks.
> У ньому є лише старі експериментальні типи завдань від 2025-11-25. У цій лабораторній роботі
> самостійно реалізовано контракт обміну даними розширення, використовуючи хуки розширень SDK:
> на сервері `Extension` і `MethodBinding` на сервері `ClientExtension`
> і `ResultClaim` на клієнті.

## Навчальні цілі

- Вмикайте `io.modelcontextprotocol/tasks` для кожного запиту й демонструйте, що
  сервер ніколи не використовує Tasks для клієнта, який не ввімкнув розширення.
- Обробляйте обидва типи результатів одного інструмента: миттєвий `CallToolResult` результат
  і `CreateTaskResult` завдання `resultType: "task"`.
- Збережіть дескриптор завдання, перезапустіть клієнт і сервер та опитуйте той самий
  дескриптор до завершення за допомогою `tasks/get`.
- Дотримуйтеся запропонованого сервером `pollIntervalMs`інтервалу опитування, а якщо сервер його не пропонує — використовуйте експоненційне збільшення інтервалу
  з випадковим відхиленням.
- Відповідайте на запит введення даних під час виконання завдання за допомогою `tasks/update`.
- Читайте кінцеві результати й помилки та сприймайте `tasks/cancel` як запит,
  а не як гарантію.
- Відхиляйте дескриптор завдання для іншого викликувача.
- Застосовуйте загальні правила узгодження розширень із SEP-2133 до будь-якого
  розширення, а не лише до Tasks.

## Попередні вимоги

Пройдіть уроки про [запити без збереження стану](../../03-GettingStarted/17-stateless-core/README.md),
[запити з кількома обмінами](../../03-GettingStarted/18-multi-round-trip/README.md),
та [розширені можливості протоколу](../mcp-protocol-features/README.md). В уроці про
запити з кількома обмінами пояснюються `inputRequests` і `inputResponses`, які
повторно використовує Tasks.

| Мова | Середовище виконання | Закріплена версія SDK | Інструкції |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Рішення Python](solution/python/README.md) |

Хмарні ресурси й облікові дані моделі не потрібні. У демонстрації використовується транспорт
stdio. Тести також запускають сервер через Streamable HTTP, у пам’яті, з двома демонстраційними клієнтами. Виділіть приблизно 60–75 хвилин.
Виділіть приблизно 60–75 хвилин.

## Коли варто використовувати завдання

Кілька можливостей MCP стосуються ситуацій, коли «це триває довго». Вони відповідають на різні
запитання.

| Механізм | На яке запитання він відповідає | Тривалість |
| --- | --- | --- |
| Сповіщення про перебіг | «Як просувається цей запит?» | Лише доки потік відповіді на запит відкритий. Див. [розширені можливості протоколу](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Підписки | «Повідомте мене, коли каталог зміниться». | Лише доки `subscriptions/listen` потік відкритий. Див. [підписки](../../03-GettingStarted/19-subscriptions/README.md). |
| Завдання | «Я запитаю пізніше». | Сервер зберігає стан завдання, тож він переживає роз’єднання, доки не завершиться його TTL. |
| Ключ ідемпотентності або ключ операції | «Ви вже це зробили?» | Доки ваша програма його зберігає. Це рішення щодо дизайну програми, а не можливість MCP. |

Ключ ідемпотентності не дає повторному виклику повторити побічний ефект. Ідентифікатор
завдання, який інструмент повертає як текст, — це лише вміст звичайного результату. В обох
випадках типовий клієнт MCP не може опитувати сервер щодо результату, а сервер ніколи не
повертає `resultType: "task"`. Для Tasks протокол визначає
дескриптор, метод опитування, обмін даними та кінцеві стани, тож
будь-який клієнт, який підтримує розширення, може відстежувати завдання.

## Узгодження розширення

Для всіх розширень діють однакові правила. На сторінці
[керування версіями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
зазначено:

- Ідентифікатори розширень **MUST** відповідати `_meta` правилам іменування ключів і містити
  обов’язковий префікс. Ідентифікатор на зразок `tasks` сам по собі не є допустимим.
- Якщо одна сторона підтримує розширення, а інша — ні, сторона, що його підтримує,
  повинна **MUST** або повернутися до поведінки базового протоколу, або відхилити
  запит із відповідною помилкою.
- Розширення **SHOULD** описувати очікувану поведінку в разі відмови від розширення.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) додає, що
префікс постачальника **SHOULD** має бути доменним ім’ям у зворотному порядку, наприклад
`io.modelcontextprotocol` або `com.example`. В офіційних розширеннях використовується префікс
`io.modelcontextprotocol` .

У версії 2026-07-28 рукостискання немає, тож узгодження відбувається під час кожного запиту.
Клієнт оголошує розширення в `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Сервер оголошує той самий ідентифікатор у `capabilities.extensions` у
своєму `server/discover` результаті. Значення `{}` означає «підтримується, без налаштувань».

У цій лабораторній роботі поведінку в разі відмови від розширення описано так:

| Клієнт не оголошує Tasks і викликає... | Сервер... | Чому |
| --- | --- | --- |
| `generate_report` | Виконує звіт синхронно й повертає звичайний завершений результат. | Повернення до базової поведінки працює, тож сервер коректно деградує. |
| `generate_report` із `require_approval: true` | Повертає помилку `-32021` із `data.requiredCapabilities.extensions`. | Для підтвердження під час виконання потрібне завдання, тож сервер мусить відхилити запит. |
| `tasks/get`, `tasks/update`, або `tasks/cancel` | Повертає помилку `-32021`. | Специфікація Tasks вимагає цього для клієнтів, які не оголосили розширення. |

SDK також перевіряє правило префікса. Визначення `Extension` підкласу
з ідентифікатором без префікса викликає помилку `TypeError` щойно Python читає
клас.

## Як працює завдання

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

Завдання завжди перебуває в одному з п’яти станів.

| Стан | Кінцевий | Що `tasks/get` містить |
| --- | --- | --- |
| `working` | Ні | `pollIntervalMs` коли сервер його пропонує |
| `input_required` | Ні | `inputRequests`, містить усі невиконані запити |
| `completed` | Так | `result`, результат початкового запиту, навіть якщо він містить `isError: true` |
| `failed` | Так | `error`, помилку JSON-RPC, яка завершила завдання |
| `cancelled` | Так | Нічого додаткового |

## Виконайте лабораторну роботу

Налаштуйте [рішення Python](solution/python/README.md), а потім запустіть це з
`solution/python`:

```powershell
python -W error client.py
```

Клієнт запускає три окремі процеси сервера через stdio. Усі три використовують
той самий файл SQLite. Ви побачите приблизно такий результат:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Вивід | Що це показує |
| --- | --- |
| `protocolVersion` | Клієнт і сервер використовували 2026-07-28. |
| `withoutExtension` | Без явного ввімкнення розширення той самий інструмент повернув звичайний результат. Завдання не створювалося. |
| `approvalWithoutExtension` | Виклик, який не можна завершити без завдання, було відхилено з помилкою `-32021`. |
| `handle` | Після ввімкнення розширення сервер повернув дескриптор завдання. Клієнт зберіг його й від’єднався. |
| `input requested` | Новий клієнт, під’єднавшись до нового процесу сервера, опитав збережений дескриптор і виявив, що завдання потребує підтвердження. |
| `resumed` | Після підтвердження завдання завершилося з тим самим текстом звіту. |

### Перегляньте трасування обміну даними

Збережено запуск через Streamable HTTP у
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
У ньому показано вісім обмінів: `server/discover`, `tools/call` який повертає
завдання, чотири `tasks/get` опитування, `tasks/update`і фінальний результат `tasks/get`.
Кожен запит містить `io.modelcontextprotocol/protocolVersion: 2026-07-28`
у `_meta`. Ідентифікатори завдань замінено на `<taskId>`. Ось опитування, під час якого виявлено
завдання, що очікує введення даних:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

У цьому фрагменті опущено кілька полів, як-от `createdAt`, `ttlMs`,
поле `requestedSchema`запиту на введення даних і поле `_meta`сервера. Зверніть увагу, що
`tasks/get` результат використовує `resultType: "complete"`. Лише `CreateTaskResult`
з `tools/call` використовує `"task"`.

Щоб перевірити збережене трасування, запустіть `python -W error wire_trace.py --check`
з `solution/python`.

## Знайте правила

Ці правила взято зі
[специфікації Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
якщо в таблиці не зазначено інше. Ключові слова точно відповідають специфікації.

| Правило | Ключове слово | Де це видно в лабораторній роботі | Джерело |
| --- | --- | --- | --- |
| Сервер повертає `CreateTaskResult` клієнту, який не вказав розширення в цьому запиті | **MUST NOT** | `intercept_tool_call` спочатку перевіряє оголошені в запиті розширення. | [Узгодження можливостей][spec-negotiation] |
| Сервер повертає `CreateTaskResult` на власний розсуд для кожного запиту | **MAY** | `word_count` завжди відповідає негайно. `generate_report` повертає завдання. | [Узгодження можливостей][spec-negotiation] |
| Клієнт, який оголосив розширення, готовий обробити як `CallToolResult` , так і `CreateTaskResult` | **MUST** | `TasksClientExtension` оголошує `resultType: "task"`. | [Узгодження можливостей][spec-negotiation] |
| Сервер, який не може обслуговувати клієнта без оголошення розширення, не використовуючи завдання, повертає `-32021` і називає розширення | **MUST** | `require_approval` без явного ввімкнення | [Узгодження можливостей][spec-negotiation] |
| `resultType` є `"task"` у `CreateTaskResult` і ніколи не з’являється в жодному іншому результаті | **MUST**, **MUST NOT** | Дескриптори використовують `"task"`. `tasks/*` результати використовують `"complete"`. | [Поліморфні результати][spec-polymorphic] |
| Сервер повертає `CreateTaskResult` лише після надійного створення завдання | **MUST NOT** | Вставка в SQLite фіксується до повернення дескриптора. | [Створення завдання][spec-creation] |
| Клієнти дотримуються `pollIntervalMs`, який може змінюватися протягом завдання | **SHOULD**, **MAY** | `TaskClient.wait` використовує найновіший інтервал: 250 мс під час виконання, 1000 мс під час очікування введення даних. | [Опитування завдань][spec-polling] |
| Клієнти зберігають ідентифікатори завдань, щоб продовжити опитування після перезапуску | **SHOULD** | `save_handle` і `load_handle` | [Опитування завдань][spec-polling] |
| Для `input_required`, `inputRequests` містить усі невиконані запити | **MUST** | `tasks/get` повертає `approval-1` доки на нього не буде відповіді. | [Опитування завдань][spec-polling] |
| Клієнти обробляють кожен запис `inputRequests` так само, як відповідний окремий запит | **MUST** | Типова політика відповіді — `decline_all`, яка відхиляє будь-які дані, не перевірені людиною. | [Запити на оновлення завдань][spec-update] |
| Кожен `inputRequests` ключ має бути унікальним протягом усього строку існування завдання | **MUST** | `approval-1` надсилається один раз. Клієнт відповідає на кожен ключ один раз. | [Запити на оновлення завдань][spec-update] |
| Сервер підтверджує отримання `tasks/update` порожнім результатом і ігнорує ключі, які не є незавершеними | **ОБОВ’ЯЗКОВО**, **РЕКОМЕНДОВАНО** | Невідомі та повторні ключі підтверджуються, але не впливають на результат. | [Запити на оновлення завдання][spec-update] |
| Скасування використовує `tasks/cancel`, а не `notifications/cancelled` | **ЗАБОРОНЕНО** | `TaskClient.cancel` | [Скасування завдання][spec-cancel] |
| Після підтвердження скасування статус може залишатися `working` і може завершитися в стані, відмінному від `cancelled` | **МОЖНА** | Завдання в роботі зупиняється на наступному кроці. Завершене завдання залишається `completed`. | [Скасування завдання][spec-cancel] |
| `failed` ніколи не використовується для результату інструмента з `isError: true`. Невдале завдання містить `error`, а також має містити `statusMessage` | **ЗАБОРОНЕНО**, **ОБОВ’ЯЗКОВО**, **РЕКОМЕНДОВАНО** | Відхилений запит на дозвіл має стан `completed` з `isError`. Помилка рендерера має стан `failed` з `-32603`. | [Помилки виконання завдання][spec-exec-errors] |
| У Streamable HTTP клієнт задає `Mcp-Name` значення `params.taskId` для `tasks/get`, `tasks/update`, а також `tasks/cancel` | **ОБОВ’ЯЗКОВО** | У моделях запитів задано `name_param = "taskId"`, тому SDK заповнює заголовок. | [Заголовки маршрутизації][spec-routing] |
| Недійсний або невідомий `taskId` повертає `-32602` | **ОБОВ’ЯЗКОВО** для `tasks/get`, **РЕКОМЕНДОВАНО** для оновлення та скасування | Усі три методи повертають `-32602` «Не вдалося отримати завдання: завдання не знайдено». | [Помилки протоколу][spec-protocol-errors] |
| Клієнт, який не оголосив розширення, надсилає `tasks/get`, `tasks/update`або `tasks/cancel` отримує `-32021` | **ОБОВ’ЯЗКОВО** | `_load` викликає SDK `require_client_extension`. | [Помилки протоколу][spec-protocol-errors] |
| Ідентифікатори завдань мають достатньо ентропії, щоб стороння особа не могла їх вгадати | **ОБОВ’ЯЗКОВО** | `secrets.token_urlsafe(32)` | [Зауваження щодо безпеки][spec-security] |
| Сервер автентифікує та авторизує кожен запит завдання | **ОБОВ’ЯЗКОВО** | Кожне завдання зберігається разом із даними власника й завантажується лише для цього власника. | [Зауваження щодо безпеки][spec-security] |
| Після завершення TTL сервер може позначити завдання як `failed` і видалити його | **МОЖНА** | У лабораторній роботі прострочене завдання видаляється, а сервер повертає `-32602` «Термін дії завдання минув». | [Опитування завдань][spec-polling] |
| У HTTP сервер відхиляє `Mcp-Name` заголовок, що не відповідає тілу запиту, з HTTP 400 і `-32020` | **ОБОВ’ЯЗКОВО** (основний) | `check_routing_header` | [Перевірка Streamable HTTP-сервера](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Практичні рішення в цій лабораторній роботі

Ці рішення не є вимогами специфікації. Це інженерні практики, які
роблять лабораторну роботу безпечнішою або зрозумілішою.

- **Та сама помилка для завдання іншого користувача.** Специфікація вимагає
  перевірки авторизації для кожного запиту завдання, але не визначає помилку для
  неналежного користувача. Лабораторна робота повертає ту саму помилку `-32602` «Завдання не знайдено», що й
  для відсутнього завдання, тому користувач не може дізнатися, чи існує
  чуже завдання.
- **Затримка з джитером.** Коли сервер пропонує інтервал, клієнт
  чекає цей час плюс до 10% випадкового джитеру, що розподіляє навантаження між багатьма
  клієнтами. Якщо рекомендації немає, затримка збільшується від 1 секунди до максимуму в 30
  секунд.
- **`Mcp-Name` перевірку для `tasks/*`.** У таблиці заголовків основного протоколу вказано
  `Mcp-Name` лише для `tools/call`, `resources/read`, і `prompts/get`, а
  SDK перевіряє лише ці методи. Оскільки специфікація Tasks вимагає, щоб клієнти
  надсилали `Mcp-Name` для маршрутизації, у лабораторній роботі правило перевірки сервера основного протоколу застосовується
  також до `tasks/*` , щоб маршрутизатор і сервер ніколи не розходилися в тому,
  для якого завдання призначено запит.
- **Відкладений виконавець.** Змодельований звіт просувається на один крок щоразу, коли
  завдання завантажується, згідно з годинником. Це забезпечує детермінованість тестів.
  Реальний сервер виконує роботу у фоновому режимі або в черзі.
- **Сховище SQLite.** SQLite достатньо, щоб довести, що завдання зберігається після
  перезапуску. Для розгортання з кількома екземплярами сервера потрібне спільне сховище
  або маршрутизація за `Mcp-Name` до екземпляра, де зберігається завдання.
- **Локальний принципал у stdio.** У stdio немає автентифікації, тому кожне
  завдання stdio належить локальному користувачеві. Через HTTP завдання належать
  автентифікованому користувачеві.
- **Фіксовані демонстраційні токени.** HTTP-тести приймають `alice-token` і
  `bob-token`. Реальний сервер перевіряє токени, які
  видає сервер авторизації.

> [!WARNING]
> Ідентифікатор завдання не є доказом того, що користувач має право переглядати завдання. Специфікація
> дозволяє серверу трактувати ідентифікатори завдань як токени-носії для власного збереженого стану, але
> все одно вимагає перевіряти автентифікацію та авторизацію для кожного
> запиту завдання. Прив’язуйте кожне завдання до користувача, який його створив.

## Як працює сервер

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) визначає один клас розширення.
`intercept_tool_call` виконується перед стандартною обробкою інструментів SDK, тож може
вибрати форму результату:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` реєструє `tasks/get`, `tasks/update`, а `tasks/cancel` як
`MethodBinding` об’єкти, які SDK надає лише для версії протоколу
2026-07-28. Кожен метод завдання завантажує завдання однаково, у такому порядку:

1. Перевірити, що `Mcp-Name` відповідає `params.taskId` у HTTP.
2. Перевірити, що цей запит оголосив розширення.
3. Завантажити завдання лише для користувача, якому воно належить.
4. Видалити завдання й повернути помилку, якщо завершився термін його дії TTL.
5. Просунути змодельовану роботу до поточного часу.

`tasks/cancel` лише фіксує намір. Завдання в роботі зупиняється на межі наступного
кроку. У завдання, що очікує на введення, немає незавершеної роботи, тому його
скасовують відразу. Завдання, яке вже завершилося, зберігає свій кінцевий стан.

У лабораторній роботі не реалізовано `tasks/result` чи `tasks/list`. Вони належать до
старішого експериментального API завдань і не входять до розширення.

## Як працює клієнт

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) надає два способи роботи із завданням.

- **Прозорий.** `TasksClientExtension` оголошує розширення та вимагає
  результати з `resultType: "task"`. `Client.call_tool` а потім опитує завдання
  за вас і повертає кінцевий `CallToolResult`, тож ваш код виглядає так само,
  як і виклик без використання завдання.
- **Явний.** `session.call_tool(..., allow_claimed=True)` повертає необроблений
  дескриптор. Збережіть його, а пізніше передайте його до `TaskClient.wait`, який опитує завдання, відповідає
  на кожен запит введення один раз і повертає кінцевий стан.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` перетворює кінцевий стан завдання на те, що `tools/call` повернув би
. Він генерує `MCPError` для `failed` і `TaskCancelledError` для
`cancelled`.

> [!NOTE]
> У демонстрації запит на введення підтверджується автоматично, щоб вона могла працювати без
> вашої участі. У реальному хості покажіть запит на отримання даних людині, так само, як ви показали б
> прямий `elicitation/create` запит. Завдання не є каналом із вищим рівнем довіри.

## Перевірка поведінки

У каталозі [`solution/python`](solution/python/README.md)запустіть 21 тест із
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Більшість тестів також перевіряє негативний сценарій, тому вони виявляють саме відповідну причину, якщо
поведінка порушується.

| Тест | Що він доводить |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Без явного дозволу виклик повертає повний результат, а сховище завдань залишається порожнім. Такий самий виклик із дозволом створює одне завдання. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, а також `tasks/cancel` від клієнта, який не оголосив розширення, повертають `-32021` і вказують назву розширення. Відхилене скасування не має ефекту. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Виклик, який не можна виконати без завдання, відхиляється, і завдання не створюється. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` оголошує розширення для 2026-07-28. Ідентифікатор без префікса відхиляється. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Клієнт із дозволом отримує негайний результат від `word_count` і завдання від `generate_report`. Недійсні аргументи повертають помилку інструмента, а не завдання. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` повертає кінцевий результат завдання. |
| `test_task_survives_client_and_server_restart` | Новий сервер і новий клієнт із тим самим файлом SQLite відновлюють збережений дескриптор і завершують завдання. Збережений дескриптор не містить даних власника. Порожнє сховище повертає «Завдання не знайдено». |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Якщо вимкнути джитер і використати фальшивий годинник, клієнт чекає рівно вказані інтервали (250 мс, потім 1000 мс під час очікування на введення). Кожен `tasks/*` запит містить ідентифікатор завдання в `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Практика: джитер лише збільшує час очікування й не перевищує 10%. Якщо рекомендації немає, затримка подвоюється, аж поки не сягне 30 секунд. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Неправильний або відсутній `Mcp-Name` повертає HTTP 400 і `-32020`. Правильний заголовок повертає завдання. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` відповідає на `approval-1`, після чого завдання поновлюється та завершується. Невідомі та повторні ключі ігноруються. |
| `test_declined_input_completes_with_tool_error_not_failed` | Відхилений запит на дозвіл завершується зі станом `completed` з `isError: true`, а не `failed`. |
| `test_completed_task_carries_the_tool_result` | Завершене завдання містить результат інструмента. Завдання в роботі ще не має результату. |
| `test_failed_task_carries_the_json_rpc_error` | Невдале завдання містить `-32603` і повідомлення про стан. `final_result` викликає його. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Після підтвердження скасування завдання все ще має стан `working`. Воно `cancelled` лише після наступного кроку. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Скасування завершеного завдання залишає його в стані `completed`. Завдання, що очікує на введення, скасовується відразу. |
| `test_different_principal_is_denied_the_handle` | Інший користувач із правильним ідентифікатором завдання отримує «Завдання не знайдено» від усіх трьох методів завдання. Завдання власника все одно завершується. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Невідомі та прострочені ідентифікатори завдань повертають `-32602`, а прострочене завдання видаляється. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | У зафіксованому трасуванні для кожного запиту надіслано 2026-07-28. Виявляється використання застарілої версії або відсутність `Mcp-Name` . |
| `test_fresh_capture_matches_the_committed_trace` | Нове захоплення відповідає зафіксованому трасуванню. |
| `test_documented_client_resumes_in_new_processes` | `client.py` запускається у справжніх дочірніх процесах, виводить показаний раніше звіт і видаляє свій каталог стану. |

## Усунення несправностей

| Симптом | Причина та виправлення |
| --- | --- |
| `-32021` «Клієнт не оголосив обов’язкове розширення» | У запиті не оголошено `io.modelcontextprotocol/tasks`. Передайте `extensions=[TasksClientExtension()]` до `Client`. Оголошення задається для кожного запиту, тому кожен запит завдання має містити його. |
| `-32602` «Не вдалося отримати завдання: завдання не знайдено» | Ідентифікатор неправильний, завдання належить іншому користувачеві або сервер запущено з іншим `--db` файлом. |
| `-32602` «Не вдалося отримати завдання: термін дії завдання минув» | Минув 15-хвилинний TTL завдання. Почніть нове завдання. |
| HTTP 400 із `-32020` | `Mcp-Name` не збігається з `params.taskId`. Надсилайте моделі запитів завдань із `client.py`, які самостійно задають заголовок. |
| `UnexpectedClaimedResult` | Ви викликали `session.call_tool` для результату завдання без `allow_claimed=True`. Використайте `Client.call_tool`, або передайте `allow_claimed=True` й обробляйте дескриптор самостійно. |
| `test_fresh_capture_matches_the_committed_trace` не проходить після оновлення SDK | Трасування містить назву й версію клієнта SDK. Перегенеруйте його за допомогою `python -W error wire_trace.py` і перегляньте різницю. |

## Що замінює це

У специфікації від 2025-11-25 була експериментальна
[утиліта завдань](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
в основному протоколі. Вона використовувала `task` параметр у запиті, блокувальний
`tasks/result` метод, а `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) переніс
завдання до цього розширення та змінив дизайн:

- Сервер вирішує для кожного запиту, чи повертати завдання. Клієнт лише
  заявляє, що може його обробити.
- `tasks/get` повертає остаточний результат одразу, тож немає `tasks/result`.
- Немає `tasks/list`, тож один викликач не може виявити завдання іншого
  завдання.
- Для проміжного введення використовуються `inputRequests` і `tasks/update`, ті самі форми
  що й у запитах із кількома циклами обміну.

Це розширення несумісне на рівні протоколу з експериментальною версією. Не
копіюйте старі `tasks/result` чи `tasks/list` приклади в актуальну
реалізацію. Сервер цієї лабораторної роботи відповідає на обидва методи повідомленням `-32601` Метод
не знайдено.

Ця лабораторна робота — практичне продовження абзацу про Tasks у розділі
[розширені можливості протоколу](../mcp-protocol-features/README.md#logging-and-extensions),
де Tasks навмисно не згадується. Про інші бета-розширення дивіться в розділі
[Бета-розширення](../mcp-beta-extensions/README.md).

## Обмеження

Ці можливості не перевірялися. Вважайте їх **НЕ ПЕРЕВІРЕНИМИ**.

- Інші мови програмування. Тут задокументовано лише рішення на Python.
- Справжні OAuth, TLS і мережеві слухачі. В HTTP-тестах використовується транспорт
  ASGI у пам’яті та фіксовані демонстраційні токени.
- `notifications/tasks` через `subscriptions/listen`. Сервер **МОЖЕ** надсилати
  таким способом стан завдання, але в цій лабораторній роботі використовується лише опитування.
- Обмеження частоти запитів клієнтів на стороні сервера, якщо вони опитують частіше, ніж
  `pollIntervalMs`.
- Маршрутизація за `Mcp-Name` між кількома екземплярами сервера.
- Відповіді `-32601` для `tasks/result` і `tasks/list` перевірялися
  вручну, а не тестом.

## Походження джерел

- [Огляд розширення Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  та [огляд розширень](https://modelcontextprotocol.io/extensions/overview),
  де визначено бета-етап. Етапи визначені в
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Специфікація Tasks і схема, зафіксовані на `modelcontextprotocol/ext-tasks`
  коміті `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  та
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: розширення Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  і [SEP-2133: розширення](https://modelcontextprotocol.io/seps/2133-extensions).
- Сторінки Core від 2026-07-28:
  [узгодження розширень](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [коди помилок](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  і [перевірка сервера Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (встановлений wheel-пакет): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` обробка),
  `mcp/server/request_state.py` (`authenticated_principal`), а також
  `mcp_types/_types.py` (типи завдань, наявні лише у версії від 2025-11-25).

Повернутися до [навчального шляху модуля](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->