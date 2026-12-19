# Упражнение с устаревшим узлом на Java

> Этот урок посвящен [спецификации MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Это версия на Java упражнения урока с устаревшим и/современным узлами. Вы
подключите официальный
[SDK MCP для Java 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
к тем же зафиксированным узлам, которые использует [решение на Python](../python/README.md) ,
а затем докажете по данным обмена, какая версия протокола использовалась. Рассматриваются только основные возможности
для Java нет упражнений с расширениями.

В SDK Java 2.2.0 нет автоматического отката. Его современный клиент
(`io.modelcontextprotocol.modern.client`) работает только с версией 2026-07-28 и никогда не
отправляет `initialize`. Его устаревший клиент (`io.modelcontextprotocol.client`)
работает с версиями 2025 года и всегда начинает с `initialize`. Ни один из них
не переключается на другой. Поэтому в этом решении понижение версии выполняется явно,
по выбору, а тесты показывают, что клиент, которому требуется версия 2026-07-28,
явно завершается с ошибкой при подключении к старому узлу, вместо того чтобы незаметно работать с версией 2025-11-25.

Сначала прочитайте [урок](../../README.md) и
[карточку миграции на Java](../../cards/java.md) . В них объясняются правила, которые проверяет этот
набор тестов.

## Предварительные требования

- Temurin JDK 25 (проверено на версии 25.0.5.1+2) и Maven 3.9.x (проверено на версии
  3.9.11).
- Python 3.10 или новее в вашей `PATH` с именем `python`. Для узлов используется только стандартная библиотека Python, поэтому устанавливать для них ничего не нужно. Если ваш
  интерпретатор называется иначе, задайте
  переменную среды `PYTHON` например
  например `$env:PYTHON = "python3"`.

В проекте зафиксирована версия `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 для журналов и JUnit 6.1.3.

## Запуск тестов

Из этой папки:

```powershell
mvn -B -ntp verify
```

Ожидайте `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` и
`BUILD SUCCESS` примерно через 20 секунд. Каждый тест запускает собственный процесс узла
и останавливает его по завершении теста. Чтобы запустить один класс, добавьте
`-Dtest=SilentDowngradeTest`.

При запуске также намеренно выводятся некоторые строки журнала SDK. Это ожидаемо:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: устаревший узел ответил на пробный запрос с помощью `{}`.
- `Ignoring a malformed message from the server` и
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  узел с мусорными данными, каким его увидели сначала современный, а затем устаревший транспорт.
- `Tool call result validation failed`: устаревший клиент отклоняет
  `--bad-output`.
- `MCP server process failed with code 1`: Windows сообщает этот код завершения
  при остановке узла устаревшим клиентом.

## Как работает набор тестов

В набор не входит сервер MCP. Тесты запускают узлы Python
из `../python` с помощью `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Узел | Описание |
| --- | --- |
| `auth_error_peer.py` | Строгий stdio-сервер версии 2026-07-28. `get_forecast` требует `WEATHER_TOKEN=let-me-in`; в противном случае он возвращает `-32010`. Он отвечает `initialize` с помощью `-32022`. С токеном это современный узел. |
| `legacy_peer.py` | Зафиксированный stdio-сервер версии 2025-11-25. `--discover-error` выбирает, как ответить `server/discover`: `-32601`, `-32602`, `-32000`, `{}`или промолчать. |
| `broken_peer.py` | Неактивный узел, который молчит или отправляет мусор. |
| `http_peer.py` | Зафиксированный Streamable HTTP-сервер версии 2025-11-25, который отвечает `server/discover` кодом 400, 401 или 403. |
<!-- markdownlint-enable MD013 -->

Классы в `src/main/java/com/microsoft/mcp/sample/migration` выполняют
работу лабораторной:

- `Negotiator` задает политику подключения. Он выполняет пробный запрос с помощью `server/discover`
  современного клиента и определяет эпоху по ответу. Он переходит
  к устаревшему клиенту только если `Options.allowLegacy()` имеет значение true.
  `Options.strict()` никогда не выполняет откат.
- `RecordingTransport` и `RecordingLegacyTransport` оборачивают собственные
  транспорты SDK и записывают каждое сообщение JSON-RPC в одну трассировку `WireTrace`.
- `RevisionProof.prove()` определяет по одной только трассировке, какая версия использовалась.
  `requireModern()` выдает исключение `SilentDowngrade` если в трассировке нет
  успешного `server/discover` и каждый последующий запрос не содержал `2026-07-28`
  в `_meta`. Используйте это как защиту в CI.
- `Exercise.tryTool()` и `tryResources()` возвращают `Outcome`:
  `unsupported` если узел не объявляет возможность или не перечисляет инструмент
  (ничего не отправляется), `failed` если запрос был отправлен и завершился ошибкой, либо `ok`.
- `NegotiationException` имеет по одному подклассу для каждого результата политики:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, и `SilentDowngrade`. Тесты проверяют тип, а не только
  то, что что-то завершилось с ошибкой.

### Как записываются данные обмена

Оба клиента SDK принимают транспорт, который вы создаете и передаете им. У современного клиента
`McpClientTransport` есть один метод — `exchange()`, поэтому `RecordingTransport`
записывает каждый запрос, прежде чем передать его настоящему транспорту, а
записывает каждое полученное сообщение. `RecordingLegacyTransport` делает
то же самое для устаревшего клиента `sendMessage()` и `connect()` методов.

Каждое сообщение, отправленное клиентом, проходит через оболочку, поэтому список отправленных
методов полон. Когда тест проверяет, что клиент отправил ровно
`server/discover`, `tools/list`и `tools/call`, это доказывает, что никакой запрос
`initialize` не отправлялся. Узлу не нужно этому содействовать.

## Что доказывает каждый тест

Имена тестов показаны в виде `Class.method`. Каждый класс соответствует классу Python
в [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) имя которого заканчивается на
`Tests` вместо `Test`. Например, `StdioCompatibilityTest` соответствует
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Тест | Что он доказывает | Правило |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | При подключении к современному узлу строгий клиент согласует версию `2026-07-28`. Клиент отправляет ровно `server/discover`, `tools/list`, `tools/call`, поэтому никакой запрос `initialize`. `structuredContent` не соответствует `outputSchema`, и тест `requireModern()` проходит. | Клиент, поддерживающий обе эпохи, "**ДОЛЖЕН** выполнить пробный запрос с помощью `server/discover` прежде чем отправлять любой другой запрос» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Клиент `-32022` который перечисляет `2026-07-28` заставляет SDK повторить запрос `server/discover` один раз. Результат — современная версия, без отката, даже если устаревший режим разрешен. Используется имитация транспорта. | «Клиент **ДОЛЖЕН** выбрать взаимно поддерживаемую версию из `supported` списка и повторить запрос» ([управление версиями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Клиент `-32022` который перечисляет только `2099-01-01` выдает исключение `NoMutualVersion`, даже если устаревший режим разрешен. Используется имитация транспорта. | Управление версиями: «или сообщить пользователю об ошибке, если совместимой версии нет»; stdio: «Не **следует** выполнять откат к версии `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` и `-32021` выдавать исключение `ModernPeer`. Используется имитация транспорта. | «распознанная ошибка JSON-RPC современного типа ... указывает на современный сервер» ([управление версиями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, и `{}` все выполняют откат к версии `initialize` при `2025-11-25` если устаревший режим разрешен. Трассировка `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, а `requireModern()` отклоняет это как `legacy`. | «Откат **НЕ ДОЛЖЕН** зависеть от одного конкретного кода ошибки» (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Отсутствие ответа в течение 1-секундного времени ожидания пробного запроса приводит к откату, если он разрешен. Строгий клиент вместо этого выдает `DowngradeRefused` («нет ответа на server/discover в течение 1 с») вместо этого. | «не отвечает в течение разумного времени ожидания: сервер устаревший» (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Молчаливый узел или узел с мусорными данными вызывает исключение `PeerUnavailable` в течение 7 секунд, даже после отката. Трассировка остается `unproven`. | Практика: ограничивайте время ожидания каждой операции |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Строгий клиент при подключении к `legacy_peer` (`-32601` и `-32000`) выдает исключение `DowngradeRefused` с сообщением «server/discover завершился ошибкой с кодом -32601 (Метод не найден). Узел может быть сервером версии 2025-11-25, но этому клиенту требуется версия 2026-07-28, и он не будет выполнять откат к initialize». Был отправлен только запрос `server/discover` . | Современный клиент и устаревший сервер: «В stdio клиенты **ДОЛЖНЫ** сначала отправлять `server/discover` чтобы ошибка возникала детерминированно; затем клиент показывает пользователю понятное сообщение об ошибке» ([управление версиями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Обычный современный клиент без пробного запроса отправляет `tools/call` в `legacy_peer`. Узел обрабатывает его по правилам версии 2025 года, и SDK возвращает прогноз без ошибки. Только `requireModern()` замечает: «трассировка показывает непроверенное состояние: запросы получили ответы, но не удалось выполнить handshake или discovery». | «выполнение пробного запроса по-прежнему **РЕКОМЕНДУЕТСЯ**: некоторые устаревшие серверы ... могли бы обработать метод с неоднозначной эпохой (например `tools/call`) по правилам устаревшего режима» (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Устаревший клиент SDK отправляет `initialize` и `notifications/initialized` и получает `2025-11-25`Версия 2025 доступна, только если выбрать этот пакет. `requireModern()` по-прежнему отклоняет трассировку как `legacy`. | Практика: сделайте понижение версии явным выбором |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Трассировка, в которой успешно прошли и `server/discover` и `initialize` доказывает `conflict`, а `requireModern()` отклоняет ее. | Практика: проверка трассировки в лабораторной работе |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` при пробном запросе (`--guard-discover`) выдает исключение `PermissionDenied`, даже если устаревший режим разрешен. | Намеренное отступление лабораторной работы от буквального текста спецификации; см. [Решите, когда выполнять откат](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Без токена эпоха остается современной, а `get_forecast` остается `failed` сообщением «JSON-RPC error -32010: Permission denied: set WEATHER_TOKEN". `requireModern()` тоже проходит. | Практика: исправляйте учетные данные, а не выполняйте откат |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Ответы HTTP 401 и 403 на пробный запрос вызывают исключение `PermissionDenied`, и отправляется только `server/discover` . SDK сохраняет `McpHttpStatusException` вызов `WWW-Authenticate` проверки подлинности (`resource_metadata=` или `insufficient_scope`). | Практика: ответы 401 и 403 связаны с [авторизацией](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), а не с управлением версиями |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Пустой ответ 400 заставляет строгий клиент выбросить исключение `DowngradeRefused`. Если разрешён legacy, устаревший HTTP-клиент переключается на тот же URL, и `get_forecast` работает вообще без учётных данных. Поэтому переключение включается явно. | «Для `400 Bad Request`, клиент **ДОЛЖЕН** проверить тело ответа перед переключением»; «Если тело пусто или это не распознанная современная ошибка JSON-RPC, переключиться на `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Допустимое значение `structuredContent` допустимо `ok` в обеих эпохах. | «Серверы **ДОЛЖНЫ** предоставлять структурированные результаты, соответствующие этой схеме» ([инструменты](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | С `--bad-output`, современный клиент возвращает некорректные данные без проверки, поэтому `Exercise` проверяет их и сообщает об ошибке `failed` («Некорректное структурированное содержимое: ...»). Устаревший клиент отклоняет его сам («Не удалось проверить результат вызова инструмента»). Некорректные данные передаются по сети, значит, инструмент действительно выполнился. | «Клиенты **ДОЛЖНЫ** проверять структурированные результаты на соответствие этой схеме» (инструменты) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | В обеих эпохах `resources` и `get_alerts` инструмент `unsupported`. После подключения отправляется только запрос `tools/list`; ни `resources/list` ни `tools/call` не отправляется. | Практический вывод: для неподдерживаемого и неудачного случаев нужны разные исправления; см. [Неподдерживаемое — не значит неудачное](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Проверка трассировки Java согласуется с Python для протоколов, рассмотренных в `../python/traces`: `before` находится `legacy` в `2025-11-25`, `after` проходит `requireModern()` без `initialize`, а `fallback` находится `legacy` после `-32601` ответа на пробный запрос. | Практический вывод: проверьте каждый язык на одном протоколе |
<!-- markdownlint-enable MD013 -->

## Наблюдаемое поведение SDK

Это результаты тестовых запусков от 2026-12-05 с Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 и Python 3.13.14 в Windows.

- **Автоматического переключения нет.** Современный клиент никогда не отправляет `initialize`, и изменить список его версий нельзя: метод
  вызова сборщика `protocolVersions()` имеет модификатор package-private
  имеет модификатор package-private (`McpClient.java` L165), а список по умолчанию содержит
  `[2026-07-28]` (L91). Устаревший клиент всегда отправляет `initialize`. Чтобы
  поддерживать обе эпохи, код выбирает клиент, как это `Negotiator` и делает.
- **Автоматического пробного запроса нет.** Современный клиент вызывает `server/discover` только если
  вы вызываете `discover()`. Без этого вызов старого узла может пройти
  незаметно, как `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` и показывает.
- **Отсутствие `resultType` считается `complete`.** В ответе 2025 года нет
  `resultType`, и современный клиент принимает его. В
  [README к уроку 18 по Java](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  описывается тот же пробел.
- **Ответ `{}` декодируется как `DiscoverResult`.** SDK подставляет значения по умолчанию
  и записывает предупреждение в журнал. `Negotiator` проверяет исходный ответ на наличие
  `supportedVersions`, поэтому `{}` считается legacy.
- **Современный клиент не проверяет `outputSchema`.** `Exercise` проверяет
  `structuredContent` с помощью собственной `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Устаревший клиент проверяет `outputSchema`** при включении
  `enableCallToolSchemaCaching(true)`. Затем он выбрасывает исключение
  `IllegalArgumentException` («Не удалось проверить результат вызова инструмента»). При
  включённом кэшировании он также отправляет `tools/list` внутри `initialize()`, поэтому
  трассировка переключения заканчивается на `tools/list`.
- **`-32022` повторяется один раз** с первой версией клиента, которая
  содержится в списке `supported` ошибки. В противном случае клиент выбрасывает исключение
  `McpException`. `-32021` поступает как `McpMissingClientCapabilityException`,
  подкласс `McpException`.
- **Ошибки HTTP сохраняют подробности.** `McpHttpStatusException` содержит
  `statusCode()`, `headers()`, и `body()`, поэтому можно прочитать
  `WWW-Authenticate` данные для проверки и запустить процесс аутентификации.
- **Современный транспорт stdio отбрасывает строки, не являющиеся JSON-RPC**, поэтому
  некорректно работающий узел выглядит молчащим: пробный запрос заканчивается на
  `McpTimeoutException`.
- **При переключении stdio узел запускается заново.** У клиентов нет общего
  транспорта, поэтому устаревший клиент запускает новый процесс. При работе через HTTP он
  повторно использует URL.

## Ожидаемо не поддерживается

Это функции, которых нет в Java SDK 2.2.0. Тесты считают их
ожидаемыми, а не ошибками:

- **Автоматический режим для обеих эпох.** У Python `mode="auto"` и TypeScript
  `versionNegotiation: { mode: 'auto' }` нет аналога в Java;
  подтверждение приведено в разделе [«Наблюдаемое поведение SDK»](#observed-sdk-behavior). Поэтому
  у Python `test_sdk_auto_mode_downgrades_on_a_bare_401` нет аналога в Java
  : автоматического режима для перехода на устаревшую версию нет.
- **Выбор версии протокола в современном клиенте.**
- **Проверка схемы вывода в современном клиенте.** `Exercise` это делает.
- **Отклонение отсутствующего `resultType`.** В декодированном результате не указано
  отсутствовало ли поле, поэтому проверка трассировки — единственный способ это проверить.
- **Расширения, в том числе Tasks.** См.
  [карточку](../../cards/java.md#tier-and-extensions).

## Официальный SDK, а не LangChain4j

В этом наборе тестов используется `io.modelcontextprotocol.sdk:mcp`, официальный Java SDK на
в [списке SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j — не
официальный MCP SDK, а пример LangChain4j не подтверждает соответствие требованиям от 2026-07-28.
Spring AI 2.1.0 построен на официальном SDK, но использует устаревший протокол,
если не задать `protocol: MODERN`; см.
[карточку](../../cards/java.md#choose-the-library).

## НЕ ПРОВЕРЕНО

- **Пример CI.** Папка зарегистрирована в `.github/samples.json`, и
  `python .github/scripts/samples_ci.py --run` локально прошли (19 тестов).
  Пока это не запускалось в GitHub Actions. Для запуска узлов заданию Maven на
  агенте понадобится Python.
- **macOS и Linux.** Запуск выполнялся только в Windows. Узлы и тайм-ауты не
  зависят от ОС, но строки журнала могут отличаться.
- **Spring AI `protocol: MODERN`.** В наборе тестов используется SDK напрямую.
- **`-32022`, `-32020`, и `-32021` от реального узла.** Ни один подготовленный узел не отправляет
  их, поэтому в этих тестах используется транспорт-заглушка.
- **HTTP 5xx, 405, 3xx и тайм-ауты HTTP.** `Negotiator` считает их
  сбоем (`PeerUnavailable`), но ни один подготовленный узел их не отправляет, поэтому ни один тест
  их не охватывает.
- **Некорректная строка в трассировке.** Современный транспорт stdio отбрасывает её
  до того, как её `RecordingTransport` увидит, поэтому в трассировке её не видно.
- **`modern_peer.py`.** Для этого нужен Python SDK. В этом наборе тестов используется
  стандартная библиотека `auth_error_peer.py` с токеном в роли современного узла, поэтому
  для Python ничего устанавливать не нужно.
- **Другие проверки Python.** `RegistrationTests` проверяют регистрацию
  `x-mcp-header` сервера Python и
  `test_fresh_captures_match_the_committed_traces` повторно записывают протоколы
  с помощью Python SDK. В этом наборе тестируются только клиенты, и этих проверок здесь нет.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->