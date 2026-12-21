# Проширење Tasks: враћање задатка, а не обећања

Ова лекција је усмерена на [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Неки позиви алата трају дуже него што клијент треба да чека. Помоћу проширења Tasks
сервер може да одговори са `tools/call` ручицом задатка уместо
резултата. Клијент чува ту ручицу, прекида везу и касније поново пита.
Може да пита и након поновног покретања.

Замислите задатак као жетон из гардеробе. Предате капут и добијете
жетон уместо да чекате на шалтеру. Можете да одете, вратите се само са
жетоном и питате да ли је капут спреман. Али жетон не доказује да
је капут ваш, па послужитељ и даље проверава ко сте.

> [!IMPORTANT]
> Tasks је званично MCP **проширење**, које није део основног протокола. Страница
> [прегледа проширења](https://modelcontextprotocol.io/extensions/overview)
> наводи га као **бета верзију**, на путу ка основном протоколу (проверено 2026-12-04; страница
> не наводи датум преласка у ту фазу). Клијенти и сервери га користе тек након што
> га договоре. Python SDK 2.3.0 нема уграђену имплементацију Tasks.
> Једини типови задатака у њему су старији експериментални типови из верзије 2025-11-25. Ова лабораториска вежба
> сама имплементира уговор проширења на нивоу протокола, користећи проширења SDK-а
> на серверу: `Extension` и `MethodBinding` на клијенту. `ClientExtension`
> и `ResultClaim` на клијенту.

## Циљеви учења

- Укључите подршку за `io.modelcontextprotocol/tasks` за сваки захтев и покажите да
  сервер никада не користи Tasks за клијента који није укључио подршку.
- Обрадите оба облика резултата једног алата: непосредни `CallToolResult` и
  са `CreateTaskResult` Обрадите оба облика резултата једног алата: непосредни `resultType: "task"`.
- Сачувајте ручицу задатка, поново покрените клијента и сервер, па испитујте исту
  ручицу до завршетка помоћу `tasks/get`.
- Поштујте препоручени размак између испитивања који задаје сервер `pollIntervalMs`, а ако га сервер не зада, користите експоненцијално увећавање паузе
  са случајним одступањем.
- Одговорите на захтев за унос који се јави током извршавања задатка помоћу `tasks/update`.
- Прочитајте коначне резултате и грешке и третирајте `tasks/cancel` као захтев,
  а не као гаранцију.
- Одбијте ручицу задатка другом позиваоцу.
- Примените општа правила преговарања о проширењима из SEP-2133 на свако
  проширење, не само на Tasks.

## Предуслови

Завршите лекције о [захтевима без стања](../../03-GettingStarted/17-stateless-core/README.md),
[захтевима са више повратних путовања](../../03-GettingStarted/18-multi-round-trip/README.md),
и [напредним функцијама протокола](../mcp-protocol-features/README.md). Лекција о
захтевима са више повратних путовања објашњава `inputRequests` и `inputResponses`, које
Tasks поново користи.

| Језик | Извршно окружење | Закључана верзија SDK-а | Упутства |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python решење](solution/python/README.md) |

Нису потребни ресурси у облаку ни акредитиви модела. Демонстрација користи
stdio транспорт. Тестови такође покрећу сервер преко Streamable HTTP-а, у
меморији, са два демонстрациона позиваоца. Одвојите око 60 до 75 минута.

## Знајте када да користите задатак

Неколико функција MCP-а бави се питањем „ово траје“. Оне одговарају на различита
питања.

| Механизам | На које питање одговара | Колико дуго траје |
| --- | --- | --- |
| Обавештења о напретку | „Како напредује овај захтев?“ | Само док је ток одговора на захтев отворен. Погледајте [напредне функције протокола](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Претплате | „Обавести ме када се каталог промени.“ | Само док је `subscriptions/listen` ток отворен. Погледајте [претплате](../../03-GettingStarted/19-subscriptions/README.md). |
| Задаци | „Питаћу поново касније.“ | Сервер чува стање задатка, па оно опстаје и након прекида везе, све док не истекне TTL. |
| Кључ идемпотентности или кључ операције | „Да ли сте то већ урадили?“ | Све док га ваша апликација чува. То је избор у дизајну апликације, а не функција MCP-а. |

Кључ идемпотентности спречава да поновљени позив понови споредни ефекат. ИД
посла који алат врати као текст само је садржај у обичном резултату. У оба
случаја, генерички MCP клијент не може да испитује исход, а сервер никада
не враћа `resultType: "task"`. Уз Tasks, сам протокол дефинише
ручицу, метод испитивања, размену уноса и коначна стања, тако да
сваки клијент који подржава проширење може да прати задатак.

## Договорите проширење

На сва проширења важе иста правила, без обзира на то које користите. Страница
[о управљању верзијама](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
наводи:

- Идентификатори проширења **МОРАЈУ** да прате `_meta` правила именовања кључева, уз
  обавезни префикс. Идентификатор као што је `tasks` сам по себи није важећи.
- Ако једна страна подржава проширење, а друга не, страна која га подржава
  МОРА **или да се врати на понашање основног протокола или да одбије** захтев одговарајућом грешком.
  Проширења
- ТРЕБАЛО БИ ДА **документују очекивано резервно понашање.** SEP-2133

[додаје да](https://modelcontextprotocol.io/seps/2133-extensions) префикс добављача
ТРЕБАЛО БИ ДА **буде обрнуто име домена, као што је** или
`io.modelcontextprotocol` . Званична проширења користе `com.example`префикс.
`io.modelcontextprotocol` У верзији 2026-07-28 нема руковања почетним договором, па се преговарање обавља при сваком захтеву.

Клијент декларише проширење у пољу
Сервер оглашава исти идентификатор у пољу `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

у `capabilities.extensions` свом
резултату. Вредност `server/discover` значи „подржано, без подешавања“. `{}` Ова лабораториска вежба документује резервно понашање на следећи начин:

Клијент не декларише Tasks и позива...

| Сервер... | Зашто | Извршава извештај синхроно и враћа обичан, довршен резултат. |
| --- | --- | --- |
| `generate_report` | Повратак на основно понашање функционише, па сервер пристојно деградира. | са |
| `generate_report` Враћа грешку `require_approval: true` | са `-32021` Одобрење током извршавања захтева задатак, па сервер мора да одбије захтев. `data.requiredCapabilities.extensions`. | , или |
| `tasks/get`, `tasks/update`Враћа грешку `tasks/cancel` | Спецификација Tasks то захтева за клијенте који нису декларисали проширење. `-32021`. | SDK такође спроводи правило префикса. Дефинисање |

подкласе са `Extension` идентификатором без префикса изазива
чим Python прочита `TypeError` класу.
Како задатак функционише

## Задатак је увек у једном од пет стања.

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

Статус

| Коначно стање | Шта | обухвата `tasks/get` Не |
| --- | --- | --- |
| `working` | када га сервер предложи | `pollIntervalMs` Не |
| `input_required` | , уз чување сваког захтева на чекању | `inputRequests`Да |
| `completed` | , резултат првобитног захтева, чак и када садржи | `result`Да `isError: true` |
| `failed` | , JSON-RPC грешку којом је задатак завршен | `error`Да |
| `cancelled` | Ничег додатног | Покрените лабораторијску вежбу |

## Подесите

Python решење [, па покрените ово из](solution/python/README.md)Клијент покреће три засебна серверска процеса преко stdio-а. Сва три користе
`solution/python`:

```powershell
python -W error client.py
```

исту SQLite датотеку. Видећете излаз сличан овоме:
Излаз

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

| Шта показује | Клијент и сервер су користили 2026-07-28. |
| --- | --- |
| `protocolVersion` | Без укључивања подршке, исти алат је вратио обичан резултат. Није направљен задатак. |
| `withoutExtension` | Позив који не може да се заврши без задатка одбијен је са |
| `approvalWithoutExtension` | Након укључивања подршке, сервер је вратио ручицу задатка. Клијент ју је сачувао и прекинуо везу. `-32021`. |
| `handle` | Нови клијент, који комуницира са новим серверским процесом, испитао је сачувану ручицу и утврдио да је за задатак потребно одобрење. |
| `input requested` | Након одобрења, задатак је завршен са истим текстом извештаја. |
| `resumed` | Прочитајте траг комуникације |

### Покретање преко Streamable HTTP-а сачувано је у

У њему се види осам размена:
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
, `server/discover`који враћа `tools/call` задатак, четири
испитивања, `tasks/get` захтев за унос и коначан `tasks/update`Сваки захтев садржи `tasks/get`.
у `io.modelcontextprotocol/protocolVersion: 2026-07-28`
. ИД-ови задатака замењени су са `_meta`. Ево испитивања при ком се утврди да `<taskId>`задатак чека унос:
У овом одломку изостављено је неколико поља, као што су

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

, `createdAt`, `ttlMs`поље
захтева за унос `requestedSchema`и поље сервера `_meta`. Обратите пажњу да
`tasks/get` резултат користи `resultType: "complete"`. Само `CreateTaskResult`
из `tools/call` користи `"task"`.

Да бисте проверили сачувани траг, покрените `python -W error wire_trace.py --check`
из `solution/python`.

## Знајте правила

Ова правила потичу из
[спецификације Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
осим ако у табели није наведено другачије. Кључне речи се тачно поклапају са спецификацијом.

| Правило | Кључна реч | Где се види у лабораторијској вежби | Извор |
| --- | --- | --- | --- |
| Сервер враћа `CreateTaskResult` клијенту који није укључио проширење у том захтеву | **НЕ СМЕ** | `intercept_tool_call` прво проверава декларисана проширења захтева. | [Преговарање о могућностима][spec-negotiation] |
| Сервер враћа `CreateTaskResult` по сопственом нахођењу, за сваки захтев | **МОЖЕ** | `word_count` увек одговара одмах. `generate_report` враћа задатак. | [Преговарање о могућностима][spec-negotiation] |
| Клијент који декларише проширење спреман је да обради и `CallToolResult` и `CreateTaskResult` | **МОРА** | `TasksClientExtension` наводи `resultType: "task"`. | [Преговарање о могућностима][spec-negotiation] |
| Сервер који не може да обради захтев клијента који није декларисао проширење без задатка враћа `-32021` и наводи проширење | **МОРА** | `require_approval` без укључене подршке | [Преговарање о могућностима][spec-negotiation] |
| `resultType` налази се `"task"` у `CreateTaskResult` и никада ни у једном другом резултату | **МОРА**, **НЕ СМЕ** | Ручице користе `"task"`. `tasks/*` резултати користе `"complete"`. | [Полиморфни резултати][spec-polymorphic] |
| Сервер враћа `CreateTaskResult` тек након што је задатак трајно креиран | **НЕ СМЕ** | Уметање у SQLite се потврђује пре враћања ручице. | [Креирање задатка][spec-creation] |
| Клијенти поштују `pollIntervalMs`, који се може променити током задатка | **ТРЕБАЛО БИ**, **МОЖЕ** | `TaskClient.wait` користи најновији интервал: 250 ms током рада, 1000 ms док се чека унос. | [Испитивање задатака][spec-polling] |
| Клијенти чувају ИД-ове задатака како би наставили испитивање након поновног покретања | **ТРЕБАЛО БИ** | `save_handle` и `load_handle` | [Испитивање задатака][spec-polling] |
| За `input_required`, `inputRequests` садржи сваки захтев на чекању | **МОРА** | `tasks/get` враћа `approval-1` док се на њега не одговори. | [Испитивање задатака][spec-polling] |
| Клијенти третирају сваки унос `inputRequests` као одговарајући засебни захтев | **МОРА** | Подразумевана политика одговарања, `decline_all`, одбија све што особа није прегледала. | [Захтеви за ажурирање задатка][spec-update] |
| Сваки `inputRequests` кључ је јединствен током целог трајања задатка | **МОРА** | `approval-1` издаје се једном. Клијент одговара на сваки кључ једном. | [Захтеви за ажурирање задатка][spec-update] |
| Сервер потврђује `tasks/update` празним резултатом и игнорише кључеве који нису на чекању | **МОРА**, **ТРЕБАЛО БИ** | Непознати и поновљени кључеви се потврђују, али немају дејство. | [Захтеви за ажурирање задатка][spec-update] |
| Отказивање користи `tasks/cancel`, никада `notifications/cancelled` | **НЕ СМЕ** | `TaskClient.cancel` | [Отказивање задатка][spec-cancel] |
| Након потврде отказивања, статус може да остане `working` и може да се заврши у стању које није `cancelled` | **МОЖЕ** | Задатак у току се зауставља у следећем кораку. Завршени задатак остаје `completed`. | [Отказивање задатка][spec-cancel] |
| `failed` се никада не користи за резултат алата са `isError: true`. Неуспели задатак укључује `error`, а требало би да укључује `statusMessage` | **НЕ СМЕ**, **МОРА**, **ТРЕБАЛО БИ** | Одбијено одобрење је `completed` са `isError`. Грешка приказивача је `failed` са `-32603`. | [Грешке при извршавању задатка][spec-exec-errors] |
| Код Streamable HTTP протокола, клијент поставља `Mcp-Name` на `params.taskId` за `tasks/get`, `tasks/update`, а `tasks/cancel` | **МОРА** | Модели захтева постављају `name_param = "taskId"`, па SDK попуњава заглавље. | [Заглавља за рутирање][spec-routing] |
| Неважећи или непознати `taskId` враћа `-32602` | **МОРА** за `tasks/get`, **ТРЕБАЛО БИ** за ажурирање и отказивање | Све три методе враћају `-32602` „Failed to retrieve task: Task not found“. | [Грешке протокола][spec-protocol-errors] |
| Клијент који није декларисао проширење, а шаље `tasks/get`, `tasks/update`, или `tasks/cancel` добија `-32021` | **МОРА** | `_load` позива SDK-ов `require_client_extension`. | [Грешке протокола][spec-protocol-errors] |
| ИД-ови задатака имају довољно ентропије да трећа страна не може да их погоди | **МОРА** | `secrets.token_urlsafe(32)` | [Безбедносна разматрања][spec-security] |
| Сервер проверава аутентичност и овлашћења за сваки захтев за задатак | **МОРА** | Сваки задатак се чува са податком о власнику и учитава само за тог власника. | [Безбедносна разматрања][spec-security] |
| Након истека TTL-а, сервер може да означи задатак као `failed` и да га избрише | **МОЖЕ** | Лабораторијски пример брише истекао задатак и враћа `-32602` „Task has expired“. | [Анкетирање задатка][spec-polling] |
| Преко HTTP-а, сервер одбија `Mcp-Name` заглавље које се не подудара са телом, уз HTTP 400 и `-32020` | **МОРА** (језгром) | `check_routing_header` | [Провера ваљаности Streamable HTTP сервера](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Пракса у овом лабораторијском примеру

Ови избори нису захтеви спецификације. То су инжењерске праксе које
чине лабораторијски пример безбеднијим или лакшим за праћење.

- **Иста грешка за задатак другог позиваоца.** Спецификација захтева
  проверу овлашћења за сваки захтев за задатак, али не дефинише грешку за
  погрешног позиваоца. Лабораторијски пример враћа исту грешку `-32602` „Task not found“ као
  и за непостојећи задатак, тако да позивалац не може да сазна да ли
  нечији други задатак постоји.
- **Пауза са случајним одступањем.** Када сервер предложи интервал, клијент
  чека толико плус до 10% случајног одступања, што распоређује велики број
  клијената. Без предлога, пауза се повећава од 1 секунде до највише 30
  секунди.
- **`Mcp-Name` провера ваљаности за `tasks/*`.** Табела заглавља core протокола наводи
  `Mcp-Name` само за `tools/call`, `resources/read`, и `prompts/get`, а
  SDK проверава само те методе. Пошто спецификација Tasks захтева да клијенти
  шаљу `Mcp-Name` за рутирање, лабораторијски пример примењује правило провере ваљаности
  core сервера и на `tasks/*` њих, тако да се рутер и сервер никада не разилазе око тога
  за који је задатак захтев упућен.
- **Лењи радник.** Симулирани извештај напредује за један корак сваки пут када се
  задатак учита, на основу часовника. Тако тестови остају детерминистички.
  Прави сервер обавља посао у позадини или у реду.
- **SQLite складиште.** SQLite је довољан да се докаже да задатак преживљава
  поновно покретање. За примену са више инстанци сервера потребно је дељено складиште
  или рутирање помоћу `Mcp-Name` ка инстанци која садржи задатак.
- **Локални principal преко stdio-а.** Stdio нема аутентификацију, па сваки
  stdio задатак припада локалном кориснику. Преко HTTP-а, задаци припадају
  аутентификованом позиваоцу.
- **Фиксни демонстрациони токени.** HTTP тестови прихватају `alice-token` и
  `bob-token`. Прави сервер проверава токене које издаје
  сервер за ауторизацију.

> [!WARNING]
> ИД задатка не доказује да је позивалац овлашћен да види задатак. Спецификација
> дозвољава серверу да третира ИД-ове задатака као bearer токене за сопствено сачувано стање, али
> и даље захтева проверу аутентичности и овлашћења за сваки захтев за задатак
> . Повежите сваки задатак са позиваоцем који га је направио.

## Разумевање сервера

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) дефинише једну класу проширења.
`intercept_tool_call` се извршава пре уобичајене SDK обраде алата, па може да
одабере облик резултата:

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

`methods()` региструје `tasks/get`, `tasks/update`, а `tasks/cancel` као
`MethodBinding` објекте које SDK опслужује само за верзију протокола
2026-07-28. Свака метода задатка учитава задатак на исти начин, овим редоследом:

1. Проверите да ли се `Mcp-Name` подудара са `params.taskId` преко HTTP-а.
2. Проверите да ли је овај захтев декларисао проширење.
3. Учитајте задатак само за позиваоца који је његов власник.
4. Избришите задатак и вратите грешку ако је истекао његов TTL.
5. Унапредите симулирани рад до тренутног времена.

`tasks/cancel` само бележи намеру. Задатак у току се зауставља на граници следећег
корака. Задатак који чека унос нема посла у току, па се одмах
отказује. Задатак који је већ завршен задржава своје завршно стање.

Лабораторијски пример не имплементира `tasks/result` нити `tasks/list`. Они припадају
старијем експерименталном API-ју за задатке и не постоје у проширењу.

## Разумевање клијента

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) пружа два начина за коришћење задатка.

- **Транспарентни.** `TasksClientExtension` декларише проширење и захтева
  резултате помоћу `resultType: "task"`. `Client.call_tool` затим уместо вас проверава статус задатка
  и враћа коначни `CallToolResult`, тако да ваш код изгледа исто
  као позив који није користио задатак.
- **Експлицитни.** `session.call_tool(..., allow_claimed=True)` враћа сирову
  референцу. Сачувајте је, па је касније проследите функцији `TaskClient.wait`, која проверава статус, одговара
  на сваки захтев за унос једном и враћа завршно стање.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` претвара завршени задатак у оно што би `tools/call` вратио
. Он изазива `MCPError` за `failed` и `TaskCancelledError` за
`cancelled`.

> [!NOTE]
> Демонстрација аутоматски одобрава захтев за унос како би могла да се изврши без
> вас. У стварном окружењу, прикажите захтев за унос особи, баш као што бисте приказали
> директан `elicitation/create` захтев. Задатак није канал са вишим нивоом поверења.

## Провера понашања

Из [`solution/python`](solution/python/README.md), покрените 21 тест у
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Већина тестова проверава и негативан случај, па падају из правог разлога ако
се понашање промени.

| Тест | Шта доказује |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Без укључивања, позив враћа потпун резултат, а складиште задатака остаје празно. Исти позив са укључивањем прави један задатак. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, а `tasks/cancel` клијент који није декларисао проширење добијају `-32021` и наводе проширење. Одбијено отказивање нема дејство. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Позив који не може да се изврши без задатка се одбија и задатак се не прави. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` оглашава проширење за 2026-07-28. Идентификатор без префикса се одбија. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Клијент са укљученим проширењем одмах добија резултат од `word_count` и задатак од `generate_report`. Неважећи аргументи враћају грешку алата, а не задатак. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` враћа коначни резултат задатка. |
| `test_task_survives_client_and_server_restart` | Нови сервер и нови клијент користе исту SQLite датотеку и настављају сачувану референцу до завршетка. Сачувана референца не садржи власника. Празно складиште враћа „Task not found“. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Када је случајно одступање искључено и користи се лажни часовник, клијент чека тачно предложене интервале (250 ms, затим 1000 ms док чека унос). Сваки `tasks/*` захтев носи ИД задатка у `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Пракса: случајно одступање само додаје време и остаје испод 10%. Без предлога, пауза се удвостручује до 30 секунди. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Погрешно или недостајуће `Mcp-Name` враћа HTTP 400 и `-32020`. Исправно заглавље враћа задатак. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` одговара `approval-1`, а задатак се наставља и завршава. Непознати и поновљени кључеви се игноришу. |
| `test_declined_input_completes_with_tool_error_not_failed` | Одбијено одобрење завршава се као `completed` са `isError: true`, а не као `failed`. |
| `test_completed_task_carries_the_tool_result` | Завршени задатак садржи резултат алата. Задатак у току још нема резултат. |
| `test_failed_task_carries_the_json_rpc_error` | Неуспели задатак садржи `-32603` и поруку о статусу. `final_result` изазива ту грешку. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Након потврде отказивања, задатак је и даље `working`. Он се `cancelled` отказује тек након следећег корака. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Отказивање завршеног задатка оставља га у стању `completed`. Задатак који чека унос се одмах отказује. |
| `test_different_principal_is_denied_the_handle` | Други позивалац са исправним ИД-ом задатка добија „Task not found“ од све три методе задатка. Задатак власника се и даље завршава. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Непознати и истекли ИД-ови задатака враћају `-32602`, а истекао задатак се брише. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | У потврђеном трагу је за сваки захтев послато 2026-07-28. Снижена верзија или недостајући `Mcp-Name` се открива. |
| `test_fresh_capture_matches_the_committed_trace` | Ново снимање се поклапа са потврђеним трагом. |
| `test_documented_client_resumes_in_new_processes` | `client.py` се извршава у стварним подређеним процесима, приказује раније наведени извештај и уклања свој директоријум стања. |

## Решавање проблема

| Симптом | Узрок и решење |
| --- | --- |
| `-32021` „Client did not declare required extension“ | Захтев није декларисао `io.modelcontextprotocol/tasks`. Проследите `extensions=[TasksClientExtension()]` у `Client`. Декларација важи за сваки захтев, па је сваки захтев за задатак мора садржати. |
| `-32602` „Failed to retrieve task: Task not found“ | ИД је погрешан, задатак припада другом позиваоцу или је сервер покренут са другом `--db` датотеком. |
| `-32602` „Failed to retrieve task: Task has expired“ | Истекао је TTL задатка од 15 минута. Покрените нови задатак. |
| HTTP 400 са `-32020` | `Mcp-Name` се не подудара са `params.taskId`. Пошаљите моделе захтева за задатак из `client.py`, који сами постављају заглавље. |
| `UnexpectedClaimedResult` | Позвали сте `session.call_tool` на резултату задатка без `allow_claimed=True`. Користите `Client.call_tool`, или проследите `allow_claimed=True` и сами обрадите референцу. |
| `test_fresh_capture_matches_the_committed_trace` не успева након надоградње SDK-а | Траг бележи назив и верзију клијента SDK-а. Поново га генеришите помоћу `python -W error wire_trace.py` и прегледајте разлике. |

## Шта ово замењује

Спецификација од 2025-11-25 имала је експериментални
[услужни програм за задатке](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
у основном протоколу. Користио је `task` параметар у захтеву, блокирајућу
`tasks/result` методу и `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) је преместио
задатке у ово проширење и променио дизајн:

- Сервер одлучује за сваки захтев да ли ће вратити задатак. Клијент само
  наводи да може да обради такав задатак.
- `tasks/get` враћа коначни резултат директно, тако да нема `tasks/result`.
- Не постоји `tasks/list`, па један позивалац не може да открије туђе
  задатке.
- Унос током извршавања користи `inputRequests` и `tasks/update`, исте облике
  као захтеви са више повратних путовања.

Ово проширење није компатибилно на нивоу жице са експерименталном верзијом. Немојте
копирати старије `tasks/result` или `tasks/list` примере у тренутну
имплементацију. Сервер ове лабораторијске вежбе одговара на обе методе са статусом `-32601` Метода
није пронађена.

Ова лабораторијска вежба је практични наставак одељка „Задаци“ у документу
[напредне функције протокола](../mcp-protocol-features/README.md#logging-and-extensions),
који намерно не најављује подршку за Tasks. Информације о другим Beta проширењима потражите у одељку
[Beta проширења](../mcp-beta-extensions/README.md).

## Ограничења

Ови делови нису тестирани. Сматрајте их **НЕВЕРИФИКОВАНИМ**.

- Други програмски језици. Овде је документовано само решење у Python-у.
- Прави OAuth, TLS и мрежни слушаоци. HTTP тестови користе транспорт
  ASGI у меморији и унапред дефинисане демо токене.
- `notifications/tasks` преко `subscriptions/listen`. Сервер **MAY** шаљe
  статус задатка на овај начин, али ова лабораторијска вежба користи само анкетирање.
- Ограничавање учесталости захтева на серверу за клијенте који врше анкетирање чешће од
  `pollIntervalMs`.
- Усмеравање према `Mcp-Name` у више инстанци сервера.
- Одговори `-32601` за `tasks/result` и `tasks/list` проверени су
  ручним захтевом, а не тестом.

## Порекло извора

- [Преглед проширења Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  и [преглед проширења](https://modelcontextprotocol.io/extensions/overview),
  који наводи фазу Beta. Фазе су дефинисане у документу
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Спецификација и шема Tasks, закачене на `modelcontextprotocol/ext-tasks`
  комит `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  и
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: проширење Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  и [SEP-2133: проширења](https://modelcontextprotocol.io/seps/2133-extensions).
- Странице основног протокола од 2026-07-28:
  [преговарање о проширењима](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [кодови грешака](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  и [валидација Streamable HTTP сервера](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (инсталирани wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` обрада),
  `mcp/server/request_state.py` (`authenticated_principal`), и
  `mcp_types/_types.py` (типови задатака доступни само у верзији од 2025-11-25).

Вратите се на [путању за учење модула](../README.md#lessons-and-sample-projects).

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
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->