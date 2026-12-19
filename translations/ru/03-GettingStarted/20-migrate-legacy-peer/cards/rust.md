# Карточка миграции Rust

> Этот урок посвящён [спецификации MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Используйте эту карточку, чтобы перевести Rust-пир MCP с редакции 2025-11-25 на
2026-07-28 с помощью официального SDK, `rmcp` 3.12.1. В ней рассматривается, как клиент
выбирает редакцию, типы ответов с поддержкой MRTR и где хранится состояние сервера. В ней нет упражнений по расширениям.
В ней нет упражнений по расширениям.

Ссылки на исходный код ведут на
[`rmcp-v3.12.1` тег](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Пути указаны относительно `crates/rmcp/src`.

## Выбор точки входа

- **Клиент.** `ServiceExt::serve` по-прежнему выполняет устаревший `initialize`
  процесс согласования (`service/client.rs`, строка 746). Чтобы использовать 2026-07-28, вызовите
  `ClientServiceExt::serve_with_lifecycle` (строка 768) с
  `ClientLifecycleMode` (строками 749–762). В
  [примечаниях к выпуску rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  сказано, что клиенты «включают этот жизненный цикл с помощью `serve_with_lifecycle` и
  `ClientLifecycleMode::Discover` или `Auto`".
- **Сервер.** возвращает поддерживаемые версии из
  `ServerHandler::supported_protocol_versions`. Если в списке нет версии,
  при согласовании rmcp отклоняет `initialize` с помощью `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, строки 478–505). Для
  HTTP используйте `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (переименованное из `with_stateful_mode` в
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Как Discover и Auto выбирают редакцию

Оба режима сначала отправляют `server/discover` через `discover_startup`
(`service/client.rs`, строки 1070–1190):

- Поле `_meta` запроса содержит имя каждого элемента из `preferred_versions` по очереди.
  Версия из `ClientConfig::with_protocol_version` здесь не используется.
- Для `DiscoverResult`rmcp выбирает первую предпочитаемую версию, которую
  указывает сервер (`select_protocol_version`, строка 326). Если совпадений нет, он
  возвращает `NoCompatibleProtocolVersion` (строка 1126). Пустой
  `preferred_versions` возвращает `NoPreferredProtocolVersion` (строка 1083).
- Для `-32022`rmcp повторяет запрос со следующей предпочитаемой версией, указанной в поле
  `data.supported` ошибки, либо возвращает `NoCompatibleProtocolVersion`
  (строка 1169).
- Успешный ответ, который не является `DiscoverResult`, например `{}`, возвращает
  `ExpectedInitResult` (строка 1143). Ни один из режимов не выполняет откат.
- Любая другая связанная ошибка JSON-RPC означает, что пир использует устаревший протокол (строка 1187),
  кроме `-32021` и `-32020`, которые являются отказами современного протокола
  (`is_modern_rejection_code`, строка 973). Ошибки транспорта возвращаются, а не
  считаются признаком устаревшего протокола.
- При использовании Streamable HTTP ответ 4xx на `server/discover` становится связанной ошибкой
  JSON-RPC. rmcp сохраняет исходную ошибку сервера или формирует `-32600`
  для пустого тела или текста. Ответы 401 и 403 остаются ошибками транспорта
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  строки 412–454).

Режимы отличаются только тем, что происходит дальше (`service/client.rs`,
строки 886–964):

- **`Initialize`** никогда не отправляет `server/discover`. Он выполняет `initialize`
  согласование с `ClientConfig` версией.
- **`Discover { preferred_versions }`** возвращает ошибку пира с устаревшим протоколом:
  «Режим Discover не выполняет откат» (строка 902). Встроенного тайм-аута нет,
  поэтому он продолжает ждать ответа от молчащего пира.
- **`Auto { preferred_versions, legacy_version }`** выполняет `initialize` после ответа с устаревшим протоколом. Если это не удаётся, он возвращает
  с обеими `LegacyFallbackFailed` ошибками
  строки 924–937 (. Откат также выполняется, если пир не отвечает в течение)10 секунд
  , строка 764 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, а затем игнорируется)запоздалый ответ Discover
  строки 939–951 (. При откате)используется `initialize` , если он
  `legacy_version` , иначе — `Some`версия `ClientConfig` строки 926–928 и 941–943
  (По умолчанию для).

версии используется значение `ClientConfig` , то есть `ProtocolVersion::LATEST`, строки 156–159 и 176
2026-07-28 (`model.rs`. В этой редакции нет)согласования, поэтому не закреплённый явно
откат отправляет `Auto` с `initialize` . Закрепите её с помощью
`"protocolVersion": "2026-07-28"`, строка 201
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`. Тайм-аут в 10 секунд нельзя настроить через)строка 862
`serve_with_lifecycle` (Измерение выбора версии).

### Мы проверили каждый режим на неизменяемых тестовых пирах урока, используя

пример из `lifecycle`
решения Rust stateless core
[В первых пяти строках используется](../../17-stateless-core/solution/rust/README.md).
. В строках для HTTP `legacy_peer.py --discover-error <reply>`используется
. Дата — это редакция, которую `http_peer.py --discover-status <status>`сообщил пир; всё остальное — ошибка запуска.
сообщил пир; всё остальное — ошибка запуска. `peer_info().protocol_version` версия
ошибка запуска. `Auto` показал тот же результат с закреплённой версией и без неё
`legacy_version`.

| Ответ пира | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Нет результата за 20 с | 2025-11-25 через 10 с |
| HTTP 400, пустое тело | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Сервер Rust 17 | `-32022` | 2026-07-28 | 2026-07-28 |

Закрепление версии влияет на обмен по сети, но не на эту таблицу. При откате незакреплённый клиент `Auto`
отправляет `initialize` с `"protocolVersion": "2026-07-28"`, а закреплённый `Auto`
отправляет 2025-11-25.

Что это означает для вашего клиента:

- `Auto` выполняет откат при любой ошибке, похожей на ошибку устаревшего протокола, включая `-32602` и
  `-32000`, а также при медленном ответе пира. После запуска проверяйте
  `peer_info().protocol_version` и записывайте в журнал откат либо отказывайтесь от него.
- `Auto` не выполняет откат при HTTP 401 или 403, поэтому шлюз аутентификации не сможет принудительно перевести его
  на устаревшее согласование.
- `Discover` никогда не выполняет откат, но не ограничивает ожидание молчащего пира по времени.
  Оберните `serve_with_lifecycle` в `tokio::time::timeout`.
- Клиент `Initialize` не может подключиться к серверу, поддерживающему только 2026-07-28.

## Существующий HTTP-клиент Rust использует Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
в уроке 06 вызывает `serve_with_lifecycle` с помощью
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
через `StreamableHttpClientTransport` (строки 20–27). Он выводит выбранную
редакцию из `peer_info()` (строк 32 и 40). Его
`with_protocol_version(V_2026_07_28)` вызов (строки 14–18) не влияет на выбор Discover.
Поскольку отката нет, клиент завершается с ошибкой при работе с любым пиром на устаревшей версии. При подключении к

он завершается с ошибкой
`http_peer.py`для пустого ответа 400, `-32600` для `AuthRequired` 401 и
для 403. Проверка smoke test убеждается, что запросы `InsufficientScope` имеют вид
, затем `server/discover`, `tools/list`, с `tools/call`, для каждого запроса
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, и без `_meta`Типы ответов с поддержкой MRTR
`Mcp-Session-Id`.

## Сервер

- **возвращает.** `ServerHandler::call_tool` , а не `CallToolResponse`, строка 639
  `CallToolResult` (`handler/server.rs`и). `get_prompt` возвращают
  `read_resource` и `GetPromptResponse` строки 511 и 553 `ReadResourceResponse`
  (имеет значение). `CallToolResponse` , либо `Complete`, `InputRequired`, строки 105–113
  `Task` (`model/mrtr.rs`, и преобразует с помощью)строки 86–113 `CallToolResult` rmcp отправляет только пирам на версии 2026-07-28
  `.into()` (, строки 86–113)Клиент `input_required` отвечает
  (`handler/server.rs`раундов).
- **через ваш.** `RunningService::call_tool` , не более `input_required` , и возвращает окончательный
  , а также `ClientHandler`, строка 2417; `DEFAULT_MRTR_MAX_ROUNDS` (10), строка 53
  отправляет один раунд и считает ответ `CallToolResult` (`service/client.rs`MRTR или ответ задачи неожиданным
  `model/mrtr.rs`строка 1832). `Peer::call_tool` . Чтобы изучить необработанный ответ, используйте
  строка 1583 (Сервер из урока 17 возвращает только результаты). Он не проверяет
  `call_tool_once` (или).

Храните состояние вне обработчика запросов `Complete` В примечаниях к выпуску rmcp-v3.0.0 сказано: «RMCP создаёт новый обработчик для каждого запроса, поэтому постоянное состояние должно храниться вне обработчика». В
`InputRequired` документации также говорится, что запросы 2026-07-28 «всегда `Task`.

## обрабатываются без сохранения состояния» независимо от настройки устаревших сессий

, строки 227–230
Сервер из урока 17 хранит корзины в
`StreamableHttpServerConfig` и
передаёт его копию каждому обработчику в фабрике сервиса
(`transport/streamable_http_server/tower.rs`в).

Каждый дескриптор привязан к создавшему его вызывающему коду, поэтому клиент, переключающийся между репликами, сохраняет свою корзину, а другие вызывающие коды не могут ею пользоваться. `Store` (Уровень и расширения
`Arc<Mutex<HashMap>>`) Rust относится к уровню 1 в
(`replica_app` списке SDK
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

На
странице уровней SDK

## сказано, что SDK уровня 1 «реализуют все неэкспериментальные функции», а

«расширения протокола, [такие как Tasks и MCP Apps,](https://modelcontextprotocol.io/docs/sdk).
не обязательны ни для одного [уровня». В rmcp 3.12.1 есть типы для расширения](https://modelcontextprotocol.io/community/sdk-tiers)
, но в этом уроке оно не проверяется. Не утверждайте на основании этой карточки, что Rust поддерживает расширения.
Запустите упражнение со старым пиром (Упражнение) со старым пиром для Rust
запускает тесты урока для старого пира и современного пира на неизменяемых пирах Python. Выполните `io.modelcontextprotocol/tasks`
, запустите
и ожидайте 13 успешно пройденных тестов в четырёх бинарных файлах.

## Тесты подтверждают результаты таблицы выбора версии и дополнительно проверяют:

возвращает ошибку пира с устаревшим протоколом после отправки только [, поэтому откат без уведомления никогда не выполняется.](../solution/rust/README.md) В примечаниях к выпуску rmcp-v3.0.0 говорится: «RMCP создаёт новый обработчик для каждого запроса, поэтому постоянное состояние должно храниться вне обработчика». В документации также сказано, что запросы 2026-07-28 «всегда обрабатываются без сохранения состояния» независимо от настройки устаревших сессий.
Сервер из урока 17 хранит корзины в/и
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`передаёт его копию каждому обработчику в фабрике сервиса
`cargo test --locked` в

Каждый дескриптор привязан к создавшему его вызывающему коду, поэтому клиент, переключающийся между репликами, сохраняет свою корзину, а другие вызывающие коды не могут ею пользоваться.

- **`Discover`** Rust относится к уровню 1 в
  `server/discover`списке SDK
- **`Auto`** отправляет `initialize` и выбирает 2025-11-25 для `-32601`,
  `-32602`, `-32000`, пустой HTTP 400 и 10 секунд молчания. Также он
  переходит на `-32010` из проверки. При взаимодействии со строгим современным узлом это
  заканчивается `LegacyFallbackFailed` обеими ошибками.
- После того как `Auto` переходит на запасной вариант, `initialize` не имеет тайм-аута, поэтому оберните запуск в
  `tokio::time::timeout` в обоих режимах.
- rmcp не проверяет `structuredContent` на соответствие `outputSchema` на
  клиенте, поэтому в упражнении это `try_tool` делает.

## Запустите проверку соответствия

Используйте Rust 1.100.1 и Python 3.13.17 с `mcp==2.3.0`. Из
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Ожидается:

- **Тесты:** `4 passed` (модулей) и `2 passed` (`tests/wire.rs`).
- **тест протокола:** `Ran 5 tests` и `OK`.
- **тест расшифровки обмена:** `Ran 1 test` и `OK`. Тест воспроизводит все девять шагов
  общей расшифровки обмена по сети.

Чтобы воспроизвести строку таблицы выбора, запустите `lifecycle` пример в режиме
режима (`initialize`, `discover`, `auto`или `auto-pinned`) и узлом:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Ожидается `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. С
`discover`ожидается `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` и код завершения 1. Время может различаться.

Для HTTP-узла запустите `http_peer.py` в одном терминале. Он выведет
`Serving http://127.0.0.1:<port>/mcp`. Во втором терминале передайте этот URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Чтобы запустить дымовой тест клиента урока 06, перейдите из
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Ожидается `1 passed` из `tests/smoke.rs`.

Эти проверки охватывают обнаружение, конверт каждого запроса и ошибки версии,
подсказки кэша с фиксированным порядком инструментов, привязку дескриптора к вызывающему коду при работе с двумя
репликами и выбор жизненного цикла для замороженных узлов. Они не охватывают
MRTR `input_required` циклы, `subscriptions/listen`ресурсы или какие-либо
расширения.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->