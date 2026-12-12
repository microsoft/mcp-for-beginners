# Мигрирайте партньор от ноември и докажете кой протокол е използван

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Надстройването на SDK не ви казва кой протокол използва връзката ви. Един
клиент, създаден за 2026-07-28, все пак може да комуникира с версия 2025-11-25 на стар
сървър и нищо да не се провали. В тази лабораторна работа проверявате стари и нови партньори, преминавате
към редакцията от ноември само когато сте го разрешили и записвате мрежова следа,
която доказва коя редакция е била използвана.

Представете си телефонен разговор, в който започвате с въпроса: „Говорите ли новия
диалект?“ Ако отговорят с „да“, продължавате. Ако кажат: „Да, но само
тези версии“, избирате една от тях и продължавате да използвате новия диалект. Ако са
объркани или не отговорят, преминавате към стария диалект, но само ако имате
разрешение. А ако кажат: „Нямате право да се обаждате на този номер“, не
преминавате към друг диалект. Отивате и получавате разрешение.

## Цели на обучението

- Сравнете мрежовия трафик при връзка по 2025-11-25 и при връзка по 2026-07-28.
- Проверявайте с `server/discover` и обработвайте всички резултати, определени в спецификацията.
- Създайте клиент, който изисква 2026-07-28 и съобщава за неуспех ясно, вместо да преминава към по-стара версия.
- Не допускайте грешки с разрешенията до логиката за резервен вариант.
- Докладвайте за неподдържана функционалност по различен начин от неуспешна.
- Намерете разликите при миграцията за Python, TypeScript, C#, Java и Rust и
  сверете всяка от тях с една обща мрежова следа.

## Предварителни изисквания

Първо завършете урока за [заявки без състояние и изрични манипулатори](../17-stateless-core/README.md)
Там се въвеждат `server/discover`, за всяка заявка `_meta`и общата
мрежова следа, която тази лабораторна работа използва повторно.

| Език | Среда за изпълнение | Заключена версия на SDK | Инструкции |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решение на Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Решение на TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Решение на C# решение](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Решение на Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Решение на Java](solution/java/README.md) |

Лабораторната работа е офлайн. Всички партньори са локални процеси и не са необходими
ресурси в облака или идентификационни данни. Основният вариант е на Python, а замразените партньори на Python
в [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) обслужват всички езици. Решенията на TypeScript,
C#, Rust и Java управляват същите партньори със собственото си SDK и
записват свои следи. Java SDK 2.2.0 няма автоматично преминаване към резервен вариант, затова решението на Java
прави преминаването към по-стара версия изричен избор. Всеки език има и
[карта за миграция](#language-deltas). Go е само справочна бележка.

## Какво се промени между редакциите

Дневникът на промените за [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
премахва `initialize` ръкостискането и сесиите (SEP-2575, SEP-2567). Тези
редове показват промените, които можете да видите в мрежовия трафик:

| | 2025-11-25 (преди) | 2026-07-28 (след) |
| --- | --- | --- |
| Начало | `initialize`, след това `notifications/initialized` | Незадължителна `server/discover` проверка |
| Къде се намира версията | При ръкостискането, веднъж на връзка | В `_meta` при всяка заявка |
| Идентичност на сървъра | `serverInfo` в `initialize` резултата | `io.modelcontextprotocol/serverInfo` в резултата `_meta` |
| Състояние | Една сесия на връзка (`Mcp-Session-Id` в HTTP) | Няма; всяка заявка е самостоятелна ([жизнен цикъл](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Резултати | Обикновени обекти с резултати | Съдържат `resultType`, например `"complete"` (SEP-2322); резултатите със списъци съдържат и `ttlMs` и `cacheScope` (SEP-2549) |
| Несъответствие на версиите | Сървърът избира версия в отговора си | `-32022` `UnsupportedProtocolVersionError` с `data.supported` ([управление на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

В Python промяната на сървъра е малка. `MCPServer` заменя `FastMCP`, а
същият процес продължава да приема ръкостискането на клиент от стара версия. Ето защо един сървър,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), генерира следите преди
и след промяната, показани по-долу:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Промяната в клиента е мястото, където може да се скрие преминаването към по-стара версия. Слоевете, създадени ръчно, все още използват
2025-11-25 при SDK 2.3.0. `Client` извършва проверка по подразбиране:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Картата на [Python](cards/python.md) съдържа пълните данни преди и след, както и
таблицата с режимите и заснетите следи.

## Прочетете мрежовия трафик: преди, след и при преминаване към резервен вариант

Това е анотираният транскрипт на лабораторната работа. Той е съставен от трите налични
следи в [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Всеки `→` или `←`
ред е едно съобщение JSON-RPC в съкратен вид, като `…` показва кои полета са съкратени.
`→` е от клиента към сървъра, а `←` е от сървъра към клиента.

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

Файловете със следите съдържат и `event` записи като `probe` и `negotiated`.
Това са бележки на клиента, а не мрежови съобщения. `prove_revision()` ги игнорира
и определя епохата само въз основа на съобщенията.

> [!TIP]
> Този транскрипт е за прочит. Този, който се проверява автоматично, е
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) в основния урок за
> заявки без състояние. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> го изпълнява повторно спрямо сървъра на всеки език, както е показано в
> [Сверете всеки език с един транскрипт](#check-every-language-against-one-transcript).

## Решете кога да преминете към резервен вариант

Правилата за [обратна съвместимост чрез stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
казват, че клиент, поддържащ и двете епохи, **ТРЯБВА** да провери с `server/discover`
преди всяка друга заявка. Резултатът определя епохата:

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

Преминаването към резервен вариант **НЕ ТРЯБВА** да зависи от един конкретен код за грешка, защото старите
сървъри отговарят на неизвестна заявка`initialize` с „грешки, чието поведение се определя от реализацията
и често са (или `-32601` или не отговарят изобщо“ `-32602`) stdio
([резултати при stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Резултат от проверката

| Решение според спецификацията | Това, което прави | тази лабораторна работа `negotiate()` | SDK 2.3.0 `mode="auto"` | Тест |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Съвременен. Изберете версия от `supportedVersions`. | Съвременен | Съвременен | `test_discover_success_runs_modern` |
| (b) `-32022` с обща версия | Съвременен. Използвайте посочена версия; не преминавайте към резервен вариант. | Опитва отново веднъж с тази версия | Опитва отново веднъж | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, няма обща версия | Съвременен. Не преминавайте към резервен вариант. | `NoMutualVersionError` | Предизвиква грешка, ако `supported` съдържа само съвременни версии; иначе преминава към резервен вариант | `test_no_mutual_version_never_falls_back` |
| `-32020` или `-32021` | Разпознатите съвременни грешки показват, че сървърът е съвременен | `ModernPeerError` | Преминава към резервен вариант | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, друга грешка или резултат, който не е `DiscoverResult` | Стар. Преминете към резервен вариант. | Преминава към резервен вариант само ако е разрешено | Преминава към резервен вариант | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Няма отговор в рамките на изчакването | Стар. Преминете към резервен вариант. | Преминава към резервен вариант само ако е разрешено; времето за изчакване може да се зададе | Преминава към резервен вариант след 10 секунди | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Грешка с разрешенията (`-32010`, код, чието значение се определя от реализацията и който тази лабораторна работа използва) | Според буквалния текст — „всяка друга грешка“, следователно стар | `PermissionDeniedError`; никога не преминава към резервен вариант | Преминава към резервен вариант | `test_permission_error_on_the_probe_never_falls_back` |

Колоната за SDK се основава на `negotiate_auto` в
`mcp/client/_probe.py` (L52-114). SDK опитва отново при обща `-32022` (L72-77)
и изпраща `initialize` при всяка друга грешка JSON-RPC (L80-81). Времето за изчакване при проверката
е `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Редът за разрешенията е единственото умишлено отклонение на лабораторната работа от буквалния текст на
спецификацията. Страницата за
[управление на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
казва, че всичко освен разпозната съвременна грешка „показва, че сървърът е стар“.
Лабораторната работа третира грешка с разрешенията като доказателство, което не сочи в нито една посока, и
спира. Клиентът винаги може да направи това: клиент, поддържащ само съвременни версии, така или иначе ще се провали тук,
а `initialize` изпратен без разрешение, не решава проблема с
разрешенията.

### Резултати при Streamable HTTP

При HTTP клиент, поддържащ и двете епохи, **МОЖЕ** първо да опита съвременна заявка. При
`400 Bad Request`, той **ТРЯБВА** да провери тялото: разпозната съвременна грешка
означава да опита отново или да коригира заявката, а празно или неразпознато тяло означава
преминаване към резервен вариант
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Отговор | Тази лабораторна работа | Тест |
| --- | --- | --- |
| 400 с празно тяло | Възможен стар сървър. Преминава към резервен вариант само ако е разрешено. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 или 403 | `PermissionDeniedError`, дори когато е разрешено използването на стар вариант | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx или изтекло време за изчакване | `PeerUnavailableError`. Проблемът с услугата не е доказателство за епохата. | Покрито от кода на правилата; няма замразен партньор |

Правилото за HTTP се отнася до `400` телата. Една `401` или `403` идва от
[авторизацията](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, а не от управлението на версиите, затова лабораторната работа никога не я тълкува като указание за епохата. Правилата за проверка в SDK на TypeScript
вземат същото решение. SDK 2.3.0 обаче `mode="auto"` не го прави: при HTTP
обикновен отговор 401 се превръща в грешка JSON-RPC и клиентът преминава към по-стара версия.
`test_sdk_auto_mode_downgrades_on_a_bare_401` записва това поведение, за да
видите защо лабораторната работа го обгръща.

> [!IMPORTANT]
> Преминаването към по-стара версия заради липсващ токен прикрива истинския проблем. Клиентът
> се свързва чрез 2025-11-25, после се проваля или работи с по-малко функции, а
> никой не проверява идентификационните данни. Преди да обмисляте
> епохата, докладвайте за грешки с разрешенията.

## Накарайте неуспешното незабелязано преминаване към по-стара версия да доведе до грешка

Матрицата за съвместимост в спецификацията казва, че клиент, поддържащ само съвременни версии, ще се провали при стар
сървър, а клиентът **ТРЯБВА** първо да провери, за да се провали
предвидимо и „да покаже на потребителя грешка, по която може да се предприеме действие“
([управление на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Лабораторната работа налага това по два начина:

1. **При свързване.** `negotiate(allow_legacy=False)` предизвиква грешка
   `DowngradeRefusedError` когато проверката показва стар сървър.
2. **От следата.** `require_modern(records)` предизвиква грешка `SilentDowngradeError`
   освен ако в мрежовия трафик няма успешно `server/discover` и всяка следваща
   заявка не е изпратена с `2026-07-28` в `_meta`. Използвайте го като проверка в CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` покрива и двата случая.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` показва
защо втората проверка е важна: `Client(mode="2026-07-28")` не изпраща проверка, така че
старият партньор изпълнява заявката, `tools/call` преди SDK да отхвърли отговора. Следата
показва, че извикването е изпълнено, а `require_modern` го сигнализира.

## Неподдържано не означава неуспешно

Когато партньорът не обявява дадена възможност или не включва даден инструмент в списъка си, лабораторната работа
докладва `unsupported` и не изпраща нищо. Резултат `failed` означава, че заявката
е изпратена и нещо се е объркало: JSON-RPC грешка, `isError`или резултат, който
нарушава `outputSchema`на инструмента. Двете изискват различни корекции. Неподдържан
означава, че избирате друг подход. Неуспешен означава, че разследвате.

Спецификацията за [инструментите](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
казва, че сървърите **ТРЯБВА** да връщат структурирани резултати, съответстващи на схемата за изход,
а клиентите **БИ ТРЯБВАЛО** да ги валидират. SDK 2.3.0 ги валидира при
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) и извежда грешката „Invalid structured content returned by tool“ (L1154). Лабораторното упражнение отчита това като
и в двете епохи. `failed`като

| Случай | Резултат | Проверка |
| --- | --- | --- |
| `structuredContent` съвпада `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` нарушава `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Стар peer без възможност за resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Разлики между езиците

Във всеки SDK някъде 2025-11-25 остава стойността по подразбиране, така че само надстройването може
да ви остави на старата редакция. Тази таблица показва какво да промените. Всяка карта съдържа
подробностите и редовете в изходния код.

| Език | Преди (в стила на 2025-11-25) | След (2026-07-28) | Капан при понижаване на версията | Източник | Карта |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` с `mode="auto"` или `mode="2026-07-28"` | При HTTP, `mode="auto"` се връща към по-стара версия при обикновен 401; фиксираната версия не изпраща проба | [Мигриране към v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server и core 2.4.0 плюс `@modelcontextprotocol/node` 2.1.2; `serveStdio()` или `createMcpHandler()` с `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Настройката по подразбиране `connect()` все още използва handshake от 2025 г. | [Поддръжка на 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Stateful HTTP; `ProtocolVersion` останал на по-ранна редакция | `ProtocolVersion = "2026-07-28"` за опциите на сървъра и клиента; `WithHttpTransport(o => o.Stateless = true)` | Клиент без фиксирана версия преминава към по-стара след 5 секунди `DiscoverProbeTimeout`, което при студен старт може да бъде пропуснато | [Издание v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` и `.client`, включително legacy stateless server | `io.modelcontextprotocol.modern.server.McpServer` и `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Legacy stateless не е 2026-07-28; Spring AI остава legacy без тази настройка | [Издание v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` с `ClientLifecycleMode::Discover` или `Auto`; `with_legacy_session_mode(false)` | `serve()` все още работи `initialize` | [Издание rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go и Ruby не са включени в курса. Бележките за
[Go и Ruby](cards/reference-go-ruby.md) обхващат
`StreamableHTTPOptions.Stateless` на Go 1.9.0 и шината за абонаменти на Ruby 1.13.0.

> [!NOTE]
> Редовете с разликите са взети от бележките към маркираните издания на всеки SDK и от изходния код. Общият
> транскрипт по-долу беше изпълнен на всеки език на 2026-12-04. Всяка карта
> посочва кои от останалите нейни фрагменти е изпълнил авторът ѝ.

### Проверете всеки език с един и същ транскрипт

Stateless core server-ът на всеки език възпроизвежда същия деветстъпков
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) транскрипт
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Изпълнете всеки от тях от
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Език | Папка | Компилация | Тест на транскрипта | Изпълнете тук |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Да: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` след това `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Да, с обходно решение за stdio (вижте по-долу) |
| C# | `dotnet` | `dotnet restore` след това `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Да: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Да: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Да: `Ran 1 test`, `OK` |

Командите използват пътища за Windows. В macOS или Linux използвайте наклонени черти.
Примерните CI изпълнения използват един и същ транскрипт за всичките пет езика.

В транскрипта беше установено едно отклонение на SDK. В TypeScript SDK 2.4.0 `serveStdio`
спира да проверява версията на протокола след първата съвременна заявка, така че неподдържана
версия стигна до сървъра, вместо да бъде върната `-32022`. Решението за
TypeScript добавя означена проверка за всяка заявка. Картата за
[TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
обяснява това.

Матрицата на [възможностите](capability-matrix.md) посочва за всяка функция и
език теста, който я доказва, случаите, които се очаква да са
неподдържани, и причината дадена клетка да е UNVERIFIED.

Незадължителното [датирано отдалечено наблюдение](remote-observations/README.md) показва
защо тази разлика е важна: на 5 декември Microsoft Learn отказа съвременното
откриване, докато отделно избрана legacy връзка договори 2025-06-18.
Заснетите данни не променят юлската цел на курса. Обичайното лабораторно упражнение остава офлайн.

## Нивата и инструментите отговарят на различни въпроси

- **Нива на SDK.** В [списъка със SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust и Ruby са от ниво 1, а Java — от ниво 2. Нивото не гарантира
  поддръжка на разширения: страницата за [нивата на SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  казва, че разширения като Tasks „не са задължителни за никое ниво“.
- **Три проверки, три въпроса.** Възстановяването на пакетите отговаря на въпроса „Разрешават ли се закачените
  версии?“ Успешното изпълнение в [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  отговаря на въпроса „Отговори ли този сървър на този клиент?“ Успешният
  [сценарий за съответствие с upstream](https://github.com/modelcontextprotocol/conformance)
  отговаря на въпроса „Работи ли сървърът така, както очаква този сценарий?“
  Conformance v0.1.16 беше публикуван на 2026-03-27, преди редакцията от 2026-07-28,
  затова проверете дали даден сценарий обхваща целевата редакция. Нито една от
  трите проверки не ви казва коя редакция е използвала конкретна връзка. Това се вижда в трасето.
  То го показва.

## Изпълнете лабораторното упражнение

От [`solution/python`](solution/python/README.md), инсталирайте фиксираната версия на SDK
и опитайте първо съвременен peer, а след това legacy peer:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Очакван изход:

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

Втората команда умишлено завършва с код 1. Решението за
[Python](solution/python/README.md) описва останалите peer-ове: един, който мълчи, един с некоректни данни и един, който отказва с грешка за разрешение.
като отказва с грешка за разрешение.

## Проверка

От `solution/python`, изпълнете:

```powershell
python -W error -m unittest -v test_migration
```

Очаквайте `Ran 25 tests` и `OK`. Наборът тестове не изисква мрежа, а тестовете
които изчакват мълчалив peer, преминават след изчакване от 0,5 секунди, вместо да заспиват. Той
проверява също, че:

- Записаните трасета за преди, след и резервния вариант доказват 2025-11-25,
  2026-07-28 и умишлено връщане към по-стара версия, а ново заснемане съвпада с тях
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 отхвърля `x-mcp-header` анотация върху `float` параметър, когато
  регистрирате инструмента (`test_x_mcp_header_is_validated_at_registration`).
  Спецификацията за [инструментите](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  разрешава анотацията само за параметри от тип integer, string и boolean.

Файлът README на [решението за Python](solution/python/README.md#verify) свързва всичките 25
теста с нещата, които доказват.

## Произход на източниците

- Спецификация 2026-07-28:
  [обратна съвместимост на stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [обратна съвместимост на Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [версии](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [жизнен цикъл](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [инструменти](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  и [дневник на промените](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, както и
  `src/mcp/server/mcpserver/tools/base.py`. Бележките към изданието
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  описват валидирането при `x-mcp-header` регистрация (#3620).
- Изходните кодове за TypeScript, C#, Java, Rust, Go и Ruby са посочени във всяка
  [карта](#language-deltas).
- Замразените peer-ове в `solution/python` използват само стандартната библиотека за
  своите байтове на ниво wire, така че надстройка на SDK не може да промени изпращаните от тях данни.

Върнете се към [учебния път на модула](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->