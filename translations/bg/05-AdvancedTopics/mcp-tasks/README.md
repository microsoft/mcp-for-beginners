# Разширение Tasks: връщане на задача, а не promise

Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Някои извиквания на инструменти отнемат повече време, отколкото клиентът трябва да чака. С разширението Tasks
сървърът може да отговори с `tools/call` идентификатор на задача вместо с
резултат. Клиентът запазва този идентификатор, прекъсва връзката и прави нова заявка по-късно.
Може да го направи дори след рестартиране.

Представете си задачата като номерче от гардероб. Оставяте палтото си и получавате
номерче, вместо да чакате на гишето. Можете да си тръгнете, да се върнете само с
номерчето и да попитате дали палтото ви е готово. Номерчето обаче не доказва, че
палтото е ваше, затова служителят все пак проверява самоличността ви.

> [!IMPORTANT]
> Tasks е официално **разширение**, и не е част от основния протокол. Страницата за
> [общ преглед на разширенията](https://modelcontextprotocol.io/extensions/overview)
> го посочва като **бета**, по пътя към Core (проверено на 2026-12-04; страницата
> не посочва дата за този етап). Клиентите и сървърите го използват само след като
> се договорят за него. Python SDK 2.3.0 няма вградена реализация на Tasks.
> В него има само по-старите експериментални типове задачи от 2025-11-25. В тази лабораторна работа
> реализираме самостоятелно протокола за обмен на данни на разширението, като използваме разширенията на SDK
> за куки: `Extension` и `MethodBinding` на сървъра, както и `ClientExtension`
> и `ResultClaim` на клиента.

## Цели на обучението

- Включвайте `io.modelcontextprotocol/tasks` за всяка заявка и покажете, че
  сървърът никога не използва Tasks за клиент, който не го е включил.
- Обработвайте двата вида резултати от един инструмент: незабавен `CallToolResult` и
  с `CreateTaskResult` задача `resultType: "task"`.
- Запазете идентификатор на задача, рестартирайте клиента и сървъра и проверявайте същия
  идентификатор до приключване с `tasks/get`.
- Спазвайте предложеното от сървъра `pollIntervalMs`и използвайте отстъп с нарастваща пауза
  и случайно отклонение, когато сървърът не предлага интервал.
- Отговорете на заявка за входни данни по време на изпълнението на задача чрез `tasks/update`.
- Прочитайте крайните резултати и грешки и третирайте `tasks/cancel` като заявка
  а не като гаранция.
- Отказвайте достъп до идентификатор на задача на друг извикващ.
- Прилагайте общите правила за договаряне на разширения от SEP-2133 към всяко
  разширение, не само към Tasks.

## Предварителни изисквания

Преминете през уроците за [безсъстоянийни заявки](../../03-GettingStarted/17-stateless-core/README.md),
[заявки с няколко цикъла обмен](../../03-GettingStarted/18-multi-round-trip/README.md),
и [разширени възможности на протокола](../mcp-protocol-features/README.md). Урокът за
заявки с няколко цикъла обмен обяснява `inputRequests` и `inputResponses`, които
Tasks използва повторно.

| Език | Среда за изпълнение | Заключена версия на SDK | Инструкции |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решение на Python](solution/python/README.md) |

Не са необходими облачни ресурси или идентификационни данни за модели. Демонстрацията използва
транспорта stdio. Тестовете също изпълняват сървъра през Streamable HTTP, в
паметта, с двама демонстрационни извикващи. Отделете около 60–75 минути.

## Кога да използвате задача

Няколко възможности на MCP са свързани с „това ще отнеме известно време“. Те отговарят на различни
въпроси.

| Механизъм | На какъв въпрос отговаря | Колко дълго трае |
| --- | --- | --- |
| Известия за напредъка | „Как върви тази заявка?“ | Само докато потокът с отговора на заявката е отворен. Вижте [разширени възможности на протокола](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Абонаменти | „Кажете ми, когато каталогът се промени.“ | Само докато е отворен `subscriptions/listen` поток. Вижте [абонаменти](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | „Ще попитам отново по-късно.“ | Сървърът пази състоянието на задачата, така че тя оцелява при прекъсване на връзката, докато не изтече TTL. |
| Ключ за идемпотентност или ключ на операция | „Извършихте ли го вече?“ | Докато приложението ви го съхранява. Това е избор при проектирането на приложението, а не възможност на MCP. |

Ключът за идемпотентност не позволява повторено извикване да повтаря страничен ефект. Идентификатор на задача
който инструмент връща като текст, е просто съдържание в обикновен резултат. И в двата
случая общ клиент на MCP не може да проверява резултата чрез периодични заявки, а сървърът никога не
връща `resultType: "task"`. При Tasks самият протокол определя
идентификатора, метода за проверка, обмена на входни данни и крайните състояния, така че
всеки клиент, който поддържа разширението, може да проследи задачата.

## Договаряне на разширение

Правилата за разширенията са едни и същи независимо кое от тях използвате. Страницата за
[управление на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
гласи:

- Идентификаторите на разширения **ТРЯБВА** да спазват правилата за именуване на `_meta` ключове, с
  задължителен префикс. Идентификатор като `tasks` сам по себе си не е валиден.
- Ако едната страна поддържа разширение, а другата не, поддържащата го
  страна **ТРЯБВА** или да се върне към поведението на основния протокол, или да отхвърли
  заявката с подходяща грешка.
- Разширенията **СЛЕДВА** да документират очакваното си резервно поведение.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) добавя, че
префиксът на доставчика **СЛЕДВА** да бъде обърнато име на домейн, например
`io.modelcontextprotocol` или `com.example`. Официалните разширения използват
`io.modelcontextprotocol` префикса.

Във версията от 2026-07-28 няма ръкостискане, затова договарянето става при всяка заявка.
Клиентът декларира разширението в полето на заявката `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Сървърът обявява същия идентификатор в `capabilities.extensions` в
резултата си `server/discover` . Стойността `{}` означава „поддържа се, без настройки“.

В тази лабораторна работа резервното поведение е описано така:

| Клиентът не декларира Tasks и извиква... | Сървърът... | Причина |
| --- | --- | --- |
| `generate_report` | Изпълнява отчета синхронно и връща обикновен завършен резултат. | Връщането към основното поведение е възможно, така че сървърът работи и в ограничен режим. |
| `generate_report` с `require_approval: true` | Връща грешка `-32021` с `data.requiredCapabilities.extensions`. | За одобрение по време на изпълнението е необходима задача, затова сървърът трябва да отхвърли заявката. |
| `tasks/get`, `tasks/update`или `tasks/cancel` | Връща грешка `-32021`. | Спецификацията на Tasks изисква това за клиенти, които не са декларирали разширението. |

SDK също налага правилото за префикса. Дефинирането на `Extension` подклас с
идентификатор без префикс предизвиква `TypeError` веднага щом Python прочете
класа.

## Как работи задачата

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

Задачата винаги е в едно от пет състояния.

| Състояние | Крайно | Какво `tasks/get` съдържа |
| --- | --- | --- |
| `working` | Не | `pollIntervalMs` когато сървърът го предложи |
| `input_required` | Не | `inputRequests`, съдържаща всички неизпълнени заявки |
| `completed` | Да | `result`, резултата от първоначалната заявка, дори когато тя има `isError: true` |
| `failed` | Да | `error`, грешката на JSON-RPC, с която задачата е приключила |
| `cancelled` | Да | Нищо допълнително |

## Изпълнение на лабораторната работа

Настройте [решението на Python](solution/python/README.md), след което изпълнете тази команда от
`solution/python`:

```powershell
python -W error client.py
```

Клиентът стартира три отделни сървърни процеса през stdio. И трите използват
един и същ файл SQLite. Ще видите приблизително такъв изход:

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

| Изход | Какво показва |
| --- | --- |
| `protocolVersion` | Клиентът и сървърът използваха 2026-07-28. |
| `withoutExtension` | Без включване на разширението същият инструмент върна обикновен резултат. Задача не беше създадена. |
| `approvalWithoutExtension` | Извикване, което не може да приключи без задача, беше отхвърлено с `-32021`. |
| `handle` | След включването на разширението сървърът върна идентификатор на задача. Клиентът го запази и прекъсна връзката. |
| `input requested` | Нов клиент, свързан с нов сървърен процес, провери запазения идентификатор и установи, че задачата изисква одобрение. |
| `resumed` | След одобрението задачата приключи със същия текст на отчета. |

### Преглед на обмена по протокола

Изпълнението през Streamable HTTP е записано в
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Там са показани осем обмена: `server/discover`, `tools/call` който връща
задача, четири `tasks/get` проверки, едно `tasks/update`и крайното `tasks/get`.
Всяка заявка съдържа `io.modelcontextprotocol/protocolVersion: 2026-07-28`
в `_meta`. Идентификаторите на задачите са заменени с `<taskId>`. Ето проверката, при която се установява, че
задачата чака входни данни:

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

В този откъс са пропуснати някои полета, като `createdAt`, `ttlMs`,
на запитването за въвеждане `requestedSchema`и `_meta`на сървъра. Обърнете внимание, че
`tasks/get` резултатът използва `resultType: "complete"`. Само `CreateTaskResult`
от `tools/call` използва `"task"`.

За да проверите записания обмен, изпълнете `python -W error wire_trace.py --check`
от `solution/python`.

## Запознаване с правилата

Тези правила произлизат от
[спецификацията на Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
освен ако в таблицата не е посочено друго. Ключовите думи точно съвпадат с тези в спецификацията.

| Правило | Ключова дума | Къде се вижда в лабораторната работа | Източник |
| --- | --- | --- | --- |
| Сървърът връща `CreateTaskResult` клиент, който не е включил разширението в тази заявка | **НЕ ТРЯБВА** | `intercept_tool_call` първо проверява декларираните в заявката разширения. | [Договаряне на възможностите][spec-negotiation] |
| Сървърът връща `CreateTaskResult` по собствена преценка, за всяка заявка | **МОЖЕ** | `word_count` винаги отговаря незабавно. `generate_report` връща задача. | [Договаряне на възможностите][spec-negotiation] |
| Клиент, декларирал разширението, е готов да обработи както `CallToolResult` така и `CreateTaskResult` | **ТРЯБВА** | `TasksClientExtension` твърди `resultType: "task"`. | [Договаряне на възможностите][spec-negotiation] |
| Сървър, който не може да обслужи клиент без декларирано разширение без задача, връща `-32021` и посочва разширението | **ТРЯБВА** | `require_approval` без включено разширение | [Договаряне на възможностите][spec-negotiation] |
| `resultType` е `"task"` в `CreateTaskResult` и никога в друг резултат | **ТРЯБВА**, **НЕ ТРЯБВА** | Идентификаторите използват `"task"`. `tasks/*` резултатите използват `"complete"`. | [Полиморфни резултати][spec-polymorphic] |
| Сървърът връща `CreateTaskResult` само след като задачата е създадена надеждно | **НЕ ТРЯБВА** | Операцията за добавяне в SQLite се потвърждава преди връщането на идентификатора. | [Създаване на задача][spec-creation] |
| Клиентите спазват `pollIntervalMs`, който може да се промени по време на задача | **СЛЕДВА**, **МОЖЕ** | `TaskClient.wait` използва най-новия интервал: 250 мс по време на работа, 1000 мс при изчакване на входни данни. | [Проверка на задачата][spec-polling] |
| Клиентите запазват идентификаторите на задачите, за да може проверката да продължи след рестартиране | **СЛЕДВА** | `save_handle` и `load_handle` | [Проверка на задачата][spec-polling] |
| За `input_required`, `inputRequests` съдържа всички неизпълнени заявки | **ТРЯБВА** | `tasks/get` връща `approval-1` докато не се отговори. | [Проверка на задачата][spec-polling] |
| Клиентите третират всеки запис `inputRequests` като еквивалентната самостоятелна заявка | **ТРЯБВА** | Политиката за отговор по подразбиране `decline_all`, отказва всичко, което човек не е прегледал. | [Заявки за актуализация на задача][spec-update] |
| Всеки `inputRequests` ключ е уникален през целия жизнен цикъл на задачата | **ТРЯБВА** | `approval-1` се издава веднъж. Клиентът отговаря на всеки ключ само веднъж. | [Заявки за актуализация на задача][spec-update] |
| Сървърът потвърждава `tasks/update` с празен резултат и игнорира ключове, които не са чакащи | **ТРЯБВА**, **СЛЕДВА** | Непознатите и повторените ключове се потвърждават, но нямат ефект. | [Заявки за актуализация на задачата][spec-update] |
| Отмяната използва `tasks/cancel`а не `notifications/cancelled` | **НЕ ТРЯБВА** | `TaskClient.cancel` | [Отмяна на задача][spec-cancel] |
| След потвърждение на отмяната статусът може да остане `working` и може да завърши в състояние, различно от `cancelled` | **МОЖЕ** | Работещата задача спира при следващата си стъпка. Завършената задача остава `completed`. | [Отмяна на задача][spec-cancel] |
| `failed` никога не се използва за резултат от инструмент с `isError: true`. Неуспешната задача включва `error`, и следва да включва `statusMessage` | **НЕ ТРЯБВА**, **ТРЯБВА**, **СЛЕДВА** | Отказаното одобрение е `completed` със `isError`. Грешка в renderer-а е `failed` със `-32603`. | [Грешки при изпълнение на задачата][spec-exec-errors] |
| При Streamable HTTP клиентът задава `Mcp-Name` на `params.taskId` за `tasks/get`, `tasks/update`, а `tasks/cancel` | **ТРЯБВА** | Моделите на заявките задават `name_param = "taskId"`, така че SDK попълва заглавката. | [Заглавки за маршрутизиране][spec-routing] |
| Невалиден или неизвестен `taskId` връща `-32602` | **ТРЯБВА** за `tasks/get`, **СЛЕДВА** за актуализация и отмяна | И трите метода връщат `-32602` „Неуспешно извличане на задача: Задачата не е намерена“. | [Грешки на протокола][spec-protocol-errors] |
| Клиент, който не е декларирал разширението и изпраща `tasks/get`, `tasks/update`, или `tasks/cancel` получава `-32021` | **ТРЯБВА** | `_load` извиква метода на SDK `require_client_extension`. | [Грешки на протокола][spec-protocol-errors] |
| Идентификаторите на задачите имат достатъчно ентропия, така че трета страна да не може да ги отгатне | **ТРЯБВА** | `secrets.token_urlsafe(32)` | [Съображения за сигурността][spec-security] |
| Сървърът удостоверява самоличността и оторизира всяка заявка за задача | **ТРЯБВА** | Всяка задача се съхранява заедно със собственика си и се зарежда само за него. | [Съображения за сигурността][spec-security] |
| След изтичане на TTL сървърът може да маркира задача като `failed` и да я изтрие | **МОЖЕ** | Лабораторният пример изтрива изтекла задача и връща `-32602` „Задачата е изтекла“. | [Анкетиране на задачата][spec-polling] |
| При HTTP сървърът отхвърля `Mcp-Name` заглавка, която не съвпада с тялото, с HTTP 400 и `-32020` | **ТРЯБВА** (основно) | `check_routing_header` | [Проверка на Streamable HTTP сървъра](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Практически решения в тази лабораторна работа

Тези решения не са изисквания на спецификацията. Това са инженерни практики, които
правят лабораторната работа по-безопасна или по-лесна за следване.

- **Една и съща грешка за задача на друг потребител.** Спецификацията изисква
  проверка за оторизация при всяка заявка за задача, но не определя грешка за
  неправилен потребител. Лабораторният пример връща същата грешка `-32602` „Задачата не е намерена“, както и
  за липсваща задача, така че потребителят не може да разбере дали задача на някой друг
  съществува.
- **Изчакване с jitter.** Когато сървърът предлага интервал, клиентът
  изчаква толкова време плюс до 10% произволен jitter, което разпределя натоварването между много
  клиенти. Ако предложение няма, интервалът се увеличава от 1 секунда до най-много 30
  секунди.
- **`Mcp-Name` проверка за `tasks/*`.** В основната таблица със заглавки са посочени
  `Mcp-Name` само за `tools/call`, `resources/read`, и `prompts/get`, а
  SDK проверява само тези методи. Тъй като спецификацията за Tasks изисква клиентите да
  изпращат `Mcp-Name` за маршрутизиране, лабораторният пример прилага правилото за проверка на сървъра от основната спецификация
  и към `tasks/*` също, така че маршрутизаторът и сървърът никога да не се разминават относно
  това коя задача е посочена в заявката.
- **Работник с отложено изпълнение.** Симулираният отчет напредва с по една стъпка всеки път, когато
  задачата се зарежда, според часовника. Така тестовете остават детерминистични.
  Реалният сървър изпълнява работата във фонов режим или в опашка.
- **Съхранение в SQLite.** SQLite е достатъчен, за да се покаже, че задачата се запазва след
  рестартиране. При внедряване с няколко екземпляра на сървъра е необходимо споделено хранилище
  или маршрутизиране по `Mcp-Name` към екземпляра, в който се намира задачата.
- **Локален principal при stdio.** При stdio няма удостоверяване, затова всяка
  stdio задача принадлежи на локалния потребител. При HTTP задачите принадлежат на
  удостоверения потребител.
- **Фиксирани демонстрационни токени.** HTTP тестовете приемат `alice-token` и
  `bob-token`. Реалният сървър проверява токените, издадени от сървър за
  оторизация.

> [!WARNING]
> Идентификаторът на задачата не доказва, че потребителят има право да я вижда. Спецификацията
> позволява на сървъра да третира идентификаторите на задачите като bearer токени за собственото си съхранено състояние, но
> все пак изисква проверка за удостоверяване и оторизация при всяка заявка за задача.
> Обвържете всяка задача с потребителя, който я е създал.

## Разбиране на сървъра

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) дефинира един клас разширение.
`intercept_tool_call` се изпълнява преди обичайната обработка на инструменти от SDK, така че може да
избере формата на резултата:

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

`methods()` регистрира `tasks/get`, `tasks/update`, а `tasks/cancel` като
`MethodBinding` обекти, които SDK обслужва само при версия на протокола
2026-07-28. Всеки метод за задача зарежда задачата по един и същ начин, в следния ред:

1. Проверява дали `Mcp-Name` съвпада с `params.taskId` при HTTP.
2. Проверява дали тази заявка е декларирала разширението.
3. Зарежда задачата само за потребителя, който я притежава.
4. Изтрива задачата и връща грешка, ако срокът ѝ на съхранение е изтекъл.
5. Придвижва симулираната работа до текущия момент.

`tasks/cancel` само записва намерението. Работещата задача спира при следващата
граница между стъпките. Задача, която чака входни данни, няма текуща работа, затова се
отменя веднага. Вече приключилата задача запазва крайното си състояние.

Лабораторният пример не реализира `tasks/result` или `tasks/list`. Те принадлежат към
по-стария експериментален Tasks API и не съществуват в разширението.

## Разбиране на клиента

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) предоставя два начина за използване на задача.

- **Прозрачният режим.** `TasksClientExtension` декларира разширението и маркира
  резултатите с `resultType: "task"`. `Client.call_tool` след което сам анкетира задачата
  вместо вас и връща крайния `CallToolResult`, така че кодът ви изглежда по същия начин
  като извикване, което не е използвало задача.
- **Явният режим.** `session.call_tool(..., allow_claimed=True)` връща необработения
  обект-дръжка. Запазете го и по-късно подайте на `TaskClient.wait`, който анкетира, отговаря
  на всяка заявка за входни данни веднъж и връща крайното състояние.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` преобразува крайна задача в това, което `tools/call` би
върнало. То предизвиква `MCPError` при `failed` и `TaskCancelledError` при
`cancelled`.

> [!NOTE]
> Демонстрационният пример автоматично одобрява заявката за входни данни, за да може да се изпълни без
> вас. В реален host покажете заявката за elicitation на човек, както бихте направили със
> директна `elicitation/create` заявка. Задачата не е канал с по-високо ниво на доверие.

## Проверка на поведението

От [`solution/python`](solution/python/README.md), изпълнете 21 теста в
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Повечето тестове проверяват и отрицателен случай, така че се провалят по правилната причина, ако
поведението се наруши.

| Тест | Какво доказва |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Без opt-in извикването връща пълен резултат, а хранилището със задачи остава празно. Същото извикване с opt-in създава една задача. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, а `tasks/cancel` от клиент, който не е декларирал разширението, връщат `-32021` и посочват разширението. Отхвърлената отмяна няма ефект. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Извикване, което не може да се изпълни без задача, се отхвърля и не се създава задача. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` обявява разширението при версия 2026-07-28. Идентификатор без префикс се отхвърля. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Клиент с opt-in получава незабавен резултат от `word_count` и задача от `generate_report`. Невалидните аргументи връщат грешка на инструмент, а не задача. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` връща крайния резултат на задача. |
| `test_task_survives_client_and_server_restart` | Нов сървър и нов клиент, използващи един и същ SQLite файл, възобновяват запазената дръжка и довеждат задачата до завършване. Запазената дръжка не съдържа информация за собственика. Празното хранилище връща „Задачата не е намерена“. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | При изключен jitter и фалшив часовник клиентът изчаква точно предложените интервали (250 ms, а след това 1000 ms, докато чака входни данни). Всяка `tasks/*` заявка включва идентификатора на задачата в `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Практика: jitter само удължава изчакването и остава под 10%. Без предложение забавянето се удвоява до 30 секунди. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Невалидна или липсваща `Mcp-Name` връща HTTP 400 и `-32020`. Правилната заглавка връща задачата. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` отговаря на `approval-1`, след което задачата се възобновява и завършва. Непознатите и повторените ключове се игнорират. |
| `test_declined_input_completes_with_tool_error_not_failed` | Отказаното одобрение завършва със състояние `completed` и със `isError: true`, а не `failed`. |
| `test_completed_task_carries_the_tool_result` | Завършената задача съдържа резултата от инструмента. Работещата задача все още няма резултат. |
| `test_failed_task_carries_the_json_rpc_error` | Неуспешната задача съдържа `-32603` и съобщение за състоянието. `final_result` го предизвиква. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | След потвърждението на отмяната задачата все още е `working`. Тя се `cancelled` само след следващата си стъпка. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Отмяната на завършена задача я оставя в състояние `completed`. Задача, която чака входни данни, се отменя веднага. |
| `test_different_principal_is_denied_the_handle` | При всички три метода друг потребител с правилния идентификатор на задачата получава „Задачата не е намерена“. Задачата на собственика все пак завършва. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Непознатите и изтеклите идентификатори на задачи връщат `-32602`, а изтеклата задача се изтрива. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Във всяка заявка от записаната следа е изпратена версия 2026-07-28. Понижена версия или липсващ `Mcp-Name` се открива. |
| `test_fresh_capture_matches_the_committed_trace` | Ново заснемане съвпада със записаната следа. |
| `test_documented_client_resumes_in_new_processes` | `client.py` се изпълнява в реални подпроцеси, отпечатва показания по-горе отчет и премахва директорията си със състоянието. |

## Отстраняване на неизправности

| Симптом | Причина и решение |
| --- | --- |
| `-32021` „Клиентът не е декларирал задължителното разширение“ | Заявката не е декларирала `io.modelcontextprotocol/tasks`. Подайте `extensions=[TasksClientExtension()]` към `Client`. Декларацията е за всяка заявка поотделно, затова всяка заявка за задача трябва да я включва. |
| `-32602` „Неуспешно извличане на задача: Задачата не е намерена“ | Идентификаторът е грешен, задачата принадлежи на друг потребител или сървърът е стартиран с друг `--db` файл. |
| `-32602` „Неуспешно извличане на задача: Задачата е изтекла“ | Изтекъл е 15-минутният TTL на задачата. Стартирайте нова задача. |
| HTTP 400 с `-32020` | `Mcp-Name` не съвпада с `params.taskId`. Изпращайте моделите на заявките за задачи от `client.py`, които задават заглавката вместо вас. |
| `UnexpectedClaimedResult` | Извикали сте `session.call_tool` върху резултат от задача без `allow_claimed=True`. Използвайте `Client.call_tool`, или подайте `allow_claimed=True` и обработете дръжката сами. |
| `test_fresh_capture_matches_the_committed_trace` се проваля след надстройка на SDK | Проследяването записва името и версията на клиента в SDK. Генерирайте го отново с `python -W error wire_trace.py` и прегледайте разликите. |

## Какво заменя това

Спецификацията от 2025-11-25 имаше експериментална
[помощна програма за задачи](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
в основния протокол. Тя използваше `task` параметър в заявката, блокиращ
`tasks/result` метод и `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) премести
задачите в това разширение и промени дизайна:

- Сървърът решава за всяка заявка дали да върне задача. Клиентът само
  декларира, че може да я обработи.
- `tasks/get` връща крайния резултат директно, така че няма `tasks/result`.
- Няма `tasks/list`, така че един извикващ не може да открие чужди
  задачи.
- Входът по време на изпълнение използва `inputRequests` и `tasks/update`, същите форми
  като заявките с множество обмени.

Разширението не е съвместимо на ниво протокол с експерименталната версия. Не
копирайте по-стари `tasks/result` или `tasks/list` примери в текуща
реализация. Сървърът в тази лабораторна работа отговаря на двата метода с `-32601` Method
not found.

Тази лабораторна работа е практическото продължение на абзаца за Tasks в
[разширени функции на протокола](../mcp-protocol-features/README.md#logging-and-extensions),
в който умишлено не се обявява поддръжка на Tasks. За други бета-разширения вижте
[Бета-разширения](../mcp-beta-extensions/README.md).

## Ограничения

Тези части не бяха тествани. Считайте ги за **НЕПОТВЪРДЕНИ**.

- Други езици. Тук е документирано само решението на Python.
- Реални OAuth, TLS и мрежови слушатели. HTTP тестовете използват in-memory
  ASGI транспорт и фиксирани демонстрационни токени.
- `notifications/tasks` чрез `subscriptions/listen`. Сървър **MAY** изпраща
  статуса на задачата по този начин, но тази лабораторна работа използва само polling.
- Ограничаване на честотата от страна на сървъра за клиенти, които извършват polling по-често от
  `pollIntervalMs`.
- Маршрутизиране по `Mcp-Name` между няколко сървърни инстанции.
- Отговорите `-32601` за `tasks/result` и `tasks/list` бяха проверени
  с ръчна заявка, а не чрез тест.

## Произход на източниците

- [Преглед на разширението Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  и [преглед на разширенията](https://modelcontextprotocol.io/extensions/overview),
  който посочва етапа Beta. Етапите са дефинирани в
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Спецификацията и схемата на Tasks, фиксирани към `modelcontextprotocol/ext-tasks`
  комит `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  и
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: разширение Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  и [SEP-2133: разширения](https://modelcontextprotocol.io/seps/2133-extensions).
- Страници на Core от 2026-07-28:
  [договаряне на разширения](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [кодове за грешки](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  и [валидиране на Streamable HTTP сървър](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (инсталирания wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` обработката),
  `mcp/server/request_state.py` (`authenticated_principal`), и
  `mcp_types/_types.py` (типовете задачи само за версията от 2025-11-25).

Върнете се към [пътя за изучаване на модула](../README.md#lessons-and-sample-projects).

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
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->