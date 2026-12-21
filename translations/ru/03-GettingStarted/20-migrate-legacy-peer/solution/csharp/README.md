# Перенесите ноябрьский узел с помощью C# SDK

> Этот урок рассчитан на [спецификацию MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Запустите те же зафиксированные старые и новые узлы MCP, что и в
[решении на Python](../python/README.md) с официальным# SDK для C,
`ModelContextProtocol` версии 2.4.1, и докажите по обмену данными, какая ревизия использовалась. Сначала прочитайте
Прочитайте [обзор урока](../../README.md) и [карточку# для C](../../cards/csharp.md)
сначала.

Самостоятельный тест отвечает на те же вопросы для C,# на которые отвечают тесты Python
для Python:

- Подключается ли клиент к версии 2026-07-28 без `initialize` рукопожатия?
- Переходит ли он на версию 2025-11-25 только при вашем разрешении?
- Громко ли сообщается о незаметном откате?
- Различаются ли состояния «не поддерживается» и «ошибка»?

## Предварительные требования

- **.NET SDK версии 10.0.404.** Проект рассчитан на `net10.0`.
- **Python версии 3.10 или новее** в вашей `PATH` среде как `python`. В CI используется версия 3.13.17. Для узлов
  используется только стандартная библиотека Python, поэтому устанавливать ничего
  через pip не нужно. Чтобы использовать другой интерпретатор, задайте переменную `PYTHON` среды,
  например `$env:PYTHON = "py"`.

Единственный пакет NuGet — `ModelContextProtocol` версии 2.4.1. После установки `dotnet restore`,
для самостоятельного теста интернет не нужен: все узлы запускаются на вашем компьютере, а HTTP-узел
прослушивает порт `127.0.0.1`.

## Содержимое этой папки

| Файл | Назначение |
| --- | --- |
| `MigrationLab.csproj` | Консольное приложение. Предупреждения считаются ошибками. |
| `Program.cs` | Точка входа. Запускает самостоятельный тест. `--trace-dir <folder>` также записывает трассировку в формате JSON Lines для каждого сценария. |
| `SelfTest.cs` | Семь проверок. Для каждой выводится `PASS` или `FAIL` ; если хотя бы одна проверка не пройдена, программа завершается с кодом 1. |
| `LabPolicy.cs` | Правила лабораторной работы поверх SDK: `ProveRevision`, `RequireModern` защита трассировки, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`и небольшой `outputSchema` проверяющий модуль. |
| `Wire.cs` | Средства записи и средства запуска узлов. |

Копии узлов не создаются. Самостоятельный тест запускает зафиксированные узлы в
[`../python`](../python/README.md) с `python`, поэтому все языки обмениваются
одинаковыми байтами:

| Узел | Используется как |
| --- | --- |
| `auth_error_peer.py` | Современный узел: строгий сервер версии 2026-07-28. С `WEATHER_TOKEN=let-me-in`, `get_forecast` работает. Без него вызов завершается ошибкой `-32010`. `--guard-discover` также отклоняет пробный запрос. |
| `legacy_peer.py` | Зафиксированный сервер версии 2025-11-25. `--discover-error` определяет, как он отвечает `server/discover`. |
| `broken_peer.py` | Неотвечающий узел (`--mode silent`) или записывающий не-JSON (`--mode garbage`). |
| `http_peer.py` | Зафиксированный сервер Streamable HTTP версии 2025-11-25, который отвечает `server/discover` кодом 400, 401 или 403. |

## Запуск

Из корневой папки репозитория:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Ожидаемый вывод. В первой строке указан полный путь на вашем компьютере, а значения
времени могут отличаться:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

Выполнение занимает около 10 секунд, в основном на запуск процессов Python. Время каждого ожидания
ограничено: для неотвечающих узлов тайм-аут пробного запроса составляет 0,5 секунды, ошибки мёртвых узлов обнаруживаются
в течение 6 секунд, а для каждого сценария установлен 30-секундный предел.

Чтобы сохранить трассировки обмена данными, укажите папку:

```powershell
dotnet run --no-build -- --trace-dir traces
```

В каждом файле содержится по одному объекту JSON на сообщение, с `seq`, `dir`
(`client->server` или `server->client`), кодом состояния HTTP для сценариев HTTP,
и JSON-RPC `message`. Трассировки C# не добавляются в репозиторий, поскольку при каждом запуске
проверяются одни и те же факты. Когда закончите, удалите папку.

## Как записывается обмен данными

SDK сам не записывает обмен данными, поэтому лабораторная работа ведёт запись на уровне ниже клиента:

- **stdio.** `RecordingClientTransport` оборачивает `StdioClientTransport`. Он
  записывает каждое `JsonRpcMessage` сообщение, отправленное клиентом, и каждое сообщение, которое SDK
  считывает в ответ.
- **HTTP.** `RecordingHandler`, средство `DelegatingHandler` в `HttpClient` котором
  `HttpClientTransport` отправляет запросы, записывает тело каждого запроса и
  код состояния и тело ответа.

`ProveRevision` затем определяет эпоху только по этим сообщениям. Успешный
`initialize` доказывает использование устаревшего протокола. Успешный `server/discover`, за которым следуют только
запросы, содержащие `io.modelcontextprotocol/protocolVersion` в `_meta`,
доказывает использование современного протокола. Всё остальное не является доказательством.

Сокращённая трассировка для современного протокола. Запрос `initialize` не отправляется, и каждый запрос
содержит версию:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Трассировка отката при взаимодействии с `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Что доказывает каждая проверка

Правила, выделенные **полужирным** , цитируют спецификацию. Строки, помеченные как *практика,* описывают инженерные решения
этой лабораторной работы, а не требования спецификации.

| Проверка | Что она доказывает | Правило |
| --- | --- | --- |
| 1. Современный узел, без `initialize` | При наличии `ProtocolVersion` клиент согласует версию 2026-07-28 с `null`, используя `auth_error_peer.py`. Обмен данными в точности соответствует `server/discover`, `tools/list`, `tools/call`. Каждый запрос содержит версию в `_meta`. `structuredContent` совпадает с `outputSchema`, а `RequireModern` проходит проверку. | Клиент, поддерживающий обе эпохи, **СЛЕДУЕТ** выполнить пробный запрос с помощью `server/discover` до отправки любого другого запроса ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Откат при подключении к старому узлу | `-32601`, `-32602`, а `-32000` при пробном запросе в обоих случаях приводят к `initialize`. `NegotiatedProtocolVersion` продолжает `2025-11-25`, `get_forecast` работать, `ProveRevision` указывает на устаревший протокол и `RequireModern` выбрасывает `SilentDowngradeException`. Пустой результат `{}` выбрасывает исключение и не отправляет `JsonException` ни одного `initialize`. | Откат **НЕ ДОЛЖЕН** зависеть от конкретного кода ошибки ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Клиент с зафиксированной версией отклоняет понижение версии | При наличии `ProtocolVersion = "2026-07-28"`клиент выбрасывает исключение `McpException` («не поддерживает запрошенную версию протокола '2026-07-28'») после пробного запроса и до `initialize`. В обмене данными есть только `server/discover`, поэтому доказательств недостаточно. | Клиент, поддерживающий только современную версию, **СЛЕДУЕТ** сначала выполнить пробный запрос, чтобы ошибка была предсказуемой и «показывала пользователю, как её устранить» ([версионирования](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Время ожидания для неотвечающих и мёртвых узлов ограничено | Узел, игнорирующий пробный запрос, получает `notifications/cancelled` после `DiscoverProbeTimeout`0,5-секундного ожидания, затем `initialize`, после чего используется версия 2025-11-25. Клиент с зафиксированной версией завершает работу с тем же узлом ошибкой `McpException`. Мёртвый узел, не отвечающий или отправляющий некорректные данные, приводит к ошибке `TimeoutException` в течение 6 секунд, а его трассировка не считается доказательством. | Серверы устаревшей версии отвечают «ошибками, определяемыми реализацией, (обычно `-32601` или `-32602`) либо вовсе не отвечают» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Ограничение в 6 секунд — это *практическое решение*. |
| 5. Проверка подлинности не определяет эпоху | При работе по HTTP коды 401 и 403 на пробный запрос приводят к исключению `HttpRequestException`, отправляется только `server/discover` . Пустой ответ 400 приводит к откату на версию 2025-11-25, а клиент с зафиксированной версией отклоняет его. При работе через stdio SDK отвечает на `-32010` пробный запрос отправкой `initialize`. `LabPolicy.ConnectAsync` блокирует его `initialize` до отправки по сети, но позволяет `-32601` узлу перейти на устаревший протокол. | Клиент, поддерживающий обе эпохи, **МОЖЕТ** сначала отправить запрос для современной версии, а при `400 Bad Request` нём **СЛЕДУЕТ** проверить тело ответа ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). Ответы 401 и 403 связаны с [авторизацией](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), а не с версионированием. Отказ от отката после `-32010` — это *практическое решение*: этой лабораторной работы, намеренно отступающее от буквального текста спецификации. |
| 6. «Не поддерживается» — не то же самое, что «ошибка» | При работе со старым узлом `resources` не поддерживается, поскольку `ServerCapabilities.Resources` — это `null`, и `resources/list` не отправляется. `get_alerts` не поддерживается, поскольку `tools/list` не содержит его, и `tools/call` не отправляется. Вызов `get_forecast` без токена завершается ошибкой `-32010`, и клиент остаётся на версии 2026-07-28; никакой `initialize`. | *практика.* «Не поддерживается» означает, что нужно выбрать другой путь. Ошибка означает, что нужно разобраться в проблеме. |
| 7. Негативный сценарий для схемы вывода | При наличии `--bad-output`оба узла возвращают `"temperature_c": "warm"` и не возвращают `conditions`. `CallToolAsync` в обоих случаях возвращает этот результат без ошибки. `TryToolAsync` проверяет его на соответствие `outputSchema` и сообщает `failed`. | Серверы **ДОЛЖНЫ** возвращать структурированные результаты, соответствующие схеме вывода, а клиентам **СЛЕДУЕТ** проверять их ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Каждая проверка завершается ошибкой по правильной причине. Когда проверка разрешений в
`RefusePermissionDowngrade` и проверка схемы были отключены, проверки 5 и 7
завершились ошибкой, а программа завершилась с кодом 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Поведение SDK 2.4.1

Это поведение следует из приведённых выше запусков и из
[`McpClientImpl.cs` в версии v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Самостоятельный тест проверяет каждое из этих свойств, поэтому любое изменение поведения SDK приведёт к ошибке при
выполнении.

- **При любой ошибке JSON-RPC на пробный запрос выполняется откат,,** кроме ошибок `-32020`, `-32021`,
  и `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Это относится и к `-32010`. SDK не обрабатывает ошибку разрешений как особый случай,
  поэтому лабораторная работа оборачивает `ConnectAsync`.
- **При кодах HTTP 400 и 404 выполняется откат. Для остальных кодов состояния — нет**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Ответ 401 или 403 приводит к `HttpRequestException`, поэтому при работе по HTTP SDK
  уже отказывается считать ошибку разрешений указанием на эпоху.
- **Тайм-аут пробного запроса приводит к откату**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Клиент также отправляет `notifications/cancelled` для пробного запроса.
- **Клиент с зафиксированной версией всё равно выполняет пробный запрос,,** а затем выбрасывает исключение `McpException` до
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  В сообщении говорится, что сервер «похоже, требует рукопожатия initialize»,
  даже если пробный запрос был отклонён с ошибкой `-32010`. Чтобы найти
  истинную причину, изучите трассировку.
- **Пустой результат discover не служит сигналом для отката.** `{}` выбрасывает исключение
  `JsonException` из-за отсутствия обязательных `DiscoverResult` элементов. В таблице stdio в
  уроке «результат, который не является `DiscoverResult`» трактуется как
  устаревший протокол, и лабораторная работа на Python выполняет откат. Клиент C# вместо этого громко сообщает об ошибке.
- **Клиент не проверяет `structuredContent`.** `CallToolAsync`
  возвращаемое содержимое, которое нарушает `outputSchema` без ошибки. Проверьте его
  самостоятельно, как `TryToolAsync` это и делает.
- **Средство чтения stdio отбрасывает строки, которые не являются JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Узел, отправляющий мусор, выглядит так же, как молчащий, а средство записи
  не видит эти строки, поскольку находится над уровнем парсера.

`SchemaCheck` в `LabPolicy.cs` охватывает только ключевые слова, используемые в схемах лабораторной среды:
`type`, `enum`, `required`, `properties`, `items`, и `false` схему. В
рабочей среде используйте полноценный валидатор JSON Schema 2020-12.

## НЕ ПРОВЕРЕНО

Эти случаи не проверяются, поэтому в этом README ничего не утверждается о них, кроме
того, что говорит исходный код SDK:

- **`-32022` при наличии общей версии или при отсутствии общей версии.** Имитационные
  узлы поддерживают только одну актуальную версию, поэтому не могут запустить предусмотренный SDK
  механизм повторной попытки
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` и `-32021` при пробном запросе.** Ни один имитационный узел их не отправляет. Исходный код
  повторно выбрасывает обе ошибки, не используя запасной вариант
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, перенаправления и тайм-ауты HTTP.** `http_peer.py` только
  возвращает ответы 400, 401 и 403.
- **Linux и macOS.** Самопроверка прошла только в Windows. CI запускает её в
  `ubuntu-24.04`, что пока не проверялось для этого проекта.
- **Холодные запуски.** Отвечающие узлы получают 10-секундный
  `DiscoverProbeTimeout`, как [C# карточка](../../cards/csharp.md) указывает.
  Самопроверка не измерялась на загруженном агенте сборки.
- **OAuth и `subscriptions/listen`.** Лабораторная среда не охватывает ни то ни другое.

Вернуться к обзору [урока](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->