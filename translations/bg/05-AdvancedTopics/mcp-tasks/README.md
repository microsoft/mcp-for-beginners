# Разширение Tasks: връщане на задача, а не на обещание

Този урок е съобразен със [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Някои извиквания на инструменти отнемат повече време, отколкото клиентът може да чака. С
разширението може сървърът да отговори с `tools/call` манипулатор на задача вместо с
резултат. Клиентът запазва манипулатора, прекъсва връзката и отправя нова заявка по-късно.
Може да го направи дори след рестартиране.

Представете си задачата като номерче от гардероб. Оставяте палтото си и получавате
номерче, вместо да чакате на гишето. Можете да си тръгнете, да се върнете само с
номерчето и да попитате дали палтото ви е готово. Номерчето обаче не доказва, че
палтото е ваше, затова служителят все пак проверява самоличността ви.

> [!IMPORTANT]
> Tasks е официално **разширение**, а не част от основния протокол. Страницата за
> [общ преглед на разширенията](https://modelcontextprotocol.io/extensions/overview)
> го посочва като **бета**, по пътя към основния протокол (проверено на 2026-12-04; страницата
> не посочва дата за този етап). Клиентите и сървърите го използват само след
> като се договорят за него. Python SDK 2.3.0 няма вградена имплементация на Tasks.
> Единствените му типове задачи са по-старите експериментални от 2025-11-25. В тази лабораторна работа
> се имплементира самият договор за обмен на данни на разширението, като се използват
> хуковете за разширения на SDK: `Extension` и `MethodBinding` от страна на сървъра, както и `ClientExtension`
> и `ResultClaim` от страна на клиента.

## Цели на обучението

- Включване на `io.modelcontextprotocol/tasks` за всяка заявка и показване, че
  сървърът никога не използва Tasks за клиент, който не се е включил.
- Обработване на двата формата на резултат от един инструмент: незабавен `CallToolResult` и
  както и `CreateTaskResult` с `resultType: "task"`.
- Запазване на манипулатор на задача, рестартиране на клиента и сървъра и извършване на запитвания със същия
  манипулатор до приключване чрез `tasks/get`.
- Спазване на препоръчителния от сървъра `pollIntervalMs`и използване на експоненциално отстъпване с произволно отклонение
  когато сървърът не предложи такъв интервал.
- Отговаряне на заявка за входни данни по време на изпълнение на задача чрез `tasks/update`.
- Прочитане на крайните резултати и грешки и третиране на `tasks/cancel` като заявка
  а не като гаранция.
- Отказване на достъп до манипулатор на задача на друг повикващ.
- Прилагане на общите правила за договаряне на разширения от SEP-2133 към всяко
  разширение, а не само към Tasks.

## Предварителни изисквания

Завършете [заявките без състояние](../../03-GettingStarted/17-stateless-core/README.md),
[заявките с няколко обмена](../../03-GettingStarted/18-multi-round-trip/README.md),
и [разширените функции на протокола](../mcp-protocol-features/README.md). Урокът за
заявките с няколко обмена обяснява `inputRequests` и `inputResponses`, които
се използват от Tasks.

| Език | Среда за изпълнение | Фиксирана версия на SDK | Инструкции |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решение на Python](solution/python/README.md) |

Не са необходими облачни ресурси или идентификационни данни за модели. Демонстрацията използва
транспорта stdio. Тестовете изпълняват сървъра и през Streamable HTTP, в
паметта, с двама демонстрационни повикващи. Отделете около 60 до 75 минути.

## Кога да използвате задача

Няколко функции на MCP са свързани с въпроса „това отнема време“. Те отговарят на различни
въпроси.

| Механизъм | На какъв въпрос отговаря | Колко дълго трае |
| --- | --- | --- |
| Известия за напредъка | „Как върви тази заявка?“ | Само докато потокът с отговора на заявката е отворен. Вижте [разширените функции на протокола](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Абонаменти | „Уведоми ме, когато каталогът се промени.“ | Само докато е отворен `subscriptions/listen` поток. Вижте [абонаментите](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | „Ще попитам отново по-късно.“ | Сървърът съхранява състоянието на задачата, така че то остава налично след прекъсване на връзката, докато изтече TTL. |
| Ключ за идемпотентност или ключ за операция | „Извършихте ли го вече?“ | Докато приложението ви го съхранява. Това е проектно решение на приложението, а не функция на MCP. |

Ключът за идемпотентност не позволява повторно изпратено извикване да повтори страничен ефект. Идентификаторът на задача,
който инструмент връща като текст, е просто съдържание в обикновен резултат. И в двата
случая общ клиент на MCP не може да провери резултата чрез запитване, а сървърът никога не
връща `resultType: "task"`. При Tasks самият протокол определя
манипулатора, метода за запитване, обмена на входни данни и крайните състояния, така че
всеки клиент, който поддържа разширението, може да следи задачата.

## Договаряне на разширение

Правилата за разширения са еднакви независимо от това кое от тях използвате. Страницата за
[управление на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
гласи:

- Идентификаторите на разширения **ТРЯБВА** да `_meta` спазват правилата за именуване на ключове, със
  задължителен префикс. Самостоятелен идентификатор като `tasks` не е валиден.
- Ако едната страна поддържа разширение, а другата не, поддържащата страна
  ТРЯБВА **или** да се върне към поведението на основния протокол, или да отхвърли
  заявката с подходяща грешка.
- Разширенията **СЛЕДВА** да документират очакваното си резервно поведение.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) добавя, че
префиксът на доставчика **СЛЕДВА** да е име на домейн в обратен ред, например
`io.modelcontextprotocol` или `com.example`. Официалните разширения използват
`io.modelcontextprotocol` префикса.

Във версията 2026-07-28 няма ръкостискане, затова договарянето се извършва при всяка заявка.
Клиентът обявява разширението в заявката си в `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Сървърът обявява същия идентификатор под `capabilities.extensions` в
своя `server/discover` резултат. Стойността `{}` означава „поддържа се, без настройки“.

В тази лабораторна работа резервното поведение е описано така:

| Клиентът не обявява Tasks и извиква... | Сървърът... | Причина |
| --- | --- | --- |
| `generate_report` | Изпълнява отчета синхронно и връща обикновен завършен резултат. | Връщането към основното поведение е възможно, така че сървърът се адаптира безпроблемно. |
| `generate_report` с `require_approval: true` | Връща грешка `-32021` с `data.requiredCapabilities.extensions`. | За одобрение по време на изпълнение е необходима задача, затова сървърът трябва да отхвърли заявката. |
| `tasks/get`, `tasks/update`или `tasks/cancel` | Връща грешка `-32021`. | Спецификацията на Tasks изисква това за клиенти, които не са обявили разширението. |

SDK също налага правилото за префикса. Дефинирането на подклас на `Extension` с
непрефиксиран идентификатор води до грешка `TypeError` веднага щом Python прочете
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

| Състояние | Крайно | Какво `tasks/get` включва |
| --- | --- | --- |
| `working` | Не | `pollIntervalMs` когато сървърът предложи такъв |
| `input_required` | Не | `inputRequests`, като съхранява всяка чакаща заявка |
| `completed` | Да | `result`, резултата от първоначалната заявка, дори когато тя има `isError: true` |
| `failed` | Да | `error`, грешката JSON-RPC, с която е приключила задачата |
| `cancelled` | Да | Нищо допълнително |

## Изпълнение на лабораторната работа

Настройте [решението на Python](solution/python/README.md), а след това изпълнете това от
`solution/python`:

```powershell
python -W error client.py
```

Клиентът стартира три отделни сървърни процеса през stdio. И трите използват
един и същ SQLite файл. Ще видите изход подобен на този:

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
| `withoutExtension` | Без включване в разширението същият инструмент върна обикновен резултат. Задача не беше създадена. |
| `approvalWithoutExtension` | Извикване, което не може да завърши без задача, беше отхвърлено с `-32021`. |
| `handle` | След включване в разширението сървърът върна манипулатор на задача. Клиентът го запази и прекъсна връзката. |
| `input requested` | Нов клиент, свързан с нов сървърен процес, провери запазения манипулатор и установи, че задачата чака одобрение. |
| `resumed` | След одобрението задачата завърши със същия текст на отчета. |

### Прочитане на проследяването на обмена

Изпълнението през Streamable HTTP е запазено в
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
То показва осем обмена: `server/discover`, `tools/call` който връща
задача, четири `tasks/get` запитвания, един `tasks/update`и окончателния `tasks/get`.
Всяка заявка съдържа `io.modelcontextprotocol/protocolVersion: 2026-07-28`
в `_meta`. Идентификаторите на задачите са заменени с `<taskId>`. Ето запитването, което установява, че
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

В този откъс са пропуснати някои полета, като например `createdAt`, `ttlMs`,
на заявката за въвеждане `requestedSchema`и `_meta`на сървъра. Забележете, че
`tasks/get` резултатът използва `resultType: "complete"`. Само `CreateTaskResult`
от `tools/call` използва `"task"`.

За да проверите записаното проследяване, изпълнете `python -W error wire_trace.py --check`
от `solution/python`.

## Запознаване с правилата

Тези правила произтичат от
[спецификацията Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
освен ако в таблицата не е посочено друго. Ключовите думи съвпадат точно с тези в спецификацията.

| Правило | Ключова дума | Къде ще го видите в лабораторната работа | Източник |
| --- | --- | --- | --- |
| Сървър връща `CreateTaskResult` на клиент, който не е включил разширението в тази заявка | **НЕ ТРЯБВА** | `intercept_tool_call` Първо се проверяват обявените в заявката разширения. | [Договаряне на възможностите][spec-negotiation] |
| Сървър връща `CreateTaskResult` по своя преценка за всяка заявка | **МОЖЕ** | `word_count` винаги отговаря незабавно. `generate_report` връща задача. | [Договаряне на възможностите][spec-negotiation] |
| Клиент, който обявява разширението, е готов да обработи както `CallToolResult` така и `CreateTaskResult` | **ТРЯБВА** | `TasksClientExtension` обявява `resultType: "task"`. | [Договаряне на възможностите][spec-negotiation] |
| Сървър, който не може да обслужи клиент без включено разширение, без задача, връща `-32021` и посочва разширението | **ТРЯБВА** | `require_approval` без включване | [Договаряне на възможностите][spec-negotiation] |
| `resultType` е `"task"` в `CreateTaskResult` и никога при друг резултат | **ТРЯБВА**, **НЕ ТРЯБВА** | Манипулаторите използват `"task"`. `tasks/*` резултатите използват `"complete"`. | [Полиморфни резултати][spec-polymorphic] |
| Сървър връща `CreateTaskResult` само след като задачата е създадена трайно | **НЕ ТРЯБВА** | Транзакцията за вмъкване в SQLite се потвърждава, преди да бъде върнат манипулаторът. | [Създаване на задача][spec-creation] |
| Клиентите спазват `pollIntervalMs`, който може да се промени по време на задача | **СЛЕДВА**, **МОЖЕ** | `TaskClient.wait` използва най-новия интервал: 250 ms по време на работа, 1000 ms при изчакване на входни данни. | [Запитване за състоянието на задача][spec-polling] |
| Клиентите съхраняват идентификаторите на задачите, за да може запитването да продължи след рестартиране | **СЛЕДВА** | `save_handle` и `load_handle` | [Запитване за състоянието на задача][spec-polling] |
| За `input_required`, `inputRequests` съдържа всяка чакаща заявка | **ТРЯБВА** | `tasks/get` връща `approval-1` докато не получи отговор. | [Запитване за състоянието на задача][spec-polling] |
| Клиентите третират всеки запис `inputRequests` като съответната самостоятелна заявка | **ТРЯБВА** | Политиката за отговор по подразбиране, `decline_all`, отказва всичко, което човек не е прегледал. | [Заявки за актуализация на задача][spec-update] |
| Всеки `inputRequests` ключ е уникален през целия срок на задачата | **ТРЯБВА** | `approval-1` се издава веднъж. Клиентът отговаря на всеки ключ само веднъж. | [Заявки за актуализация на задача][spec-update] |
| Сървърът потвърждава получаването на `tasks/update` с празен резултат и игнорира ключове, които не са чакащи | **ТРЯБВА**, **Е ПРЕПОРЪЧИТЕЛНО** | Непознатите и повторените ключове се потвърждават, но нямат ефект. | [Заявки за актуализиране на задача][spec-update] |
| При отмяна се използва `tasks/cancel`, никога `notifications/cancelled` | **НЕ ТРЯБВА** | `TaskClient.cancel` | [Отмяна на задача][spec-cancel] |
| След потвърждение на отмяната състоянието може да остане `working` и може да завърши в състояние, различно от `cancelled` | **МОЖЕ** | Изпълняващата се задача спира при следващата си стъпка. Завършената задача остава `completed`. | [Отмяна на задача][spec-cancel] |
| `failed` никога не се използва за резултат от инструмент с `isError: true`. Неуспешната задача включва `error`, а е препоръчително да включва `statusMessage` | **НЕ ТРЯБВА**, **ТРЯБВА**, **Е ПРЕПОРЪЧИТЕЛНО** | Отказаното одобрение е `completed` с `isError`. Грешка на визуализатора е `failed` с `-32603`. | [Грешки при изпълнение на задача][spec-exec-errors] |
| При Streamable HTTP клиентът задава `Mcp-Name` на `params.taskId` за `tasks/get`, `tasks/update`, а `tasks/cancel` | **ТРЯБВА** | Моделите на заявките задават `name_param = "taskId"`, затова SDK попълва заглавката. | [Заглавки за маршрутизиране][spec-routing] |
| Невалиден или непознат `taskId` връща `-32602` | **ТРЯБВА** за `tasks/get`, **Е ПРЕПОРЪЧИТЕЛНО** за актуализиране и отмяна | И трите метода връщат `-32602` „Неуспешно извличане на задача: Задачата не е намерена“. | [Грешки на протокола][spec-protocol-errors] |
| Клиент, който не е декларирал разширението, но изпраща `tasks/get`, `tasks/update`, или `tasks/cancel` получава `-32021` | **ТРЯБВА** | `_load` извиква SDK метода `require_client_extension`. | [Грешки на протокола][spec-protocol-errors] |
| ИД на задачите имат достатъчно ентропия, за да не могат трети страни да ги отгатнат | **ТРЯБВА** | `secrets.token_urlsafe(32)` | [Съображения за сигурността][spec-security] |
| Сървърът удостоверява и оторизира всяка заявка за задача | **ТРЯБВА** | Всяка задача се съхранява със собственика си и се зарежда само за този собственик. | [Съображения за сигурността][spec-security] |
| След изтичане на TTL сървърът може да маркира задача като `failed` и да я изтрие | **МОЖЕ** | Лабораторното упражнение изтрива изтекла задача и връща `-32602` „Задачата е изтекла“. | [Анкетиране на задача][spec-polling] |
| При HTTP сървърът отхвърля `Mcp-Name` заглавка, която не съвпада с тялото, с HTTP 400 и `-32020` | **ТРЯБВА** (основното) | `check_routing_header` | [Проверка на сървъра Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Практика в това лабораторно упражнение

Тези решения не са изисквания на спецификацията. Това са инженерни практики, които
правят лабораторното упражнение по-безопасно или по-лесно за следване.

- **Еднаква грешка за задача на друг потребител.** Спецификацията изисква
  проверка за оторизация при всяка заявка за задача, но не дефинира грешка за
  неправилен потребител. Лабораторното упражнение връща същата грешка `-32602` „Задачата не е намерена“, както
  при липсваща задача, така че потребителят не може да разбере дали задачата на някой друг
  съществува.
- **Забавяне с произволно отклонение.** Когато сървърът посочи интервал, клиентът
  изчаква толкова време плюс до 10% случайно отклонение, което разпределя натоварването от многото
  клиенти. Без посочен интервал забавянето нараства от 1 секунда до максимум 30
  секунди.
- **`Mcp-Name` проверка за `tasks/*`.** В таблицата със заглавки на основния протокол е посочено
  `Mcp-Name` само за `tools/call`, `resources/read`, и `prompts/get`, а
  SDK проверява само тези методи. Тъй като спецификацията Tasks изисква клиентите да
  изпращат `Mcp-Name` за маршрутизиране, лабораторното упражнение прилага правилото за проверка на сървъра от основния протокол
  и към `tasks/*` също, така че маршрутизаторът и сървърът никога да не се разминават относно
  за коя задача е заявката.
- **Мързелив работник.** Симулираният отчет напредва с една стъпка всеки път, когато
  задачата се зарежда, според часовника. Така тестовете остават детерминистични.
  Истинският сървър изпълнява работата във фонов режим или в опашка.
- **Съхранение в SQLite.** SQLite е достатъчен, за да се докаже, че задачата се запазва след
  рестартиране. Разгръщане с няколко сървърни екземпляра изисква споделено хранилище
  или маршрутизиране по `Mcp-Name` към екземпляра, в който се намира задачата.
- **Локален principal при stdio.** При stdio няма удостоверяване, затова всяка
  задача при stdio принадлежи на локалния потребител. При HTTP задачите принадлежат на
  удостоверения потребител.
- **Фиксирани демонстрационни токени.** HTTP тестовете приемат `alice-token` и
  `bob-token`. Истинският сървър проверява токени, издадени от сървър за
  оторизация.

> [!WARNING]
> ИД на задачата не доказва, че на потребителя е разрешено да вижда задачата. Спецификацията
> позволява на сървъра да третира ИД на задачите като токени за достъп до състоянието, което съхранява, но
> все пак изисква проверка за удостоверяване и оторизация при всяка заявка за
> задача. Обвържете всяка задача с потребителя, който я е създал.

## Разберете сървъра

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) дефинира един клас разширения.
`intercept_tool_call` се изпълнява преди стандартната обработка на инструменти от SDK, за да може да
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
2026-07-28. Всеки метод за задача зарежда задачата по един и същ начин, в този ред:

1. Проверете дали `Mcp-Name` съвпада с `params.taskId` при HTTP.
2. Проверете дали тази заявка е декларирала разширението.
3. Заредете задачата само за потребителя, който я притежава.
4. Изтрийте задачата и върнете грешка, ако TTL е изтекъл.
5. Продължете симулираната работа до текущия момент.

`tasks/cancel` само регистрира намерението. Изпълняваща се задача спира на границата на следващата
стъпка. Задача, която чака входни данни, няма текуща работа, затова се
отменя незабавно. Задача, която вече е приключила, запазва крайното си състояние.

Лабораторното упражнение не реализира `tasks/result` или `tasks/list`. Те принадлежат към
по-стария експериментален API за задачи и не съществуват в разширението.

## Разберете клиента

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ви дава два начина да използвате задача.

- **Прозрачният режим.** `TasksClientExtension` декларира разширението и заявява
  резултати с `resultType: "task"`. `Client.call_tool` след което анкетира задачата
  вместо вас и връща крайния `CallToolResult`, така че кодът ви изглежда по същия начин
  като извикване, което не е използвало задача.
- **Изричният режим.** `session.call_tool(..., allow_claimed=True)` връща суровия
  дескриптор. Запазете го и по-късно го подайте на `TaskClient.wait`, който анкетира, отговаря
  на всяка заявка за вход веднъж и връща крайното състояние.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` преобразува крайна задача в това, което `tools/call` би
върнало. То предизвиква `MCPError` за `failed` и `TaskCancelledError` за
`cancelled`.

> [!NOTE]
> Демонстрацията одобрява автоматично заявката за вход, за да може да се изпълни без
> вас. В истински хост покажете заявката за въвеждане на данни на човек, както бихте направили със
> директна `elicitation/create` заявка. Задачата не е канал с по-високо ниво на доверие.

## Проверете поведението

От [`solution/python`](solution/python/README.md), изпълнете 21-те теста в
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Повечето тестове проверяват и отрицателен случай, така че се провалят по правилната причина, ако
поведението се наруши.

| Тест | Какво доказва |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Без включване, извикването връща пълен резултат, а хранилището на задачите остава празно. Същото извикване с включване създава една задача. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, а `tasks/cancel` от клиент, който не е декларирал разширението, връщат `-32021` и посочват разширението. Отхвърлената отмяна няма ефект. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Извикване, което не може да се изпълни без задача, се отхвърля и задача не се създава. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` обявява разширението при 2026-07-28. Идентификатор без префикс се отхвърля. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Клиент, който се е включил, получава незабавен резултат от `word_count` и задача от `generate_report`. Невалидните аргументи връщат грешка на инструмента, а не задача. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` връща крайния резултат на задача. |
| `test_task_survives_client_and_server_restart` | Нов сървър и нов клиент, използващи един и същ SQLite файл, подновяват запазения дескриптор до завършване. Запазеният дескриптор не съдържа собственик. Празното хранилище връща „Задачата не е намерена“. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | При изключено произволно отклонение и фалшив часовник клиентът изчаква точно посочените интервали (250 ms, а след това 1000 ms, докато чака входни данни). Всяка `tasks/*` заявка носи ИД на задачата в `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Практика: произволното отклонение само удължава времето и остава под 10%. Без посочен интервал забавянето се удвоява до 30 секунди. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Грешна или липсваща `Mcp-Name` връща HTTP 400 и `-32020`. Правилната връща задачата. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` отговаря на `approval-1`, а задачата се подновява и завършва. Непознатите и повторените ключове се игнорират. |
| `test_declined_input_completes_with_tool_error_not_failed` | Отказаното одобрение завършва като `completed` със `isError: true`, а не като `failed`. |
| `test_completed_task_carries_the_tool_result` | Завършената задача съдържа резултата от инструмента. Изпълняващата се задача все още няма резултат. |
| `test_failed_task_carries_the_json_rpc_error` | Неуспешната задача съдържа `-32603` и съобщение за състоянието. `final_result` го предизвиква. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | След потвърждението за отмяна задачата продължава да е `working`. Тя е `cancelled` едва след следващата си стъпка. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Отмяната на завършена задача я оставя `completed`. Задача, която чака входни данни, се отменя незабавно. |
| `test_different_principal_is_denied_the_handle` | Друг потребител с правилния ИД на задачата получава „Задачата не е намерена“ и от трите метода за задачи. Задачата на собственика все пак завършва. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Непознатите и изтеклите ИД на задачи връщат `-32602`, а изтеклата задача се изтрива. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Във всеки от заявките в потвърденото проследяване е изпратена версия 2026-07-28. Понижена версия или липсващ `Mcp-Name` се откриват. |
| `test_fresh_capture_matches_the_committed_trace` | Ново заснемане съвпада с потвърденото проследяване. |
| `test_documented_client_resumes_in_new_processes` | `client.py` се изпълнява в истински подпроцеси, отпечатва показания по-рано отчет и премахва директорията със състоянието си. |

## Отстраняване на неизправности

| Симптом | Причина и решение |
| --- | --- |
| `-32021` „Клиентът не е декларирал задължителното разширение“ | Заявката не е декларирала `io.modelcontextprotocol/tasks`. Подайте `extensions=[TasksClientExtension()]` на `Client`. Декларацията е за всяка отделна заявка, затова всяка заявка за задача трябва да я включва. |
| `-32602` „Неуспешно извличане на задача: Задачата не е намерена“ | ИД е грешен, задачата принадлежи на друг потребител или сървърът е стартиран с друг `--db` файл. |
| `-32602` „Неуспешно извличане на задача: Задачата е изтекла“ | Изтекъл е 15-минутният TTL на задачата. Започнете нова задача. |
| HTTP 400, защото `-32020` | `Mcp-Name` не съвпада с `params.taskId`. Изпратете моделите на заявките за задачи от `client.py`, които задават заглавката вместо вас. |
| `UnexpectedClaimedResult` | Извикали сте `session.call_tool` върху резултат от задача без `allow_claimed=True`. Използвайте `Client.call_tool`, или подайте `allow_claimed=True` и обработете дескриптора сами. |
| `test_fresh_capture_matches_the_committed_trace` се проваля след надстройване на SDK | В трасето се записват името и версията на клиента в SDK. Генерирайте го отново с `python -W error wire_trace.py` и прегледайте разликите. |

## Какво заменя това

Спецификацията от 2025-11-25 включваше експериментална
[помощна програма за задачи](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
в основния протокол. Тя използваше `task` параметър в заявката, блокиращ
`tasks/result` метод и `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) премести
задачите в това разширение и промени дизайна:

- Сървърът решава за всяка заявка дали да върне задача. Клиентът само
  декларира, че може да обработва такава.
- `tasks/get` връща крайния резултат в отговор, така че не е необходима `tasks/result`.
- Не е необходима `tasks/list`, затова един извикващ не може да открие задачите на друг
  извикващ.
- Входните данни по време на изпълнение използват `inputRequests` и `tasks/update`, същите структури
  като заявките с множество обмени.

Разширението не е съвместимо на ниво протокол с експерименталната версия. Не
копирайте по-старите `tasks/result` или `tasks/list` примери в текуща
реализация. Сървърът в тази лабораторна работа отговаря и на двата метода с `-32601` Методът
не е намерен.

Тази лабораторна работа е практическо продължение на раздела за Tasks в
[разширени функции на протокола](../mcp-protocol-features/README.md#logging-and-extensions),
който умишлено не представя Tasks. За други Beta разширения вижте
[Beta разширения](../mcp-beta-extensions/README.md).

## Ограничения

Тези части не бяха тествани. Приемайте ги за **НЕПРОВЕРЕНИ**.

- Други езици. Тук е документирано само решението на Python.
- Истински OAuth, TLS и мрежови слушатели. HTTP тестовете използват транспорт
  ASGI в паметта и фиксирани демонстрационни токени.
- `notifications/tasks` чрез `subscriptions/listen`. Сървърът **МОЖЕ** да изпраща
  състоянието на задачата по този начин, но тази лабораторна работа използва само периодично запитване.
- Ограничаване на честотата от страна на сървъра за клиенти, които изпращат запитвания по-често от
  `pollIntervalMs`.
- Маршрутизиране по `Mcp-Name` в множество екземпляри на сървъра.
- Отговорите `-32601` за `tasks/result` и `tasks/list` бяха проверени
  с ръчна заявка, а не с тест.

## Произход на източниците

- [Общ преглед на разширението Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  и [общ преглед на разширенията](https://modelcontextprotocol.io/extensions/overview),
  който посочва етапа Beta. Етапите са дефинирани в
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Спецификация и схема на Tasks, фиксирани към `modelcontextprotocol/ext-tasks`
  комит `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  и
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: разширение Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  и [SEP-2133: Разширения](https://modelcontextprotocol.io/seps/2133-extensions).
- Страници на основния протокол от 2026-07-28:
  [договаряне на разширения](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [кодове за грешки](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  и [проверка на сървър за Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (инсталирания wheel пакет): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` обработката),
  `mcp/server/request_state.py` (`authenticated_principal`), и
  `mcp_types/_types.py` (типовете задачи само от 2025-11-25).

Върнете се към [учебния път за модула](../README.md#lessons-and-sample-projects).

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