# Карточка миграции Rust

> Этот урок рассчитан на [спецификацию MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Используйте эту карточку, чтобы перевести узел MCP на Rust с редакции 2025-11-25 на
2026-07-28 с официальным SDK, `rmcp` 3.12.1. В ней описано, как клиент
выбирает редакцию, типы ответов с поддержкой MRTR и где хранится состояние
сервера. Упражнений по расширениям нет.

Ссылки на исходный код ведут к
[`rmcp-v3.12.1` тегу](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Пути указаны относительно `crates/rmcp/src`.

## Выберите точку входа

- **Клиент.** `ServiceExt::serve` по-прежнему использует устаревший `initialize`
  обмен рукопожатием (`service/client.rs`, строка 746). Для работы с 2026-07-28 вызовите
  `ClientServiceExt::serve_with_lifecycle` (строка 768) с
  `ClientLifecycleMode` (строки 749–762). В
  [примечаниях к выпуску rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  сказано, что клиенты «подключаются к этому жизненному циклу с помощью `serve_with_lifecycle` и
  `ClientLifecycleMode::Discover` или `Auto`".
- **Сервер.** Возвращайте поддерживаемые вами версии из
  `ServerHandler::supported_protocol_versions`. Если список не содержит версии
  при рукопожатии rmcp отклоняет `initialize` с помощью `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, строки 478–505). Для
  HTTP используйте `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (переименованный из `with_stateful_mode` в
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Как Discover и Auto выбирают редакцию

В обоих режимах сначала отправляется `server/discover` через `discover_startup`
(`service/client.rs`, строки 1070–1190):

- В запросе `_meta` перечисляет каждый элемент из `preferred_versions` по очереди.
  Версия, указанная в `ClientConfig::with_protocol_version` здесь не используется.
- При `DiscoverResult`rmcp выбирает первую предпочтительную версию из тех, что
  указаны сервером (`select_protocol_version`, строка 326). Если совпадений нет, он
  возвращает `NoCompatibleProtocolVersion` (строка 1126). Пустой
  `preferred_versions` возвращает `NoPreferredProtocolVersion` (строка 1083).
- При `-32022`rmcp повторяет попытку с очередной предпочтительной версией, которую
  `data.supported` перечисляет, либо возвращает `NoCompatibleProtocolVersion`
  (строка 1169).
- Успешный ответ, не являющийся `DiscoverResult`, например `{}`, возвращает
  `ExpectedInitResult` (строка 1143). Ни один из режимов не переключается на резервный вариант.
- Любая другая коррелированная ошибка JSON-RPC помечает узел как устаревший (строка 1187),
  кроме `-32021` и `-32020`, которые являются отказами современного типа
  (`is_modern_rejection_code`, строка 973). Ошибки транспорта возвращаются, а не
  считаются признаком устаревшего узла.
- В Streamable HTTP ответ 4xx на `server/discover` становится коррелированной
  ошибкой JSON-RPC. rmcp сохраняет собственную ошибку сервера или формирует `-32600`
  для пустого тела или тела в виде обычного текста. Ответы 401 и 403 остаются ошибками транспорта
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  строки 412–454).

Режимы различаются только тем, что происходит дальше (`service/client.rs`,
строки 886–964):

- **`Initialize`** никогда не отправляет `server/discover`. Он выполняет `initialize`
  рукопожатие с `ClientConfig` версией.
- **`Discover { preferred_versions }`** возвращает ошибку устаревшего узла:
  «Режим Discover не переключается на резервный вариант» (строка 902). В нем нет встроенного тайм-аута,
  поэтому он продолжает ждать ответа от молчащего узла.
- **`Auto { preferred_versions, legacy_version }`** выполняет `initialize` после
  устаревшего ответа. Если эта попытка не удается, он возвращает `LegacyFallbackFailed` с обеими
  ошибками (строки 924–937). Он также переключается на резервный вариант, если узел не отвечает в течение
  10 секунд (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, строка 764), а затем игнорирует
  запоздавший ответ discover (строки 939–951). Для резервного варианта `initialize` используется
  `legacy_version` , если это `Some`, иначе `ClientConfig` версия
  (строки 926–928 и 941–943).

Версия `ClientConfig` по умолчанию равна `ProtocolVersion::LATEST`, то есть
2026-07-28 (`model.rs`, строки 156–159 и 176). В этой редакции нет
рукопожатия, поэтому незакрепленный `Auto` резервный запрос отправляется `initialize` с
`"protocolVersion": "2026-07-28"`. Закрепите ее с помощью
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, строка 201). Тайм-аут в 10 секунд нельзя настроить через
`serve_with_lifecycle` (строка 862).

### Результаты измерений выбора

Мы проверили каждый режим на замороженных узлах урока, используя `lifecycle`
пример из
[решения на Rust для stateless core](../../17-stateless-core/solution/rust/README.md).
В первых пяти строках используется `legacy_peer.py --discover-error <reply>`. В строках HTTP
используется `http_peer.py --discover-status <status>`. Дата указывает редакцию, которую
сообщил `peer_info().protocol_version` ; все остальное — ошибка запуска
. `Auto` показал тот же результат как с закрепленной, так и без закрепленной
`legacy_version`.

| Ответ узла | `Initialize` | `Discover` | `Auto` |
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

Закрепление имеет значение при обмене по сети, но не в этой таблице. При переключении на резервный вариант незакрепленный `Auto`
отправляет `initialize` с `"protocolVersion": "2026-07-28"`, а закрепленный `Auto`
отправляет 2025-11-25.

Что это значит для вашего клиента:

- `Auto` переходит на устаревший протокол при любой ошибке, похожей на ошибку legacy, включая `-32602` и
  `-32000`, а также при медленном ответе узла. После запуска проверьте
  `peer_info().protocol_version` и записывайте в журнал или отклоняйте переход на устаревший протокол.
- `Auto` не переходит на устаревший протокол при HTTP 401 или 403, поэтому сервер авторизации не может принудительно переключить его
  на рукопожатие legacy.
- `Discover` никогда не переходит на устаревший протокол, но не прерывает ожидание при отсутствии ответа от узла.
  Оберните `serve_with_lifecycle` в `tokio::time::timeout`.
- Клиент `Initialize` не может подключиться к серверу, поддерживающему только 2026-07-28.

## Существующий HTTP-клиент на Rust использует Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
в уроке 06 вызывает `serve_with_lifecycle` с помощью
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
по `StreamableHttpClientTransport` (строкам 20–27). Он выводит выбранную
версию из `peer_info()` (строк 32 и 40). Его
`with_protocol_version(V_2026_07_28)` вызов (строк 14–18) не влияет на
выбор Discover.

Поскольку резервного варианта нет, клиент не работает ни с одним узлом legacy. При подключении к
`http_peer.py`, он завершает работу с кодом `-32600` при пустом ответе 400, `AuthRequired` при
401 и `InsufficientScope` 403. Его дымовой тест проверяет, что запросы
отправляются `server/discover`, `tools/list`, затем `tools/call`, с
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, отдельным для каждого запроса `_meta`и без
`Mcp-Session-Id`.

## Типы ответов с поддержкой MRTR

- **Сервер.** `ServerHandler::call_tool` возвращает `CallToolResponse`, а не
  `CallToolResult` (`handler/server.rs`, строка 639). `get_prompt` и
  `read_resource` возвращают `GetPromptResponse` и `ReadResourceResponse`
  (строки 511 и 553). `CallToolResponse` — это `Complete`, `InputRequired`, или
  `Task` (`model/mrtr.rs`, строки 105–113), а `CallToolResult` преобразует с помощью
  `.into()` (строки 115). rmcp отправляет `input_required` только узлам с версией 2026-07-28
  (`handler/server.rs`, строки 86–113).
- **Клиент.** `RunningService::call_tool` обрабатывает `input_required` раунды
  через ваш `ClientHandler`, максимум `DEFAULT_MRTR_MAX_ROUNDS` (10), и
  возвращает окончательный `CallToolResult` (`service/client.rs`, строка 2417;
  `model/mrtr.rs`, строка 53). `Peer::call_tool` отправляет один раунд и считает
  ответ MRTR или ответ на задачу неожиданным (строка 1832). Чтобы посмотреть необработанный ответ, используйте
  `call_tool_once` (строку 1583).

Сервер урока 17 возвращает `Complete` только результаты. Он не проверяет
`InputRequired` или `Task`.

## Храните состояние вне обработчика отдельных запросов

В примечаниях к выпуску rmcp-v3.0.0 сказано: «RMCP создаёт новый обработчик для каждого
запроса, поэтому постоянное состояние должно находиться вне обработчика». В
`StreamableHttpServerConfig` документации также указано, что запросы 2026-07-28 «всегда
обрабатываются без сохранения состояния» независимо от настройки сеанса legacy
(`transport/streamable_http_server/tower.rs`, строки 227–230).

Сервер урока 17 хранит корзины в `Store` (объекте
`Arc<Mutex<HashMap>>`) и клонирует его в каждый обработчик в фабрике сервиса
(`replica_app` в
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Каждый дескриптор привязан к создавшему его вызывающему клиенту, поэтому клиент, перемещающийся
между репликами, сохраняет свою корзину, а другие вызывающие клиенты не могут ею пользоваться.

## Уровни и расширения

Rust относится к уровню 1 в [списке SDK](https://modelcontextprotocol.io/docs/sdk).
На странице [уровней SDK](https://modelcontextprotocol.io/community/sdk-tiers)
сказано, что SDK уровня 1 «реализуют все нестандартные функции», а
«расширения протокола, (такие как Tasks и MCP Apps,) не являются обязательными ни для одного
уровня». В rmcp 3.12.1 есть типы для `io.modelcontextprotocol/tasks`
этого расширения, но в этом уроке оно не тестируется. Не утверждайте, что Rust поддерживает расширение,
опираясь на эту карточку.

## Проведите проверку с устаревшим узлом

Проверка [Rust с устаревшим узлом](../solution/rust/README.md) запускает тесты урока для
устаревшего узла/и современного узла на замороженных узлах Python. Из
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`запустите
`cargo test --locked` и ожидайте 13 пройденных тестов в четырёх исполняемых файлах.

Тесты подтверждают измеренную таблицу выбора и дополнительно проверяют следующее:

- **`Discover`** возвращает ошибку устаревшего узла после отправки только
  `server/discover`, поэтому переход на устаревший протокол никогда не происходит незаметно.
- **`Auto`** отправляет `initialize` и выбирает 2025-11-25 для `-32601`,
  `-32602`, `-32000`, пустого HTTP 400 и 10 секунд ожидания без ответа. Кроме того, он
  переходит на устаревший протокол при `-32010` из пробного запроса. При подключении к строгому современному узлу это
  завершается с `LegacyFallbackFailed` и обеими ошибками.
- После того как `Auto` переходит на устаревший протокол, `initialize` не имеет тайм-аута, поэтому оберните запуск в
  `tokio::time::timeout` в обоих режимах.
- rmcp не проверяет `structuredContent` соответствие `outputSchema` на стороне
  клиента, поэтому проверка урока `try_tool` это делает.

## Выполните проверку соответствия

Используйте Rust 1.100.1 и Python 3.13.17 с `mcp==2.3.0`. Из
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Ожидайте:

- **Cargo:** `4 passed` (модульных тестов) и `2 passed` (`tests/wire.rs`).
- **тест протокола:** `Ran 5 tests` и `OK`.
- **тест расшифровки:** `Ran 1 test` и `OK`. Тест воспроизводит все девять шагов
  общей расшифровки обмена данными.

Чтобы воспроизвести строку таблицы выбора, запустите `lifecycle` пример с
режимом (`initialize`, `discover`, `auto`, либо `auto-pinned`) и узлом:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Ожидайте `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. С
`discover`ожидайте `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` и код завершения 1. Время выполнения может различаться.

Для HTTP-узла запустите `http_peer.py` в одном терминале. Он выведет
`Serving http://127.0.0.1:<port>/mcp`. Во втором терминале укажите этот URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Чтобы запустить дымовой тест клиента из урока 06, выполните из
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Ожидайте `1 passed` из `tests/smoke.rs`.

Эти проверки охватывают обнаружение, оболочку отдельных запросов и ошибки версий,
подсказки кэша при фиксированном порядке инструментов, привязку дескриптора к вызывающему клиенту при работе с двумя
репликами и выбор жизненного цикла при работе с замороженными узлами. Они не охватывают
раунды MRTR `input_required` , `subscriptions/listen`, ресурсы или какие-либо
расширения.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->