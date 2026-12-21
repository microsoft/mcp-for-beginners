# Расширение Tasks: возвращайте задачу, а не промис

Этот урок посвящён [спецификации MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Некоторые вызовы инструментов выполняются дольше, чем клиенту следует ждать. С
расширением сервер может вернуть `tools/call` вместо
результата идентификатор задачи. Клиент сохраняет этот идентификатор, отключается и запрашивает результат позже.
Запросить его можно и после перезапуска.

Представьте задачу как номерок в гардеробе. Вы сдаёте пальто и получаете
номерок, вместо того чтобы ждать у стойки. Можно уйти, вернуться, имея при себе только
номерок, и спросить, готово ли пальто. Однако номерок не доказывает, что
пальто принадлежит вам, поэтому гардеробщик всё равно проверит, кто вы.

> [!IMPORTANT]
> Tasks — официальное **расширение**, и не входит в основной протокол. В
> [обзоре расширений](https://modelcontextprotocol.io/extensions/overview)
> оно указано как **бета-версия**, на пути к основному протоколу (по состоянию на 2026-12-04; на странице
> не указана дата перехода на следующий этап). Клиенты и серверы используют его только после
> согласования. В Python SDK 2.3.0 нет встроенной реализации Tasks.
> В нём есть только более старые экспериментальные типы задач от 2025-11-25. В этой лабораторной работе
> самостоятельно реализуется контракт расширения на уровне обмена данными с помощью хуков расширений SDK:
> на сервере и `Extension` и `MethodBinding` на сервере, а также `ClientExtension`
> и `ResultClaim` на клиенте.

## Цели обучения

- Включать поддержку `io.modelcontextprotocol/tasks` для каждого запроса и показывать, что
  сервер никогда не использует Tasks для клиента, который не включил поддержку расширения.
- Обрабатывать оба формата результата одного инструмента: немедленный `CallToolResult` результат
  и `CreateTaskResult` задачу с `resultType: "task"`.
- Сохранять идентификатор задачи, перезапускать клиент и сервер и опрашивать тот же
  идентификатор до завершения с помощью `tasks/get`.
- Соблюдать рекомендуемое сервером `pollIntervalMs`и применять экспоненциальную задержку
  со случайным разбросом, если сервер не предложил интервал.
- Отвечать на запрос ввода во время выполнения задачи с помощью `tasks/update`.
- Читать конечные результаты и ошибки, а `tasks/cancel` считать запросом,
  а не гарантией.
- Запрещать доступ к идентификатору задачи другому вызывающему абоненту.
- Применять общие правила согласования расширений из SEP-2133 к любому
  расширению, а не только к Tasks.

## Предварительные требования

Пройдите уроки о [запросах без сохранения состояния](../../03-GettingStarted/17-stateless-core/README.md),
[запросах с несколькими обменами данными](../../03-GettingStarted/18-multi-round-trip/README.md),
и [расширенных возможностях протокола](../mcp-protocol-features/README.md). В
уроке о нескольких обменах данными объясняются `inputRequests` и `inputResponses`, которые
повторно использует Tasks.

| Язык | Среда выполнения | Зафиксированная версия SDK | Инструкции |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решение на Python](solution/python/README.md) |

Облачные ресурсы и учётные данные модели не требуются. В демонстрации используется транспорт
stdio. Тесты также запускают сервер через Streamable HTTP в памяти и используют двух демонстрационных вызывающих абонентов. Выделите примерно 60–75 минут.
Выделите примерно 60–75 минут.

## Когда использовать задачу

Несколько возможностей MCP предназначены для случаев, когда «это займёт некоторое время». Они отвечают на разные
вопросы.

| Механизм | На какой вопрос он отвечает | Как долго действует |
| --- | --- | --- |
| Уведомления о ходе выполнения | «Как продвигается этот запрос?» | Только пока открыт поток ответа на запрос. См. [расширенные возможности протокола](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Подписки | «Сообщите мне, когда каталог изменится». | Только пока `subscriptions/listen` открыт поток. См. [подписки](../../03-GettingStarted/19-subscriptions/README.md). |
| Задачи | «Я спрошу позже». | Сервер хранит состояние задачи, поэтому оно сохраняется после отключения до истечения срока её жизни (TTL). |
| Ключ идемпотентности или ключ операции | «Вы уже это сделали?» | Пока ваше приложение хранит его. Это решение на уровне архитектуры приложения, а не возможность MCP. |

Ключ идемпотентности предотвращает повторное выполнение побочного эффекта при повторном вызове. Идентификатор
задачи, который инструмент возвращает в виде текста, — просто содержимое обычного результата. В обоих
случаях универсальный клиент MCP не может опрашивать результат, а сервер не
возвращает `resultType: "task"`. В Tasks сам протокол определяет
идентификатор задачи, способ опроса, обмен данными для ввода и конечные состояния, поэтому
любой клиент с поддержкой расширения может отслеживать задачу.

## Согласование расширения

Для всех расширений действуют одни и те же правила. На
[странице управления версиями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
сказано:

- Идентификаторы расширений **MUST** соответствовать `_meta` правилам именования ключей и иметь
  обязательный префикс. Идентификатор вроде `tasks` сам по себе недопустим.
- Если одна сторона поддерживает расширение, а другая нет, поддерживающая
  сторона **MUST** либо вернуться к поведению основного протокола, либо отклонить
  запрос с соответствующей ошибкой.
- В документации расширений **SHOULD** указывать ожидаемое поведение при откате.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) дополняет это требованием, что
префикс поставщика **SHOULD** быть обратным доменным именем, например
`io.modelcontextprotocol` или `com.example`. В официальных расширениях используется префикс
`io.modelcontextprotocol` .

В версии 2026-07-28 рукопожатия нет, поэтому согласование происходит при каждом запросе.
Клиент объявляет расширение в поле `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Сервер объявляет тот же идентификатор в поле `capabilities.extensions` в
своём `server/discover` результате. Значение `{}` означает «поддерживается, настроек нет».

В этой лабораторной работе поведение при откате описано так:

| Клиент не объявляет Tasks и вызывает... | Сервер... | Причина |
| --- | --- | --- |
| `generate_report` | Выполняет отчёт синхронно и возвращает обычный завершённый результат. | Возврат к основному поведению работает, поэтому сервер корректно обрабатывает этот случай. |
| `generate_report` с `require_approval: true` | Возвращает ошибку `-32021` с `data.requiredCapabilities.extensions`. | Для одобрения во время выполнения нужна задача, поэтому сервер должен отклонить запрос. |
| `tasks/get`, `tasks/update`, или `tasks/cancel` | Возвращает ошибку `-32021`. | Спецификация Tasks требует этого для клиентов, не объявивших расширение. |

SDK также обеспечивает соблюдение правила о префиксе. Определение `Extension` подкласса
с идентификатором без префикса вызывает ошибку `TypeError` сразу после того, как Python прочитает
класс.

## Как работает задача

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

У задачи всегда одно из пяти состояний.

| Состояние | Конечное | Что `tasks/get` содержит |
| --- | --- | --- |
| `working` | Нет | `pollIntervalMs` если сервер предлагает интервал |
| `input_required` | Нет | `inputRequests`, содержит все запросы, ожидающие ответа |
| `completed` | Да | `result`, результат исходного запроса, даже если у него есть `isError: true` |
| `failed` | Да | `error`, ошибка JSON-RPC, завершившая задачу |
| `cancelled` | Да | Ничего дополнительного |

## Выполнение лабораторной работы

Настройте [решение на Python](solution/python/README.md), затем выполните эту команду из
`solution/python`:

```powershell
python -W error client.py
```

Клиент запускает три отдельных процесса сервера через stdio. Все три используют
один и тот же файл SQLite. Вы увидите примерно такой вывод:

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

| Вывод | Что он показывает |
| --- | --- |
| `protocolVersion` | Клиент и сервер использовали версию 2026-07-28. |
| `withoutExtension` | Без включения поддержки расширения тот же инструмент вернул обычный результат. Задача не создавалась. |
| `approvalWithoutExtension` | Вызов, который невозможно завершить без задачи, был отклонён с ошибкой `-32021`. |
| `handle` | После включения поддержки расширения сервер вернул идентификатор задачи. Клиент сохранил его и отключился. |
| `input requested` | Новый клиент, подключившись к новому процессу сервера, опросил сохранённый идентификатор и обнаружил, что задача ожидает одобрения. |
| `resumed` | После одобрения задача завершилась с тем же текстом отчёта. |

### Изучите трассировку обмена данными

Запуск через Streamable HTTP сохранён в файле
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
В нём показано восемь обменов: `server/discover`, `tools/call` который возвращает
задачу, четыре `tasks/get` опроса, `tasks/update`и итоговый результат `tasks/get`.
Каждый запрос содержит `io.modelcontextprotocol/protocolVersion: 2026-07-28`
в `_meta`. Идентификаторы задач заменены на `<taskId>`. Вот опрос, который обнаруживает
ожидающую ввода задачу:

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

В этом фрагменте не показаны некоторые поля, например `createdAt`, `ttlMs`,
поле `requestedSchema`запроса elicitation и `_meta`поле сервера. Обратите внимание, что
`tasks/get` в результате используется `resultType: "complete"`. Только `CreateTaskResult`
из `tools/call` использует `"task"`.

Чтобы проверить сохранённую трассировку, выполните `python -W error wire_trace.py --check`
из `solution/python`.

## Знайте правила

Эти правила взяты из
[спецификации Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
, если в таблице не указано иное. Ключевые слова в точности совпадают с формулировками спецификации.

| Правило | Ключевое слово | Где это показано в лабораторной работе | Источник |
| --- | --- | --- | --- |
| Сервер возвращает `CreateTaskResult` клиенту, который не включил расширение в этот запрос | **MUST NOT** | `intercept_tool_call` сначала проверяет объявленные в запросе расширения. | [Согласование возможностей][spec-negotiation] |
| Сервер возвращает `CreateTaskResult` по своему усмотрению для каждого запроса | **MAY** | `word_count` всегда отвечает немедленно. `generate_report` возвращает задачу. | [Согласование возможностей][spec-negotiation] |
| Объявивший расширение клиент готов обработать и `CallToolResult` , и `CreateTaskResult` | **MUST** | `TasksClientExtension` утверждает `resultType: "task"`. | [Согласование возможностей][spec-negotiation] |
| Сервер, который не может обслужить клиента без объявления расширения без задачи, возвращает `-32021` и указывает расширение | **MUST** | `require_approval` без включения поддержки | [Согласование возможностей][spec-negotiation] |
| `resultType` включается `"task"` в `CreateTaskResult` и никогда не включается в какой-либо другой результат | **MUST**, **MUST NOT** | Идентификаторы задач используют `"task"`. `tasks/*` результаты используют `"complete"`. | [Полиморфные результаты][spec-polymorphic] |
| Сервер возвращает `CreateTaskResult` только после надёжного создания задачи | **MUST NOT** | Вставка в SQLite фиксируется до возврата идентификатора. | [Создание задачи][spec-creation] |
| Клиенты соблюдают `pollIntervalMs`, который может меняться в ходе задачи | **SHOULD**, **MAY** | `TaskClient.wait` использует последний интервал: 250 мс во время работы и 1000 мс в ожидании ввода. | [Опрос задач][spec-polling] |
| Клиенты сохраняют идентификаторы задач, чтобы продолжить опрос после перезапуска | **SHOULD** | `save_handle` и `load_handle` | [Опрос задач][spec-polling] |
| Для `input_required`, `inputRequests` содержит все запросы, ожидающие ответа | **MUST** | `tasks/get` возвращает `approval-1` до получения ответа. | [Опрос задач][spec-polling] |
| Клиенты обрабатывают каждую запись `inputRequests` как соответствующий отдельный запрос | **MUST** | Политика ответов по умолчанию `decline_all`, отклоняет всё, что не было проверено человеком. | [Запросы обновления задачи][spec-update] |
| Каждый ключ `inputRequests` уникален на протяжении всего срока жизни задачи | **MUST** | `approval-1` выдаётся один раз. Клиент отвечает на каждый ключ один раз. | [Запросы обновления задачи][spec-update] |
| Сервер подтверждает `tasks/update` пустым результатом и игнорирует ключи, для которых нет незавершенных запросов | **ДОЛЖЕН**, **СЛЕДУЕТ** | Неизвестные и повторяющиеся ключи подтверждаются, но ни на что не влияют. | [Запросы на обновление задачи][spec-update] |
| Для отмены используется `tasks/cancel`, а не `notifications/cancelled` | **НЕ ДОЛЖЕН** | `TaskClient.cancel` | [Отмена задачи][spec-cancel] |
| После подтверждения отмены статус может оставаться `working` и может завершиться состоянием, отличным от `cancelled` | **МОЖЕТ** | Выполняющаяся задача останавливается на следующем шаге. Завершенная задача остается `completed`. | [Отмена задачи][spec-cancel] |
| `failed` никогда не используется для результата инструмента с `isError: true`. Сбойная задача содержит `error`и должна содержать `statusMessage` | **НЕ ДОЛЖЕН**, **ДОЛЖЕН**, **СЛЕДУЕТ** | Отклоненный запрос на подтверждение — это `completed` с `isError`. Ошибка рендерера — это `failed` с `-32603`. | [Ошибки выполнения задачи][spec-exec-errors] |
| При использовании Streamable HTTP клиент задает `Mcp-Name` равным `params.taskId` для `tasks/get`, `tasks/update`, а `tasks/cancel` | **ДОЛЖЕН** | Модели запросов задают `name_param = "taskId"`, поэтому SDK заполняет заголовок. | [Заголовки маршрутизации][spec-routing] |
| Недопустимый или неизвестный `taskId` возвращает `-32602` | **ДОЛЖЕН** для `tasks/get`, **СЛЕДУЕТ** для обновления и отмены | Все три метода возвращают `-32602` "Failed to retrieve task: Task not found". | [Ошибки протокола][spec-protocol-errors] |
| Клиент, не объявивший расширение, который отправляет `tasks/get`, `tasks/update`или `tasks/cancel` получает `-32021` | **ДОЛЖЕН** | `_load` вызывает метод SDK `require_client_extension`. | [Ошибки протокола][spec-protocol-errors] |
| Идентификаторы задач обладают достаточной энтропией, чтобы третья сторона не могла их угадать | **ДОЛЖЕН** | `secrets.token_urlsafe(32)` | [Меры безопасности][spec-security] |
| Сервер аутентифицирует и авторизует каждый запрос задачи | **ДОЛЖЕН** | Каждая задача хранится с указанием ее владельца и загружается только для этого владельца. | [Меры безопасности][spec-security] |
| По истечении TTL сервер может пометить задачу как `failed` и удалить ее | **МОЖЕТ** | В примере лабораторной работы просроченная задача удаляется, а сервер возвращает `-32602` "Task has expired". | [Опрос задач][spec-polling] |
| При использовании HTTP сервер отклоняет `Mcp-Name` заголовок, не совпадающий с телом запроса, с кодом HTTP 400 и `-32020` | **ДОЛЖЕН** (ядра) | `check_routing_header` | [Проверка сервера Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Практические решения в этой лабораторной работе

Эти решения не являются требованиями спецификации. Это инженерные практики, которые
делают лабораторную работу безопаснее или понятнее.

- **Одинаковая ошибка для задачи другого пользователя.** Спецификация требует
  проверять авторизацию для каждого запроса задачи, но не определяет ошибку для
  неверного пользователя. В лабораторной работе возвращается та же ошибка `-32602` "Task not found", что и
  для отсутствующей задачи, чтобы пользователь не мог узнать, существует ли
  чужая задача.
- **Задержка с экспоненциальным ростом и случайным разбросом.** Если сервер предлагает интервал, клиент
  ждет указанное время плюс случайный разброс до 10%, что распределяет нагрузку между множеством
  клиентов. Если интервал не указан, задержка увеличивается с 1 секунды до 30
  секунд.
- **`Mcp-Name` проверка для `tasks/*`.** В таблице заголовков ядра указано
  `Mcp-Name` только для `tools/call`, `resources/read`, а также `prompts/get`, и
  SDK проверяет только эти методы. Поскольку спецификация Tasks требует от клиентов
  отправлять `Mcp-Name` для маршрутизации, в лабораторной работе правило проверки сервера ядра применяется
  также к `tasks/*` , чтобы маршрутизатор и сервер никогда не расходились во мнении о том,
  для какой задачи предназначен запрос.
- **Ленивый исполнитель.** Смоделированный отчет продвигается на один шаг при каждой
  загрузке задачи — в зависимости от времени. Это делает тесты детерминированными.
  Настоящий сервер выполняет работу в фоновом режиме или в очереди.
- **Хранение в SQLite.** SQLite достаточно, чтобы показать, что задача сохраняется после
  перезапуска. Для развертывания с несколькими экземплярами сервера требуется общее хранилище
  или маршрутизация по `Mcp-Name` к экземпляру, в котором хранится задача.
- **Локальный субъект при использовании stdio.** В stdio нет аутентификации, поэтому каждая
  задача stdio принадлежит локальному пользователю. При использовании HTTP задачи принадлежат
  аутентифицированному пользователю.
- **Фиксированные демонстрационные токены.** В тестах HTTP принимаются `alice-token` и
  `bob-token`. Настоящий сервер проверяет токены, выданные
  сервером авторизации.

> [!WARNING]
> Идентификатор задачи не доказывает, что пользователь имеет право просматривать эту задачу. Спецификация
> позволяет серверу считать идентификаторы задач токенами предъявителя для доступа к хранящемуся у него состоянию, но
> все равно требует проверять аутентификацию и авторизацию для каждого запроса
> задачи. Связывайте каждую задачу с создавшим ее пользователем.

## Как устроен сервер

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) определяет один класс расширений.
`intercept_tool_call` выполняется до стандартной обработки инструментов SDK, поэтому позволяет
выбрать форму результата:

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

`methods()` регистрирует `tasks/get`, `tasks/update`, а `tasks/cancel` как
`MethodBinding` объекты, обслуживаемые SDK только при версии протокола
2026-07-28. Каждый метод работы с задачей загружает ее одинаково, в следующем порядке:

1. Проверить, что `Mcp-Name` совпадает с `params.taskId` при использовании HTTP.
2. Проверить, что этот запрос объявил расширение.
3. Загрузить задачу только для принадлежащего ей пользователя.
4. Удалить задачу и вернуть ошибку, если истек ее TTL.
5. Продвинуть смоделированную работу до текущего времени.

`tasks/cancel` только фиксирует намерение. Выполняющаяся задача останавливается на границе
следующего шага. У задачи, ожидающей ввода, нет выполняющейся работы, поэтому она
отменяется сразу. Уже завершенная задача сохраняет свое конечное состояние.

В лабораторной работе не реализованы `tasks/result` и `tasks/list`. Они относятся к
старому экспериментальному API задач и отсутствуют в расширении.

## Как устроен клиент

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) предоставляет два способа работы с задачей.

- **Прозрачный.** `TasksClientExtension` объявляет расширение и запрашивает
  результаты с помощью `resultType: "task"`. `Client.call_tool` а затем опрашивает задачу
  за вас и возвращает окончательный `CallToolResult`, поэтому ваш код выглядит так же,
  как при вызове без использования задачи.
- **Явный.** `session.call_tool(..., allow_claimed=True)` возвращает необработанный
  дескриптор. Сохраните его, а позже передайте в `TaskClient.wait`, который опрашивает задачу, однократно отвечает
  на каждый запрос ввода и возвращает конечное состояние.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` преобразует конечное состояние задачи в то, что `tools/call` вернул бы
. Для `MCPError` вызывает `failed` а для `TaskCancelledError` вызывает
`cancelled`.

> [!NOTE]
> В демонстрационном примере запрос ввода подтверждается автоматически, чтобы он мог выполняться без
> вашего участия. В настоящем хосте покажите запрос на получение данных пользователю, как вы показали бы
> обычный `elicitation/create` запрос. Задача не является каналом с более высоким уровнем доверия.

## Проверка поведения

Из [`solution/python`](solution/python/README.md)запустите 21 тест с помощью
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Большинство тестов также проверяют отрицательный сценарий, поэтому они завершаются ошибкой по правильной причине, если
поведение нарушается.

| Тест | Что он проверяет |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Без явного согласия вызов возвращает полный результат, а хранилище задач остается пустым. Тот же вызов с явным согласием создает одну задачу. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, а также `tasks/cancel` от клиента, не объявившего расширение, возвращают `-32021` и указывают расширение. Отклоненная отмена не влияет на задачу. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Вызов, который нельзя выполнить без задачи, отклоняется, и задача не создается. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` объявляет расширение для версии 2026-07-28. Идентификатор без префикса отклоняется. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Клиент, давший согласие, сразу получает результат от `word_count` и задачу от `generate_report`. Недопустимые аргументы приводят к ошибке инструмента, а не к созданию задачи. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` возвращает окончательный результат задачи. |
| `test_task_survives_client_and_server_restart` | Новые сервер и клиент с тем же файлом SQLite продолжают выполнение сохраненного дескриптора до завершения. В сохраненном дескрипторе не хранится владелец. Пустое хранилище возвращает "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | При отключенном случайном разбросе и фиктивных часах клиент ждет ровно указанные интервалы (250 мс, затем 1000 мс в ожидании ввода). Каждый `tasks/*` запрос содержит идентификатор задачи в `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Практическая проверка: случайный разброс только увеличивает время ожидания и не превышает 10%. Если интервал не задан, задержка удваивается, но не более чем до 30 секунд. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Неверный или отсутствующий `Mcp-Name` возвращает HTTP 400 и `-32020`. При правильном значении возвращается задача. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` отвечает на запросы `approval-1`, после чего задача возобновляется и завершается. Неизвестные и повторяющиеся ключи игнорируются. |
| `test_declined_input_completes_with_tool_error_not_failed` | Отклоненный запрос на подтверждение завершается состоянием `completed` с `isError: true`, а не `failed`. |
| `test_completed_task_carries_the_tool_result` | Завершенная задача содержит результат инструмента. У выполняющейся задачи результата пока нет. |
| `test_failed_task_carries_the_json_rpc_error` | Сбойная задача содержит `-32603` и сообщение о состоянии. `final_result` вызывает исключение. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | После подтверждения отмены задача все еще находится в состоянии `working`. Она `cancelled` переходит в конечное состояние только после следующего шага. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Отмена завершенной задачи оставляет ее в состоянии `completed`. Задача, ожидающая ввода, отменяется сразу. |
| `test_different_principal_is_denied_the_handle` | Другой пользователь с правильным идентификатором задачи получает "Task not found" от всех трех методов работы с задачами. Задача владельца по-прежнему завершается. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Неизвестные и просроченные идентификаторы задач возвращают `-32602`, а просроченная задача удаляется. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | В сохраненной трассировке для каждого запроса отправлялась версия 2026-07-28. Обнаруживается понижение версии или отсутствие `Mcp-Name` . |
| `test_fresh_capture_matches_the_committed_trace` | Новая запись полностью совпадает с сохраненной трассировкой. |
| `test_documented_client_resumes_in_new_processes` | `client.py` запускается в настоящих подпроцессах, выводит показанный ранее отчет и удаляет каталог с данными. |

## Устранение неполадок

| Симптом | Причина и решение |
| --- | --- |
| `-32021` "Client did not declare required extension" | В запросе не объявлено `io.modelcontextprotocol/tasks`. Передайте `extensions=[TasksClientExtension()]` в `Client`. Объявление задается отдельно для каждого запроса, поэтому его необходимо включать во все запросы, связанные с задачей. |
| `-32602` "Failed to retrieve task: Task not found" | Неверный идентификатор, задача принадлежит другому пользователю или сервер был запущен с другим `--db` файлом. |
| `-32602` "Failed to retrieve task: Task has expired" | Истек 15-минутный TTL задачи. Создайте новую задачу. |
| HTTP 400 с сообщением `-32020` | `Mcp-Name` не совпадает с `params.taskId`. Отправляйте модели запросов задач из `client.py`, которые задают заголовок автоматически. |
| `UnexpectedClaimedResult` | Вы вызвали `session.call_tool` для результата задачи без `allow_claimed=True`. Используйте `Client.call_tool`или передайте `allow_claimed=True` и обрабатывайте дескриптор самостоятельно. |
| `test_fresh_capture_matches_the_committed_trace` перестаёт работать после обновления SDK | Запись трассировки содержит имя и версию клиента SDK. Пересоздайте её с помощью `python -W error wire_trace.py` и проверьте diff. |

## Что заменено

В спецификации от 2025-11-25 была экспериментальная
[утилита задач](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
в основном протоколе. Она использовала `task` параметр в запросе, блокирующий
`tasks/result` метод и `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) перенёс
задачи в это расширение и изменил архитектуру:

- Сервер решает для каждого запроса, возвращать ли задачу. Клиент лишь
  указывает, что умеет обрабатывать задачи.
- `tasks/get` возвращает окончательный результат сразу, поэтому нет `tasks/result`.
- Нет `tasks/list`, поэтому один вызывающий не может обнаружить задачи другого вызывающего
  задачи.
- Для ввода в ходе выполнения используются `inputRequests` и `tasks/update`, те же структуры
  что и для запросов с несколькими обменами.

Расширение несовместимо на уровне передачи данных с экспериментальной версией. Не
копируйте старые примеры `tasks/result` или `tasks/list` в текущую реализацию. Сервер этой лабораторной работы отвечает на оба метода сообщением
Метод `-32601` не
найден.

Эта лабораторная работа — практическое продолжение абзаца о задачах в разделе
[дополнительные возможности протокола](../mcp-protocol-features/README.md#logging-and-extensions),
который намеренно не рекламирует Tasks. О других расширениях Beta см.
[расширения Beta](../mcp-beta-extensions/README.md).

## Ограничения

Эти части не проверялись. Считайте их **НЕПРОВЕРЕННЫМИ**.

- Другие языки. Здесь описано только решение на Python.
- Настоящие OAuth, TLS и сетевые обработчики. В HTTP-тестах используются транспорт ASGI в памяти
  и фиксированные демонстрационные токены.
- `notifications/tasks` через `subscriptions/listen`. Сервер **МОЖЕТ** отправлять
  таким образом обновления статуса задачи, но в этой лабораторной работе используется только опрос.
- Ограничение частоты запросов на стороне сервера для клиентов, опрашивающих чаще, чем
  `pollIntervalMs`.
- Маршрутизация по `Mcp-Name` между несколькими экземплярами сервера.
- Ответы `-32601` для `tasks/result` и `tasks/list` проверялись
  вручную, а не с помощью теста.

## Происхождение источников

- [Обзор расширения Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  и [обзор расширений](https://modelcontextprotocol.io/extensions/overview),
  в котором указана стадия Beta. Стадии определены в
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Спецификация и схема Tasks, зафиксированные на `modelcontextprotocol/ext-tasks`
  коммите `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  и
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: расширение Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  и [SEP-2133: расширения](https://modelcontextprotocol.io/seps/2133-extensions).
- Страницы основного протокола от 2026-07-28:
  [согласование расширений](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [коды ошибок](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  и [проверка сервера Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (установленного wheel-пакета): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` обработка),
  `mcp/server/request_state.py` (`authenticated_principal`), а также
  `mcp_types/_types.py` (типы задач, относящиеся только к версии от 2025-11-25).

Вернуться к [траектории изучения модуля](../README.md#lessons-and-sample-projects).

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
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->