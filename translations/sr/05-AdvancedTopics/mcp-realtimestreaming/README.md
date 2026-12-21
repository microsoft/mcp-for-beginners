# Обрађујте податке у реалном времену преко MCP-а

> Ова лекција се односи на [спецификацију MCP-а 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Примери који се могу покренути користе Python **3.13.17** и `mcp` **2.3.0** из
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Фаза 5 · Напредни ниво · Процењено 60–120 минута**, без времена за подешавање, преузимања
и подешавање услуга у облаку. Завршите [Модул 09](../../09-CaseStudy/README.md)
и припремите [локално тестно окружење](../README.md#run-and-validate).
Брокер је услуга која прима и дистрибуира догађаје између апликација.
Pulsar претплата дефинише како потрошачи деле поруке и потврђују њихов пријем.
Догађаји које сервер шаље (SSE) представљају начин на који сервер шаље догађаје преко HTTP-а.

## Циљеви учења

- Разликовати проток података преко брокера од протока MCP одговора.
- Обрадити ограничену групу догађаја уз напредак у оквиру захтева.
- Применити правила за повратни притисак, отказивање, редослед и поновну репродукцију.
- Изабрати између идентификатора задатка, претплате и напретка захтева и
  опоравити се од отказа сваког од њих.
- Осмислити Kafka/и Pulsar интеграцију иза интероперабилне MCP крајње тачке.

## Покрените пример

Почните са `stream_observations` у
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Он обрађује 1–10
синтетичких запажања, пријављује напредак након сваког и враћа коначни
структурирани резултат. Синтетичке вредности су изричито наведени тестни подаци, а не
резервна опција за продукцију у случају отказа брокера.

Из `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Тест позива преко званичног SDK-а, проверава редослед запажања и три
ажурирања напретка и проверава коначни `resultType: "complete"`.
У излазу клијента потражите резултат који садржи три запажања са
вредностима редоследа `0`, `1`, и `2`. Ако увоз Python-а не успе, активирајте
окружење из [подешавања модула](../README.md#run-and-validate).
Адаптер [реда чекања](../../../../05-AdvancedTopics/samples/queue_transport.py) приказује ограничене редове
са једном поруком и предвидљиво чишћење транспорта.

## Три различита тока

| Ток | Намена | Трајање |
| --- | --- | --- |
| Тема брокера | Трајни догађаји и контролне тачке | Независно од MCP-а |
| Одговор алатке/напретка | Пријављивање рада за једну операцију | Тај захтев |
| `subscriptions/listen` | Обавештења о променама уз пристанак | Један POST ток |

Не шаљите произвољну телеметрију као MCP обавештења о променама ресурса нити држите
захтев алатке отвореним заувек као општу претплату на брокер. Понудите ограничене
упите, снимке стања или ручице курсора које издаје сервер, у складу са
апликацијом. Ручице морају да истичу, да могу да се опозову и да се овлашћење проверава при свакој употреби.

MCP нема иницијализацију за целу везу нити протоколску сесију. Ако се
ток одговора прекине, захтев који је био у току се губи; тренутни Streamable HTTP не
наставља ток преко SSE идентификатора догађаја нити `Last-Event-ID`. Курсор апликације може да
омогући намерно поновно пуштање, али то не значи да се транспорт може наставити.

## Питај поново касније, обавести ме када се промени или ми реци како напредује

Када клијент не може једноставно да сачека одговор, поставља једно од три
питања. MCP 2026-07-28 одговара на свако помоћу различитог механизма и сваки
од њих отказује на другачији начин. Изаберите механизам према питању које постављате, а не према речи
„ток“:

| Образац | MCP механизам | Ток који се користи | Ко га покреће | Шта се дешава при отказу | Шта клијент ради затим | Вежба |
| --- | --- | --- | --- | --- | --- | --- |
| **Питај поново касније** | Проширење Tasks, `io.modelcontextprotocol/tasks`. То је бета проширење које морате изричито да омогућите, а није део основног протокола. Позив враћа идентификатор задатка; затим користите `tasks/get`, `tasks/update`, и `tasks/cancel`. | Ниједан ток се не држи отвореним. Свако испитивање је кратак захтев са сопственим одговором. | Клијент декларише проширење. Сервер одлучује, за сваки захтев, да ли ће вратити идентификатор. | Позив другог клијента `tasks/get` добија `-32602`. Потврђује се `tasks/cancel` док је задатак још увек `working`. | Чувајте идентификатор задатка у трајном складишту и испитујте га у интервалима од `pollIntervalMs` док задатак не достигне коначно стање. | [Вежба са Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Обавести ме када се каталог промени** | Основни протокол `subscriptions/listen`, са филтерима као што су `toolsListChanged` или `resourceSubscriptions`, потврдом пријема и обавештењима означеним идентификатором претплате. | Дуготрајни ток одговора самог захтева за слушање. | Клијент, навођењем типова обавештења које жели. | Ток се завршава без `subscriptions/listen` резултата. Промене настале док је био прекинут не репродукују се. | Поново слушајте помоћу новог ID-а захтева, сачекајте нову потврду пријема, па поново прочитајте оно од чега зависите. | [Вежба са претплатама](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Реци ми како овај захтев напредује** | Основни протокол `notifications/progress`, повезан са `progressToken` који је захтев послао у `_meta`. | Ток одговора тог појединачног захтева. | Клијент, слањем `progressToken`. Сервер одлучује да ли ће извештавати о напретку. | Одговор се губи након што је напредак достигао 2 од 2. Ништа не наставља ток нити поново испоручује одговор. | Поново прочитајте да бисте сазнали исход или пошаљите нови захтев са новим ID-ом захтева. Уз упис пошаљите и кључ операције. | [Вежба са претплатама, ток позива](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Можете их користити заједно. У вежби са претплатама ток за слушање остаје отворен
док се позива алатка која пријављује напредак, а клијент разликује та два тока
помоћу `subscriptionId` и `progressToken`.

### Снимите и проверите трагове

Сваки траг отказа у наставку потиче из стварног покретања кода сервера у самим вежбама,
а не из ручно написаног примера. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) покреће
сваки сценарио у засебном Python процесу, бележи сваку поруку и убацује
један отказ. Из `05-AdvancedTopics/mcp-realtimestreaming/traces`, покрените:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` поново покреће обе вежбе и упоређује нови снимак са сачуваним
тестним подацима. Исписује `Checked 3 fixtures: a fresh capture of each lab matches.`
Покрените скрипту без `--check` да бисте поново записали тестне податке након измене вежбе.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) чита само сачуване тестне податке, па му
није потребна мрежа. Завршава се са `Ran 19 tests` и `OK`, а сваки тест је
назван по тврдњи коју проверава, као што је
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Сваки одломак је сажет у један ред по поруци:

- `->` означава од клијента ка серверу, `<-` од сервера ка клијенту, а `XX` је серверска
  порука коју је тестни посредник одбацио.
- `#` редови приказују шта је видела апликација клијента или корак који је предузела вежба.
- Одломци изостављају `jsonrpc`, верзију протокола за сваки захтев, `_meta` (информације о клијенту и могућности
  клијента), савете о кеширању, TTL-ове, временске ознаке задатака,
  `isError: false`, садржај `type`, као и `uri` и `mimeType` ресурса у
  резултатима читања. Изостављају и размене `server/discover` и `tools/list`
  . Задржавају `progressToken` и ID претплате. Тестни подаци
  садрже сваку поруку, а `test_readme_excerpts_come_from_the_fixtures`
  проверава сваку линију одломка у односу на њих.

### Траг отказа: питај поново касније

Извор: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
снимљено из [Python вежбе Tasks](../mcp-tasks/solution/python/README.md)
преко Streamable HTTP-а у меморији. Сваки пар `->` и `<-` представља један POST и његов
HTTP одговор. Алиса и Боб су засебни клијенти са сопственим bearer
токенима, па сваки почиње од ID-а захтева 1, уз `server/discover`. `<taskId>`
замену насумичног ID-а задатка, а тестни подаци никада не бележе `Authorization`
заглавље.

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

**Шта показује:** идентификатор задатка није акредитив, а потврда пријема отказивања не значи да је посао завршен. Бобу је приступ одбијен, а Алисин задатак
остаје
све док касније испитивање не покаже `working` У `cancelled`.

одговору, `tasks/get` описује сам одговор, `resultType: "complete"` а
описује задатак. Ова правила потичу из `status` спецификације
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Отказивање задатка](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  „Ако је захтев успешно обрађен, сервер **MUST** да потврди захтев празним
  резултатом.“ Видљиви статус задатка "**MAY** остати `working` (или прећи у неко друго
  нетерминално стање) након потврде.“ „Отказивање је
  **кооперативно.**: Захтев сигнализира намеру, а сервер одлучује да ли ће је уважити
  и када.“
- [Безбедносна разматрања](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  „Сервери **MUST** да обављају провере аутентификације и ауторизације при сваком
  захтеву у вези са задатком како би се осигурало да клијент има дозволу за приступ
  задатку.“
- [Испитивање задатка](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  „Клијенти **SHOULD** да чувају ID-ове задатака у трајном складишту како би испитивање могло да се
  настави након пада система или поновног покретања.“

За „Неважећи или непостојећи `taskId`“, одељак спецификације о
[грешкама протокола](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
каже: „Сервери **MUST** да врате ову грешку за `tasks/get`“, што значи `-32602`. Спецификација
не дефинише грешку за задатак другог клијента. Враћање исте
`-32602` грешке
[је пракса у овој вежби](../mcp-tasks/README.md#practice-in-this-lab), како позивалац не би могао да
сазна да ли туђи задатак постоји. Спецификација такође дозвољава клијенту да престане са
испитивањем након што позове `tasks/cancel`. Ако вам је исход важан, наставите са
испитивањем: посао и даље може да се заврши као `completed`.

### Траг отказа: обавести ме када се каталог промени

Извор:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
снимљено из [вежбе са претплатама](../../03-GettingStarted/19-subscriptions/README.md)
преко токова званичног SDK-а у меморији, који преносе исте поруке као
stdio. `A`, `writer`, и `B` представљају три клијентске везе са једним сервером и
једном таблом. ID-ови захтева су они које генерише SDK и ништа није маскирано.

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

**Шта показује:** нови ток за слушање добија нови ID и нову
потврду пријема, али не и пропуштену промену. Клијент сазнаје за промену
`Missed during disconnect` само поновним читањем табле, чија је верзија прешла са
ревизије 0 на ревизију 1.

Ова правила потичу са странице
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Потврда пријема](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  „Сервер **MUST** да пошаље `notifications/subscriptions/acknowledged` као прву поруку која носи ID претплате унутар
  под `_meta` љуске
  `io.modelcontextprotocol/subscriptionId`".
- [Уредно затварање](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  транспорт који се затвори без резултата завршетка „указује на
  неочекивани прекид везе, који клијент **MAY** да третира као сигнал за
  поновно повезивање.“ Код stdio-а, „клијент **MUST** поново да пошаље `subscriptions/listen` како би
  поново успоставио своје претплате — сервер не чува стање претплата
  између поновних повезивања.“

Ништа у новом току не испоручује поново пропуштену промену, па клијент надокнађује пропуштено тако што поново чита податке након
нове потврде пријема. Вежба се претплаћује на ажурирања једног
ресурса. Филтери `toolsListChanged`, `promptsListChanged`и
`resourcesListChanged` користе исти ток за слушање, потврду пријема и
опоравак, али овај траг их не обухвата.

### Траг отказа: реци ми како овај захтев напредује

Извор: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
снимљено из вежбе са претплатама за `import_tasks` напредак `add_task` и алатке преко
истих токова у меморији. Веза `C` већ има отворен ток за слушање
`listen-1` . Посредник одбацује два одговора: `import_tasks` резултат након
оба обавештења о напретку и одговор на захтев са кључем `add_task`. Затим временско ограничење SDK-а од
једне секунде пријављује `-32001`.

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

**Шта показује:** напредак је достигао 2 од 2, али одговор никада није стигао, па
напредак је клијенту показао да се рад обавља, али не и како се завршио. Клијент
сазнаје исход увоза читањем, а затим поново шаље упис као нови захтев са
(ID 4, а не 3) истим кључем операције, који сервер не примењује
двапут.

Ова правила потичу из спецификације:

- [Дневник измена, велика измена 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Обавештења везана за захтев, као што су `notifications/progress` и
  `notifications/message` настављају да се шаљу током одговора за
  захтев са којим су повезана, а не током `subscriptions/listen` тока.“
- [Дневник измена, велика измена 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Ако се ток одговора прекине, захтев који је у току се губи; клијенти **МОРАЈУ**
  да га поново пошаљу као нови захтев са новим ID-ом захтева.“
- [Напредак](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „Обавештавања о напретку **МОРАЈУ** да престану по завршетку.“
- [Отказивање](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  на stdio-у, „Клијент **МОРА** да пошаље `notifications/cancelled`
  обавештење које упућује на ID захтева.“ У случају Streamable HTTP-а, „Затварање
  SSE тока одговора представља сигнал за отказивање.“

У овим токовима у меморији, као и на stdio-у, ажурирање за слушање и напредак
деле исти канал; `subscriptionId` а `progressToken` треба их раздвојити. У случају
Streamable HTTP-а, напредак би се преносио током SSE-а `tools/call` сопственог POST захтева.
је код за временско ограничење у Python SDK-у, а не грешка у спецификацији: `-32001` дневник измена препушта
вредност `-32000` дефиницији `-32019` зависној од имплементације. Тај
`operation_key` аргумент
је инжењерска пракса лабораторијске вежбе, а не функција протокола; погледајте [пратеће механизме за поузданост](../../08-BestPractices/reliability-sidecars/README.md).

## Повежите Kafka или Pulsar иза алата

Задржите стандардни MCP сервер као јавни интерфејс, а брокер користите
за ауторизацију теме/партиције,
власништво над групом потрошача, потврђивање помераја и обраду дупликата. За Pulsar,
одредите тип претплате, потврде пријема, негативне потврде пријема и
политику поновне испоруке. Не дозволите да тема или претплата које задаје модел заобиђу
листу дозвољених вредности.

Ограничите интерне редове чекања и користите повратни притисак уместо неограничене употребе меморије.
Прослеђујте рокове и отказивање, а потрошаче затворите током
чишћења животног циклуса. Одвојите потврду пријема од успешне обраде.
Бележите безбедну контролну тачку тек пошто се испуни инваријанта апликације.
Ни MCP ни брокер не обезбеђују аутоматски извршавање споредног ефекта тачно једном.

За IoT користите време догађаја и толеришите закаснела очитавања. За финансијске или оперативне
одлуке, немојте изједначавати малу латенцију са исправношћу; дефинишите правила за застареле податке и
догађаје ван редоследа. За аналитику раздвојте поновну репродукцију/и накнадно попуњавање података
од интерактивних захтева и заштитите заједничке квоте.

## Провера и докази о ограничењима

Замените генератор синтетичких запажања брокером који контролишете, уз задржавање
ограниченог интерфејса алата. Тестирајте дуплиране догађаје и догађаје ван редоследа, отказ потрошача,
истек курсора, отказивање и пун интерни ред чекања. Измерите
старост догађаја од почетка до краја, као и латенцију захтева.

Локални пример испитује MCP границу; он не доказује активну
Kafka/или Pulsar повезаност, трајну поновну репродукцију, примену у облаку, пропусност нити
комплетну платформу за обраду догађаја. Испитајте то помоћу обезбеђених брокера.

Трагови отказа користе транспорт у меморији и лажни сат. Они не приказују
стварни прекид мрежне везе, прекид тока одговора Streamable HTTP-а усред
обавештавања о напретку нити лабораторију# C Tasks.

## Проверите и поновите

Да ли је ток напретка из једног позива алата трајна претплата на брокер?
Не. Он припада том захтеву; трајна поновна репродукција и контролне тачке засебна су
питања апликације и брокера. Локални пример обрађује ограничену
синтетичку групу, а не активне догађаје.

Сервер је потврдио пријем вашег `tasks/cancel`. Да ли је рад обустављен? Не
нужно. Отказивање је кооперативно, зато наставите да проверавате ако вам је исход
важан. А ако се ток за слушање прекине, поново почните да слушате и поново прочитајте: нови
ток неће поново послати оно што сте пропустили.

## Шта следи

**Претходно:** [претрага веба](../web-search-mcp/README.md) ·
**Следеће:** [претрага веба у реалном времену](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->