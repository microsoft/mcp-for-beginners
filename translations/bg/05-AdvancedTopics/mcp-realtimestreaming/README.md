# Обработвайте данни в реално време чрез MCP

> Този урок е съобразен с [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Изпълнимите примери използват Python **3.13.17** и `mcp` **2.3.0** от
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Етап 5 · Напреднало ниво · Очаквана продължителност 60–120 минути**, без да се включват настройката, изтеглянията
и конфигурирането на облачната среда. Завършете [модул 09](../../09-CaseStudy/README.md)
и подгответе [локалната тестова среда](../README.md#run-and-validate).
Брокерът е услуга, която получава и разпространява събития между приложенията.
Абонаментът в Pulsar определя как потребителите споделят и потвърждават съобщения.
Събитията, изпратени от сървъра (SSE) са начин сървърът да изпраща събития по HTTP.

## Цели на обучението

- Разграничете поточното предаване на данни от брокер от поточното предаване на отговори в MCP.
- Обработвайте ограничен пакет от събития с напредък, обвързан със заявката.
- Прилагайте правила за контрол на обратния натиск, отмяна, подреждане и повторно възпроизвеждане.
- Изберете между манипулатор на задача, абонамент и напредък на заявка и
  възстановяване след отказ на всеки от тях.
- Проектирайте интеграция с Kafka/или Pulsar зад оперативно съвместима MCP крайна точка.

## Изпълнете примера

Започнете с `stream_observations` в
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Той обработва 1–10
синтетични наблюдения, отчита напредъка след всяко от тях и връща краен
структуриран резултат. Синтетичните стойности са изрични тестови данни, а не
резервен вариант за продукционна среда при отказ на брокер.

От `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Тестът извиква официалния SDK, проверява подредбата на наблюденията и трите
актуализации на напредъка и проверява крайния `resultType: "complete"`.
В изхода на клиента потърсете резултат с три наблюдения, чиито стойности
на последователността са `0`, `1`, а `2`са. Ако импортирането на Python се провали, активирайте
средата от [настройката на модула](../README.md#run-and-validate).
Адаптерът за [опашка](../../../../05-AdvancedTopics/samples/queue_transport.py) демонстрира ограничени
опашки с по едно съобщение и детерминирано почистване на транспорта.

## Три различни потока

| Поток | Предназначение | Продължителност |
| --- | --- | --- |
| Тема на брокера | Трайни събития и контролни точки | Независима от MCP |
| Отговор на инструмент/напредък | Отчитане на работата за една операция | Тази заявка |
| `subscriptions/listen` | Известия за промени с изрично включване | Един POST поток |

Не изпращайте произволни телеметрични данни като известия за промени в ресурси на MCP и не оставяйте
заявка към инструмент отворена безкрайно като общ абонамент за брокер. Предоставяйте ограничени
заявки, моментни снимки или маркери на курсора, издадени от сървъра, подходящи за
приложението. Маркерите трябва да изтичат, да могат да бъдат оттеглени и да се оторизират при всяко използване.

MCP няма инициализация на ниво връзка или протоколна сесия. Прекъснат
поток на отговора губи заявката, която е била в ход; текущият Streamable HTTP не
възобновява потока чрез идентификатори на SSE събития или `Last-Event-ID`. Курсор на приложението може
да поддържа целенасочено повторно възпроизвеждане, но това не е възобновяемост на транспорта.

## Попитай отново по-късно, кажи ми, когато се промени, или ми кажи как върви

Когато клиентът не може просто да изчака отговор, той задава един от три
въпроса. MCP 2026-07-28 отговаря на всеки от тях с различен механизъм и всеки
отказва по различен начин. Избирайте според въпроса, който задавате, а не според думата
„поточно предаване“:

| Модел | Механизъм на MCP | Използван поток | Кой го започва | Какво става при отказ | Какво прави клиентът след това | Лабораторно упражнение |
| --- | --- | --- | --- | --- | --- | --- |
| **Попитай отново по-късно** | Разширението Tasks, `io.modelcontextprotocol/tasks`. Това е бета разширение, което избирате да включите, а не основен протокол. Извикването връща манипулатор на задача; след това използвате `tasks/get`, `tasks/update`, и `tasks/cancel`. | Няма отворен поток. Всяка проверка на състоянието е кратка заявка със собствен отговор. | Клиентът декларира разширението. Сървърът решава за всяка заявка поотделно дали да върне манипулатор. | На другия извикващ `tasks/get` се връща `-32602`. Потвърждение за `tasks/cancel` се изпраща, докато задачата все още е `working`. | Съхранявайте идентификатора на задачата в постоянно хранилище и проверявайте състоянието на интервали от `pollIntervalMs` докато задачата достигне крайно състояние. | [Лабораторно упражнение за Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Кажи ми, когато каталогът се промени** | Основен протокол `subscriptions/listen`, с филтри като `toolsListChanged` или `resourceSubscriptions`, потвърждение и известия, маркирани с идентификатора на абонамента. | Собственият дълготраен поток отговор на заявката за прослушване. | Клиентът, като посочва типовете известия, които желае. | Потокът завършва без `subscriptions/listen` резултат. Промяна, настъпила по време на прекъсването, не се възпроизвежда. | Прослушайте отново с нов идентификатор на заявка, изчакайте новото потвърждение и след това прочетете отново данните, от които зависите. | [Лабораторно упражнение за абонаменти](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Кажи ми как върви тази заявка** | Основен протокол `notifications/progress`, съпоставен с `progressToken` изпратен от заявката в `_meta`. | Потокът отговор на тази конкретна заявка. | Клиентът, като изпраща `progressToken`. Сървърът решава дали да отчита напредъка. | Отговорът се губи, след като напредъкът достигне 2 от 2. Нищо не възобновява потока и не изпраща отговора повторно. | Прочетете отново, за да разберете резултата, или изпратете нова заявка с нов идентификатор на заявка. При запис изпратете ключ за операцията. | [Лабораторно упражнение за абонаменти, поток от извикване](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Можете да ги използвате заедно. Лабораторното упражнение за абонаменти оставя отворен поток за прослушване
докато извиква инструмент, който отчита напредъка, а клиентът различава двете
чрез `subscriptionId` и `progressToken`.

### Записване и проверка на трасетата

Всяко трасе на отказ по-долу е от реално изпълнение на собствен код на сървъра в лабораторните упражнения,
а не от ръчно написан пример. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) изпълнява
всеки сценарий в отделен процес на Python, записва всяко съобщение и симулира
един отказ. От `05-AdvancedTopics/mcp-realtimestreaming/traces`, изпълнете:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` изпълнява отново двете лабораторни упражнения и сравнява нов запис със съхранените
тестови данни. Скриптът извежда `Checked 3 fixtures: a fresh capture of each lab matches.`
Изпълнете скрипта без `--check` , за да презапишете тестовите данни след промяна в лабораторно упражнение.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) чете само съхранените тестови данни, така че
не се нуждае от мрежа. Завършва с `Ran 19 tests` и `OK`, като всеки тест е
наименуван според твърдението, което проверява, например
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Всеки откъс е съкратен до един ред за всяко съобщение:

- `->` е от клиента към сървъра, `<-` е от сървъра към клиента, а `XX` е сървърно
  съобщение, което тестовото реле е отхвърлило.
- `#` редовете показват какво е видяло клиентското приложение или стъпка, извършена от лабораторното упражнение.
- В откъсите е пропуснат `jsonrpc`, протоколна версия за всяка заявка, `_meta` (информация за клиента и възможности
  на клиента), подсказки за кеша, TTL, времеви отметки на задачите,
  `isError: false`, съдържание `type`и `uri` и `mimeType` в
  резултатите от четенето. Пропуснати са и `server/discover` и `tools/list`
  обмените. Запазени са `progressToken` и идентификаторът на абонамента. Тестовите данни
  съдържат всички съобщения, а `test_readme_excerpts_come_from_the_fixtures`
  проверява всеки ред от откъсите спрямо тях.

### Трасе на отказ: попитай отново по-късно

Източник: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
записано от [лабораторното упражнение Python Tasks](../mcp-tasks/solution/python/README.md)
през Streamable HTTP в паметта. Всяка двойка `->` и `<-` представлява една POST заявка и нейния
HTTP отговор. Alice и Bob са отделни клиенти със собствени bearer токени,
така че всеки започва с идентификатор на заявка 1; `server/discover`. `<taskId>`
замества случайния идентификатор на задачата, а във фиксираните тестови данни не се записва `Authorization`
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

**Какво показва:** манипулаторът на задача не е удостоверение, а потвърждението за отмяна
не е краят на работата. На Bob е отказан достъп, а задачата на Alice
остава `working` докато по-късна проверка не покаже `cancelled`.

В `tasks/get` отговора `resultType: "complete"` описва самия отговор,
а `status` описва задачата. Тези правила са посочени в
[спецификацията на Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Отмяна на задача](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  „При успех сървърът **ТРЯБВА** да потвърди заявката с празен
  резултат.“ Наблюдаемото състояние на задачата "**МОЖЕ** да остане `working` (или в някакво
  друго нетерминално състояние) след потвърждението.“ „Отмяната е
  **кооперативна**: Заявката сигнализира намерение, а сървърът решава дали
  и кога да се съобрази с него.“
- [Съображения за сигурността](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  „Сървърите **ТРЯБВА** да извършват проверки за удостоверяване и оторизация при всяка
  заявка, свързана със задача, за да се уверят, че клиентът има разрешение за достъп до
  задачата.“
- [Проверка на състоянието на задачата](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  „Клиентите **СЛЕДВА** да съхраняват идентификаторите на задачите в постоянно хранилище, за да могат
  да продължат проверките след срив или рестартиране.“

За невалиден или несъществуващ `taskId`спецификацията посочва в раздела за
[протоколните грешки](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
че „сървърите **ТРЯБВА** да връщат тази грешка за `tasks/get`“, тоест `-32602`. В
спецификацията не е определена грешка за задачата на друг извикващ. Връщането на същата
`-32602` е
[практика в лабораторното упражнение](../mcp-tasks/README.md#practice-in-this-lab), така че извикващият не може
да разбере дали задачата на някой друг съществува. Спецификацията също така позволява на клиента да спре
проверките след извикване на `tasks/cancel`. Ако резултатът е важен за вас, продължете
да проверявате: работата все още може да завърши като `completed`.

### Трасе на отказ: кажи ми, когато каталогът се промени

Източник:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
записано от [лабораторното упражнение за абонаменти](../../03-GettingStarted/19-subscriptions/README.md)
чрез потоците в паметта на официалния SDK, които пренасят същите съобщения като
stdio. `A`, `writer`, а `B` са три клиентски връзки към един сървър и
една дъска. Идентификаторите на заявките са тези на SDK, нищо не е маскирано.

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
потвърждение, но не и пропуснатата промяна. Клиентът научава за
`Missed during disconnect` нея само като прочете отново дъската, която се е преместила от
ревизия 0 към ревизия 1.

Тези правила са посочени на страницата за
[абонаментите](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Потвърждение](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  „Сървърът **ТРЯБВА** да изпрати `notifications/subscriptions/acknowledged` като
  първото съобщение, съдържащо идентификатора на абонамента в `_meta` под
  `io.modelcontextprotocol/subscriptionId`".
- [Коректно затваряне](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  транспорт, който се затваря без резултата за завършване, „показва
  неочаквано прекъсване, което клиентът **МОЖЕ** да третира като сигнал за
  повторно свързване“. При stdio „клиентът **ТРЯБВА** да изпрати отново `subscriptions/listen` , за да
  възстанови абонаментите си — сървърът не запазва състоянието на абонамента
  при повторно свързване.“

Нищо в новия поток не изпраща отново пропуснатата промяна, затова повторното
прочитане след новото потвърждение позволява на клиента да навакса. Лабораторното упражнение се абонира за актуализациите на един
ресурс. Филтрите за `toolsListChanged`, `promptsListChanged`, както и
`resourcesListChanged` използват същия поток за прослушване, потвърждение и
възстановяване, но това трасе не ги проверява.

### Трасе на отказ: кажи ми как върви тази заявка

Източник: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
записано от лабораторното упражнение за абонаменти чрез инструментите `import_tasks` и `add_task` през
същите потоци в паметта. Връзката `C` вече има отворен поток за прослушване. Релето отхвърля два отговора:
`listen-1` резултата след `import_tasks` двете известия за напредъка и отговора на операцията с ключ
. Едносекундното изчакване на SDK `add_task`след това съобщава за
изтичане на срока `-32001`.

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

**Какво показва:** напредъкът достигна 2 от 2, но отговорът така и не пристигна, така че
прогресът казваше на клиента, че работата се извършва, но не и как е приключила. Клиентът
научава резултата от импортирането при прочитане и повтаря записването като нова заявка
(ID на заявката 4, а не 3) със същия ключ за операцията, която сървърът не изпълнява
два пъти.

Тези правила идват от спецификацията:

- [Дневник на промените, основна промяна 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Известията, ограничени до заявката, като например `notifications/progress` и
  `notifications/message` продължават да се изпращат по потока на отговора на
  заявката, за която се отнасят, а не по `subscriptions/listen` потока“.
- [Дневник на промените, основна промяна 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „При прекъсване на потока от отговори заявката в процес на изпълнение се губи; клиентите **ТРЯБВА**
  да я изпратят отново като нова заявка с нов ID на заявката“.
- [Прогрес](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „Известията за прогрес **ТРЯБВА** да спрат след приключване“.
- [Отмяна](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  при stdio: „Клиентът **ТРЯБВА** да изпрати известие, което посочва `notifications/cancelled`
  ID на заявката“. При Streamable HTTP „затварянето на
  потока за отговор SSE е сигналът за отмяна“.

При тези потоци в паметта, както и при stdio, актуализацията на listen и известията за прогрес
споделят един канал; `subscriptionId` а `progressToken` ги държат отделени. При
Streamable HTTP прогресът би се предавал по собствения SSE поток на отговора на `tools/call` POST заявката.
отговора. `-32001` е кодът за изчакване на Python SDK, а не грешка в спецификацията:
дневникът на промените оставя `-32000` на `-32019` определяне от реализацията. Аргументът
`operation_key` е инженерна практика в лабораторията, а не функция на протокола; вижте
съпътстващите компоненти за [надеждност](../../08-BestPractices/reliability-sidecars/README.md).

## Свързване на Kafka или Pulsar зад инструмент

Оставете стандартния MCP сървър като публичен интерфейс и използвайте брокер
консуматор вътрешно. За Kafka дефинирайте тема/разрешения за дялове,
собственост на потребителската група, потвърждаване на отместванията и обработка на дубликати. За Pulsar
дефинирайте типа на абонамента, потвържденията, отрицателните потвърждения и
правилата за повторна доставка. Не позволявайте тема или абонамент, предоставени от модел, да заобиколят
списък с разрешени стойности.

Ограничете вътрешните опашки и използвайте обратно налягане вместо неограничено потребление на памет.
Разпространявайте крайните срокове и сигналите за отмяна, а при почистване на жизнения цикъл
затваряйте консуматорите. Разграничавайте потвърждението за получаване от успешно обработване.
Записвайте безопасна контролна точка едва след като инвариантът на приложението ви е изпълнен.
Нито MCP, нито брокер гарантира автоматично точно еднократно изпълнение на страничен ефект.

При IoT използвайте времето на събитието и допускайте закъснели показания. При финансови или оперативни
решения не приравнявайте ниската латентност с коректност; дефинирайте правила за остарели данни и
събития извън последователност. При аналитични натоварвания отделете натоварванията за повторно възпроизвеждане/и попълване назад от
интерактивните заявки и защитете споделените квоти.

## Проверка на ограниченията и доказателства

Заменете синтетичния производител на наблюдения с брокер, който контролирате, като запазите
ограничения интерфейс на инструмента. Тествайте дублирани и извънредни по ред събития, отказ на консуматор,
изтекъл курсор, отмяна и запълнена вътрешна опашка. Измервайте
както възрастта на събитията от край до край, така и латентността на заявките.

Локалният пример проверява границата на MCP; той не демонстрира активна
Kafka//Pulsar свързаност, трайно повторно възпроизвеждане, внедряване в облак, пропускателна способност или
пълноценна платформа за обработка на събития. Тествайте тези неща с осигурени брокери.

Трасетата на отказите използват транспорт в паметта и фалшив часовник. Те не показват
реално прекъсване на мрежата, прекъсване по средата на потока за отговор Streamable HTTP
по време на прогрес или лабораторията C# Tasks.

## Проверка и обобщение

Потокът за прогрес от едно извикване на инструмент траен абонамент към брокер ли е?
Не. Той принадлежи на тази заявка; трайното повторно възпроизвеждане и контролните точки са отделни
отговорности на приложението и брокера. Локалният пример обработва ограничена
синтетична партида, а не събития на живо.

Сървърът потвърди получаването на вашата заявка `tasks/cancel`. Работата спряла ли е? Не
непременно. Отмяната е кооперативна, затова продължавайте да проверявате, ако резултатът
е важен. А ако потокът ви за прослушване прекъсне, започнете да слушате отново и прочетете пак: новият
поток няма да възпроизведе пропуснатото.

## Какво следва

**Предишна:** [уеб търсене](../web-search-mcp/README.md) ·
**Следваща:** [уеб търсене в реално време](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->