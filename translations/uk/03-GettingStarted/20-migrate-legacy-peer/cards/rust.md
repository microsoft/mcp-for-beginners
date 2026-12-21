# Картка міграції Rust

> Цей урок відповідає специфікації [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Використовуйте цю картку, щоб перенести Rust MCP-вузол з редакції 2025-11-25 на
2026-07-28 з офіційним SDK, `rmcp` 3.12.1. У ній описано, як клієнт
обирає редакцію, типи відповідей з урахуванням MRTR і те, де
зберігається стан. Вправ із розширеннями немає.

Посилання на вихідний код ведуть на
[`rmcp-v3.12.1` тег](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Шляхи відносні до `crates/rmcp/src`.

## Оберіть точку входу

- **Клієнт.** `ServiceExt::serve` і далі виконує застаріле `initialize`
  рукостискання (`service/client.rs`, рядок 746). Щоб спілкуватися за редакцією 2026-07-28, викличте
  `ClientServiceExt::serve_with_lifecycle` (рядок 768) з
  `ClientLifecycleMode` (рядків 749–762). У
  [примітках до випуску rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  сказано, що клієнти «вмикають цей життєвий цикл за допомогою `serve_with_lifecycle` і
  `ClientLifecycleMode::Discover` або `Auto`".
- **Сервер.** Поверніть підтримувані версії з
  `ServerHandler::supported_protocol_versions`. Якщо список не містить версії
  з рукостисканням, rmcp відхиляє `initialize` з `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, рядки 478–505). Через
  HTTP використовуйте `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (перейменовано з `with_stateful_mode` у
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Як Discover і Auto обирають редакцію

Обидва режими спочатку надсилають `server/discover` через `discover_startup`
(`service/client.rs`, рядки 1070–1190):

- Поле `_meta` запиту містить назву кожного елемента з `preferred_versions` по черзі.
  Версія в `ClientConfig::with_protocol_version` тут не використовується.
- У режимі `DiscoverResult`rmcp обирає першу бажану версію, яку
  вказує сервер (`select_protocol_version`, рядок 326). Якщо відповідників немає, він
  повертає `NoCompatibleProtocolVersion` (рядок 1126). Порожній
  `preferred_versions` повертає `NoPreferredProtocolVersion` (рядок 1083).
- У режимі `-32022`rmcp повторює спробу з наступною бажаною версією зі списку, який
  `data.supported` містить помилка, або повертає `NoCompatibleProtocolVersion`
  (рядок 1169).
- У разі успіху відповідь, яка не є `DiscoverResult`, наприклад `{}`, повертає
  `ExpectedInitResult` (рядок 1143). Жоден із режимів не переходить на запасний варіант.
- Будь-яка інша пов’язана помилка JSON-RPC означає, що вузол застарілий (рядок 1187),
  крім `-32021` і `-32020`, які є відмовами сучасного протоколу
  (`is_modern_rejection_code`, рядок 973). Помилки транспорту повертаються, а не
  трактуються як ознака застарілого вузла.
- У Streamable HTTP відповідь 4xx на `server/discover` перетворюється на пов’язану помилку
  JSON-RPC. rmcp зберігає власну помилку сервера або створює `-32600`
  для порожнього тіла чи звичайного тексту. 401 і 403 залишаються помилками транспорту
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  рядки 412–454).

Режими відрізняються лише подальшою поведінкою (`service/client.rs`,
рядки 886–964):

- **`Initialize`** ніколи не надсилає `server/discover`. Він виконує `initialize`
  рукостискання з `ClientConfig` версією.
- **`Discover { preferred_versions }`** повертає помилку застарілого вузла:
  «Режим Discover не переходить на запасний варіант» (рядок 902). Вбудованого тайм-ауту немає,
  тому режим продовжує чекати, якщо вузол мовчить.
- **`Auto { preferred_versions, legacy_version }`** виконує `initialize` після відповіді застарілого вузла. Якщо це не вдається, він повертає
  із обома `LegacyFallbackFailed` помилками
  рядки 924–937 (. Також він переходить на запасний варіант, якщо вузол не відповідає протягом)10 секунд
  , рядок 764 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, а потім ігнорує)запізнілу відповідь Discover
  рядки 939–951 (. Для запасного варіанта)використовується `initialize` якщо він
  `legacy_version` , інакше — `Some`версія `ClientConfig` рядки 926–928 і 941–943
  (За замовчуванням).

версія дорівнює `ClientConfig` , тобто `ProtocolVersion::LATEST`, рядки 156–159 і 176
2026-07-28 (`model.rs`. У цій редакції немає)рукостискання, тому незакріплений
запасний варіант надсилає `Auto` з `initialize` . Закріпіть версію за допомогою
`"protocolVersion": "2026-07-28"`, рядок 201
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`. Налаштувати тайм-аут у 10 секунд через)не можна
`serve_with_lifecycle` (рядок 862).

### Вимірювання вибору редакції

Ми запустили кожен режим із зафіксованими вузлами з уроку, використовуючи `lifecycle`
приклад із
[розв’язання Rust stateless core](../../17-stateless-core/solution/rust/README.md).
У перших п’яти рядках використано `legacy_peer.py --discover-error <reply>`. У рядках HTTP
використано `http_peer.py --discover-status <status>`. Дата — це редакція, яку
повідомив вузол; будь-яке інше значення означає помилку запуску `peer_info().protocol_version` Помилка запуску.
давав той самий результат із закріпленою версією та без неї `Auto` Відповідь вузла
`legacy_version`.

| Немає результату після 20 с | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 2025-11-25 через 10 с | HTTP 400, порожнє тіло |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| Сервер Rust 17 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Закріплення має значення для обміну даними, а не для цієї таблиці. Під час переходу на запасний варіант незакріплений клієнт | `-32022` | 2026-07-28 | 2026-07-28 |

надсилає `Auto`
з `initialize` , а закріплений `"protocolVersion": "2026-07-28"`надсилає 2025-11-25. `Auto`
Що це означає для вашого клієнта:

виконує перехід на старішу версію за будь-якої помилки, схожої на помилку застарілого вузла, зокрема

- `Auto` і `-32602` , а також у разі повільної відповіді вузла. Після запуску перевіряйте
  `-32000`і записуйте в журнал або забороняйте перехід на старішу версію.
  `peer_info().protocol_version` не переходить на старішу версію у разі HTTP 401 або 403, тож сервер автентифікації не зможе примусово перевести його
- `Auto` на застаріле рукостискання.
  ніколи не переходить на старішу версію, але не має тайм-ауту для вузла, що мовчить.
- `Discover` Оберніть
  у `serve_with_lifecycle` Клієнт `tokio::time::timeout`.
- не може під’єднатися до сервера, який підтримує лише 2026-07-28. `Initialize` Наявний клієнт Rust для HTTP використовує Discover

## в уроці 06 викликає

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
із `serve_with_lifecycle` через
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
рядки 20–27 `StreamableHttpClientTransport` (. Він виводить обрану)редакцію з
рядків 32 і 40 `peer_info()` (. Його виклик)у
`with_protocol_version(V_2026_07_28)` рядках 14–18 (не впливає на) вибір Discover.
Оскільки запасного варіанта немає, клієнт завершується помилкою з кожним застарілим вузлом. У разі

він завершується з кодом
`http_peer.py`для порожньої відповіді 400, `-32600` для `AuthRequired` 401 і
для 403. Його smoke-тест перевіряє, що запити `InsufficientScope` є
, а потім `server/discover`, `tools/list`, із `tools/call`, для кожного запиту
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`і без `_meta`Типи відповідей з урахуванням MRTR
`Mcp-Session-Id`.

## Сервер

- **повертає.** `ServerHandler::call_tool` , а не `CallToolResponse`, рядок 639
  `CallToolResult` (`handler/server.rs`і). `get_prompt` повертають
  `read_resource` і `GetPromptResponse` рядки 511 і 553 `ReadResourceResponse`
  (має тип). `CallToolResponse` , або `Complete`, `InputRequired`, рядки 105–113
  `Task` (`model/mrtr.rs`, а також)перетворює за допомогою `CallToolResult` рядка 115
  `.into()` (. rmcp надсилає)лише вузлам із редакцією 2026-07-28 `input_required` , рядки 86–113
  (`handler/server.rs`Клієнт).
- **відповідає на.** `RunningService::call_tool` раундів `input_required` через ваш
  , максимум `ClientHandler`, і `DEFAULT_MRTR_MAX_ROUNDS` (10)повертає остаточний
  , рядок 2417; `CallToolResult` (`service/client.rs`, рядок 53
  `model/mrtr.rs`надсилає один раунд і трактує відповідь MRTR або завдання як неочікувану). `Peer::call_tool` рядок 1832
  . Щоб переглянути необроблену відповідь, використовуйте (рядок 1583)Сервер з уроку 17 повертає лише
  `call_tool_once` (результати. Він не перевіряє).

або `Complete` Зберігайте стан поза обробником окремого запиту
`InputRequired` У примітках до випуску rmcp-v3.0.0 сказано: «RMCP створює новий обробник для кожного `Task`.

## запиту, тому постійний стан слід зберігати поза обробником». У

документації також зазначено, що запити редакції 2026-07-28 «завжди
обробляються без збереження стану» незалежно від налаштування застарілих сеансів
`StreamableHttpServerConfig` , рядки 227–230
Сервер з уроку 17 зберігає свої кошики в
(`transport/streamable_http_server/tower.rs`об’єкті).

і клонує його в кожен обробник у фабриці сервісу `Store` (у
`Arc<Mutex<HashMap>>`) Кожен дескриптор прив’язаний до клієнта, який його створив, тому клієнт, що переміщується
(`replica_app` між репліками, зберігає свій кошик, а інші клієнти не можуть ним користуватися.
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Рівень і розширення
Rust має рівень Tier 1 у

## списку SDK

На сторінці [рівнів SDK](https://modelcontextprotocol.io/docs/sdk).
сказано, що SDK рівня Tier 1 «реалізують усі функції, які не є експериментальними», а також що [«розширення протоколу](https://modelcontextprotocol.io/community/sdk-tiers)
як-от Tasks і MCP Apps,
не є обов’язковими для жодного (рівня». У rmcp 3.12.1 є типи для розширення) , але в цьому уроці воно не перевіряється. Не стверджуйте, що Rust підтримує розширення, спираючись
на цю картку. `io.modelcontextprotocol/tasks`
Виконайте вправу зі старим вузлом
Вправа

## Rust зі старим вузлом

запускає тести уроку для [старого вузла](../solution/rust/README.md) та сучасного вузла зі зафіксованими вузлами Python. У каталозі
запустіть/і очікуйте 13 успішних тестів у чотирьох двійкових файлах.
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`Тести підтверджують таблицю вимірювань вибору редакції та додають, що:
`cargo test --locked` повертає помилку застарілого вузла, надіславши лише

, тож ніколи непомітно не переходить на старішу версію.

- **`Discover`** Повертає помилку застарілого вузла після надсилання лише
  `server/discover`і тому ніколи непомітно не переходить на старішу версію.
- **`Auto`** надсилає `initialize` і вибирає 2025-11-25 для `-32601`,
  `-32602`, `-32000`, порожню відповідь HTTP 400 і 10 секунд тиші. Також він
  переходить до запасного варіанта `-32010` із проби. У взаємодії зі строгим сучасним вузлом це
  закінчується `LegacyFallbackFailed` обома помилками.
- Після того як `Auto` переходить до запасного варіанта, `initialize` не має тайм-ауту, тому обгорніть запуск у
  `tokio::time::timeout` в обох режимах.
- rmcp не перевіряє `structuredContent` на відповідність `outputSchema` на
  тому у вправі `try_tool` виконує цю перевірку.

## Запустіть перевірку паритету

Використовуйте Rust 1.100.1 і Python 3.13.17 з `mcp==2.3.0`. Із
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Очікується:

- **Cargo:** `4 passed` (модульні тести) і `2 passed` (`tests/wire.rs`).
- **Тест протоколу:** `Ran 5 tests` і `OK`.
- **Тест транскрипції:** `Ran 1 test` і `OK`. Тест відтворює всі дев’ять кроків
  спільної транскрипції обміну.

Щоб відтворити рядок таблиці вибору, запустіть `lifecycle` приклад із
режимом (`initialize`, `discover`, `auto`, або `auto-pinned`) і вузлом:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Очікується `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. За
`discover`, очікуйте `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` і код завершення 1. Тривалість може відрізнятися.

Для HTTP-вузла запустіть `http_peer.py` в одному терміналі. Він виведе
`Serving http://127.0.0.1:<port>/mcp`. У другому терміналі передайте цю URL-адресу:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Щоб запустити димовий тест клієнта уроку 06, з
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Очікується `1 passed` з `tests/smoke.rs`.

Ці перевірки охоплюють виявлення, оболонку кожного запиту та помилки версій,
підказки кешу з фіксованим порядком інструментів, дескриптор, прив’язаний до викликача у двох
репліках, а також вибір життєвого циклу для незмінних вузлів. Вони не охоплюють
раунди MRTR `input_required` , `subscriptions/listen`, ресурси чи будь-яке
розширення.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->