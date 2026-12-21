# Мігруйте листопадового співрозмовника й доведіть, який протокол використовувався

> У цьому уроці використовується [специфікація MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Оновлення SDK не дає змоги визначити, який протокол використовує ваше з’єднання.
Клієнт, створений для 2026-07-28, усе ще може спілкуватися з сервером старої версії за протоколом 2025-11-25,
і жодної помилки не виникне. У цій лабораторній роботі ви перевірите старих і нових співрозмовників, перейдете
до редакції за листопад лише тоді, коли це дозволено, і запишете трасування обміну даними
яке доводить, яка редакція використовувалася.

Уявіть телефонну розмову, у якій ви починаєте з питання: «Ви розмовляєте новим
діалектом?» Якщо співрозмовник відповідає ним, ви продовжуєте. Якщо каже: «Так, але лише
цими версіями», ви обираєте одну з них і продовжуєте новим діалектом. Якщо співрозмовник
не розуміє вас або не відповідає, ви переходите на старий діалект, але лише якщо маєте
на це дозвіл. А якщо він каже: «Вам не дозволено телефонувати за цим номером», ви
не переходите на інший діалект. Ви отримуєте дозвіл.

## Цілі навчання

- Порівняти обмін даними через з’єднання 2025-11-25 і 2026-07-28.
- Перевірити за допомогою `server/discover` та обробити всі випадки, визначені специфікацією.
- Створити клієнт, якому потрібен 2026-07-28, і який голосно повідомляє про помилку замість переходу на старішу версію.
- Не включати помилки дозволу до логіки переходу на старішу версію.
- Повідомляти про непідтримувану функцію інакше, ніж про помилку.
- Знайти відмінності міграції для Python, TypeScript, C#, Java та Rust і
  перевірити кожну мову за спільним трасуванням обміну даними.

## Попередні вимоги

Спершу пройдіть урок [запити без збереження стану та явні дескриптори](../17-stateless-core/README.md)
. У ньому описано `server/discover`, для кожного запиту `_meta`та спільне трасування обміну даними, яке повторно використовується в цій лабораторній роботі.
У цій лабораторній роботі повторно використовується наведене трасування обміну даними.

| Мова | Середовище виконання | Зафіксована версія SDK | Інструкції |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Рішення для Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Рішення для TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Рішення для C# рішення](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Рішення для Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Рішення для Java](solution/java/README.md) |

Лабораторна робота виконується офлайн. Кожен співрозмовник — локальний процес, хмарні ресурси чи
облікові дані не потрібні. Основний напрям — Python, а зафіксовані вузли Python
у [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) обслуговують усі мови. Рішення для TypeScript,
C#, Rust і Java використовують ті самі вузли зі своїми SDK і
записують власні трасування. У Java SDK 2.2.0 немає автоматичного переходу на старішу версію, тож рішення для Java
робить пониження версії явним вибором. Для кожної мови також є
[картка міграції](#language-deltas). Go наведено лише як довідкову примітку.

## Що змінилося між редакціями

У [журналі змін 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
вилучено `initialize` рукостискання та сеанси (SEP-2575, SEP-2567). Ці
рядки описують зміни, які можна побачити в обміні даними:

| | 2025-11-25 (до) | 2026-07-28 (після) |
| --- | --- | --- |
| Початок | `initialize`, потім `notifications/initialized` | Необов’язкове `server/discover` зондування |
| Де зберігається версія | У рукостисканні, один раз на з’єднання | У `_meta` у кожному запиті |
| Ідентичність сервера | `serverInfo` у `initialize` результаті | `io.modelcontextprotocol/serverInfo` у результаті `_meta` |
| Стан | Сеанс для кожного з’єднання (`Mcp-Session-Id` через HTTP) | Немає; кожен запит обробляється окремо ([життєвий цикл](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Результати | Звичайні об’єкти результатів | Містять `resultType`, наприклад `"complete"` (SEP-2322); результати зі списками також містять `ttlMs` і `cacheScope` (SEP-2549) |
| Невідповідність версій | Сервер вибирає версію у своїй відповіді | `-32022` `UnsupportedProtocolVersionError` із `data.supported` ([керуванням версіями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

У Python зміни на сервері невеликі. `MCPServer` замінює `FastMCP`, і той самий
процес усе ще приймає рукостискання від клієнта старої версії. Саме тому один сервер
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)створив і трасування до
та після змін, наведені нижче:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Саме в змінах клієнта ховається пониження версії. Самостійно створені рівні й далі використовують
2025-11-25 із SDK 2.3.0. `Client` типово виконує зондування:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

У [картці Python](cards/python.md) наведено повні версії до і після змін, а також
таблицю режимів і записані трасування.

## Прочитайте обмін даними: до, після та перехід на старішу версію

Це анотоване трасування для лабораторної роботи. Воно побудоване на основі трьох зафіксованих
трасувань у [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Кожен `→` або `←`
рядок — це одне повідомлення JSON-RPC у компактному вигляді, з `…` обрізаними полями.
`→` означає напрямок від клієнта до сервера, а `←` — від сервера до клієнта.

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

Файли трасувань також містять `event` записи, як-от `probe` і `negotiated`.
. Це нотатки клієнта, а не повідомлення обміну даними. `prove_revision()` ігнорує
їх і визначає період лише за повідомленнями.

> [!TIP]
> Це трасування призначене для читання. Версія, що перевіряється автоматично, міститься
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) в
> уроці про основу запитів без збереження стану. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> відтворює його на сервері будь-якої мови, як показано в розділі
> [Перевірте кожну мову за одним трасуванням](#check-every-language-against-one-transcript).

## Визначте, коли переходити на старішу версію

Правила [зворотної сумісності для stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
вказують, що клієнт, який підтримує обидва періоди, **МАЄ** виконати зондування за допомогою `server/discover`
перед будь-яким іншим запитом. Результат визначає період:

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

Перехід на старішу версію **НЕ МОЖНА** прив’язувати до одного конкретного коду помилки, оскільки за невідомий запит
до`initialize` сервери старої версії відповідають помилками, визначеними реалізацією,
помилками, (зазвичай `-32601` або `-32602`) не відповідають узагалі»
([для stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Випадки stdio

| Результат зондування | Вимога специфікації | Цей `negotiate()` | SDK 2.3.0 `mode="auto"` | Тест |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Сучасна версія. Вибрати версію з `supportedVersions`. | Сучасна версія | Сучасна версія | `test_discover_success_runs_modern` |
| (b) `-32022` зі спільною версією | Сучасна версія. Використати вказану версію; не переходити на старішу. | Повторює запит один раз із цією версією | Повторює один раз | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, спільної версії немає | Сучасна версія. Не переходити на старішу. | `NoMutualVersionError` | Видає помилку, якщо `supported` перелічено лише сучасні версії; інакше переходить на старішу | `test_no_mutual_version_never_falls_back` |
| `-32020` або `-32021` | Розпізнані помилки сучасної версії свідчать про сучасний сервер | `ModernPeerError` | Переходить на старішу версію | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, інша помилка або результат, який не є `DiscoverResult` | Застаріла версія. Перейти на старішу. | Переходить на старішу версію лише за наявності дозволу | Переходить на старішу версію | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Немає відповіді протягом часу очікування | Застаріла версія. Перейти на старішу. | Переходить на старішу версію лише за наявності дозволу; час очікування можна налаштувати | Переходить на старішу версію через 10 секунд | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Помилка дозволу (`-32010`, код, визначений реалізацією, який використовується в цій лабораторній роботі) | За буквальним формулюванням — «будь-яка інша помилка», отже застаріла версія | `PermissionDeniedError`; ніколи не переходить на старішу версію | Переходить на старішу версію | `test_permission_error_on_the_probe_never_falls_back` |

Дані для стовпця SDK взято з `negotiate_auto` у
`mcp/client/_probe.py` (L52-114). SDK повторює запит за спільної `-32022` (L72-77)
і надсилає `initialize` за будь-якої іншої помилки JSON-RPC (L80-81). Час очікування зондування
становить `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Рядок про дозвіл — це єдине свідоме відхилення лабораторної роботи від буквального формулювання
специфікації. Сторінка
[керування версіями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
вказує, що будь-що, крім розпізнаної помилки сучасної версії, «свідчить про застарілий
сервер». У цій лабораторній роботі помилка дозволу не вважається свідченням на користь жодного варіанта, і
робота зупиняється. Клієнт завжди може так вчинити: клієнт, якому потрібна лише сучасна версія,
у будь-якому разі завершиться помилкою, а `initialize` надісланий без дозволу, не розв’язує
проблему з дозволом.

### Випадки Streamable HTTP

У HTTP клієнт, що підтримує обидва періоди, **МОЖЕ** спочатку спробувати сучасний запит. Для
`400 Bad Request`він **МАЄ** перевірити тіло відповіді: розпізнана помилка сучасної версії
означає, що запит треба повторити або виправити, а порожнє чи нерозпізнане тіло означає, що потрібно
перейти на старішу версію
([для Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Відповідь | Ця лабораторна робота | Тест |
| --- | --- | --- |
| 400 із порожнім тілом | Можлива застаріла версія. Перехід на старішу лише за наявності дозволу. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 або 403 | `PermissionDeniedError`, навіть якщо перехід на старішу версію дозволено | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx або час очікування | `PeerUnavailableError`. Збій сервісу не свідчить про період протоколу. | Передбачено кодом політики; зафіксованого вузла немає |

Правило HTTP стосується `400` тіл відповідей. Відповідь `401` або `403` походить від
[авторизації](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, а не керування версіями, тож у лабораторній роботі її ніколи не вважають свідченням про період. Політика зондування SDK TypeScript
робить такий самий висновок. SDK 2.3.0 `mode="auto"` цього не робить: через HTTP
звичайний 401 перетворюється на помилку JSON-RPC, і клієнт переходить на старішу версію.
`test_sdk_auto_mode_downgrades_on_a_bare_401` фіксує таку поведінку, щоб ви
могли побачити, навіщо в лабораторній роботі її обгорнуто.

> [!IMPORTANT]
> Пониження версії через відсутній токен приховує справжню проблему. Клієнт
> під’єднується за протоколом 2025-11-25, а потім завершується помилкою або працює з меншою кількістю функцій, і
> ніхто не перевіряє облікові дані. Перевіряйте помилки дозволу, перш ніж визначати
> період протоколу.

## Не допускайте непомітного переходу на старішу версію

У матриці сумісності специфікації вказано, що клієнт лише для сучасної версії не працюватиме із сервером застарілої версії, а клієнт
МАЄ **спочатку виконати зондування, щоб помилка виникла** детерміновано й «відображала користувачеві помилку, для виправлення якої є чіткі рекомендації»
на сторінці
([керування версіями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
. У лабораторній роботі це забезпечується двома перевірками:

1. **Під час підключення.** `negotiate(allow_legacy=False)` видає помилку
   `DowngradeRefusedError` якщо зондування виявляє застарілу версію.
2. **У трасуванні.** `require_modern(records)` видає помилку, `SilentDowngradeError`
   якщо в обміні даними немає успішного `server/discover` і кожен наступний
   запит не містить `2026-07-28` у `_meta`. Використовуйте це як перевірку CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` охоплює обидва випадки.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` показує,
чому важлива друга перевірка: `Client(mode="2026-07-28")` не виконує зондування, тому
старий вузол обробляє виклик `tools/call` до того, як SDK відхиляє відповідь. Трасування
показує, що виклик було виконано, а `require_modern` позначає його.

## Непідтримуване — не означає невдале

Якщо вузол не оголошує можливість або не містить інструмента у списку, лабораторна робота
звітує `unsupported` і нічого не надсилає. Результат `failed` означає, що запит
було надіслано, але щось пішло не так: помилка JSON-RPC, `isError`, або результат, який
порушує `outputSchema`інструмента. Для цих випадків потрібні різні виправлення. Непідтримуваний
означає, що слід вибрати інший шлях. Помилка означає, що потрібно розслідувати причину.

Специфікація [інструментів](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
зазначає, що сервери **ПОВИННІ** повертати структуровані результати, що відповідають вихідній
а клієнтам **СЛІД** перевіряти їх. SDK 2.3.0 виконує перевірку в
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) і генерує помилку «Invalid structured content returned by tool» (L1154).
лабораторний звіт указує це як `failed`, в обох поколіннях.

| Випадок | Результат | Тест |
| --- | --- | --- |
| `structuredContent` відповідає `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` порушує `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Застарілий вузол без підтримки resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Відмінності між мовами

У кожному SDK десь іще зберігається версія 2025-11-25 як типова, тож саме оновлення може
залишити вас на старій редакції. У цій таблиці показано, що потрібно змінити. У кожній картці наведено
деталі та рядки вихідного коду.

| Мова | До (у стилі 2025-11-25) | Після (2026-07-28) | Пастка зі зниженням версії | Джерело | Картка |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` із `mode="auto"` або `mode="2026-07-28"` | Для HTTP, `mode="auto"` виконує зниження версії за звичайної відповіді 401; фіксація версії не надсилає пробний запит | [Перехід на v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server і core версії 2.4.0 разом із `@modelcontextprotocol/node` 2.1.2; `serveStdio()` або `createMcpHandler()` із `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Типове значення `connect()` і далі використовує рукостискання 2025 року | [Підтримка 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Становий HTTP; `ProtocolVersion` залишався на давнішій редакції | `ProtocolVersion = "2026-07-28"` для параметрів сервера та клієнта; `WithHttpTransport(o => o.Stateless = true)` | Нефіксований клієнт переходить до резервного варіанта після 5-секундного `DiscoverProbeTimeout`, який може не спрацювати під час холодного запуску | [Реліз v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` і `.client`, зокрема застарілий безстановий сервер | `io.modelcontextprotocol.modern.server.McpServer` і `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Застарілий безстановий режим не відповідає 2026-07-28; Spring AI залишається застарілим без відповідного налаштування | [Реліз v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` із `ClientLifecycleMode::Discover` або `Auto`; `with_legacy_session_mode(false)` | `serve()` досі працює `initialize` | [Реліз rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go та Ruby не входять до цього курсу. У
[довідкових нотатках для Go та Ruby](cards/reference-go-ruby.md) описано
`StreamableHTTPOptions.Stateless` шину підписок Ruby 1.13.0.

> [!NOTE]
> Рядки з відмінностями взято з нотаток до позначених тегами релізів і вихідного коду кожного SDK. Наведений нижче
> спільний транскрипт було виконано кожною мовою 2026-12-04. У кожній картці
> зазначено, які ще приклади її автор запускав.

### Перевірка кожної мови на одному транскрипті

Безстановий базовий сервер кожної мови відтворює той самий дев'ятикроковий
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) із
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Запустіть кожен із них із
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Мова | Тека | Збірка | Тест транскрипту | Запуск тут |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Так: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` потім `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Так, із тимчасовим обхідним рішенням для stdio (див. нижче) |
| C# | `dotnet` | `dotnet restore` потім `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Так: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Так: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Так: `Ran 1 test`, `OK` |

У командах використовуються шляхи Windows. У macOS або Linux використовуйте прямі скісні риски.
У зразку CI той самий транскрипт запускається для всіх п'яти мов.

Транскрипт виявив одне відхилення SDK. У TypeScript SDK 2.4.0 `serveStdio`
припиняється перевірка версії протоколу після першого сучасного запиту, тож
непідтримувана версія дійшла до сервера замість того, щоб повернути `-32022`.
Рішення для TypeScript додає позначену перевірку для кожного запиту. У
[картці TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
це пояснено.

У [матриці можливостей](capability-matrix.md) для кожної функції та
мови наведено тест, який її підтверджує, очікувані випадки, що не
підтримуються, і причину, чому клітинку позначено як UNVERIFIED.

Необов'язкове [датоване спостереження за віддаленим вузлом](remote-observations/README.md) показує,
чому це розрізнення важливе: 5 грудня Microsoft Learn відмовив у сучасному
виявленні, тоді як окремо вибране застаріле з'єднання узгодило версію 2025-06-18.
Ці записи не змінюють цільову липневу версію курсу. Звичайна лабораторна робота не потребує мережі.

## Рівні та інструменти відповідають на різні запитання

- **Рівні SDK.** У [списку SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust і Ruby належать до рівня 1, а Java — до рівня 2. Рівень не гарантує
  підтримки розширень: на сторінці [рівнів SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  зазначено, що розширення, як-от Tasks, «не є обов'язковими для жодного рівня».
- **Три перевірки — три запитання.** Відновлення пакета відповідає на запитання «Чи розв'язуються закріплені
  версії?» Успішна робота [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  відповідає на запитання «Чи відповів цей сервер цьому клієнту?» Успішний
  [сценарій відповідності](https://github.com/modelcontextprotocol/conformance)
  відповідає на запитання «Чи поводиться сервер так, як очікується в цьому сценарії?»
  Conformance v0.1.16 опубліковано 2026-03-27, до редакції 2026-07-28,
  тому перевірте, чи охоплює сценарій цільову редакцію. Жодна з
  цих трьох перевірок не показує, яку редакцію використовувало конкретне з'єднання. Це показує
  трасування.

## Запуск лабораторної роботи

У [`solution/python`](solution/python/README.md), установіть SDK із закріпленими версіями
і випробуйте сучасний вузол, а потім застарілий:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Очікуваний результат:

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

Друга команда навмисно завершується з кодом 1. У
[рішенні Python](solution/python/README.md) перелічено інші вузли: мовчазний
, некоректний і той, що відмовляє з помилкою дозволу.

## Перевірка

У `solution/python`, виконайте:

```powershell
python -W error -m unittest -v test_migration
```

Очікуйте `Ran 25 tests` і `OK`. Набір тестів не потребує мережі, а тести
очікування відповіді від мовчазного вузла проходять після тайм-ауту в 0,5 секунди, а не після тривалого очікування. Він
також перевіряє, що:

- Зафіксовані трасування до, після та з переходом до резервного варіанта підтверджують версії 2025-11-25,
  2026-07-28 і навмисний перехід до резервного варіанта; новий запис трасування збігається з ними
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 відхиляє `x-mcp-header` анотацію `float` параметра, коли
  ви реєструєте інструмент (`test_x_mcp_header_is_validated_at_registration`).
  У [специфікації інструментів](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  дозволено анотацію лише для параметрів цілого числа, рядка та логічного значення.

У [README рішення Python](solution/python/README.md#verify) зіставлено всі 25
тестів із тим, що вони підтверджують.

## Походження джерел

- Специфікація 2026-07-28:
  [зворотна сумісність stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [зворотна сумісність Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [керування версіями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [життєвий цикл](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [інструменти](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  та [журнал змін](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, а також
  `src/mcp/server/mcpserver/tools/base.py`. У
  [нотатках до релізу v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  описано перевірку під час `x-mcp-header` реєстрації (#3620).
- Вихідний код TypeScript, C#, Java, Rust, Go та Ruby наведено в кожній
  [картці](#language-deltas).
- Зафіксовані вузли в `solution/python` використовують лише стандартну бібліотеку для формування
  байтів протоколу, тож оновлення SDK не може змінити те, що вони надсилають.

Повернутися до [навчального шляху модуля](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->