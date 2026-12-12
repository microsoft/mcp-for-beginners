# Обработване на данни в реално време чрез MCP

> Този урок е насочен към [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Изпълнимите примери използват Python **3.13.17** и `mcp` **2.3.0** от
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Етап 5 · Напреднало ниво · Очаквана продължителност: 60–120 минути**, без да се включват настройката, изтеглянията
и осигуряването на облачни ресурси. Завършете [Модул 09](../../09-CaseStudy/README.md)
и подгответе [локалната тестова среда](../README.md#run-and-validate).
Брокерът е услуга, която получава и разпределя събития между приложенията.
Абонаментът в Pulsar определя как потребителите споделят и потвърждават съобщения.
Събитията, изпращани от сървъра (SSE) са начин сървърът да изпраща събития по HTTP.

## Цели на обучението

- Разграничаване на поточното предаване на данни от брокер от поточното предаване на отговори в MCP.
- Обработване на ограничен пакет от събития с напредък в рамките на заявката.
- Прилагане на правила за контрол на натоварването, отмяна, подреждане и повторно възпроизвеждане.
- Избор между идентификатор на задача, абонамент и напредък на заявка и
  възстановяване при неуспех на всеки от тях.
- Проектиране на интеграция с Kafka/Pulsar зад взаимно съвместим MCP endpoint.

## Изпълнение на примера

Започнете с `stream_observations` в
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Обработва 1–10
синтетични наблюдения, отчита напредъка след всяко от тях и връща окончателен
структуриран резултат. Синтетичните стойности са изрични тестови данни, а не
резервен вариант за продукционна среда при отказ на брокер.

От `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Тестът извиква официалния SDK, проверява реда на наблюденията и трите
актуализации за напредъка и проверява окончателния `resultType: "complete"`.
В изхода на клиента потърсете резултат, съдържащ три наблюдения със
стойности за последователност `0`, `1`, и `2`. Ако импортирането на Python е неуспешно, активирайте
средата от [настройката на модула](../README.md#run-and-validate).
Адаптерът за [опашка](../../../../05-AdvancedTopics/samples/queue_transport.py) демонстрира ограничени
опашки с по едно съобщение и детерминирано почистване на транспорта.

## Три различни потока

| Поток | Предназначение | Продължителност |
| --- | --- | --- |
| Тема на брокера | Трайни събития и контролни точки | Независима от MCP |
| Отговор на инструмент/напредък | Отчитане на работата за една операция | Тази заявка |
| `subscriptions/listen` | Известия за промени с изрично включване | Един POST поток |

Не изпращайте произволни телеметрични данни като известия за промени в ресурсите на MCP и не оставяйте
заявка към инструмент отворена за неопределено време като общ абонамент за брокер. Предоставяйте ограничени
заявки, моментни снимки или създадени от сървъра дескриптори на курсори, подходящи за
приложението. Дескрипторите трябва да изтичат, да могат да бъдат отнети и да се оторизират при всяко използване.

MCP няма инициализация или протоколна сесия за цялата връзка. При прекъсване
на потока отговор се губи текущата заявка; текущият Streamable HTTP не
възобновява потока чрез SSE event ID или `Last-Event-ID`. Курсор на приложението може да
поддържа преднамерено повторно възпроизвеждане, но това не е възобновяемост на транспорта.

## Попитай отново по-късно, кажи ми, когато има промяна, или ми кажи как върви

Когато клиентът не може просто да изчака отговор, той задава един от три
въпроса. MCP 2026-07-28 отговаря на всеки от тях с различен механизъм и всеки
отказва по различен начин. Изберете според въпроса, който задавате, а не според думата
„поточно предаване“:

| Модел | Механизъм в MCP | Потокът, който използва | Кой го започва | Какво се случва при отказ | Какво прави клиентът след това | Лабораторно упражнение |
| --- | --- | --- | --- | --- | --- | --- |
| **Попитай отново по-късно** | Разширението Tasks, `io.modelcontextprotocol/tasks`. Това е Beta разширение, което трябва изрично да включите, а не част от основния протокол. Извикването връща дескриптор на задача; след това използвате `tasks/get`, `tasks/update`, и `tasks/cancel`. | Няма отворен поток. Всяка проверка е кратка заявка със собствен отговор. | Клиентът декларира разширението. Сървърът решава за всяка заявка поотделно дали да върне дескриптор. | Друга заявка получава `tasks/get` получава `-32602`. Една `tasks/cancel` се потвърждава, докато задачата все още е `working`. | Съхранете идентификатора на задачата в трайно хранилище и проверявайте с интервал `pollIntervalMs` докато задачата достигне крайно състояние. | [Лабораторно упражнение за Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Кажи ми, когато каталогът се промени** | Основен протокол `subscriptions/listen`, с филтри като `toolsListChanged` или `resourceSubscriptions`, потвърждение и известия, маркирани с идентификатора на абонамента. | Дълготрайният поток отговор на самата заявка за прослушване. | Клиентът — като посочва типовете известия, които иска. | Потокът приключва без `subscriptions/listen` резултат. Промяна, настъпила по време на прекъсването, не се възпроизвежда повторно. | Започнете да прослушвате отново с нов идентификатор на заявка, изчакайте новото потвърждение и прочетете отново данните, от които зависите. | [Лабораторно упражнение за абонаменти](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Кажи ми как върви тази заявка** | Основен протокол `notifications/progress`, съпоставено с `progressToken` което заявката изпрати в `_meta`. | Потокът отговор на тази конкретна заявка. | Клиентът, като изпраща `progressToken`. Сървърът решава дали да отчита напредъка. | Отговорът се губи, след като напредъкът е достигнал 2 от 2. Нищо не възобновява потока и не изпраща отново отговора. | Прочетете отново, за да научите резултата, или изпратете нова заявка с нов идентификатор на заявка. При запис изпратете ключ за операцията. | [Лабораторно упражнение за абонаменти, поток от извиквания](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Можете да ги използвате заедно. Лабораторното упражнение за абонаменти поддържа отворен поток за прослушване
докато извиква инструмент, който отчита напредъка, а клиентът различава двете
чрез `subscriptionId` и `progressToken`.

### Записване и проверка на проследяванията

Всяко проследяване на отказ по-долу идва от реално изпълнение на собствения сървърен код на лабораторните упражнения,
а не от ръчно написан пример. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) изпълнява
всеки сценарий в отделен процес на Python, записва всяко съобщение и въвежда
един отказ. От `05-AdvancedTopics/mcp-realtimestreaming/traces`, изпълнете:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` изпълнява отново и двете лабораторни упражнения и сравнява нов запис със запазените
тестови данни. Скриптът отпечатва `Checked 3 fixtures: a fresh capture of each lab matches.`
Изпълнете скрипта без `--check` за да презапишете тестовите данни след промяна на лабораторно упражнение.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) чете само запазените тестови данни, затова
не изисква мрежа. Завършва с `Ran 19 tests` и `OK`, а всеки тест е
озаглавен според твърдението, което проверява, например
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Всеки откъс е съкратен до един ред за всяко съобщение:

- `->` е от клиент към сървър, `<-` е от сървър към клиент, а `XX` е съобщение от сървъра,
  което тестовото реле е пропуснало.
- `#` редовете показват какво е видяло клиентското приложение или стъпка, изпълнена от лабораторното упражнение.
- В откъсите липсват `jsonrpc`, версията на протокола за заявката, `_meta` (информацията за клиента и възможностите
  му), подсказките за кеширане, TTL стойностите, времевите отметки на задачите,
  `isError: false`, съдържанието `type`и на даден ресурс `uri` и `mimeType` в
  резултатите от четене. Липсват също обмените `server/discover` и `tools/list`
  . Запазени са `progressToken` и идентификаторът на абонамента. Тестовите данни
  съдържат всички съобщения, а `test_readme_excerpts_come_from_the_fixtures`
  проверява всеки ред от откъсите спрямо тях.

### Проследяване на отказ: попитай отново по-късно

Източник: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
записано от [лабораторното упражнение за Tasks на Python](../mcp-tasks/solution/python/README.md)
през Streamable HTTP в паметта. Всяка двойка `->` и `<-` се състои от един POST и неговия
HTTP отговор. Alice и Bob са отделни клиенти със собствени bearer токени,
затова всеки започва с идентификатор на заявка 1, а `server/discover`. `<taskId>`
замества произволния идентификатор на задачата и тестовите данни никога не записват `Authorization`
заглавката.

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

**Какво показва:** дескрипторът на задача не е идентификационен ключ, а потвърждението за отмяна
не означава, че работата е приключила. На Bob е отказано, а задачата на Alice
остава `working` докато по-късна проверка не покаже `cancelled`.

В отговор `tasks/get` на `resultType: "complete"` описва самия отговор,
а `status` описва задачата. Тези правила идват от спецификацията
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Отмяна на задача](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  „При успех сървърът **ТРЯБВА** да потвърди заявката с празен
  резултат.“ Наблюдаваното състояние на задачата "**МОЖЕ** да остане `working` (или да бъде някакво
  друго неконзистентно състояние) след потвърждението.“ „Отмяната е
  **сътрудническа**: Заявката сигнализира намерение, а сървърът решава дали
  и кога да се съобрази с него.“
- [Съображения за сигурността](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  „Сървърите **ТРЯБВА** да извършват проверки за удостоверяване и оторизация при всяка
  заявка, свързана със задача, за да се уверят, че клиентът има разрешение за достъп до
  задачата.“
- [Проверка на задача](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  „Клиентите **СЛЕДВА** да съхраняват идентификаторите на задачите в трайно хранилище, така че проверката да може
  да продължи след срив или рестартиране.“

При „Invalid или несъществуваща `taskId`“, разделът на спецификацията за
[грешките на протокола](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
казва: „Сървърите **ТРЯБВА** да връщат тази грешка за `tasks/get`“, което означава `-32602`. Спецификацията
не дефинира грешка за задача на друг заявител. Връщането на същата
`-32602` е
[практика в лабораторното упражнение](../mcp-tasks/README.md#practice-in-this-lab), така че заявителят не може
да разбере дали съществува задача на някой друг. Спецификацията позволява на клиента и да спре
проверките след извикване на `tasks/cancel`. Ако резултатът е важен за вас, продължете
да проверявате: работата все още може да завърши като `completed`.

### Проследяване на отказ: кажи ми, когато каталогът се промени

Източник:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
записано от [лабораторното упражнение за абонаменти](../../03-GettingStarted/19-subscriptions/README.md)
чрез потоците в паметта на официалния SDK, които носят същите съобщения като
stdio. `A`, `writer`, а `B` са три клиентски връзки към един сървър и
една дъска. Идентификаторите на заявките са тези на SDK и нищо не е маскирано.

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

**Какво показва:** новият поток за прослушване получава нов идентификатор и ново
потвърждение, но не и пропуснатата промяна. Клиентът научава за нея
`Missed during disconnect` само като прочете отново дъската, чиято версия се е променила
от версия 0 на версия 1.

Тези правила идват от страницата
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Потвърждение](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  „Сървърът **ТРЯБВА** да изпрати `notifications/subscriptions/acknowledged` като
  първо съобщение, съдържащо идентификатора на абонамента в `_meta` под
  `io.modelcontextprotocol/subscriptionId`".
- [Коректно затваряне](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  транспорт, който се затваря без резултат за приключване, „показва
  неочаквано прекъсване, което клиентът **МОЖЕ** да третира като сигнал за
  повторно свързване“. При stdio „клиентът **ТРЯБВА** да изпрати отново `subscriptions/listen` за да
  възстанови абонаментите си — сървърът не запазва състояние на абонаментите
  при повторно свързване.“

Нищо в новия поток не изпраща повторно пропуснатата промяна, затова прочитането отново след
новото потвърждение позволява на клиента да навакса. Лабораторното упражнение се абонира за актуализациите на един
ресурс. Филтрите за `toolsListChanged`, `promptsListChanged`, а
`resourcesListChanged` използват същия поток за прослушване, потвърждение и
възстановяване, но в това проследяване не се тестват.

### Проследяване на отказ: кажи ми как върви тази заявка

Източник: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
записано от инструментите `import_tasks` и `add_task` на лабораторното упражнение за абонаменти през
същите потоци в паметта. Връзка `C` вече има отворен поток за прослушване
`listen-1` . Релето отхвърля два отговора: `import_tasks` резултата след
двете известия за напредъка и отговора на заявка с ключ `add_task`. След това едносекундният интервал за изчакване на SDK
съобщава `-32001`.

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

**Какво показва:** напредъкът достигна 2 от 2, но отговорът така и не пристигна, затова
напредъкът казваше на клиента, че работата се извършва, но не и как е приключила. Клиентът
научава резултата от импорта чрез прочитане и повтаря записването като нова заявка
(ID 4, а не 3) със същия ключ за операция, която сървърът не прилага
два пъти.

Тези правила произтичат от спецификацията:

- [Регистър на промените, основна промяна 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Известията с обхват на заявката, като `notifications/progress` и
  `notifications/message` продължават да преминават по потока за отговор на
  заявката, към която се отнасят, а не по `subscriptions/listen` потока“.
- [Регистър на промените, основна промяна 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Прекъснат поток за отговор води до загуба на заявката в процес на изпълнение; клиентите **ТРЯБВА**
  да я подадат отново като нова заявка с нов идентификатор на заявка“.
- [Напредък](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „Известията за напредък **ТРЯБВА** да спрат след приключване“.
- [Отмяна](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  при stdio: „Клиентът **ТРЯБВА** да изпрати `notifications/cancelled`
  известие, съдържащо идентификатора на заявката.“ При Streamable HTTP „затварянето на
  потока за отговор SSE е сигналът за отмяна“.

В тези потоци в паметта, както и при stdio, актуализацията на прослушването и напредъкът
споделят един канал; `subscriptionId` а `progressToken` ги държат разделени. При
напредъкът би преминавал по `tools/call` собствения SSE поток за отговор на POST заявката.
е кодът за изчакване на Python SDK, а не грешка в спецификацията: `-32001` регистърът на промените оставя
го `-32000` на преценката на имплементацията. Този `-32019` аргумент е инженерна практика в лабораторията, а не характеристика на протокола
`operation_key` ; вижте
страничните компоненти за надеждност [странични компоненти за надеждност](../../08-BestPractices/reliability-sidecars/README.md).

## Свързване на Kafka или Pulsar зад инструмент

Запазете стандартния MCP сървър като публичен интерфейс и използвайте брокер
тема/оторизация на дяловете,
собственост на потребителската група, потвърждаване на отместванията и обработка на дубликати. За Pulsar определете типа на абонамента, потвържденията, отрицателните потвърждения и
политиката за повторна доставка. Не позволявайте тема или абонамент, зададени от модел, да заобиколят
списъка с разрешени стойности.
Ограничавайте вътрешните опашки и използвайте управление на обратното налягане вместо неограничено потребление на памет.

Предавайте нататък крайни срокове и отмяна, а при почистване на жизнения цикъл затваряйте потребителите.
Разграничавайте потвърждението за получаване от успешната обработка.
Записвайте безопасна контролна точка само след като е изпълнен инвариантът на приложението.
Нито MCP, нито брокерът гарантират автоматично изпълнение на страничен ефект точно веднъж.
За IoT използвайте времето на събитието и допускайте закъснели показания. За финансови или оперативни

решения не приравнявайте ниската латентност с коректност; определете правила за остарели данни и
събития, получени извън ред. При аналитични натоварвания разделяйте натоварванията за възпроизвеждане
и/попълване на исторически данни от
интерактивните заявки и защитавайте споделените квоти.

## Проверка и доказателства за ограниченията

Заменете синтетичния производител на наблюдения с брокер, който контролирате, като запазите
ограниченията на интерфейса на инструмента. Тествайте дублирани и получени извън ред събития, отказ на потребител,
изтекъл курсор, отмяна и пълна вътрешна опашка. Измервайте
възрастта на събитието от край до край, както и латентността на заявките.

Локалният пример проверява границата на MCP; той не доказва наличието на активна
Kafka/или Pulsar връзка, трайно възпроизвеждане, облачно внедряване, пропускателна способност или цялостна
платформа за обработка на събития. Тествайте това с подготвени брокери.

Трасетата на отказите използват транспортни канали в паметта и фалшив часовник. Те не показват
реално прекъсване на мрежата, частично прекъсване на потока за отговор Streamable HTTP
по време на предаване на напредъка или лабораторията# C Tasks.

## Проверка и обобщение

Представлява ли потокът за напредък от едно извикване на инструмент траен абонамент към брокер?
Не. Той принадлежи към тази заявка; трайното възпроизвеждане и контролните точки са отделни
въпроси на приложението и брокера. Локалният пример обработва ограничена
синтетична партида, а не активни събития.

Сървърът потвърди получаването на вашия `tasks/cancel`. Спряла ли е работата? Не
непременно. Отмяната е кооперативна, затова продължавайте да проверявате, ако резултатът
е важен. А ако потокът ви за прослушване прекъсне, започнете да прослушвате отново и прочетете пак: новият
поток няма да възпроизведе пропуснатото.

## Какво следва

**Предишна:** [уеб търсене](../web-search-mcp/README.md) ·
**Следваща:** [уеб търсене в реално време](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->