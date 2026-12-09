# Упражнение с устаревшим узлом на Java

> Этот урок посвящён [спецификации MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Это версия упражнения с устаревшим и современным узлами из урока на Java. Вы
подключаете официальный
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
к тем же неизменяемым узлам, которые использует [решение на Python](../python/README.md),
а затем по обмену данными доказываете, какая версия протокола работала. Рассматриваются
только основные возможности. Упражнений на расширения для Java нет.

В Java SDK 2.2.0 нет автоматического отката. Современный клиент
(`io.modelcontextprotocol.modern.client`) поддерживает только 2026-07-28 и никогда
не отправляет `initialize`. Устаревший клиент (`io.modelcontextprotocol.client`)
поддерживает версии 2025 года и всегда начинает с `initialize`. Ни один из них
не переключается на другой. Поэтому в этом решении понижение версии выполняется явно,
по выбору пользователя, а тесты показывают, что клиент, которому требуется 2026-07-28,
явно сообщает об ошибке при подключении к старому узлу, а не незаметно работает с 2025-11-25.

Сначала прочитайте [урок](../../README.md) и
[памятку по миграции на Java](../../cards/java.md). В них объясняются правила, которые
проверяет этот набор тестов.

## Предварительные требования

- Temurin JDK 25 (проверено с версией 25.0.5.1+2) и Maven 3.9.x (проверено с
  версией 3.9.11).
- Python 3.10 или новее в вашем `PATH` под именем `python`. Узлы используют только
  стандартную библиотеку Python, поэтому для них ничего устанавливать не нужно. Если у вашего
  интерпретатора другое имя, задайте переменную окружения `PYTHON`, например
  `$env:PYTHON = "python3"`.

В проекте зафиксированы версии `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 для журналирования и JUnit 6.1.3.

## Запуск тестов

Из этой папки:

```powershell
mvn -B -ntp verify
```

Ожидайте `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` и
`BUILD SUCCESS` примерно через 20 секунд. Каждый тест запускает отдельный процесс узла
и останавливает его по завершении теста. Чтобы запустить один класс, добавьте
`-Dtest=SilentDowngradeTest`.

При запуске также намеренно выводятся некоторые строки журнала SDK. Это ожидаемо:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: устаревший узел ответил на пробный запрос с помощью `{}`.
- `Ignoring a malformed message from the server` и
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  некорректные данные от узла — сначала со стороны современного, затем со стороны устаревшего транспорта.
- `Tool call result validation failed`: устаревший клиент отклонил
  `--bad-output`.
- `MCP server process failed with code 1`: Windows сообщает этот код завершения,
  когда устаревший клиент останавливает узел.

## Как работает набор тестов

В набор не входит MCP-сервер. Тесты запускают узлы Python
из `../python` с помощью `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Узел | Описание |
| --- | --- |
| `auth_error_peer.py` | Строгий сервер stdio для версии 2026-07-28. Для `get_forecast` требуется `WEATHER_TOKEN=let-me-in`, иначе он возвращает `-32010`. На `initialize` он отвечает с помощью `-32022`. При наличии токена это современный узел. |
| `legacy_peer.py` | Неизменяемый сервер stdio для версии 2025-11-25. Параметр `--discover-error` задаёт его ответ на `server/discover`: `-32601`, `-32602`, `-32000`, `{}` или отсутствие ответа. |
| `broken_peer.py` | Недоступный узел, который молчит или отправляет некорректные данные. |
| `http_peer.py` | Неизменяемый сервер Streamable HTTP для версии 2025-11-25, который отвечает на `server/discover` кодом 400, 401 или 403. |
<!-- markdownlint-enable MD013 -->

Классы в `src/main/java/com/microsoft/mcp/sample/migration` выполняют
задачи лабораторной работы:

- `Negotiator` задаёт политику подключения. Он отправляет пробный запрос `server/discover`
  через современный клиент и определяет поколение протокола по ответу. Он
  переключается на устаревший клиент, только если `Options.allowLegacy()` имеет значение true.
  `Options.strict()` никогда не переключается на устаревший клиент.
- `RecordingTransport` и `RecordingLegacyTransport` оборачивают собственные
  транспорты SDK и записывают все сообщения JSON-RPC в один `WireTrace`.
- `RevisionProof.prove()` определяет по одной только трассировке, какая версия работала.
  `requireModern()` вызывает `SilentDowngrade`, если в трассировке нет
  успешного `server/discover` либо если в любом последующем запросе отсутствует `2026-07-28`
  в `_meta`. Используйте его для контроля в CI.
- `Exercise.tryTool()` и `tryResources()` возвращают `Outcome`:
  `unsupported`, если узел не объявляет возможность или не перечисляет инструмент
  (ничего не отправляется), `failed`, если запрос был отправлен и завершился ошибкой, либо `ok`.
- `NegotiationException` имеет по одному подклассу для каждого результата работы политики:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable` и `SilentDowngrade`. Тесты проверяют тип ошибки, а не просто
  факт её возникновения.

### Как записываются данные обмена

Оба клиента SDK принимают транспорт, который вы создаёте и передаёте им. У современного
`McpClientTransport` есть один метод — `exchange()`, поэтому `RecordingTransport`
записывает каждый запрос перед передачей настоящему транспорту,
а также записывает каждое полученное сообщение. `RecordingLegacyTransport` делает
то же самое для методов устаревшего `sendMessage()` и `connect()`.

Каждое сообщение, отправляемое клиентом, проходит через обёртку, поэтому список отправленных
методов полный. Если тест проверяет, что клиент отправил ровно
`server/discover`, `tools/list` и `tools/call`, это доказывает, что
`initialize` не отправлялся. Сотрудничество со стороны узла не требуется.

## Что доказывает каждый тест

Имена тестов приведены в виде `Class.method`. Каждый класс соответствует классу Python
из [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), имя которого заканчивается на
`Tests` вместо `Test`. Например, `StdioCompatibilityTest` соответствует
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Тест | Что он доказывает | Правило |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | При подключении к современному узлу строгий клиент согласовывает `2026-07-28`. Клиент отправляет ровно `server/discover`, `tools/list`, `tools/call`, то есть `initialize` не отправляется. `structuredContent` соответствует `outputSchema`, и `requireModern()` проходит. | Клиент, поддерживающий обе версии, «**ДОЛЖЕН** отправить пробный запрос `server/discover`, прежде чем отправлять любой другой запрос» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Благодаря `-32022`, который перечисляет `2026-07-28`, SDK повторяет запрос `server/discover` один раз. Результат — современная версия без переключения на устаревшую, даже если оно разрешено. Используется подменный транспорт. | «Клиент **ДОЛЖЕН** выбрать взаимно поддерживаемую версию из списка `supported` и повторить запрос» ([управление версиями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Клиент `-32022` который указывает только `2099-01-01` выдаёт `NoMutualVersion`, даже если использование старой версии разрешено. Используется заглушка. | Управление версиями: «или сообщить пользователю об ошибке, если совместимой версии не существует»; stdio: « **Не** переходите на `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` и `-32021` выдают `ModernPeer`. Используется заглушка. | «распознанная современная ошибка JSON-RPC ... указывает на современный сервер» ([управление версиями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`и `{}` все переходят на `initialize` при `2025-11-25` если использование старой версии разрешено. Трассировка имеет вид `server/discover`, `initialize`, `notifications/initialized`, `tools/list`и `requireModern()` отклоняет её как `legacy`. | «Переход на старую версию **НЕ ДОЛЖЕН** зависеть от одного конкретного кода ошибки» (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Если в течение 1-секундного тайм-аута проверки ответа нет, выполняется переход на старую версию, если он разрешён. Строгий клиент вместо этого выдаёт `DowngradeRefused` («нет ответа на server/discover в течение 1 с») вместо этого. | «не отвечает в течение разумного времени: сервер относится к старой версии» (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Не отвечающий или отправляющий бессмысленные данные узел вызывает ошибку `PeerUnavailable` в течение 7 секунд, даже после перехода на старую версию. Трассировка остаётся `unproven`. | Практика: ограничивайте время каждого ожидания |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Строгий клиент при работе с `legacy_peer` (`-32601` и `-32000`) выдаёт `DowngradeRefused` с сообщением «server/discover failed with -32601 (Метод не найден)». Узел может быть сервером версии 2025-11-25, но этому клиенту требуется 2026-07-28, и он не перейдёт на initialize. Был отправлен только `server/discover` . | Современный клиент и сервер старой версии: «При работе через stdio клиентам **СЛЕДУЕТ** сначала отправить `server/discover` , чтобы гарантированно получить ошибку; затем клиент сообщает пользователю об ошибке, которую можно устранить» ([управление версиями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Современный клиент без предварительной проверки отправляет `tools/call` в `legacy_peer`. Узел выполняет запрос по правилам 2025 года, и SDK возвращает прогноз без ошибки. Только `requireModern()` отмечает: «трассировка показывает unproven: на запросы получены ответы, но ни согласование, ни обнаружение не завершились успешно». | «предварительная проверка по-прежнему **РЕКОМЕНДУЕТСЯ**: некоторые серверы старой версии ... обработали бы метод, неоднозначный с точки зрения версии (например, `tools/call`) по правилам старой версии» (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Клиент старой версии из SDK отправляет `initialize` и `notifications/initialized` и получает `2025-11-25`. Версию 2025 можно получить, только выбрав этот пакет. `requireModern()` по-прежнему отклоняет трассировку как `legacy`. | Практика: сделайте переход на старую версию явным выбором |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Трассировка, в которой и `server/discover` и `initialize` завершились успешно, подтверждает `conflict`, и `requireModern()` отклоняет её. | Практика: проверка трассировки в лабораторной среде |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` при предварительной проверке (`--guard-discover`) вызывает ошибку `PermissionDenied`, даже если использование старой версии разрешено. | Преднамеренное отступление лабораторной среды от буквы спецификации; см. [Когда переходить на старую версию](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Без токена версия остаётся современной, а `get_forecast` имеет значение `failed` с сообщением «JSON-RPC error -32010: Permission denied: set WEATHER_TOKEN". `requireModern()` по-прежнему проходит проверку. | Практика: исправляйте учётные данные, никогда не переходите на старую версию |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Ответы HTTP 401 и 403 при проверке вызывают ошибку `PermissionDenied`, и был отправлен только `server/discover` . Компонент SDK `McpHttpStatusException` сохраняет `WWW-Authenticate` запрос аутентификации (`resource_metadata=` или `insufficient_scope`). | Практика: 401 и 403 связаны с [авторизацией](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), а не с управлением версиями |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Пустой ответ 400 заставляет строгий клиент выдать `DowngradeRefused`. Если использование старой версии разрешено, HTTP-клиент старой версии выполняет переход по тому же URL, и `get_forecast` работает вообще без учётных данных. Поэтому переход на старую версию включается явно. | «При использовании `400 Bad Request`клиенту **СЛЕДУЕТ** изучить тело ответа перед переходом на старую версию»; «Если тело пусто или не является распознанной современной ошибкой JSON-RPC, перейти на `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Допустимый `structuredContent` имеет значение `ok` в обеих версиях. | «Серверы **ДОЛЖНЫ** предоставлять структурированные результаты, соответствующие этой схеме» ([инструменты](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | При `--bad-output`современный клиент возвращает некорректное содержимое без проверки, поэтому `Exercise` проверяет его и сообщает `failed` («Invalid structured content: ...»). Клиент старой версии отклоняет его самостоятельно («Tool call result validation failed»). Некорректное содержимое передано по сети, поэтому инструмент действительно был запущен. | «Клиентам **СЛЕДУЕТ** проверять структурированные результаты на соответствие этой схеме» (инструменты) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | В обеих версиях `resources` и инструмент `get_alerts` имеют значение `unsupported`. После подключения отправляется только запрос `tools/list`; ни `resources/list` ни `tools/call` не отправляется. | Практика: отсутствие поддержки и сбой требуют разных решений; см. [Отсутствие поддержки — не сбой](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Средство проверки трассировки на Java согласуется с аналогом на Python для журналов в `../python/traces`: `before` имеет значение `legacy` при `2025-11-25`, `after` проходит `requireModern()` без `initialize`, и `fallback` имеет значение `legacy` после `-32601` ответа на проверочный запрос. | Практика: проверяйте все языки по одному журналу |
<!-- markdownlint-enable MD013 -->

## Наблюдаемое поведение SDK

Эти данные получены при тестовых запусках 2026-12-05 с Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 и Python 3.13.14 в Windows.

- **Нет автоматического перехода на старую версию.** Современный клиент никогда не отправляет `initialize`, а
  его список версий нельзя изменить: метод построителя `protocolVersions()` в
  доступен только внутри пакета (`McpClient.java` L165), а список по умолчанию имеет значение
  `[2026-07-28]` (L91). Клиент старой версии всегда отправляет `initialize`. Чтобы
  поддерживать обе версии, ваш код выбирает клиент, как это делает `Negotiator` .
- **Нет автоматической проверки.** Современный клиент вызывает `server/discover` только когда
  вы вызываете `discover()`. Без этого вызов старого узла может пройти
  незаметно, как показывает `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` .
- **Отсутствующий `resultType` считается `complete`.** В ответе 2025 года нет
  `resultType`, и современный клиент его принимает. В
  [файле README урока 18 для Java](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  описан тот же пробел.
- **Ответ `{}` декодируется как `DiscoverResult`.** SDK подставляет значения по умолчанию
  и записывает предупреждение в журнал. `Negotiator` проверяет исходный ответ на
  `supportedVersions`, поэтому `{}` считается устаревшим.
- **Современный клиент не проверяет `outputSchema`.** `Exercise` проверяет
  `structuredContent` с помощью собственного `JsonSchemaValidator` SDK
  (`McpJsonDefaults.getSchemaValidator()`).
- **Устаревший клиент проверяет `outputSchema`**, если включить
  `enableCallToolSchemaCaching(true)`. Затем он выбрасывает
  `IllegalArgumentException` («Проверка результата вызова инструмента не пройдена»). При
  включённом кэшировании он также отправляет `tools/list` внутри `initialize()`, поэтому
  трассировка отката заканчивается на `tools/list`.
- **`-32022` повторяется один раз** с первой версией клиента, которая
  содержится в списке `supported` ошибки. В противном случае клиент выбрасывает
  `McpException`. `-32021` поступает как `McpMissingClientCapabilityException`,
  подкласс `McpException`.
- **Ошибки HTTP сохраняют подробности.** `McpHttpStatusException` содержит
  `statusCode()`, `headers()` и `body()`, поэтому вы можете прочитать
  вызов проверки подлинности `WWW-Authenticate` и запустить процесс аутентификации.
- **Современный транспорт stdio отбрасывает строки, не являющиеся JSON-RPC**, поэтому
  некорректный узел выглядит как молчащий: проверка заканчивается на
  `McpTimeoutException`.
- **При откате stdio перезапускает узел.** У двух клиентов нет общего
  транспорта, поэтому устаревший клиент запускает новый процесс. При работе через HTTP он
  повторно использует URL.

## Ожидаемо не поддерживается

Это возможности, которых нет в Java SDK 2.2.0. Тесты считают их
ожидаемыми, а не ошибками:

- **Автоматический режим для двух поколений протокола.** У Python есть `mode="auto"`, а у TypeScript —
  `versionNegotiation: { mode: 'auto' }`; в Java аналогов нет. Подтверждение см. в разделе
  [Наблюдаемое поведение SDK](#observed-sdk-behavior). Поэтому у
  `test_sdk_auto_mode_downgrades_on_a_bare_401` в Python нет аналога в Java:
  автоматического режима для отката на более старую версию нет.
- **Выбор версии протокола в современном клиенте.**
- **Проверка схемы вывода в современном клиенте.** Это делает `Exercise`.
- **Отклонение отсутствующего `resultType`.** В декодированном результате не указано,
  отсутствовало ли это поле, поэтому проверка трассировки — единственная проверка.
- **Расширения, включая Tasks.** См.
  [карточку](../../cards/java.md#tier-and-extensions).

## Официальный SDK, а не LangChain4j

В этом наборе используется `io.modelcontextprotocol.sdk:mcp` — официальный Java SDK из
[списка SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j — не
официальный MCP SDK, и пример LangChain4j не подтверждает соответствие требованиям на 2026-07-28.
Spring AI 2.1.0 основан на официальном SDK, но остаётся на
устаревшем протоколе, если не задать `protocol: MODERN`; см.
[карточку](../../cards/java.md#choose-the-library).

## НЕ ПРОВЕРЕНО

- **CI примера.** Папка зарегистрирована в `.github/samples.json`, и
  `python .github/scripts/samples_ci.py --run` прошёл локально (19 тестов).
  В GitHub Actions он ещё не запускался. Для запуска узлов заданию Maven нужен Python
  в среде выполнения.
- **macOS и Linux.** Проверялась только Windows. Узлы и тайм-ауты не
  зависят от ОС, но строки журнала могут отличаться.
- **Spring AI `protocol: MODERN`.** В наборе SDK используется напрямую.
- **`-32022`, `-32020` и `-32021` от реального узла.** Ни один сохранённый узел их не отправляет,
  поэтому в этих тестах используется заглушка транспорта.
- **HTTP 5xx, 405, 3xx и тайм-ауты HTTP.** `Negotiator` считает их
  сбоем (`PeerUnavailable`), но ни один сохранённый узел их не отправляет, поэтому ни один тест
  их не проверяет.
- **Некорректная строка в трассировке.** Современный транспорт stdio отбрасывает её
  до того, как её увидит `RecordingTransport`, поэтому трассировка не может её показать.
- **`modern_peer.py`.** Для него нужен Python SDK. В этом наборе используется
  стандартная библиотека `auth_error_peer.py` с токеном в качестве современного узла, поэтому
  для Python ничего устанавливать не нужно.
- **Другие проверки Python.** `RegistrationTests` проверяет регистрацию
  `x-mcp-header` на сервере Python, а
  `test_fresh_captures_match_the_committed_traces` заново записывает стенограммы
  с помощью Python SDK. Этот набор проверяет только клиентскую часть, поэтому в нём нет ни того, ни другого.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->