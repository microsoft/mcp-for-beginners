# Расширение Tasks: вернуть задачу, а не обещание

Этот урок посвящён [спецификации MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Некоторые вызовы инструментов занимают больше времени, чем клиенту следует ждать. С расширением Tasks
сервер может ответить на `tools/call` дескриптором задачи вместо
результата. Клиент сохраняет этот дескриптор, отключается и повторяет запрос позже.
Он может запросить результат даже после перезапуска.

Представьте задачу как номерок из гардероба. Вы сдаёте пальто и получаете
номерок вместо того, чтобы ждать у стойки. Вы можете уйти, вернуться только с
номерком и спросить, готово ли пальто. Однако номерок не доказывает, что
пальто принадлежит вам, поэтому служащий всё равно проверяет, кто вы.

> [!IMPORTANT]
> Tasks — официальное **расширение** MCP, а не часть основного протокола. В
> [обзоре расширений](https://modelcontextprotocol.io/extensions/overview)
> оно указано как **Beta** на пути к Core (по состоянию на 2026-12-04; на странице
> не указана дата перехода на этот этап). Клиенты и серверы используют его, только если
> согласовали его поддержку. В Python SDK 2.3.0 нет встроенной реализации Tasks.
> В нём есть только старые экспериментальные типы задач от 2025-11-25. В этой лабораторной работе
> контракт расширения на уровне обмена данными реализован самостоятельно с помощью хуков
> расширений SDK: `Extension` и `MethodBinding` на сервере и `ClientExtension`
> и `ResultClaim` на клиенте.

## Цели обучения

- Включать `io.modelcontextprotocol/tasks` для каждого запроса и показывать, что
  сервер никогда не использует Tasks для клиента, который не включил эту возможность.
- Обрабатывать обе формы результата одного инструмента: немедленный `CallToolResult` и
  `CreateTaskResult` с `resultType: "task"`.
- Сохранять дескриптор задачи, перезапускать клиент и сервер и опрашивать тот же
  дескриптор до завершения с помощью `tasks/get`.
- Соблюдать предложенное сервером значение `pollIntervalMs` и использовать экспоненциальную задержку
  со случайным разбросом, если сервер его не предлагает.
- Отвечать на запрос ввода данных во время выполнения задачи с помощью `tasks/update`.
- Читать конечные результаты и ошибки и воспринимать `tasks/cancel` как запрос,
  а не гарантию.
- Отклонять дескриптор задачи, предъявленный другим вызывающим.
- Применять общие правила согласования расширений из SEP-2133 к любым
  расширениям, а не только к Tasks.

## Предварительные требования

Пройдите уроки [запросы без сохранения состояния](../../03-GettingStarted/17-stateless-core/README.md),
[запросы с несколькими обменами данными](../../03-GettingStarted/18-multi-round-trip/README.md)
и [расширенные возможности протокола](../mcp-protocol-features/README.md). В уроке о запросах
с несколькими обменами данными объясняются `inputRequests` и `inputResponses`, которые
повторно используются в Tasks.

| Язык | Среда выполнения | Зафиксированная версия SDK | Инструкции |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решение на Python](solution/python/README.md) |

Облачные ресурсы и учётные данные модели не требуются. В демонстрации используется
транспорт stdio. Тесты также запускают сервер через Streamable HTTP в
памяти с двумя демонстрационными клиентами. Выделите примерно 60–75 минут.

## Когда использовать задачу

Несколько возможностей MCP решают проблему «это займёт некоторое время». Они отвечают на разные
вопросы.

| Механизм | На какой вопрос отвечает | Как долго действует |
| --- | --- | --- |
| Уведомления о ходе выполнения | «Как продвигается этот запрос?» | Только пока открыт поток ответа на запрос. См. [расширенные возможности протокола](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Подписки | «Сообщите мне, когда каталог изменится». | Только пока открыт поток `subscriptions/listen`. См. [подписки](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | «Я спрошу позже». | Сервер хранит состояние задачи, поэтому оно сохраняется после отключения до истечения TTL. |
| Ключ идемпотентности или ключ операции | «Вы уже это сделали?» | Пока ваше приложение хранит его. Это решение на уровне приложения, а не возможность MCP. |

Ключ идемпотентности предотвращает повторение побочного эффекта при повторном вызове. Идентификатор задания,
который возвращает инструмент в виде текста, — это просто содержимое обычного результата. В обоих
случаях универсальный клиент MCP не может опрашивать результат, а сервер никогда
не возвращает `resultType: "task"`. В Tasks протокол сам определяет
дескриптор, метод опроса, обмен данными для ввода и конечные состояния, поэтому
любой клиент, поддерживающий расширение, может отслеживать задачу.

## Согласование расширения

Для расширений действуют одинаковые правила независимо от того, какое именно расширение используется. На
[странице о версиях](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
сказано:

- Идентификаторы расширений **ДОЛЖНЫ** соответствовать правилам именования ключей `_meta` и содержать
  обязательный префикс. Идентификатор `tasks` без префикса недопустим.
- Если одна сторона поддерживает расширение, а другая нет, поддерживающая
  сторона **ДОЛЖНА** либо вернуться к поведению основного протокола, либо отклонить
  запрос с подходящей ошибкой.
- В документации расширений **СЛЕДУЕТ** описывать ожидаемое поведение при откате.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) дополняет это положение:
префиксом поставщика **СЛЕДУЕТ** использовать доменное имя в обратном порядке, например
`io.modelcontextprotocol` или `com.example`. В официальных расширениях используется префикс
`io.modelcontextprotocol`.

В версии 2026-07-28 рукопожатия нет, поэтому согласование выполняется для каждого запроса.
Клиент объявляет расширение в поле запроса `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Сервер объявляет тот же идентификатор в поле `capabilities.extensions` результата
`server/discover`. Значение `{}` означает «поддерживается, без настроек».

В этой лабораторной работе поведение при откате описано так:

| Клиент не объявляет Tasks и вызывает... | Сервер... | Причина |
| --- | --- | --- |
| `generate_report` | Выполняет отчёт синхронно и возвращает обычный завершённый результат. | Возврат к поведению основного протокола работает, поэтому сервер корректно обрабатывает отсутствие расширения. |
| `generate_report` с `require_approval: true` | Возвращает ошибку `-32021` с `data.requiredCapabilities.extensions`. | Для запроса подтверждения во время выполнения нужна задача, поэтому сервер должен отклонить запрос. |
| `tasks/get`, `tasks/update` или `tasks/cancel` | Возвращает ошибку `-32021`. | Спецификация Tasks требует этого для клиентов, не объявивших расширение. |

SDK также применяет правило о префиксе. Определение подкласса `Extension` с
идентификатором без префикса вызывает `TypeError` сразу после того, как Python читает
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

Задача всегда находится в одном из пяти состояний.

| Статус | Конечное | Что содержит `tasks/get` |
| --- | --- | --- |
| `working` | Нет | `pollIntervalMs`, если сервер его предлагает |
| `input_required` | Нет | `inputRequests`, содержащий все ожидающие запросы |
| `completed` | Да | `result`, результат исходного запроса, даже если в нём есть `isError: true` |
| `failed` | Да | `error`, ошибка JSON-RPC, завершившая задачу |
| `cancelled` | Да | Ничего дополнительного |

## Запуск лабораторной работы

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
| `protocolVersion` | Клиент и сервер использовали 2026-07-28. |
| `withoutExtension` | Без явного согласия тот же инструмент вернул обычный результат. Задача не была создана. |
| `approvalWithoutExtension` | Вызов, который не мог завершиться без задачи, был отклонён с `-32021`. |
| `handle` | После явного согласия сервер вернул дескриптор задачи. Клиент сохранил его и отключился. |
| `input requested` | Новый клиент, взаимодействуя с новым процессом сервера, опросил сохранённый дескриптор и обнаружил, что задача ожидает подтверждения. |
| `resumed` | После подтверждения задача завершилась с тем же текстом отчёта. |

### Прочитайте трассировку обмена

Запуск через Streamable HTTP сохранён в
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
В ней показаны восемь обменов: `server/discover`, `tools/call`, который возвращает
задачу, четыре опроса `tasks/get`, `tasks/update` и заключительный `tasks/get`.
Каждый запрос содержит `io.modelcontextprotocol/protocolVersion: 2026-07-28`
в `_meta`. Идентификаторы задач заменены на `<taskId>`. Вот опрос, который обнаруживает,
что задача ожидает ввода:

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

В этом фрагменте опущены несколько полей, например `createdAt`, `ttlMs`,
`requestedSchema` запроса на сбор данных и `_meta` сервера. Обратите внимание, что
результат `tasks/get` использует `resultType: "complete"`. Только `CreateTaskResult`
из `tools/call` использует `"task"`.

Чтобы проверить зафиксированную трассировку, запустите `python -W error wire_trace.py --check`
из `solution/python`.

## Знайте правила

Эти правила взяты из
[спецификации Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md),
если в таблице не указано иное. Ключевые слова в точности соответствуют спецификации.

| Правило | Ключевое слово | Где это показано в лабораторной работе | Источник |
| --- | --- | --- | --- |
| Сервер возвращает `CreateTaskResult` клиенту, который не включил расширение в этот запрос | **MUST NOT** | `intercept_tool_call` сначала проверяет объявленные в запросе расширения. | [Согласование возможностей][spec-negotiation] |
| Сервер по своему усмотрению возвращает `CreateTaskResult` для каждого запроса | **MAY** | `word_count` всегда отвечает немедленно. `generate_report` возвращает задачу. | [Согласование возможностей][spec-negotiation] |
| Клиент, объявивший поддержку, готов обработать как `CallToolResult`, так и `CreateTaskResult` | **MUST** | `TasksClientExtension` заявляет `resultType: "task"`. | [Согласование возможностей][spec-negotiation] |
| Сервер, который не может обслужить клиента без объявления поддержки без задачи, возвращает `-32021` и указывает расширение | **MUST** | `require_approval` без явного согласия | [Согласование возможностей][spec-negotiation] |
| `resultType` — это `"task"` для `CreateTaskResult` и никогда не используется для какого-либо другого результата | **MUST**, **MUST NOT** | Для дескрипторов используется `"task"`. В результатах `tasks/*` используется `"complete"`. | [Полиморфные результаты][spec-polymorphic] |
| Сервер возвращает `CreateTaskResult` только после надёжного создания задачи | **MUST NOT** | Вставка в SQLite фиксируется до возврата дескриптора. | [Создание задачи][spec-creation] |
| Клиенты соблюдают `pollIntervalMs`, который может меняться во время выполнения задачи | **SHOULD**, **MAY** | `TaskClient.wait` использует последний интервал: 250 мс во время работы, 1000 мс в ожидании ввода. | [Опрос задачи][spec-polling] |
| Клиенты сохраняют идентификаторы задач, чтобы возобновить опрос после перезапуска | **SHOULD** | `save_handle` и `load_handle` | [Опрос задачи][spec-polling] |
| Для `input_required`, `inputRequests` содержит все ожидающие запросы | **MUST** | `tasks/get` возвращает `approval-1`, пока на него не ответят. | [Опрос задачи][spec-polling] |
| Клиенты обрабатывают каждую запись `inputRequests` так же, как соответствующий отдельный запрос | **MUST** | Политика ответа по умолчанию, `decline_all`, отклоняет всё, что не проверил человек. | [Запросы обновления задачи][spec-update] |
| Каждый ключ `inputRequests` уникален на протяжении всего срока существования задачи | **MUST** | `approval-1` выдаётся один раз. Клиент отвечает на каждый ключ один раз. | [Запросы обновления задачи][spec-update] |
| Сервер подтверждает `tasks/update` пустым результатом и игнорирует ключи, которые не ожидают обработки | **MUST**, **SHOULD** | Неизвестные и повторные ключи подтверждаются, но не влияют на результат. | [Запросы обновления задачи][spec-update] |
| Для отмены используется `tasks/cancel`, а не `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [Отмена задачи][spec-cancel] |
| После подтверждения отмены статус может оставаться `working` и завершиться состоянием, отличным от `cancelled` | **MAY** | Работающая задача останавливается на следующем шаге. Завершённая задача остаётся `completed`. | [Отмена задачи][spec-cancel] |
| `failed` никогда не используется для результата инструмента с `isError: true`. Неудачно завершившаяся задача содержит `error` и должна содержать `statusMessage` | **MUST NOT**, **MUST**, **SHOULD** | Отклонённое подтверждение — это `completed` с `isError`. Ошибка рендеринга — это `failed` с `-32603`. | [Ошибки выполнения задачи][spec-exec-errors] |
| В Streamable HTTP клиент устанавливает `Mcp-Name` в значение `params.taskId` для `tasks/get`, `tasks/update` и `tasks/cancel` | **MUST** | В моделях запросов задаётся `name_param = "taskId"`, поэтому SDK заполняет заголовок. | [Заголовки маршрутизации][spec-routing] |
| Для недопустимого или неизвестного `taskId` возвращается `-32602` | **MUST** для `tasks/get`, **SHOULD** для обновления и отмены | Все три метода возвращают `-32602` "Failed to retrieve task: Task not found". | [Ошибки протокола][spec-protocol-errors] |
| Клиент без объявления поддержки, отправляющий `tasks/get`, `tasks/update` или `tasks/cancel`, получает `-32021` | **MUST** | `_load` вызывает `require_client_extension` из SDK. | [Ошибки протокола][spec-protocol-errors] |
| Идентификаторы задач обладают достаточной энтропией, чтобы третья сторона не смогла их угадать | **MUST** | `secrets.token_urlsafe(32)` | [Соображения безопасности][spec-security] |
| Сервер аутентифицирует и авторизует каждый запрос задачи | **MUST** | Каждая задача хранится вместе с данными о её владельце и загружается только для этого владельца. | [Соображения безопасности][spec-security] |
| По истечении TTL сервер может пометить задачу как `failed` и удалить её | **MAY** | В лабораторной работе удаляется просроченная задача и возвращается `-32602` "Task has expired". | [Опрос задачи][spec-polling] |
| В HTTP сервер отклоняет заголовок `Mcp-Name`, не совпадающий с телом запроса, с HTTP 400 и `-32020` | **MUST** (core) | `check_routing_header` | [Проверка сервера Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Практика в этой лабораторной работе

Эти варианты не являются требованиями спецификации. Это инженерные практики, которые
делают лабораторную работу безопаснее или проще для выполнения.

- **Та же ошибка для задачи другого вызывающего.** Спецификация требует
  проверку авторизации для каждого запроса задачи, но не определяет ошибку для
  неверного вызывающего. Лабораторная работа возвращает ту же ошибку `-32602` «Задача не найдена», что и
  для отсутствующей задачи, поэтому вызывающий не может узнать, существует ли
  чужая задача.
- **Экспоненциальная задержка с джиттером.** Когда сервер предлагает интервал, клиент
  ждёт указанное время плюс случайный джиттер до 10%, что распределяет нагрузку между
  клиентами. Если интервал не предложен, задержка увеличивается с 1 секунды до максимум 30
  секунд.
- **`Mcp-Name` валидация для `tasks/*`.** В основной таблице заголовков перечислены
  `Mcp-Name` только для `tools/call`, `resources/read`и `prompts/get`и
  SDK проверяет только эти методы. Поскольку спецификация Tasks предписывает клиентам
  отправлять `Mcp-Name` для маршрутизации, лабораторная работа применяет правило основной валидации сервера
  также к `tasks/*` , чтобы маршрутизатор и сервер никогда не расходились во мнении о том,
  для какой задачи предназначен запрос.
- **Ленивый обработчик.** Имитируемый отчёт продвигается на один шаг при каждой
  загрузке задачи, исходя из времени. Это делает тесты детерминированными.
  Реальный сервер выполняет работу в фоновом режиме или в очереди.
- **Хранилище SQLite.** SQLite достаточно, чтобы доказать, что задача переживает
  перезапуск. Развёртыванию с несколькими экземплярами сервера нужно общее хранилище,
  либо маршрутизация по `Mcp-Name` к экземпляру, в котором хранится задача.
- **Локальный субъект в stdio.** В stdio нет аутентификации, поэтому каждая
  задача stdio принадлежит локальному пользователю. По HTTP задачи принадлежат
  аутентифицированному вызывающему.
- **Фиксированные демонстрационные токены.** HTTP-тесты принимают `alice-token` и
  `bob-token`. Реальный сервер проверяет токены, выданные сервером
  авторизации.

> [!WARNING]
> Идентификатор задачи не доказывает, что вызывающий вправе видеть эту задачу. Спецификация
> позволяет серверу считать идентификаторы задач токенами предъявителя для доступа к сохранённому состоянию, но
> всё равно требует проверять аутентификацию и авторизацию для каждого запроса
> задачи. Привязывайте каждую задачу к создавшему её вызывающему.

## Понять сервер

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) определяет один класс расширения.
`intercept_tool_call` выполняется до обычной обработки инструментов SDK, поэтому может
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

`methods()` регистрирует `tasks/get`, `tasks/update`и `tasks/cancel` как
`MethodBinding` объекты, которые SDK обслуживает только в версии протокола
2026-07-28. Каждый метод задачи загружает задачу одинаково, в таком порядке:

1. Проверить, что `Mcp-Name` соответствует `params.taskId` по HTTP.
2. Проверить, что этот запрос объявил расширение.
3. Загрузить задачу только для принадлежащего ей вызывающего.
4. Удалить задачу и вернуть ошибку, если истёк её TTL.
5. Продвинуть имитируемую работу до текущего времени.

`tasks/cancel` лишь фиксирует намерение. Выполняющаяся задача останавливается на следующей
границе шага. У задачи, ожидающей ввода, нет выполняющейся работы, поэтому её
сразу отменяют. Уже завершённая задача сохраняет конечное состояние.

В лабораторной работе не реализованы `tasks/result` или `tasks/list`. Они относятся к
старому экспериментальному API задач и отсутствуют в расширении.

## Понять клиент

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) предоставляет два способа работы с задачей.

- **Прозрачный.** `TasksClientExtension` объявляет расширение и запрашивает
  результаты с помощью `resultType: "task"`. `Client.call_tool` , затем сам опрашивает задачу
  и возвращает окончательный `CallToolResult`, поэтому ваш код выглядит так же,
  как при вызове без использования задачи.
- **Явный.** `session.call_tool(..., allow_claimed=True)` возвращает необработанный
  дескриптор. Сохраните его и позже передайте в `TaskClient.wait`, который опрашивает, отвечает
  на каждый запрос ввода один раз и возвращает конечное состояние.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` преобразует конечное состояние задачи в то, что `tools/call` вернул бы
. Для `MCPError` вызывает исключение `failed` и `TaskCancelledError` для
`cancelled`.

> [!NOTE]
> Демонстрация автоматически одобряет запрос ввода, чтобы запускаться без
> вас. В реальном хосте покажите запрос на получение данных человеку, как вы показали бы
> прямой `elicitation/create` запрос. Задача не является каналом с более высоким уровнем доверия.

## Проверить поведение

Из [`solution/python`](solution/python/README.md), запустите 21 тест в
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Большинство тестов также проверяют отрицательный случай, чтобы при нарушении
поведения они завершались ошибкой по правильной причине.

| Тест | Что доказывает |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Без явного согласия вызов возвращает полный результат, а хранилище задач остаётся пустым. Тот же вызов с явным согласием создаёт одну задачу. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`и `tasks/cancel` от клиента, не объявившего расширение, возвращают `-32021` и называют расширение. Отклонённая отмена не имеет эффекта. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Вызов, который не может выполниться без задачи, отклоняется, задача не создаётся. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` объявляет расширение в версии 2026-07-28. Идентификатор без префикса отклоняется. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Клиент, давший явное согласие, немедленно получает результат от `word_count` и задачу от `generate_report`. Недопустимые аргументы возвращают ошибку инструмента, а не задачу. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` возвращает конечный результат задачи. |
| `test_task_survives_client_and_server_restart` | Новый сервер и новый клиент с тем же файлом SQLite возобновляют сохранённый дескриптор до завершения. Сохранённый дескриптор не содержит владельца. Пустое хранилище возвращает «Задача не найдена». |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | При отключённом джиттере и фиктивных часах клиент ждёт ровно предложенные интервалы (250 мс, затем 1000 мс в ожидании ввода). Каждый `tasks/*` запрос содержит идентификатор задачи в `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Практика: джиттер только увеличивает время ожидания и не превышает 10%. Если интервал не предложен, задержка удваивается до 30 секунд. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Неверный или отсутствующий `Mcp-Name` возвращает HTTP 400 и `-32020`. Верный возвращает задачу. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` отвечает на `approval-1`, и задача возобновляется и завершается. Неизвестные и повторные ключи игнорируются. |
| `test_declined_input_completes_with_tool_error_not_failed` | Отклонённое подтверждение завершается состоянием `completed` с `isError: true`, а не `failed`. |
| `test_completed_task_carries_the_tool_result` | Завершённая задача содержит результат инструмента. У выполняющейся задачи результата пока нет. |
| `test_failed_task_carries_the_json_rpc_error` | Завершённая с ошибкой задача содержит `-32603` и сообщение о состоянии. `final_result` вызывает его. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | После подтверждения отмены задача всё ещё `working`. Она `cancelled` только после следующего шага. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Отмена завершённой задачи оставляет её в состоянии `completed`. Ожидающая ввода задача отменяется сразу. |
| `test_different_principal_is_denied_the_handle` | Другой клиент с правильным ID задачи получает от всех трёх методов работы с задачами ответ «Задача не найдена». Задача владельца по-прежнему завершается. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Неизвестные и просроченные ID задач возвращают `-32602`, а просроченная задача удаляется. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | В зафиксированной трассировке в каждом запросе отправлялась дата 2026-07-28. Пониженная версия или отсутствующий `Mcp-Name` обнаруживается. |
| `test_fresh_capture_matches_the_committed_trace` | Новая запись совпадает с зафиксированной трассировкой. |
| `test_documented_client_resumes_in_new_processes` | `client.py` запускается в реальных подпроцессах, выводит показанный ранее отчёт и удаляет свой каталог состояния. |

## Устранение неполадок

| Симптом | Причина и решение |
| --- | --- |
| `-32021` «Клиент не объявил обязательное расширение» | В запросе не объявлено `io.modelcontextprotocol/tasks`. Укажите `extensions=[TasksClientExtension()]` для `Client`. Объявление задаётся для каждого запроса, поэтому каждый запрос задачи должен включать его. |
| `-32602` «Не удалось получить задачу: задача не найдена» | ID неверен, задача принадлежит другому клиенту или сервер был запущен с другим файлом `--db` файла. |
| `-32602` «Не удалось получить задачу: срок действия задачи истёк» | Истёк 15-минутный TTL задачи. Создайте новую задачу. |
| HTTP 400 с `-32020` | `Mcp-Name` не соответствует `params.taskId`Отправляйте модели запросов задач из `client.py`, которые устанавливают заголовок за вас. |
| `UnexpectedClaimedResult` | Вы вызвали `session.call_tool` для результата задачи без `allow_claimed=True`. Используйте `Client.call_tool`, либо передайте `allow_claimed=True` и обрабатывайте дескриптор самостоятельно. |
| `test_fresh_capture_matches_the_committed_trace` сбой после обновления SDK | Трассировка записывает имя и версию клиента SDK. Перегенерируйте её с помощью `python -W error wire_trace.py` и проверьте различия. |

## Что заменяет это расширение

В спецификации от 2025-11-25 была экспериментальная
[утилита задач](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
в основном протоколе. В запросе использовался параметр `task` запроса, блокирующий
`tasks/result` метод и `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) перенёс
задачи в это расширение и изменил подход:

- Сервер решает для каждого запроса, возвращать ли задачу. Клиент лишь
  объявляет, что умеет её обрабатывать.
- `tasks/get` возвращает итоговый результат прямо в ответе, поэтому `tasks/result`.
- Нет `tasks/list`, поэтому один клиент не может обнаружить
  задачи другого клиента.
- Для входных данных во время выполнения используются `inputRequests` и `tasks/update`, те же структуры
  что и для запросов с несколькими обменами.

Это расширение несовместимо на уровне протокола с экспериментальной версией. Не
копируйте старые `tasks/result` или `tasks/list` примеры в текущую
реализацию. Сервер этой лабораторной работы отвечает на оба метода ошибкой `-32601` Метод
не найден.

Эта лабораторная работа — практическое продолжение абзаца о задачах в разделе
[расширенные возможности протокола](../mcp-protocol-features/README.md#logging-and-extensions),
, где намеренно не рассказывается о Tasks. Другие расширения Beta описаны в разделе
[расширения Beta](../mcp-beta-extensions/README.md).

## Ограничения

Эти части не проверялись. Считайте их **НЕ ПРОВЕРЕНО**.

- Другие языки. Здесь описано только решение на Python.
- Настоящие OAuth, TLS и сетевые прослушиватели. В HTTP-тестах используется транспорт ASGI в памяти
  и фиксированные демонстрационные токены.
- `notifications/tasks` через `subscriptions/listen`. Сервер **МОЖЕТ** отправлять
  состояние задачи таким способом, но в этой лабораторной работе используется только опрос.
- Ограничение частоты запросов на стороне сервера для клиентов, которые опрашивают чаще, чем
  `pollIntervalMs`.
- Маршрутизация по `Mcp-Name` между несколькими экземплярами сервера.
- Ответы `-32601` для `tasks/result` и `tasks/list` проверялись
  вручную одним запросом, а не тестом.

## Источники

- [обзор расширения Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  и [обзор расширений](https://modelcontextprotocol.io/extensions/overview),
  , в котором указан этап Beta. Этапы определены в
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Спецификация Tasks и схема, закреплённые на коммите `modelcontextprotocol/ext-tasks`
  коммит `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  и
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: расширение Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  и [SEP-2133: расширения](https://modelcontextprotocol.io/seps/2133-extensions).
- Страницы Core от 2026-07-28:
  [согласование расширений](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [коды ошибок](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  и [проверка сервера Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (установленного wheel-пакета): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` обработку),
  `mcp/server/request_state.py` (`authenticated_principal`), а также
  `mcp_types/_types.py` (типы задач, существовавшие только в версии от 2025-11-25).

Вернуться к [учебному маршруту по модулям](../README.md#lessons-and-sample-projects).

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