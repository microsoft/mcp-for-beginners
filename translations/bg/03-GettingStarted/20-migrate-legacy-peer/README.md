# Мигрирайте от ноемврийски партньор и докажете кой протокол е използван

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Надстройването на SDK не ви казва кой протокол използва връзката ви. Един
клиент, създаден за 2026-07-28, все още може да комуникира с версия 2025-11-25 на стар
сървър и нищо да не се провали. В тази лабораторна работа проверявате стари и нови партньори, преминавате
към ноемврийската редакция само когато сте го разрешили и записвате мрежова следа,
която доказва коя редакция е била използвана.

Представете си телефонен разговор, в който започвате с въпроса: „Говорите ли новия
диалект?“ Ако отговорят на него, продължавате. Ако кажат: „Да, но само
тези версии“, избирате една от тях и продължавате на новия диалект. Ако са
объркани или не отговорят, преминавате към стария диалект, но само ако имате
разрешение. А ако кажат: „Нямате право да се обаждате на този номер“, не
преминавате към друг диалект. Отивате и получавате разрешение.

## Цели на обучението

- Сравнете връзка от 2025-11-25 с връзка от 2026-07-28 на ниво мрежов обмен.
- Проверявайте с `server/discover` и обработвайте всички резултати, определени в спецификацията.
- Създайте клиент, който изисква 2026-07-28 и се проваля с ясна грешка, вместо да преминава към по-стара версия.
- Не допускайте грешките за разрешения до логиката си за преминаване към резервна версия.
- Докладвайте неподдържана функционалност по различен начин от неуспешна.
- Намерете разликите при миграцията за Python, TypeScript, C#, Java и Rust и
  сверете всяка от тях с една обща мрежова стенограма.

## Предварителни изисквания

Първо завършете [заявки без състояние и явни манипулатори](../17-stateless-core/README.md)
. Там се въвеждат `server/discover`, за всяка заявка `_meta`и общата
мрежова стенограма, която лабораторната работа използва отново.

| Език | Среда за изпълнение | Фиксирана версия на SDK | Инструкции |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Решение за Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Решение за TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Решение за C# решение](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Решение за Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Решение за Java](solution/java/README.md) |

Лабораторната работа не изисква интернет връзка. Всеки партньор е локален процес и не са необходими облачни ресурси или
идентификационни данни. Основната пътека е Python, а замразените Python партньори
в [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) обслужват всички езици. Решенията за TypeScript,
C#, Rust и Java използват същите партньори със собственото си SDK и
записват собствена мрежова следа. Java SDK 2.2.0 няма автоматично преминаване към резервна версия, затова решението за Java
прави понижаването на версията явен избор. Всеки език получава и
[карта за миграция](#language-deltas). Go е само справочна бележка.

## Какво се промени между редакциите

В [журнала на промените от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
се премахват `initialize` ръкостискането и сесиите (SEP-2575, SEP-2567). Тези
редове показват промените, които можете да видите в мрежовия обмен:

| | 2025-11-25 (преди) | 2026-07-28 (след) |
| --- | --- | --- |
| Начало | `initialize`, след това `notifications/initialized` | Незадължително `server/discover` проверка |
| Къде се намира версията | В ръкостискането, веднъж на връзка | В `_meta` при всяка заявка |
| Идентичност на сървъра | `serverInfo` в `initialize` резултата | `io.modelcontextprotocol/serverInfo` в резултата `_meta` |
| Състояние | Сесия на връзка (`Mcp-Session-Id` при HTTP) | Няма; всяка заявка е самостоятелна ([жизнен цикъл](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Резултати | Обикновени обекти с резултати | Съдържат `resultType`, например `"complete"` (SEP-2322); списъчните резултати съдържат и `ttlMs` и `cacheScope` (SEP-2549) |
| Несъответствие на версиите | Сървърът избира версия в отговора си | `-32022` `UnsupportedProtocolVersionError` с `data.supported` ([версиониране](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

В Python промяната от страна на сървъра е малка. `MCPServer` замества `FastMCP`, а
същият процес продължава да приема ръкостискане от стар клиент. Затова един сървър,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), създаде както следите от преди
така и тези от след това по-долу:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Промяната в клиента е мястото, където се крие преминаването към по-стара версия. Ръчно създадените слоеве все още използват
2025-11-25 при SDK 2.3.0. `Client` проверява по подразбиране:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

В [картата за Python](cards/python.md) има пълна версия преди и след промяната, с
таблицата с режимите и заснетите следи.

## Прочетете мрежовия обмен: преди, след и при преминаване към резервна версия

Това е анотираната стенограма на лабораторната работа. Тя е съставена от трите фиксирани
следи в [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Всеки `→` или `←`
ред е едно JSON-RPC съобщение в сбит вид, с `…` премахнати полета.
`→` е от клиент към сървър, а `←` е от сървър към клиент.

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
. Това са бележки на клиента, а не съобщения по мрежата. `prove_revision()` игнорира
тях и определя периода само по съобщенията.

> [!TIP]
> Тази стенограма е предназначена за четене. Версията, проверявана от машината, е
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) в
> основния урок за състояние без съхранение. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> я възпроизвежда спрямо сървъра на всеки език, както е показано в
> [Проверете всеки език спрямо една стенограма](#check-every-language-against-one-transcript).

## Решете кога да преминавате към резервна версия

Правилата за [съвместимост назад при stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
гласят, че клиент, който поддържа и двете епохи, **ТРЯБВА** да извърши проверка с `server/discover`
преди която и да е друга заявка. Резултатът определя епохата:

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

Преминаването към резервна версия **НЕ ТРЯБВА** да зависи от един конкретен код за грешка, защото наследените
сървъри отговарят на непозната заявка преди`initialize` съобщение с „дефинирани от реализацията
грешки (обикновено `-32601` или `-32602`) или изобщо не отговарят“
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Резултати при stdio

| Резултат от проверката | Решение според спецификацията | Това, което прави `negotiate()` | SDK 2.3.0 `mode="auto"` | Тест |
| --- | --- | --- | --- | --- |
| (а) `DiscoverResult` | Съвременен. Изберете версия от `supportedVersions`. | Съвременен | Съвременен | `test_discover_success_runs_modern` |
| (б) `-32022` с обща версия | Съвременен. Използвайте посочена версия; не преминавайте към стара версия. | Опитва отново веднъж с тази версия | Опитва отново веднъж | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, няма обща версия | Съвременен. Не преминавайте към стара версия. | `NoMutualVersionError` | Повдига грешка, ако `supported` съдържа само съвременни версии; в противен случай преминава към стара версия | `test_no_mutual_version_never_falls_back` |
| `-32020` или `-32021` | Разпознатите съвременни грешки показват, че сървърът е съвременен | `ModernPeerError` | Преминава към стара версия | `test_other_modern_errors_never_fall_back` |
| (в) `-32601`, `-32602`, друга грешка или резултат, който не е `DiscoverResult` | Наследен. Преминете към стара версия. | Преминава към стара версия само ако е разрешено | Преминава към стара версия | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (г) Няма отговор в рамките на изчакването | Наследен. Преминете към стара версия. | Преминава към стара версия само ако е разрешено; времето за изчакване може да се зададе | Преминава към стара версия след 10 секунди | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Грешка за разрешение (`-32010`, дефиниран от реализацията код, който тази лабораторна работа използва) | Според буквалния текст — „всяка друга грешка“, следователно наследен | `PermissionDeniedError`; никога не преминава към стара версия | Преминава към стара версия | `test_permission_error_on_the_probe_never_falls_back` |

Колоната за SDK е взета от `negotiate_auto` в
`mcp/client/_probe.py` (L52-114). SDK опитва отново при обща `-32022` (L72-77)
и изпраща `initialize` при всяка друга грешка на JSON-RPC (L80-81). Времето за изчакване при проверката е
зададено на `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Редът за разрешенията е единственото умишлено отклонение на лабораторната работа от буквалния текст на
спецификацията. Страницата за
[версионирането](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
гласи, че всичко друго освен разпозната съвременна грешка „показва наследен
сървър“. Лабораторната работа третира грешката за разрешение като липса на доказателства и в двете посоки и
прекратява обработката. Клиентът винаги може да постъпи така: клиент само за съвременни версии така или иначе ще се провали тук,
а изпращането на `initialize` без разрешение не решава
проблема с разрешенията.

### Резултати при Streamable HTTP

При HTTP клиент, съвместим с двете епохи, **МОЖЕ** първо да опита съвременна заявка. При
`400 Bad Request`, той **ТРЯБВА** да провери тялото: разпозната съвременна грешка
означава да опита отново или да коригира заявката, а празно или неразпознато тяло означава
преминаване към стара версия
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Отговор | Тази лабораторна работа | Тест |
| --- | --- | --- |
| 400 с празно тяло | Възможен наследен сървър. Преминава към стара версия само ако е разрешено. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 или 403 | `PermissionDeniedError`, дори когато преминаването към стара версия е разрешено | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx или изтичане на времето за изчакване | `PeerUnavailableError`. Прекъсването на услугата не доказва коя епоха се използва. | Покрито от кода на правилата; няма фиксиран партньор |

Правилото за HTTP се отнася до `400` телата. Един `401` или `403` идва от
[упълномощаването](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, а не от версионирането, затова лабораторната работа никога не го приема за доказателство за епохата. Политиката за проверки на TypeScript SDK
взема същото решение. SDK 2.3.0 `mode="auto"` не го прави: при HTTP
обикновен 401 се превръща в JSON-RPC грешка и клиентът преминава към стара версия.
`test_sdk_auto_mode_downgrades_on_a_bare_401` документира това поведение, за да
видите защо лабораторната работа добавя обвивка около него.

> [!IMPORTANT]
> Понижаването на версията заради липсващ токен скрива истинския проблем. Клиентът
> се свързва с версия 2025-11-25, а после се проваля или работи с по-малко функции и
> никой не проверява идентификационните данни. Повдигайте грешките за разрешения, преди да преценявате
> епохата.

## Накарайте тихото понижаване на версията да се проваля

Матрицата за съвместимост в спецификацията гласи, че клиент само за съвременни версии се проваля при наследен
сървър, а клиентът **ТРЯБВА** първо да извърши проверка, така че да се провали
детерминистично и „да покаже на потребителя грешка, по която може да се предприеме действие“
([версиониране](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Лабораторната работа налага това по два начина:

1. **При свързване.** `negotiate(allow_legacy=False)` повдига грешка
   `DowngradeRefusedError` когато проверката показва, че сървърът е наследен.
2. **От мрежовата следа.** `require_modern(records)` повдига грешка `SilentDowngradeError`
   освен ако в мрежата не се вижда успешно `server/discover` и всяка следваща
   заявка не е изпратила `2026-07-28` в `_meta`. Използвайте го като проверка в CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` обхваща и двете.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` показва
защо втората проверка е важна: `Client(mode="2026-07-28")` не изпраща проверка, затова
старият партньор обработва `tools/call` преди SDK да отхвърли отговора. Следата
показва, че извикването е изпълнено, а `require_modern` отбелязва това.

## Неподдържано не означава неуспешно

Когато партньор не обявява дадена възможност или не посочва даден инструмент, лабораторната работа
отчита `unsupported` и не изпраща нищо. Резултат `failed` означава, че заявката
е изпратена и нещо се е объркало: грешка в JSON-RPC, `isError`, или резултат, който
нарушава `outputSchema`на инструмента. Двата случая изискват различни решения. При неподдържана възможност
избирате друг подход. При неуспех проучвате причината.

В [спецификацията на инструментите](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
се посочва, че сървърите **ТРЯБВА** да връщат структурирани резултати, които съответстват на изходната
схема, а клиентите **СЛЕДВА** да ги валидират. SDK 2.3.0 извършва валидация при
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) и подава грешка „Invalid structured content returned by tool“ (L1154).
Лабораторното упражнение отчита това като `failed`и в двата периода.

| Случай | Резултат | Тест |
| --- | --- | --- |
| `structuredContent` съответства на `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` нарушава `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| По-стар партньор без възможността за ресурси | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Разлики по езици

Всеки SDK запазва 2025-11-25 като стандартна версия някъде в настройките си, така че само надграждането може
да ви остави на старата ревизия. Тази таблица показва какво да промените. Всяка карта съдържа
подробностите и съответните редове от изходния код.

| Език | Преди (стил 2025-11-25) | След (2026-07-28) | Риск от връщане към по-стара версия | Източник | Карта |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` с `mode="auto"` или `mode="2026-07-28"` | При HTTP `mode="auto"` преминава към по-стара версия при обикновен 401; при фиксирана версия не се изпраща пробна заявка | [Мигриране към v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server и core 2.4.0 плюс `@modelcontextprotocol/node` 2.1.2; `serveStdio()` или `createMcpHandler()` с `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Стандартният `connect()` все още използва първоначалното договаряне от 2025 г. | [Поддръжка на 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP с поддържане на състояние; `ProtocolVersion` е оставен на по-ранна ревизия | `ProtocolVersion = "2026-07-28"` в опциите на сървъра и клиента; `WithHttpTransport(o => o.Stateless = true)` | Клиент без фиксирана версия се връща към по-стара след 5-секунден `DiscoverProbeTimeout`, който може да изтече при студен старт | [Издание v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` и `.client`, включително по-стария сървър без поддържане на състояние | `io.modelcontextprotocol.modern.server.McpServer` и `.modern.client.McpClient`; Spring AI `protocol=MODERN` | По-старият сървър без състояние не използва 2026-07-28; Spring AI остава на старата версия без тази настройка | [Издание v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` с `ClientLifecycleMode::Discover` или `Auto`; `with_legacy_session_mode(false)` | `serve()` все още изпълнява `initialize` | [Издание rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go и Ruby не са отделни направления в този курс.
[Справочните бележки за Go и Ruby](cards/reference-go-ruby.md) разглеждат
`StreamableHTTPOptions.Stateless` в Go 1.9.0 и шината за абонаменти в Ruby 1.13.0.

> [!NOTE]
> Редовете с разликите са базирани на бележките за маркираните издания и изходния код на всеки SDK.
> Общата последователност от заявки и отговори по-долу е изпълнена на всеки език на 2026-12-04. Всяка карта
> посочва кои от останалите си примери е изпълнил авторът ѝ.

### Проверете всеки език с една и съща последователност

Основният сървър без поддържане на състояние за всеки език възпроизвежда една и съща последователност от девет стъпки
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) с
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Изпълнете всеки от
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Език | Папка | Компилиране | Тест на последователността | Изпълнен тук |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Да: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` след това `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Да, с обходно решение за stdio (вижте по-долу) |
| C# | `dotnet` | `dotnet restore` след това `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Да: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Да: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Да: `Ran 1 test`, `OK` |

Командите използват пътища за Windows. В macOS или Linux използвайте наклонени черти надясно.
Примерният CI изпълнява същата последователност за всичките пет езика.

Последователността разкри едно отклонение в SDK. В TypeScript SDK 2.4.0 `serveStdio`
спира да проверява версията на протокола след първата модерна заявка, така че
неподдържана версия достигна до сървъра, вместо да бъде върнат `-32022`.
Решението за TypeScript добавя обозначена проверка за всяка заявка.
[Картата за TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
я обяснява.

В [матрицата на възможностите](capability-matrix.md) за всяка функционалност и
език са посочени тестът, който я доказва, случаите, които се очаква да са
неподдържани, и причината дадена клетка да е UNVERIFIED.

Незадължителното [датирано наблюдение на отдалечена услуга](remote-observations/README.md) показва
защо това разграничение е важно: на 5 декември Microsoft Learn отказа модерното
откриване, докато отделно избрана стара връзка договори 2025-06-18.
Записите не променят юлската цел на курса. Обичайното лабораторно упражнение остава офлайн.

## Нивата и инструментите отговарят на различни въпроси

- **Нива на SDK.** В [списъка с SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust и Ruby са на ниво 1, а Java е на ниво 2. Нивото не гарантира
  поддръжка на разширения: [страницата за нивата на SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  посочва, че разширения като Tasks „не са задължителни за никое ниво“.
- **Три проверки, три въпроса.** Възстановяването на пакетите отговаря на въпроса „Могат ли фиксираните
  версии да бъдат намерени и заредени?“. Успешната проверка с [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  отговаря на въпроса „Отговори ли този сървър на този конкретен клиент?“. Успешен сценарий за
  [съответствие от проекта източник](https://github.com/modelcontextprotocol/conformance)
  отговаря на въпроса „Държи ли се сървърът според очакванията на този сценарий?“.
  Conformance v0.1.16 е публикуван на 2026-03-27, преди ревизията
  от 2026-07-28, затова проверете дали сценарият покрива целевата ви ревизия. Нито една от
  трите проверки не показва коя ревизия е използвала конкретна връзка. Проследяването
  показва това.

## Изпълнете лабораторното упражнение

От [`solution/python`](solution/python/README.md)инсталирайте фиксирания SDK
и изпробвайте модерен партньор, а след това и по-стар:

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

Втората команда умишлено завършва с код 1.
[Решението за Python](solution/python/README.md) изброява останалите партньори: един, който не отговаря,
един, който връща невалидни данни, и един, който отказва с грешка за права на достъп.

## Проверка

От `solution/python`изпълнете:

```powershell
python -W error -m unittest -v test_migration
```

Очаквайте `Ran 25 tests` и `OK`. Наборът от тестове не изисква мрежа, а тестовете,
които чакат неотговарящ партньор, задават време за изчакване от 0,5 секунди, вместо да приспиват изпълнението. Той
проверява също, че:

- Записаните в хранилището проследявания преди, след и при връщане към по-стара версия доказват съответно 2025-11-25,
  2026-07-28 и умишлено връщане към по-стара версия, а нов запис съответства на тях
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 отхвърля анотация `x-mcp-header` върху параметър `float` при
  регистриране на инструмента (`test_x_mcp_header_is_validated_at_registration`).
  В [спецификацията на инструментите](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  тази анотация е разрешена само за параметри от тип цяло число, низ и булева стойност.

В [README на решението за Python](solution/python/README.md#verify) е описано какво доказва всеки от всичките 25
теста.

## Произход на източниците

- Спецификация 2026-07-28:
  [обратна съвместимост на stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [обратна съвместимост на Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [управление на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [жизнен цикъл](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [инструменти](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  и [списък с промените](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, и
  `src/mcp/server/mcpserver/tools/base.py`.
  [Бележките към изданието v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  описват валидацията на `x-mcp-header` при регистрация (#3620).
- Източниците за TypeScript, C#, Java, Rust, Go и Ruby са изброени във всяка
  [карта](#language-deltas).
- Фиксираните партньори в `solution/python` използват само стандартната библиотека за
  байтовете, изпращани по мрежата, така че надграждането на SDK не може да промени изпращаното от тях.

Върнете се към [учебната пътека на модула](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->