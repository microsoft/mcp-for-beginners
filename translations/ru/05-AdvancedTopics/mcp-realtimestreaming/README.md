# Обработка данных в реальном времени с помощью MCP

> Этот урок соответствует [спецификации MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

В исполняемых примерах используются Python **3.13.17** и `mcp` **2.3.0** из
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Этап 5 · Продвинутый уровень · Примерно 60–120 минут**, не считая настройки, загрузок
и подготовки облачной инфраструктуры. Завершите [модуль 09](../../09-CaseStudy/README.md)
и подготовьте [локальную тестовую среду](../README.md#run-and-validate).
Брокер — это сервис, который получает события и распределяет их между приложениями.
Подписка Pulsar определяет, как потребители совместно обрабатывают сообщения и подтверждают их получение.
События, передаваемые сервером (SSE), — это способ отправки сервером событий по HTTP.

## Цели обучения

- Различать потоковую передачу данных через брокер и потоковую передачу ответов MCP.
- Обрабатывать ограниченный пакет событий с прогрессом в рамках запроса.
- Применять политики обратного давления, отмены, упорядочивания и повтора.
- Выбирать между дескриптором задачи, подпиской и прогрессом запроса и
  восстанавливаться после сбоев каждого из них.
- Проектировать интеграцию Kafka/Pulsar за совместимым с другими системами конечным узлом MCP.

## Запуск примера

Начните с `stream_observations` в
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Он обрабатывает 1–10
синтетических наблюдений, сообщает о прогрессе после каждого и возвращает итоговый
структурированный результат. Синтетические значения — явные тестовые данные, а не
запасной вариант для рабочей среды на случай сбоя брокера.

Из `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Тест выполняет вызовы через официальный SDK, проверяет порядок наблюдений и три
обновления прогресса, а также проверяет итоговый `resultType: "complete"`.
В выводе клиента найдите результат с тремя наблюдениями, значения последовательности которых —
`0`, `1` и `2`. Если импорт Python завершается ошибкой, активируйте
среду из [инструкции по настройке модуля](../README.md#run-and-validate).
[Адаптер очереди](../../../../05-AdvancedTopics/samples/queue_transport.py) демонстрирует ограниченные
одноэлементные очереди и детерминированную очистку транспорта.

## Три разных потока

| Поток | Назначение | Время жизни |
| --- | --- | --- |
| Тема брокера | Долговечные события и контрольные точки | Независимо от MCP |
| Ответ/прогресс инструмента | Отчёт о ходе одной операции | В рамках этого запроса |
| `subscriptions/listen` | Уведомления об изменениях, на которые подписались | Один поток POST |

Не отправляйте произвольную телеметрию как уведомления MCP об изменении ресурсов и не держите
запрос инструмента открытым бесконечно в качестве универсальной подписки на брокер. Предоставляйте ограниченные
запросы, снимки или дескрипторы курсоров, созданные сервером, в соответствии с
приложением. Дескрипторы должны иметь срок действия, подлежать отзыву и проходить проверку авторизации при каждом использовании.

В MCP нет инициализации на уровне всего соединения или сеанса протокола. При разрыве
потока ответа выполняющийся запрос теряется; текущий Streamable HTTP не поддерживает
возобновление с помощью идентификаторов событий SSE или `Last-Event-ID`. Курсор приложения может
поддерживать намеренный повтор, но это не возобновление транспортного соединения.

## Спросить позже, сообщить об изменениях или рассказать, как продвигается работа

Если клиент не может просто дождаться ответа, он задаёт один из трёх
вопросов. В MCP 2026-07-28 для каждого предусмотрен свой механизм, и сбой у каждого
происходит по-разному. Выбирайте механизм исходя из вопроса, а не из слова
«потоковая передача»:

| Сценарий | Механизм MCP | Используемый поток | Кто запускает | Что происходит при сбое | Что клиент делает дальше | Практическая работа |
| --- | --- | --- | --- | --- | --- | --- |
| **Спросить позже** | Расширение Tasks, `io.modelcontextprotocol/tasks`. Это бета-расширение, которое нужно подключить явно; оно не входит в основной протокол. Вызов возвращает дескриптор задачи; затем используются `tasks/get`, `tasks/update` и `tasks/cancel`. | Открытый поток не удерживается. Каждый запрос состояния — это короткий запрос с собственным ответом. | Клиент объявляет расширение. Сервер для каждого запроса решает, возвращать ли дескриптор. | При вызове `tasks/get` другим клиентом возвращается `-32602`. Запрос `tasks/cancel` подтверждается, пока задача всё ещё находится в состоянии `working`. | Сохраните идентификатор задачи в надёжном хранилище и проверяйте состояние с интервалом `pollIntervalMs`, пока задача не достигнет конечного статуса. | [Практическая работа с Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Сообщить, когда изменится каталог** | Основной механизм `subscriptions/listen`, с фильтрами вроде `toolsListChanged` или `resourceSubscriptions`, подтверждением и уведомлениями с идентификатором подписки. | Собственный долгоживущий поток ответа запроса на прослушивание. | Клиент указывает типы уведомлений, которые ему нужны. | Поток завершается без результата `subscriptions/listen`. Изменение, произошедшее во время разрыва соединения, не будет воспроизведено. | Снова начните прослушивание с новым идентификатором запроса, дождитесь нового подтверждения, а затем заново прочитайте данные, от которых зависите. | [Практическая работа с подписками](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Сообщить, как продвигается этот запрос** | Основной механизм `notifications/progress`, соответствующий `progressToken`, который запрос отправил в `_meta`. | Поток ответа только этого запроса. | Клиент отправляет `progressToken`. Сервер решает, сообщать ли о прогрессе. | Ответ теряется после того, как прогресс достиг значения 2 из 2. Ничто не возобновляет поток и не доставляет ответ повторно. | Повторно прочитайте данные, чтобы узнать результат, или отправьте новый запрос с новым идентификатором. Для записи передавайте ключ операции. | [Практическая работа с подписками, поток вызова](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Их можно использовать вместе. В практической работе с подписками поток прослушивания
остаётся открытым, пока вызывается инструмент, сообщающий о прогрессе, а клиент различает эти потоки по
`subscriptionId` и `progressToken`.

### Сбор и проверка трассировок

Каждая трассировка сбоя ниже получена при реальном запуске кода сервера из практических работ,
а не из примера, написанного вручную. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) запускает
каждый сценарий в отдельном процессе Python, записывает каждое сообщение и вносит
один сбой. Из `05-AdvancedTopics/mcp-realtimestreaming/traces` выполните:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` повторно запускает обе практические работы и сравнивает новую запись с сохранёнными
эталонными данными. Скрипт выводит `Checked 3 fixtures: a fresh capture of each lab matches.`
Запустите скрипт без `--check`, чтобы обновить эталонные данные после изменения практической работы.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) читает только сохранённые эталонные данные, поэтому
ему не нужна сеть. В конце он выводит `Ran 19 tests` и `OK`; каждый тест
назван в соответствии с проверяемым утверждением, например
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Каждый фрагмент сведён к одной строке на сообщение:

- `->` — клиенту от сервера, `<-` — серверу от клиента, а `XX` — сообщение сервера,
  которое тестовый ретранслятор отбросил.
- Строки `#` показывают, что увидело приложение клиента, или какое действие выполнила практическая работа.
- Во фрагментах опущены `jsonrpc`, `_meta` для запроса (версия протокола,
  сведения о клиенте и его возможностях), подсказки кэша, TTL, временные метки задачи,
  `isError: false`, содержимое `type` и `uri` с `mimeType` ресурса в
  результатах чтения. Также опущены обмены `server/discover` и `tools/list`.
  Сохранены `progressToken` и идентификатор подписки. Эталонные данные содержат
  каждое сообщение, а `test_readme_excerpts_come_from_the_fixtures`
  проверяет каждую строку фрагмента по ним.

### Трассировка сбоя: спросить позже

Источник: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
записано в [практической работе с Tasks на Python](../mcp-tasks/solution/python/README.md)
через Streamable HTTP в памяти. Каждая пара `->` и `<-` — это один POST-запрос и его
HTTP-ответ. Алиса и Боб — отдельные клиенты со своими bearer-
токенами, поэтому каждый начинает с request ID 1 и `server/discover`. `<taskId>`
заменяет случайный ID задачи, а фикстура никогда не записывает `Authorization`
заголовок.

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

**Что это показывает:** дескриптор задачи — не учетные данные, а подтверждение отмены
не означает, что работа завершена. Бобу отказано, а задача Алисы
остается `working` в прежнем состоянии, пока более поздний опрос не покажет `cancelled`.

В `tasks/get` ответе `resultType: "complete"` описывается сам ответ,
а `status` описывается задача. Эти правила взяты из спецификации
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Отмена задачи](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  «В случае успеха сервер **ОБЯЗАН** подтвердить запрос пустым
  результатом». Наблюдаемый статус задачи "**МОЖЕТ** оставаться `working` (или иметь какой-либо
  другой нетерминальный статус) после подтверждения». «Отмена — это
  **кооперативный**: Запрос сигнализирует о намерении, а сервер решает,
  следует ли его удовлетворить и когда».
- [Вопросы безопасности](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  «Серверы **ОБЯЗАНЫ** выполнять проверку подлинности и авторизации для каждого
  запроса, связанного с задачей, чтобы убедиться, что клиент имеет разрешение на доступ к
  задаче».
- [Опрос задачи](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  «Клиентам **СЛЕДУЕТ** сохранять ID задач в постоянном хранилище, чтобы опрос можно было
  возобновить после сбоя или перезапуска».

Для «Недопустимая или несуществующая `taskId`» в спецификации
[ошибок протокола](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
говорится: «Серверы **ОБЯЗАНЫ** возвращать эту ошибку для `tasks/get`», то есть `-32602`. В
спецификации не определена ошибка для задачи другого вызывающего. Возврат той же
`-32602` ошибки — это
[практика](../mcp-tasks/README.md#practice-in-this-lab)в этой лабораторной работе, поэтому вызывающий не может
узнать, существует ли чужая задача. Спецификация также позволяет клиенту прекратить
опрос после вызова `tasks/cancel`. Если результат важен, продолжайте
опрос: работа все еще может завершиться как `completed`.

### Трассировка сбоя: сообщи мне, когда каталог изменится

Источник:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
запись, полученная в [лабораторной работе subscriptions](../../03-GettingStarted/19-subscriptions/README.md)
через потоки в памяти официального SDK, которые передают те же сообщения, что и
stdio. `A`, `writer`, и `B` — это три клиентских подключения к одному серверу и
одной доске. ID запросов назначены самим SDK, и ничего не замаскировано.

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

**Что это показывает:** новый поток прослушивания получает новый ID и новое
подтверждение, но не пропущенное изменение. Клиент узнает о нем
`Missed during disconnect` только повторно прочитав доску, версия которой изменилась с
0 на 1.

Эти правила взяты со страницы
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Подтверждение](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  «Сервер **ОБЯЗАН** отправить `notifications/subscriptions/acknowledged` в качестве
  первого сообщения с ID подписки в `_meta` в рамках
  `io.modelcontextprotocol/subscriptionId`".
- [Корректное закрытие](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  транспорт, который закрывается без результата завершения, «указывает на
  неожиданное отключение, которое клиент **МОЖЕТ** рассматривать как повод для
  переподключения». При использовании stdio «клиент **ОБЯЗАН** повторно отправить `subscriptions/listen` для
  восстановления подписок — сервер не хранит состояние подписок
  между переподключениями».

В новом потоке пропущенное изменение не доставляется повторно, поэтому клиент наверстывает упущенное, перечитав данные после
нового подтверждения. В лабораторной работе подписка оформляется на обновления одного
ресурса. Фильтры `toolsListChanged`, `promptsListChanged`, а также
`resourcesListChanged` используют тот же поток прослушивания, подтверждение и
механизм восстановления, но в этой трассировке они не проверяются.

### Трассировка сбоя: сообщи мне, как продвигается этот запрос

Источник: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
запись, полученная с помощью инструментов `import_tasks` и `add_task` лабораторной работы subscriptions через
те же потоки в памяти. Подключение `C` уже имеет открытый поток прослушивания
`listen-1` . Ретранслятор отбрасывает два ответа: `import_tasks` результат после
обоих уведомлений о ходе выполнения, а также ответ на запрос с ключом `add_task`. Односекундный тайм-аут SDK
затем выдает сообщение `-32001`.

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

**Что это показывает:** ход выполнения достиг 2 из 2, но ответ так и не пришел, поэтому
уведомления сообщали клиенту, что работа выполняется, но не чем она закончилась. Клиент
узнает результат импорта, прочитав данные, и повторяет запись как новый запрос
(с ID 4, а не 3,) с тем же ключом операции, который сервер не применяет
дважды.

Эти правила взяты из спецификации:

- [Журнал изменений, основное изменение 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Уведомления, привязанные к запросу, например `notifications/progress` и
  `notifications/message` продолжают передаваться в потоке ответа того
  запроса, к которому они относятся, а не в `subscriptions/listen` потоке».
- [Журнал изменений, основное изменение 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «При обрыве потока ответа запрос, выполняющийся в данный момент, теряется; клиенты **ОБЯЗАНЫ**
  отправить его повторно как новый запрос с новым ID запроса».
- [Уведомления о ходе выполнения](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  «Уведомления о ходе выполнения **ОБЯЗАНЫ** прекратиться после завершения».
- [Отмена](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  при использовании stdio «клиент **ОБЯЗАН** отправить уведомление, `notifications/cancelled`
  ссылающееся на ID запроса». При использовании Streamable HTTP «закрытие
  потока SSE-ответа служит сигналом отмены».

В этих потоках в памяти, как и в stdio, обновление прослушивания и уведомления о ходе выполнения
передаются по одному каналу; `subscriptionId` и `progressToken` разделяются. При использовании
Streamable HTTP уведомления о ходе выполнения передавались бы в `tools/call` собственном потоке SSE
ответа на POST-запрос. `-32001` — это код тайм-аута Python SDK, а не ошибка спецификации:
журнал изменений оставляет решение о `-32000` на `-32019` усмотрение реализации. Аргумент
`operation_key` — инженерная практика этой лабораторной работы, а не функция протокола; см.
раздел [о средствах обеспечения надежности.](../../08-BestPractices/reliability-sidecars/README.md).

## Подключение Kafka или Pulsar за инструментом

Оставьте стандартный MCP-сервер публичным интерфейсом, а внутри используйте
потребитель брокера. Для Kafka определите авторизацию для разделов/топиков,
владение группой потребителей, фиксацию смещений и обработку дубликатов. Для Pulsar
определите тип подписки, подтверждения, отрицательные подтверждения и
политику повторной доставки. Не позволяйте задаваемым моделью имени топика или подписки обходить
список разрешенных значений.

Ограничивайте внутренние очереди и используйте обратное давление, а не неограниченное потребление памяти.
Передавайте дедлайны и сигналы отмены, а потребителей закрывайте при очистке
ресурсов жизненного цикла. Отделяйте подтверждение получения от успешной обработки.
Записывайте безопасную контрольную точку только после выполнения инварианта приложения.
Ни MCP, ни брокер автоматически не гарантируют однократное выполнение побочного эффекта.

Для IoT используйте время события и учитывайте запоздалые показания. При принятии финансовых или операционных
решений не приравнивайте низкую задержку к достоверности; определите правила для устаревших данных и
событий, пришедших не по порядку. Для аналитики разделяйте рабочие нагрузки повторного воспроизведения/и пакетной загрузки исторических данных
и защищайте общие квоты.

## Практическое задание и ограничения доказательств

Замените генератор синтетических наблюдений на контролируемый вами брокер, сохранив
ограниченный интерфейс инструмента. Проверьте дубликаты и события не по порядку, потребителей
сбой, истёкший курсор, отмену и заполненную внутреннюю очередь. Измеряйте
возраст событий от начала до конца, а также задержку запросов.

Локальный пример проверяет границу MCP; он не подтверждает наличие
подключения к Kafka/Pulsar в реальном времени, долговечного воспроизведения, развёртывания в облаке, пропускной способности или
полноценной платформы обработки событий. Проверяйте это с помощью подготовленных брокеров.

В трассировках сбоев используются транспорты в памяти и фальшивые часы. Они не показывают
реальный обрыв сети, прерывание потока ответа Streamable HTTP на середине
обработки или лабораторную работу по Tasks в C#.

## Проверка и итоги

Является ли поток прогресса одного вызова инструмента долговечной подпиской на брокер?
Нет. Он относится к этому запросу; долговечное воспроизведение и контрольные точки — отдельные
задачи приложения и брокера. Локальный пример обрабатывает ограниченный
синтетический пакет, а не события в реальном времени.

Сервер подтвердил ваш `tasks/cancel`. Работа остановилась? Не
обязательно. Отмена выполняется кооперативно, поэтому продолжайте опрашивать, если результат
важен. А если поток прослушивания прервётся, запустите прослушивание снова и перечитайте: новый
поток не воспроизведёт пропущенные вами данные.

## Что дальше

**Предыдущая тема:** [поиск в интернете](../web-search-mcp/README.md) ·
**Следующая тема:** [поиск в интернете в реальном времени](../mcp-realtimesearch/README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->