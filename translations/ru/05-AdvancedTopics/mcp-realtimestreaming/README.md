# Обработка данных в реальном времени через MCP

> Этот урок рассчитан на [спецификацию MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

В исполняемых примерах используется Python **3.13.17** и `mcp` **2.3.0** из файла
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Этап 5 · Продвинутый уровень · Расчётное время: 60–120 минут**, без учёта настройки, загрузок
и подготовки облачной инфраструктуры. Пройдите [модуль 09](../../09-CaseStudy/README.md)
и подготовьте [локальную тестовую среду](../README.md#run-and-validate).
Брокер — это служба, которая получает события и распределяет их между приложениями.
Подписка Pulsar определяет, как потребители совместно получают сообщения и подтверждают их обработку.
События, отправляемые сервером (SSE) — это способ отправки сервером событий через HTTP.

## Цели обучения

- Различать потоковую передачу данных через брокер и потоковую передачу ответов MCP.
- Обрабатывать ограниченную партию событий с ходом выполнения, привязанным к запросу.
- Применять политики противодавления, отмены, упорядочивания и повторного воспроизведения.
- Выбирать между дескриптором задачи, подпиской и ходом выполнения запроса, а также
  восстанавливаться после сбоя каждого из этих механизмов.
- Проектировать интеграцию Kafka/и Pulsar за совместимым конечным узлом MCP.

## Запустите пример

Начните с `stream_observations` в
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Он обрабатывает 1–10
синтетических наблюдений, сообщает о ходе выполнения после каждого из них и возвращает итоговый
структурированный результат. Синтетические значения — это явные тестовые данные, а не
резервный вариант для промышленной среды при сбое брокера.

Выполните `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Тест обращается через официальный SDK, проверяет порядок наблюдений и три
обновления хода выполнения, а также проверяет итоговый `resultType: "complete"`.
В выводе клиента найдите результат с тремя наблюдениями и
значениями последовательности `0`, `1`, и `2`. Если импорт Python не срабатывает, активируйте
среду из [настройки модуля](../README.md#run-and-validate).
Адаптер [очереди](../../../../05-AdvancedTopics/samples/queue_transport.py) демонстрирует ограниченные
очереди на одно сообщение и детерминированную очистку транспорта.

## Три разных потока

| Поток | Назначение | Время жизни |
| --- | --- | --- |
| Тема брокера | Долговременные события и контрольные точки | Независим от MCP |
| Ответ инструмента/Ход выполнения | Отчёт о работе одной операции | Этот запрос |
| `subscriptions/listen` | Уведомления об изменениях с явным согласием | Один поток POST |

Не отправляйте произвольную телеметрию в виде уведомлений об изменении ресурсов MCP и не оставляйте
запрос инструмента открытым навсегда в качестве универсальной подписки брокера. Предоставляйте ограниченные
запросы, снимки или дескрипторы курсоров, созданные сервером и подходящие для
приложения. Срок действия дескрипторов должен истекать, их должно быть можно отзывать, а авторизацию нужно проверять при каждом использовании.

В MCP нет общей для соединения инициализации или сеанса протокола. При обрыве
потока ответа теряется текущий запрос; текущий Streamable HTTP не поддерживает
возобновление по идентификаторам событий SSE или `Last-Event-ID`. Курсор приложения может
обеспечить намеренный повтор воспроизведения, но не возобновление транспорта.

## Спроси позже, сообщи, когда изменится, или расскажи, как продвигается работа

Если клиент не может просто дождаться ответа, он задаёт один из трёх
вопросов. MCP 2026-07-28 отвечает на каждый из них отдельным механизмом, и
сбои у них тоже разные. Выбирайте механизм исходя из задаваемого вопроса, а не из слова
«потоковая передача»:

| Шаблон | Механизм MCP | Используемый поток | Кто начинает | Что происходит при сбое | Что клиент делает дальше | Практическая работа |
| --- | --- | --- | --- | --- | --- | --- |
| **Спроси позже** | Расширение Tasks, `io.modelcontextprotocol/tasks`. Это бета-расширение, которое нужно подключить явно; оно не входит в основной протокол. Вызов возвращает дескриптор задачи; затем используются `tasks/get`, `tasks/update`, и `tasks/cancel`. | Ничего не остаётся открытым. Каждый опрос — это короткий запрос с собственным ответом. | Клиент объявляет расширение. Для каждого запроса сервер решает, возвращать ли дескриптор. | У другого вызывающего клиента `tasks/get` получает `-32602`. Задача `tasks/cancel` подтверждается, пока всё ещё `working`. | Сохраните ID задачи в долговременном хранилище и опрашивайте с интервалом `pollIntervalMs` пока задача не достигнет конечного состояния. | [Практическая работа с Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Сообщи, когда изменится каталог** | Основной протокол `subscriptions/listen`, с фильтрами, например `toolsListChanged` или `resourceSubscriptions`, подтверждением и уведомлениями с ID подписки. | Собственный долгоживущий поток ответа запроса на прослушивание. | Клиент, указывая типы уведомлений, которые ему нужны. | Поток завершается без `subscriptions/listen` результата. Изменение, произошедшее во время его отсутствия, не воспроизводится повторно. | Запустите прослушивание ещё раз с новым ID запроса, дождитесь нового подтверждения, затем перечитайте нужные данные. | [Практическая работа с подписками](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Расскажи, как продвигается этот запрос** | Основной протокол `notifications/progress`, сопоставляется с `progressToken` которое запрос отправил в `_meta`. | Поток ответа именно этого запроса. | Клиент, отправляя `progressToken`. Сервер решает, сообщать ли о ходе выполнения. | Ответ теряется после того, как ход выполнения достиг 2 из 2. Ничто не возобновляет поток и не доставляет ответ повторно. | Перечитайте данные, чтобы узнать результат, или отправьте новый запрос с новым ID запроса. При записи передавайте ключ операции. | [Практическая работа с подписками, поток вызовов](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Их можно использовать вместе. В практической работе с подписками поток прослушивания остаётся открытым
пока вызывается инструмент, сообщающий о ходе выполнения, а клиент различает эти два
по `subscriptionId` и `progressToken`.

### Сбор и проверка трассировок

Каждая приведённая ниже трассировка сбоя получена при реальном запуске кода сервера из практических работ,
а не написана вручную. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) запускает
каждый сценарий в отдельном процессе Python, записывает все сообщения и внедряет
один сбой. Выполните `05-AdvancedTopics/mcp-realtimestreaming/traces`:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` повторно запускает обе практические работы и сравнивает новый захват с сохранёнными
тестовыми данными. Скрипт выводит `Checked 3 fixtures: a fresh capture of each lab matches.`
Запустите скрипт без `--check` чтобы перезаписать тестовые данные после изменения практической работы.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) читает только сохранённые тестовые данные, поэтому
не требует сети. В конце он выводит `Ran 19 tests` и `OK`, а каждый тест
имеет имя, отражающее проверяемое утверждение, например
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Каждый фрагмент сокращён до одной строки на сообщение:

- `->` — от клиента к серверу, `<-` — от сервера к клиенту, а `XX` — это сообщение сервера,
  которое тестовый ретранслятор отбросил.
- `#` Строки показывают, что увидело клиентское приложение, или шаг, выполненный в практической работе.
- Во фрагментах опущены `jsonrpc`, версия протокола `_meta` (для каждого запроса,
  информация о клиенте и возможности), подсказки кэша, TTL, временные метки задач,
  `isError: false`, содержимое `type`, а также `uri` и `mimeType` в результатах чтения ресурса. Также опущены
  и `server/discover` обмены. При этом сохранены `tools/list`
  и ID подписки. В тестовых данных `progressToken` есть все сообщения, а
  проверяет каждую строку фрагментов по ним. `test_readme_excerpts_come_from_the_fixtures`
  Трассировка сбоя: спроси позже

### Источник:

tasks-ask-again-later.json [захвачено в](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
практической работе Python с Tasks [через Streamable HTTP в памяти. Каждая пара](../mcp-tasks/solution/python/README.md)
и `->` — это один POST-запрос и его `<-` ответ HTTP. Alice и Bob — отдельные клиенты со своими токенами bearer,
поэтому каждый начинает с ID запроса 1, а
заменяет случайный ID задачи; в тестовых данных никогда не записывается `server/discover`. `<taskId>`
заголовок. `Authorization`
Что показывает эта трассировка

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

**дескриптор задачи не является учётными данными, а подтверждение отмены:** не означает, что работа завершена. Запрос Bob отклоняется, а задача Alice остаётся
в состоянии
до тех пор, пока последующий опрос не покажет `working` В ответе `cancelled`.

поле `tasks/get` описывает сам ответ, `resultType: "complete"` а
описывает задачу. Эти правила приведены в `status` спецификации Tasks
[Отмена задачи](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [«В случае успеха сервер](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  ОБЯЗАН **подтвердить запрос пустым** результатом». Наблюдаемый статус задачи
  МОЖЕТ "**оставаться** или иметь другое `working` (состояние, не являющееся конечным,
  после подтверждения». «Отмена — это) кооперативная операция
  **Запрос сигнализирует о намерении, а сервер решает,**: следует ли его выполнить и когда».
  Вопросы безопасности
- [«Серверы](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  ОБЯЗАНЫ **проводить проверки аутентификации и авторизации для каждого** запроса, связанного с задачей, чтобы убедиться, что клиент имеет право доступа к
  задаче».
  Опрос задачи
- [«Клиентам](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  СЛЕДУЕТ **сохранять ID задач в долговременном хранилище, чтобы опрос можно было** продолжить после сбоя или перезапуска».
  Для ошибки «Недопустимый или несуществующий

» в спецификации в разделе `taskId`ошибок протокола
[сказано: «Серверы](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
ОБЯЗАНЫ **возвращать эту ошибку для** », то есть `tasks/get`. В `-32602`спецификации не определена ошибка для задачи другого вызывающего клиента. Возврат той же
ошибки — это принятое в практической работе
`-32602` решение
[, поэтому вызывающий клиент не может](../mcp-tasks/README.md#practice-in-this-lab)узнать, существует ли чужая задача. Спецификация также позволяет клиенту прекратить
опрос после вызова
. Если результат важен, продолжайте `tasks/cancel`опрос: работа всё ещё может завершиться как
Трассировка сбоя: сообщи, когда изменится каталог `completed`.

### Источник:

subscriptions-catalog-changes.json
[захвачено в](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
практической работе с подписками [через потоки официального SDK в памяти; они передают те же сообщения, что и](../../03-GettingStarted/19-subscriptions/README.md)
stdio.
, и `A`, `writer`— это три подключения клиента к одному серверу и `B` одной доске. ID запросов назначены самим SDK, ничего не маскируется.
Что показывает эта трассировка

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

**новый поток прослушивания получает новый ID и новое:** подтверждение, но не пропущенное изменение. Клиент узнаёт об
изменении, только повторно прочитав доску, версия которой изменилась
`Missed during disconnect` с 0 на 1.
Эти правила приведены на странице

«Подписки»
[:](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
Подтверждение

- [«Сервер](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  ОБЯЗАН **отправить** как `notifications/subscriptions/acknowledged` первое сообщение с ID подписки в
  согласно `_meta` Аккуратное закрытие
  `io.modelcontextprotocol/subscriptionId`".
- [Транспорт, который закрывается без итогового результата, «указывает на](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  неожиданное отключение, которое клиент
  МОЖЕТ **считать поводом для** повторного подключения». Для stdio «клиент
  ОБЯЗАН **повторно отправить** для `subscriptions/listen` восстановления подписок — сервер не сохраняет состояние подписки
  при переподключении».
  На новом потоке пропущенное изменение не доставляется повторно, поэтому после

нового подтверждения клиент наверстывает отставание, перечитывая данные. В практической работе выполняется подписка на обновления одного
ресурса. Фильтры
, а также `toolsListChanged`, `promptsListChanged`используют тот же поток прослушивания, подтверждение и
`resourcesListChanged` механизм восстановления, но эта трассировка их не проверяет.
Трассировка сбоя: расскажи, как продвигается этот запрос

### Источник:

progress-request-status.json [захвачено в инструментах практической работы с подписками](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
и `import_tasks` через `add_task` те же потоки в памяти. У подключения
уже открыт поток прослушивания `C` . Ретранслятор отбрасывает два ответа:
`listen-1` результат после `import_tasks` обоих уведомлений о ходе выполнения и ответ на запрос с ключом
. Затем `add_task`односекундный тайм-аут сообщает
Что показывает эта трассировка `-32001`.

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

**ход выполнения достиг 2 из 2, но ответ так и не пришёл, поэтому»:** ответ потерян.
индикатор выполнения сообщал клиенту, что работа выполняется, но не чем она завершилась. Клиент
узнаёт об исходе импорта, прочитав ответ, и повторяет запись как новый запрос
(с ID 4, а не 3) с тем же ключом операции, которую сервер не применяет
дважды.

Эти правила взяты из спецификации:

- [Журнал изменений, крупное изменение 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Уведомления, относящиеся к запросу, например `notifications/progress` и
  `notifications/message` продолжают передаваться в потоке ответов того
  запроса, к которому они относятся, а не в `subscriptions/listen` потоке».
- [Журнал изменений, крупное изменение 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «При обрыве потока ответов теряется выполняющийся запрос; клиенты **ДОЛЖНЫ**
  отправить его повторно как новый запрос с новым идентификатором запроса».
- [Ход выполнения](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  «Уведомления о ходе выполнения **ДОЛЖНЫ** прекращаться после завершения».
- [Отмена](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  при передаче через stdio: «Клиент **ДОЛЖЕН** отправить `notifications/cancelled`
  уведомление со ссылкой на идентификатор запроса». При использовании Streamable HTTP «закрытие
  потока ответов SSE служит сигналом отмены».

В этих потоках в памяти, как и при передаче через stdio, обновление прослушивания и ход выполнения используют
один канал; `subscriptionId` а `progressToken` разделяются. При использовании
Streamable HTTP ход выполнения передавался бы в `tools/call` собственном потоке SSE
ответа на POST-запрос. `-32001` — это код обработки тайм-аута в Python SDK, а не ошибка спецификации:
в журнале изменений оставлено, что `-32000` должно быть `-32019` определено реализацией. Аргумент
`operation_key` — инженерная практика этой лабораторной работы, а не особенность
протокола; см. [вспомогательные средства обеспечения надёжности](../../08-BestPractices/reliability-sidecars/README.md).

## Подключение Kafka или Pulsar за инструментом

Оставьте стандартный сервер MCP общедоступным интерфейсом, а внутри используйте
потребителя Kafka. Определите для топика/авторизацию разделов,
владение группами потребителей, фиксацию смещений и обработку дубликатов. Для Pulsar
определите тип подписки, подтверждения, отрицательные подтверждения и
политику повторной доставки. Не позволяйте модели указывать топик или подписку, чтобы обойти
список разрешённых значений.

Ограничивайте внутренние очереди и используйте обратное давление вместо неограниченного расхода памяти.
Передавайте сроки и отмену, а при очистке
жизненного цикла закрывайте потребителей. Отделяйте подтверждение получения от успешной обработки.
Фиксируйте безопасную контрольную точку только после выполнения инварианта приложения.
Ни MCP, ни брокер сами по себе не обеспечивают семантику «ровно один раз» для побочного эффекта.

Для IoT используйте время события и учитывайте запоздалые показания. При принятии финансовых или операционных
решений не приравнивайте низкую задержку к достоверности; определите правила обработки устаревших данных и
событий, пришедших не по порядку. Для аналитики разделяйте нагрузки повторного воспроизведения/и обратного заполнения
и защищайте общие квоты.

## Проверка и ограничения доказательств

Замените генератор синтетических наблюдений на управляемый вами брокер, сохранив
ограниченный интерфейс инструмента. Проверьте дублирующиеся события и события не по порядку, сбой потребителя,
истёкший курсор, отмену и заполненную внутреннюю очередь. Измеряйте
как задержку событий от источника до получателя, так и задержку запросов.

Локальный пример проверяет границу MCP; он не демонстрирует работу с реальными
Kafka/или Pulsar, надёжное повторное воспроизведение, развёртывание в облаке, пропускную способность или
полноценную платформу обработки событий. Проверяйте это на выделенных брокерах.

В трассировках сбоев используются транспортные механизмы в памяти и фальшивые часы. Они не показывают
реальный обрыв сети, прерывание потока ответов Streamable HTTP посреди передачи
хода выполнения в лабораторной работе# C Tasks.

## Проверка и итоги

Является ли поток хода выполнения одного вызова инструмента долговечной подпиской на брокер?
Нет. Он относится к этому запросу; долговременное воспроизведение и контрольные точки — отдельные
задачи приложения и брокера. Локальный пример обрабатывает ограниченную
порцию синтетических данных, а не события в реальном времени.

Сервер подтвердил получение вашего `tasks/cancel`. Остановилась ли работа? Не
обязательно. Отмена выполняется по согласованию, поэтому продолжайте опрашивать сервер, если важен результат. А если поток прослушивания прервётся, начните слушать снова и перечитайте данные: новый
поток не воспроизведёт то, что вы пропустили.
‌

## Что дальше

**Предыдущая тема:** [поиск в интернете](../web-search-mcp/README.md) ·
**Следующая тема:** [поиск в интернете в реальном времени](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->