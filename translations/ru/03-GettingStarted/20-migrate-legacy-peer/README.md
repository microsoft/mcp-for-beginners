# Мигрируйте узел с ноябрьской версии и докажите, какой протокол использовался

> Этот урок посвящён [спецификации MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Обновление SDK не говорит о том, какой протокол используется в соединении.
Клиент, созданный для 2026-07-28, всё ещё может общаться со старым
сервером по версии 2025-11-25, и ошибок не возникнет. В этой лабораторной работе вы проверите старые и новые узлы,
перейдёте на ноябрьскую версию только при наличии разрешения и запишете трассировку обмена,
подтверждающую, какая версия использовалась.

Представьте телефонный разговор, который вы начинаете с вопроса: «Вы говорите на новом
диалекте?» Если вам отвечают на нём, вы продолжаете разговор. Если говорят: «Да, но только на
этих версиях», вы выбираете одну из них и продолжаете на новом диалекте. Если собеседник
не понимает вас или не отвечает, вы переходите на старый диалект, но только если вам
разрешено. А если он говорит: «Вам не разрешено звонить на этот номер»,
вы не меняете диалект, а идёте за разрешением.

## Цели обучения

- Сравнить сетевой обмен соединений по версиям 2025-11-25 и 2026-07-28.
- Выполнить проверку с помощью `server/discover` и обработать все исходы, определённые спецификацией.
- Сделать так, чтобы клиент, требующий 2026-07-28, явно сообщал об ошибке вместо перехода на более старую версию.
- Исключить ошибки разрешений из логики перехода на старую версию.
- Сообщать о неподдерживаемой функции иначе, чем о функции, выполнившейся с ошибкой.
- Найти изменения, необходимые для миграции на Python, TypeScript, C#, Java и Rust, и
  сверить каждую реализацию с одной общей записью обмена.

## Предварительные требования

Сначала пройдите урок [о запросах без сохранения состояния и явных дескрипторах](../17-stateless-core/README.md)
. В нём рассматриваются `server/discover`, используемый в каждом запросе `_meta`и общая
запись обмена, которая повторно используется в этой лабораторной работе.

| Язык | Среда выполнения | Зафиксированная версия SDK | Инструкции |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решение на Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Решение на TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# решение](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Решение на Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Решение на Java](solution/java/README.md) |

Лабораторная работа выполняется автономно. Каждый узел является локальным процессом,
облачные ресурсы и учётные данные не нужны. Python — основной вариант, а зафиксированные узлы на Python
в [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) обслуживают все языки. Решения на TypeScript,
C#, Rust и Java взаимодействуют с теми же узлами через свои SDK и
записывают собственную трассировку. В Java SDK 2.2.0 нет автоматического перехода на старую версию, поэтому
решение на Java делает такой переход явным выбором. Для каждого языка также есть
[карточка миграции](#language-deltas). Для Go приведена только справочная заметка.

## Что изменилось между версиями

В [журнале изменений 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
сообщается об удалении `initialize` рукопожатия и сеансов (SEP-2575, SEP-2567). В этих
строках перечислены изменения, видимые в сетевом обмене:

| | 2025-11-25 (до) | 2026-07-28 (после) |
| --- | --- | --- |
| Начало | `initialize`, затем `notifications/initialized` | Необязательная проверка с помощью `server/discover` на поддерживаемую версию |
| Где указывается версия | В рукопожатии, один раз на соединение | В `_meta` при каждом запросе |
| Идентификатор сервера | `serverInfo` в результате `initialize` запроса | `io.modelcontextprotocol/serverInfo` в результате `_meta` |
| Состояние | Сеанс для каждого соединения (`Mcp-Session-Id` при использовании HTTP) | Отсутствует; каждый запрос независим ([жизненный цикл](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Результаты | Обычные объекты результатов | Содержат `resultType`, например `"complete"` (SEP-2322); результаты списков также содержат `ttlMs` и `cacheScope` (SEP-2549) |
| Несовпадение версий | Сервер выбирает версию в своём ответе | `-32022` `UnsupportedProtocolVersionError` с `data.supported` ([управление версиями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

В Python изменение сервера невелико. `MCPServer` заменяет `FastMCP`, и тот же
процесс по-прежнему принимает рукопожатие старого клиента. Поэтому один сервер,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), создал обе трассировки,
приведённые ниже: до и после изменения.

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Именно в изменениях клиента скрывается переход на старую версию. Вручную созданные слои по-прежнему используют
2025-11-25 с SDK 2.3.0. `Client` по умолчанию выполняет проверку:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

В [карточке Python](cards/python.md) приведены полные варианты до и после изменения, а также
таблица режимов и записанные трассировки.

## Чтение обмена: до и после изменения и переход на старую версию

Это аннотированная запись обмена из лабораторной работы. Она составлена на основе трёх сохранённых
трассировок в [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Каждая строка `→` или `←`
представляет собой одно сообщение JSON-RPC в компактном виде; `…` обозначает места, где поля были сокращены.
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

Файлы трассировки также содержат записи `event` , такие как `probe` и `negotiated`.
Это заметки клиента, а не сообщения обмена. `prove_revision()` игнорирует
их и определяет версию только по сообщениям.

> [!TIP]
> Эта запись предназначена для чтения. Запись, проверяемая машиной, находится в
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) из
> основного урока о работе без сохранения состояния. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> воспроизводит её для сервера на любом языке, как показано в разделе
> [Проверка каждого языка по одной записи обмена](#check-every-language-against-one-transcript).

## Определение момента перехода на старую версию

В [правилах обратной совместимости stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
говорится, что клиент, поддерживающий обе версии, **ДОЛЖЕН** выполнить проверку с помощью `server/discover`
перед любым другим запросом. Исход определяет версию:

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

Переход на старую версию **НЕ ДОЛЖЕН** зависеть от одного конкретного кода ошибки, поскольку устаревшие
серверы отвечают на неизвестный запрос`initialize` до выполнения других запросов «ошибками,
определяемыми реализацией (обычно `-32601` или `-32602`) либо не отвечают вовсе»
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Исходы проверки stdio

| Исход проверки | Требование спецификации | В этой лабораторной работе `negotiate()` | В SDK 2.3.0 `mode="auto"` | Тест |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Современная версия. Выберите версию из `supportedVersions`. | Современная версия | Современная версия | `test_discover_success_runs_modern` |
| (b) `-32022` с взаимно согласованной версией | Современная. Использует указанную версию; не переходит на запасной вариант. | Повторяет запрос один раз с этой версией | Повторяет запрос один раз | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, общей версии нет | Современная. Не переходит на запасной вариант. | `NoMutualVersionError` | Вызывает исключение, если `supported` перечисляет только современные версии; иначе переходит на запасной вариант | `test_no_mutual_version_never_falls_back` |
| `-32020` или `-32021` | Распознанные современные ошибки указывают на современный сервер | `ModernPeerError` | Переходит на запасной вариант | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, другая ошибка или результат, который не является `DiscoverResult` | Устаревшая. Переходит на запасной вариант. | Переходит на запасной вариант только если это разрешено | Переходит на запасной вариант | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Нет ответа в течение тайм-аута | Устаревшая. Переходит на запасной вариант. | Переходит на запасной вариант только если это разрешено; тайм-аут можно внедрить | Переходит на запасной вариант через 10 секунд | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Ошибка доступа (`-32010`, код, определяемый реализацией и используемый этой лабораторной работой) | Согласно букве спецификации — «любая другая ошибка», поэтому используется устаревший вариант | `PermissionDeniedError`; никогда не переходит на запасной вариант | Переходит на запасной вариант | `test_permission_error_on_the_probe_never_falls_back` |

Столбец SDK основан на `negotiate_auto` в
`mcp/client/_probe.py` (L52-114). SDK повторяет запрос при наличии общей `-32022` (L72-77)
и отправляет `initialize` при любой другой ошибке JSON-RPC (L80-81). Его проверка
по тайм-ауту — `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Строка об ошибке доступа — единственное намеренное отступление лабораторной работы от буквы
спецификации. На
[странице о версионировании](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
сказано, что всё, кроме распознанной современной ошибки, «указывает на устаревший
сервер». Лабораторная работа трактует ошибку доступа как отсутствие оснований для вывода в любую сторону и
останавливается. Клиент всегда может так поступить: клиент, поддерживающий только современные версии, в любом случае завершится здесь ошибкой,
а `initialize` отправленный без разрешения запрос не решает
проблему доступа.

### Результаты для Streamable HTTP

При HTTP клиент, поддерживающий обе эпохи, **МОЖЕТ** сначала попробовать современный запрос. В
`400 Bad Request`, он **ДОЛЖЕН** изучить тело ответа: распознанная современная ошибка
означает, что нужно повторить запрос или исправить его, а пустое или нераспознанное тело означает
переход на запасной вариант
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Ответ | Эта лабораторная работа | Проверка |
| --- | --- | --- |
| 400 с пустым телом | Возможен устаревший вариант. Переходит на запасной вариант, только если это разрешено. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 или 403 | `PermissionDeniedError`, даже если устаревший вариант разрешён | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx или тайм-аут | `PeerUnavailableError`. Сбой не свидетельствует об эпохе. | Учтено в коде политики; зафиксированного тестового узла нет |

Правило HTTP касается `400` тел ответов. Ответ `401` или `403` поступает от
[авторизации](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, а не версионирования, поэтому лабораторная работа никогда не трактует его как указание на эпоху. Политика проверки TypeScript SDK
приходит к тому же выводу. В SDK 2.3.0 `mode="auto"` это не так: по HTTP
голый 401 превращается в ошибку JSON-RPC, и клиент переключается на устаревшую версию.
`test_sdk_auto_mode_downgrades_on_a_bare_401` фиксирует такое поведение, чтобы вы
могли понять, почему лабораторная работа оборачивает его.

> [!IMPORTANT]
> Переход на устаревший вариант из-за отсутствующего токена скрывает настоящую проблему. Клиент
> подключается к 2025-11-25, а затем перестаёт работать или работает с меньшим набором возможностей, и
> никто не проверяет учётные данные. Прежде чем делать вывод об
> эпохе, сообщайте об ошибках доступа.

## Как не допустить незаметного перехода на устаревший вариант

В таблице совместимости спецификации сказано, что клиент, поддерживающий только современные версии, не работает с устаревшим
сервером, а клиент **ДОЛЖЕН** сначала выполнить проверку, чтобы отказ был
детерминированным и «предоставлял пользователю конкретную информацию для устранения проблемы»
([версионирования](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Лабораторная работа обеспечивает это двумя способами:

1. **При подключении.** `negotiate(allow_legacy=False)` вызывает исключение
   `DowngradeRefusedError` если проверка показывает устаревшую версию.
2. **По трассировке.** `require_modern(records)` вызывает исключение `SilentDowngradeError`
   если в протоколе не зафиксирован успешный `server/discover` и каждый последующий
   запрос содержал `2026-07-28` в `_meta`. Используйте это как защиту в CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` охватывает оба случая.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` показывает
почему нужна вторая проверка: `Client(mode="2026-07-28")` не выполняет проверку, поэтому
старый узел выполняет `tools/call` до того, как SDK отклоняет ответ. Трассировка
показывает, что вызов был выполнен, а `require_modern` отмечает это.

## Неподдерживаемое — не значит неудачное

Если узел не объявляет возможность или не перечисляет инструмент, лабораторная работа
сообщает `unsupported` и ничего не отправляет. Результат `failed` означает, что запрос
был отправлен, но что-то пошло не так: ошибка JSON-RPC, `isError`либо результат, который
нарушает `outputSchema`инструмента. Для этих случаев нужны разные исправления. Неподдерживаемое
означает, что нужно выбрать другой путь. Неудача означает, что нужно разобраться.

В [спецификации инструментов](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
сказано, что серверы **ДОЛЖНЫ** возвращать структурированные результаты, соответствующие выходной
схеме, а клиенты **СЛЕДУЕТ** проверять их. SDK 2.3.0 выполняет проверку на
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) и вызывает исключение «Недопустимое структурированное содержимое, возвращённое инструментом» (L1154). Лабораторная работа
сообщает об этом как о `failed`, в обеих эпохах.

| Случай | Результат | Проверка |
| --- | --- | --- |
| `structuredContent` соответствует `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` нарушает `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Устаревший узел без возможности resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Различия между языками

В каждом SDK где-то по умолчанию всё ещё используется 2025-11-25, поэтому одно лишь обновление может
оставить вас на старой версии. В этой таблице показано, что нужно изменить. Подробности и строки исходного кода приведены
на каждой карточке.

| Язык | До (формат 2025-11-25) | После (2026-07-28) | Ловушка перехода на устаревшую версию | Источник | Карточка |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` с `mode="auto"` или `mode="2026-07-28"` | По HTTP `mode="auto"` переключается на устаревшую версию при обычном 401; при фиксации версии проверка не выполняется | [Переход на v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server и core версии 2.4.0, а также `@modelcontextprotocol/node` 2.1.2; `serveStdio()` или `createMcpHandler()` с `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | По умолчанию `connect()` всё ещё используется рукопожатие 2025 года | [Поддержка 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Stateful HTTP; `ProtocolVersion` остался на более ранней версии | `ProtocolVersion = "2026-07-28"` в настройках сервера и клиента; `WithHttpTransport(o => o.Stateless = true)` | Клиент без закреплённой версии переходит к резервному варианту после 5-секундного `DiscoverProbeTimeout`, который может не сработать при холодном запуске | [релиз v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` и `.client`, включая устаревший сервер без сохранения состояния | `io.modelcontextprotocol.modern.server.McpServer` и `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Устаревший сервер без сохранения состояния не поддерживает версию 2026-07-28; без этой настройки Spring AI остаётся на устаревшей версии | [релиз v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` с `ClientLifecycleMode::Discover` или `Auto`; `with_legacy_session_mode(false)` | `serve()` по-прежнему выполняется `initialize` | [релиз rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go и Ruby не входят в программу курса.
[Справочные заметки по Go и Ruby](cards/reference-go-ruby.md) охватывают
`StreamableHTTPOptions.Stateless` в Go 1.9.0 и шину подписок в Ruby 1.13.0.

> [!NOTE]
> Строки с изменениями основаны на заметках к версионированным релизам SDK и их исходном коде.
> Приведённый ниже общий транскрипт был выполнен на каждом языке 2026-12-04. В каждой карточке
> указано, какие ещё фрагменты её автор выполнил.

### Проверьте каждый язык на одном транскрипте

Сервер без сохранения состояния из базовой части каждого языка воспроизводит один и тот же девятишаговый
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) с
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Запускайте каждый из
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Язык | Папка | Сборка | Тест транскрипта | Выполнено здесь |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Да: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` затем `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Да, с обходным решением для stdio (см. ниже) |
| C# | `dotnet` | `dotnet restore` затем `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Да: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Да: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Да: `Ran 1 test`, `OK` |

В командах используются пути Windows. В macOS или Linux используйте прямые косые черты.
CI примеров выполняет один и тот же транскрипт для всех пяти языков.

Транскрипт выявил одно отклонение в SDK. В TypeScript SDK 2.4.0 `serveStdio`
перестаёт проверять версию протокола после первого запроса по современной версии, поэтому
запрос с неподдерживаемой версией дошёл до сервера вместо возврата `-32022`.
Решение на TypeScript добавляет помеченную проверку каждого запроса.
[Карточка TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
объясняет это.

В [матрице возможностей](capability-matrix.md) для каждой функции и
языка перечислены подтверждающий тест, случаи, которые предположительно не
поддерживаются, и причина, по которой ячейка помечена UNVERIFIED.

Необязательное [наблюдение за удалённым сервисом с указанием даты](remote-observations/README.md) показывает,
почему это различие важно: 5 декабря Microsoft Learn отклонил обнаружение по современному протоколу,
тогда как отдельно выбранное соединение по устаревшему протоколу согласовало версию 2025-06-18.
Записи не меняют июльскую целевую версию курса. Обычная лабораторная работа выполняется без сети.

## Уровни и инструменты отвечают на разные вопросы

- **Уровни SDK.** В [списке SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust и Ruby относятся к Tier 1, а Java — к Tier 2. Уровень не гарантирует
  поддержку расширений: на [странице уровней SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  сказано, что расширения, такие как Tasks, «не обязательны ни для одного уровня».
- **Три проверки — три вопроса.** Восстановление пакетов отвечает на вопрос: «Разрешаются ли закреплённые
  версии?» Успешная проверка с помощью [Inspector 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)
  отвечает на вопрос: «Ответил ли сервер этому конкретному клиенту?» Успешный сценарий
  [проверки соответствия из основного проекта](https://github.com/modelcontextprotocol/conformance)
  отвечает на вопрос: «Ведёт ли себя сервер так, как ожидает этот сценарий?»
  Conformance v0.1.16 был опубликован 2026-03-27, до выхода
  версии 2026-07-28, поэтому проверьте, охватывает ли сценарий целевую версию. Ни одна из
  трёх проверок не сообщает, какая версия использовалась в конкретном соединении. Это показывает
  трассировка.

## Запустите лабораторную работу

Из [`solution/python`](solution/python/README.md)установите закреплённую версию SDK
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

Вторая команда намеренно завершается с кодом 1.
[Решение на Python](solution/python/README.md) перечисляет остальные узлы: молчащий,
возвращающий бессмысленные данные и отклоняющий запрос с ошибкой доступа.

## Проверка

Из `solution/python`выполните:

```powershell
python -W error -m unittest -v test_migration
```

Ожидаются `Ran 25 tests` и `OK`. Набору тестов не нужна сеть; тесты,
ожидающие ответа от молчащего узла, задают тайм-аут 0,5 секунды вместо ожидания через sleep. Набор
также проверяет, что:

- Зафиксированные трассировки до, после и при переходе к резервному варианту подтверждают версии 2025-11-25,
  2026-07-28 и намеренный переход к резервному варианту, а новая запись совпадает с ними
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 отклоняет аннотацию `x-mcp-header` для параметра `float` при
  регистрации инструмента (`test_x_mcp_header_is_validated_at_registration`).
  В [спецификации инструментов](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  эта аннотация разрешена только для целочисленных, строковых и логических параметров.

В [README решения на Python](solution/python/README.md#verify) описано, что подтверждает каждый из 25
тестов.

## Происхождение источников

- Спецификация 2026-07-28:
  [обратная совместимость stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [обратная совместимость Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [управление версиями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [жизненный цикл](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [инструменты](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  и [список изменений](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, и
  `src/mcp/server/mcpserver/tools/base.py`.
  [Заметки к релизу v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  описывают выполняемую при регистрации `x-mcp-header` проверку (#3620).
- Исходный код TypeScript, C#, Java, Rust, Go и Ruby указан в соответствующей
  [карточке](#language-deltas).
- Зафиксированные пиры в `solution/python` используют только стандартную библиотеку для
  формирования передаваемых по сети байтов, поэтому обновление SDK не может изменить то, что они отправляют.

Вернитесь к [пути изучения модуля](../README.md#your-learning-path).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->