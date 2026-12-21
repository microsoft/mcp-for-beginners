# Перенесите ноябрьского пира и докажите, какой протокол использовался

> Этот урок посвящён [спецификации MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Обновление SDK не показывает, какой протокол использует ваше соединение. Клиент,
собранный для 2026-07-28, всё ещё может общаться с устаревшим сервером по
версии 2025-11-25, и ничего не сломается. В этой лабораторной работе вы проверите старые и новые узлы, перейдёте
на ноябрьскую редакцию только при наличии разрешения и запишете трассировку обмена,
доказывающую, какая редакция использовалась.

Представьте телефонный разговор: вы начинаете с вопроса «Вы говорите на новом
диалекте?» Если собеседник отвечает на нём, вы продолжаете. Если он говорит: «Да, но только
на этих версиях», вы выбираете одну из них и продолжаете говорить на новом диалекте. Если собеседник
не понимает или не отвечает, вы переходите на старый диалект, но только если у вас есть
разрешение. А если вам говорят: «Вам нельзя звонить по этому номеру», вы
не переходите на другой диалект. Вы получаете разрешение.

## Цели обучения

- Сравнить обмен данными по соединениям 2025-11-25 и 2026-07-28.
- Проверять узел с помощью `server/discover` и обрабатывать все предусмотренные спецификацией варианты.
- Создать клиент, требующий 2026-07-28, который явно сообщает об ошибке, а не понижает версию.
- Не допускать попадания ошибок разрешений в логику отката.
- Отличать неподдерживаемую функцию от неработающей.
- Найти различия при миграции для Python, TypeScript, C#, Java и Rust, а затем
  сверить каждый язык с общей трассировкой обмена.

## Предварительные требования

Сначала пройдите урок [о запросах без состояния и явных дескрипторах](../17-stateless-core/README.md)
. В нём рассматриваются `server/discover`, для каждого запроса, `_meta`и общая
трассировка обмена, повторно используемая в этой лабораторной работе.

| Язык | Среда выполнения | Зафиксированная версия SDK | Инструкции |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решение на Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Решение на TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Решение на C# Решение](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Решение на Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Решение на Java](solution/java/README.md) |

Лабораторная работа выполняется без подключения к сети. Все узлы — локальные процессы; облачные ресурсы и
учётные данные не требуются. Основная часть посвящена Python, а замороженные узлы Python
в [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) обслуживают все языки. Решения на TypeScript,
C#, Rust и Java используют те же узлы со своими SDK и
записывают собственные трассировки. В Java SDK 2.2.0 нет автоматического отката, поэтому в решении на Java
переход на более старую версию выполняется явно. Для каждого языка также есть
[карточка миграции](#language-deltas). Go представлен только в справочном примечании.

## Что изменилось между редакциями

В журнале изменений [за 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
удалены `initialize` рукопожатие и сеансы (SEP-2575, SEP-2567). Эти
изменения видны в обмене данными:

| | 2025-11-25 (до) | 2026-07-28 (после) |
| --- | --- | --- |
| Начало | `initialize`, затем `notifications/initialized` | Необязательная `server/discover` проверка |
| Где хранится версия | В рукопожатии, один раз на соединение | В `_meta` в каждом запросе |
| Идентификатор сервера | `serverInfo` в `initialize` результате | `io.modelcontextprotocol/serverInfo` в результате `_meta` |
| Состояние | Сеанс на каждое соединение (`Mcp-Session-Id` по HTTP) | Нет; каждый запрос выполняется отдельно ([жизненный цикл](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Результаты | Обычные объекты результатов | Содержат `resultType`, например `"complete"` (SEP-2322); списки результатов также содержат `ttlMs` и `cacheScope` (SEP-2549) |
| Несовпадение версий | Сервер выбирает версию в ответе | `-32022` `UnsupportedProtocolVersionError` с `data.supported` ([управлением версиями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

В Python изменение на стороне сервера невелико. `MCPServer` заменяет `FastMCP`, а
тот же процесс по-прежнему принимает рукопожатие от старого клиента. Поэтому один сервер
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), обслужил обе трассировки: до
изменения и после него:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Именно в изменениях клиента скрывается понижение версии. Слои, собранные вручную, по-прежнему используют
2025-11-25 в SDK 2.3.0. `Client` по умолчанию выполняет проверку:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

В [карточке Python](cards/python.md) приведены полный сценарий до и после, таблица
режимов и записанные трассировки.

## Читаем обмен данными: до, после и откат

Это снабжённая комментариями трассировка из лабораторной работы. Она составлена по трём сохранённым
трассировкам в [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Каждая `→` или `←`
строка — это сообщение JSON-RPC в компактном виде, где `…` поля, не имеющие отношения к делу, удалены.
`→` обозначает направление от клиента к серверу, а `←` — от сервера к клиенту.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

В файлах трассировок также есть записи `event` например `probe` и `negotiated`.
Это заметки клиента, а не сообщения обмена данными. `prove_revision()` не учитывает
их и определяет поколение протокола только по сообщениям.

> [!TIP]
> Эта трассировка предназначена для чтения. Трассировка для автоматической проверки находится
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) в
> основном уроке о работе без состояния. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> воспроизводит её на сервере любого языка, как показано в разделе
> [Сверьте все языки с одной трассировкой](#check-every-language-against-one-transcript).

## Когда выполнять откат

Правила [обратной совместимости для stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
гласят, что клиент, поддерживающий оба поколения, **ДОЛЖЕН** выполнить проверку с помощью `server/discover`
до любого другого запроса. Результат определяет поколение:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

Откат **НЕ ДОЛЖЕН** зависеть от конкретного кода ошибки, поскольку старые
серверы отвечают на неизвестный запрос`initialize` ошибками, определяемыми реализацией,
— часто (или `-32601` — `-32602`) либо не отвечают вовсе
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Варианты ответа stdio

| Результат проверки | Правило спецификации | В этой лабораторной работе `negotiate()` | SDK 2.3.0 `mode="auto"` | Проверка |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Современный сервер. Выберите версию из `supportedVersions`. | Современный сервер | Современный сервер | `test_discover_success_runs_modern` |
| (b) `-32022` с поддержкой общей версии | Современный сервер. Используйте указанную версию; не выполняйте откат. | Повторяет запрос один раз с этой версией | Повторяет запрос один раз | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, общей версии нет | Современный сервер. Не выполняйте откат. | `NoMutualVersionError` | Выдаёт ошибку, если `supported` указывает только современные версии; в противном случае выполняет откат | `test_no_mutual_version_never_falls_back` |
| `-32020` или `-32021` | Распознанные современные ошибки указывают на современный сервер | `ModernPeerError` | Выполняет откат | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, другая ошибка или результат, который не является `DiscoverResult` | Старый сервер. Выполните откат. | Выполняет откат, только если он разрешён | Выполняет откат | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Нет ответа в течение времени ожидания | Старый сервер. Выполните откат. | Выполняет откат, только если он разрешён; время ожидания можно задать | Выполняет откат через 10 секунд | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Ошибка разрешения (`-32010`, код, определяемый реализацией и используемый в этой лабораторной работе) | Формально это «любая другая ошибка», то есть старый сервер | `PermissionDeniedError`; откат не выполняется никогда | Выполняет откат | `test_permission_error_on_the_probe_never_falls_back` |

Данные о SDK взяты из `negotiate_auto` в
`mcp/client/_probe.py` (L52-114). При наличии общей версии SDK повторяет запрос с ней `-32022` (L72-77)
и отправляет `initialize` при любой другой ошибке JSON-RPC (L80-81). Время ожидания проверки
составляет `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Строка об ошибке разрешения — единственное намеренное отступление этой лабораторной работы от буквального текста
спецификации. Страница
[об управлении версиями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
гласит, что всё, кроме распознанной современной ошибки, «указывает на старый
сервер». В лабораторной работе ошибка разрешения считается отсутствием доказательств в пользу любой версии, поэтому выполнение
прекращается. Клиент всегда может поступить так: клиент, поддерживающий только современную версию, в любом случае завершится с ошибкой,
а запрос `initialize` без разрешения не решит проблему с
разрешениями.

### Варианты ответа Streamable HTTP

В HTTP клиент, поддерживающий оба поколения, **МОЖЕТ** сначала попробовать современный запрос. В случае
`400 Bad Request`он **ДОЛЖЕН** проверить тело ответа: распознанная современная ошибка
означает, что запрос нужно повторить или исправить, а пустое или нераспознанное тело означает, что нужно
выполнить откат
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Ответ | В этой лабораторной работе | Проверка |
| --- | --- | --- |
| 400 с пустым телом | Возможен старый сервер. Откат выполняется, только если разрешён. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 или 403 | `PermissionDeniedError`, даже если откат разрешён | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx или истечение времени ожидания | `PeerUnavailableError`. Сбой не указывает на поколение протокола. | Проверяется кодом политики; замороженного узла нет |

Правило HTTP касается `400` тел ответов. Ответ `401` или `403` связан с
[авторизацией](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, а не с версией протокола, поэтому лабораторная работа никогда не считает его признаком поколения. Политика проверки в SDK TypeScript
поступает так же. А SDK 2.3.0 `mode="auto"` ведёт себя иначе: по HTTP
обычный 401 становится ошибкой JSON-RPC, и клиент выполняет откат.
`test_sdk_auto_mode_downgrades_on_a_bare_401` фиксирует это поведение, чтобы вы
поняли, зачем лабораторная работа оборачивает его.

> [!IMPORTANT]
> Откат из-за отсутствующего токена скрывает настоящую проблему. Клиент
> подключается по версии 2025-11-25, а затем позже выдаёт ошибку или работает с меньшим набором функций, и
> никто не проверяет учётные данные. Прежде чем определять поколение протокола, обрабатывайте ошибки
> разрешений.

## Не допускайте незаметного отката

В таблице совместимости спецификации указано, что клиент, поддерживающий только современную версию, при подключении к старому
серверу выдаёт ошибку, а клиент **ДОЛЖЕН** сначала выполнить проверку, чтобы ошибка возникла
предсказуемо и «предоставила пользователю конкретные рекомендации по устранению проблемы»
([управление версиями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Лабораторная работа проверяет это двумя способами:

1. **При подключении.** `negotiate(allow_legacy=False)` выдаёт ошибку
   `DowngradeRefusedError` если проверка показывает, что сервер старый.
2. **По трассировке.** `require_modern(records)` выдаёт ошибку `SilentDowngradeError`
   если в обмене данными не виден успешный `server/discover` и каждый последующий
   запрос не содержал `2026-07-28` в `_meta`. Используйте это как проверку в CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` охватывает оба сценария.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` показывает,
почему нужна вторая проверка: `Client(mode="2026-07-28")` не отправляет проверочный запрос, поэтому
старый узел выполняет запрос до того, как SDK отклоняет ответ. Трассировка `tools/call` показывает, что вызов состоялся, а
отмечает это. `require_modern` Указывает на проблему.

## Неподдерживаемое — не значит неработающее

Если узел не объявляет возможность или не перечисляет инструмент, лабораторная работа
сообщает `unsupported` и ничего не отправляет. Исход `failed` означает, что запрос
был отправлен и что-то пошло не так: ошибка JSON-RPC, `isError`либо результат, который
нарушает `outputSchema`инструмента. Для этих двух случаев нужны разные исправления. Неподдерживаемый
означает, что нужно выбрать другой путь. Сбой означает, что нужно разобраться.

Спецификация [инструментов](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
указывает, что серверы **ДОЛЖНЫ** возвращать структурированные результаты, соответствующие выходной
схеме, а клиентам **СЛЕДУЕТ** проверять их. SDK 2.3.0 выполняет проверку при
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) и вызывает ошибку «Invalid structured content returned by tool» (L1154). В
лабораторной работе это обозначается как `failed`, в обеих эпохах.

| Случай | Исход | Проверка |
| --- | --- | --- |
| `structuredContent` соответствует `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` нарушает `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Устаревший узел без возможности работы с ресурсами | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Различия между языками

В каждом SDK где-то по-прежнему используется версия 2025-11-25 по умолчанию, поэтому одно лишь обновление может
оставить вас на старой версии. В этой таблице указано, что нужно изменить. В каждой карточке есть
подробности и строки исходного кода.

| Язык | До (в стиле 2025-11-25) | После (2026-07-28) | Подводный камень при переходе на резервный вариант | Источник | Карточка |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` с `mode="auto"` или `mode="2026-07-28"` | При работе по HTTP `mode="auto"` переходит на резервный вариант при обычном ответе 401; при фиксации версии пробный запрос не отправляется | [Переход на v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server и core 2.4.0, а также `@modelcontextprotocol/node` 2.1.2; `serveStdio()` или `createMcpHandler()` с `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Значение по умолчанию `connect()` по-прежнему использует рукопожатие 2025 года | [Поддержка 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP с сохранением состояния; `ProtocolVersion` остались на более ранней версии | `ProtocolVersion = "2026-07-28"` в параметрах сервера и клиента; `WithHttpTransport(o => o.Stateless = true)` | Клиент без зафиксированной версии переходит на резервный вариант после 5-секундного `DiscoverProbeTimeout`, который может не сработать при холодном запуске | [Релиз v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` и `.client`, включая устаревший сервер без сохранения состояния | `io.modelcontextprotocol.modern.server.McpServer` и `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Устаревший режим без сохранения состояния не соответствует 2026-07-28; Spring AI остаётся в устаревшем режиме без настройки | [Релиз v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` с `ClientLifecycleMode::Discover` или `Auto`; `with_legacy_session_mode(false)` | `serve()` по-прежнему запускается `initialize` | [Релиз rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go и Ruby не входят в программу этого курса. В
[справочных заметках по Go и Ruby](cards/reference-go-ruby.md) рассматриваются
`StreamableHTTPOptions.Stateless` шина подписок Ruby 1.13.0.

> [!NOTE]
> Строки с различиями взяты из заметок к помеченным тегами выпускам и исходного кода каждого SDK. Приведённый ниже
> общий протокол был проверен на всех языках 2026-12-04. В каждой карточке
> указано, какие ещё примеры проверил её автор.

### Сверка всех языков по одному протоколу

Ядро сервера без сохранения состояния в каждом языке воспроизводит один и тот же протокол из девяти шагов
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) с
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Запустите каждый вариант из
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Язык | Папка | Сборка | Тест протокола | Запуск |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Да: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` затем `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Да, с обходным решением для stdio (см. ниже) |
| C# | `dotnet` | `dotnet restore` затем `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Да: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Да: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Да: `Ran 1 test`, `OK` |

В командах используются пути Windows. В macOS или Linux используйте прямые косые черты.
В примере CI один и тот же протокол проверяется на всех пяти языках.

В протоколе обнаружено одно отклонение SDK. В TypeScript SDK 2.4.0 `serveStdio`
после первого современного запроса перестаёт проверяться версия протокола, поэтому неподдерживаемая версия дошла до сервера вместо возврата
поддерживаемая версия дошла до сервера, а не вызвала возврат `-32022`. Решение для
TypeScript добавляет помеченную проверку для каждого запроса. В
[карточке TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
есть объяснение.

В [матрице возможностей](capability-matrix.md) для каждой функции и
языка указаны подтверждающий её тест, случаи, которые ожидаемо являются
неподдерживаемыми, и причина, по которой ячейка помечена как UNVERIFIED.

Необязательное [наблюдение за удалённым узлом в указанную дату](remote-observations/README.md) показывает,
почему это различие важно: 5 декабря Microsoft Learn отказался выполнять современное
обнаружение, тогда как отдельно выбранное устаревшее подключение согласовало версию 2025-06-18.
Снимки обмена не меняют целевую июльскую версию курса. Обычная лабораторная работа остаётся автономной.

## Уровни SDK и инструменты отвечают на разные вопросы

- **Уровни SDK.** В [списке SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust и Ruby относятся к уровню 1, а Java — к уровню 2. Уровень не гарантирует
  поддержку расширений: на [странице уровней SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  сказано, что расширения, такие как Tasks, «не являются обязательными ни для одного уровня».
- **Три проверки — три разных вопроса.** Восстановление пакетов отвечает на вопрос: «Разрешаются ли закреплённые
  версии?» Успех [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  отвечает на вопрос: «Ответил ли этот сервер этому клиенту?» Успешный
  [сценарий соответствия требованиям](https://github.com/modelcontextprotocol/conformance)
  отвечает на вопрос: «Ведёт ли сервер себя так, как ожидает этот сценарий?»
  Conformance v0.1.16 опубликован 2026-03-27, до версии от 2026-07-28,
  поэтому убедитесь, что сценарий охватывает целевую версию. Ни одна из
  трёх проверок не показывает, какую версию использовало конкретное подключение. Это видно
  в трассировке.

## Запуск лабораторной работы

Выполните из [`solution/python`](solution/python/README.md), установите закреплённую версию SDK
и попробуйте сначала современный узел, а затем устаревший:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Ожидаемый вывод:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Вторая команда намеренно завершается с кодом 1. В
[решении на Python](solution/python/README.md) перечислены и другие узлы: молчащий,
некорректный и отклоняющий запрос с ошибкой доступа.

## Проверка

Выполните из `solution/python`:

```powershell
python -W error -m unittest -v test_migration
```

Ожидайте `Ran 25 tests` и `OK`. Набору тестов не нужна сеть, а тесты
с молчащим узлом завершаются по тайм-ауту 0,5 секунды вместо ожидания. Также
проверяется, что:

- Зафиксированные трассировки до изменения, после него и с переходом на резервный вариант подтверждают версии 2025-11-25,
  2026-07-28 и намеренный переход на резервный вариант; новая запись совпадает с ними
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 отклоняет `x-mcp-header` аннотацию `float` параметра
  при регистрации инструмента (`test_x_mcp_header_is_validated_at_registration`).
  Спецификация [инструментов](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  разрешает аннотацию только для параметров целочисленного, строкового и логического типа.

В [файле README решения на Python](solution/python/README.md#verify) сопоставлены все 25
тестов и то, что они подтверждают.

## Источники

- Спецификация 2026-07-28:
  [обратная совместимость stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [обратная совместимость Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [управление версиями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [жизненный цикл](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [инструменты](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  и [журнал изменений](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, а также
  `src/mcp/server/mcpserver/tools/base.py`. В заметках к выпуску
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  описана `x-mcp-header` проверка при регистрации (#3620).
- Исходный код для TypeScript, C#, Java, Rust, Go и Ruby указан в каждой
  [карточке](#language-deltas).
- Замороженные узлы в `solution/python` используют только стандартную библиотеку для формирования
  байтов протокола, поэтому обновление SDK не может изменить отправляемые ими данные.

Вернуться к [траектории обучения модуля](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->